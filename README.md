# TRUSTLENS AI — Evidence-first opportunity review

**Prepared for:** Priti Santosg Sawant  
**College:** K. K. Wagh Engineering Education and Research

TRUSTLENS AI is a prototype that helps a student review a job, internship, scholarship or competition opportunity. It extracts basic fields, flags selected text patterns, and creates an evidence ledger that clearly marks user-supplied URLs as **UNVERIFIED**.

## Important scope
This is a transparent decision-support prototype, not a definitive scam detector. It does not crawl or authenticate external websites. A missing signal is not proof that an opportunity is safe; missing evidence is labelled UNKNOWN.

## Run locally
1. Install Python 3.10 or newer.
2. Open a terminal in this project folder.
3. Create and activate a virtual environment:
   - Windows: `py -m venv .venv` then `.venv\\Scripts\\activate`
   - macOS/Linux: `python3 -m venv .venv` then `source .venv/bin/activate`
4. Install packages: `pip install -r requirements.txt`
5. Start: `uvicorn app.main:app --reload`
6. Open `http://127.0.0.1:8000`

Health check: `http://127.0.0.1:8000/health`

## API
`POST /api/review`
```json
{
  "url": "https://example.org/opportunity",
  "content": "Company: Example Org\\nRole: Data Intern\\nDeadline: 30 December 2026",
  "sources": ["https://example.org/careers"]
}
```

## Project structure
- `app/main.py` — FastAPI application, UI, extraction and review pipeline
- `tests/test_review.py` — API and analysis tests
- `docs/architecture.md` — architecture and design choices
- `docs/demo_script.md` — suggested truthful demo sequence

## Test
Run `pytest -q`.

## Current limitations
- The URL field is stored as context only; the app does not fetch it.
- Source URLs are not authenticated and remain UNVERIFIED.
- Text matching is rule-based, not a trained machine-learning model.
- Priority is a review-priority label, not a probability or fraud score.
- No personal data is saved to a database in this MVP.

## Suggested next development steps
1. Add a safe, allow-listed public-source retrieval service with timeouts and SSRF protections.
2. Add source provenance (publisher, retrieval time, page title, content hash).
3. Add an optional LLM adapter that must cite retrieved evidence and return UNKNOWN when evidence is absent.
4. Add human feedback, regression tests and a documented evaluation dataset.
5. Add deployment only after security and privacy review.
