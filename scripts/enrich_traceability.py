#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Add MinerU image/table/bbox traceability fields to selected LuxAlign samples."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, List


BASE_DIR = Path(__file__).resolve().parents[1]
DATASET_DIR = BASE_DIR / "dataset"
JSONL_PATH = DATASET_DIR / "sci_align_luxsit_samples.jsonl"
JSON_PATH = DATASET_DIR / "sci_align_luxsit_samples.json"
EXTRACTED_DIR = (
    DATASET_DIR
    / "mineru_output"
    / "standard"
    / "Nature_2023,_De_novo_design_of_luciferases"
    / "extracted"
)
CONTENT_LIST_PATH = next(EXTRACTED_DIR.glob("*content_list.json"))


TRACEABILITY: Dict[str, Dict[str, Any]] = {
    "SA-020": {"indices": [108], "figure_id": "Extended Data Fig. 2"},
    "SA-024": {"indices": [164, 165], "figure_id": "Extended Data Fig. 6"},
    "SA-025": {"indices": [163], "table_id": "Extended Data Fig. 6 sequence alignment"},
    "SA-027": {"indices": [58], "figure_id": "Fig. 3c"},
    "SA-028": {"indices": [72, 173, 174, 175], "figure_id": "Fig. 4; Extended Data Fig. 8"},
    "SA-029": {"indices": [63, 193, 194, 195], "figure_id": "Fig. 4; Extended Data Fig. 10"},
    "SA-030": {"indices": [230], "source_note": "Data availability statement"},
    "SA-031": {"indices": [17, 19], "figure_id": "Fig. 1a"},
    "SA-032": {"indices": [18, 19], "figure_id": "Fig. 1b-d"},
    "SA-035": {"indices": [39], "figure_id": "Fig. 2b"},
    "SA-036": {"indices": [40], "figure_id": "Fig. 2c"},
    "SA-037": {"indices": [41], "figure_id": "Fig. 2d"},
    "SA-038": {"indices": [42, 50], "figure_id": "Fig. 2e"},
    "SA-039": {"indices": [45, 46, 49, 50, 51], "figure_id": "Fig. 2h-i"},
    "SA-040": {"indices": [56, 59], "figure_id": "Fig. 3a"},
    "SA-041": {"indices": [57, 58], "figure_id": "Fig. 3b"},
    "SA-042": {"indices": [167, 168], "figure_id": "Extended Data Fig. 7b"},
    "SA-043": {"indices": [168], "figure_id": "Extended Data Fig. 7c"},
    "SA-044": {"indices": [170, 174], "figure_id": "Extended Data Fig. 8a"},
    "SA-045": {"indices": [176, 177, 178, 179, 180, 181, 182, 183, 189], "figure_id": "Extended Data Fig. 9a-b"},
    "SA-046": {"indices": [184, 185, 189], "figure_id": "Extended Data Fig. 9c-d"},
    "SA-047": {"indices": [187, 188, 189], "figure_id": "Extended Data Fig. 9f-g"},
    "SA-048": {"indices": [72, 191, 195], "figure_id": "Fig. 4d; Extended Data Fig. 10a-b"},
    "SA-049": {"indices": [243], "table_id": "Reporting Summary replication table"},
    "SA-050": {"indices": [252], "table_id": "Eukaryotic cell lines table"},
}


def load_jsonl(path: Path) -> List[Dict[str, Any]]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def relative_artifact_path(img_path: str) -> str:
    return str((EXTRACTED_DIR / img_path).relative_to(BASE_DIR))


def first_bbox(records: List[Dict[str, Any]]) -> List[float] | None:
    for record in records:
        bbox = record.get("bbox")
        if isinstance(bbox, list) and bbox:
            return bbox
    return None


def first_image_path(records: List[Dict[str, Any]]) -> str | None:
    for record in records:
        if record.get("type") in {"image", "chart"} and record.get("img_path"):
            return relative_artifact_path(record["img_path"])
    return None


def first_table_path(records: List[Dict[str, Any]]) -> str | None:
    for record in records:
        if record.get("type") == "table" and record.get("img_path"):
            return relative_artifact_path(record["img_path"])
    return None


def first_table_html(records: List[Dict[str, Any]]) -> str | None:
    for record in records:
        table_body = record.get("table_body")
        if isinstance(table_body, str) and table_body:
            return table_body
    return None


def main() -> None:
    content = json.loads(CONTENT_LIST_PATH.read_text(encoding="utf-8"))
    rows = load_jsonl(JSONL_PATH)

    for row in rows:
        spec = TRACEABILITY.get(row["sample_id"])
        if not spec:
            continue
        indices = spec["indices"]
        records = [content[index] for index in indices]

        row["mineru_content_indices"] = [str(index) for index in indices]
        row["mineru_artifact_path"] = str(CONTENT_LIST_PATH.relative_to(BASE_DIR))

        if spec.get("figure_id"):
            row["figure_id"] = spec["figure_id"]
        if spec.get("table_id"):
            row["table_id"] = spec["table_id"]

        bbox = first_bbox(records)
        if bbox:
            row["source_bbox"] = bbox

        figure_image_path = first_image_path(records)
        if figure_image_path:
            row["figure_image_path"] = figure_image_path

        table_image_path = first_table_path(records)
        if table_image_path:
            row["table_image_path"] = table_image_path

        table_html = first_table_html(records)
        if table_html:
            row["table_html"] = table_html

        if spec.get("source_note"):
            row["notes"] = (row.get("notes", "") + f" MinerU trace: {spec['source_note']}.").strip()

    JSONL_PATH.write_text(
        "\n".join(json.dumps(row, ensure_ascii=False) for row in rows) + "\n",
        encoding="utf-8",
    )

    payload = json.loads(JSON_PATH.read_text(encoding="utf-8"))
    payload["samples"] = rows
    JSON_PATH.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    enriched = sum("mineru_content_indices" in row for row in rows)
    print(f"Enriched {enriched} LuxAlign sample(s) with MinerU traceability fields.")


if __name__ == "__main__":
    main()
