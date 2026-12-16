# AI Proof of Concept – Test Results

## 1. Objective

The purpose of this proof of concept was to test whether a Google Gemini model could process a fictional medical report and generate a plain-language explanation.

## 2. Tools and Technologies

- Python
- Google Gen AI SDK (`google-genai`)
- Google Gemini API
- Python dotenv (`python-dotenv`)
- Gemini Interactions API

## 3. Initial API Connection Test

The initial connection test used the Gemini Interactions API.

**Input:** "Explain glucose in one simple sentence."

**Result:** Successful. Gemini returned a simple explanation of glucose.

## 4. Medical Report PoC Test

A second test was performed using a fictional report containing a fasting glucose value and its reference range.

The AI system was tested on its ability to generate:

- A simple report summary
- Explanations of medical terms
- Key information and values
- Missing-information warnings
- Questions to ask a healthcare professional

**Result: Successful.**

The Gemini model generated all five requested sections.

### 4.1 Sample Output

**Simple Summary:**

The system explained that the fasting glucose result was 110 mg/dL and compared it with the reference range of 70–99 mg/dL provided in the fictional report. It also stated that no diagnosis was included.

**Medical Terms:**

The system explained terms such as fasting glucose, reference range, and mg/dL in simple language.

**Key Information:**

- Test: Fasting glucose
- Result: 110 mg/dL
- Reference range: 70–99 mg/dL
- Diagnosis: None provided

**Missing Information:**

The system identified missing patient context, fasting duration, related test results, and clinical interpretation.

**Questions for a Doctor:**

The system generated relevant questions that a user could discuss with a healthcare professional.

## 5. Limitations

- The test used only one fictional medical report.
- The generated explanations have not yet been independently verified for medical accuracy.
- Source-grounding and exact evidence matching require further testing.
- The system does not provide diagnoses or treatment recommendations.
- No real patient information was used.
- Successful output generation does not guarantee that every AI-generated statement is accurate.

## 6. Next Steps

- Integrate the working Gemini function into the Streamlit prototype.
- Test the system with different fictional report types.
- Evaluate source consistency and unsupported information.
- Test missing, incomplete, and unreadable reports.
- Compare AI results with the existing glossary-based baseline.

**Overall status: COMPLETED.** The initial API connection and fictional medical-report PoC test were successful.

## 7. Output

--- AI MEDICAL REPORT EXPLANATION ---

*Disclaimer: This explanation is for educational purposes only and does not replace the advice, diagnosis, or care of a qualified healthcare professional.*

---

### 1. SIMPLE SUMMARY
This report shows the result of a single blood sugar test taken after fasting (not eating for a period of time). The measured level is 110 mg/dL, which is higher than the standard reference range of 70 to 99 mg/dL shown on the report. The report explicitly states that no diagnosis is provided.

---

### 2. MEDICAL TERMS
*   **Fasting Glucose:** The amount of sugar (glucose) present in the bloodstream after going without food or drink (other than water) for a set amount of time.
*   **Reference Range:** The expected range of values found in a standard healthy population, used as a baseline for comparison.
*   **mg/dL:** Stands for milligrams per deciliter, the unit of measurement used to show the concentration of glucose in the blood.

---

### 3. KEY INFORMATION
*   **Test Performed:** Fasting glucose
*   **Result:** 110 mg/dL
*   **Reference Range:** 70–99 mg/dL
*   **Diagnosis:** None provided in the report

---

### 4. MISSING INFORMATION
*   **Patient Context:** Name, age, sex, and medical history are not provided.
*   **Fasting Details:** The exact length of time the individual fasted before the test is not stated.
*   **Related Tests:** No additional lab results (such as an HbA1c test or past glucose readings) are included to provide context.
*   **Clinical Interpretation:** There is no physician note or clinical diagnosis explaining the significance of the result.

---

### 5. QUESTIONS FOR A DOCTOR
*   What does a fasting glucose level of 110 mg/dL mean in the context of my overall health?
*   Do you recommend repeating this test or doing additional tests (such as an A1C test)?
*   Are there any specific factors, medications, or dietary habits that might have influenced this result?
