# LuxAlign 提交包索引

本目录作为正式提交前的材料索引。当前提交包采用“仓库内引用”的方式组织，不重复复制大体积 PDF、MinerU zip 与图片产物。

## 必交材料

| 材料 | 路径 |
| --- | --- |
| 数据集 JSONL | `../dataset/sci_align_luxsit_samples.jsonl` |
| 数据集 JSON | `../dataset/sci_align_luxsit_samples.json` |
| 数据 Schema | `../dataset/sci_align_luxsit_schema.json` |
| 原始 PDF 样例 | `../dataset/Nature 2023, De novo design of luciferases.pdf` |
| 技术报告 | `../docs/sci_align_luxsit_technical_report.md` |
| 构建流程 | `../docs/sci_align_luxsit_build_pipeline.md` |
| 复现说明 | `../docs/reproducibility.md` |
| MinerU 运行清单 | `../dataset/mineru_output/luxalign_auto_mineru_results.jsonl` |
| 扩展论文 MinerU 清单 | `../dataset/mineru_output/luxalign_source_papers_mineru_results.jsonl` |
| 扩展论文抽取摘要 | `../docs/source_papers_mineru_summary.md` |
| 过程代码 | `../scripts/mineru_extract.py` |
| 样例扩展脚本 | `../scripts/expand_luxalign_samples.py` |
| 扩展论文样例脚本 | `../scripts/expand_source_paper_samples.py` |
| 追溯字段回填脚本 | `../scripts/enrich_traceability.py` |
| 数据校验脚本 | `../scripts/validate_dataset.py` |
| 开源协议 | `../LICENSE` |

## 扩展材料

| 材料 | 路径 |
| --- | --- |
| Sci-Base 预览小样本 | `../dataset/scibase_subset/scibase_paper_preview_10.jsonl` |
| Sci-Base 子集说明 | `../dataset/scibase_subset/README.md` |

## 提交前检查

```bash
pip install -r requirements.txt
python scripts/expand_luxalign_samples.py
python scripts/expand_source_paper_samples.py
python scripts/enrich_traceability.py
python scripts/validate_dataset.py
```

当前版本定位为 LuxAlign 样例提交包，已完成 MinerU 标准 API 实跑与 110 条代表性 Sci-Align 样例，其中包含 LuxSit 主论文 50 条和 5 篇扩展论文各 12 条。后续可继续扩展到 1K 规模并补充更细粒度图表证据。
