import json
import re
import sys
from pathlib import Path
from datetime import datetime

# Project paths
PROJECT_FOLDER = Path(__file__).resolve().parent.parent
DATASET_PATH = PROJECT_FOLDER / "data" / "synthetic_reports.json"
RESULTS_FOLDER = PROJECT_FOLDER / "results"
RESULTS_FILE = RESULTS_FOLDER / "baseline_results.md"
# Import the shared glossary from the project root
sys.path.insert(0, str(PROJECT_FOLDER))

from glossary import GLOSSARY


def load_dataset():
    with open(DATASET_PATH, "r", encoding="utf-8") as file:
        return json.load(file)


def find_source_sentence(report_text, term):
    sentences = re.split(r"(?<=[.!?])\s+", report_text)

    for sentence in sentences:
        if term.lower() in sentence.lower():
            return sentence

    return "Source sentence not found."


def analyze_report(report):
    text = report["report_text"]
    expected_terms = report.get("expected_terms", [])

    explanations = []
    uncovered_terms = []

    for term in expected_terms:
        glossary_key = term.lower()

        if glossary_key in GLOSSARY and glossary_key in text.lower():
            explanations.append({
                "term": term,
                "explanation": GLOSSARY[glossary_key],
                "source": find_source_sentence(text, term)
            })
        else:
            uncovered_terms.append(term)

    warnings = []

    if "[unreadable]" in text.lower():
        warnings.append("Some report information is unreadable.")

    if "not provided" in text.lower():
        warnings.append("Some information is not provided.")

    if "missing" in text.lower():
        warnings.append("The report states that some information is missing.")

    return {
        "report_id": report["report_id"],
        "report_type": report["report_type"],
        "original_text": text,
        "explanations": explanations,
        "uncovered_terms": uncovered_terms,
        "warnings": warnings
    }


def create_results_document(results, total_expected, total_explained):
    RESULTS_FOLDER.mkdir(parents=True, exist_ok=True)

    coverage = (
        total_explained / total_expected * 100
        if total_expected else 0
    )

    lines = [
        "# Baseline System - Test Results",
        "",
        "**Project:** AI-Assisted Medical Report Explainer",
        "**Method:** Rule-based glossary and keyword matching",
        "**Dataset:** Synthetic reports only",
        "**Version:** Baseline v1.0",
        "",
        "> All reports are fictional. These results evaluate software behavior, not medical accuracy.",
        "",
        "## 1. Test Overview",
        "",
        f"- Reports tested: {len(results)}",
        f"- Expected terminology items: {total_expected}",
        f"- Terms explained by the glossary: {total_explained}",
        f"- Terminology coverage: {coverage:.1f}%",
        "",
        "## 2. Results by Report",
        ""
    ]

    for result in results:
        lines.extend([
            f"### {result['report_id']} - {result['report_type']}",
            "",
            "**Original report:**",
            "",
            result["original_text"],
            "",
            "**Term explanations:**",
            ""
        ])

        if result["explanations"]:
            for item in result["explanations"]:
                lines.extend([
                    f"- **{item['term']}**: {item['explanation']}",
                    f"  - Source: {item['source']}"
                ])
        else:
            lines.append("- No glossary explanations produced.")

        lines.extend(["", "**Terms not covered by the glossary:**", ""])

        if result["uncovered_terms"]:
            for term in result["uncovered_terms"]:
                lines.append(f"- {term}")
        else:
            lines.append("- None")

        lines.extend(["", "**Information warnings:**", ""])

        if result["warnings"]:
            for warning in result["warnings"]:
                lines.append(f"- {warning}")
        else:
            lines.append("- No missing-information warning detected.")

        lines.append("")

    lines.extend([
        "## 3. Baseline Evaluation",
        "",
        f"- Total reports processed: {len(results)}",
        f"- Expected terminology items: {total_expected}",
        f"- Explained terminology items: {total_explained}",
        f"- Terminology coverage: {coverage:.1f}%",
        "",
        "The baseline system uses predefined glossary entries and keyword matching. "
        "It does not use a generative AI model.",
        "",
        "The system displays the original sentence containing each explained term. "
        "This provides a basic source link, but does not independently verify "
        "whether the explanation is medically complete or correct.",
        "",
        "## 4. Limitations",
        "",
        "- The glossary recognizes only predefined terms.",
        "- Unlisted terms are not explained.",
        "- The system does not generate a complete report summary.",
        "- The system does not provide diagnosis or treatment advice.",
        "- Keyword matching does not guarantee medical accuracy.",
        "",
        "## 5. Conclusion",
        "",
        "Baseline v1.0 provides a simple, reproducible rule-based starting point. "
        "Its results will be compared with the AI-assisted prototype using "
        "the same synthetic test dataset.",
        "",
        f"**Generated:** {datetime.now().strftime('%Y-%m-%d %H:%M')}",
        ""
    ])

    RESULTS_FILE.write_text(
        "\n".join(lines),
        encoding="utf-8"
    )

    return coverage


def main():
    dataset = load_dataset()
    reports = dataset["reports"]

    results = []
    total_expected = 0
    total_explained = 0

    print("\nBASELINE V1.0 - AUTOMATIC TEST")
    print("=" * 45)

    for report in reports:
        result = analyze_report(report)
        results.append(result)

        total_expected += len(report.get("expected_terms", []))
        total_explained += len(result["explanations"])

        print(
            result["report_id"],
            "-",
            len(result["explanations"]),
            "terms explained;",
            len(result["uncovered_terms"]),
            "not covered"
        )

    coverage = create_results_document(
        results,
        total_expected,
        total_explained
    )

    print("=" * 45)
    print("Reports tested:", len(results))
    print("Expected terms:", total_expected)
    print("Terms explained:", total_explained)
    print(f"Terminology coverage: {coverage:.1f}%")
    print("\nResults document created:")
    print(RESULTS_FILE)


if __name__ == "__main__":
    main()
