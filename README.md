# SEC Filing & Covenant Redline Agent

Citation-grounded SEC 10-K/10-Q extraction and multi-quarter redline diffing workbench across six conflict-free S&P 500 issuers (`CAT`, `DE`, `WMT`, `RTX`, `LIN`, `COST`).

## Architecture

- **Live SEC EDGAR Ingestion:** Fetches official latest 10-K accession numbers, filing dates, direct EDGAR archive links, and XBRL Long-Term Debt / Cash balances via SEC EDGAR Submissions & Company Facts APIs.
- **Deterministic Word-Level Redline Engine:** Computes inline and side-by-side diffs across **Debt & Covenants**, **Off-Balance-Sheet & Guarantees**, and **MD&A Risk Shifts**, attaching a SHA-256 provenance checksum to every citation span.
- **Inspectable Agent Execution Trace:** Displays step-by-step pipeline latency, verification status, and normalized JSON extraction schema.
- **Access-Code Gated Filing Q&A:** Allows live citation-grounded questions against the active issuer's filing excerpts (capped at 2 queries/visitor and 20/day globally in SQLite).

## Quick Start

```bash
uv venv .venv
source .venv/bin/activate
uv pip install -r requirements.txt
cp .env.example .env
python backend/scripts/generate_snapshots.py
pytest -q
uvicorn app.main:app --app-dir backend --reload --port 8000
```

## GitHub Actions Secret

Add `SEC_USER_AGENT` (e.g., `YourNameResearch contact@domain.com`) under **Settings -> Secrets and variables -> Actions**.
