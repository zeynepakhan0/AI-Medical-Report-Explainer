# Baseline vs AI System Comparison

## 1. Purpose

This document compares the project's two report-explanation approaches:

1. **Baseline system:** a deterministic, rule-based approach using a medical-term glossary, keyword matching, and text-pattern extraction.
2. **AI system:** a Gemini-powered approach that processes report text and generates a plain-language explanation.

The comparison focuses on their approaches, demonstrated capabilities, observed test evidence, and limitations. The goal is to explain how the approaches differ, not to assume that one is more accurate in every situation.

## 2. System overview

### Baseline system

The baseline uses predefined terminology and rules to identify known terms and selected information in a report. It provides predictable output for terms and patterns covered by its glossary and rules.

**Main characteristics:**
- Rule-based and deterministic.
- Relies on predefined glossary entries and keyword/pattern matching.
- Does not generate a complete natural-language report summary.
- Performance depends on whether the report wording and terms match the implemented rules.

### AI system

The AI system sends report text to a Gemini model and requests structured, plain-language output. Depending on the workflow, this can include a summary, terminology explanations, key information, missing information, suggested questions, and source references.

**Main characteristics:**
- Uses a generative AI model to interpret report text.
- Can produce a natural-language summary.
- Can explain terms and organise information into separate sections.
- Can respond to a wider variety of wording, but generated content still requires careful verification.

## 3. Feature comparison

| Comparison area | Baseline system | AI system |
|---|---|---|
| Core approach | Predefined rules, glossary, and keyword matching | Gemini-based language-model processing |
| Terminology explanations | Explains terms included in its glossary | Can explain terms in the context of the supplied report |
| Different wording | May miss terms or phrases that do not match its rules | Can often interpret varied wording, but may misunderstand context |
| Plain-language summary | Does not generate a complete report summary | Generates a structured plain-language summary |
| Key information | Extracts information using implemented patterns; output can include irrelevant text | Presents selected information in a structured section |
| Missing information | Uses predefined checks and warning rules; coverage is limited | Can identify potential missing context, but may not identify every omission |
| Suggested questions | Not a core baseline capability | Can generate questions for discussion with a healthcare professional |
| Source references | Does not provide the same AI-generated source-reference workflow | Displays source references; their exact support for each statement still needs review |
| Predictability | More predictable for covered rules and terms | Output may vary and should be checked |
| Main strength | Transparent, repeatable behaviour for known patterns | Broader, more flexible natural-language explanation |
| Main limitation | Limited coverage when wording or terms are not predefined | Possibility of inaccurate or unsupported generated explanations |

## 4. Baseline evaluation evidence

The baseline was evaluated against the project's frozen synthetic test set.

| Metric | Observed result |
|---|---:|
| Synthetic reports in the frozen set | 6 |
| Expected terminology items | 15 |
| Terminology items explained | 14 |
| Terminology coverage | 93.3% |
| Unrecognised expected term | “Clinical findings” in SYN-004 |

The baseline therefore explained 14 of the 15 expected terminology items in this evaluation. The result demonstrates useful coverage of the predefined glossary, while also showing that a term outside the implemented rules can be missed.

The 93.3% figure refers specifically to terminology coverage in this baseline test. It is not an overall medical-accuracy score or a direct measure of user understanding.

## 5. AI system evidence

The AI system was demonstrated through several stages of project testing:

- **Gemini proof of concept:** a fictional glucose report was processed, and the model generated a summary and related explanations.
- **Task 10 integration test:** the application processed the fictional FT-LAB-01 laboratory report and displayed the expected AI sections, including summary, terminology, key information, missing information, suggested questions, and source references.
- **Retest after fixes:** the documented retest covered SYN-001 to SYN-006, FT-01 to FT-10, and additional empty, incomplete, unreadable, and pasted-report input cases. The evidence shows AI-generated sections across the tested report scenarios.

These results demonstrate that the AI workflow was integrated and exercised across the documented synthetic scenarios. However, the project did not establish a systematic, independently reviewed AI accuracy score across all six frozen reports. The AI evidence should therefore be interpreted as functional and scenario-based evidence, not proof that the AI system is more medically accurate than the baseline.

## 6. Observed strengths and limitations

### Baseline system

**Strengths**
- Its rules and glossary entries are predefined.
- Its behaviour is repeatable for recognised terms and supported text patterns.
- Its terminology coverage can be measured against an expected list.
- It provides a useful reference point for comparing the AI workflow.

**Limitations**
- It depends on predefined vocabulary and patterns.
- It may not recognise alternative wording or unfamiliar terms.
- Extracted text can be poorly focused or include unrelated content.
- It does not provide a complete natural-language summary or the same range of explanatory sections as the AI workflow.

### AI system

**Strengths**
- Produces a plain-language summary.
- Organises report content into useful sections.
- Can explain terminology in context.
- Can identify potential missing information and suggest questions for a healthcare professional.
- Was demonstrated with multiple synthetic report types during the retest.

**Limitations**
- Generated explanations may be incomplete, inaccurate, or insufficiently supported by the report.
- Source references being displayed does not automatically establish that each statement is fully supported by the referenced text.
- Output can vary between runs.
- Processing depends on an external Gemini API connection.
- A systematic source-by-source accuracy review and a complete comparative accuracy evaluation have not been established.

## 7. Overall comparison

The baseline and AI system serve different purposes. The baseline offers a deterministic reference for known terminology and patterns. The AI system provides a broader explanation workflow, including summaries and structured sections that the baseline does not generate.

The baseline's measured terminology coverage was 93.3% on the six-report frozen synthetic set. The AI system demonstrated a wider set of functions in the proof of concept, integration test, and retest evidence. These results are not directly equivalent: the baseline figure is a measured terminology-coverage result, while the AI evidence described here is primarily functional and scenario-based.

For that reason, the project does **not** conclude that the AI system is more accurate than the baseline. Instead, the evidence indicates that the AI system offers broader functionality, while the baseline provides a useful deterministic comparison point. Both approaches have limitations and would need further evaluation before any real-world or clinical use.

## 8. Conclusion

The comparison shows the value of combining a simple rule-based baseline with an AI-powered explanation workflow during prototype development. The baseline makes it possible to measure how well predefined terminology is recognised, while the AI system demonstrates how generative AI can produce summaries, contextual explanations, missing-information notes, and suggested questions.

All evaluation examples in this project were synthetic or fictional. The application is an academic prototype, not a medical device or a substitute for professional healthcare advice. Further work should focus on systematic review of AI output accuracy, verification of source support, more robust input handling, and evaluation with real users under an appropriate research process.
