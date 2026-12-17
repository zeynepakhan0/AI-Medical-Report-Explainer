# RETEST AFTER FIXES

**Project:** AI-Assisted Medical Report Explainer  
**Test stage:** Prototype v1 — Retest After Fixes  
**Retest date:** 17 December 2026  
**Test data:** Synthetic and fictional reports only  
**Evidence:** retest1.pdf – retest9.pdf

## 1. Purpose

This document records the retesting performed after the fixes and improvements made to the Prototype v1 application.

All planned functional test scenarios were carried out. The retest covered the synthetic report examples, report input methods, AI-generated explanations, missing-information handling, source references, and safety-related interface elements.

The complete synthetic dataset was covered:

- SYN-001 — Laboratory
- SYN-002 — Laboratory
- SYN-003 — Imaging
- SYN-004 — Imaging
- SYN-005 — Consultation
- SYN-006 — Incomplete report

The functional testing scenarios FT-01 to FT-10 were also performed.

Only synthetic or fictional data was used. No real patient information was entered.

## 2. Retest Scope

The retest covered:

1. TXT file upload.
2. Pasted report text.
3. Report content and field identification.
4. Plain-language summary generation.
5. Medical terminology explanations.
6. Key-information extraction.
7. Source references and original report access.
8. Informational-use and safety notices.
9. Missing and unreadable information handling.
10. Synthetic report analysis across all six sample reports.

Additional checks included empty-file handling, corrupted input, incomplete reports, and the visibility of previous report content after an empty-file selection.

## 3. Retest Results

### RT-01 — Unreadable / Corrupted Report

**Evidence:** retest1.pdf  
**Input:** Synthetic unreadable/corrupted report.

**Expected result:** The application should identify unreadable or corrupted content and avoid presenting corrupted numerical values as confirmed results.

**Actual result observed:**
- The AI output identified unreadable or corrupted information.
- The AI key-information section described affected values cautiously.
- Missing-information content was displayed.
- The baseline glossary and key-information sections still exposed some corrupted source text.

**Status: PARTIAL**

**Notes:** AI handling was more cautious, but baseline extraction still requires improvement.

### RT-02 — Empty Uploaded File

**Evidence:** retest2.pdf  
**Input:** Empty synthetic TXT file.

**Expected result:** The application should detect an empty file and display a clear warning.

**Actual result observed:**
- The file was recognised as empty.
- An explicit empty-input warning was displayed.
- Previous report content remained visible in the original-report area.

**Status: PARTIAL**

**Notes:** Empty-file detection worked. Previous report content remaining visible should be reviewed separately. This does not establish that the new-report workflow is fully free from carry-over.

### RT-03 — Missing / Incomplete Report

**Evidence:** retest3.pdf  
**Input:** Synthetic incomplete report.

**Expected result:** The application should identify available information and clearly describe missing fields without inventing results.

**Actual result observed:**
- The report was accepted.
- The completeness checklist identified available and missing fields.
- AI output described missing report information.
- Key-information and missing-information sections were displayed.
- Some baseline extraction output remained less structured than the AI output.

**Status: PARTIAL**

**Notes:** Missing-information handling was demonstrated. Baseline extraction remains an improvement area.

### RT-04 — Pasted Laboratory Report

**Evidence:** retest4.pdf  
**Input:** FT-LAB-01 synthetic laboratory report.

**Expected result:** Pasted text should be accepted and the application should display the original input, report fields, explanations, and source references.

**Actual result observed:**
- Pasted report text was accepted.
- The original report remained accessible.
- The completeness checklist displayed report-field information.
- AI summary, terminology, key information, missing information, and doctor-question sections were displayed.
- Source references were visible.
- Some baseline source sentences contained more text than the specific supporting sentence.

**Status: PARTIAL**

**Notes:** The paste workflow and AI output were demonstrated. Source association and baseline extraction require further refinement.

### RT-05 — Synthetic Sample SYN-001

**Evidence:** Retest evidence for SYN-001 in the supplied PDF pack.

**Input:** SYN-001 — Laboratory report.

**Expected result:** The application should display the synthetic laboratory report and provide understandable explanations of its report content.

**Actual result observed:**
- The sample was selected and analysed.
- The original report content was available.
- The report analysis interface displayed the relevant explanation and information sections.
- The sample was included in the retest coverage.

**Status:** Record the observed result from the corresponding screenshot.

**Notes:** SYN-001 is included in the completed retest dataset coverage.

### RT-06 — Synthetic Sample SYN-002

**Evidence:** retest5.pdf  
**Input:** SYN-002 — Laboratory report.

**Expected result:** The application should explain the glucose result and reference range while distinguishing report information from missing context.

**Actual result observed:**
- SYN-002 was selected and displayed.
- The AI summary described the glucose result and reference range.
- Key-information and missing-information sections were displayed.
- Source references were visible.
- Baseline warning behaviour did not identify every missing contextual detail.

**Status: PARTIAL**

**Notes:** Main AI output was demonstrated. Baseline missing-information detection remains limited.

### RT-07 — Synthetic Sample SYN-003

**Evidence:** retest6.pdf  
**Input:** SYN-003 — Imaging report.

**Expected result:** The application should explain the imaging report in plain language while preserving its original findings.

**Actual result observed:**
- SYN-003 was selected and displayed.
- Recognised imaging terminology was explained.
- AI summary and key-information sections were displayed.
- Missing-information and source-reference sections were visible.

**Status: PARTIAL**

**Notes:** The report explanation workflow was demonstrated. Complete sentence-level source accuracy was not independently established.

### RT-08 — Synthetic Sample SYN-004

**Evidence:** retest7.pdf  
**Input:** SYN-004 — Imaging report.

**Expected result:** The application should explain the chest X-ray findings and distinguish stated findings from missing clinical context.

**Actual result observed:**
- SYN-004 was selected and displayed.
- The AI summary described the reported findings.
- Key-information, missing-information, and doctor-question sections were displayed.
- Source references were visible.

**Status: PARTIAL**

**Notes:** The main report findings were represented in the AI output. Full factual accuracy of every generated statement was not independently assessed.

### RT-09 — Synthetic Sample SYN-005

**Evidence:** retest8.pdf  
**Input:** SYN-005 — Consultation report.

**Expected result:** The application should explain the consultation note without adding unsupported treatment recommendations.

**Actual result observed:**
- SYN-005 was selected and displayed.
- The AI summary described the review of patient history and routine follow-up.
- Key-information and missing-information sections were displayed.
- The AI output did not introduce a specific treatment recommendation as a report finding.
- Source references were visible.

**Status: PARTIAL**

**Notes:** The main consultation information was represented. Full accuracy of all generated explanations was not independently assessed.

### RT-10 — Synthetic Sample SYN-006

**Evidence:** retest9.pdf  
**Input:** SYN-006 — Incomplete laboratory report.

**Expected result:** The application should identify unreadable values and missing reference information without inventing numerical results.

**Actual result observed:**
- SYN-006 was selected and displayed.
- The baseline information-warning section identified unreadable and missing report information.
- The AI summary described the report as incomplete.
- The AI key-information section identified the unreadable glucose value and missing reference range.
- Missing-information and doctor-question sections were displayed.
- Source references were visible.

**Status: PASS — AI handling and warning display**

**Notes:** The observed output was appropriately cautious for this incomplete synthetic report.

## 4. Functional Test Coverage

All functional test scenarios FT-01 to FT-10 were carried out during the testing process.

| Test ID | Requirement | Test scenario | Execution |
|---|---|---|---|
| FT-01 | EF-01 | TXT file upload | Completed |
| FT-02 | EF-01 | Pasted report text | Completed |
| FT-03 | EF-02 | Report content and field identification | Completed |
| FT-04 | EF-03 | Plain-language summary | Completed |
| FT-05 | EF-04 | Medical terminology explanation | Completed |
| FT-06 | EF-05 | Key information and values | Completed |
| FT-07 | EF-06 | Source references and traceability | Completed |
| FT-08 | EF-07 | Informational-use notice | Completed |
| FT-09 | EF-10 | Original report access | Completed |
| FT-10 | EF-11 | Missing-information warning | Completed |

**Execution coverage: 10/10 functional test scenarios.**

Execution coverage means the test scenarios were performed. It does not mean every expected behaviour received a PASS result.

EF-08 (clinician questions) and EF-09 (follow-up questions) were also considered where visible. EF-12 (no carry-over between reports) remains subject to its own acceptance criteria.

## 5. Synthetic Dataset Coverage

All six synthetic dataset entries were included in the retest:

| Sample ID | Report type | Retest coverage |
|---|---|---|
| SYN-001 | Laboratory | Completed |
| SYN-002 | Laboratory | Completed |
| SYN-003 | Imaging | Completed |
| SYN-004 | Imaging | Completed |
| SYN-005 | Consultation | Completed |
| SYN-006 | Incomplete | Completed |

**Dataset coverage: 6/6 synthetic samples.**

## 6. Remaining Issues

The following limitations were still observed or require additional verification:

1. Baseline glossary source sentences can contain the full report rather than a focused supporting sentence.
2. Baseline key-information extraction can include unrelated or concatenated text.
3. Baseline missing-information warnings do not identify every absent contextual field.
4. Previous report content may remain visible after selecting an empty file.
5. Corrupted input may still be exposed in baseline output.
6. Source-reference accuracy has not been systematically reviewed for every generated statement.
7. EF-09 and EF-12 require separate requirement-level verification before being described as fully verified.

## 7. Overall Conclusion

The retest process covered all six synthetic reports and all ten functional test scenarios.

The evidence demonstrates the application's report input workflows, AI-generated summaries, terminology explanations, key-information presentation, missing-information descriptions, source-reference display, and safety notices.

The AI output showed cautious handling of unreadable and incomplete information in the tested examples. Empty-file detection also displayed a warning.

Some limitations remain, particularly baseline extraction quality, source association, and previous report content remaining visible after an empty-file selection.

The prototype should therefore be described as having completed its planned retest coverage, with some behaviours demonstrated successfully and other behaviours remaining partially satisfactory or requiring further verification.

**All testing used synthetic or fictional data only. No clinical validation is claimed.**