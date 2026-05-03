# AI DDR Report Generator

## Project Overview
This project is an automated AI workflow designed to generate a **Detailed Diagnostic Report (DDR)** for building inspections. It was built as a practical assignment for an Applied AI Builder role. 

The system takes unstructured technical data from raw PDF documents (an inspection checklist and a thermal imaging report) and uses a Large Language Model (LLM) to synthesize, structure, and format that data into a client-ready, professional deliverable.

## The Problem
Building inspectors often record raw data on checklists and separate thermal reports. Manually combining this data into a coherent narrative is time-consuming and prone to errors. Furthermore, raw data often contains missing information, conflicting findings, or unclear notes that must be handled carefully in a client-facing report.

## The Solution
This AI system automates the report generation pipeline. It handles "imperfect data" by intelligently mapping findings and applying strict logic rules to produce a standardized 7-section report.

### Key Features
*   **Automated Data Extraction:** Uses `PyMuPDF` to parse text and selectively extract actual site photographs (filtering out irrelevant PDF artifacts like logos).
*   **Intelligent Auto-Discovery:** Implements defensive programming to automatically query the Google Gemini API for available models, bypassing hardcoded version errors or regional restrictions.
*   **Logical Synthesis:** Uses Gemini to cross-reference visual dampness observations with thermal temperature differentials, establishing probable root causes and severity assessments.
*   **Professional Formatting:** Converts the LLM's Markdown output into a styled, downloadable PDF using `xhtml2pdf`, complete with embedded site photos mapped correctly to their respective observations.

## Tech Stack
*   **Python:** Core logic.
*   **Streamlit:** User Interface and file handling.
*   **Google Gemini API:** LLM for reasoning and text generation.
*   **PyMuPDF (fitz):** PDF text and image extraction.
*   **xhtml2pdf & Markdown:** Final PDF generation and styling.

## How to Run

1.  Clone the repository.
2.  Install dependencies: `pip install -r requirements.txt`
3.  Create a `.env` file in the root directory and add your Google API key: `GOOGLE_API_KEY=your_key_here`
4.  Run the application: `streamlit run app.py`

## Limitations & Future Improvements
Currently, the system uses a sequential Regex mapping strategy to embed extracted photos into the final report. Because raw PDFs do not inherently map image metadata to specific text captions (e.g., "Photo 1"), this approach can misalign if images are extracted out of order. 

**Future Improvement:** To make this system robust for production, the extraction pipeline should be upgraded to use a Vision-Language Model (VLM) like Gemini 1.5 Pro Vision. Passing the extracted images alongside the text to the VLM would allow the AI to visually categorize the photos by room, ensuring perfect contextual mapping in the final report.