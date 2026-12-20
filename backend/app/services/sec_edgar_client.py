from __future__ import annotations

import time
from typing import Any, Dict

import httpx

from app.config import settings
from app.engine.corpus import ISSUER_CORPUS

SUBMISSIONS_URL = "https://data.sec.gov/submissions/CIK{cik}.json"
COMPANY_FACTS_URL = "https://data.sec.gov/api/xbrl/companyfacts/CIK{cik}.json"


def _extract_latest_usd_billions(facts: Dict[str, Any], tags: list[str]) -> float | None:
    us_gaap = facts.get("facts", {}).get("us-gaap", {})
    for tag in tags:
        units = us_gaap.get(tag, {}).get("units", {}).get("USD", [])
        if not units:
            continue
        # Pick most recent 10-K/10-Q point-in-time value
        dated = [u for u in units if u.get("end") and u.get("val") is not None]
        if dated:
            dated.sort(key=lambda x: x["end"], reverse=True)
            return round(float(dated[0]["val"]) / 1e9, 2)
    return None


def fetch_edgar_metadata_all(timeout: float = 12.0) -> Dict[str, Dict[str, Any]]:
    headers = {
        "User-Agent": settings.sec_user_agent,
        "Accept": "application/json",
    }
    out: Dict[str, Dict[str, Any]] = {}
    with httpx.Client(headers=headers, timeout=timeout) as client:
        for item in ISSUER_CORPUS:
            cik = item["cik"]
            ticker = item["ticker"]
            meta: Dict[str, Any] = {}
            try:
                r_sub = client.get(SUBMISSIONS_URL.format(cik=cik))
                if r_sub.status_code == 200:
                    recent = r_sub.json().get("filings", {}).get("recent", {})
                    forms = recent.get("form", [])
                    accs = recent.get("accessionNumber", [])
                    dates = recent.get("filingDate", [])
                    docs = recent.get("primaryDocument", [])
                    for idx, form in enumerate(forms):
                        if form == "10-K":
                            acc = accs[idx]
                            acc_nodash = acc.replace("-", "")
                            doc = docs[idx] if idx < len(docs) else ""
                            meta["accession"] = acc
                            meta["filing_date"] = dates[idx]
                            meta["form"] = form
                            meta["edgar_url"] = (
                                f"https://www.sec.gov/Archives/edgar/data/{int(cik)}/{acc_nodash}/{doc}"
                                if doc
                                else f"https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK={cik}&type=10-K"
                            )
                            break

                r_facts = client.get(COMPANY_FACTS_URL.format(cik=cik))
                if r_facts.status_code == 200:
                    facts_json = r_facts.json()
                    meta["long_term_debt_b"] = _extract_latest_usd_billions(
                        facts_json,
                        ["LongTermDebtNoncurrent", "LongTermDebt", "LongTermDebtAndCapitalLeaseObligations"],
                    )
                    meta["cash_b"] = _extract_latest_usd_billions(
                        facts_json,
                        ["CashAndCashEquivalentsAtCarryingValue", "CashCashEquivalentsAndShortTermInvestments"],
                    )
            except Exception:
                pass

            if meta:
                out[ticker] = meta
            time.sleep(0.15)
    return out
