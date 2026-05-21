# LuxAlign 提交包说明

## 项目名称

LuxAlign-Align-1K

## 方向

赛道一：Sci-Align（科学对齐数据）

## 项目简介

本项目围绕人工荧光素酶 LuxSit / LuxSit-i 构建多模态科学对齐数据集，将同一科学对象在论文中的正文、图注、表格、实验指标、突变信息和细胞实验结果统一为结构化对齐样本。

## 交付文件

- [sci_align_luxsit_technical_report.md](sci_align_luxsit_technical_report.md)：详细的技术报告。
- [sci_align_luxsit_samples.json](../dataset/sci_align_luxsit_samples.json) / `sci_align_luxsit_samples.jsonl`：包含 110 条真实样例的标准化数据文件。
- [sci_align_luxsit_schema.json](../dataset/sci_align_luxsit_schema.json)：数据结构验证模式。
- [mineru_extract.py](../scripts/mineru_extract.py)：**加分项**，基于 MinerU API 执行论文抽取的自动化代码。
- [expand_luxalign_samples.py](../scripts/expand_luxalign_samples.py)：基于 MinerU 证据补充主论文 50 条样例数据的结构化脚本。
- [expand_source_paper_samples.py](../scripts/expand_source_paper_samples.py)：基于 5 篇扩展论文补充 SA-051 至 SA-110 的结构化脚本。
- [enrich_traceability.py](../scripts/enrich_traceability.py)：回填 MinerU 图像路径、表格 HTML 与 bbox 追溯字段。
- [Nature 2023, De novo design of luciferases.pdf](../dataset/Nature%202023,%20De%20novo%20design%20of%20luciferases.pdf)：构建数据集的原始参考文献 PDF 样例。
- [sci_align_luxsit_build_pipeline.md](sci_align_luxsit_build_pipeline.md)：MinerU 参与的构建流程说明。
- [source_papers_mineru_summary.md](source_papers_mineru_summary.md)：5 篇扩展论文的 MinerU 抽取摘要。
- [reproducibility.md](reproducibility.md)：最小复现环境、API 参数与校验方式。
- [sci_align_luxsit_project.md](sci_align_luxsit_project.md)：赛道方向与说明报告。
- [validate_dataset.py](../scripts/validate_dataset.py)：样例数据基础校验脚本。
- [requirements.txt](../requirements.txt)：复现依赖文件。
- [submission/README.md](../submission/README.md)：提交包材料索引。
- [LICENSE](../LICENSE)：CC-BY-4.0 开源协议文件。

## 赛题要求核对清单

✅ 参赛数据集文件（包含明确的方向 Sci-Align，合规性保证）  
✅ 原始数据样例（dataset 目录中的 PDF 文件）  
✅ 完整的技术报告文档（已通过技术报告说明格式、字段、质量评估方式）  
✅ 数据集构建方案（符合可追溯标准，已引入 MinerU 抽取记录与 `page_number` 定位）  
✅ MinerU 利用方式（通过构建说明与 `mineru_extract.py` 体现）  
✅ 多论文扩展语料（`dataset/source_papers/` 中 5 篇 PDF 已完成 MinerU 抽取）  
✅ 复现与校验材料（`requirements.txt`、`docs/reproducibility.md`、`scripts/validate_dataset.py`）  
✅ 数据集开源与过程代码开源（Github: https://github.com/TianZaiShuiZhong/MU1，协议 CC-BY-4.0）  

## 针对“加分项”的说明

为了拿到过程代码与其它工具链使用的高分，我们特地在 `scripts/mineru_extract.py` 撰写了标准 MinerU API 的自动化调用流程文件供评审方检阅。
同时，`scripts/expand_luxalign_samples.py` 与 `scripts/expand_source_paper_samples.py` 记录了从 MinerU 抽取证据到 110 条标准样例的结构化补充过程；`scripts/enrich_traceability.py` 则将部分样本链接回 MinerU `content_list.json`、图像文件、表格 HTML 与 bbox 坐标，便于复核样本来源与字段组织方式。
