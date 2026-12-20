from __future__ import annotations

import hmac
from typing import Any, Dict, List

from openai import OpenAI

from app.config import settings


def verify_access_code(submitted: str) -> bool:
    expected = settings.brief_access_code.strip()
    if not expected:
        return True
    return hmac.compare_digest(submitted.strip(), expected)


def _format_context(issuer: Dict[str, Any]) -> str:
    lines: List[str] = [
        f"Issuer: {issuer['name']} ({issuer['ticker']}) | Accession: {issuer['accession']} | Filing Date: {issuer['filing_date']}"
    ]
    for m in issuer["metrics"]:
        lines.append(f"- {m['k']}: {m['v']} ({m['delta']})")
    for sec_key, blocks in issuer["sections"].items():
        for b in blocks:
            lines.append(f"[{b['cite']}] {b['label']}: {b['curr']} | Takeaway: {b['takeaway']}")
    return "\n".join(lines)


def _deterministic_answer(issuer: Dict[str, Any], question: str) -> Dict[str, Any]:
    cites = []
    summaries = []
    for blocks in issuer["sections"].values():
        for b in blocks:
            cites.append(b["cite"])
            summaries.append(f"[{b['cite']}] {b['takeaway']}")
    answer = (
        f"Grounded Answer for {issuer['name']} ({issuer['ticker']}) regarding \"{question}\":\n\n"
        + "\n".join(summaries[:3])
    )
    return {"source": "deterministic", "answer": answer, "citations": cites[:3]}


def answer_filing_question(issuer: Dict[str, Any], question: str) -> Dict[str, Any]:
    context = _format_context(issuer)
    all_cites = [b["cite"] for blocks in issuer["sections"].values() for b in blocks]

    if not settings.openai_api_key:
        return _deterministic_answer(issuer, question)

    prompt = (
        "You are a citation-grounded credit and investment research agent. Answer the user's question "
        "strictly using ONLY the filing excerpts below. Cite exact bracketed references (e.g. [10-K Note 13 · p. 78]) "
        "after each claim. Do not use em-dashes. Keep under 130 words.\n\n"
        f"EXCERPTS:\n{context}\n\n"
        f"QUESTION: {question}"
    )

    try:
        client = OpenAI(api_key=settings.openai_api_key)
        resp = client.chat.completions.create(
            model=settings.openai_model,
            messages=[
                {"role": "system", "content": "Strict citation-grounded SEC filing analyst. Never fabricate numbers."},
                {"role": "user", "content": prompt},
            ],
            temperature=0.15,
            max_tokens=260,
        )
        text = (resp.choices[0].message.content or "").strip()
        if text:
            used_cites = [c for c in all_cites if c in text] or all_cites[:2]
            return {"source": "live", "answer": text, "citations": used_cites}
    except Exception:
        pass

    return _deterministic_answer(issuer, question)
