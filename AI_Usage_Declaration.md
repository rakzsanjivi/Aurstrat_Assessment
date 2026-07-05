# AI Usage Declaration
**Project**: AI Mentor Feature  
**Author**: AI Engineering Team, Aurstrat Technology  
**Date**: July 5, 2026  

---

In compliance with the submission requirements, this document declares the extent and nature of Generative AI tools used during the development of the AI Mentor prototype and accompanying documentation.

## 1. AI Tools Utilized
* **Google Gemini 3.5 Flash** (via Antigravity Development Assistant): Used for code generation, structuring markdown reports, and conducting technical research.
* **Google Gemini API (gemini-2.5-flash)**: Used programmatically as the core engine for the working prototype (`main.py`) to evaluate student startup ideas.

## 2. Description of AI Assistance
* **Code Implementation**: AI assisted in drafting the structure of `main.py` (specifically setting up the `google-genai` SDK and Pydantic schemas for structured JSON output) and the report compiler (`generate_report.py`).
* **Technical Writing**: AI was used to draft initial outlines for the **Architecture Decision Report (ADR)** and **Failure Analysis**, which were then refined, expanded, and structured by the engineering team to align with Aurstrat's business constraints.
* **Idea Generation**: AI helped refine the three 200-word startup ideas stored in `ideas.json` to ensure they represented realistic domains (AgTech, Cybersecurity, Digital Health) for testing.

## 3. Human Oversight and Verification
* **Code Review**: Every line of generated Python code was manually inspected to ensure adherence to safety standards, correct variable declarations, and logic flow.
* **Execution & Testing**: The prototype was executed end-to-end in both **Live Mode** and **Mock Mode** using PowerShell, confirming that output results (`results.json`) conform to the target JSON schema.
* **Report Compilation**: The PDF report was compiled programmatically and reviewed using PDF viewer tools to verify formatting, layout, and readability.
