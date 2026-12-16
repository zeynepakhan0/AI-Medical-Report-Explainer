
import json
from pathlib import Path
from auth import require_login

import streamlit as st
from glossary import GLOSSARY


# ---------------------------------
# PROJECT CONFIGURATION
# ---------------------------------

PROJECT_FOLDER = Path(__file__).resolve().parent
DATASET_PATH = PROJECT_FOLDER / "data" / "synthetic_reports.json"


st.set_page_config(
    page_title="AI Medical Report Explainer",
    page_icon="🩺",
    layout="wide"
)

if not require_login():
    st.stop()


# ---------------------------------
# DATASET
# ---------------------------------

def load_dataset():
    with open(DATASET_PATH, "r", encoding="utf-8") as file:
        return json.load(file)


def find_source_sentence(text, term):
    sentences = text.replace("\n", " ").split(".")

    for sentence in sentences:
        if term.lower() in sentence.lower():
            return sentence.strip() + "."

    return "Original source sentence not found."


# ---------------------------------
# REPORT ANALYSIS
# ---------------------------------

def analyze_report(text):
    explanations = []

    for term, explanation in GLOSSARY.items():

        if term.lower() in text.lower():

            explanations.append({
                "term": term,
                "explanation": explanation,
                "source": find_source_sentence(text, term)
            })

    warnings = []

    if "[unreadable]" in text.lower():
        warnings.append("Some report information is unreadable.")

    if "not provided" in text.lower():
        warnings.append("Some information is not provided.")

    if "missing" in text.lower():
        warnings.append("The report indicates that some information is missing.")

    return explanations, warnings


# ---------------------------------
# USER INTERFACE
# ---------------------------------

st.title("📄 AI Medical Report Explainer")

st.write(
    "A prototype designed to help patients and caregivers "
    "understand medical report terminology in plain language."
)

st.info(
    "This prototype is for informational purposes only. "
    "It does not provide diagnosis or treatment recommendations."
)

st.divider()

st.header("1. Select or Upload a Medical Report")

dataset = load_dataset()
reports = dataset["reports"]

report_options = {
    report["report_id"]: report
    for report in reports
}

selected_id = st.selectbox(
    "Choose a synthetic example report:",
    ["None"] + list(report_options.keys())
)

uploaded_file = st.file_uploader(
    "Or upload a text report (.txt)",
    type=["txt"]
)

pasted_text = st.text_area(
    "Or paste your report text here:",
    height=180,
    placeholder="Paste the medical report text here..."
)


# ---------------------------------
# GET INPUT TEXT
# ---------------------------------

report_text = ""
report_source = ""

if uploaded_file is not None:

    report_text = uploaded_file.read().decode(
        "utf-8",
        errors="replace"
    )

    report_source = "Uploaded text file"

elif pasted_text.strip():

    report_text = pasted_text.strip()
    report_source = "Pasted report text"

elif selected_id != "None":

    report_text = report_options[selected_id]["report_text"]
    report_source = "Synthetic dataset: " + selected_id


# ---------------------------------
# ANALYZE BUTTON
# ---------------------------------

if st.button("Explain Medical Report", type="primary"):

    if not report_text.strip():

        st.warning(
            "Please select a synthetic report, upload a TXT file, "
            "or paste report text."
        )

    else:

        explanations, warnings = analyze_report(report_text)

        st.divider()

        st.header("2. Original Medical Report")

        st.caption("Input source: " + report_source)

        st.text_area(
            "Original report text",
            value=report_text,
            height=180,
            disabled=True
        )

        st.header("3. Plain-Language Explanations")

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

        st.header("4. Key Information")

        if explanations:

            for item in explanations:
                st.markdown(
                    "- **" + item["term"] + "**: "
                    + item["source"]
                )

        else:

            st.write(
                "No glossary-based key information was identified."
            )

        st.header("5. Information Warnings")

        if warnings:

            for warning in warnings:
                st.warning(warning)

        else:

            st.success(
                "No predefined missing-information warning was detected."
            )

        st.header("6. Safety Information")

        st.info(
            "This tool provides informational explanations only. "
            "It does not diagnose medical conditions or recommend "
            "treatments. Please discuss medical reports with a "
            "qualified healthcare professional."
        )

st.divider()

st.caption(
    "AI Medical Report Explainer | Prototype v1.0 | "
    "Uses a predefined glossary; no AI model is connected yet."
)
