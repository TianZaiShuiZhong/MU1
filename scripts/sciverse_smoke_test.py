"""Minimal Sciverse API smoke test.

Usage:
  python scripts/sciverse_smoke_test.py
"""

from __future__ import annotations

import json
import os
import sys
from typing import Any

import requests


def load_dotenv(path: str = ".env") -> None:
    if not os.path.exists(path):
        return
    with open(path, "r", encoding="utf-8") as f:
        for raw in f:
            line = raw.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            key = key.strip()
            value = value.strip()
            if key and key not in os.environ:
                os.environ[key] = value


load_dotenv()
BASE_URL = os.getenv("SCIVERSE_BASE_URL", "https://api.sciverse.space")
API_KEY = os.getenv("SCIVERSE_API_KEY")
TIMEOUT = int(os.getenv("SCIVERSE_TIMEOUT", "30"))


def auth_headers() -> dict[str, str]:
    if not API_KEY:
        raise RuntimeError("Missing SCIVERSE_API_KEY in environment.")
    return {
        "Authorization": f"Bearer {API_KEY}",
        "Accept": "application/json",
    }


def request_json(method: str, path: str, **kwargs: Any) -> Any:
    base = BASE_URL.rstrip("/")
    candidates = [f"{base}{path}"]
    if path.startswith("/api/"):
        candidates.append(f"{base}{path[4:]}")

    last_exc: Exception | None = None
    for url in candidates:
        try:
            resp = requests.request(method, url, headers=auth_headers(), timeout=TIMEOUT, **kwargs)
            resp.raise_for_status()
            return resp.json()
        except Exception as exc:  # pylint: disable=broad-except
            last_exc = exc

    assert last_exc is not None
    raise last_exc


def main() -> int:
    # 1) Lightweight health/sanity: meta-catalog
    catalog = request_json("GET", "/api/meta-catalog")
    # 2) Minimal semantic query: meta-search
    # Payload shape may vary by API release, so this step is best-effort.
    payload = {"query": "protein design luciferase", "top_k": 3}
    search: Any
    search_error = None
    try:
        search = request_json("POST", "/api/meta-search", json=payload)
    except Exception as exc:  # pylint: disable=broad-except
        search = {}
        search_error = str(exc)

    summary = {
        "status": "sciverse_api_reachable",
        "meta_catalog_type": type(catalog).__name__,
        "meta_search_type": type(search).__name__,
        "meta_search_preview": search if isinstance(search, dict) else {"items": len(search)},
        "meta_search_error": search_error,
    }
    print(json.dumps(summary, ensure_ascii=False, indent=2)[:2000])
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:  # pylint: disable=broad-except
        print(f"[sciverse_smoke_test] failed: {exc}", file=sys.stderr)
        raise SystemExit(1)
