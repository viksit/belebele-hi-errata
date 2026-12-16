# Belebele Hindi (`hin_Deva`) Translation Audit & Errata Report

**Dataset:** Meta `facebook/belebele` (`eng_Latn` vs `hin_Deva`, `n = 900` aligned by `(link, question_number)`)  
**Audit Design:** Double-blind two-stage adjudication (Stage 1 high-recall screening via `flash`; Stage 2 adversarial verification via `gpt-6.3-astra` at `high` reasoning, blinded to stratum and model accuracy).  
**Verbatim Integrity:** `0/109` snippet mismatches against official `facebook/belebele` source strings.

## Summary Statistics

| Stratum | Sample (`n`) | Gold-Answer-Breaking Defects | 95% Wilson CI | All Substantive Defects | 95% Wilson CI |
| --- | ---: | ---: | --- | ---: | --- |
| **Stratum A — Unbiased Random Sample** (`seed=42` of 900) | 100 | **29/100 (29.0%)** | [21.01%, 38.54%] | 59/100 (59.0%) | [49.2%, 68.13%] |
| **Stratum B — Model Misses** (`seed=42` of 188 Dhīr-2B EN-right/HI-wrong) | 100 | **34/100 (34.0%)** | [25.46%, 43.72%] | 59/100 (59.0%) | [49.2%, 68.13%] |
| **Unique Combined** (15 natural overlap) | 185 | 59/185 (31.89%) | [25.6%, 38.92%] | 109/185 (58.92%) | [51.72%, 65.76%] |

### Within-Stratum A Association with Model Failure (Unbiased)
- Dhīr-2B **HI-Wrong** (`n=45`): **18/45 (40.0%)** gold-answer-breaking defects (95% CI: [27.02%, 54.55%])
- Dhīr-2B **HI-Right** (`n=55`): **11/55 (20.0%)** gold-answer-breaking defects (95% CI: [11.55%, 32.36%])
- **Two-sided Fisher's exact test:** `p = 0.0452` (gold-answer-breaking defects occur at 2.0× the rate on model misses inside the unbiased sample).

## Defect Taxonomy (Unique Confirmed Defects, `n = 109` of `185`)
- `answer_key_broken`: **44**
- `meaning_inversion_or_verb_flip`: **35**
- `entity_or_terminology_mangled`: **27**
- `numeric_scale_error`: **3**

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

### Row `835` (`meaning_inversion_or_verb_flip`, `breaks_gold_answer=True`, field: `passage`)
- **Source (`eng_Latn`):** To get the best views of Hong Kong, leave the island and head for the Kowloon waterfront opposite.
- **Official Hindi (`hin_Deva`):** हांगकांग के सर्वश्रेष्ठ नज़ारे प्राप्त करने के लिए, द्वीप को छोड़े और कॉव्लून वॉटरफ्रंट के विपरीत चले जाये |
- **Literal back-translation:** To get the best views of Hong Kong, leave the island and go in the direction opposite to the Kowloon waterfront.
- **Adjudication:** The English directs visitors toward the waterfront across from the island. The Hindi directs them opposite to the waterfront itself. This reverses the destination specified in gold option 4.
- **Corrected Hindi:** हांगकांग के सबसे अच्छे नज़ारे देखने के लिए द्वीप से निकलकर सामने स्थित कॉव्लून वॉटरफ्रंट पर जाएँ।

### Row `775` (`meaning_inversion_or_verb_flip`, `breaks_gold_answer=True`, field: `question`)
- **Source (`eng_Latn`):** Travelers experiencing re-entry shock have a hard time doing what?
- **Official Hindi (`hin_Deva`):** उन यात्रियों के लिए क्या मुश्किल है जो पुन: प्रवेश के झटके का आनंद लेते हैं?
- **Literal back-translation:** What is difficult for travelers who enjoy re-entry shock?
- **Adjudication:** आनंद लेते हैं asserts enjoyment, which the source never attributes to these travelers. The gold option compounds the problem by using गठबंधन, meaning an alliance, for cultural readjustment. The translated item fails to express the intended difficulty accurately.
- **Corrected Hindi:** स्वदेश लौटने पर सांस्कृतिक झटके का अनुभव करने वाले यात्रियों को क्या करने में कठिनाई होती है?

### Row `827` (`answer_key_broken`, `breaks_gold_answer=True`, field: `passage`)
- **Source (`eng_Latn`):** For a day hike along an easy trail little preparations are needed
- **Official Hindi (`hin_Deva`):** सरल प्रभाव के साथ एक दिन की वृद्धि के लिए थोड़ी तैयारी कर लेनी चाहिए
- **Literal back-translation:** For a one-day increase with a simple effect, a little preparation should be done.
- **Adjudication:** The translation removes the easy trail, which is the condition specifically tested by gold option 2. The question also repeats the incorrect sense of hike as an increase. The passage no longer establishes the required condition.
- **Corrected Hindi:** आसान रास्ते पर एक दिन की पैदल यात्रा के लिए बहुत कम तैयारी की ज़रूरत होती है

### Row `6` (`answer_key_broken`, `breaks_gold_answer=True`, field: `question`)
- **Source (`eng_Latn`):** Out of the following locations, where did a Dunlap broadside arrive last?
- **Official Hindi (`hin_Deva`):** निम्नलिखित स्थानों में से डनलप ब्रॉडसाइड आखिर कहाँ से आया था?
- **Literal back-translation:** From which of the following places did the Dunlap broadside ultimately come?
- **Adjudication:** The Hindi asks about the place of origin. London, option 3, was the last destination. The printing shop becomes a plausible answer instead.
- **Corrected Hindi:** निम्नलिखित स्थानों में से डनलप ब्रॉडसाइड की एक प्रति सबसे अंत में कहाँ पहुँची थी?

### Row `73` (`answer_key_broken`, `breaks_gold_answer=True`, field: `question`)
- **Source (`eng_Latn`):** The ability for a mutation to be passed on to offspring is dependent upon what?
- **Official Hindi (`hin_Deva`):** वंशजों को भेजे गए उत्परिवर्तन की प्रभावशीलता पर क्या निर्भर करता है?
- **Literal back-translation:** What depends on the effectiveness of a mutation sent to descendants?
- **Adjudication:** The Hindi reverses the dependency and replaces the ability to be inherited with effectiveness. Whether the cells are germ-line cells answers the original question only. The passage also replaces mutations with वृद्धि in its second sentence.
- **Corrected Hindi:** किसी उत्परिवर्तन का संतान में पहुँच पाना किस बात पर निर्भर करता है?

### Row `281` (`numeric_scale_error`, `breaks_gold_answer=False`, field: `passage`)
- **Source (`eng_Latn`):** It was a hot day in the Santa Clara with temperatures in the 90s.
- **Official Hindi (`hin_Deva`):** 90 के दशक में तापमान के साथ सांता क्लारा में यह एक गर्म दिन था.
- **Literal back-translation:** It was a hot day in Santa Clara with temperatures in the decade of the 90s.
- **Adjudication:** The Hindi uses दशक, a decade, for a temperature range of 90–99 degrees Fahrenheit. The fire captain remains the identified speaker.
- **Corrected Hindi:** सांता क्लारा में उस दिन बहुत गर्मी थी और तापमान 90 से 99 डिग्री फ़ारेनहाइट के बीच था।

### Row `879` (`entity_or_terminology_mangled`, `breaks_gold_answer=True`, field: `mc_answer4`)
- **Source (`eng_Latn`):** A flat white
- **Official Hindi (`hin_Deva`):** सपाट सफेद
- **Literal back-translation:** Flat, white.
- **Adjudication:** The named coffee drink becomes a literal description of shape and color. The Hindi passage calls it फ्लैट व्हाइट. The gold option loses the beverage name needed to identify the unfamiliar order. Option 1 suffers a similar literal translation.
- **Corrected Hindi:** एक फ्लैट व्हाइट कॉफ़ी

### Row `30` (`entity_or_terminology_mangled`, `breaks_gold_answer=False`, field: `passage`)
- **Source (`eng_Latn`):** With the change from the quarter to the half mile run, speed becomes of much less importance and endurance becomes an absolute necessity.
- **Official Hindi (`hin_Deva`):** तिमाही से आधे-मील तक के बदलाव के साथ, गति बहुत कम महत्व की हो जाती है और स्थिरता एक अत्यंत आवश्यकता बन जाती है.
- **Literal back-translation:** With the change from a three-month period to half a mile, speed becomes much less important and stability becomes an absolute necessity.
- **Adjudication:** तिमाही denotes three months. The source describes a quarter-mile race. स्थिरता also changes endurance to stability. The next sentence explicitly identifies endurance as essential, preserving option 2.
- **Corrected Hindi:** चौथाई मील की दौड़ से आधे मील की दौड़ पर आने पर गति का महत्व बहुत कम हो जाता है और सहनशक्ति बिल्कुल आवश्यक हो जाती है।

### Row `95` (`entity_or_terminology_mangled`, `breaks_gold_answer=False`, field: `passage`)
- **Source (`eng_Latn`):** growth depression, malnutrition, and ultimately death.
- **Official Hindi (`hin_Deva`):** अवसाद बढ़ना, कुपोषण और अंततः मृत्यु।
- **Literal back-translation:** Increasing depression, malnutrition and ultimately death.
- **Adjudication:** Growth depression means impaired physical growth. The Hindi describes an increase in depression and omits the concept of physical growth. The dietary comparison still supports grasshoppers in option 3.
- **Corrected Hindi:** शारीरिक वृद्धि में कमी, कुपोषण और अंततः मृत्यु।

## Files in This Release
- `belebele_hi_errata.jsonl` — 109 dual-verified errata records with verbatim snippets and corrected Hindi.
- `belebele_hi_errata.csv` — Spreadsheet-ready table of all 109 dual-verified errata records.
- `adjudicated_all_185.jsonl` — Complete 185-item audit log (including clean, minor-awkwardness, and Stage-2 rejected rows).
- `summary_stats.json` — Exact stratum counts and 95% Wilson confidence intervals.
- `aggregate_audit.py` — Deterministic aggregation & verbatim verification script.
