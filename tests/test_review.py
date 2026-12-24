from fastapi.testclient import TestClient
from app.main import app, analyze, ReviewRequest, classify_source_url

client = TestClient(app)


def test_health():
    assert client.get("/health").json()["status"] == "ok"


def test_missing_fields_are_unknown():
    result = analyze(
        ReviewRequest(content="A short opportunity announcement")
    )
    assert result["extracted"]["organization"] is None
    assert any(
        x["status"] == "UNKNOWN"
        for x in result["evidence_ledger"]
    )


def test_user_sources_are_not_claimed_verified():
    status = classify_source_url("https://example.org")
    assert status == "UNVERIFIED"


def test_api_rejects_empty_request():
    response = client.post(
        "/api/review",
        json={"url": "", "content": "", "sources": []}
    )
    assert response.status_code == 400


def test_payment_language_is_flagged():
    result = analyze(
        ReviewRequest(
            content="Company: Example\nRole: Intern\nPay a registration fee now"
        )
    )
    assert any(
        "Payment-related" in x
        for x in result["signals"]
    )
