# Task 13 – Responsible AI Checks

**Project:** AI Medical Report Explainer  
**Context:** Academic prototype for explaining fictional medical reports  
**Assessment status:** Design and code-level checks documented; no independent clinical, legal, fairness, or security audit has been completed.

## 1. Purpose and Intended Use

The system is intended to help users understand selected medical-report terminology through plain-language explanations. It is an educational prototype, not a diagnostic system, medical device, treatment recommender, or substitute for a qualified healthcare professional.

The project brief asks the team to consider bias, privacy/GDPR, robustness, mitigations for S1 versus S2, and disclosure of generative-AI use.

## 2. Responsible AI Checklist

| Area | Existing measure / evidence | Status and remaining limitation |
|---|---|---|
| Intended-use boundary | README, AI prompts, and interface disclaimers state that the tool does not diagnose or recommend treatment | Implemented in project materials; user comprehension has not been formally evaluated |
| Human oversight | Users are encouraged to discuss reports with a qualified healthcare professional | Guidance present; no clinician validation or formal human-review workflow |
| Privacy notice | Application informs users that report text sent for explanation is processed by an external Gemini service | Documented; the team should re-check the live interface and provider terms before any broader use |
| Data minimisation | Project dataset contains six fictional synthetic reports; project instructs users not to enter real patient information | Synthetic test data documented; real patient data must not be used for demonstrations |
| Local storage | Saved reports are stored locally in SQLite only when the user chooses to save an analysis; users can view and delete saved records | Implemented in prototype; local database is not production healthcare storage |
| Secret management | Gemini API key is read from `.env`; `.env` is excluded from Git | Implemented in code/repository configuration; verify no key was committed previously |
| Password handling | `auth.py` uses PBKDF2-HMAC-SHA256 with random salts and 600,000 iterations | Code-level safeguard; no independent security audit |
| Login protection | Failed attempts are limited and a temporary lockout is implemented | Code-level safeguard; not a full security assessment |
| SQL handling | Database operations use parameterized SQL statements | Code-level safeguard; does not establish overall application security |
| Fairness and bias | Dataset card records that synthetic examples may not represent all specialties, languages, report formats, or populations | Risk acknowledged; no quantitative bias/fairness evaluation has been conducted |
| Robustness | Basic readability heuristics, missing/unreadable markers, and source-quotation presence checks exist | Partial safeguards; false positives/negatives and semantic grounding remain possible |
| Transparency | The system displays the original report and requests source references for generated claims | Helpful transparency feature; quotations may not logically support claims |
| Reliability | Six synthetic reports are frozen for evaluation; baseline results are documented | Baseline tested; complete Gemini evaluation on the same six reports remains pending |
| External AI disclosure | Gemini use is described in the README and AI approach documentation | Documented; model/provider behaviour and data-processing terms should be checked for the deployment context |

## 3. Privacy and GDPR Considerations

The current project documentation and implementation indicate:

- Report text selected for AI explanation is sent to the external Gemini AI service.
- Saved reports are stored locally in `users.db` when a user explicitly saves an analysis.
- A saved record includes the report title, original report text, AI analysis, timestamp, and associated username.
- The application provides a privacy notice and advises against entering real patient details or confidential medical records.

For this academic prototype, use only fictional or synthetic data. Do not upload real patient records to the public repository or use them in demonstrations.

The project has not established GDPR compliance. Before any use involving real personal or health data, the responsible organisation would need to assess the applicable legal basis, transparency, data minimisation, retention/deletion, processor arrangements, international transfers, access controls, and security obligations. This document is a project risk check, not legal certification.

## 4. Bias and Fairness

The dataset contains six synthetic reports across laboratory, imaging, consultation, and incomplete-report examples. It is too small and narrow to establish that the system performs fairly across:
- different medical specialties;
- different report-writing styles and abbreviations;
- languages and regional terminology;
- different document layouts and quality levels;
- diverse user literacy and accessibility needs.

No fairness metric or subgroup performance result is currently available. The project should describe bias as an acknowledged risk, not as a problem proven absent.

## 5. Robustness and Reliability

Current safeguards include:
- empty and very short input checks;
- selected unreadable/corrupted-text heuristics;
- warnings for missing or unreadable markers;
- instructions to preserve values and units;
- a check that source quotations appear in the original report;
- display of the original report alongside the generated explanation.

These safeguards are limited. The readability check is heuristic-based. The source quotation check validates textual presence only, not semantic entailment. Gemini may still omit, misinterpret, or add information. PDF extraction is limited to extractable text; scanned/image-only PDFs are not supported.

## 6. Safety Mitigations in S1 and Proposed S2 Work

### S1 – Current prototype

- Use synthetic reports only.
- State clearly that the tool is educational and not for diagnosis or treatment.
- Do not provide medication or treatment recommendations.
- Identify missing or unreadable information rather than guessing.
- Show the original report and source references.
- Warn that AI output may contain errors.
- Keep API keys and local user databases out of the public repository.
- Require human review before treating any explanation as reliable.

### S2 – Recommended future work

- Conduct a structured security and privacy review before considering real data.
- Review provider data-processing terms and retention settings for the intended deployment.
- Expand synthetic evaluation coverage across specialties, formats, and language variants.
- Introduce human-reviewed reference annotations and systematic factuality/source-support scoring.
- Add stronger monitoring for changed values, units, negations, and unsupported claims.
- Conduct accessibility and user-comprehension testing.
- Obtain appropriate clinical, legal, and data-protection review before any real-world healthcare use.

## 7. GenAI Use Disclosure

The project uses Google Gemini through the Google GenAI SDK to generate plain-language explanations of supplied report text. The application also uses a deterministic glossary-based baseline and local rule-based checks. The AI component is generative and its output may be inaccurate; it is not presented as a clinical decision.

## 8. Overall Assessment

The project includes several appropriate S1 safeguards: synthetic-only evaluation data, an intended-use boundary, a privacy notice, no-diagnosis/no-treatment prompt instructions, local secret handling, and limited source/readability checks.

However, these safeguards do not establish clinical safety, GDPR compliance, fairness, or production security. The prototype should remain limited to academic demonstrations using fictional reports. Any broader use requires further evaluation and specialist review.
