# Architecture

```text
Student
  |
  v
Browser UI (HTML/CSS/JavaScript)
  |
  v
FastAPI API  ---> Input validation (Pydantic)
  |
  v
Review pipeline
  |-- Field extraction (organization, role, deadline, contact)
  |-- Text-signal checks (fees, urgency, guaranteed outcomes)
  |-- Evidence ledger (SUPPORTED / CONFLICTING / UNKNOWN / UNVERIFIED)
  |-- Review-priority rules (transparent deterministic rules)
  |
  v
Structured report + safe next steps
```

## Agentic design direction
The hackathon concept can evolve into bounded specialist agents:
1. Intake and extraction agent
2. Public-source discovery agent
3. Claim comparison agent
4. Evidence ledger agent
5. Explanation and next-step agent

In this MVP, the pipeline is deterministic and modular. It does not pretend that autonomous web research or LLM agents are already implemented. Future agents must use allow-listed public sources, preserve provenance and abstain when evidence is insufficient.

## Trust and safety principles
- Evidence before conclusions.
- Unknown is a valid result.
- User-supplied URLs are not treated as authenticated.
- No definitive fraud verdict.
- Avoid collecting sensitive personal data.
- Human confirmation for consequential decisions.
