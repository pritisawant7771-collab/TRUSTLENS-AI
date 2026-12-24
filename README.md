# TRUSTLENS AI
### Evidence-First Opportunity Review Platform

**Built by:** Priti Santosh Sawant  
**Institution:** K. K. Wagh Engineering Education and Research

TRUSTLENS AI is an evidence-first opportunity review prototype designed to help students examine job, internship, scholarship and competition opportunities.

It extracts key opportunity details, attempts to retrieve user-provided public source URLs, compares available information, identifies inconsistencies and generates transparent evidence reports.

> Evidence over assumptions. Missing evidence is UNKNOWN, not proof of fraud.

## Key Features

### 1. Opportunity Information Extraction
Extracts:
- Organization name
- Role or opportunity
- Deadline
- Stipend
- Contact information

### 2. Evidence Review
- Accepts opportunity and supporting source URLs.
- Attempts public-source retrieval.
- Records source retrieval status.
- Separates fetched information from authenticated information.

### 3. Evidence Classification

| Status | Meaning |
|---|---|
| SUPPORTED | Available comparison information matches |
| CONFLICTING | Available comparison information differs |
| UNKNOWN | Insufficient information |
| FETCHED_UNVERIFIED | Page fetched, but authenticity is not established |
| INSUFFICIENT_EVIDENCE | Retrieved information is insufficient |

### 4. Five-Agent Modular Workflow

1. **IntakeAgent** – Normalizes submitted information.
2. **ExtractionAgent** – Extracts important opportunity fields.
3. **EvidenceAgent** – Summarizes evidence and unknown entries.
4. **ComparisonAgent** – Summarizes detected conflicts.
5. **ReportAgent** – Generates structured review reports.

These are modular, rule-based workflow components, not fully autonomous LLM agents.

### 5. Dashboard
- Opportunity review dashboard.
- Evidence summary.
- Conflict detection.
- Agent workflow status.
- Review history using browser localStorage.

## Technology Stack

| Component | Technology |
|---|---|
| Backend | Python, FastAPI |
| Frontend | HTML, CSS, JavaScript |
| Validation | Pydantic |
| Source Retrieval | Python HTTP client |
| Local History | Browser localStorage |

## Project Structure

```text
TRUSTLENS_AI_Project/
│
├── app/
│   ├── main.py
│   ├── agents.py
│   ├── source_verifier.py
│   ├── test_conflict.py
│   └── test_source.py
│
├── docs/
├── tests/
├── .env.example
├── .gitignore
├── README.md
└── requirements.txt
```

## Run Locally

**Prerequisites:** Python 3.10 or newer.

1. Create a virtual environment:

```bash
python -m venv .venv
```

2. Activate on Windows:

```powershell
.venv\Scripts\activate
```

3. Install dependencies:

```bash
python -m pip install -r requirements.txt
```

4. Start the application:

```bash
python -m uvicorn app.main:app --reload
```

5. Open:

```text
http://127.0.0.1:8000
```

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/api/review` | Opportunity review |
| POST | `/api/agentic-review` | Review with five-agent workflow |
| GET | `/test-comparison` | Sample comparison scenarios |
| GET | `/health` | Application health check |

Interactive API documentation:

```text
http://127.0.0.1:8000/docs
```

## Testing

Compile the application:

```bash
python -m py_compile app/main.py app/agents.py
```

Manual API testing has been performed through FastAPI Swagger UI.

The sample comparison endpoint demonstrates SUPPORTED, CONFLICTING and UNKNOWN scenarios.

## Current Limitations

- Source retrieval does not independently authenticate an organization or publisher.
- A matching domain does not prove website ownership.
- Text extraction and comparison are rule-based.
- No trained ML fraud-detection model is included.
- The five agents are modular workflow components, not fully autonomous AI agents.
- Review priority is not a fraud probability or verdict.
- Review history uses browser localStorage, not a central database.
- Public production deployment has not yet been established.

## Future Roadmap

1. Improve secure public-source retrieval and URL validation.
2. Add source provenance and retrieval timestamps.
3. Improve independent source verification.
4. Explore evidence-grounded LLM integration.
5. Add human feedback and an evaluation dataset.
6. Improve automated testing and deployment security.

## Privacy and Responsible Use

TRUSTLENS AI is a decision-support prototype, not a definitive fraud detector.

Users should independently confirm important information through trusted official channels.

## Builder Profile

**Priti Santosh Sawant**

K. K. Wagh Engineering Education and Research

GitHub Profile:  
https://github.com/pritisawant7771-collab

Project Repository:  
https://github.com/pritisawant7771-collab/TRUSTLENS-AI

## AI Assistance Disclosure

AI assistance was used for planning, code suggestions, debugging and documentation. Generated suggestions were reviewed and the application was manually tested during development.

---

**TRUSTLENS AI — Evidence over assumptions.**
## Application Preview

### TRUSTLENS AI Dashboard

![TRUSTLENS AI Dashboard](screenshots/TRUSTLENS_Full_Dashboard.jpeg)             ## Review Report Screenshots

### Part 1 – Opportunity Review
![Review Part 1](screenshots/TRUSTLENS_Review_Part1.png)

### Part 2 – Evidence Quality
![Review Part 2](screenshots/TRUSTLENS_Review_Part2.png)

### Part 3 – Evidence Ledger
![Review Part 3](screenshots/TRUSTLENS_Review_Part3.png)

### Part 4 – Five-Agent Workflow
![Five Agent Workflow](screenshots/TRUSTLENS_Review_Part4_Agents.png)          