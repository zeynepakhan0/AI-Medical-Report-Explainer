# Task 12 – Error Analysis

**Project:** AI Medical Report Explainer  
**Data reviewed:** Baseline results for SYN-001–SYN-006; documented Gemini PoC and FT-LAB-01 integration evidence  
**Status:** Preliminary error analysis – systematic AI error annotation across all six frozen reports remains pending.

## 1. Objective

The objective is to identify observed limitations and likely error categories in the baseline and AI-assisted system. This analysis distinguishes errors demonstrated by the available records from risks that still need testing.

## 2. Evidence and Scope

The baseline was run on all six synthetic reports. It recorded 14 explained terms out of 15 expected terms. The Gemini PoC used a separate fictional glucose report, and the integration report documents a test on FT-LAB-01. The available evidence does not show Gemini outputs for all six frozen reports.

Consequently, this document does not claim a complete comparative error rate for the AI system.

## 3. Observed Baseline Error

### SYN-004 – Imaging report

- Expected term not covered: **Clinical findings**.
- Observed behaviour: the baseline did not explain this term.
- Likely cause: the expected term is not available as a matching entry in the shared glossary (`glossary.py`).
- Impact: a relevant term can remain unexplained even when it appears in the report.
- Possible correction: review the expected-term list and glossary coverage, then add a reviewed definition if appropriate. Re-run the frozen evaluation without modifying its source data and record the updated software version.

No other uncovered expected term was recorded in the baseline result file.

## 4. Error Categories and Risks to Check

| Error category | What it means in this project | Evidence/status |
|---|---|---|
| Glossary coverage error | Expected terminology is absent from the glossary | Observed: “Clinical findings” in SYN-004 |
| Missed information | A value, finding, or warning in the report is omitted | Requires systematic review of both systems |
| Numerical/unit alteration | A generated response changes a number, range, or unit | Risk identified in project approach; not quantified |
| Unsupported statement | AI adds information not supported by the report | Risk identified; requires manual annotation |
| Incorrect source association | A quotation exists in the report but does not support the explanation | The text-presence check cannot detect this; semantic review required |
| Missing-information error | Missing or unreadable content is not correctly flagged, or is guessed | Must be tested using SYN-006 and malformed-input samples |
| Readability-check error | Heuristic incorrectly rejects readable text or accepts unreadable text | Possible because checks are pattern-based; no error rate recorded |
| PDF extraction error | Text order, tables, or content are lost during extraction | Known limitation; scanned/image-only PDFs are unsupported |

## 5. AI-Specific Analysis

The Gemini prompt requests source quotations and instructs the model not to invent information or change numerical values. The application then checks whether the quoted source text occurs in the input report.

This reduces one narrow failure mode—quotations that cannot be found in the source—but it does not establish that:
- every generated claim is supported;
- a quoted sentence logically entails the associated explanation;
- all values and units have been preserved;
- a medical explanation is complete or clinically correct.

The AI PoC output was generated successfully, but the project notes state that independent medical-accuracy verification and systematic source-grounding evaluation have not yet been completed. No AI error count or rate should therefore be reported at this stage.

## 6. Likely Root Causes

1. **Limited glossary:** the baseline can only match terms that have been predefined.
2. **Prompt dependence:** instructions guide Gemini but cannot guarantee factual correctness.
3. **Small synthetic dataset:** six reports do not cover the variety of real-world report formats and terminology.
4. **Text-pattern heuristics:** readability and completeness checks rely on selected regular expressions and keywords.
5. **Extraction constraints:** text-based PDF extraction may lose layout or table relationships; scanned PDFs are not supported.
6. **Limited evaluation coverage:** the AI system has not yet been documented as tested on every frozen report.

## 7. Recommended Error-Analysis Procedure

For each of SYN-001 to SYN-006:

1. Run the baseline and save its output.
2. Run the Gemini system with the same report text and save the complete output.
3. Compare every expected term and key-information item with the output.
4. Check every numerical value, unit, reference range, and negation against the original text.
5. Mark each AI claim as supported, unsupported, contradicted, or not assessable.
6. Check whether each source quotation both appears in the report and supports its associated claim.
7. Record whether missing or unreadable information is correctly identified.
8. Have a human reviewer resolve uncertain cases and record the software/model/prompt version.

Keep the frozen dataset unchanged. Store annotations and outputs separately from `evaluation/frozen_test_set.json`.

## 8. Error Log Template

| Report ID | System | Expected item / claim | Error category | Evidence in source | Severity | Proposed action |
|---|---|---|---|---|---|---|
| SYN-004 | Baseline | Clinical findings | Glossary coverage | Expected term is not explained | Low – coverage gap | Review glossary entry |
| To be tested | Gemini | To be annotated | Pending | Compare output with frozen report | Pending | Complete six-report evaluation |

Severity labels should be assigned by the project reviewers using a documented rule. Do not infer clinical severity from a software coverage gap.

## 9. Conclusion

The confirmed baseline issue is a glossary coverage gap for “Clinical findings” in SYN-004. For Gemini, the project documents successful generation and integration tests, but not a complete six-report error analysis. The main next step is a controlled, human-reviewed evaluation of both systems on the same frozen dataset, with special attention to numerical fidelity, unsupported claims, missing information, and semantic source support.
