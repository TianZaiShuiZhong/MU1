#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Expand LuxAlign samples with Sciverse agentic-search snippets.

This script appends new `needs_review` samples generated from Sciverse hits.
It does not overwrite existing sample IDs.
"""

from __future__ import annotations

import argparse
import json
import os
import re
from pathlib import Path
from typing import Any, Dict, List

import requests


BASE_DIR = Path(__file__).resolve().parents[1]
JSONL_PATH = BASE_DIR / "dataset" / "sci_align_luxsit_samples.jsonl"
JSON_PATH = BASE_DIR / "dataset" / "sci_align_luxsit_samples.json"
DEFAULT_BASE_URL = "https://api.sciverse.space"
DEFAULT_TIMEOUT = 30

QUERIES = [
    "de novo luciferase design protein stability",
    "protein sequence design model experimental validation",
    "enzyme engineering mutation activity improvement",
    "zero-shot protein design success prediction",
    "generative AI enzyme design substrate specificity",
    "directed evolution enzyme activity thermostability",
    "protein mutation catalytic efficiency Km kcat",
    "computational protein design AlphaFold experimental assay",
    "bioluminescence reporter luciferase multiplexed imaging",
    "protein folding confidence pLDDT designability benchmark",
    "sequence to structure function alignment protein engineering",
    "enzyme substrate promiscuity variant screening",
    "de novo enzyme design Rosetta ProteinMPNN",
    "wet lab validation of generative protein design",
    "protein design binding pocket mutation analysis",
]


def load_dotenv(path: Path) -> None:
    if not path.exists():
        return
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip()
        if key and key not in os.environ:
            os.environ[key] = value


def load_jsonl(path: Path) -> List[Dict[str, Any]]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def save_all(rows: List[Dict[str, Any]]) -> None:
    JSONL_PATH.write_text(
        "\n".join(json.dumps(row, ensure_ascii=False) for row in rows) + "\n",
        encoding="utf-8",
    )
    payload = json.loads(JSON_PATH.read_text(encoding="utf-8"))
    payload["samples"] = rows
    JSON_PATH.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def slug(text: str, limit: int = 48) -> str:
    cleaned = re.sub(r"[^a-zA-Z0-9]+", "_", text).strip("_")
    if not cleaned:
        return "sciverse_doc"
    return cleaned[:limit]


def detect_alignment_type(text: str) -> str:
    lower = text.lower()
    if "fig." in lower or "figure" in lower:
        return "figure_caption_alignment"
    if "table" in lower:
        return "table_text_alignment"
    if "mutation" in lower or "mutant" in lower:
        return "mutation_function_alignment"
    if "method" in lower or "screen" in lower or "assay" in lower or "designed" in lower:
        return "method_result_alignment"
    return "object_goal_alignment"


def modalities_for(alignment_type: str) -> List[str]:
    if alignment_type == "figure_caption_alignment":
        return ["text", "figure"]
    if alignment_type == "table_text_alignment":
        return ["text", "table"]
    return ["text"]


def extract_entities(title: str, chunk: str, query: str) -> List[str]:
    pool = f"{title} {query} {chunk}"
    tokens = re.findall(r"[A-Za-z][A-Za-z0-9\\-]{2,}", pool)
    keep: List[str] = []
    seen = set()
    for tok in tokens:
        key = tok.lower()
        if key in seen:
            continue
        seen.add(key)
        if key in {"with", "from", "this", "that", "were", "have", "using", "into", "between"}:
            continue
        keep.append(tok)
        if len(keep) >= 5:
            break
    return keep or ["protein design"]


def object_name_from(title: str) -> str:
    parts = re.findall(r"[A-Za-z0-9\\-]+", title)
    if not parts:
        return "Sciverse scientific object"
    return " ".join(parts[:4])


def fetch_agentic_hits(base_url: str, api_key: str, query: str, top_k: int, timeout: int) -> List[Dict[str, Any]]:
    url = f"{base_url.rstrip('/')}/agentic-search"
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
        "Accept": "application/json",
    }
    payload = {"query": query, "top_k": top_k, "sub_queries": 0}
    resp = requests.post(url, headers=headers, json=payload, timeout=timeout)
    resp.raise_for_status()
    data = resp.json()
    hits = data.get("hits", [])
    return hits if isinstance(hits, list) else []


def next_sample_index(rows: List[Dict[str, Any]]) -> int:
    max_id = 0
    for row in rows:
        sid = row.get("sample_id", "")
        m = re.match(r"SA-(\d+)", sid)
        if m:
            max_id = max(max_id, int(m.group(1)))
    return max_id + 1


def main() -> None:
    parser = argparse.ArgumentParser(description="Append Sciverse-derived samples.")
    parser.add_argument("--target-add", type=int, default=20, help="How many new samples to append.")
    parser.add_argument("--top-k", type=int, default=8, help="Top hits per query.")
    args = parser.parse_args()

    load_dotenv(BASE_DIR / ".env")
    api_key = os.getenv("SCIVERSE_API_KEY")
    base_url = os.getenv("SCIVERSE_BASE_URL", DEFAULT_BASE_URL)
    timeout = int(os.getenv("SCIVERSE_TIMEOUT", str(DEFAULT_TIMEOUT)))
    if not api_key or api_key == "your_sciverse_api_key":
        raise RuntimeError("SCIVERSE_API_KEY is missing or still placeholder in .env")

    rows = load_jsonl(JSONL_PATH)
    start_id = next_sample_index(rows)
    existing_fingerprints = {f"{r.get('paper_id','')}|{r.get('source_span','')[:120]}" for r in rows}

    staged: List[Dict[str, Any]] = []
    sid = start_id
    for query in QUERIES:
        hits = fetch_agentic_hits(base_url, api_key, query, args.top_k, timeout)
        for hit in hits:
            title = str(hit.get("title") or "Sciverse retrieved paper")
            chunk = str(hit.get("chunk") or "").strip()
            doc_id = str(hit.get("doc_id") or "unknown_doc")
            page_no = hit.get("page_no")
            if not chunk:
                continue
            source_span = chunk[:600]
            paper_id = f"Sciverse_{slug(title)}_{slug(doc_id, 12)}"
            fp = f"{paper_id}|{source_span[:120]}"
            if fp in existing_fingerprints:
                continue
            existing_fingerprints.add(fp)

            alignment_type = detect_alignment_type(source_span)
            entities = extract_entities(title, source_span, query)
            obj = object_name_from(title)
            row: Dict[str, Any] = {
                "sample_id": f"SA-{sid:03d}",
                "paper_id": paper_id,
                "object_name": obj,
                "alignment_type": alignment_type,
                "modality_source": modalities_for(alignment_type),
                "source_span": source_span,
                "aligned_entities": entities,
                "aligned_text": f"Sciverse evidence indicates a relation between {obj} and the query topic: {query}.",
                "evidence": f"Retrieved by Sciverse /agentic-search with doc_id={doc_id}.",
                "quality_tag": "needs_review",
                "page_number": str(page_no) if page_no is not None else "N/A",
                "notes": "Auto-generated from Sciverse retrieval; needs human review.",
            }
            staged.append(row)
            sid += 1
            if len(staged) >= args.target_add:
                break
        if len(staged) >= args.target_add:
            break

    if not staged:
        print("No new Sciverse samples were generated.")
        return

    merged = sorted(rows + staged, key=lambda r: r["sample_id"])
    save_all(merged)
    print(f"Added {len(staged)} Sciverse sample(s). Total now: {len(merged)}")
    print(f"Sample IDs: {staged[0]['sample_id']} .. {staged[-1]['sample_id']}")


if __name__ == "__main__":
    main()
