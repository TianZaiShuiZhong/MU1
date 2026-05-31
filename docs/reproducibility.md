# LuxAlign 复现说明

本文档记录 LuxAlign 样例数据与 MinerU 抽取流程的最小复现方式。

## 环境

- Python: 3.13.3
- requests: 2.33.1
- MinerU API: standard API v4
- 默认模型参数：`MINERU_MODEL_VERSION=vlm`
- 默认语言参数：`MINERU_LANGUAGE=ch`

安装依赖：

```bash
pip install -r requirements.txt
```

## API Key

在项目根目录创建 `.env` 文件：

```env
MINERU_API_KEY=your_mineru_api_key
```

`.env` 已被 `.gitignore` 忽略，请勿提交真实 API Key。

可选参数：

```env
MINERU_API_MODE=auto
MINERU_MODEL_VERSION=vlm
MINERU_LANGUAGE=ch
MINERU_ENABLE_TABLE=true
MINERU_ENABLE_FORMULA=true
MINERU_IS_OCR=true
MINERU_POLL_TIMEOUT=1800
```

## 运行 MinerU 抽取

```bash
python scripts/mineru_extract.py
```

默认输入：

```text
dataset/Nature 2023, De novo design of luciferases.pdf
```

默认输出：

```text
dataset/mineru_output/
```

批量抽取扩展论文：

```bash
python scripts/mineru_extract.py --input-dir dataset/source_papers --manifest-name luxalign_source_papers_mineru_results.jsonl --append-manifest
```

`scripts/mineru_extract.py` 支持通过 `--pdf` 指定单篇 PDF，或通过 `--input-dir` 批量处理目录中的 PDF。`--limit` 可限制批处理数量。

最近一次已验证运行：

- 状态：`done`
- batch_id：`ece6eb23-7d14-4bc3-b6a7-13212b32772a`
- artifact 记录数：117
- 运行清单：`dataset/mineru_output/luxalign_auto_mineru_results.jsonl`

## 校验样例数据

```bash
python scripts/expand_luxalign_samples.py
python scripts/expand_source_paper_samples.py
python scripts/enrich_traceability.py
python scripts/validate_dataset.py
```

该脚本会检查：

- JSONL 是否可解析
- 必填字段是否齐全
- 是否存在 schema 未声明的额外字段
- 枚举字段是否符合 schema
- `sample_id` 是否重复

当前 110 条主样例数据应通过校验。其中 `expand_luxalign_samples.py` 负责主论文样例扩展，`expand_source_paper_samples.py` 负责 5 篇扩展论文样例补充，`enrich_traceability.py` 会把 MinerU `content_list.json` 中的 `img_path`、`bbox`、`table_body` 等字段回填到可定位样本，便于评审复查图表证据。`dataset/sciverse_candidate_samples.jsonl` 仅作为候选池，不纳入严格 MinerU 主提交集。
