from __future__ import annotations

from typing import Any, Dict, List

# 6 Curated Conflict-Free S&P 500 Issuers (XLP / XLI / XLB) with official SEC CIKs
ISSUER_CORPUS: List[Dict[str, Any]] = [
    {
        "ticker": "CAT",
        "cik": "0000018230",
        "name": "Caterpillar Inc.",
        "sector": "XLI Industrials",
        "severity": "med",
        "filings_label": "FY2025 10-K vs. FY2024 10-K",
        "fallback_accession": "0000018230-26-000014",
        "fallback_filing_date": "2026-02-14",
        "metrics": [
            {"k": "Global Credit Facility", "sub": "Committed revolving lines", "v": "$10.50B", "delta": "+$0.50B YoY", "cls": "green"},
            {"k": "Consolidated Net Worth Min", "sub": "Financial maintenance covenant", "v": "$9.00B", "delta": "Headroom +$10.4B", "cls": "green"},
            {"k": "Cat Financial Debt / Equity", "sub": "Captive finance leverage cap", "v": "10.0x Max", "delta": "Actual 7.6x (+0.4x)", "cls": "amber"},
            {"k": "Commercial Paper Outstanding", "sub": "Short-term liquidity draw", "v": "$6.85B", "delta": "+$0.92B YoY", "cls": "amber"},
            {"k": "Guarantees & Indemnities", "sub": "Off-balance-sheet max exposure", "v": "$1.42B", "delta": "+8.4% YoY", "cls": "red"},
        ],
        "sections": {
            "debt": [
                {
                    "label": "Global Revolving Credit Facility Extension",
                    "cite": "10-K Note 13 · p. 78",
                    "risk": "good",
                    "risk_label": "Liquidity Positive",
                    "prior": "We maintain three global credit facilities totaling $10.0 billion available for general corporate purposes and commercial paper backstop, expiring in September 2027.",
                    "curr": "We maintain three global credit facilities totaling $10.5 billion available for general corporate purposes and commercial paper backstop, with the 5-year tranche extended through September 2029.",
                    "takeaway": "Revolver upsize (+$500M) and 2-year maturity extension strengthen liquidity buffer ahead of 2026-2027 Cat Financial note maturities.",
                },
                {
                    "label": "Captive Finance Leverage & Support Agreement",
                    "cite": "10-K Note 13 · p. 79",
                    "risk": "med",
                    "risk_label": "Watch · Leverage",
                    "prior": "Under the Support Agreement, Caterpillar agrees to maintain Cat Financial's ratio of debt to equity at no greater than 10.0 to 1. Actual ratio stood at 7.2 to 1.",
                    "curr": "Under the Support Agreement, Caterpillar agrees to maintain Cat Financial's ratio of debt to equity at no greater than 10.0 to 1. Actual ratio rose to 7.6 to 1 due to higher dealer inventory financing.",
                    "takeaway": "Still 2.4x inside the 10.0x support trigger, but dealer inventory receivables drove +0.4x leverage drift in FY2025.",
                },
            ],
            "obs": [
                {
                    "label": "Third-Party Residual Value Guarantees",
                    "cite": "10-K Note 21 · p. 94",
                    "risk": "high",
                    "risk_label": "Off-B/S Expansion",
                    "prior": "Maximum potential future payments under third-party customer financing guarantees and residual value commitments totaled $1.31 billion.",
                    "curr": "Maximum potential future payments under third-party customer financing guarantees and residual value commitments totaled $1.42 billion, reflecting expanded mining fleet leasing.",
                    "takeaway": "Contingent guarantee exposure grew +8.4% YoY; monitor secondary used-equipment pricing in mining and construction.",
                }
            ],
            "mda": [
                {
                    "label": "Tariff & Supply Chain Margin Sensitivity",
                    "cite": "10-K Item 1A · p. 19",
                    "risk": "med",
                    "risk_label": "New Risk Clause",
                    "prior": "Changes in international trade policies or tariffs could increase component sourcing costs across our global manufacturing footprint.",
                    "curr": "Expanded bilateral tariff schedules and steel/component duties could materially compress Construction Industries operating margins if price realization lags input inflation.",
                    "takeaway": "Language shifted from generic boilerplate ('could increase') to segment-specific margin compression risk ('materially compress Construction Industries').",
                }
            ],
        },
    },
    {
        "ticker": "DE",
        "cik": "0000315189",
        "name": "Deere & Company",
        "sector": "XLI Industrials",
        "severity": "high",
        "filings_label": "FY2025 10-K vs. FY2024 10-K",
        "fallback_accession": "0000315189-26-000009",
        "fallback_filing_date": "2025-12-12",
        "metrics": [
            {"k": "Committed Credit Lines", "sub": "Multi-year bank revolvers", "v": "$10.50B", "delta": "Unchanged", "cls": "green"},
            {"k": "Equipment Ops Net Debt", "sub": "Ex-Financial Services", "v": "$3.85B", "delta": "+$1.10B YoY", "cls": "red"},
            {"k": "JDCC Fixed-Charge Cov.", "sub": "Support agreement floor", "v": "1.05x Min", "delta": "Actual 1.24x (-0.18x)", "cls": "red"},
            {"k": "Securitized Receivables", "sub": "ABS funding reliance", "v": "$9.40B", "delta": "+12.2% YoY", "cls": "amber"},
            {"k": "Dealer Floorplan Exposure", "sub": "Wholesale credit risk", "v": "$7.90B", "delta": "+6.5% YoY", "cls": "amber"},
        ],
        "sections": {
            "debt": [
                {
                    "label": "JDCC Fixed-Charge Coverage Compression",
                    "cite": "10-K Note 17 · p. 84",
                    "risk": "high",
                    "risk_label": "Covenant Drift",
                    "prior": "Deere & Company maintains a fixed-charge coverage ratio at John Deere Capital Corporation (JDCC) of not less than 1.05 to 1. Realized coverage was 1.42 to 1.",
                    "curr": "Deere & Company maintains a fixed-charge coverage ratio at John Deere Capital Corporation (JDCC) of not less than 1.05 to 1. Realized coverage narrowed to 1.24 to 1 amid elevated funding rates.",
                    "takeaway": "Coverage cushion compressed 18 bps YoY; higher benchmark rates plus softer ag equipment volumes require close monitoring of JDCC interest margins.",
                }
            ],
            "obs": [
                {
                    "label": "Retail Note Securitization Recourse",
                    "cite": "10-K Note 14 · p. 76",
                    "risk": "med",
                    "risk_label": "Funding Mix",
                    "prior": "Securitized retail notes outstanding totaled $8.38 billion with restricted cash reserve accounts of 1.0%.",
                    "curr": "Securitized retail notes outstanding increased to $9.40 billion with restricted cash reserve accounts raised to 1.25% to maintain AAA tranche credit enhancement.",
                    "takeaway": "+25 bps increase in required ABS cash reserve signals slightly higher delinquency assumptions in farm equipment securitizations.",
                }
            ],
            "mda": [
                {
                    "label": "Large Ag Downcycle & Used Inventory",
                    "cite": "10-K Item 7 · p. 34",
                    "risk": "high",
                    "risk_label": "Guidance Caution",
                    "prior": "North American large agriculture demand is moderating from cyclical peaks while dealer used inventory remains manageable.",
                    "curr": "North American large agriculture demand faces sustained farm-income pressure; we have implemented targeted factory underproduction to clear elevated late-model used inventory.",
                    "takeaway": "Explicit shift to 'factory underproduction' confirms trough-cycle margin pressure over the next 2-3 quarters.",
                }
            ],
        },
    },
    {
        "ticker": "WMT",
        "cik": "0000104169",
        "name": "Walmart Inc.",
        "sector": "XLP Consumer Staples",
        "severity": "low",
        "filings_label": "FY2026 10-K vs. FY2025 10-K",
        "fallback_accession": "0000104169-26-000021",
        "fallback_filing_date": "2026-03-14",
        "metrics": [
            {"k": "Undrawn Credit Facilities", "sub": "364-day & 5-year lines", "v": "$15.00B", "delta": "100% Undrawn", "cls": "green"},
            {"k": "Lease-Adjusted Debt / EBITDA", "sub": "Rating agency metric", "v": "1.45x", "delta": "-0.12x YoY", "cls": "green"},
            {"k": "Negative Pledge Covenant", "sub": "Senior unsecured notes", "v": "Standard", "delta": "No carve-out changes", "cls": "green"},
            {"k": "Supply Chain Finance", "sub": "Confirmed payables program", "v": "$5.40B", "delta": "+3.1% YoY", "cls": "green"},
            {"k": "Finance Lease Obligations", "sub": "Automated FC buildout", "v": "$6.15B", "delta": "+$0.48B YoY", "cls": "amber"},
        ],
        "sections": {
            "debt": [
                {
                    "label": "Senior Notes Refinancing & Undrawn Backstop",
                    "cite": "10-K Note 7 · p. 62",
                    "risk": "good",
                    "risk_label": "Stable · AA",
                    "prior": "The Company had $15.0 billion in undrawn lines of credit with no financial maintenance covenants that restrict borrowing capacity.",
                    "curr": "The Company maintained $15.0 billion in undrawn lines of credit with no financial maintenance covenants; weighted-average debt maturity lengthened from 9.4 to 10.1 years.",
                    "takeaway": "Fortress AA credit profile with zero financial maintenance triggers and extended maturity ladder.",
                }
            ],
            "obs": [
                {
                    "label": "Supply Chain Finance Program Disclosure (ASU 2022-04)",
                    "cite": "10-K Note 1 · p. 51",
                    "risk": "good",
                    "risk_label": "Transparent",
                    "prior": "Obligations confirmed as valid under supplier finance programs totaled $5.24 billion at fiscal year-end.",
                    "curr": "Obligations confirmed as valid under supplier finance programs totaled $5.40 billion at fiscal year-end, tracking consolidated inventory growth.",
                    "takeaway": "Supplier finance usage grew strictly in line with revenue (+3.1%), showing no artificial working-capital stretching.",
                }
            ],
            "mda": [
                {
                    "label": "AI & Supply Chain Automation CapEx",
                    "cite": "10-K Item 7 · p. 41",
                    "risk": "good",
                    "risk_label": "Margin Accretive",
                    "prior": "Capital expenditures are focused on store remodels and initial e-commerce fulfillment automation.",
                    "curr": "Capital expenditures prioritize automated regional distribution centers and AI-driven inventory routing, targeting 30-50 bps of fulfillment cost leverage.",
                    "takeaway": "Management quantified automation payback (30-50 bps fulfillment leverage), supporting EBITDA margin durability.",
                }
            ],
        },
    },
    {
        "ticker": "RTX",
        "cik": "0000101829",
        "name": "RTX Corporation",
        "sector": "XLI Industrials",
        "severity": "med",
        "filings_label": "FY2025 10-K vs. FY2024 10-K",
        "fallback_accession": "0000101829-26-000011",
        "fallback_filing_date": "2026-02-05",
        "metrics": [
            {"k": "Revolving Credit Facility", "sub": "Committed senior bank line", "v": "$5.00B", "delta": "100% Undrawn", "cls": "green"},
            {"k": "Total Debt / Capitalization", "sub": "Bank credit agreement cap", "v": "65% Max", "delta": "Actual 41.2% (-1.4%)", "cls": "green"},
            {"k": "GTF Fleet Reserve Balance", "sub": "Powdered metal remediation", "v": "$2.85B", "delta": "-$0.75B settled", "cls": "amber"},
            {"k": "Customer Financing Guarantees", "sub": "Aircraft engine support", "v": "$1.94B", "delta": "+4.2% YoY", "cls": "amber"},
            {"k": "Unfunded Pension Liability", "sub": "Legacy defense plans", "v": "$3.10B", "delta": "-$0.42B YoY", "cls": "green"},
        ],
        "sections": {
            "debt": [
                {
                    "label": "Debt-to-Capitalization Covenant Headroom",
                    "cite": "10-K Note 10 · p. 71",
                    "risk": "good",
                    "risk_label": "Deleveraging",
                    "prior": "Our $5.0 billion revolving credit agreement contains a maximum debt-to-total-capitalization covenant of 65%. Actual ratio was 42.6% following accelerated share repurchases.",
                    "curr": "Our $5.0 billion revolving credit agreement contains a maximum debt-to-total-capitalization covenant of 65%. Actual ratio improved to 41.2% as free cash flow funded $2.2 billion in debt reduction.",
                    "takeaway": "Post-ASR deleveraging is tracking ahead of schedule with 23.8 percentage points of covenant headroom.",
                }
            ],
            "obs": [
                {
                    "label": "Pratt & Whitney GTF Customer Compensation Accruals",
                    "cite": "10-K Note 18 · p. 88",
                    "risk": "med",
                    "risk_label": "Contingent Liability",
                    "prior": "Estimated airline compensation commitments for Geared Turbofan (GTF) engine inspections remain subject to shop visit turnaround times.",
                    "curr": "Estimated airline compensation commitments for Geared Turbofan (GTF) engine inspections narrowed to $2.85 billion remaining cash outflow, with 72% of affected carrier agreements finalized.",
                    "takeaway": "Tail uncertainty around GTF airline settlements is shrinking as bilateral agreements lock in fixed cash schedules.",
                }
            ],
            "mda": [
                {
                    "label": "Defense Backlog & Fixed-Price Contract Risk",
                    "cite": "10-K Item 7 · p. 37",
                    "risk": "med",
                    "risk_label": "Execution Watch",
                    "prior": "Fixed-price development contracts at Raytheon represent a modest share of total defense backlog.",
                    "curr": "Fixed-price development contracts at Raytheon remain exposed to engineering labor inflation, though new international Patriot and radar orders carry inflation-indexed escalation clauses.",
                    "takeaway": "New international bookings improve margin protection via explicit price escalation clauses.",
                }
            ],
        },
    },
    {
        "ticker": "LIN",
        "cik": "0001707925",
        "name": "Linde plc",
        "sector": "XLB Materials",
        "severity": "low",
        "filings_label": "FY2025 10-K vs. FY2024 10-K",
        "fallback_accession": "0001707925-26-000018",
        "fallback_filing_date": "2026-02-26",
        "metrics": [
            {"k": "Revolving Credit Facilities", "sub": "Multi-currency bank lines", "v": "$5.00B", "delta": "Extended to 2030", "cls": "green"},
            {"k": "Net Debt / EBITDA", "sub": "A2/A target corridor", "v": "1.62x", "delta": "+0.08x YoY", "cls": "green"},
            {"k": "Financial Maintenance Cov.", "sub": "Bank facility covenants", "v": "None", "delta": "Covenant-lite IG", "cls": "green"},
            {"k": "Take-or-Pay Backlog", "sub": "Contracted on-site gas", "v": "$10.2B", "delta": "+$1.4B YoY", "cls": "green"},
            {"k": "JV Debt Guarantees", "sub": "Unconsolidated affiliates", "v": "$0.64B", "delta": "+$0.05B YoY", "cls": "green"},
        ],
        "sections": {
            "debt": [
                {
                    "label": "Multi-Currency Revolver Extension & Zero Financial Covenants",
                    "cite": "10-K Note 11 · p. 66",
                    "risk": "good",
                    "risk_label": "Liquidity Positive",
                    "prior": "Linde maintains a $5.0 billion unsecured revolving credit facility expiring in December 2028 with no financial maintenance covenants.",
                    "curr": "Linde maintains a $5.0 billion unsecured revolving credit facility extended through December 2030 with no financial maintenance covenants and full commercial paper backstop.",
                    "takeaway": "Benchmark Single-A industrial gas credit with zero maintenance covenants and 5-year committed bank liquidity.",
                }
            ],
            "obs": [
                {
                    "label": "Clean Hydrogen Project JV Commitments",
                    "cite": "10-K Note 17 · p. 81",
                    "risk": "good",
                    "risk_label": "Contracted CapEx",
                    "prior": "Contractual capital commitments for unconsolidated clean energy joint ventures totaled $0.59 billion.",
                    "curr": "Contractual capital commitments for unconsolidated clean energy joint ventures rose to $0.64 billion, backed by 15-year investment-grade take-or-pay offtake agreements.",
                    "takeaway": "Incremental JV commitments are fully insulated by long-term take-or-pay energy pass-through contracts.",
                }
            ],
            "mda": [
                {
                    "label": "European Industrial Volume & Energy Pass-Through",
                    "cite": "10-K Item 7 · p. 29",
                    "risk": "med",
                    "risk_label": "Regional Macro",
                    "prior": "EMEA industrial gas volumes declined modestly amid subdued manufacturing activity.",
                    "curr": "EMEA industrial gas volumes remained soft in chemicals and metals, though contractual energy cost pass-through and base-fee pricing expanded EMEA operating margin by 110 bps.",
                    "takeaway": "Pricing discipline and automatic power/gas pass-through protected margins despite weak European industrial output.",
                }
            ],
        },
    },
    {
        "ticker": "COST",
        "cik": "0000909832",
        "name": "Costco Wholesale Corp.",
        "sector": "XLP Consumer Staples",
        "severity": "low",
        "filings_label": "FY2025 10-K vs. FY2024 10-K",
        "fallback_accession": "0000909832-25-000044",
        "fallback_filing_date": "2025-10-08",
        "metrics": [
            {"k": "Cash & Short-Term Inv.", "sub": "Unrestricted liquidity", "v": "$11.20B", "delta": "+$1.35B YoY", "cls": "green"},
            {"k": "Total Debt (Ex-Leases)", "sub": "Senior fixed-rate notes", "v": "$5.80B", "delta": "Net Cash +$5.4B", "cls": "green"},
            {"k": "Bank Credit Facilities", "sub": "Global working capital lines", "v": "$1.25B", "delta": "Unchanged", "cls": "green"},
            {"k": "Membership Fee Renewal", "sub": "US & Canada recurring rate", "v": "92.9%", "delta": "+0.2% YoY", "cls": "green"},
            {"k": "Operating Lease Liabilities", "sub": "Warehouse land leases", "v": "$2.58B", "delta": "+$0.14B YoY", "cls": "green"},
        ],
        "sections": {
            "debt": [
                {
                    "label": "Net Cash Balance Sheet & Fixed-Rate Note Ladder",
                    "cite": "10-K Note 4 · p. 54",
                    "risk": "good",
                    "risk_label": "Net Cash · AA",
                    "prior": "All senior notes bear fixed interest rates ranging from 1.375% to 3.00% with no financial maintenance covenants.",
                    "curr": "All senior notes bear fixed interest rates ranging from 1.375% to 3.00% with no financial maintenance covenants; cash and equivalents exceed total funded debt by $5.4 billion.",
                    "takeaway": "Ultra-low fixed coupon stack (weighted average ~1.8%) with massive net-cash liquidity buffer.",
                }
            ],
            "obs": [
                {
                    "label": "Letters of Credit & Import Trade Guarantees",
                    "cite": "10-K Note 11 · p. 69",
                    "risk": "good",
                    "risk_label": "Low Exposure",
                    "prior": "Standby letters of credit issued for merchandise imports and workers' compensation totaled $395 million.",
                    "curr": "Standby letters of credit issued for merchandise imports and workers' compensation totaled $418 million, representing less than 0.2% of annual revenue.",
                    "takeaway": "Immaterial off-balance-sheet footprint relative to scale and cash generation.",
                }
            ],
            "mda": [
                {
                    "label": "Membership Fee Increase Flow-Through",
                    "cite": "10-K Item 7 · p. 26",
                    "risk": "good",
                    "risk_label": "Cash Flow Catalyst",
                    "prior": "Effective September 2024, US and Canada annual membership fees increased by $5 for Gold Star and $10 for Executive tiers.",
                    "curr": "The September 2024 membership fee increase is phasing cleanly into deferred revenue with zero measurable churn impact (92.9% renewal rate).",
                    "takeaway": "High-margin recurring membership fee uplift flows nearly 100% to operating income over the next 4 quarters.",
                }
            ],
        },
    },
]

ISSUER_MAP: Dict[str, Dict[str, Any]] = {item["ticker"]: item for item in ISSUER_CORPUS}
ISSUER_TICKERS: List[str] = [item["ticker"] for item in ISSUER_CORPUS]
