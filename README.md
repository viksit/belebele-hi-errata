---
pretty_name: Belebele-HI-Errata
license: cc-by-4.0
language:
  - hi
  - en
task_categories:
  - question-answering
tags:
  - belebele
  - hindi
  - benchmark-audit
  - errata
  - multilingual
  - evaluation
size_categories:
  - n<1K
configs:
  - config_name: default
    data_files:
      - split: errata
        path: data/belebele_hi_errata.jsonl
  - config_name: full_audit
    data_files:
      - split: train
        path: data/adjudicated_all_185.jsonl
---

# Belebele-HI-Errata

Double-blind translation audit and curated errata for Meta's [`facebook/belebele`](https://huggingface.co/datasets/facebook/belebele) reading comprehension benchmark (`hin_Deva` aligned against `eng_Latn`, `n = 900` items matched by `(link, question_number)`).

Across an unbiased random sample of 100 items, **29.0%** contain translation defects that invalidate or break the gold multiple-choice answer key, and **59.0%** contain substantive translation errors.

![Belebele Hindi Translation Audit](assets/belebele-hi-errata.png)

## Audit Design & Summary Statistics

The audit uses a two-stage double-blind adjudication pipeline: Stage 1 high-recall screening followed by Stage 2 adversarial verification blinded to sampling stratum and model accuracy. All 109 confirmed errata records achieve `0/109` verbatim snippet mismatches against the official `facebook/belebele` source strings.

| Stratum | Sample (`n`) | Gold-Answer-Breaking Defects | 95% Wilson CI | Any Substantive Defect | 95% Wilson CI |
| --- | ---: | ---: | --- | ---: | ---: |
| **Stratum A — Unbiased Random Sample** (`seed=42` of 900) | 100 | **29/100 (29.0%)** | [21.0%, 38.5%] | 59/100 (59.0%) | [49.2%, 68.1%] |
| **Stratum B — Model Misses** (`seed=42` of 188 Dhīr-2B EN-right / HI-wrong) | 100 | **34/100 (34.0%)** | [25.5%, 43.7%] | 59/100 (59.0%) | [49.2%, 68.1%] |
| **Unique Combined** (15-item natural overlap) | 185 | 59/185 (31.9%) | [25.6%, 38.9%] | 109/185 (58.9%) | [51.7%, 65.8%] |

### Within-Stratum A Association with Model Failure

Within the unbiased random sample (Stratum A, `n = 100`), gold-answer-breaking translation defects occur at twice the rate on Hindi model misses compared to correctly answered items:

- **HI-Wrong (`n = 45`):** `18/45 (40.0%)` gold-answer-breaking defects (95% Wilson CI `[27.0%, 54.5%]`)
- **HI-Right (`n = 55`):** `11/55 (20.0%)` gold-answer-breaking defects (95% Wilson CI `[11.6%, 32.4%]`)
- **Fisher's exact test (two-sided):** `p = 0.0452`

## Defect Taxonomy

Breakdown of the `109` confirmed substantive defects across the `185` unique audited items:

| Error Type | Confirmed Count | Description |
| --- | ---: | --- |
| `answer_key_broken` | 44 | Question, passage, or option mistranslation breaks correspondence with the gold label. |
| `meaning_inversion_or_verb_flip` | 35 | Polarity, spatial/causal relation, or core verb meaning is inverted. |
| `entity_or_terminology_mangled` | 27 | Named entities, domain terms, or idioms are mistranslated literally or dropped. |
| `numeric_scale_error` | 3 | Quantities, units, or numerical scales are altered (e.g., million vs. lakh, temperatures vs. decades). |

## Representative Verified Examples (Verbatim)

### Row `153` (`numeric_scale_error`, `breaks_gold_answer=True`, field: `mc_answer1`)
- **Source (`eng_Latn`):** Seven million years ago
- **Official Hindi (`hin_Deva`):** सात लाख साल पहले
- **Literal back-translation:** Seven hundred thousand years ago.
- **Adjudication:** Seven million equals seventy lakh. Gold option 1 is ten times too small and contradicts the Hindi passage's 7 मिलियन. Option 2 has the same factor-of-ten error.
- **Corrected Hindi:** सत्तर लाख साल पहले

### Row `50` (`answer_key_broken`, `breaks_gold_answer=True`, field: `question`)
- **Source (`eng_Latn`):** Using buttons to fasten clothing was a result of what?
- **Official Hindi (`hin_Deva`):** कपड़े बांधने के लिए बटन का उपयोग करने का परिणाम क्या है?
- **Literal back-translation:** What is the result of using buttons to fasten clothes?
- **Adjudication:** The question reverses cause and effect. The passage identifies the Crusades as the cause of adopting buttons. Option 3 cannot answer a question about the consequence of using buttons.
- **Corrected Hindi:** कपड़ों को बाँधने के लिए बटनों का इस्तेमाल किसके परिणामस्वरूप शुरू हुआ था?

### Row `882` (`answer_key_broken`, `breaks_gold_answer=True`, field: `passage`)
- **Source (`eng_Latn`):** Parisians' abrupt exteriors will rapidly evaporate if you display some basic courtesies.
- **Official Hindi (`hin_Deva`):** अगर आप कुछ सामान्य शिष्टाचार दिखाते हैं, तो पेरिस से बाहर के लोग तेजी से गायब हो जाएँगे.
- **Literal back-translation:** If you show some basic courtesies, people from outside Paris will rapidly disappear.
- **Adjudication:** The outward brusqueness of Parisians becomes people from outside Paris disappearing. This removes the reference to abruptness. Both option 4 and gold option 3 now lack textual support as stereotypical qualities.
- **Corrected Hindi:** अगर आप सामान्य शिष्टाचार दिखाएँगे, तो पेरिसवासियों के व्यवहार में दिखने वाला रूखापन जल्द ही दूर हो जाएगा।

### Row `6` (`answer_key_broken`, `breaks_gold_answer=True`, field: `question`)
- **Source (`eng_Latn`):** Out of the following locations, where did a Dunlap broadside arrive last?
- **Official Hindi (`hin_Deva`):** निम्नलिखित स्थानों में से डनलप ब्रॉडसाइड आखिर कहाँ से आया था?
- **Literal back-translation:** From which of the following places did the Dunlap broadside ultimately come?
- **Adjudication:** The Hindi asks about the place of origin. London, option 3, was the last destination. The printing shop becomes a plausible answer instead.
- **Corrected Hindi:** निम्नलिखित स्थानों में से डनलप ब्रॉडसाइड की एक प्रति सबसे अंत में कहाँ पहुँची थी?

See [REPORT.md](REPORT.md) for additional verified examples.

## Repository Layout

```text
belebele-hi-errata/
├── README.md
├── REPORT.md
├── CITATION.cff
├── LICENSE-CODE
├── LICENSE-DATA
├── assets/
│   └── belebele-hi-errata.png
├── data/
│   ├── adjudicated_all_185.jsonl
│   ├── belebele_hi_errata.csv
│   ├── belebele_hi_errata.jsonl
│   └── summary_stats.json
└── scripts/
    └── aggregate_audit.py
```

## Data Schema

`data/belebele_hi_errata.jsonl` (`109` rows) and `data/adjudicated_all_185.jsonl` (`185` rows) share the following JSONL schema. `data/belebele_hi_errata.csv` contains the `109` confirmed errata rows across the 14 core columns (omitting `en_acc`, `hi_acc`, `stage1_error_type`, and `confirmed`).

| Field | Type | In CSV | Description |
| --- | --- | :---: | --- |
| `row_index` | `int` | Yes | 0-based row index in `facebook/belebele` (`hin_Deva` / `eng_Latn`). |
| `link` | `str` | Yes | Source document URL identifying the Belebele passage. |
| `question_number` | `int` | Yes | Question index within the passage (`1`–`4`). |
| `correct_answer_num` | `str` | Yes | Gold option index (`"1"`, `"2"`, `"3"`, or `"4"`). |
| `in_stratum_a` | `bool` | Yes | `True` if sampled in Stratum A (unbiased random sample, `n=100`). |
| `in_stratum_b` | `bool` | Yes | `True` if sampled in Stratum B (model miss sample, `n=100`). |
| `en_acc` | `int` | No | Reference model accuracy on `eng_Latn` (`0` or `1`). |
| `hi_acc` | `int` | No | Reference model accuracy on `hin_Deva` (`0` or `1`). |
| `stage1_error_type` | `str` | No | Stage 1 screening label (`clean`, `minor_awkwardness_only`, or taxonomy label). |
| `confirmed` | `bool` | No | `True` if Stage 2 adversarial verification confirmed a substantive defect. |
| `final_error_type` | `str` | Yes | Final adjudicated error category. |
| `breaks_gold_answer` | `bool` | Yes | `True` if the defect invalidates or breaks the gold multiple-choice key. |
| `field` | `str` | Yes | Affected field (`passage`, `question`, `mc_answer1`–`mc_answer4`, or `none`). |
| `en_snippet` | `str` | Yes | Verbatim English source excerpt from `facebook/belebele`. |
| `hi_snippet` | `str` | Yes | Verbatim official Hindi excerpt from `facebook/belebele`. |
| `back_translation` | `str` | Yes | Literal English back-translation of `hi_snippet`. |
| `adjudication_reason` | `str` | Yes | Concise justification of the defect and its impact on the gold key. |
| `corrected_hi` | `str` | Yes | Proposed corrected Hindi rendering for confirmed defects. |

## Verification & Quickstart

Verify that all counts, Wilson 95% confidence intervals, Fisher's exact test, CSV/JSONL exports, and `data/summary_stats.json` match deterministically:

```bash
python3 scripts/aggregate_audit.py
```

Load the errata directly in Python with `json` or Hugging Face `datasets`:

```python
import json

with open("data/belebele_hi_errata.jsonl", encoding="utf-8") as f:
    errata = [json.loads(line) for line in f]

gold_breaking = [row for row in errata if row["breaks_gold_answer"]]
print(f"Loaded {len(errata)} confirmed errata ({len(gold_breaking)} gold-breaking)")
```

```python
from datasets import load_dataset

ds = load_dataset("viksit/belebele-hi-errata", split="errata")
full_audit = load_dataset("viksit/belebele-hi-errata", "full_audit", split="train")
```

## Licensing

This repository uses dual licensing:

- **Code (`scripts/`):** Licensed under the Apache License, Version 2.0 ([LICENSE-CODE](LICENSE-CODE)).
- **Data, annotations, documentation, and figures (`data/`, `REPORT.md`, `assets/`):** Original errata annotations, back-translations, adjudications, corrected Hindi text, and audit metadata are licensed under Creative Commons Attribution 4.0 International ([LICENSE-DATA](LICENSE-DATA)).
- **Source Excerpts:** Verbatim English and Hindi text snippets (`en_snippet`, `hi_snippet`) and item identifiers (`link`, `question_number`, `correct_answer_num`) originate from Meta's `facebook/belebele` dataset, which is licensed under CC-BY-SA-4.0.

## Citation

If you use this errata dataset or audit methodology, please cite both this work and the original Belebele paper:

```bibtex
@misc{gaur2026belebelehierra,
  title  = {Belebele-HI-Errata: Double-Blind Translation Audit and Errata for Meta facebook/belebele (hin\_Deva)},
  author = {Gaur, Viksit},
  year   = {2026},
  url    = {https://github.com/viksit/belebele-hi-errata}
}
```

```bibtex
@inproceedings{bandarkar-etal-2024-belebele,
  title     = {The {B}elebele Benchmark: a Parallel Reading Comprehension Dataset in 122 Language Variants},
  author    = {Bandarkar, Lucas and Liang, Davis and Muller, Benjamin and Artetxe, Mikel and Shukla, Satya Narayan and Husa, Donald and Goyal, Naman and Krishnan, Abhinandan and Zettlemoyer, Luke and Khabsa, Madian},
  editor    = {Ku, Lun-Wei and Martins, Andre and Srikumar, Vivek},
  booktitle = {Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)},
  month     = aug,
  year      = {2024},
  address   = {Bangkok, Thailand},
  publisher = {Association for Computational Linguistics},
  url       = {https://aclanthology.org/2024.acl-long.44/},
  doi       = {10.18653/v1/2024.acl-long.44},
  pages     = {749--775}
}
```
