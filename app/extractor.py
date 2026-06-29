"""PDF text extraction + LLM-based field extraction.

Filled in at Step 4. Flow:
  1) Pull raw text from the PDF (pdfplumber).
  2) Ask the LLM (via llm_provider) for ONLY JSON matching the schema.
  3) Parse into the Pydantic model; on failure, retry once with a stricter
     instruction, then fail cleanly.
"""

# TODO (Step 4): implement pdf_to_text(path) and extract_document(text).
