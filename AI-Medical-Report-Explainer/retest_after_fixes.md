# Task 16 — Retest After Fixes

**Project:** AI Medical Report Explainer  
**Evidence reviewed:** `retest1.pdf` (7 pages) and `retest2.pdf` (5 pages)  
**Test inputs shown:** `03_unreadable_report.txt` and `02_empty_report.txt`

## 1. Retest objective
The retest checks how the current application handles an unreadable/corrupted synthetic report and an empty uploaded file. The results below are based only on the supplied screenshots.

## 2. Retest results

| Test scenario | Expected behaviour | Observed behaviour | Result |
|---|---|---|---|
| Unreadable/corrupted report (`03_unreadable_report.txt`) | The application should identify that the source is corrupted and avoid presenting unreadable values as confirmed medical results. | The AI summary explicitly identifies the document as a synthetic/corrupted test file and states that readable numerical results are unavailable. The AI key-information section qualifies the WBC and glucose values as unreadable/corrupted. | **PASS — AI handling** |
| Unreadable/corrupted report — baseline glossary | The baseline should avoid presenting a term match as a valid result when its source is corrupted. | The baseline glossary still displays a general glucose definition and shows the corrupted source string. The baseline key-information section also displays the corrupted glucose text. | **PARTIAL — limitation visible** |
| Empty uploaded file (`02_empty_report.txt`) | The application should detect an empty selected file and inform the user. | The interface displays the message: “The selected input is empty. Please provide a report using the selected input method.” | **PASS — empty-input warning** |

## 3. Detailed observations

### 3.1 Unreadable/corrupted report
The uploaded synthetic test contains damaged characters and unreadable text. The report completeness checklist marks several fields as “Not detected”, while test details and measurement units are detected. The AI-generated summary explains that the file is not a genuine patient record and that no readable numerical results or medical interpretations can be obtained from it. The AI output also labels the relevant WBC and glucose values as unreadable/corrupted and provides missing-information notes and questions to discuss with a healthcare professional.

The baseline glossary still recognises the word “glucose” and displays its general definition. Its source sentence and key-information value remain corrupted. This demonstrates that the AI explanation path handles this example more cautiously than the baseline glossary path.

### 3.2 Empty uploaded file
The second screenshot set shows `02_empty_report.txt` selected with a displayed size of 0.0 B. After the user selects “Explain Medical Report”, the application presents a clear empty-input warning. This confirms that the empty-file validation message is displayed.

**Screenshot-state note:** In the same screenshot set, the lower “Original Medical Report” area still shows the earlier `03_unreadable_report.txt` content. Therefore, the evidence is used to confirm the empty-input warning only; it is not interpreted as a fresh analysis of an empty report.

## 4. Overall retest conclusion
The supplied retest evidence shows that:
- The AI explanation identifies the corrupted synthetic report and avoids treating its unreadable values as confirmed results.
- The baseline glossary and baseline key-information sections still expose corrupted source text.
- The application displays a clear warning when an empty file is selected.

These results describe the two retest scenarios evidenced in the supplied screenshots. They do not represent clinical validation or a claim that the application is suitable for diagnosis or treatment.

## 5. Evidence index
- `retest1.pdf`, pp. 1–3: uploaded corrupted report, completeness checklist, baseline glossary and baseline key information.
- `retest1.pdf`, pp. 4–7: AI summary, medical terms, key information, missing information, questions for a doctor, source reference and safety notice.
- `retest2.pdf`, p. 1: empty file selected (0.0 B) and empty-input warning displayed.
- `retest2.pdf`, pp. 2–5: report/checklist and explanation interface visible in the same session.
