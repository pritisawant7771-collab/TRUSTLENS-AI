# TRUSTLENS AI
### Evidence-First Opportunity Review Platform

**A transparent decision-support tool for reviewing jobs, internships, scholarships and competitions.**

---

## About the Project

TRUSTLENS AI is a web-based prototype designed to help students review opportunities using structured information and evidence-based signals.

It extracts important opportunity details, identifies selected text patterns and organizes available information into an evidence ledger.

Its primary goal is to encourage informed decisions through transparency, evidence tracking and clear uncertainty labels.

## Key Features

- **Opportunity Review:** Review job, internship, scholarship and competition information.
- **Information Extraction:** Extract basic fields such as organization, role and deadline.
- **Evidence Comparison:** Compare available details and identify supported, conflicting and unknown information.
- **Transparent Reporting:** Present findings in a structured review report.
- **Uncertainty Labels:** Clearly distinguish verified information from unverified or missing evidence.
- **Student-focused Interface:** Simple dashboard and review workflow.

## Technology Stack

| Component | Technology |
|---|---|
| Backend | Python, FastAPI |
| Frontend | HTML, CSS, JavaScript |
| Testing | Pytest |
| API | REST API |

## Project Architecture

```text
TRUSTLENS-AI/
│
├── app/
│   └── main.py
│
├── docs/
│   ├── architecture.md
│   └── demo_script.md
│
├── tests/
│   └── test_review.py
│
├── README.md
├── requirements.txt
├── .gitignore
└── env.example
```

## Getting Started

### Prerequisites

- Python 3.10 or newer
- pip
- Git

### Installation

1. Clone the repository:

```bash
git clone https://github.com/pritisawant7771-collab/TRUSTLENS-AI.git
```

2. Navigate to the project directory:

```bash
cd TRUSTLENS-AI
```

3. Create a virtual environment:

```bash
py -m venv .venv
```

4. Activate the environment on Windows:

```bash
.venv\Scripts\activate
```

5. Install dependencies:

```bash
pip install -r requirements.txt
```

6. Start the application:

```bash
uvicorn app.main:app --reload
```

7. Open in your browser:

`http://127.0.0.1:8000`

### API Documentation

When the application is running, visit:

`http://127.0.0.1:8000/docs`

## API Endpoint

**POST** `/api/review`

The review endpoint accepts opportunity information and returns a structured analysis.

Example input:

```json
{
  "url": "https://example.org/opportunity",
  "content": "Company: Example Org\nRole: Data Intern\nDeadline: 30 December 2026",
  "sources": ["https://example.org/careers"]
}
```

## Testing

Run the test suite:

```bash
pytest -q
```

## Important Limitations

- This is a prototype, not a definitive scam detector.
- The current implementation uses rule-based text matching, not a trained machine-learning model.
- User-supplied URLs are not authenticated.
- Missing evidence is labelled UNKNOWN and must not be interpreted as proof of safety.
- Review priority is not a fraud probability or risk percentage.
- No personal data is saved to a database in this MVP.

## Future Improvements

- Safe public-source retrieval with strong SSRF protections.
- Source provenance and evidence history.
- Optional evidence-grounded LLM integration.
- Human feedback and evaluation datasets.
- Improved testing, privacy and security.
- Deployment after security review.

## Project Information

**Project:** TRUSTLENS AI  
**Prepared by:** Priti Santosg Sawant  
**Institution:** K. K. Wagh Engineering Education and Research

---

*TRUSTLENS AI — Making opportunity reviews more transparent, evidence-based and understandable.*
