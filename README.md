# BioEvidence Agent v0.2

**Biomedical evidence, research integrity & structural biology**

生物医学文献证据评估、科研诚信追踪与蛋白质结构可信度审核 Agent Skill。面向科研人员，支持中文和英文。它以具体科学结论为评价单位，区分独立重复、证据冲突、撤稿与结构模型的适用范围。它不是独立运行的 AI 服务，也不保证识别所有科研不端。

## 功能 / Features

- 检索 CNS、PubMed、Europe PMC、Crossref、PubPeer、Retraction Watch、期刊声明及可公开访问的微信文章；对独立数据集去重，对支持和反对证据分别评级（L1–L5）。
- 检索 UniProt、RCSB PDB、PDBe、EMDB、BMRB、PED、AlphaFold DB；提供序列、PDB/mmCIF 下载、实验数据链接以及结构可靠性（S0–S3）和研究用途适配性。
- 追踪更正、撤稿、PDB 版本变更、验证报告和证据变化；有授权时以 GitHub PR 更新知识库，不自动把未经证实的质疑写成事实。
- 内置 α-synuclein 示例和坐标下载工具。下载不等同于结构验证。

## 1. 获取与发布 / Get started

如已在 GitHub 仓库内浏览本文件，点击 **Code → Download ZIP**，或克隆实际仓库：

```bash
git clone https://github.com/YOUR_USERNAME/BioEvidence-Agent.git
cd BioEvidence-Agent
```

若收到 `skill.zip`，先解压；将其中 `bioevidence/` 目录**内部**的文件上传到新建仓库根目录，保留 `SKILL.md`、`agents/`、`references/`、`scripts/` 及本 README 的相对路径。也可将原 ZIP 作为 GitHub Release 附件供 Skill 用户下载。上述 URL 是占位示例，并非已建立的仓库。首次创建仓库可使用 GitHub 网页 New repository → Add file → Upload files；不要上传访问令牌或未公开数据。

## 2. 在 AI 客户端使用 / Use with an AI client

- 支持 Agent Skills 的 ChatGPT 或其他客户端：从其 Skill 管理入口导入 `skill.zip`（若该客户端或账号支持），或按客户端说明安装完整 `bioevidence/` 目录。启用联网检索和必要的文件工具。随后选择 BioEvidence Agent 或在对话中明确要求使用它。
- 不支持 Skill 导入时：把 `SKILL.md` 及 `references/` 中相关文件交给有联网能力的 AI，要求它按这些指令执行；仅上传 README 不会自动启用 Skill。
- GitHub 网页本身不会运行 Agent；连接 GitHub 并授权写入后，明确目标仓库和分支，要求以 PR 提交更新。没有权限时只生成建议记录。

示例提示词（复制即可）：

```text
使用 BioEvidence，检索人类 α-synuclein（SNCA/P37840）的游离单体、膜结合单体、
寡聚体、体外重组纤维和 PD/DLB/MSA 患者来源纤维。返回 UniProt、PDB/mmCIF、
EMDB、PED、DOI，区分真实实验结构与预测，审查验证报告，给出 S 等级、实际
坐标覆盖和适用范围，并列出独立证据、撤稿更正和未完成的核查。
```

```text
审核 PDB 8A9L 的序列覆盖、患者来源、EMDB、局部分辨率、模型验证和原文诚信状态；
判断是否适合研究 Lewy fold 纤维界面，不要把纤维单链作为游离单体。
```

## 3. 下载 αSyn 结构文件 / Download coordinates

Python 3.9+，无需第三方包，需要互联网。推荐 mmCIF，旧版 PDB 可能不支持部分条目。

```bash
python scripts/fetch_structures.py --asyn --format cif
python scripts/fetch_structures.py 1XQ8 8A9L 6XYO 6XYP --format both
python scripts/fetch_structures.py 8A9L --out data/coordinates
```

程序从 RCSB 下载七个示例 PDB ID 的坐标，检查文件 ID 和坐标标记，按 SHA-256 归档，生成有时间戳的 JSON manifest；失败返回非零退出码并保留既有文件。它不会获取 PED 构象或 EMDB 大体积图谱，请从相应数据库条目下载。它不自动评估 map-model fit、结构几何或论文诚信；这些由 Agent 按审核标准分析。下载脚本已做本地模拟测试，真实在线下载尚未验证（构建环境无法访问坐标服务器）。ZIP 不包含真实坐标文件，使用上面的命令获取。

### αSyn starter index

Human [UniProt P37840](https://www.uniprot.org/uniprotkb/P37840/entry) · [FASTA](https://rest.uniprot.org/uniprotkb/P37840.fasta) · [完整示例和评级理由](references/asyn.md)

| State | Entry | Coordinate / data |
|---|---|---|
| Free monomer ensemble | [PED P37840](https://proteinensemble.org/browse?uniprot_acc=P37840) | 按具体集合下载 |
| Micelle-bound | [1XQ8](https://www.rcsb.org/structure/1XQ8) | [CIF](https://files.rcsb.org/download/1XQ8.cif) · [PDB](https://files.rcsb.org/download/1XQ8.pdb) |
| SLAS micelle-bound | [2KKW](https://www.rcsb.org/structure/2KKW) | [CIF](https://files.rcsb.org/download/2KKW.cif) |
| Soluble oligomer | [EMD-16466](https://www.ebi.ac.uk/emdb/EMD-16466) | 18.3 Å density map, not atomic coordinates |
| Recombinant fibril | [6CU8](https://www.rcsb.org/structure/6CU8) | [CIF](https://files.rcsb.org/download/6CU8.cif) |
| Solid-state NMR fibril | [2N0A](https://www.rcsb.org/structure/2N0A) | [CIF](https://files.rcsb.org/download/2N0A.cif) |
| PD/DLB Lewy fold | [8A9L](https://www.rcsb.org/structure/8A9L) | [CIF](https://files.rcsb.org/download/8A9L.cif) · [PDB](https://files.rcsb.org/download/8A9L.pdb) |
| MSA type I | [6XYO](https://www.rcsb.org/structure/6XYO) | [CIF](https://files.rcsb.org/download/6XYO.cif) · [PDB](https://files.rcsb.org/download/6XYO.pdb) |
| MSA type II-1 | [6XYP](https://www.rcsb.org/structure/6XYP) | [CIF](https://files.rcsb.org/download/6XYP.cif) · [PDB](https://files.rcsb.org/download/6XYP.pdb) |

这些仅为截至 2026-12-10 的条目级初步核查，完整验证报告尚未审核，不代表所有结构都已验证。使用 [Mol*](https://molstar.org/) 或本地 PyMOL/ChimeraX 查看坐标，注意实际解析残基和纤维装配层数。

## 4. 评级 / Grading

科学结论 L1–L5：证据不足 → 初步 → 中等 → 高 → 充分确立；按独立数据集、质量、适用性、正反证据调整，不是概率。结构 S0–S3：未核实/不适用 → 预测或有限证据 → 实验条目待完整审核 → 特定用途验证充分。结构等级与用途匹配、科研诚信状态分别记录。参见 [证据规则](references/evidence.md) 和 [结构规则](references/structures.md)。

## 5. 每日更新 / Daily updates

本版本未附已运行的定时服务。可在支持联网与授权 GitHub 的 AI 客户端建立每日任务，或自行开发 GitHub Actions 工作流，配置有权限的检索与模型接口以及 PR 权限。Skill 本身不会因上传 GitHub 而自动执行。建议每日滚动检索 7 天避免索引延迟；与现有 DOI、PDB ID、数据集及版本去重；对新增或改变的记录生成 PR，经人工审核再合并。公开微信和 PubPeer 仅作线索，记录访问失败，不绕过限制。

建议任务指令：使用 BioEvidence 检索追踪主题过去七天的新研究、独立验证、撤稿更正及新结构，比较现有数据，生成每日变更报告和待审 PR；不覆盖历史，不把未经证实的质疑当成结论。无写权限时返回报告。

知识库路径和 JSON 字段见 [storage.md](references/storage.md)。大体积密度图默认只保存官方链接和校验信息。GitHub Actions 可用于调度，但需要另行实施模型调用和权限，当前并未部署。

## 6. Repository layout

```text
SKILL.md                     Agent entrypoint
README.md                    User guide
agents/openai.yaml           Client metadata
references/evidence.md       Literature and integrity grading
references/structures.md     Structure verification rubric
references/asyn.md           Alpha-synuclein starter index
references/api_reference.md  Public database endpoints
references/storage.md        Knowledge base schema and PR rules
scripts/fetch_structures.py  Coordinate downloader
```

For citation, cite the original paper and archive entry/DOI, not this agent alone. Follow database and publication terms. No blanket license for third-party datasets is granted by this repository. Report errors with accession, DOI, source link, date and reproducible evidence. This is a research aid, not a clinical decision tool.
