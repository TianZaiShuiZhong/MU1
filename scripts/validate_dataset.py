#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Validate LuxAlign JSONL samples against the local lightweight schema checks."""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any, Dict, List


BASE_DIR = Path(__file__).resolve().parents[1]
DATASET_PATH = BASE_DIR / "dataset" / "sci_align_luxsit_samples.jsonl"
SCHEMA_PATH = BASE_DIR / "dataset" / "sci_align_luxsit_schema.json"


def load_jsonl(path: Path) -> List[Dict[str, Any]]:
    rows: List[Dict[str, Any]] = []
    for line_number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        if not line.strip():
            continue
        try:
            row = json.loads(line)
        except json.JSONDecodeError as exc:
            raise ValueError(f"{path}:{line_number} is not valid JSON: {exc}") from exc
        if not isinstance(row, dict):
            raise ValueError(f"{path}:{line_number} must be a JSON object")
        rows.append(row)
    return rows


def validate() -> List[str]:
    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    rows = load_jsonl(DATASET_PATH)
    required = set(schema.get("required", []))
    properties = schema.get("properties", {})
    allowed = set(properties)
    errors: List[str] = []
    seen_ids = set()

    for index, row in enumerate(rows, start=1):
        sample_id = row.get("sample_id", f"row-{index}")
        missing = sorted(required - set(row))
        extra = sorted(set(row) - allowed)
        if missing:
            errors.append(f"{sample_id}: missing required fields: {', '.join(missing)}")
        if extra and schema.get("additionalProperties") is False:
            errors.append(f"{sample_id}: unexpected fields: {', '.join(extra)}")

        if row.get("sample_id") in seen_ids:
            errors.append(f"{sample_id}: duplicate sample_id")
        seen_ids.add(row.get("sample_id"))

        for field_name, field_schema in properties.items():
            if field_name not in row:
                continue
            enum_values = field_schema.get("enum")
            if enum_values and row[field_name] not in enum_values:
                errors.append(f"{sample_id}: {field_name}={row[field_name]!r} is not in {enum_values}")
            if field_schema.get("type") == "array":
                value = row[field_name]
                if not isinstance(value, list):
                    errors.append(f"{sample_id}: {field_name} must be an array")
                    continue
                min_items = field_schema.get("minItems")
                if min_items is not None and len(value) < min_items:
                    errors.append(f"{sample_id}: {field_name} must contain at least {min_items} item(s)")
                item_enum = field_schema.get("items", {}).get("enum")
                if item_enum:
                    invalid = [item for item in value if item not in item_enum]
                    if invalid:
                        errors.append(f"{sample_id}: {field_name} contains invalid value(s): {invalid}")

    if not rows:
        errors.append("dataset is empty")
    return errors


def main() -> int:
    errors = validate()
    if errors:
        print("LuxAlign dataset validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1

    row_count = len(load_jsonl(DATASET_PATH))
    print(f"LuxAlign dataset validation passed: {row_count} JSONL sample(s).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
