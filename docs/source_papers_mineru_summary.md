# Source Papers MinerU Summary

本文件记录 `dataset/source_papers/` 中 5 篇扩展论文的 MinerU 标准 API 抽取结果。它们作为 LuxAlign 后续从单论文样例扩展到多文献 Sci-Align 数据集的原始语料来源。

## 执行命令

```bash
python scripts/mineru_extract.py --input-dir dataset/source_papers --manifest-name luxalign_source_papers_mineru_results.jsonl --append-manifest
```

## 运行结果

| 论文 PDF | 状态 | artifact 数 | 输出目录 |
| --- | --- | ---: | --- |
| `dataset/source_papers/A conditional protein diffusion model generates artificial programmable endonuclease sequences with enhanced activity.pdf` | done | 33 | `dataset/mineru_output/standard/A_conditional_protein_diffusion_model_generates_artificial_programmab_a471a48f42` |
| `dataset/source_papers/De-novo-luciferases-enable-multiplexed-bioluminesc.pdf` | done | 34 | `dataset/mineru_output/standard/De-novo-luciferases-enable-multiplexed-bioluminesc` |
| `dataset/source_papers/Evaluating zero-shot prediction of protein design success by AlphaFold, ESMFold, and ProteinMPNN.pdf` | done | 56 | `dataset/mineru_output/standard/Evaluating_zero-shot_prediction_of_protein_design_success_by_AlphaFol_7b16654a04` |
| `dataset/source_papers/Improving Protein Sequence Design through Designability Preference Optimization.pdf` | done | 38 | `dataset/mineru_output/standard/Improving_Protein_Sequence_Design_through_Designability_Preference_Optimization` |
| `dataset/source_papers/Sequence-based generative AI design of versatile tryptophan synthases.pdf` | done | 29 | `dataset/mineru_output/standard/Sequence-based_generative_AI_design_of_versatile_tryptophan_synthases` |

## Manifest

```text
dataset/mineru_output/luxalign_source_papers_mineru_results.jsonl
```

该 manifest 包含 5 条 `run_summary` 和 190 条 artifact 记录，总计 195 条 JSONL 记录。

## 说明

- 本轮扩展论文已经完成 PDF 上传、MinerU 解析、结果下载与解压。
- 当前主数据集已扩展到 110 条人工整理样例；其中这 5 篇论文贡献了 SA-051 至 SA-110 共 60 条多论文 Sci-Align 样例。
- `scripts/mineru_extract.py` 已支持 `--pdf`、`--input-dir`、`--limit`、`--manifest-name` 和 `--append-manifest` 参数。
