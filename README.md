# Supply Chain Document Intelligence Agent

A Python service that reads a supply-chain document (purchase order, invoice, or
packing slip) from a PDF, uses an **open-weight LLM** to extract the key fields
into structured JSON, **validates** them against the expected record in a
database, and **flags any discrepancies** for a human to review.

The point of the project is the *validation layer*: an LLM alone can read a
document, but a business needs to know whether what the document says matches
what was actually ordered. That comparison — and the discrepancy flags it
produces — is what turns this from "an LLM wrapper" into a useful tool.

## How it works (high level)

```
PDF ──pdfplumber──> raw text ──LLM (Ollama)──> JSON ──Pydantic──> validated object
                                                                       │
                                          expected PO (MySQL) ─────────┤
                                                                       ▼
                                                            DiscrepancyFlag[]  (info / warning / error)
```

1. **Extract text** from the uploaded PDF.
2. **Ask the LLM** to return *only* JSON matching a strict schema (low temperature).
3. **Parse** that JSON into a Pydantic model; retry once if it doesn't fit, then fail cleanly.
4. **Validate** against the expected purchase order stored in MySQL.
5. **Flag** mismatches (wrong quantity, price out of tolerance, unknown SKU, totals that don't add up, missing fields).

## Tech stack

| Concern        | Choice                                            |
| -------------- | ------------------------------------------------- |
| API            | FastAPI + Uvicorn                                  |
| LLM            | Open-weight models via **Ollama** (default `qwen3:8b`, swappable in `.env`) |
| PDF text       | pdfplumber                                         |
| Data models    | Pydantic                                           |
| Database       | MySQL via SQLAlchemy (PyMySQL driver)             |
| Demo UI        | Streamlit                                          |
| Tests          | pytest                                             |
| Config         | `.env` (python-dotenv)                             |

## Project layout

```
app/
  main.py          FastAPI app + endpoints
  schemas.py       Pydantic models (the structured output + discrepancy flags)
  llm_provider.py  single swappable entry point for all LLM calls
  extractor.py     PDF text -> LLM -> validated Pydantic object
  db.py            SQLAlchemy engine, session, tables
  seed_data.py     inserts fake purchase orders to validate against
  validator.py     compares extracted doc vs expected PO -> discrepancy flags
ui/
  streamlit_app.py upload a PDF, show extracted JSON + flags
tests/
  test_extractor.py
  test_validator.py
sample_docs/       3-4 generated sample PDFs
README.md
requirements.txt
.env.example
```

## API (planned)

| Method | Path              | Purpose                              |
| ------ | ----------------- | ------------------------------------ |
| POST   | `/extract`        | PDF in, structured JSON out          |
| POST   | `/process`        | extract + validate + save            |
| GET    | `/documents`      | list saved documents                 |
| GET    | `/documents/{id}` | fetch one saved document             |

## Setup

Requires **Python 3.11+**, a running **MySQL** server, and **[Ollama](https://ollama.com)**.

```bash
# 1. Create and activate a virtual environment
python -m venv .venv
.venv\Scripts\activate        # Windows
# source .venv/bin/activate   # macOS/Linux

# 2. Install dependencies
pip install -r requirements.txt

# 3. Configure
copy .env.example .env        # Windows  (cp on macOS/Linux)
#   then edit .env with your DB credentials and model name

# 4. Pull the LLM (one time)
ollama pull qwen3:8b

# 5. Run the API
uvicorn app.main:app --reload
#   check http://127.0.0.1:8000/health  ->  {"status": "ok"}
```

## Build roadmap

This project is being built step by step. Current status:

- [x] **Step 1** — skeleton, requirements, `.env.example`, README, git
- [ ] **Step 2** — `schemas.py` (Pydantic output models)
- [ ] **Step 3** — `llm_provider.py` (swappable Ollama client)
- [ ] **Step 4** — `extractor.py` (prompt + JSON-safety/retry)
- [ ] **Step 5** — `db.py` + `seed_data.py` (MySQL tables + seed)
- [ ] **Step 6** — `validator.py` (discrepancy rules)
- [ ] **Step 7** — `main.py` (wire endpoints)
- [ ] **Step 8** — Streamlit UI
- [ ] **Step 9** — pytest tests
- [ ] **Step 10** — generate sample PDFs

## Scope (v1)

Intentionally **out of scope**: Docker, authentication, task queues, and vector
databases. v1 is a focused, readable demonstration of the extract-validate-flag
pipeline.
