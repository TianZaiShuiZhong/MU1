# LuxAlign 文件清单

| 文件 | 说明 |
| --- | --- |
| [sci_align_luxsit_technical_report.md](sci_align_luxsit_technical_report.md) | 技术报告底稿 |
| [sci_align_luxsit_samples.json](../dataset/sci_align_luxsit_samples.json) | 110 条样例数据 |
| [sci_align_luxsit_schema.json](../dataset/sci_align_luxsit_schema.json) | 样本结构定义 |
| [sci_align_luxsit_build_pipeline.md](sci_align_luxsit_build_pipeline.md) | 数据构建流程 |
| [source_papers_mineru_summary.md](source_papers_mineru_summary.md) | 5 篇扩展论文的 MinerU 抽取摘要 |
| [sci_align_luxsit_project.md](sci_align_luxsit_project.md) | 项目方案草案 |
| [LuxAlign_submission_guide.md](LuxAlign_submission_guide.md) | 提交包说明 |
| [sci_align_luxsit_samples.jsonl](../dataset/sci_align_luxsit_samples.jsonl) | 110 条真实抽取结果样例的数据包（JSONL格式） |
| [luxalign_source_papers_mineru_results.jsonl](../dataset/mineru_output/luxalign_source_papers_mineru_results.jsonl) | 扩展论文 MinerU 运行清单 |
| [mineru_extract.py](../scripts/mineru_extract.py) | MinerU 标准 API 抽取脚本 |
| [expand_luxalign_samples.py](../scripts/expand_luxalign_samples.py) | 样例数据扩展脚本 |
| [expand_source_paper_samples.py](../scripts/expand_source_paper_samples.py) | 基于 5 篇扩展论文补充 SA-051 至 SA-110 的样例脚本 |
| [enrich_traceability.py](../scripts/enrich_traceability.py) | MinerU 图表与 bbox 追溯字段回填脚本 |
| [validate_dataset.py](../scripts/validate_dataset.py) | 样例数据基础校验脚本 |
| [LICENSE](../LICENSE) | 知识共享署名 4.0 国际许可协议（CC-BY-4.0） |

## 说明

上述文件组成了一个完整的 Sci-Align 项目底稿。
为正式提交，已补充了 JSONL 格式数据集、许可协议、真实论文来源、MinerU 处理日志和多论文扩展样例。
