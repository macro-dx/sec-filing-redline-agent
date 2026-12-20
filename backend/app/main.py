from __future__ import annotations

from contextlib import asynccontextmanager
import json
from typing import Any, AsyncIterator, Dict

from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from app.config import PROJECT_ROOT, settings
from app.engine.corpus import ISSUER_MAP
from app.engine.redline_engine import build_redline_universe
from app.models import FilingQARequest
from app.services.qa_service import answer_filing_question, verify_access_code
from app.store import get_qa_quota, hash_client, init_db, record_qa_usage

SNAPSHOT_PATH = PROJECT_ROOT / "frontend" / "data" / "universe.json"
FRONTEND_DIR = PROJECT_ROOT / "frontend"


@asynccontextmanager
async def lifespan(_app: FastAPI) -> AsyncIterator[None]:
    init_db()
    yield


app = FastAPI(
    title="SEC Filing & Covenant Redline Agent",
    version="0.1.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origin_list,
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)


def _load_universe() -> Dict[str, Any]:
    if SNAPSHOT_PATH.exists():
        return json.loads(SNAPSHOT_PATH.read_text(encoding="utf-8"))
    return build_redline_universe()


@app.get("/api/health")
def health() -> Dict[str, str]:
    return {"status": "ok", "service": "sec-filing-redline-agent"}


@app.get("/api/universe")
def get_universe() -> Dict[str, Any]:
    return _load_universe()


@app.get("/api/issuers/{ticker}")
def get_issuer(ticker: str) -> Dict[str, Any]:
    sym = ticker.upper()
    if sym not in ISSUER_MAP:
        raise HTTPException(status_code=404, detail=f"Issuer '{sym}' not found.")
    universe = _load_universe()
    for item in universe.get("issuers", []):
        if item["ticker"] == sym:
            return item
    raise HTTPException(status_code=404, detail=f"Issuer '{sym}' not found.")


@app.get("/api/qa/status")
def qa_status(request: Request) -> Dict[str, Any]:
    client_ip = request.client.host if request.client else "unknown"
    ua = request.headers.get("user-agent", "unknown")
    quota = get_qa_quota(hash_client(client_ip, ua))
    return {"code_required": bool(settings.brief_access_code.strip()), **quota}


@app.post("/api/qa")
def ask_filing(req: FilingQARequest, request: Request) -> Dict[str, Any]:
    sym = req.ticker.upper()
    if sym not in ISSUER_MAP:
        raise HTTPException(status_code=404, detail=f"Issuer '{sym}' not found.")
    if not verify_access_code(req.access_code):
        raise HTTPException(status_code=403, detail="Invalid access code.")

    client_ip = request.client.host if request.client else "unknown"
    ua = request.headers.get("user-agent", "unknown")
    c_hash = hash_client(client_ip, ua)
    quota = get_qa_quota(c_hash)
    if quota["user_remaining"] <= 0:
        raise HTTPException(status_code=429, detail="Per-user query limit reached (2 queries max).")
    if quota["global_remaining"] <= 0:
        raise HTTPException(status_code=429, detail="Daily global query cap reached (20/day).")

    universe = _load_universe()
    issuer = next((x for x in universe["issuers"] if x["ticker"] == sym), None)
    if issuer is None:
        raise HTTPException(status_code=404, detail=f"Issuer '{sym}' not found.")

    result = answer_filing_question(issuer, req.question)
    record_qa_usage(c_hash, sym)
    updated_quota = get_qa_quota(c_hash)
    return {
        "ticker": sym,
        "source": result["source"],
        "answer": result["answer"],
        "citations": result["citations"],
        "quota": updated_quota,
    }


if FRONTEND_DIR.exists():
    app.mount("/", StaticFiles(directory=str(FRONTEND_DIR), html=True), name="frontend")
