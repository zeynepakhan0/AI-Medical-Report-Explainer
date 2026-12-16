# Baseline vs Gemini Evaluation

## 1. Objective

The objective of Task 11 is to compare the rule-based baseline system with the Gemini-powered AI prototype using the same frozen synthetic test dataset.

The evaluation focuses on terminology explanations, report summaries, key information extraction, missing-information detection, and the limitations of each approach.

## 2. Evaluation Dataset

The evaluation uses the frozen dataset:

`evaluation/frozen_test_set.json`

Dataset details:

- Dataset version: 1.0
- Number of reports: 6
- Report IDs: SYN-001 to SYN-006
- Report types: Laboratory, Imaging, Consultation, and Incomplete
- Data type: Fictional synthetic reports
- Freeze date: 10 December 2026

Dataset consistency was verified programmatically.

- Baseline dataset report IDs match the frozen dataset.
- All six report texts are identical.
- No changes were made to the frozen evaluation dataset.

## 3. Baseline Evaluation Results

The baseline system uses predefined glossary entries and keyword matching.

Previously recorded results:

| Metric | Result |
|---|---:|
| Reports processed | 6 |
| Expected terminology items | 15 |
| Terminology items explained | 14 |
| Terminology coverage | 93.3% |
| Uncovered terminology items | 1 |

The uncovered term was **Clinical findings** in SYN-004.

### Baseline observations

- The baseline provides predefined explanations for recognised terms.
- It displays source sentences containing the explained terms.
- It identifies some missing and unreadable information through keyword rules.
- It does not generate a complete natural-language report summary.
- Its performance depends on the predefined glossary and matching rules.

## 4. Gemini AI Prototype – Previously Recorded Tests

The Gemini proof of concept was previously tested using a fictional fasting glucose report.

The recorded test demonstrated generation of:

- A simple report summary.
- Medical terminology explanations.
- Key information.
- Missing-information observations.
- Questions for a healthcare professional.

The initial Gemini API connection test was also recorded as successful.

Task 10 additionally documented a successful integration test using the fictional report FT-LAB-01.

These earlier demonstrations are separate from the six-report frozen evaluation dataset.

## 5. Frozen Dataset Gemini Evaluation Status

A separate evaluation script was prepared:

`evaluation/gemini_evaluation.py`

The script reads the frozen dataset and sends report text to the Gemini API.

The script was configured to begin with a single-report test using SYN-001.

**Status: PENDING**

The API request took longer than expected during the initial attempt. Therefore, a completed six-report Gemini evaluation has not yet been recorded.

No Gemini results are claimed for SYN-001 to SYN-006 in this report.

## 6. Comparative Analysis

| Evaluation area | Baseline | Gemini prototype |
|---|---|---|
| Terminology explanations | Predefined glossary | AI-generated explanations |
| Report summary | Not generated | Demonstrated in earlier PoC |
| Key information | Rule-based matching | Demonstrated in earlier PoC |
| Missing information | Keyword-based warnings | AI-generated observations demonstrated |
| Unlisted terminology | May remain uncovered | Can potentially explain additional terms |
| Output consistency | Deterministic rules | May vary between responses |
| Source references | Original matching sentence | Source-reference display observed in Task 10 |
| Evaluation on frozen six-report set | Completed | Pending |

The two approaches have different strengths.

The baseline provides predictable, reproducible output for terms included in its glossary. Gemini offers more flexible natural-language explanations and can generate additional sections, but its output requires factual and source-consistency review.

The 93.3% baseline terminology coverage should not be interpreted as a direct measure of Gemini's accuracy. Both systems must be evaluated using clearly defined criteria before numerical performance comparisons can be made.

## 7. Limitations

- The baseline evaluation measures glossary terminology coverage, not clinical accuracy.
- Previous Gemini demonstrations used a limited number of synthetic reports.
- The six-report Gemini evaluation has not yet been completed.
- AI-generated explanations have not been independently clinically validated.
- Source quotations require systematic comparison against the original report.
- The prototype is intended for educational and academic demonstration, not clinical decision-making.

## 8. Conclusion

The baseline evaluation was completed on all six frozen synthetic reports and achieved 93.3% terminology coverage.

The Gemini prototype has previously demonstrated successful API communication and generation of plain-language explanations for fictional medical reports.

However, a direct comparison using the complete frozen six-report dataset remains pending because the Gemini evaluation requests have not yet completed.

The project therefore demonstrates two complementary approaches, but further testing is required before claiming that one system performs better than the other.

**Task 11 Status: PARTIALLY COMPLETED – Baseline evaluation completed; full Gemini frozen-dataset evaluation pending.**

**Dataset:** Frozen synthetic dataset v1.0  
**Evaluation date:** 16 December 2026
