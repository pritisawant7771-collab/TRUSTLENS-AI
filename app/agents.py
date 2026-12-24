
from typing import Any


class IntakeAgent:
    def run(self, data: dict) -> dict:
        return {
            "url": str(data.get("url") or "").strip(),
            "content": str(data.get("content") or "").strip(),
            "sources": data.get("sources") or [],
            "official_website_url": str(
                data.get("official_website_url") or ""
            ).strip()
        }


class ExtractionAgent:
    def __init__(self, extract_function):
        self.extract_function = extract_function

    def run(self, content: str) -> dict:
        return self.extract_function(content)


class EvidenceAgent:
    def run(self, report: dict) -> dict:
        ledger = report.get("evidence_ledger") or []

        return {
            "evidence_count": len(ledger),
            "unknown_count": sum(
                1 for item in ledger
                if item.get("status") == "UNKNOWN"
            ),
            "evidence_ledger": ledger
        }


class ComparisonAgent:
    def run(self, report: dict) -> dict:
        conflicts = report.get("conflicts") or []

        return {
            "conflicts": conflicts,
            "conflict_count": len(conflicts),
            "comparison_status": (
                "CONFLICTS_FOUND"
                if conflicts
                else "NO_RECORDED_CONFLICTS"
            )
        }


class ReportAgent:
    def run(self, report: dict) -> dict:
        extracted = report.get("extracted") or {}

        return {
            "organization": extracted.get("organization"),
            "role": extracted.get("role"),
            "deadline": extracted.get("deadline"),
            "review_priority": report.get(
                "review_priority", "UNKNOWN"
            ),
            "evidence_ledger": report.get("evidence_ledger") or [],
            "conflicts": report.get("conflicts") or [],
            "disclaimer": (
                "Decision support only. "
                "This report is not a fraud verdict or guarantee."
            )
        }


class TrustLensOrchestrator:
    def __init__(self, extract_function):
        self.intake_agent = IntakeAgent()
        self.extraction_agent = ExtractionAgent(extract_function)
        self.evidence_agent = EvidenceAgent()
        self.comparison_agent = ComparisonAgent()
        self.report_agent = ReportAgent()

    def run_on_report(self, data: dict, review_report: dict) -> dict:
        prepared_data = self.intake_agent.run(data)

        extracted = self.extraction_agent.run(
            prepared_data["content"]
        )

        evidence = self.evidence_agent.run(review_report)
        comparison = self.comparison_agent.run(review_report)
        final_report = self.report_agent.run(review_report)

        return {
            "workflow": "COMPLETED",
            "agents_executed": [
                "IntakeAgent",
                "ExtractionAgent",
                "EvidenceAgent",
                "ComparisonAgent",
                "ReportAgent"
            ],
            "extracted_preview": extracted,
            "evidence_summary": evidence,
            "comparison_summary": comparison,
            "final_report": final_report
        }
