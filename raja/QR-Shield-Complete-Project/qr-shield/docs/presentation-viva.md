# Presentation Outline and Viva

## 10-slide outline
1. **Title** — QR Shield: QR Code Security Scanner; student/team details.
2. **Problem** — QR phishing, hidden destinations and unsafe scanning habits.
3. **Objectives** — Inspect QR contents before visiting links; provide understandable warnings.
4. **Features** — Image upload, live camera, URL analysis, threat lookup, reports and history.
5. **Technology Stack** — Python, Flask, OpenCV, JavaScript, SQLite and optional VirusTotal.
6. **Architecture** — Browser → decoder → analyzer → optional threat lookup → SQLite/report.
7. **Security Design** — No automatic URL opening, upload validation, secrets in environment, camera permission.
8. **Demonstration** — Upload QR, scan with camera, inspect findings and history.
9. **Testing and Limitations** — Automated tests, browser compatibility, false positives/negatives, reputation gaps.
10. **Conclusion and Future Scope** — More decoders, improved domain intelligence, accessibility and deployment hardening.

## Viva questions and answers

1. **What is QR phishing (quishing)?**  
   It is phishing that uses a QR code to hide or deliver a deceptive destination.

2. **What does QR Shield do?**  
   It decodes QR content and analyzes URLs before users decide whether to visit them.

3. **Why should the app not open a scanned URL automatically?**  
   Automatic navigation could expose the user to a harmful site. Inspection should happen first.

4. **What is URL validation?**  
   It checks whether a string follows expected URL structure and allowed protocols. It does not prove a site is safe.

5. **What is threat intelligence?**  
   Information about known threats, such as URL reputation records, used to support security decisions.

6. **Why is VirusTotal optional?**  
   API access can be rate-limited, unavailable or have privacy implications. The app must still work offline.

7. **What is a false positive?**  
   A legitimate URL is flagged as suspicious.

8. **What is a false negative?**  
   A malicious URL is not flagged by the checks.

9. **Why use SQLite?**  
   It is lightweight, local and simple for a student project.

10. **How does live scanning work?**  
    The browser requests camera permission and uses BarcodeDetector to decode QR content, then sends text to Flask for analysis.

11. **Why use SHA-256 nowhere in the QR URL workflow?**  
    QR Shield analyzes URL structure and reputation; hashing is more relevant to file identity or lookup identifiers, not proof of URL safety.

12. **How are API keys protected?**  
    They are read from server-side environment variables and are not embedded in frontend code.

13. **What is the biggest limitation?**  
    No heuristic or reputation service can guarantee that a URL is safe.

14. **How do you reduce server-side request forgery risk?**  
    The app does not fetch arbitrary user-provided destinations.

15. **What would you improve next?**  
    Add more threat feeds, better internationalized-domain warnings, accessibility improvements and hardened deployment controls.
