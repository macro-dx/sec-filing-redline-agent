from __future__ import annotations

from fastapi.testclient import TestClient

from app.engine.corpus import ISSUER_TICKERS
from app.engine.redline_engine import build_redline_universe, compute_word_redline
from app.main import app


def test_word_redline_highlights_insertions_and_deletions():
    inline, added, removed = compute_word_redline(
        "Credit facility totaled $10.0 billion expiring 2027.",
        "Credit facility totaled $10.5 billion expiring 2029.",
    )
    assert '<del class="redline-del">' in inline
    assert '<ins class="redline-ins">' in inline
    assert added >= 2
    assert removed >= 2


def test_universe_contains_six_conflict_free_issuers():
    uni = build_redline_universe()
    assert uni["issuer_count"] == 6
    tickers = [x["ticker"] for x in uni["issuers"]]
    assert tickers == ISSUER_TICKERS
    assert "GEV" not in tickers
    for item in uni["issuers"]:
        assert set(item["sections"].keys()) == {"debt", "obs", "mda"}
        assert item["extraction_schema"]["redline_summary"]["citation_grounding_pct"] == 100.0


def test_citation_checksums_present_and_deterministic():
    u1 = build_redline_universe()
    u2 = build_redline_universe()
    c1 = u1["issuers"][0]["sections"]["debt"][0]["checksum"]
    c2 = u2["issuers"][0]["sections"]["debt"][0]["checksum"]
    assert len(c1) == 12
    assert c1 == c2


def test_api_health_and_universe():
    client = TestClient(app)
    assert client.get("/api/health").status_code == 200
    r = client.get("/api/universe")
    assert r.status_code == 200
    assert r.json()["issuer_count"] == 6

    r_cat = client.get("/api/issuers/CAT")
    assert r_cat.status_code == 200
    assert r_cat.json()["ticker"] == "CAT"


def test_qa_requires_valid_access_code():
    client = TestClient(app)
    r = client.post(
        "/api/qa",
        json={
            "ticker": "CAT",
            "question": "Did Caterpillar extend its revolving credit facility?",
            "access_code": "WRONG",
        },
    )
    assert r.status_code == 403
