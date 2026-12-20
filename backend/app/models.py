from __future__ import annotations

from pydantic import BaseModel, Field


class FilingQARequest(BaseModel):
    ticker: str = Field(..., min_length=1, max_length=10)
    question: str = Field(..., min_length=5, max_length=320)
    access_code: str = Field(..., min_length=1, max_length=64)
