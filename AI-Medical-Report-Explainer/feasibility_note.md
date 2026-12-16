# Task 18 — Feasibility Note

**Project:** AI Medical Report Explainer  
**Assessment stage:** Semester 1 academic proof of concept  
**Evidence basis:** Requirements Specification, existing prototype documentation, historical validation report, and supplied retest screenshots

## 1. Executive summary
The project is **technically feasible as an academic prototype**: a Streamlit application, Python processing, local persistence, and a Gemini API integration are evidenced in the project artefacts. The current evidence does **not** establish feasibility for clinical deployment or use with identifiable patient records. Further work is required in input validation, source traceability, factual evaluation, privacy/security assurance, and user testing.

## 2. Technical feasibility
**Assessment: Feasible for a controlled PoC; conditional for a more reliable prototype.**

- The project uses a conventional Python/Streamlit web interface.
- The prototype accepts report text/files and displays original content and explanatory sections.
- Gemini-powered output is visible in the supplied retest evidence.
- The retest screenshot set demonstrates a corrupted synthetic input being described as unreadable by the AI output, with missing fields and questions for a clinician displayed.
- A weakness remains: the baseline glossary component still produces a glucose explanation from corrupted text. Input-quality gating must apply consistently to all output paths.
- The historical validation report also records partial extraction and source-sentence association.

Technical work still needed: explicit empty/unreadable-file handling; line-level extraction and source mapping; consistent suppression/qualification of explanations for low-quality input; automated regression tests; dependency and API configuration documentation; and model/version logging.

## 3. Operational feasibility
**Assessment: Feasible for supervised demonstrations and coursework.**

The interface is organised into recognisable sections, including original report, completeness checklist, baseline explanations, AI explanation, key information, missing information, questions for a doctor, source references, and safety information. A demonstrator can operate it with synthetic samples.

Operational limitations:
- Users may over-trust generated explanations.
- A disclaimer alone cannot guarantee safe use.
- The current evidence does not include a completed real five-person user study.
- A facilitator should explain the prototype's limitations and use synthetic reports only.

## 4. Economic feasibility
**Assessment: Low-cost for a student prototype; operating cost depends on API usage.**

Python and Streamlit support a low-cost development workflow. The Gemini API may have usage limits, pricing, or availability constraints that depend on the selected model and account. No cost benchmark or sustained usage estimate was supplied, so no numerical budget is claimed. Local development and synthetic test data keep prototype costs limited.

## 5. Data feasibility
**Assessment: Feasible for academic evaluation with synthetic data.**

The project already uses synthetic test reports, including normal, incomplete, empty, and corrupted examples. This is appropriate for a semester proof of concept and avoids the need to collect real patient records. The current dataset is small and cannot represent the diversity of real laboratory, imaging, or consultation reports. A larger, carefully governed test set would be needed for broader evaluation.

## 6. Legal, privacy and responsible-use constraints
- Do not upload identifiable patient reports to the student prototype.
- Keep API keys in environment variables and exclude `.env`, databases containing user data, and local virtual environments from public version control.
- Explain that output is informational, not diagnosis or treatment advice.
- Avoid claims of clinical accuracy, regulatory compliance, or production readiness.
- Any future use of real health data would require appropriate institutional, legal, privacy, and security review before collection or processing.

## 7. Main risks and mitigations
| Risk | Current evidence / impact | Mitigation |
|---|---|---|
| Incorrect or unsupported explanation | Corrupted input still triggers baseline glossary output | Add a shared input-quality gate and source-supported output checks |
| Incorrect value extraction | Historical tests record concatenated/malformed values | Preserve line boundaries; validate values and units |
| Weak source traceability | Historical source references combine fragments | Link each explanation to one exact source line/section |
| API availability or cost | External API dependency | Log model/version; handle timeouts; document fallback behaviour |
| Privacy exposure | Local database/API configuration exists in project | Synthetic data only; secrets excluded; review data retention |
| User over-reliance | Medical context is high stakes | Persistent safety notice and clinician referral; no diagnosis/treatment |
| Insufficient evaluation | Small synthetic dataset; no real user study | Expand fixed test set and conduct documented user sessions |

## 8. Feasibility conclusion
The AI Medical Report Explainer is feasible as a **limited educational proof of concept** using synthetic reports and supervised demonstrations. It is not currently evidenced as suitable for clinical use or real patient data. The most important next steps are to fix unreadable-input handling across baseline and AI components, improve extraction and source traceability, complete regression retests, conduct a genuine five-participant usability study, and evaluate both systems on the same fixed report set.

**Overall decision: GO for continued academic prototype development; NO-GO for clinical deployment or processing identifiable patient records at this stage.**
