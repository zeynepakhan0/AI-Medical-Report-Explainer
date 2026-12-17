
# AI Approach

## 1. Implemented Approach

The AI Medical Report Explainer is a web-based academic prototype designed to help patients and caregivers understand medical report terminology in plain language.

The system combines:
- A glossary-based baseline.
- A Gemini-powered report explanation component.
- A report completeness checklist based on text-pattern detection.
- Source references intended to connect explanations to the original report.
- User authentication and locally saved report results.

The application is developed using Python and Streamlit. The AI component uses the Google GenAI SDK and the Gemini model configured in the application.

The system is an educational explanation tool. It is not designed to diagnose medical conditions, recommend treatments, or replace healthcare professionals.

## 2. Report Input

The application provides three mutually exclusive report input methods:

1. **Synthetic Sample:** The user selects one of the fictional reports in the project dataset.
2. **Upload File:** The user uploads a TXT file or a text-based PDF file.
3. **Paste Text:** The user pastes report text into the text area.

Only the selected input method is used for analysis. Text left in another input method is not combined with the selected report.

### PDF Support

PDF text is extracted using the `pypdf` library.

The application supports PDFs that contain extractable text. Scanned or image-only PDFs are not supported because OCR is not included in this prototype.

Extracted PDF text is processed in the same way as text pasted into the application or read from a TXT file.

## 3. Expected AI Output

The Gemini component is prompted to provide six sections:

1. **Simple Summary:** A plain-language explanation of the report.
2. **Medical Terms:** Explanations of important terminology.
3. **Key Information:** Values and findings explicitly stated in the report.
4. **Missing Information:** Information that appears missing, incomplete, or unreadable.
5. **Questions for a Doctor:** Questions that users may discuss with a healthcare professional.
6. **Source References:** Original report sentences intended to support key findings and terminology explanations.

The AI is instructed not to diagnose, recommend medication or treatment, invent findings, or change numerical values.

These instructions guide the model but do not guarantee that every generated statement is accurate or supported by the report. Source references must therefore be reviewed during evaluation.

## 4. Grounding Strategy

The application sends the report text to Gemini together with a prompt that instructs the model to use information supported by the supplied report.

The prompt also asks the model to:
- Copy supporting source sentences exactly.
- Avoid inventing source quotations.
- State when no direct supporting sentence is found.
- Distinguish report information from general terminology explanations.
- Identify missing or unreadable information instead of guessing.

The application displays the original report alongside the generated explanation so that users can compare them.

This is a prompt-based grounding approach. The project does not currently implement retrieval-augmented generation (RAG), a vector database, or external medical-reference retrieval.

Prompt instructions and displayed quotations do not prove that the explanation is factually correct. Manual source-consistency evaluation is required.

### Source Reference Verification

The application performs an additional verification step on Gemini-generated source quotations. Quotations presented under the "Source from original report" label are checked against the original report text. Whitespace differences are ignored, but the quoted wording must otherwise match the source text. Quotations that cannot be found are replaced with a warning indicating that the source quotation could not be verified.

This check verifies the presence of quoted text only. It does not prove that the quotation logically supports the AI explanation or that every AI-generated statement is factually correct. Manual factual accuracy and source-consistency evaluation remains necessary.

### Basic Text Readability Check

Before analysis, the application performs basic text-quality checks. These include empty or very short input, explicit unreadable markers, invalid replacement characters, excessive symbols, control characters, repeated characters, and some patterns associated with unreadable text.

If the input fails these checks, the application stops the analysis and asks the user to provide readable text.

This is a heuristic text-quality check. It does not guarantee detection of every corrupted or meaningless input and does not assess clinical completeness.

## 5. Baseline Method

The baseline uses a predefined glossary stored in `glossary.py`.

The application searches the report text for glossary terms. When a term is found, the baseline displays:
- The matched medical term.
- Its predefined plain-language explanation.
- A sentence from the original report containing that term, when available.

The baseline also checks for selected warning phrases, including:
- `[unreadable]`
- `not provided`
- `missing`

The baseline is deterministic and does not use a generative AI model.

The same glossary is imported by the application and the baseline script to keep terminology definitions consistent.

## 6. Dataset and Current Evaluation Status

The project dataset contains six fictional synthetic reports, identified as SYN-001 to SYN-006.

The examples cover laboratory, imaging, consultation, and incomplete or unreadable report scenarios.

The dataset is intended for academic testing. It does not contain real patient records.

### Baseline Evaluation

The baseline was evaluated using the six synthetic reports.

The recorded baseline results include:
- 15 expected terms.
- 14 terms explained.
- 1 expected term not covered.
- Terminology coverage of 93.3%.

This figure measures terminology coverage only. It does not measure clinical accuracy, factual correctness, or user understanding.

### AI Evaluation Status

The initial AI proof of concept used a separate synthetic glucose-report example.

The documented Gemini integration test used a synthetic laboratory report identified as FT-LAB-01.

A complete Gemini evaluation across all six frozen evaluation reports is still pending. The initial proof-of-concept and integration tests should not be described as a completed six-report AI evaluation.

The planned comparison should examine:
- Terminology coverage.
- Factual accuracy.
- Source consistency.
- Unsupported or invented information.
- Identification of missing or unreadable information.
- Output clarity and usability.

The report completeness checklist also requires its planned test cases to be executed and documented before its performance can be claimed.

## 7. Saved Reports

Logged-in users can save an analysis through the application interface.

A saved record contains:
- The report title.
- The original report text.
- The analysis result.
- The creation date and time.
- The username associated with the record.

Saved reports are stored in the local SQLite database `users.db`.

Users can open their own saved reports from the **My Saved Reports** section and delete records from their account.

The application uses the logged-in username when retrieving and deleting saved records. This is an academic prototype implementation, not a production-grade medical-record storage system.

Users should only save synthetic or fictional reports during project testing.

## 8. Report Completeness Checklist

The application includes a rule-based checklist that searches for selected text patterns.

The checklist can report:
- Detected.
- Not detected.
- Not assessed for this report type.

The checks cover selected information such as report type, report date, test or examination details, measurement units, reference ranges, findings, and conclusions.

The checklist does not determine whether a report is clinically complete, medically correct, or appropriate for a particular patient.

A field marked "Not detected" means only that the relevant text pattern was not found.

## 9. Safety, Privacy, and Limitations

The application includes the following boundaries:
- It does not provide diagnoses.
- It does not recommend medication or treatment.
- It encourages users to discuss reports with healthcare professionals.
- It warns that AI-generated explanations may contain errors.
- It instructs users to use synthetic data only.
- It informs users that report text submitted for AI explanation is sent to an external AI service.

The application has several limitations:
- The synthetic dataset is small and fictional.
- Gemini output may contain unsupported or inaccurate statements.
- Prompt-based grounding cannot guarantee factual accuracy.
- Source quotations require manual checking.
- The glossary covers only a limited set of terms.
- The checklist uses basic text-pattern matching.
- PDF support is limited to extractable text; scanned PDFs are not supported.
- The authentication and local database implementation have not undergone independent security testing.
- The prototype has not been validated for clinical use.

The project is an academic prototype for explaining report text. It is not a medical device or a substitute for professional medical advice.
