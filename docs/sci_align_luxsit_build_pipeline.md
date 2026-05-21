# LuxAlign 数据构建流程

> 说明：以下流程已在本仓库中实际跑通。当前实现采用 MinerU 标准 API v4，对本地 PDF 进行签名上传、轮询查询、下载结果并解压归档。

## 1. 输入

- 公开论文 PDF
- 补充材料 PDF 或图片
- 图表截图或论文内嵌图像
- 论文表格和方法段落

## 2. 处理步骤

### Step 1: MinerU 解析

使用 MinerU 对 PDF 进行版面解析，抽取以下内容：

- 标题和章节层级
- 段落正文
- 图注和表注
- 表格内容
- 图中文字

### Step 2: 片段切分

将抽取结果切分成最小科学事实单元：

- 一个目标句
- 一个方法步骤
- 一个实验结论
- 一个数值指标
- 一个突变与功能关系

### Step 3: 实体归一

统一以下实体写法：

- 蛋白名称：LuxSit、LuxSit-i
- 底物名称：DTZ、h-CTZ
- 突变位点：A96M、M110V
- 工具名称：trRosetta、RifGen、RifDock、RosettaDesign、AlphaFold2、ProteinMPNN

### Step 4: 对齐标注

为每个片段打上对齐类型：

- 目标-指标对齐
- 方法-结果对齐
- 突变-功能对齐
- 图注-正文对齐
- 表格-正文对齐

### Step 5: 质量复核

检查以下问题：

- 数值是否抄写正确
- 单位是否一致
- 是否跨对象误对齐
- 是否将一个事实拆分得过粗或过细

### Step 6: 导出

导出为 JSONL，字段满足 [sci_align_luxsit_schema.json](sci_align_luxsit_schema.json) 的要求。

### 实际执行结果

- 运行脚本：[`scripts/mineru_extract.py`](../scripts/mineru_extract.py)
- 输入文件：[`dataset/Nature 2023, De novo design of luciferases.pdf`](../dataset/Nature%202023,%20De%20novo%20design%20of%20luciferases.pdf)
- 结果目录：[`dataset/mineru_output/standard/Nature_2023,_De_novo_design_of_luciferases/`](../dataset/mineru_output/standard/Nature_2023,_De_novo_design_of_luciferases)
- 运行清单：[`dataset/mineru_output/luxalign_auto_mineru_results.jsonl`](../dataset/mineru_output/luxalign_auto_mineru_results.jsonl)

### 扩展论文执行结果

- 输入目录：[`dataset/source_papers/`](../dataset/source_papers)
- 论文数量：5
- 执行状态：全部 `done`
- 运行清单：[`dataset/mineru_output/luxalign_source_papers_mineru_results.jsonl`](../dataset/mineru_output/luxalign_source_papers_mineru_results.jsonl)
- 摘要文档：[`docs/source_papers_mineru_summary.md`](source_papers_mineru_summary.md)

## 3. 产物

- `sci_align_luxsit_samples.json`：样例数据
- `sci_align_luxsit_schema.json`：数据 schema
- `sci_align_luxsit_build_pipeline.md`：构建流程
- `sci_align_luxsit_technical_report.md`：技术报告
- `dataset/mineru_output/luxalign_auto_mineru_results.jsonl`：MinerU 运行清单
- `scripts/expand_luxalign_samples.py`：基于 MinerU 文本、图注与表格证据扩展样例
- `scripts/expand_source_paper_samples.py`：基于 5 篇扩展论文补充 SA-051 至 SA-110 的样例
- `scripts/enrich_traceability.py`：回填 MinerU content index、图像路径、bbox 与表格 HTML
- `scripts/validate_dataset.py`：样例数据基础校验脚本

## 4. 复现与校验

当前仓库已补充最小复现说明与依赖文件：

- 复现说明：[`docs/reproducibility.md`](reproducibility.md)
- 依赖文件：[`requirements.txt`](../requirements.txt)
- Python 版本：3.13.3
- requests 版本：2.33.1
- MinerU 调用方式：standard API v4

安装依赖：

```bash
pip install -r requirements.txt
```

运行 MinerU 抽取：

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

## 5. 后续扩展方向

1. 将样例扩展到 1000 条以上。
2. 为每条样本增加来源坐标，如页码、图号、表号。
3. 增加双人复核记录。
4. 补充公开仓库链接和数据下载说明。
