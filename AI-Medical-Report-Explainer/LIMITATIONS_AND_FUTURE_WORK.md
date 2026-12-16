# Limitations and Future Work

## 1. Current Prototype Scope

The AI Medical Report Explainer is an academic prototype designed to help patients and caregivers understand selected medical report terminology through plain-language explanations.

The current application combines:

- A glossary-based baseline.
- A Gemini-powered medical report explanation component.
- A rule-based report completeness checklist.
- Source references intended to connect explanations to the original report.
- User registration and login.
- A local saved-reports feature.

The application provides three mutually exclusive report input methods:

1. Synthetic Sample: The user selects a fictional report from the project dataset.
2. Upload File: The user uploads a TXT file or a text-based PDF file.
3. Paste Text: The user enters report text manually.

Only the selected input method is intended to provide the report used for analysis.

The application supports PDF text extraction using the `pypdf` library. Scanned or image-only PDFs are not supported because OCR is not included in the current prototype.

Users can optionally save their analysis results. Saved records contain the report title, original report text, analysis result, creation timestamp, and associated username. These records are stored in the local SQLite database (`users.db`) and can be accessed or deleted through the My Saved Reports section.

The application is intended for educational use with synthetic or fictional reports only. Report text submitted for Gemini explanation is sent to an external AI provider for processing.

## 2. Current Limitations

### 2.1 Report Input and File Processing

- PDF support is limited to files containing extractable text.
- Scanned or image-only PDFs are not supported because OCR is not implemented.
- PDF extraction may not preserve the original document layout, tables, columns, or reading order.
- Complex formatting, handwritten content, embedded images, and unusual character encodings may not be extracted correctly.
- The new input-selection and file-handling features in Prototype v2.2 have not yet completed functional retesting.

### 2.2 Report Completeness Checklist

The report completeness checklist uses regular expressions and predefined text patterns to identify selected information in a report.

Its limitations include:

- It may fail to identify equivalent wording, abbreviations, spelling variations, or unfamiliar units.
- It may detect a matching word or number even when it appears in an unrelated context.
- The report-type detection is based on keywords and may misclassify unfamiliar reports.
- It does not determine whether a particular field is clinically required.
- It does not verify the correctness or clinical significance of detected values.

A status of "Not detected" means only that the configured text pattern was not found. It does not mean that the report is medically incomplete or incorrect. Similarly, "Detected" does not confirm that the information is accurate.

### 2.3 AI Explanation and Source Grounding

- Gemini may generate inaccurate, incomplete, or unsupported statements.
- Prompt instructions cannot guarantee that every explanation is supported by the original report.
- Source quotations may be inaccurate or incorrectly associated with an explanation.
- Numerical values, units, and findings require comparison with the original report.
- The glossary contains a limited number of predefined medical terms.
- The current implementation does not use Retrieval-Augmented Generation (RAG), a vector database, or external medical-reference retrieval.
- The synthetic dataset is small and cannot represent the full variety of real-world medical reports.
- Text-readability detection is heuristic-based and may produce false positives or fail to detect some corrupted text.
- Source quotation verification checks textual presence but does not establish semantic support or factual correctness.
- The system still requires manual review of AI-generated explanations and source consistency.

### 2.4 Authentication and Saved Reports

- Saved reports are stored in a local SQLite database on the machine running the application.
- The current implementation is intended for academic demonstration rather than production healthcare-record storage.
- The authentication and saved-report functions have not undergone independent security testing.
- The application does not provide production-grade encryption at rest, multi-factor authentication, or a complete account recovery system.
- The saved-report functionality and account separation in Prototype v2.2 still require functional retesting.
- Users should not store real or confidential patient information in the application.

## 3. Evaluation Status

The previously documented functional and missing, empty, and unreadable report tests relate to Prototype v1. These results are historical and must not be interpreted as validation results for Prototype v2.2.

Prototype v2.2 introduces mutually exclusive input methods, TXT and PDF file handling, and saved-report functionality. Testing of these new features has not yet started.

Therefore, the new-version tests must remain marked as **NOT YET TESTED** until the team executes the tests and records supporting evidence.

The baseline terminology coverage result measures glossary coverage only. It does not establish medical accuracy, factual correctness, or user comprehension.

The initial AI proof-of-concept test and the documented Gemini integration test also do not represent a complete AI evaluation across all six frozen synthetic reports.

## 4. Future Work

The following improvements are outside the current prototype scope or require additional development beyond the implemented features.

### 4.1 Document Processing

- OCR support for scanned or image-only PDF documents.
- More reliable extraction from complex tables and multi-column layouts.
- Improved handling of embedded report images and unusual document formatting.
- Evaluation of additional document formats, such as DOCX, if required.

### 4.2 AI Quality and Grounding

- Evaluation using a larger and more diverse synthetic dataset.
- More systematic verification of AI-generated statements against the original report.
- Improved detection of unsupported claims and inaccurate source quotations.
- Evaluation of additional languages and medical report formats.
- Further analysis of numerical-value and unit consistency.

### 4.3 Usability and Accessibility

- Further usability evaluation with a wider range of participants.
- Improved accessibility and support for users with different levels of digital literacy.
- Clearer presentation of medical terminology, findings, and source references.

### 4.4 Security, Privacy, and Deployment

- Independent security assessment and penetration testing.
- A formal privacy and data-retention review before any use beyond synthetic demonstrations.
- Assessment of stronger account protection, including multi-factor authentication and account recovery.
- Appropriate encryption and secure deployment architecture for any future real-world implementation.
- Legal, regulatory, and clinical review before considering deployment in a healthcare environment.

## 5. Intended Use Boundary

The AI Medical Report Explainer remains an academic information prototype.

It is not a medical device, diagnostic system, treatment recommendation tool, or replacement for a qualified healthcare professional.

All project demonstrations and evaluations should use synthetic or fictional medical reports. The application must not be used to make medical decisions.