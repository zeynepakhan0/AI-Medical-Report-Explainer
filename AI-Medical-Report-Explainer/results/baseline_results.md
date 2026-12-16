# Baseline System - Test Results

**Project:** AI-Assisted Medical Report Explainer
**Method:** Rule-based glossary and keyword matching
**Dataset:** Synthetic reports only
**Version:** Baseline v1.0

> All reports are fictional. These results evaluate software behavior, not medical accuracy.

## 1. Test Overview

- Reports tested: 6
- Expected terminology items: 15
- Terms explained by the glossary: 14
- Terminology coverage: 93.3%

## 2. Results by Report

### SYN-001 - Laboratory

**Original report:**

Hemoglobin: 13.5 g/dL. Reference range: 12.0-16.0 g/dL. White blood cell count: 7.2 x10^9/L. Reference range: 4.0-11.0 x10^9/L.

**Term explanations:**

- **Hemoglobin**: A protein in red blood cells that carries oxygen.
  - Source: Hemoglobin: 13.5 g/dL.
- **White blood cell count**: The number of white blood cells reported in a blood sample.
  - Source: White blood cell count: 7.2 x10^9/L.
- **Reference range**: The comparison interval provided by the laboratory.
  - Source: Reference range: 12.0-16.0 g/dL.

**Terms not covered by the glossary:**

- None

**Information warnings:**

- No missing-information warning detected.

### SYN-002 - Laboratory

**Original report:**

Glucose: 95 mg/dL. Reference range: 70-100 mg/dL. The result is displayed as provided in the fictional report.

**Term explanations:**

- **Glucose**: A type of sugar measured in the blood.
  - Source: Glucose: 95 mg/dL.
- **Reference range**: The comparison interval provided by the laboratory.
  - Source: Reference range: 70-100 mg/dL.

**Terms not covered by the glossary:**

- None

**Information warnings:**

- No missing-information warning detected.

### SYN-003 - Imaging

**Original report:**

MRI examination of the fictional patient. The report states: No acute intracranial abnormality identified. Clinical correlation is recommended.

**Term explanations:**

- **MRI**: An imaging method that uses magnetic fields and radio waves.
  - Source: MRI examination of the fictional patient.
- **Intracranial abnormality**: An abnormal finding inside the skull. The full report context matters.
  - Source: The report states: No acute intracranial abnormality identified.
- **Clinical correlation**: The report should be considered together with clinical information.
  - Source: Clinical correlation is recommended.

**Terms not covered by the glossary:**

- None

**Information warnings:**

- No missing-information warning detected.

### SYN-004 - Imaging

**Original report:**

Chest X-ray report: The cardiac silhouette is within normal limits. No focal air-space consolidation is described. The report recommends correlation with clinical findings.

**Term explanations:**

- **Cardiac silhouette**: The outline of the heart as seen on an imaging examination.
  - Source: Chest X-ray report: The cardiac silhouette is within normal limits.
- **Consolidation**: In chest imaging, an area where lung tissue appears denser.
  - Source: No focal air-space consolidation is described.

**Terms not covered by the glossary:**

- Clinical findings

**Information warnings:**

- No missing-information warning detected.

### SYN-005 - Consultation

**Original report:**

Consultation note: The patient history was reviewed. The report recommends routine follow-up with the relevant healthcare professional. No treatment recommendation is included in this example.

**Term explanations:**

- **Consultation**: A professional discussion or assessment related to care.
  - Source: Consultation note: The patient history was reviewed.
- **Follow-up**: A later review or appointment with a healthcare professional.
  - Source: The report recommends routine follow-up with the relevant healthcare professional.

**Terms not covered by the glossary:**

- None

**Information warnings:**

- No missing-information warning detected.

### SYN-006 - Incomplete

**Original report:**

Laboratory report: Glucose: [unreadable]. Reference range: not provided. Some report information is missing.

**Term explanations:**

- **Glucose**: A type of sugar measured in the blood.
  - Source: Laboratory report: Glucose: [unreadable].
- **Reference range**: The comparison interval provided by the laboratory.
  - Source: Reference range: not provided.

**Terms not covered by the glossary:**

- None

**Information warnings:**

- Some report information is unreadable.
- Some information is not provided.
- The report states that some information is missing.

## 3. Baseline Evaluation

- Total reports processed: 6
- Expected terminology items: 15
- Explained terminology items: 14
- Terminology coverage: 93.3%

The baseline system uses predefined glossary entries and keyword matching. It does not use a generative AI model.

The system displays the original sentence containing each explained term. This provides a basic source link, but does not independently verify whether the explanation is medically complete or correct.

## 4. Limitations

- The glossary recognizes only predefined terms.
- Unlisted terms are not explained.
- The system does not generate a complete report summary.
- The system does not provide diagnosis or treatment advice.
- Keyword matching does not guarantee medical accuracy.

## 5. Conclusion

Baseline v1.0 provides a simple, reproducible rule-based starting point. Its results will be compared with the AI-assisted prototype using the same synthetic test dataset.

**Generated:** 2026-12-10 23:12
