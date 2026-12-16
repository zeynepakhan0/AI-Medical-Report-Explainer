# Task 11 – Baseline and AI System Comparison

**Project:** AI Medical Report Explainer  
**Evaluation dataset:** Synthetic Medical Reports Dataset v1.0  
**Dataset size:** 6 fictional reports (SYN-001–SYN-006)  
**Evaluation status:** Partial – a complete head-to-head AI evaluation has not yet been recorded.

## 1. Objective

This task compares the deterministic glossary-based baseline with the Gemini-powered AI explanation component. The comparison considers their methods, outputs, documented test evidence, strengths and limitations.

The project brief requires the baseline and main AI approach to be evaluated on the test set. The frozen evaluation dataset is version 1.0 and contains six synthetic reports. It must remain unchanged during evaluation.

## 2. Systems Compared

### 2.1 Baseline system

The baseline is implemented in `baseline/baseline.py` and uses the shared glossary in `glossary.py`.

- Method: rule-based glossary lookup and keyword matching.
- Output: explanations for matched predefined terms, a source sentence where available, and warnings for selected missing or unreadable markers.
- Behaviour: deterministic; the same input and glossary produce the same result.
- Limitation: it only explains terms included in the glossary and does not produce a complete natural-language report explanation.

### 2.2 AI system

The main AI component is implemented in `app.py` and uses the Google GenAI SDK with the configured Gemini model (`models/gemini-3.8-flash` in the inspected source).

- Method: prompt-based generative explanation using the supplied report text.
- Requested output: simple summary, medical terms, key information, missing information, questions for a doctor, and source references.
- Safeguards in the prompt: no diagnosis, no medication or treatment recommendations, no invented values, and explicit identification of missing information.
- Source check: the application checks whether quoted source text appears in the original report after whitespace normalization.
- Limitation: quotation presence does not prove that the quotation logically supports the explanation or that the explanation is medically correct.

The AI approach is prompt-based. The project does not currently implement RAG, a vector database, or external medical-reference retrieval.

## 3. Evaluation Evidence Available

### 3.1 Baseline results

The recorded baseline evaluation processed all six frozen synthetic reports.

| Measure | Recorded result |
|---|---:|
| Reports processed | 6 |
| Expected terminology items | 15 |
| Terms explained | 14 |
| Expected terms not covered | 1 |
| Terminology coverage | 93.3% |

Terminology coverage is calculated as `14 / 15 × 100 = 93.3%`. This measures matching against the expected glossary terms only. It is not a measure of medical accuracy, factual correctness, clinical safety, or user comprehension.

The uncovered expected term was **“Clinical findings”** in SYN-004. It is not present as a key in the current glossary.

### 3.2 AI results

Two kinds of AI evidence are recorded in the project:

1. An initial proof-of-concept test using a separate fictional fasting-glucose report. The output included a summary, terminology explanations, key information, missing context, and questions for a doctor.
2. A documented Gemini integration test using the synthetic report FT-LAB-01. The recorded functional checks were marked PASS for API connection and the requested output sections. Source-reference display was observed, but quotation accuracy still requires systematic review.

These tests do **not** constitute a completed evaluation of Gemini across SYN-001 to SYN-006. The AI PoC example and FT-LAB-01 must not be treated as if they were the six frozen test reports.

## 4. Comparison

| Aspect | Baseline | Gemini AI system |
|---|---|---|
| Core method | Fixed glossary and keyword matching | Prompt-based generative AI |
| Reproducibility | Deterministic for a fixed glossary and input | Output may vary; model/API configuration must be recorded |
| Terminology | Limited to predefined glossary entries | Can explain terms beyond the fixed glossary, but may be inaccurate |
| Summary | No full report summary | Generates a plain-language summary |
| Key information | Finds terms and associated source sentences | Extracts report values and findings in a structured response |
| Missing information | Checks selected literal markers | Asked to identify missing, incomplete, or unreadable information |
| Evidence | Displays a sentence containing the matched term | Requests exact source quotations and checks their textual presence |
| Main risk | Unlisted terms are missed | Unsupported or inaccurate generated content |
| Recorded evaluation | Six reports; 14/15 expected terms covered | Initial PoC and one documented integration example; six-report evaluation pending |

## 5. Interpretation

The baseline provides a transparent and repeatable reference point. Its 93.3% terminology coverage indicates that it recognized 14 of the 15 expected terms in this small synthetic dataset. Its main weakness is its dependence on the fixed glossary, illustrated by the missing “Clinical findings” entry in SYN-004.

The Gemini component offers broader explanatory functionality, including summaries and structured sections that the baseline does not provide. However, the available AI tests are not sufficient to claim that it performs better than the baseline. Generative output requires manual verification, and the source-quotation check only verifies textual presence.

**Conclusion:** the baseline result is quantified, while the AI result is currently documented as a limited proof of concept and integration test. A numerical head-to-head performance claim is not justified yet.

## 6. Required Next Evaluation Step

Run both systems against the same six frozen reports, SYN-001 through SYN-006, without changing the frozen test set. Record per-report results for:

- expected terminology items covered;
- key facts and numerical values preserved;
- unsupported or invented statements;
- missing/unreadable information correctly identified;
- source quotations present in the original report and semantically supportive;
- output completeness and clarity.

Use a human-reviewed annotation sheet as the reference. Report counts and percentages with the denominator stated. Do not calculate accuracy, precision, recall, or F1 unless a clearly defined labelled prediction task and ground-truth labels exist.

## 7. References within the repository

- `AI_Approach.md`
- `results/baseline_results.md`
- `results/ai_poc_results.md`
- `results/task10_integration_results.md`
- `evaluation/frozen_test_set.json`
- `evaluation/dataset_freeze_record.md`
- `data/DATA_CARD.md`
