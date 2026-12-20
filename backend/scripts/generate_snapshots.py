from __future__ import annotations

import json
import sys
from datetime import datetime, timezone
from pathlib import Path

BACKEND_DIR = Path(__file__).resolve().parents[1]
PROJECT_ROOT = BACKEND_DIR.parent
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from app.engine.redline_engine import build_redline_universe  # noqa: E402
from app.services.sec_edgar_client import fetch_edgar_metadata_all  # noqa: E402


def main() -> None:
    edgar_meta = fetch_edgar_metadata_all()
    snapshot = build_redline_universe(edgar_meta)
    snapshot["generated_at_utc"] = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    snapshot["live_edgar_synced"] = len(edgar_meta)

    out_path = PROJECT_ROOT / "frontend" / "data" / "universe.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(snapshot, indent=2), encoding="utf-8")
    print(
        f"Wrote {out_path} | {snapshot['issuer_count']} issuers | "
        f"live EDGAR synced: {len(edgar_meta)}/{snapshot['issuer_count']}"
    )


if __name__ == "__main__":
    main()
