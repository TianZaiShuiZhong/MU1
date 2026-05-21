#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LuxAlign 数据构建过程代码：基于 MinerU API 的文献抽取

支持两种真实调用模式：
- 标准 API：需要 MINERU_API_KEY，走 v4 的本地文件签名上传 + 结果轮询
- 轻量 API：无需 Token，走 v1 的签名上传 + Markdown 结果轮询

默认 auto 模式会在存在 MINERU_API_KEY 时优先使用标准 API，否则自动退回轻量 API。
"""

from __future__ import annotations

import json
import os
import time
import zipfile
import copy
import argparse
import hashlib
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, Iterable, List, Tuple

import requests

BASE_DIR = Path(__file__).resolve().parents[1]


def load_dotenv(dotenv_path: Path) -> None:
    if not dotenv_path.exists():
        return

    for raw_line in dotenv_path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        if key and key not in os.environ:
            os.environ[key] = value


load_dotenv(BASE_DIR / ".env")

DATASET_DIR = BASE_DIR / "dataset"
OUTPUT_DIR = DATASET_DIR / "mineru_output"
SOURCE_PDF = DATASET_DIR / "Nature 2023, De novo design of luciferases.pdf"

STANDARD_API_BASE_URL = os.getenv("MINERU_STANDARD_API_BASE_URL", "https://mineru.net/api/v4")
LIGHTWEIGHT_API_BASE_URL = os.getenv("MINERU_LIGHTWEIGHT_API_BASE_URL", "https://mineru.net/api/v1/agent")
API_MODE = os.getenv("MINERU_API_MODE", "auto").strip().lower()
MINERU_API_KEY = os.getenv("MINERU_API_KEY")
MODEL_VERSION = os.getenv("MINERU_MODEL_VERSION", "vlm").strip()
LANGUAGE = os.getenv("MINERU_LANGUAGE", "ch").strip()
ENABLE_TABLE = os.getenv("MINERU_ENABLE_TABLE", "true").strip().lower() in {"1", "true", "yes", "on"}
ENABLE_FORMULA = os.getenv("MINERU_ENABLE_FORMULA", "true").strip().lower() in {"1", "true", "yes", "on"}
IS_OCR = os.getenv("MINERU_IS_OCR", "true").strip().lower() in {"1", "true", "yes", "on"}
PAGE_RANGE = os.getenv("MINERU_PAGE_RANGE", "").strip() or None
REQUEST_TIMEOUT = int(os.getenv("MINERU_REQUEST_TIMEOUT", "60"))
POLL_INTERVAL = int(os.getenv("MINERU_POLL_INTERVAL", "5"))
POLL_TIMEOUT = int(os.getenv("MINERU_POLL_TIMEOUT", "1800"))
DOWNLOAD_TIMEOUT = int(os.getenv("MINERU_DOWNLOAD_TIMEOUT", "120"))


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")


def ensure_pdf_exists(pdf_path: Path) -> None:
    if not pdf_path.exists():
        raise FileNotFoundError(f"未找到原始数据文件: {pdf_path}")


def normalize_file_stem(file_path: Path) -> str:
    normalized = "".join(char if char.isalnum() or char in {"-", "_"} else "_" for char in file_path.stem)
    normalized = "_".join(part for part in normalized.split("_") if part)
    if len(normalized) <= 80:
        return normalized
    digest = hashlib.sha1(file_path.stem.encode("utf-8")).hexdigest()[:10]
    return f"{normalized[:69]}_{digest}"


def parse_json_response(response: requests.Response, context: str) -> Dict[str, Any]:
    try:
        payload = response.json()
    except ValueError as exc:
        raise RuntimeError(
            f"{context}: HTTP {response.status_code} 返回非 JSON 内容，前 500 字符: {response.text[:500]!r}"
        ) from exc

    if response.status_code >= 400:
        raise RuntimeError(f"{context}: HTTP {response.status_code}，响应内容: {payload}")

    code = payload.get("code")
    if code not in (None, 0):
        raise RuntimeError(f"{context}: code={code}，msg={payload.get('msg')!r}，响应内容: {payload}")

    return payload


def download_binary(session: requests.Session, url: str, target_path: Path) -> Path:
    target_path.parent.mkdir(parents=True, exist_ok=True)
    with session.get(url, stream=True, timeout=DOWNLOAD_TIMEOUT) as response:
        response.raise_for_status()
        with target_path.open("wb") as handle:
            for chunk in response.iter_content(chunk_size=1024 * 1024):
                if chunk:
                    handle.write(chunk)
    return target_path


def download_text(session: requests.Session, url: str, target_path: Path) -> Path:
    target_path.parent.mkdir(parents=True, exist_ok=True)
    response = session.get(url, timeout=DOWNLOAD_TIMEOUT)
    response.raise_for_status()
    target_path.write_text(response.text, encoding="utf-8")
    return target_path


def upload_to_signed_url(session: requests.Session, signed_url: str, file_path: Path) -> None:
    with file_path.open("rb") as handle:
        response = session.put(signed_url, data=handle, timeout=REQUEST_TIMEOUT)
    if response.status_code not in (200, 201):
        raise RuntimeError(f"文件上传失败，HTTP {response.status_code}，响应内容: {response.text[:500]}")


def extract_zip(zip_path: Path, target_dir: Path) -> List[Path]:
    target_dir.mkdir(parents=True, exist_ok=True)
    extracted_files: List[Path] = []
    with zipfile.ZipFile(zip_path, "r") as archive:
        for member in archive.namelist():
            member_path = target_dir / member
            if member.endswith("/") or member.endswith("\\"):
                member_path.mkdir(parents=True, exist_ok=True)
                continue
            member_path.parent.mkdir(parents=True, exist_ok=True)
            with archive.open(member) as source, member_path.open("wb") as target:
                target.write(source.read())
            if member_path.is_file():
                extracted_files.append(member_path)
    return extracted_files


def infer_artifact_type(path: Path) -> str:
    suffix = path.suffix.lower()
    if suffix == ".md":
        return "markdown"
    if suffix == ".json":
        return "json"
    if suffix in {".html", ".htm"}:
        return "html"
    if suffix == ".zip":
        return "zip"
    if suffix == ".txt":
        return "text"
    return "binary"


def write_jsonl(records: Iterable[Dict[str, Any]], target_path: Path) -> Path:
    target_path.parent.mkdir(parents=True, exist_ok=True)
    with target_path.open("w", encoding="utf-8") as handle:
        for record in records:
            handle.write(json.dumps(record, ensure_ascii=False) + "\n")
    return target_path


def append_jsonl(records: Iterable[Dict[str, Any]], target_path: Path) -> Path:
    target_path.parent.mkdir(parents=True, exist_ok=True)
    with target_path.open("a", encoding="utf-8") as handle:
        for record in records:
            handle.write(json.dumps(record, ensure_ascii=False) + "\n")
    return target_path


def write_json(payload: Dict[str, Any], target_path: Path) -> Path:
    target_path.parent.mkdir(parents=True, exist_ok=True)
    target_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    return target_path


def choose_mode() -> str:
    if API_MODE in {"standard", "auto"}:
        return "standard"
    raise RuntimeError("本项目已固定使用标准 MinerU API，不再支持轻量 API。")


def redact_submission_response(payload: Dict[str, Any]) -> Dict[str, Any]:
    sanitized = copy.deepcopy(payload)
    data = sanitized.get("data", {})
    if isinstance(data, dict):
        if "file_urls" in data and isinstance(data["file_urls"], list):
            data["file_urls"] = ["<redacted>" for _ in data["file_urls"]]
        if "file_url" in data:
            data["file_url"] = "<redacted>"
    return sanitized


def submit_standard_task(session: requests.Session, pdf_path: Path, data_id: str) -> Dict[str, Any]:
    if not MINERU_API_KEY:
        raise RuntimeError("标准 API 模式需要设置 MINERU_API_KEY。")

    url = f"{STANDARD_API_BASE_URL}/file-urls/batch"
    headers = {
        "Authorization": f"Bearer {MINERU_API_KEY}",
        "Content-Type": "application/json",
        "Accept": "*/*",
    }
    file_item: Dict[str, Any] = {
        "name": pdf_path.name,
        "data_id": data_id,
        "is_ocr": IS_OCR,
    }
    if PAGE_RANGE:
        file_item["page_ranges"] = PAGE_RANGE

    payload = {
        "files": [file_item],
        "model_version": MODEL_VERSION,
        "enable_table": ENABLE_TABLE,
        "enable_formula": ENABLE_FORMULA,
        "language": LANGUAGE,
        "no_cache": True,
    }

    response = session.post(url, headers=headers, json=payload, timeout=REQUEST_TIMEOUT)
    result = parse_json_response(response, "提交标准 MinerU 任务失败")

    batch_id = result["data"]["batch_id"]
    signed_urls = result["data"]["file_urls"]
    if not signed_urls:
        raise RuntimeError("标准 API 未返回上传链接。")

    upload_to_signed_url(session, signed_urls[0], pdf_path)
    return {
        "submit_response": result,
        "batch_id": batch_id,
        "signed_url": signed_urls[0],
    }


def poll_standard_task(session: requests.Session, batch_id: str, file_name: str) -> Dict[str, Any]:
    url = f"{STANDARD_API_BASE_URL}/extract-results/batch/{batch_id}"
    headers = {
        "Authorization": f"Bearer {MINERU_API_KEY}",
        "Accept": "*/*",
    }

    start = time.time()
    while True:
        response = session.get(url, headers=headers, timeout=REQUEST_TIMEOUT)
        payload = parse_json_response(response, "查询标准 MinerU 任务结果失败")
        extract_result = payload.get("data", {}).get("extract_result", [])
        match = next((item for item in extract_result if item.get("file_name") == file_name), None)
        if match is None and extract_result:
            match = extract_result[0]

        if match is not None:
            state = match.get("state")
            elapsed = int(time.time() - start)
            if state == "done":
                return {
                    "final_response": payload,
                    "result": match,
                }
            if state == "failed":
                raise RuntimeError(f"标准 API 解析失败: {match.get('err_msg', '未知错误')}")
            print(f"[{elapsed}s] 标准 API 状态: {state}，继续轮询...")

        if time.time() - start > POLL_TIMEOUT:
            raise TimeoutError(f"标准 API 轮询超时 ({POLL_TIMEOUT}s)，batch_id={batch_id}")

        time.sleep(POLL_INTERVAL)


def submit_lightweight_task(session: requests.Session, pdf_path: Path) -> Dict[str, Any]:
    url = f"{LIGHTWEIGHT_API_BASE_URL}/parse/file"
    payload: Dict[str, Any] = {
        "file_name": pdf_path.name,
        "language": LANGUAGE,
        "enable_table": ENABLE_TABLE,
        "is_ocr": IS_OCR,
        "enable_formula": ENABLE_FORMULA,
    }
    if PAGE_RANGE:
        payload["page_range"] = PAGE_RANGE

    response = session.post(url, json=payload, timeout=REQUEST_TIMEOUT)
    result = parse_json_response(response, "提交轻量 MinerU 任务失败")

    task_id = result["data"]["task_id"]
    file_url = result["data"]["file_url"]
    upload_to_signed_url(session, file_url, pdf_path)
    return {
        "submit_response": result,
        "task_id": task_id,
        "signed_url": file_url,
    }


def poll_lightweight_task(session: requests.Session, task_id: str) -> Dict[str, Any]:
    url = f"{LIGHTWEIGHT_API_BASE_URL}/parse/{task_id}"
    start = time.time()
    while True:
        response = session.get(url, timeout=REQUEST_TIMEOUT)
        payload = parse_json_response(response, "查询轻量 MinerU 任务结果失败")
        data = payload.get("data", {})
        state = data.get("state")
        elapsed = int(time.time() - start)

        if state == "done":
            return {
                "final_response": payload,
                "result": data,
            }
        if state == "failed":
            raise RuntimeError(f"轻量 API 解析失败: {data.get('err_msg', '未知错误')}")

        print(f"[{elapsed}s] 轻量 API 状态: {state}，继续轮询...")
        if time.time() - start > POLL_TIMEOUT:
            raise TimeoutError(f"轻量 API 轮询超时 ({POLL_TIMEOUT}s)，task_id={task_id}")
        time.sleep(POLL_INTERVAL)


def build_manifest_records(
    *,
    mode: str,
    source_pdf: Path,
    run_dir: Path,
    submit_info: Dict[str, Any],
    final_info: Dict[str, Any],
    extracted_paths: List[Path],
) -> List[Dict[str, Any]]:
    source_stats = source_pdf.stat()
    records: List[Dict[str, Any]] = [
        {
            "record_type": "run_summary",
            "created_at": utc_now_iso(),
            "api_mode": mode,
            "source_pdf": str(source_pdf.relative_to(BASE_DIR)),
            "source_pdf_size_bytes": source_stats.st_size,
            "source_pdf_mtime": datetime.fromtimestamp(source_stats.st_mtime, tz=timezone.utc).isoformat().replace("+00:00", "Z"),
            "model_version": MODEL_VERSION,
            "language": LANGUAGE,
            "enable_table": ENABLE_TABLE,
            "enable_formula": ENABLE_FORMULA,
            "is_ocr": IS_OCR,
            "page_range": PAGE_RANGE,
            "output_dir": str(run_dir.relative_to(BASE_DIR)),
            "submission": {
                "task_id": submit_info.get("task_id"),
                "batch_id": submit_info.get("batch_id"),
                "submit_response_path": str((run_dir / "submit_response.json").relative_to(BASE_DIR)),
            },
            "result_state": final_info.get("state"),
        }
    ]

    for path in extracted_paths:
        stat = path.stat()
        records.append(
            {
                "record_type": "artifact",
                "api_mode": mode,
                "artifact_name": path.name,
                "artifact_type": infer_artifact_type(path),
                "relative_path": str(path.relative_to(BASE_DIR)),
                "size_bytes": stat.st_size,
                "modified_at": datetime.fromtimestamp(stat.st_mtime, tz=timezone.utc).isoformat().replace("+00:00", "Z"),
            }
        )

    return records


def run_standard_pipeline(session: requests.Session, pdf_path: Path, run_dir: Path) -> Tuple[Dict[str, Any], Dict[str, Any], List[Path]]:
    data_id = normalize_file_stem(pdf_path)
    submit_info = submit_standard_task(session, pdf_path, data_id)
    write_json(redact_submission_response(submit_info["submit_response"]), run_dir / "submit_response.json")

    poll_info = poll_standard_task(session, submit_info["batch_id"], pdf_path.name)
    write_json(poll_info["final_response"], run_dir / "final_response.json")

    result = poll_info["result"]
    zip_url = result["full_zip_url"]
    zip_path = download_binary(session, zip_url, run_dir / "full.zip")
    extracted_dir = run_dir / "extracted"
    extracted_paths = extract_zip(zip_path, extracted_dir)
    return submit_info, result, extracted_paths


def run_lightweight_pipeline(session: requests.Session, pdf_path: Path, run_dir: Path) -> Tuple[Dict[str, Any], Dict[str, Any], List[Path]]:
    submit_info = submit_lightweight_task(session, pdf_path)
    write_json(redact_submission_response(submit_info["submit_response"]), run_dir / "submit_response.json")

    poll_info = poll_lightweight_task(session, submit_info["task_id"])
    write_json(poll_info["final_response"], run_dir / "final_response.json")

    result = poll_info["result"]
    markdown_url = result["markdown_url"]
    markdown_path = download_text(session, markdown_url, run_dir / "full.md")
    return submit_info, result, [markdown_path]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run MinerU extraction for one PDF or a directory of PDFs.")
    parser.add_argument("--pdf", type=Path, default=None, help="PDF file to extract. Defaults to the original LuxSit PDF.")
    parser.add_argument("--input-dir", type=Path, default=None, help="Directory containing PDF files to extract.")
    parser.add_argument("--limit", type=int, default=None, help="Maximum number of PDFs to process from --input-dir.")
    parser.add_argument("--manifest-name", default="luxalign_auto_mineru_results.jsonl", help="Output manifest JSONL filename.")
    parser.add_argument("--append-manifest", action="store_true", help="Append to manifest instead of overwriting it.")
    return parser.parse_args()


def resolve_pdf_paths(args: argparse.Namespace) -> List[Path]:
    if args.pdf and args.input_dir:
        raise ValueError("只能指定 --pdf 或 --input-dir 其中之一。")

    if args.input_dir:
        input_dir = args.input_dir if args.input_dir.is_absolute() else BASE_DIR / args.input_dir
        if not input_dir.exists():
            raise FileNotFoundError(f"未找到输入目录: {input_dir}")
        pdfs = sorted(input_dir.glob("*.pdf"))
        if args.limit is not None:
            pdfs = pdfs[: args.limit]
        if not pdfs:
            raise FileNotFoundError(f"输入目录中没有 PDF 文件: {input_dir}")
        return pdfs

    pdf_path = args.pdf if args.pdf else SOURCE_PDF
    if not pdf_path.is_absolute():
        pdf_path = BASE_DIR / pdf_path
    return [pdf_path]


def process_pdf(session: requests.Session, mode: str, pdf_path: Path) -> List[Dict[str, Any]]:
    ensure_pdf_exists(pdf_path)
    run_dir = OUTPUT_DIR / mode / normalize_file_stem(pdf_path)
    run_dir.mkdir(parents=True, exist_ok=True)

    print(f"[*] 输入文件: {pdf_path}")

    if mode == "standard":
        submit_info, final_info, extracted_paths = run_standard_pipeline(session, pdf_path, run_dir)
    elif mode == "lightweight":
        submit_info, final_info, extracted_paths = run_lightweight_pipeline(session, pdf_path, run_dir)
    else:
        raise RuntimeError(f"不支持的 API 模式: {mode}")

    manifest_records = build_manifest_records(
        mode=mode,
        source_pdf=pdf_path,
        run_dir=run_dir,
        submit_info=submit_info,
        final_info=final_info,
        extracted_paths=extracted_paths,
    )
    print(f"[*] MinerU 任务完成，输出目录: {run_dir}")
    return manifest_records


def main() -> None:
    args = parse_args()
    mode = choose_mode()
    session = requests.Session()
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    pdf_paths = resolve_pdf_paths(args)
    manifest_path = OUTPUT_DIR / args.manifest_name

    print(f"[*] 选择 MinerU 模式: {mode}")
    print(f"[*] 待处理 PDF 数量: {len(pdf_paths)}")

    if not args.append_manifest and manifest_path.exists():
        manifest_path.unlink()

    for index, pdf_path in enumerate(pdf_paths, start=1):
        print(f"[*] 开始处理 {index}/{len(pdf_paths)}")
        manifest_records = process_pdf(session, mode, pdf_path)
        append_jsonl(manifest_records, manifest_path)
        print(f"[*] 清单文件已写入: {manifest_path}")


if __name__ == "__main__":
    main()
