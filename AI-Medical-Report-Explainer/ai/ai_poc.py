
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found. Check your .env file.")

client = genai.Client(api_key=api_key)

report = """
Fictional medical report for testing:
Fasting glucose: 110 mg/dL.
The reference range is 70-99 mg/dL.
No diagnosis is provided in this report.
"""

prompt = f"""
You are an assistant that explains medical reports in simple language.

Analyze the following fictional report.

Return these sections:
1. SIMPLE SUMMARY: Explain the report in plain language.
2. MEDICAL TERMS: Explain important medical terms.
3. KEY INFORMATION: List the values and findings explicitly stated.
4. MISSING INFORMATION: Identify information that is not provided.
5. QUESTIONS FOR A DOCTOR: Suggest questions the reader could ask.

IMPORTANT RULES:
- Do not diagnose any disease.
- Do not recommend medication or treatment.
- Do not invent information.
- Only use information supported by the report.
- Clearly state when information is missing.
- This explanation does not replace a healthcare professional.

REPORT:
{report}
"""

interaction = client.interactions.create(
    model="models/gemini-3.8-flash",
    input=prompt
)

print("\n--- AI MEDICAL REPORT EXPLANATION ---\n")

result = interaction.steps[-1]
print(result.content[0].text)