# Figure and Table Captions

Use this file when writing or auditing figure and table captions. Follow
[publication-target.md](publication-target.md) for target-specific format,
panel notation, attribution, and word limits.

## Caption content

1. **Opening description** that names the figure or states its main result.
2. **Panel descriptions** in the figure's reading order, with labels that match
   the artwork.
3. **Statistics**: sample size `n=`, error type, and
   test — *"mean ± 95% CI (n = 1373) … one-way ANOVA with Tukey correction."*
4. **Source data and attribution** when applicable. Refer to the actual data
   file or repository and provide the permission wording for reused artwork.

## Tense

- Visual facts in **present** tense — *"are shown as cyan sticks"*, *"depicts"*.
- Methods/how-it-was-made in **past** tense — *"was performed"*, *"was adopted
  from"*.

## Self-containment rule

A legend must be readable away from the body text. Put colour/shape mappings,
sample size, and key numeric anchors (PDB id, RMSD, units) into the legend
itself — *"tRNA-Glu of E. coli (PDB: 2DER chain C). 76 nt, RMSD: 2.88 Å."*;
*"Grey boxes designate what is defined by the benchmark, and orange boxes
indicate what is unique to each solution."*

## Display-label capitalization

- Treat in-figure legend entries as display labels. Start ordinary descriptive labels with an uppercase letter, for example `Tuned XGBoost`, `Tuned RF`, `+ Semantic guidance`, and `+ Causal guidance`.
- Preserve canonical product/model spelling exactly, including internal capitals, hyphens, periods, and abbreviations such as `XGBoost`, `DeepSeek`, `GPT-5.2`, and `RF`.
- In prose legend sentences, use normal sentence grammar rather than forcing every term into display case.
- Do not apply `.title()` or equivalent automatic title-casing because it corrupts canonical names.

## Advanced: the claim-closing sentence

A legend's final sentence may advance an argument rather than only describe —
*"…indicating that these co-folding models are not predicting poses based on
physics but rather learning patterns in global structures."* Use sparingly, and
only when the panel actually supports the inference.

## Review/Perspective legends

When a figure aggregates published work, cite the source of each panel and use
the credit line required by the license or permission grant.

## Table captions

Describe what the table compares. Define units, abbreviations, and statistics
in the caption or notes. Refer to Methods for detailed procedures.

## Nature Communications Caption Example

A 2025 sample of *Nature Communications* CS/AI papers used `Fig. N |` with a
short bold title, lowercase panel letters, concise descriptions, statistics,
and a source-data statement where supplied. Use this example when a
Nature-style caption is requested and verify any submission limits separately.

## 中文图注要点

- 先概括整图，再按阅读顺序说明各面板，注明样本量、误差、检验和实际的数据来源。图号、面板字母和字数按目标期刊要求处理。
- 时态:视觉事实用现在时,制作方法用过去时。
- 自足:颜色/形状映射、样本量、关键数值(PDB/RMSD/单位)都写进图注,使其脱离正文可读。
- 图内图例按展示标签处理,普通描述首字母大写,同时保留 `XGBoost`、`DeepSeek`、`GPT-5.2`、`RF` 等规范拼写;正文仍按句法大小写,不要盲目自动 title case。
- 进阶:图注末句可给一句推断结论,但须确有面板支撑。
- 综述图注：逐面板注明来源，并按许可证或授权条款写明版权归属。
