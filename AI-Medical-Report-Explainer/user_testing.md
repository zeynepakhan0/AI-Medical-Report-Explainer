# User Testing

## 1. Purpose

This document describes the user-testing approach used for the **AI Medical Report Explainer** academic prototype. The purpose was to assess whether the interface and its outputs could support the needs identified during the project's exploration phase: helping a patient understand a report and helping a caregiver review a report for someone they support.

The project used **hypothetical personas and simulated user-testing scenarios**, rather than recruiting real participants. This approach was used to evaluate the prototype within the project scope. The scenarios were carried out using synthetic reports and documented in the *Retest After Fixes* evidence.

> **Important:** Amina and Marc are fictional design personas from the project's original exploration document. They are not real interviewees or test participants. The testing was simulated and does not establish clinical effectiveness or real-world usability.

## 2. Testing approach

Testing was conducted through scenario-based walkthroughs of the prototype. The two personas from the original exploration document were used to frame the scenarios. Relevant synthetic reports were selected to explore their expected tasks and needs.

The simulated testing focused on whether users could:

- provide a report using the available input methods;
- identify and refer back to the original report being analysed;
- understand the AI-generated plain-language summary and terminology explanations;
- find key information and information identified as missing;
- review suggested questions to discuss with a healthcare professional;
- recognise the prototype's limitations and safety messages.

The scenarios were checked against the application behaviour and recorded evidence. The retest after fixes covered the six synthetic dataset examples (SYN-001 to SYN-006), the functional test scenarios FT-01 to FT-10, and additional cases involving incomplete, empty, unreadable, and pasted report content. The retest evidence is documented separately in the **Retest After Fixes** section and the updated Validation Report.

## 3. Hypothetical personas

### Persona A — Amina: The patient

- **Profile:** Amina is 31 years old, works full-time, is comfortable using smartphones, and has no medical background.
- **Context:** She receives a laboratory report through an online patient portal. She recognises some values but does not understand several abbreviations and technical comments.
- **Goals:** Understand unfamiliar terms, identify which information deserves attention, and prepare useful questions before an appointment.
- **Pain points:** Online search results can be fragmented or overly technical. An unfamiliar abnormal value may also cause unnecessary anxiety.
- **Digital behaviour:** She uses web search and mobile health portals. She prefers a short explanation first, with more detail available when needed.
- **Expected use of the prototype:** Select a synthetic laboratory report, read the plain-language summary, review explanations of unfamiliar terms, and use the key-information and suggested-question sections to prepare for an appointment.
- **What the scenario evaluates:** Whether the summary is easy to find, terminology is explained clearly, and relevant information is organised without replacing the original report.

### Persona B — Marc: The caregiver

- **Profile:** Marc is 58 years old, helps an older parent manage appointments and medical documents, and has moderate digital confidence.
- **Context:** He receives a multi-page imaging report for his parent and wants to understand the terminology before discussing the report with the family and clinician.
- **Goals:** Find the main findings quickly, understand technical terms, and compare the AI explanation with the original wording.
- **Pain points:** Long documents are difficult to scan, and he is concerned about accidentally treating an AI explanation as a medical conclusion.
- **Expected use of the prototype:** Open a synthetic imaging report, review the main findings and terminology explanations, and compare the generated explanation with the original report and its source references.
- **What the scenario evaluates:** Whether the main findings are easy to locate, the original wording remains accessible, and the interface communicates the limits of AI-generated explanations.

## 4. Simulated test scenarios and evidence

The following scenarios were used to represent the needs described by Amina and Marc. They were performed with fictional/synthetic data; no real patient reports were used.

| Persona | Simulated task | Relevant test evidence | Main areas observed |
|---|---|---|---|
| Amina | Open a synthetic laboratory report and review its summary, terminology, key information, and suggested questions | Synthetic laboratory report tests, including SYN-001 and SYN-002; FT-LAB-01 integration evidence | Report input, summary display, terminology explanations, key information, missing information, suggested questions |
| Marc | Open a synthetic imaging report, identify the main findings, and compare the AI explanation with the original wording | Imaging report retests, including SYN-003 and SYN-004 | Main findings, terminology explanations, original report visibility, source references |
| Amina and Marc | Explore how the application responds when report content is incomplete, empty, or unreadable | Retest cases for empty, unreadable, and incomplete inputs; SYN-006 | Input warnings, missing-information detection, handling of unreadable values, previous-report display |

### Retest-after-fixes coverage

The retest-after-fixes work has been **completed**. It included:

- all six synthetic sample reports, SYN-001 through SYN-006;
- all ten functional test scenarios, FT-01 through FT-10;
- additional checks using empty, unreadable, incomplete, and pasted report content;
- review of the visible AI outputs, baseline outputs, warnings, and relevant interface behaviour;
- collection of screenshot evidence for the updated Validation Report.

The retest demonstrated that the prototype can display AI-generated summaries, terminology explanations, key information, missing-information notes, suggested questions, and source references in the tested scenarios. It also provided evidence of input handling and warning behaviour for selected incomplete or unreadable inputs.

The retest did **not** mean that every feature passed every criterion. Some observations remained partial, including imperfections in baseline extraction and warning behaviour, the need to verify source quotations more thoroughly, and the observation that previous report text could remain visible in the original-report area after an empty-file selection. These findings are recorded as limitations rather than being presented as successful outcomes.

## 5. Summary of findings

The simulated scenarios indicate that the prototype provides several useful report-explanation functions:

- The AI workflow can present a plain-language summary and explanations of medical terminology.
- Key information and potentially missing context are shown in dedicated sections.
- Suggested questions can help structure a discussion with a healthcare professional.
- Source references are displayed alongside generated explanations.
- The application can identify some incomplete or unreadable input conditions and communicate that information to the user.

The testing also identified areas requiring further improvement:

- Baseline keyword and text extraction can include irrelevant or poorly focused text.
- The presence of a source reference does not, by itself, prove that every generated statement is fully supported by the cited sentence. Source-level accuracy needs more systematic review.
- Warning behaviour is not equally complete across all input cases.
- Previous report content remaining visible after an empty-file selection should be addressed and re-tested.
- The simulated scenarios do not replace testing with real users or evaluation by qualified healthcare professionals.

## 6. Limitations of the user-testing method

This project used the two hypothetical personas from the original exploration document and simulated scenarios. No real participants were recruited, and no interviews, surveys, or measured task-completion sessions with real users were conducted. Therefore:

- Amina and Marc represent anticipated user needs, not findings from actual user research;
- the results describe observed prototype behaviour in the documented test scenarios, not user satisfaction or usability scores;
- the tests do not establish that users will interpret the generated content correctly;
- the tests do not validate the medical accuracy or clinical safety of the system.

All report examples used for this testing were synthetic or fictional. The prototype is an academic demonstration and is not intended for diagnosis, treatment decisions, or replacement of professional medical advice.

## 7. Conclusion

Scenario-based simulated testing using the two hypothetical personas from the original exploration phase, Amina (patient) and Marc (caregiver), was used to consider two key user perspectives. Additional shared scenarios covered incomplete, empty, and unreadable report inputs. The associated retest-after-fixes work has been completed and documented, covering SYN-001 to SYN-006, FT-01 to FT-10, and additional input edge cases.

The results show that the prototype's main explanation workflow was demonstrated across the documented synthetic scenarios, while also identifying specific limitations that should be addressed in future development. These findings provide a structured academic evaluation, but they should not be interpreted as evidence from real-user studies or clinical validation.
