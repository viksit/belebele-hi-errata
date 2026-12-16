#!/usr/bin/env python3
"""Reproducible aggregation & verification script for Belebele-HI-Errata.

Two modes:
  1. Default (--verify-release): Recomputes all stratum statistics and 95% Wilson
     confidence intervals directly from `data/adjudicated_all_185.jsonl` and verifies
     consistency against `data/belebele_hi_errata.jsonl`, `data/belebele_hi_errata.csv`,
     and `data/summary_stats.json`.
  2. Full rebuild (--from-raw <audit_dir>): Rebuilds `belebele_hi_errata.{jsonl,csv}`,
     `adjudicated_all_185.jsonl`, and `summary_stats.json` from raw Stage 1 (`screen/`)
     and Stage 2 (`verify/`) adjudication files plus `audit_sample.jsonl`.
"""
import argparse
import csv
import glob
import json
import math
from collections import Counter
from pathlib import Path

FATAL = {
    "numeric_scale_error",
    "meaning_inversion_or_verb_flip",
    "answer_key_broken",
    "entity_or_terminology_mangled",
}

CSV_FIELDS = [
    "row_index", "link", "question_number", "correct_answer_num",
    "in_stratum_a", "in_stratum_b", "final_error_type", "breaks_gold_answer",
    "field", "en_snippet", "hi_snippet", "back_translation",
    "corrected_hi", "adjudication_reason",
]


def wilson_ci(k: int, n: int, z: float = 1.959963984540054):
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    denom = 1 + z * z / n
    center = (p + z * z / (2 * n)) / denom
    half = (z * math.sqrt((p * (1 - p) + z * z / (4 * n)) / n)) / denom
    return (max(0.0, center - half), min(1.0, center + half))


def fisher_exact_two_sided(a: int, b: int, c: int, d: int) -> float:
    n = a + b + c + d
    r1, r2, c1 = a + b, c + d, a + c

    def hyper_p(x: int) -> float:
        return math.comb(r1, x) * math.comb(r2, c1 - x) / math.comb(n, c1)

    p_obs = hyper_p(a)
    lo = max(0, c1 - r2)
    hi = min(r1, c1)
    return sum(hyper_p(x) for x in range(lo, hi + 1) if hyper_p(x) <= p_obs + 1e-12)


def summarize(name: str, rows: list[dict]) -> dict:
    n = len(rows)
    conf = [r for r in rows if r["confirmed"]]
    brk = [r for r in conf if r["breaks_gold_answer"]]
    s1_flagged = [r for r in rows if r["stage1_error_type"] in FATAL]
    lo, hi = wilson_ci(len(conf), n)
    blo, bhi = wilson_ci(len(brk), n)
    types = Counter(r["final_error_type"] for r in conf)
    print(f"\n=== {name} (n={n}) ===")
    print(
        f"Stage 1 flagged: {len(s1_flagged)}/{n} | "
        f"Stage 2 confirmed: {len(conf)}/{n} ({100*len(conf)/n:.1f}%, "
        f"95% Wilson CI: [{100*lo:.1f}%, {100*hi:.1f}%])"
    )
    print(
        f"Breaks gold answer: {len(brk)}/{n} ({100*len(brk)/n:.1f}%, "
        f"95% Wilson CI: [{100*blo:.1f}%, {100*bhi:.1f}%])"
    )
    print(f"By type: {dict(types)}")
    return {
        "n": n,
        "stage1_flagged": len(s1_flagged),
        "confirmed_fatal": len(conf),
        "confirmed_pct": round(100 * len(conf) / n, 2),
        "confirmed_wilson_95": [round(100 * lo, 2), round(100 * hi, 2)],
        "stage2_rejected": len(s1_flagged) - len(conf),
        "breaks_gold_answer": len(brk),
        "breaks_gold_pct": round(100 * len(brk) / n, 2),
        "breaks_gold_wilson_95": [round(100 * blo, 2), round(100 * bhi, 2)],
        "by_type": dict(types),
    }


def compute_summary(all_rows: list[dict]) -> dict:
    strat_a = [r for r in all_rows if r["in_stratum_a"]]
    strat_b = [r for r in all_rows if r["in_stratum_b"]]
    strat_a_right = [r for r in strat_a if r["hi_acc"] == 1]
    strat_a_wrong = [r for r in strat_a if r["hi_acc"] == 0]
    summary = {
        "stratum_a": summarize("STRATUM A (Unbiased Random Sample)", strat_a),
        "stratum_b": summarize("STRATUM B (EN-Right / HI-Wrong Misses)", strat_b),
        "unique_combined": summarize("UNIQUE COMBINED", all_rows),
        "stratum_a_hi_right": summarize("STRATUM A subset: HI-Right", strat_a_right),
        "stratum_a_hi_wrong": summarize("STRATUM A subset: HI-Wrong", strat_a_wrong),
    }
    w_brk = summary["stratum_a_hi_wrong"]["breaks_gold_answer"]
    w_ok = summary["stratum_a_hi_wrong"]["n"] - w_brk
    r_brk = summary["stratum_a_hi_right"]["breaks_gold_answer"]
    r_ok = summary["stratum_a_hi_right"]["n"] - r_brk
    p_val = fisher_exact_two_sided(w_brk, w_ok, r_brk, r_ok)
    print(f"\nWithin-Stratum A Fisher exact two-sided p = {p_val:.4f}")
    return summary


def verify_release(data_dir: Path) -> None:
    with open(data_dir / "adjudicated_all_185.jsonl") as f:
        all_rows = [json.loads(line) for line in f]
    with open(data_dir / "belebele_hi_errata.jsonl") as f:
        errata_rows = [json.loads(line) for line in f]
    with open(data_dir / "belebele_hi_errata.csv", newline="") as f:
        csv_rows = list(csv.DictReader(f))
    with open(data_dir / "summary_stats.json") as f:
        saved_summary = json.load(f)

    recomputed = compute_summary(all_rows)
    confirmed_ids = [r["row_index"] for r in all_rows if r["confirmed"]]
    assert confirmed_ids == [r["row_index"] for r in errata_rows], "JSONL confirmed IDs mismatch"
    assert len(csv_rows) == len(errata_rows), "CSV row count mismatch"
    assert recomputed == saved_summary, "summary_stats.json mismatch"
    print(
        f"\nVERIFIED OK: {len(all_rows)} adjudicated rows, "
        f"{len(errata_rows)} confirmed errata rows, summary_stats.json exact match."
    )


def rebuild_from_raw(raw_dir: Path, out_dir: Path) -> None:
    with open(raw_dir / "audit_sample.jsonl") as f:
        sample = {r["row_index"]: r for r in (json.loads(line) for line in f)}

    screened = {}
    for p in sorted(glob.glob(str(raw_dir / "screen" / "screen_w*.json"))):
        with open(p) as f:
            for r in json.load(f):
                screened[r["row_index"]] = r

    verified = {}
    for p in sorted(glob.glob(str(raw_dir / "verify" / "verified_chunk_*.json"))):
        with open(p) as f:
            obj = json.load(f)
        for r in obj["results"]:
            verified[r["row_index"]] = r

    final_rows = []
    for idx, orig in sorted(sample.items()):
        if idx in verified:
            v = verified[idx]
            is_confirmed = bool(v["confirmed"]) and (v["final_error_type"] in FATAL)
            final_rows.append({
                "row_index": idx,
                "link": orig["link"],
                "question_number": orig["question_number"],
                "correct_answer_num": orig["correct_answer_num"],
                "in_stratum_a": orig["in_stratum_a"],
                "in_stratum_b": orig["in_stratum_b"],
                "en_acc": orig["en_acc"],
                "hi_acc": orig["hi_acc"],
                "stage1_error_type": screened[idx]["error_type"],
                "confirmed": is_confirmed,
                "final_error_type": v["final_error_type"],
                "breaks_gold_answer": bool(v["breaks_gold_answer"]) if is_confirmed else False,
                "field": v["field"],
                "en_snippet": v["en_snippet"],
                "hi_snippet": v["hi_snippet"],
                "back_translation": v["back_translation"],
                "adjudication_reason": v["adjudication_reason"],
                "corrected_hi": v["corrected_hi"],
            })
        else:
            s = screened[idx]
            final_rows.append({
                "row_index": idx,
                "link": orig["link"],
                "question_number": orig["question_number"],
                "correct_answer_num": orig["correct_answer_num"],
                "in_stratum_a": orig["in_stratum_a"],
                "in_stratum_b": orig["in_stratum_b"],
                "en_acc": orig["en_acc"],
                "hi_acc": orig["hi_acc"],
                "stage1_error_type": s["error_type"],
                "confirmed": False,
                "final_error_type": s["error_type"],
                "breaks_gold_answer": False,
                "field": "none",
                "en_snippet": "",
                "hi_snippet": "",
                "back_translation": "",
                "adjudication_reason": "Not flagged as fatal in Stage 1",
                "corrected_hi": "",
            })

    summary = compute_summary(final_rows)
    confirmed_only = [r for r in final_rows if r["confirmed"]]

    out_dir.mkdir(parents=True, exist_ok=True)
    with open(out_dir / "summary_stats.json", "w") as f:
        json.dump(summary, f, ensure_ascii=False, indent=2)
    with open(out_dir / "adjudicated_all_185.jsonl", "w") as f:
        for r in final_rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    with open(out_dir / "belebele_hi_errata.jsonl", "w") as f:
        for r in confirmed_only:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    with open(out_dir / "belebele_hi_errata.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=CSV_FIELDS)
        w.writeheader()
        for r in confirmed_only:
            w.writerow({k: r[k] for k in CSV_FIELDS})
    print(f"Wrote {len(confirmed_only)} confirmed errata rows to {out_dir}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Verify or rebuild Belebele-HI-Errata.")
    parser.add_argument(
        "--data-dir",
        type=Path,
        default=Path(__file__).resolve().parent.parent / "data",
        help="Path to release data/ directory (default: ../data)",
    )
    parser.add_argument(
        "--from-raw",
        type=Path,
        default=None,
        help="Optional raw audit directory containing audit_sample.jsonl, screen/, and verify/",
    )
    args = parser.parse_args()
    if args.from_raw is not None:
        rebuild_from_raw(args.from_raw, args.data_dir)
    else:
        verify_release(args.data_dir)


if __name__ == "__main__":
    main()
