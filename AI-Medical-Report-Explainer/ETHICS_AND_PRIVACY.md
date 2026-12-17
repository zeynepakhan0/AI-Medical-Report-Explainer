
## Privacy and Data Handling

This is an academic prototype. Only synthetic or fictional reports should be used.

Users must not enter real patient names, identification numbers, contact details, or confidential medical records.

### Report Processing

- Report text selected for AI explanation is sent to the external Gemini AI service for processing.
- The application displays a privacy notice before report submission.
- Users should not submit confidential or personally identifiable information.

### Saved Reports

- Reports are stored in the local SQLite database only when the user explicitly chooses to save an analysis.
- A saved record contains the report title, original report text, analysis result, creation date, and associated username.
- Users can access their saved reports through the My Saved Reports section.
- Users can delete their saved reports through the application.
- Saved reports are stored in the local `users.db` file.

### Security Limitations

- Passwords are hashed using PBKDF2-HMAC-SHA256 with random salts.
- SQL statements use parameterized queries.
- Failed login attempts are limited and temporary account lockout is implemented.
- The prototype has not undergone independent security testing.
- The local SQLite database is intended for academic demonstration, not production healthcare data storage.
- The application does not claim to provide production-grade encryption, regulatory compliance, or clinical data protection.

### AI Safety

- The system does not diagnose diseases.
- The system does not recommend medication or treatment.
- The AI is instructed to use information supported by the supplied report.
- Missing or unreadable information should be identified rather than guessed.
- AI-generated explanations may contain errors.
- Users should discuss medical reports with qualified healthcare professionals.

### Text Quality and Source Verification

The prototype checks report text for selected signs of unreadable or corrupted input before starting the analysis. It also checks whether Gemini-generated source quotations appear in the original report text.

These checks are limited safeguards. They do not guarantee that all unreadable input will be detected, that every explanation is supported by its quotation, or that AI-generated content is medically accurate. Human review remains necessary.