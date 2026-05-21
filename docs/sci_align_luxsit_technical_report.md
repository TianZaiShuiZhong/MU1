# LuxAlign-Align-1K 技术报告

## 1. 数据集简介

### 1.1 摘要

LuxAlign-Align-1K 是一个围绕人工荧光素酶 LuxSit / LuxSit-i 构建的 Sci-Align 多模态科学对齐数据集。数据集聚焦同一科学对象在论文中的多种表达形式，包括正文描述、图注、表格、实验指标、蛋白突变信息和细胞实验结论，并将其统一为可训练、可检索、可审计的结构化样本。该数据集适合用于跨模态科学理解、科学问答、蛋白设计知识抽取和实验信息标准化表示。

### 1.2 核心特点

- 单对象聚焦，围绕 LuxSit / LuxSit-i 构建稳定 schema。
- 多模态对齐，覆盖正文、图注、表格、序列和实验结果。
- 可验证可追溯，每条样本保留证据片段和质量标签。
- AI-Ready，适合直接用于训练、检索与评测。
- 构建流程明确，满足 MinerU 工具链要求。

LuxAlign-Align-1K 是一个面向 **Sci-Align（科学对齐数据）** 方向的多模态科学对齐数据集，围绕同一科学对象——人工荧光素酶 LuxSit / LuxSit-i——构建跨文本、图表、实验指标、蛋白序列和功能描述的结构化对齐样本。

与 Sci-Evo 侧重“科学推理过程”不同，本数据集的核心任务是让模型准确理解同一科学对象在论文中出现的不同表达形式，并建立稳定的一致性映射，例如：

- 研究目标与量化指标的对齐
- 方法与实验结果的对齐
- 突变位点与活性变化的对齐
- 图注、表格数值与正文叙述的对齐
- 细胞实验场景与功能结论的对齐

本数据集适用于科学文献结构化抽取、跨模态检索、蛋白设计知识问答、实验流程表示和科学信息统一编码。

## 2. 数据集设计方案

### 2.1 设计目标

本数据集的目标是将单一科学对象的多模态信息整理为机器可读、可审计、可复现的对齐单元。每条样本只表达一个明确的科学事实或一类明确的对齐关系，避免将多个事实混入同一个样本中。

### 2.2 设计原则

1. **单对象聚焦**：所有样本都围绕 LuxSit / LuxSit-i 这一对象族展开。
2. **单事实表达**：每条样本只表达一个对齐关系，便于训练与检索。
3. **多模态一致**：文本、表格、图注、指标、实验流程必须互相可追溯。
4. **可验证**：每条样本保留证据片段，能够回溯到原始论文或材料。
5. **标准化输出**：保留统一实体名、单位、数值和标准化描述。

### 2.3 对齐类型

建议将数据集划分为以下五类对齐任务：

- `object_goal_alignment`：研究目标与量化指标对齐
- `method_result_alignment`：方法步骤与结果对齐
- `mutation_function_alignment`：突变与功能变化对齐
- `figure_caption_alignment`：图像、图注与正文对齐
- `table_text_alignment`：表格数值与正文对齐

### 2.4 创新点

1. 以单一科学对象为中心，降低跨论文、跨对象对齐的歧义。
2. 把蛋白设计论文中的方法、指标和功能关系统一编码成结构化样本。
3. 保留对齐关系的证据片段，便于审计与人工复核。
4. 同时兼顾科学检索、训练和评测三类用途，不仅是静态摘录。
5. 以公开论文为基础，易于复制、扩展和开源共享。

## 3. 数据集结构说明

### 3.1 存储格式

建议使用 JSONL 作为主存储格式，便于大规模处理、增量更新和分布式读取；同时可提供 JSON 版本作为样例包。

### 3.2 字段定义

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `sample_id` | string | 样本唯一编号 |
| `paper_id` | string | 文献或来源编号 |
| `object_name` | string | 科学对象名称 |
| `alignment_type` | string | 对齐类型 |
| `modality_source` | array[string] | 源模态，如 text、table、figure、sequence |
| `source_span` | string | 原始片段或定位信息 |
| `aligned_entities` | array[string] | 对齐到的核心实体 |
| `aligned_text` | string | 标准化后的统一描述 |
| `evidence` | string | 证据摘要或校验说明 |
| `quality_tag` | string | 质量标记，如 verified、needs_review |
| `unit` | string | 指标单位，可选 |
| `value` | string | 数值字段，可选 |
| `figure_id` | string | 图编号，可选 |
| `table_id` | string | 表编号，可选 |
| `notes` | string | 人工复核备注，可选 |

### 3.3 语义规范

- `object_name` 必须使用统一命名，避免同一对象出现多个写法。
- `source_span` 应尽可能短，但足以证明对齐关系。
- `aligned_text` 需将模糊叙述改写为标准化事实句。
- 数值类内容必须保留单位，必要时拆分为 `value` 和 `unit`。
- `quality_tag` 必须至少区分“已验证”和“待复核”。

## 4. 数据来源

本数据集基于公开论文及其补充材料构建，主要围绕 de novo luciferase 的设计、筛选、突变优化与细胞实验验证过程。

可用来源类型包括：

- 论文正文
- 图注与图形说明
- 表格与补充表
- 实验方法描述
- 结果段落中的定量指标

构建时应确保来源为公开、可访问、可追溯材料，避免使用未授权内容。

## 5. MinerU 使用方式

本赛题要求构建过程至少使用一项 MinerU 工具链。本项目遵循以下流程通过 MinerU 提取信息：

1. 使用 MinerU 对论文 PDF 进行版面解析，识别标题、段落、表格、图注和版面层级。
2. 使用 MinerU 的 OCR / layout 能力提取图中文字、表格内容和嵌入式标注。
3. 将抽取结果拆分为最小对齐单元，例如一个方法步骤、一项实验结果、一个数值指标。
4. 对关键样本进行人工校对，确认数值、单位、命名和结论一致。
5. 输出 JSONL 对齐样本，并保留 MinerU 处理日志或配置记录以支持复现。

**实现细节与版本信息：**
- 原始文献：Yeh, A.H., et al. "De novo design of luciferases using deep learning." *Nature* 614, 774–780 (2023).
- MinerU 调用方式：标准 API v4，本地文件签名上传 + `extract-results/batch` 轮询。
- 运行模式：`model_version=vlm`，`language=ch`，`is_ocr=true`，`enable_table=true`，`enable_formula=true`。
- 实测输出目录：`dataset/mineru_output/standard/Nature_2023,_De_novo_design_of_luciferases/`。
- 输出格式支持 JSON、ZIP、Markdown 与 JSONL 清单，每条运行记录都保留页码、模型版本和产物路径追溯字段。

## 6. 标注规范

### 6.1 标注单位

每条标注的最小单位是一个“科学对齐关系”，而不是长段落摘要。

### 6.2 标注步骤

1. 从原始文献中定位目标片段。
2. 确认该片段对应的核心科学对象。
3. 判断其属于哪一类对齐关系。
4. 提取标准化描述与关键实体。
5. 记录证据片段和质量标签。

### 6.3 归一化规则

- 同义写法统一到一个主实体名，如 LuxSit / LuxSit-i。
- 数值统一保留原始单位，不做无依据换算。
- 蛋白突变位点统一写成标准格式，例如 A96M。
- 底物名称和缩写必须在同一数据集中保持一致。

### 6.4 负样本与待复核样本

为了保证数据质量，建议额外保留：

- `needs_review`：存在歧义、证据不足或需要人工复核的样本
- `excluded`：无法确认来源或无法建立稳定对齐关系的片段

## 7. 数据质量评估方法

建议从以下四个维度评估数据集质量：

### 7.1 事实一致性

检查每条样本是否与原文、图注或表格一致，是否存在数值错误、单位错误或结论偏差。

### 7.2 对齐精度

检查样本中的源片段是否准确映射到对应实体，是否出现跨对象混淆或对齐对象过宽的问题。

### 7.3 结构完整性

检查字段是否齐全、类型是否正确、必填字段是否缺失、JSON 是否可解析。

### 7.4 一致性与可复现性

检查同类样本是否遵循统一 schema，能否通过固定处理流程重复生成相同结果。

### 7.5 推荐指标

可在技术报告中给出以下可量化指标：

- 字段完整率
- 数值/单位一致率
- 人工抽检准确率
- 对齐标签一致率
- 复现成功率

## 8. 数据使用方式

数据集建议用于以下任务：

1. 跨模态科学检索：给定一个图注、表格行或实验描述，检索对应的标准化事实。
2. 科学问答：根据对齐事实回答关于 LuxSit / LuxSit-i 的基础问题。
3. 信息抽取微调：训练模型学习从论文中抽取结构化科学对齐关系。
4. 科学知识统一表示：作为蛋白设计和实验结果的标准化中间表示。

建议输出格式同时支持：

- JSONL 训练数据
- CSV 检索索引
- 人工可读 Markdown 样例说明

## 9. 开源开放与生态影响

为了响应竞赛号召，提高生态影响力与复用价值，本项目将全部构建流程代码、数据集样本、原始 PDF 以及完整的技术报告进行开源。

**核心开源位置与协议**：
- **开源代码与数据集仓库（GitHub）**: [https://github.com/TianZaiShuiZhong/MU1](https://github.com/TianZaiShuiZhong/MU1)
- **开源协议**: 采用知识共享署名 4.0 国际许可协议（CC-BY-4.0），位于仓库根目录的 `LICENSE` 文件中。

本数据集可被直接复用于相关科研任务的模型训练，并且构建流程代码可以被用于其它单事实科学对象的平行扩展，极具生态扩展性。

- 科学文献结构化抽取
- 蛋白质设计知识库构建
- 实验结果与方法联动检索
- 科学问答中的证据定位
- 多模态模型的科学对齐训练

尤其在以下方向具有直接价值：

- 化学智能
- 生物分子设计
- 生物实验自动化
- 科学文献理解
- 科学知识图谱构建

## 10. 110 条完整样例说明

当前 JSONL 文件包含 110 条代表性样例，覆盖该数据集的主要对齐类型。下面详细列出前 10 条核心样例，并补充说明新增样例的覆盖范围；完整字段以 `dataset/sci_align_luxsit_samples.jsonl` 为准。

### 样例 1：研究目标与量化指标对齐

- `sample_id`：SA-001
- `alignment_type`：`object_goal_alignment`
- `object_name`：Artificial luciferases
- `source_span`：描述从头设计人工荧光素酶，要求小分子量、高稳定性、强细胞表达和高底物特异性。
- `aligned_text`：de novo luciferases should be small, thermostable, express well in cells, and be highly specific to synthetic luciferins.
- 说明：该样例定义了整个数据集的任务目标，是科学对象级目标对齐的起点。

### 样例 2：方法与结果对齐

- `sample_id`：SA-002
- `alignment_type`：`method_result_alignment`
- `object_name`：NTF2-like scaffolds
- `source_span`：trRosetta 通过序列空间蒙特卡洛搜索生成了 1,615 个 hallucinated scaffolds。
- `aligned_text`：trRosetta generated 1,615 hallucinated NTF2 scaffolds for luciferase design.
- 说明：该样例将工具名称、输入策略和输出数量绑定在一起，适合训练模型理解“方法-产出”映射。

### 样例 3：催化位点与底物关系对齐

- `sample_id`：SA-003
- `alignment_type`：`mutation_function_alignment`
- `object_name`：DTZ catalytic pocket
- `source_span`：RifGen 与 RifDock 结合 anionic DTZ conformers，在口袋中定位关键精氨酸残基。
- `aligned_text`：RifGen and RifDock positioned catalytic side chains in the DTZ-binding pocket, including an arginine residue near the substrate core.
- 说明：该样例强调催化残基与底物稳定性的结构化关系。

### 样例 4：计算设计批量与实验筛选对齐

- `sample_id`：SA-004
- `alignment_type`：`table_text_alignment`
- `object_name`：Computational design pool
- `source_span`：7,648 个设计被选中并作为 pooled oligos 用于实验筛选。
- `aligned_text`：RosettaDesign yielded 7,648 designs synthesized as pooled oligos for screening.
- 说明：该样例适合表格数字、实验规模和筛选流程的统一编码。

### 样例 5：表达筛选与活性结果对齐

- `sample_id`：SA-005
- `alignment_type`：`method_result_alignment`
- `object_name`：E. coli screening
- `source_span`：在大肠杆菌表达和 colony-based screening 后，识别出 3 个活性设计。
- `aligned_text`：E. coli colony-based screening identified three active luciferase designs.
- 说明：该样例将表达宿主、筛选方式与结果数量对齐。

### 样例 6：蛋白性质与稳定性对齐

- `sample_id`：SA-006
- `alignment_type`：`figure_caption_alignment`
- `object_name`：LuxSit
- `source_span`：LuxSit 为 117 个残基、13.9 kDa，且在 95 °C 下未完全展开。
- `aligned_text`：LuxSit is a 117-residue protein of 13.9 kDa that remains structured at 95 °C.
- 说明：该样例适合作为蛋白基础性质的标准事实单元。

### 样例 7：二轮设计与活性确认对齐

- `sample_id`：SA-007
- `alignment_type`：`method_result_alignment`
- `object_name`：h-CTZ-specific luciferases
- `source_span`：AlphaFold2 和 ProteinMPNN 在 46 个设计中识别出 2 个活性设计。
- `aligned_text`：AlphaFold2 and ProteinMPNN were used to design 46 candidates, of which two showed h-CTZ luciferase activity.
- 说明：该样例体现二轮设计和实验筛选之间的对应关系。

### 样例 8：位点饱和突变与活性提升对齐

- `sample_id`：SA-008
- `alignment_type`：`mutation_function_alignment`
- `object_name`：LuxSit-i
- `source_span`：A96M 和 M110V 突变分别带来 16 倍和 19 倍活性提升。
- `aligned_text`：Site-saturation mutagenesis identified A96M and M110V as beneficial mutations that increased activity.
- 说明：该样例是突变-功能对齐的典型形式，可直接用于蛋白工程知识抽取。

### 样例 9：底物选择性对齐

- `sample_id`：SA-009
- `alignment_type`：`table_text_alignment`
- `object_name`：LuxSit-i substrate specificity
- `source_span`：LuxSit-i 对 DTZ 具有 50 倍于 bis-CTZ 的选择性，对其他 luciferins 则超过 100 倍。
- `aligned_text`：LuxSit-i exhibits 50-fold selectivity for DTZ over bis-CTZ and more than 100-fold over other luciferins.
- 说明：该样例突出科学对象的功能特异性，适合定量事实检索。

### 样例 10：细胞中多重报告功能对齐

- `sample_id`：SA-010
- `alignment_type`：`figure_caption_alignment`
- `object_name`：Multiplexed mammalian cell assay
- `source_span`：在 HEK293T 细胞中，LuxSit-i 成功实现 NF-κB 与 cAMP-PKA 信号通路的同步报告。
- `aligned_text`：In HEK293T cells, LuxSit-i enabled simultaneous multiplexed reporting of NF-κB and cAMP-PKA pathways.
- 说明：该样例体现了应用级科学功能对齐，能够支持下游系统的场景化问答与可视化。

### 新增样例 11-50：MinerU 证据扩展

新增的 40 条样例来自 MinerU 标准 API 对同一论文的 `full.md`、`content_list`、图注、图表和表格抽取结果，重点补强以下维度：

- SA-011 至 SA-013：补充设计目标、天然 luciferase 局限和 DTZ 作为目标底物的选择依据。
- SA-014 至 SA-019：补充 NTF2 拓扑选择、family-wide hallucination、RifGen/RifDock、RosettaDesign 过滤与 7,648 个候选设计的合成流程。
- SA-020 至 SA-022：补充 Extended Data Fig. 2、Fig. 2 与 AlphaFold2 结构预测中的筛选、表达、稳定性和结构一致性证据。
- SA-023 至 SA-025：补充催化 dyad、R60/A96/M110 位点组合突变和 LuxSit/LuxSit-i/LuxSit-f 序列比对表格证据。
- SA-026 至 SA-029：补充 LuxSit-i 催化效率、活细胞成像、底物选择性与 NF-κB / cAMP-PKA 多路复用报告证据。
- SA-030：补充 GenBank、设计模型和 Addgene 质粒等复用资源对齐。
- SA-031 至 SA-034：补充 Fig. 1 流程图、h-CTZ 设计轮次、ProteinMPNN 设计与成功率提升证据。
- SA-035 至 SA-041：补充 Fig. 2/3 中 SEC、CD、发射光谱、结构 RMSD、可见发光和 Michaelis 常数等图表证据。
- SA-042 至 SA-044：补充 Extended Data Fig. 7/8 中 pH 依赖、量子产率估计和 DTZ 自由能路径证据。
- SA-045 至 SA-048：补充 Extended Data Fig. 9/10 中亚细胞定位、细胞实验条件、细胞内 DTZ 选择性和光谱分辨报告证据。
- SA-049 至 SA-050：补充 Reporting Summary 中重复性说明和 HEK293T / HeLa 细胞系来源表格。

这些新增样例进一步提高了数据集中 `figure_caption_alignment` 与 `table_text_alignment` 的比例，并为后续接入图像路径、表格单元格和版面坐标提供了稳定样本基础。

### 新增样例 51-110：扩展论文多对象对齐

SA-051 至 SA-110 来自 `dataset/source_papers/` 中 5 篇同领域论文的 MinerU 标准 API 输出，每篇论文整理 12 条样例，用于把数据集从单一 LuxSit 论文扩展到更广泛的蛋白设计和生物发光语料。

- SA-051 至 SA-062：来自 CPDiffusion pAgo 论文，覆盖条件蛋白扩散模型、可编程核酸内切酶序列生成、结构/活性增强等方法-结果对齐。
- SA-063 至 SA-074：来自 neoLux 多重生物发光论文，覆盖新型 luciferase 体系、细胞成像、发光通道区分和多路报告实验。
- SA-075 至 SA-086：来自 AlphaFold、ESMFold 与 ProteinMPNN 零样本预测论文，覆盖蛋白设计成功率预测、结构置信度、序列设计和实验成功之间的关系。
- SA-087 至 SA-098：来自 ResiDPO 论文，覆盖设计偏好优化、designability 评估、训练策略和蛋白序列生成质量。
- SA-099 至 SA-110：来自 GenSLM TrpB 论文，覆盖序列生成式 AI、色氨酸合酶设计、功能筛选和多功能酶设计结果。

这些样例使数据集具备多论文、多任务、多蛋白对象的扩展雏形，同时仍保持统一 schema、统一质量标签和统一 MinerU 追溯字段。

当前样本统计如下：

| 指标 | 数值 |
| --- | --- |
| 样本总数 | 110 |
| `method_result_alignment` | 46 |
| `figure_caption_alignment` | 23 |
| `object_goal_alignment` | 17 |
| `table_text_alignment` | 16 |
| `mutation_function_alignment` | 8 |
| 覆盖论文数量 | 6 |
| LuxSit 主论文样本 | 50 |
| 5 篇扩展论文样本 | 60 |
| 包含 figure_id 的样本 | 45 |
| 包含 table_id 的样本 | 10 |
| 包含 MinerU content index / bbox 的样本 | 25 |
| 包含图像路径的样本 | 20 |
| 包含表格 HTML 的样本 | 3 |

为增强可审计性，样本 schema 已增加 `mineru_content_indices`、`figure_image_path`、`table_image_path`、`source_bbox`、`table_html` 与 `mineru_artifact_path` 等可选字段。当前已有 25 条样本回填了 MinerU 结构化定位信息，可直接追溯到 `content_list.json` 中的图像、图表或表格条目。

## 11. 数据构建方案

### 11.1 构建流程

1. 收集公开论文和补充材料。
2. 使用 MinerU 解析 PDF，获得段落、图注、表格和版面结构。
3. 对抽取内容进行对象级切分。
4. 按对齐类型生成初始样本。
5. 人工复核实体、单位、数值和结论。
6. 导出 JSONL 与说明文档。
7. 进行质量审查与重复检查。

### 11.2 合规要求

- 不生成虚假实验结果。
- 不伪造不存在的图表或数值。
- 不使用未授权数据。
- 对外发布前确认开源协议和数据来源许可。

### 11.3 可复现性要求

- 保留处理脚本和参数。
- 记录 MinerU 版本及运行方式。
- 保留样本的来源定位信息。
- 固化 JSON schema 与校验脚本。

## 12. 相关依赖与工具

本项目构建过程涉及以下工具或库：

- MinerU 工具链，用于 PDF 解析、OCR 和版面抽取
- JSON / JSONL 处理工具，用于样本组织和校验
- Python 数据处理脚本，用于清洗、规范化和导出

如需正式提交，建议在仓库中补充依赖版本、运行环境和命令说明。

## 13. 开放共享与发布建议

建议使用 CC-BY-4.0 或兼容协议发布数据集，并同步开放：

- 数据集下载链接
- 构建脚本
- 标注规范
- 技术报告
- 样例数据

这将有助于满足赛题中的开放共享与生态影响力要求。

## 14. 总结

LuxAlign-Align-1K 面向 Sci-Align 任务，围绕 LuxSit / LuxSit-i 构建单对象、多模态、可验证的科学对齐数据集。其优势在于：

- 科学对象明确，容易形成稳定 schema
- 数据中具有天然的图文表、数值与实验映射
- 适合跨模态理解、科学检索和结构化抽取
- 能够满足赛题对 AI-Ready、工程可复现和开放共享的要求

后续如继续扩展，可将该数据集从样例版扩展为更大规模的公开版，并补齐 MinerU 实际抽取流程、版本信息和完整数据下载入口。

## 15. 提交清单

建议最终提交时包含以下材料：

1. 数据集文件或公开链接。
2. 技术报告文档。
3. 原始数据样例或来源说明。
4. 构建脚本或处理流程说明。
5. MinerU 使用说明和版本信息。
6. 10 条以上完整样例。
7. 数据许可协议说明。

