# LuxAlign-Align-1K
GitHub：https://github.com/TianZaiShuiZhong/MU1

LuxAlign-Align-1K 是一个面向 **赛道一：语料筑基·AGI4S 前沿语料赛道** 的 Sci-Align 科学对齐数据集项目。项目围绕人工荧光素酶 LuxSit / LuxSit-i 的论文材料，构建文本、图注、表格、实验指标、突变信息和蛋白功能之间的结构化对齐样本，用于支持大模型的跨模态科学理解、检索增强和结构化科学事实抽取。

当前仓库为可复现的提交底稿与样例数据包：已完成 110 条代表性对齐样本（全部来自 MinerU 工具链产物）、数据 schema、技术报告、MinerU 标准 API 实跑流程和产物清单。后续可继续扩展到 1K 规模。

## 项目定位

- 赛道方向：Sci-Align（科学对齐数据）
- 科学领域：蛋白设计、酶工程、人工荧光素酶
- 核心对象：LuxSit / LuxSit-i
- 数据目标：把论文中的同一科学对象在不同表达形式中的信息对齐成 AI-ready 样本
- 主要用途：模型训练、微调、科学知识检索、结构化抽取、跨模态科学问答

## 快速入口

- [技术报告](docs/sci_align_luxsit_technical_report.md)
- [构建流程](docs/sci_align_luxsit_build_pipeline.md)
- [复现说明](docs/reproducibility.md)
- [扩展论文 MinerU 摘要](docs/source_papers_mineru_summary.md)
- [提交说明](docs/LuxAlign_submission_guide.md)
- [文件清单](docs/LuxAlign_file_manifest.md)
- [项目方案](docs/sci_align_luxsit_project.md)
- [样例数据 JSON](dataset/sci_align_luxsit_samples.json)
- [样例数据 JSONL](dataset/sci_align_luxsit_samples.jsonl)
- [数据 Schema](dataset/sci_align_luxsit_schema.json)
- [MinerU 运行清单](dataset/mineru_output/luxalign_auto_mineru_results.jsonl)
- [Sci-Base 小样本子集](dataset/scibase_subset/README.md)

## 数据内容

当前主样例数据包含 110 条 Sci-Align 对齐记录（全部来自论文 + MinerU 抽取产物），覆盖以下类型：

- `object_goal_alignment`：科学对象与研究目标对齐
- `method_result_alignment`：计算/实验方法与结果对齐
- `mutation_function_alignment`：突变位点与功能变化对齐
- `figure_caption_alignment`：图注信息与科学结论对齐
- `table_text_alignment`：表格指标与正文描述对齐

每条样本包含：

- 样本 ID 与论文来源
- 科学对象名称
- 对齐类型
- 模态来源
- 原文证据片段
- 结构化实体
- 归一化后的对齐文本
- 质量标签
- 页码与 MinerU 追溯信息

当前样本统计：

- 样本总数：110
- 对齐类型分布：`method_result_alignment` 46 条，`figure_caption_alignment` 23 条，`object_goal_alignment` 17 条，`table_text_alignment` 16 条，`mutation_function_alignment` 8 条
- 模态覆盖：110 条包含文本证据，44 条包含图注/图像证据，10 条包含表格证据
- 论文覆盖：LuxSit 主论文 50 条，5 篇扩展论文各 12 条
- 追溯字段：25 条样本包含 MinerU content index / bbox，20 条包含图像路径，3 条包含表格 HTML

## 外部扩展语料

为支持后续规模化扩展，仓库额外加入了一个小型 Sci-Base 预览子集：

```text
dataset/scibase_subset/scibase_paper_preview_10.jsonl
```

该子集来自 HuggingFace 数据集 [`opendatalab/Sci-Base`](https://huggingface.co/datasets/opendatalab/Sci-Base)，通过 datasets-server 预览接口获取 10 条 `paper/train` 记录，只保留标题、摘要、DOI、学科分类和少量正文/图表预览字段。它用于说明 LuxAlign 后续可以从 Sci-Base 选择同领域论文继续扩展，不属于已经人工复核的最终 Sci-Align 对齐样本。

此外，`dataset/source_papers/` 中 5 篇同领域论文已完成 MinerU 标准 API 抽取，运行摘要见：

```text
docs/source_papers_mineru_summary.md
```

对应 manifest 为：

```text
dataset/mineru_output/luxalign_source_papers_mineru_results.jsonl
```

补充说明：`dataset/sciverse_candidate_samples.jsonl` 为 Sciverse 检索得到的候选样例池（`needs_review`），不纳入当前严格 MinerU 主样例提交集。

## 目录结构

```text
.
├── dataset/                                      # 数据集、原始论文和 MinerU 抽取产物
│   ├── Nature 2023, De novo design of luciferases.pdf  # LuxSit 主论文 PDF
│   ├── source_papers/                            # 5 篇扩展论文 PDF
│   ├── sci_align_luxsit_samples.json             # 110 条样例数据的 JSON 版本（主提交集）
│   ├── sci_align_luxsit_samples.jsonl            # 110 条样例数据的 JSONL 主文件（主提交集）
│   ├── sciverse_candidate_samples.jsonl          # Sciverse 检索候选样例池（不计入主提交）
│   ├── sci_align_luxsit_schema.json              # 样本字段与枚举约束 schema
│   ├── mineru_output/                            # MinerU API 实跑输出
│       ├── luxalign_auto_mineru_results.jsonl    # LuxSit 主论文 MinerU 运行清单
│       ├── luxalign_source_papers_mineru_results.jsonl  # 扩展论文 MinerU 运行清单
│       └── standard/                             # MinerU 标准模式解压后的 markdown/json/image 产物
│   └── scibase_subset/                           # Sci-Base 预览小样本
│       ├── README.md                             # Sci-Base 子集说明
│       ├── metadata.json                         # Sci-Base 子集元数据
│       └── scibase_paper_preview_10.jsonl        # 10 条 Sci-Base 预览记录
├── docs/                                        # 技术文档与提交说明
│   ├── LuxAlign_file_manifest.md                 # 提交文件清单
│   ├── LuxAlign_submission_guide.md              # 参赛提交包说明
│   ├── sci_align_luxsit_build_pipeline.md        # 数据构建流程
│   ├── source_papers_mineru_summary.md           # 5 篇扩展论文 MinerU 摘要
│   ├── sci_align_luxsit_project.md               # 项目方案草案
│   └── sci_align_luxsit_technical_report.md      # 技术报告正文
├── reference/                                   # 赛题原始说明材料
│   └── 赛道一：语料筑基·AGI4S 前沿语料赛道.md       # 赛道要求与评分参考
├── scripts/                                     # 数据生成、抽取、回填和校验脚本
│   ├── validate_dataset.py                       # JSONL 样本合法性校验
│   ├── expand_luxalign_samples.py                # 主论文样例扩展脚本
│   ├── expand_source_paper_samples.py            # 扩展论文样例生成脚本
│   ├── enrich_traceability.py                    # MinerU 图表路径、bbox、HTML 回填脚本
│   └── mineru_extract.py                         # MinerU 标准 API 抽取脚本
├── submission/                                  # 提交包索引目录
│   └── README.md                                 # 提交材料路径索引
├── LICENSE                                      # CC-BY-4.0 开源协议
├── requirements.txt                             # Python 复现依赖
└── README.md                                    # 项目总说明
```

## MinerU 抽取流程

本项目已使用 MinerU 标准 API 对论文 PDF 完成真实抽取，流程包括：

1. 读取本地 PDF。
2. 通过 MinerU 标准 API 创建上传任务。
3. 上传 PDF。
4. 轮询解析结果。
5. 下载 `full.zip`。
6. 解压 Markdown、layout、content list、图片等产物。
7. 写入运行清单 `dataset/mineru_output/luxalign_auto_mineru_results.jsonl`。

最近一次实跑结果：

- API 模式：`standard`
- 任务状态：`done`
- 产物类型：`json`、`markdown`、`binary`
- 产物数量：117 个 artifact 记录
- 输出目录：`dataset/mineru_output/standard/Nature_2023,_De_novo_design_of_luciferases/`

## 运行方式

安装依赖：

```bash
pip install -r requirements.txt
```

配置 MinerU API Key。在项目根目录创建 `.env` 文件：

```env
MINERU_API_KEY=your_mineru_api_key
```

`.env` 已被 `.gitignore` 忽略，请不要把真实 API Key 提交到公开仓库。

运行抽取脚本：

```bash
python scripts/mineru_extract.py
```

校验样例数据：

```bash
python scripts/expand_luxalign_samples.py
python scripts/expand_source_paper_samples.py
python scripts/enrich_traceability.py
python scripts/validate_dataset.py
```

脚本默认读取：

```text
dataset/Nature 2023, De novo design of luciferases.pdf
```

并将结果写入：

```text
dataset/mineru_output/
```

## 数据格式

主数据文件为 JSONL：

```text
dataset/sci_align_luxsit_samples.jsonl
```

单条样本示例：

```json
{
  "sample_id": "SA-001",
  "paper_id": "Nature_2023_De_novo_design_of_luciferases",
  "object_name": "Artificial luciferases",
  "alignment_type": "object_goal_alignment",
  "modality_source": ["text"],
  "source_span": "To overcome the limitations of native luciferases ...",
  "aligned_entities": ["small size", "high thermostability", "high substrate specificity", "cell expression"],
  "aligned_text": "The design goal is to create de novo luciferases that are small, highly thermostable, well-expressed, and highly specific to synthetic luciferins.",
  "evidence": "User intent and quantifiable goal from the source case.",
  "quality_tag": "verified",
  "page_number": "5",
  "mineru_version": "0.2.1",
  "mineru_extraction_confidence": 0.95
}
```

完整字段定义见：

```text
dataset/sci_align_luxsit_schema.json
```

## 当前完成度

已完成：

- 110 条代表性 Sci-Align 样例数据（全部来自 MinerU 工具链产物）
- JSON 与 JSONL 两种数据格式
- JSON Schema
- 原始论文 PDF 样例
- Sci-Base 预览小样本，用于后续扩展来源说明
- MinerU 标准 API 实跑输出
- 自动化 MinerU 抽取脚本
- 复现说明、依赖文件与数据校验脚本
- 提交包索引目录
- 技术报告、构建流程、提交说明与文件清单
- CC-BY-4.0 许可协议

待扩展：

- 将样本规模扩展到 1000 条以上
- 增加更多同领域论文来源
- 补充图像路径、表格单元格、版面坐标等更细粒度多模态证据
- 增加双人复核记录与质量评估统计
- 发布公开数据集下载链接

## 提交材料对应关系

| 赛题要求 | 仓库文件 |
| --- | --- |
| 参赛数据集文件 | `dataset/sci_align_luxsit_samples.jsonl` |
| 原始数据样例 | `dataset/Nature 2023, De novo design of luciferases.pdf` |
| 技术报告 | `docs/sci_align_luxsit_technical_report.md` |
| 数据集构建方案 | `docs/sci_align_luxsit_build_pipeline.md` |
| MinerU 使用说明 | `docs/sci_align_luxsit_build_pipeline.md`、`scripts/mineru_extract.py` |
| 过程代码 | `scripts/mineru_extract.py`、`scripts/expand_luxalign_samples.py`、`scripts/expand_source_paper_samples.py`、`scripts/enrich_traceability.py` |
| 复现说明 | `docs/reproducibility.md`、`requirements.txt` |
| 数据校验 | `scripts/validate_dataset.py` |
| 文件清单 | `docs/LuxAlign_file_manifest.md` |
| 提交说明 | `docs/LuxAlign_submission_guide.md` |
| 开源协议 | `LICENSE` |

## 许可协议

本项目采用 CC-BY-4.0 许可协议。使用本项目数据、文档或代码时，请保留来源署名，并遵守原始论文与第三方工具的许可要求。
