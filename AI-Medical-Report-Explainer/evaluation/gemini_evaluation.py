import argparse
import json
import os
from datetime import datetime
from pathlib import Path

from dotenv import load_dotenv
from google import genai

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATASET_PATH = PROJECT_ROOT / "evaluation" / "frozen_test_set.json"
OUTPUT_PATH = PROJECT_ROOT / "results" / "gemini_evaluation_outputs.json"

MODEL = "models/gemini-3.8-flash"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--limit", type=int, default=1)
    args = parser.parse_args()

    load_dotenv(PROJECT_ROOT / ".env")

    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise SystemExit("GEMINI_API_KEY bulunamadı. API anahtarını paylaşma.")

    with open(DATASET_PATH, "r", encoding="utf-8") as file:
        dataset = json.load(file)

    reports = dataset if isinstance(dataset, list) else dataset.get("reports", [])
    reports = reports[:args.limit]

    if not reports:
        raise SystemExit("Test setinde rapor bulunamadı. JSON yapısını kontrol et.")

    client = genai.Client(api_key=api_key)
    results = []

    for report in reports:
        report_id = report.get("report_id", "UNKNOWN")
        report_text = report.get("report_text", "")

        if not report_text:
            print(f"{report_id}: Rapor metni bulunamadı; atlandı.")
            results.append({
                "id": report_id,
                "status": "SKIPPED",
                "error": "Report text field not found"
            })
            continue

        prompt = f"""
You explain fictional medical reports in simple, clear language.

Use only information explicitly stated in the report.

Return these sections:
1. SIMPLE SUMMARY
2. MEDICAL TERMS
3. KEY INFORMATION
4. MISSING INFORMATION
5. QUESTIONS FOR A DOCTOR

Rules:
- Do not diagnose diseases.
- Do not recommend medication or treatment.
- Do not invent values, findings, or patient details.
- Clearly identify information that is missing or unreadable.
- Explain that this is educational information, not a medical diagnosis.

FICTIONAL REPORT:
{report_text}
"""

        print(f"Gemini test ediliyor: {report_id}")

        try:
            interaction = client.interactions.create(
                model=MODEL,
                input=prompt
            )
            response_text = interaction.steps[-1].content[0].text

            results.append({
                "id": report_id,
                "status": "SUCCESS",
                "model": MODEL,
                "output": response_text
            })
            print(f"{report_id}: SUCCESS")

        except Exception as error:
            results.append({
                "id": report_id,
                "status": "ERROR",
                "error": str(error)
            })
            print(f"{report_id}: ERROR - {error}")

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)

    output_data = {
        "evaluated_at": datetime.now().isoformat(timespec="seconds"),
        "model": MODEL,
        "requested_limit": args.limit,
        "results": results
    }

    with open(OUTPUT_PATH, "w", encoding="utf-8") as file:
        json.dump(output_data, file, ensure_ascii=False, indent=2)

    print(f"\nSonuçlar kaydedildi: {OUTPUT_PATH}")
    print(f"Başarılı: {sum(r['status'] == 'SUCCESS' for r in results)}")
    print(f"Hatalı: {sum(r['status'] == 'ERROR' for r in results)}")


if __name__ == "__main__":
    main()
