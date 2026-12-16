
import json
import os
import re
from io import BytesIO
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv
from google import genai
from pypdf import PdfReader

from auth import (
    require_login,
    save_report,
    get_saved_reports,
    get_saved_report,
    delete_saved_report,
)
from glossary import GLOSSARY


# ---------------------------------
# PROJECT CONFIGURATION
# ---------------------------------

PROJECT_FOLDER = Path(__file__).resolve().parent
DATASET_PATH = PROJECT_FOLDER / "data" / "synthetic_reports.json"

load_dotenv(PROJECT_FOLDER / ".env")

st.set_page_config(
    page_title="AI Medical Report Explainer",
    page_icon="🩺",
    layout="wide"
)

if not require_login():
    st.stop()

username = st.session_state.get("username", "")


# ---------------------------------
# AI ETHICS AND SAFETY INSTRUCTIONS
# ---------------------------------

ETHICS_INSTRUCTIONS = """
IMPORTANT AI ETHICS AND SAFETY RULES:

1. Explain the report in clear, simple, patient-friendly language.
2. Do not diagnose diseases or recommend treatments or medications.
3. Do not invent findings, values, reference ranges, or medical history.
4. Only describe information supported by the provided report.
5. If information is missing, unclear, or unreadable, state this clearly.
6. Distinguish between information directly stated in the report
   and general explanations of medical terminology.
7. Preserve the original meaning of medical findings.
8. Encourage users to discuss their reports with a qualified
   healthcare professional.
9. Do not present AI-generated explanations as medical decisions.
10. Be transparent that AI-generated content may contain errors.
"""


# ---------------------------------
# SESSION STATE HELPERS
# ---------------------------------

def clear_pasted_text():
    st.session_state["pasted_report_text"] = ""


def clear_latest_analysis():
    st.session_state.pop("latest_analysis", None)


# ---------------------------------
# REPORT TYPE DETECTION
# ---------------------------------

def get_report_type(report_text, selected_report_type=None):
    """Return a broad report type for checklist guidance only."""

    if selected_report_type:
        return selected_report_type.lower()

    text = report_text.lower()

    if any(term in text for term in [
        "mri", "ct scan", "x-ray", "x ray",
        "ultrasound", "imaging", "radiograph"
    ]):
        return "imaging"

    if any(term in text for term in [
        "hemoglobin", "haemoglobin", "glucose",
        "white blood cell", "laboratory",
        "reference range", "mg/dl", "g/dl"
    ]):
        return "laboratory"

    if any(term in text for term in [
        "consultation", "patient history",
        "assessment", "follow-up", "follow up"
    ]):
        return "consultation"

    return "general / not identified"

# ---------------------------------
# BASIC REPORT READABILITY CHECK
# ---------------------------------

def check_report_readability(report_text):
    """
    Performs heuristic text-quality checks before analysis.
    This is not a clinical completeness or medical correctness check.

    Explicit unreadable markers inside an otherwise readable report are
    allowed through so that the readable parts can still be explained.
    """
    if not isinstance(report_text, str) or not report_text.strip():
        return True, "The report is empty."

    text = report_text.strip()

    # Remove explicit partial-unreadable markers for the quality checks.
    # The original report, including these markers, is still sent to Gemini.
    text_for_quality_check = re.sub(
        r"\[(?:unreadable|illegible)\]",
        " ",
        text,
        flags=re.IGNORECASE
    )

    if "\ufffd" in text_for_quality_check:
        return True, "The text contains invalid replacement characters."

    compact = re.sub(r"\s+", "", text_for_quality_check)
    if len(compact) < 8:
        return True, "The provided text is too short to analyse reliably."

    meaningful = sum(1 for char in compact if char.isalnum())
    if len(compact) >= 12 and meaningful / len(compact) < 0.50:
        return True, "The text contains too many symbols or unreadable characters."

    controls = sum(
        1 for char in text_for_quality_check
        if ord(char) < 32 and char not in "\n\r\t"
    )
    if controls:
        return True, "The text contains invalid control characters."

    if len(compact) >= 12:
        most_common = max(compact.count(char) for char in set(compact))
        if most_common / len(compact) > 0.45:
            return True, "The text contains excessive repeated characters."

    words = re.findall(r"[A-Za-z]{2,}", text_for_quality_check)
    if len(words) >= 12:
        with_vowels = sum(
            1 for word in words
            if re.search(r"[aeiou]", word, re.IGNORECASE)
        )
        if with_vowels / len(words) < 0.10:
            return True, "The text does not appear to contain readable words."

    long_words = [word for word in words if len(word) >= 6]
    long_words_without_vowels = [
        word for word in long_words
        if not re.search(r"[aeiou]", word, re.IGNORECASE)
    ]
    if (
        len(long_words) >= 4
        and len(long_words_without_vowels) / len(long_words) >= 0.80
    ):
        return True, "The text contains several long, unreadable-looking words."

    return False, ""



# ---------------------------------
# REPORT COMPLETENESS CHECKLIST
# ---------------------------------

def assess_report_completeness(
    report_text,
    report_type="general / not identified"
):
    """
    Detects selected text features. It does not determine clinical
    completeness, correctness, or whether a field is required.
    """

    text = report_text or ""

    checks = [
        {
            "field": "Report type or examination name",
            "pattern": (
                r"\b(laboratory|lab report|mri|ct|x[- ]?ray|ultrasound|"
                r"consultation|radiograph|imaging)\b"
            ),
            "applies_to": ["all"]
        },
        {
            "field": "Report date",
            "pattern": (
                r"\b(?:\d{4}[-/]\d{1,2}[-/]\d{1,2}|"
                r"\d{1,2}[-/]\d{1,2}[-/]\d{2,4})\b"
            ),
            "applies_to": ["all"]
        },
        {
            "field": "Test names or examination details",
            "pattern": (
                r"\b(hemoglobin|haemoglobin|glucose|white blood cell|"
                r"wbc|mri|ct scan|x[- ]?ray|ultrasound|examination|"
                r"consultation|findings)\b"
            ),
            "applies_to": ["all"]
        },
        {
            "field": "Numerical result with a recognised unit",
            "pattern": (
                r"\b\d+(?:[.,]\d+)?\s*(?:mg/dl|g/dl|mmol/l|g/l|mg/l|"
                r"u/l|cells/u[lµ]|x10\^?\d+/l|%)\b"
            ),
            "applies_to": ["laboratory", "general / not identified"]
        },
        {
            "field": "Measurement units",
            "pattern": (
                r"\b(mg/dl|g/dl|mmol/l|g/l|mg/l|u/l|cells/u[lµ]|"
                r"x10\^?\d+/l|%)\b"
            ),
            "applies_to": ["laboratory", "general / not identified"]
        },
        {
            "field": "Reference range or interval",
            "pattern": (
                r"\b(reference range|normal range|reference interval|"
                r"normal values)\b"
            ),
            "applies_to": ["laboratory", "general / not identified"]
        },
        {
            "field": "Findings or observations section",
            "pattern": (
                r"\b(findings|observations|report states|"
                r"the report describes)\b"
            ),
            "applies_to": [
                "imaging",
                "consultation",
                "general / not identified"
            ]
        },
        {
            "field": "Conclusion or impression",
            "pattern": r"\b(conclusion|impression|assessment|summary)\b",
            "applies_to": [
                "imaging",
                "consultation",
                "general / not identified"
            ]
        }
    ]

    normalized_type = (
        report_type or "general / not identified"
    ).lower()

    results = []

    for check in checks:
        applies = (
            "all" in check["applies_to"]
            or normalized_type in check["applies_to"]
            or normalized_type == "incomplete"
        )

        if not applies:
            status = "Not assessed for this report type"
        elif re.search(check["pattern"], text, re.IGNORECASE):
            status = "Detected"
        else:
            status = "Not detected"

        results.append({
            "field": check["field"],
            "status": status
        })

    return results


# ---------------------------------
# PDF AND TEXT FILE READING
# ---------------------------------

def read_uploaded_file(uploaded_file):
    """
    Reads TXT files and text-based PDF files.
    Scanned/image-only PDFs are not supported because OCR is not included.
    """

    file_name = uploaded_file.name.lower()

    try:
        if file_name.endswith(".txt"):
            content = uploaded_file.getvalue().decode(
                "utf-8-sig",
                errors="replace"
            )
            return content.strip(), None

        if file_name.endswith(".pdf"):
            pdf_reader = PdfReader(
                BytesIO(uploaded_file.getvalue())
            )

            pages = []

            for page in pdf_reader.pages:
                page_text = page.extract_text() or ""
                pages.append(page_text)

            extracted_text = "\n".join(pages).strip()

            if not extracted_text:
                return None, (
                    "No readable text was extracted from this PDF. "
                    "It may be a scanned or image-only document. "
                    "Scanned PDFs are not supported by this prototype."
                )

            return extracted_text, None

        return None, "Unsupported file type."

    except Exception:
        return None, (
            "The uploaded file could not be read. "
            "Please check that the file is valid and try again."
        )


# ---------------------------------
# GEMINI AI FUNCTION
# ---------------------------------

def explain_report_with_gemini(report_text):

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        return None, "API key not found. Please check your .env file."

    try:
        client = genai.Client(api_key=api_key)

        prompt = f"""
You are an assistant that explains medical reports in simple language.

Analyze the following report and provide these sections:

1. SIMPLE SUMMARY
Explain the report in plain language.

2. MEDICAL TERMS
Explain important medical terminology.

3. KEY INFORMATION
List the values and findings explicitly stated in the report.

4. MISSING INFORMATION
Identify information that is missing, incomplete, or unreadable.
Do not assume that every possible field is required for every report type.

5. QUESTIONS FOR A DOCTOR
Suggest useful questions the reader could ask a healthcare professional.

6. SOURCE REFERENCES
For every key finding and important medical term explanation,
include the exact sentence from the original report that supports it.

Use this format:
- Explanation: ...
- Source from original report: "Exact sentence copied from the report."

IMPORTANT SOURCE RULES:
- Copy source sentences exactly as they appear in the report.
- Do not change numerical values, units, or wording in source quotations.
- Do not invent or reconstruct source sentences.
- If no supporting sentence exists, write:
  "No direct source sentence found in the report."
- Do not present outside information as if it came from the report.

IMPORTANT RULES:
- Do not diagnose diseases.
- Do not recommend medication or treatment.
- Do not invent medical information.
- Only use information supported by the report.
- Clearly identify information that is not provided.
- Do not interpret missing information as a confirmed finding.
- This explanation does not replace a healthcare professional.
- Never change or estimate numerical values from the original report.

REPORT:
{report_text}
"""

        prompt += "\n\n" + ETHICS_INSTRUCTIONS

        interaction = client.interactions.create(
            model="models/gemini-3.8-flash",
            input=prompt
        )

        result = interaction.steps[-1]
        text_parts = []

        for content_item in result.content:
            if hasattr(content_item, "text"):
                text_parts.append(content_item.text)

        if not text_parts:
            return None, "The AI returned no readable text."

        ai_text = "\n".join(text_parts)
        verified_text, checked_count, unverified_count = (
            verify_ai_source_references(ai_text, report_text)
        )
        return verified_text, None

    except Exception:
        return None, (
            "The AI request failed. Please check your API configuration "
            "and try again."
        )




# ---------------------------------
# AI SOURCE QUOTATION VERIFICATION
# ---------------------------------

def verify_ai_source_references(ai_text, report_text):
    """
    Checks source quotations labelled 'Source from original report'.
    This verifies textual presence only, not semantic support or accuracy.
    """
    if not ai_text:
        return ai_text, 0, 0

    normalized_report = re.sub(r"\s+", " ", report_text).strip()
    pattern = re.compile(
        r'(?im)^([ \t]*(?:[-*][ \t]*)?'
        r'(?:\*\*)?Source from original report:(?:\*\*)?[ \t]*)'
        r'(["“])(.*?)["”][ \t]*$'
    )

    checked = 0
    unverified = 0

    def replace_line(match):
        nonlocal checked, unverified
        quote = match.group(3).strip()
        normalized_quote = re.sub(r"\s+", " ", quote).strip()

        if normalized_quote.lower() == (
            "no direct source sentence found in the report."
        ):
            return match.group(0)

        checked += 1
        if normalized_quote and normalized_quote in normalized_report:
            return match.group(0)

        unverified += 1
        return (
            match.group(1)
            + '"Source quotation could not be verified against '
              'the original report."'
        )

    verified_text = pattern.sub(replace_line, ai_text)

    if checked == 0:
        verified_text = (
            "**Source verification notice:** No source quotation in the "
            "expected format was found to verify. Review AI references "
            "manually.\n\n" + verified_text
        )
    elif unverified:
        verified_text = (
            "**Source verification warning:** "
            f"{unverified} of {checked} source quotation(s) could not be "
            "found in the original report. These quotations are marked "
            "as unverified.\n\n" + verified_text
        )

    return verified_text, checked, unverified


# ---------------------------------
# DATASET
# ---------------------------------

def load_dataset():

    if not DATASET_PATH.exists():
        st.error("Dataset file not found: data/synthetic_reports.json")
        st.stop()

    try:
        with open(DATASET_PATH, "r", encoding="utf-8") as file:
            return json.load(file)

    except (json.JSONDecodeError, OSError):
        st.error(
            "The dataset could not be loaded. Please check the JSON file."
        )
        st.stop()


# ---------------------------------
# SOURCE SENTENCE HELPER
# ---------------------------------

def find_source_sentence(text, term):

    sentences = re.split(
        r"(?<=[.!?])\s+",
        (text or "").replace("\n", " ")
    )

    term_pattern = re.compile(
        r"(?<!\w)" + re.escape(term) + r"(?!\w)",
        re.IGNORECASE
    )

    for sentence in sentences:
        if term_pattern.search(sentence):
            return sentence.strip()

    return "Original source sentence not found."


# ---------------------------------
# BASELINE REPORT ANALYSIS
# ---------------------------------

def analyze_report(text):

    explanations = []

    for term, explanation in GLOSSARY.items():
        term_pattern = re.compile(
            r"(?<!\w)" + re.escape(term) + r"(?!\w)",
            re.IGNORECASE
        )

        if term_pattern.search(text or ""):
            explanations.append({
                "term": term,
                "explanation": explanation,
                "source": find_source_sentence(text, term)
            })

    warnings = []
    lowered = (text or "").lower()

    if "[unreadable]" in lowered or "[illegible]" in lowered:
        warnings.append("Some report information is marked as unreadable.")
    if "not provided" in lowered:
        warnings.append("Some information is not provided.")
    if "missing" in lowered:
        warnings.append(
            "The report indicates that some information is missing."
        )

    return explanations, warnings


# ---------------------------------
# DISPLAY ANALYSIS RESULTS
# ---------------------------------

def display_analysis(analysis):

    report_text = analysis["report_text"]
    report_source = analysis["report_source"]
    explanations = analysis["explanations"]
    warnings = analysis["warnings"]
    report_type = analysis["report_type"]
    completeness_results = analysis["completeness_results"]
    ai_result = analysis.get("ai_result")
    ai_error = analysis.get("ai_error")

    st.divider()

    # ORIGINAL REPORT

    st.header("2. Original Medical Report")
    st.caption("Input source: " + report_source)

    st.text_area(
        "Original report text",
        value=report_text,
        height=180,
        disabled=True,
        key="display_original_report"
    )

    # REPORT COMPLETENESS CHECKLIST

    st.header("3. Report Completeness Checklist")

    st.write(
        "This checklist checks whether selected information fields "
        "can be detected in the provided text."
    )

    st.caption("Detected report type: " + report_type.title())

    for index, item in enumerate(completeness_results):
        left, right = st.columns([3, 1])

        with left:
            st.write(item["field"])

        with right:
            if item["status"] == "Detected":
                st.success("Detected")
            elif item["status"] == "Not detected":
                st.warning("Not detected")
            else:
                st.info("Not assessed")

    st.caption(
        "Important: 'Not detected' means that the text pattern was not "
        "found by this basic automated check. It does not mean that the "
        "medical report is clinically incomplete or incorrect. Some "
        "fields may not apply to a particular report type. The checklist "
        "does not assess medical accuracy, clinical relevance, or whether "
        "a healthcare professional considers the report complete."
    )

    # BASELINE EXPLANATIONS

    st.header("4. Baseline: Glossary-Based Explanations")

    if explanations:
        for item in explanations:
            with st.expander(
                "Medical term: " + item["term"],
                expanded=True
            ):
                st.write("**Simple explanation:**")
                st.write(item["explanation"])
                st.write("**Original source sentence:**")
                st.write(item["source"])
    else:
        st.warning(
            "No terms from the current glossary were identified."
        )

    # BASELINE KEY INFORMATION

    st.header("5. Baseline: Key Information")

    if explanations:
        for item in explanations:
            st.markdown(
                "- **" + item["term"] + "**: " + item["source"]
            )
    else:
        st.write(
            "No glossary-based key information was identified."
        )

    # BASELINE WARNINGS

    st.header("6. Baseline: Information Warnings")

    if warnings:
        for warning in warnings:
            st.warning(warning)
    else:
        st.info(
            "No predefined missing-information warning was detected."
        )

    # GEMINI RESULTS

    st.divider()
    st.header("7. AI-Powered Medical Report Explanation")

    if ai_error:
        st.error(ai_error)

    elif ai_result:
        st.markdown(ai_result)

        st.divider()
        st.subheader("Source Report Reference")
        st.caption(
            "The original report text used as the source "
            "for the AI explanation."
        )

        with st.expander("View Original Source Text"):
            st.text(report_text)

    else:
        st.info("No AI explanation is available for this saved result.")

    # SAFETY INFORMATION

    st.divider()
    st.header("8. Safety Information")

    st.info(
        "This tool provides informational explanations only. "
        "It does not diagnose medical conditions or recommend "
        "treatments. AI-generated explanations may contain errors. "
        "Always discuss medical reports with a qualified "
        "healthcare professional."
    )


# ---------------------------------
# SAVED REPORTS PAGE
# ---------------------------------

def show_saved_reports():

    st.title("📚 My Saved Reports")

    st.write(
        "View or delete the reports that you previously saved "
        "to your account."
    )

    saved_reports = get_saved_reports(username)

    if not saved_reports:
        st.info("You have not saved any reports yet.")
        return

    for report in saved_reports:

        report_id = report[0]
        report_title = report[1]
        created_at = report[2]

        with st.expander(
            f"{report_title} — {created_at}",
            expanded=False
        ):

            saved_record = get_saved_report(
                username,
                report_id
            )

            if saved_record is None:
                st.warning("This saved report could not be found.")
                continue

            original_report = saved_record[2]
            analysis_json = saved_record[3]

            st.subheader("Original Report")
            st.text(original_report)

            st.subheader("Saved Analysis")

            try:
                analysis = json.loads(analysis_json)
                display_analysis(analysis)

            except (json.JSONDecodeError, TypeError):
                st.error(
                    "The saved analysis could not be displayed."
                )

            if st.button(
                "Delete This Report",
                key=f"delete_report_{report_id}"
            ):
                deleted = delete_saved_report(
                    username,
                    report_id
                )

                if deleted:
                    st.success("Saved report deleted.")
                    st.rerun()
                else:
                    st.error("The report could not be deleted.")


# ---------------------------------
# MAIN APPLICATION
# ---------------------------------

def show_report_analyser():

    st.title("📄 AI Medical Report Explainer")

    st.write(
        "A prototype designed to help patients and caregivers "
        "understand medical report terminology in plain language."
    )

    st.info(
        "This prototype is for informational purposes only. "
        "It does not provide diagnoses or treatment recommendations."
    )

    # PRIVACY NOTICE

    st.warning(
        """
        **Privacy Notice**

        This is an academic prototype. Use synthetic sample reports only.

        Do not enter real patient names, identification numbers,
        contact details, or medical records.

        Reports are stored in the local database only when you choose
        to save them. Report text submitted for AI explanation is sent
        to an external AI service for processing.
        """
    )

    # SECURITY, PRIVACY AND AI SAFETY

    with st.expander("Security, Privacy and AI Safety Measures"):

        st.markdown("""
        **Account Security**
        - Login and sign-up functionality.
        - Password hashing using PBKDF2-HMAC-SHA256.
        - Random salts for password hashing.
        - Parameterized SQL queries.
        - Failed-login attempt limits and temporary account lockout.
        - Session-based access and logout functionality.

        **Privacy Measures**
        - Synthetic reports are used for project testing.
        - Reports are saved locally only when the user chooses to save them.
        - Saved reports are associated with the logged-in username.
        - Users can view and delete their saved reports.
        - Report text submitted for AI explanation is sent to an external
          AI provider for processing.
        - Users are instructed not to submit confidential patient information.

        **AI Ethics and Safety**
        - The system does not diagnose medical conditions.
        - The system does not recommend treatments or medications.
        - The AI is instructed not to invent report findings or values.
        - Explanations are intended to be linked to the original report.
        - Missing or unreadable information should be identified.
        - AI-generated explanations may contain errors.

        **Report Completeness Checklist**
        - Checks whether selected text fields can be detected in the report.
        - Shows "Detected", "Not detected", or "Not assessed for this report type".
        - Does not determine clinical completeness or medical accuracy.

        **Text Quality and Source Verification**
        - Basic heuristic checks identify selected signs of unreadable text.
        - Gemini source quotations are checked for textual presence in the
          original report.
        - These checks do not guarantee medical accuracy or semantic support.

        **Prototype Limitations**
        - This is an academic prototype, not a production-ready healthcare system.
        - PDF support is limited to PDFs containing extractable text.
        - Scanned/image-only PDFs are not supported.
        - The current authentication system has not undergone independent
          security testing.
        """)

    st.divider()

    # ---------------------------------
    # SELECT ONE INPUT METHOD
    # ---------------------------------

    st.header("1. Choose a Report Input Method")

    input_mode = st.radio(
        "Select exactly one method:",
        [
            "Synthetic Sample",
            "Upload File",
            "Paste Text"
        ],
        horizontal=True,
        key="input_mode",
        on_change=clear_latest_analysis
    )

    report_text = ""
    report_source = ""
    selected_report_type = None
    input_error = None

    # ---------------------------------
    # METHOD 1: SYNTHETIC SAMPLE
    # ---------------------------------

    if input_mode == "Synthetic Sample":

        dataset = load_dataset()
        reports = dataset.get("reports", [])

        report_options = {
            report["report_id"]: report
            for report in reports
        }

        if not report_options:
            st.warning("No synthetic reports are available.")

        else:
            selected_id = st.selectbox(
                "Choose a synthetic example report:",
                ["None"] + list(report_options.keys()),
                key="synthetic_report_choice"
            )

            if selected_id != "None":
                selected_report = report_options[selected_id]

                report_text = selected_report.get(
                    "report_text",
                    ""
                )

                selected_report_type = selected_report.get(
                    "report_type"
                )

                report_source = (
                    "Synthetic dataset: " + selected_id
                )

    # ---------------------------------
    # METHOD 2: FILE UPLOAD
    # ---------------------------------

    elif input_mode == "Upload File":

        uploaded_file = st.file_uploader(
            "Upload a TXT or PDF report",
            type=["txt", "pdf"],
            key="report_file_upload"
        )

        st.caption(
            "Text-based PDFs are supported. Scanned/image-only PDFs "
            "are not supported."
        )

        if uploaded_file is not None:

            report_text, input_error = read_uploaded_file(
                uploaded_file
            )

            if input_error:
                st.error(input_error)

            elif report_text:
                report_source = (
                    "Uploaded file: " + uploaded_file.name
                )

    # ---------------------------------
    # METHOD 3: PASTE TEXT
    # ---------------------------------

    elif input_mode == "Paste Text":

        st.write("Paste your report text below:")

        st.text_area(
            "Paste report text",
            height=180,
            placeholder="Paste report text here...",
            key="pasted_report_text",
            label_visibility="collapsed"
        )

        st.button(
            "🗑️ Clear Pasted Text",
            on_click=clear_pasted_text
        )

        report_text = st.session_state.get(
            "pasted_report_text",
            ""
        ).strip()

        if report_text:
            report_source = "Pasted report text"

    # ---------------------------------
    # ANALYSE BUTTON
    # ---------------------------------

    if st.button(
        "Explain Medical Report",
        type="primary"
    ):

        if input_error:
            st.error(input_error)

        elif not isinstance(report_text, str) or not report_text.strip():
            st.warning(
                "The selected input is empty. Please provide a report "
                "using the selected input method."
            )

        else:
            is_unreadable, readability_reason = check_report_readability(
                report_text
            )

            if is_unreadable:
                st.session_state.pop("latest_analysis", None)
                st.error(
                    "The report could not be analysed because the provided "
                    "text may be unreadable or corrupted."
                )
                st.warning(readability_reason)
                st.info(
                    "Please check the original document and try again with "
                    "clear, readable text. Scanned PDFs are not supported "
                    "by this prototype."
                )

            else:
                explanations, warnings = analyze_report(report_text)
                inferred_report_type = get_report_type(
                    report_text,
                    selected_report_type
                )
                completeness_results = assess_report_completeness(
                    report_text,
                    inferred_report_type
                )

                with st.spinner("Gemini is analysing the report..."):
                    ai_result, ai_error = explain_report_with_gemini(
                        report_text
                    )

                st.session_state["latest_analysis"] = {
                    "report_text": report_text,
                    "report_source": report_source,
                    "explanations": explanations,
                    "warnings": warnings,
                    "report_type": inferred_report_type,
                    "completeness_results": completeness_results,
                    "ai_result": ai_result,
                    "ai_error": ai_error
                }

    # ---------------------------------
    # DISPLAY LATEST ANALYSIS
    # ---------------------------------

    latest_analysis = st.session_state.get(
        "latest_analysis"
    )

    if latest_analysis:

        display_analysis(latest_analysis)

        st.divider()
        st.header("9. Save This Analysis")

        st.write(
            "Save the original report and its analysis to your account. "
            "You can access it later from My Saved Reports."
        )

        report_title = st.text_input(
            "Give this saved report a name:",
            value="My Medical Report",
            key="saved_report_title"
        )

        confirm_synthetic = st.checkbox(
            "I confirm that this report contains synthetic or fictional "
            "data and does not contain real patient information.",
            key="confirm_synthetic_data"
        )

        if st.button(
            "Save to My Saved Reports",
            type="primary"
        ):

            if not report_title.strip():
                st.warning("Please enter a title for this report.")

            elif not confirm_synthetic:
                st.warning(
                    "Please confirm that you are using synthetic "
                    "or fictional data."
                )

            else:
                analysis_json = json.dumps(
                    latest_analysis,
                    ensure_ascii=False
                )

                success, message = save_report(
                    username=username,
                    report_title=report_title.strip(),
                    original_report=latest_analysis["report_text"],
                    analysis_result=analysis_json
                )

                if success:
                    st.success(message)
                else:
                    st.error(message)


# ---------------------------------
# APPLICATION NAVIGATION
# ---------------------------------

st.sidebar.divider()

page = st.sidebar.radio(
    "Navigation",
    [
        "Analyse Report",
        "My Saved Reports"
    ],
    key="app_navigation"
)

if page == "Analyse Report":
    show_report_analyser()

elif page == "My Saved Reports":
    show_saved_reports()


# ---------------------------------
# FOOTER
# ---------------------------------

st.divider()

st.caption(
    "AI Medical Report Explainer | Prototype v2.2 | "
    "Glossary baseline, Gemini AI, source references, "
    "report completeness checklist, TXT/PDF text extraction "
    "saved reports, readability checks and source quotation checks."
)
