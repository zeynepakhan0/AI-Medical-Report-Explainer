# AI Medical Report Explainer

## Project Overview

The AI Medical Report Explainer is a web-based academic prototype designed to help patients and caregivers understand medical reports through plain-language explanations.

The project combines a glossary-based baseline with a Gemini-powered explanation component. It also provides a report completeness checklist and source references intended to help users compare explanations with the original report.

The system is for educational and informational purposes only. It does not diagnose medical conditions or recommend treatments or medications.

## Main Features

- User registration and login.
- Password hashing using PBKDF2-HMAC-SHA256 with random salts.
- Failed-login attempt limits and temporary account lockout.
- Three mutually exclusive report input methods:
  - Select a synthetic sample report.
  - Upload a TXT or text-based PDF file.
  - Paste report text.
- Glossary-based medical terminology explanations.
- Gemini-powered plain-language explanations.
- Key information and missing-information sections.
- Questions users may discuss with healthcare professionals.
- Source references to the original report.
- Rule-based report completeness checklist.
- Save, view, and delete analysis results using a local SQLite database.
- Basic text-readability checks.
- Verification of Gemini source quotations against the original report text.
- Warnings for source quotations that cannot be verified.

## Report Input and File Support

Users can select one input method at a time:

1. **Synthetic Sample:** Select a fictional report from `data/synthetic_reports.json`.
2. **Upload File:** Upload a `.txt` file or a text-based `.pdf` file.
3. **Paste Text:** Paste report text into the text area.

Only the selected input method is used for analysis.

PDF text extraction is handled using the `pypdf` library. Scanned or image-only PDFs are not supported because OCR is not implemented.

## Technologies

- Python
- Streamlit
- Google GenAI SDK
- Gemini
- SQLite
- JSON
- pypdf
- python-dotenv

## Project Structure

```text
AI-Medical-Report-Explainer/
│
├── __pycache__/                 # Automatically generated Python cache
├── .venv/                       # Local virtual environment
│
├── ai/
│   └── ai_poc.py
│
├── baseline/
│   └── baseline.py
│
├── data/
│   ├── DATA_CARD.md
│   └── synthetic_reports.json
│
├── evaluation/
│   ├── dataset_freeze_record.md
│   └── frozen_test_set.json
│
├── Functional_Testing_Synthetic_Sample_.../
│   ├── 01_lab_report.txt
│   ├── 02_imaging_report.txt
│   ├── 03_consultation_report.txt
│   ├── 04_paste_into_app.txt
│   ├── 05_functional_test_checklist.txt
│   └── 06_fifth_synthetic_report.txt
│
├── Missing_Empty_Unreadable_Test_Sample_.../
│   ├── 01_incomplete_report_missing_fields.txt
│   ├── 02_empty_report.txt
│   └── 03_unreadable_report.txt
│
├── results/
│   ├── ai_poc_results.md
│   ├── baseline_results.md
│   └── task10_integration_results.md
│
├── .env                       # Local API key configuration
├── .env.example
├── .gitignore
├── AI_Approach.md
├── app.py
├── app_v1_backup.py
├── auth.py
├── check_env.py
├── ETHICS_AND_PRIVACY.md
├── glossary.py
├── LIMITATIONS_AND_FUTURE_WORK.md
├── README.md
├── requirements.txt
├── test_gemini.py
└── users.db                   # Local SQLite database
```

The `.venv`, `__pycache__`, `.env`, and `users.db` entries are local/generated files. They should not be included in a public project ZIP or repository.

## Installation and Setup

### Requirements

- Python 3 installed on your computer.
- A valid Gemini API key.
- The project files downloaded to your computer.

### 1. Open the project folder

Open Terminal (macOS/Linux) or PowerShell (Windows) inside the project directory.

### 2. Create a virtual environment

**macOS / Linux:**

```bash
python3 -m venv .venv
```

**Windows:**

```powershell
py -m venv .venv
```

### 3. Install dependencies

**macOS / Linux:**

```bash
./.venv/bin/python -m pip install --upgrade pip
./.venv/bin/python -m pip install -r requirements.txt
```

**Windows:**

```powershell
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

### 4. Configure the Gemini API key

Create a file named `.env` in the project root and add:

```text
GEMINI_API_KEY=your_api_key_here
```

Each team member should use their own valid Gemini API key.

Do not upload or share your `.env` file or commit API keys to GitHub.

### 5. Run the application

**macOS / Linux:**

```bash
./.venv/bin/python -m streamlit run app.py
```

**Windows:**

```powershell
.\.venv\Scripts\python.exe -m streamlit run app.py
```

The application will open in your browser.

After the initial installation, dependencies do not need to be installed again. Use the relevant run command whenever you reopen the project.

## Run the Baseline

To run the glossary-based baseline:

**macOS / Linux:**

```bash
./.venv/bin/python baseline/baseline.py
```

**Windows:**

```powershell
.\.venv\Scripts\python.exe baseline/baseline.py
```

Check the `results` folder for the recorded baseline results.

## Main Application Workflow

1. The user creates an account or logs in.
2. The user chooses one report input method.
3. The application reads the selected report.
4. The readability check examines the input text.
5. The glossary-based baseline identifies supported terms.
6. The completeness checklist checks selected text patterns.
7. Gemini generates a plain-language explanation.
8. Source quotations are checked against the original report text.
9. The application displays the original report and generated results.
10. The user can save the report and analysis.
11. The user can access saved records from My Saved Reports.

## Evaluation and Current Results

The baseline evaluation recorded:

- 15 expected terms.
- 14 terms explained.
- 1 expected term not covered.
- 93.3% terminology coverage.

This metric represents terminology coverage only. It does not establish medical accuracy.

The initial AI proof of concept used a separate synthetic glucose-report example. The documented Gemini integration test used a synthetic laboratory report identified as FT-LAB-01.

A complete Gemini evaluation across all six frozen synthetic reports is still pending.

## Known Limitations

- The dataset contains only six fictional synthetic reports.
- AI-generated explanations may contain errors or unsupported statements.
- Prompt instructions cannot guarantee source consistency.
- Source references require manual verification.
- The glossary covers a limited number of medical terms.
- The completeness checklist uses basic text-pattern matching.
- Scanned/image-only PDFs are not supported.
- Text-readability detection uses basic heuristics.
- Source quotation verification checks whether quoted text appears in the original report, but does not guarantee that it logically supports the explanation.
- The prototype has not been validated for clinical use.
- The authentication and local database implementation have not undergone independent security testing.

## Privacy and Security

This is an academic prototype. Use synthetic or fictional reports only.

Do not enter real patient names, identification numbers, contact details, or medical records.

Report text submitted for Gemini explanation is sent to an external AI service for processing.

Saved reports are stored in the local SQLite database when the user chooses to save an analysis.

Before sharing the project:

- Do not include `.env`.
- Do not include `users.db`.
- Keep API keys private.
- Use `.env.example` as the configuration template.
- Use synthetic data only.

The `.gitignore` file does not automatically remove files already tracked by Git or prevent them from being included in a manually created ZIP archive.
