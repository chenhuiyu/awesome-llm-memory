#!/usr/bin/env python3
import yaml
from datetime import date
from collections import defaultdict, Counter
from pathlib import Path

entries = yaml.safe_load(Path("data/entries.yaml").read_text())

SECTIONS_EN = [
    ("Surveys & Taxonomies", "surveys_taxonomies"),
    ("Systems & Frameworks (stateful agents / memory managers)", "systems_frameworks"),
    ("Memory Representations — summary/notes", "repr_summary_notes"),
    ("Memory Representations — vector / retrieval memory", "repr_vector_retrieval"),
    ("Memory Representations — graph / knowledge memory", "repr_graph_knowledge"),
    ("Memory Representations — hybrid / hierarchical", "repr_hybrid_hierarchical"),
    ("Writing / Updating / Forgetting", "write_update_forget"),
    ("Benchmarks & Evaluation", "benchmarks_evaluation"),
    ("Datasets", "datasets"),
    ("Related Awesome Lists", "related_awesome"),
]

SECTIONS_ZH = [
    ("综述与分类法", "surveys_taxonomies"),
    ("系统与框架（有状态 Agent / 记忆管理）", "systems_frameworks"),
    ("记忆表征——摘要/笔记", "repr_summary_notes"),
    ("记忆表征——向量/检索记忆", "repr_vector_retrieval"),
    ("记忆表征——图/知识记忆", "repr_graph_knowledge"),
    ("记忆表征——混合/层级", "repr_hybrid_hierarchical"),
    ("写入 / 更新 / 遗忘", "write_update_forget"),
    ("基准与评测", "benchmarks_evaluation"),
    ("数据集", "datasets"),
    ("相关 Awesome 列表", "related_awesome"),
]

bucket = defaultdict(list)
for e in entries:
    bucket[e["category"]].append(e)

for k in bucket:
    bucket[k] = sorted(bucket[k], key=lambda x: (str(x["year"]), x["name"].lower()))


def table_header(lang="en"):
    if lang == "zh":
        return [
            "| 名称 | 年份 | 类型 | Memory Scope | 核心点 |",
            "|---|---:|---|---|---|",
        ]
    return [
        "| Name | Year | Type | Memory Scope | Key Idea |",
        "|---|---:|---|---|---|",
    ]


def row(e, lang="en"):
    link = e["links"][0]
    idea = e.get("key_idea_zh") if lang == "zh" and e.get("key_idea_zh") else e["key_idea"]
    idea = str(idea).replace("|", "\\|").replace("\n", " ")
    return f"| [{e['name']}]({link}) | {e['year']} | {e['type']} | {e['scope']} | {idea} |"


COMPARISON_EN = "## Memory systems compared (checked 2026-12-31)\n\n> Stars and licenses were read from each project's GitHub repo / LICENSE file on 2026-12-31. Benchmark scores are **vendor self-reported** unless noted, with different answer/judge models and harnesses — treat cross-vendor gaps as marketing-grade, not a controlled ranking (see the Mem0 ↔ Zep LoCoMo dispute). Sources: project READMEs/papers and the 2026-12-29 comparison at aiagentmemory.org.\n\n| System | Storage | Update / forgetting | Published benchmark (self-reported) | License | GitHub stars (2026-12-31) |\n|---|---|---|---|---|---:|\n| [Mem0](https://github.com/mem0ai/mem0) | Vector store (+ graph/KV on platform), user/session/agent scopes | LLM extraction with ADD/UPDATE/DELETE/NOOP reconciliation; delete API, no automatic decay by default | LoCoMo 92.5, LongMemEval 94.4, BEAM-1M 64.1 (Mem0 README/research page) | Apache-2.0 | 71,173 |\n| [Letta](https://github.com/letta-ai/letta) (ex-MemGPT) | Tiered: core (in-context blocks) / recall (message history) / archival (vector search), Postgres or SQLite | Agent self-edits memory via tools; context compaction/summarization; archival is append-and-search | LoCoMo 74.0 with a plain filesystem agent, gpt-4o-mini (Letta blog, 2025) | Apache-2.0 | 25,876 |\n| [Zep / Graphiti](https://github.com/getzep/graphiti) | Temporal knowledge graph (Neo4j/FalkorDB/Neptune), episodes + entities + facts | Bi-temporal edges: new facts invalidate old ones instead of deleting; validity windows kept | DMR 94.8% (Zep paper); LongMemEval 90.2, LoCoMo 94.7 (Zep research page, gpt-5.4 judge) | Graphiti Apache-2.0; Zep hosted is commercial (Community Edition deprecated) | Graphiti 34,058; Zep examples repo 5,063 |\n| [Hindsight](https://github.com/hindsightai/hindsight) | PostgreSQL + pgvector, four networks (world facts / experiences / opinions / observations) in isolated banks | retain/recall/reflect; background consolidation rebuilds observations and mental models | LongMemEval-S 94.6, LoCoMo 92.0, BEAM-1M 73.9 (vendor); paper: LongMemEval 91.4, LoCoMo 89.61 | MIT (full server) | 77,222 |\n| [MemOS](https://github.com/MemTensor/MemOS) | Hybrid memory OS: plaintext / activation / parametric memory in MemCubes, hybrid retrieval | Memory scheduling, merging and cross-task skill reuse; self-evolving updates | LoCoMo 88.83, LongMemEval 89.20 (MemOS README, read 2026-11-02) | Apache-2.0 | 12,733 |\n| [Cognee](https://github.com/topoteretes/cognee) | Knowledge graph + vector store, ECL (extract-cognify-load) pipeline | Re-cognify on new data; graph pruning/memify operations | LoCoMo 83.48, LongMemEval 51.80 in MemOS-run OmniMemEval comparison (competitor-run, not vendor) | Apache-2.0 | 34,312 |\n| [Supermemory](https://github.com/supermemoryai/supermemory) | Memory/context engine, user profiles + document search, local-first option | Profile extraction and updating from conversations and documents | LongMemEval 85.2 with Gemini-3 Pro (vendor report) | MIT (repo) | 32,380 |\n| [Honcho](https://github.com/plastic-labs/honcho) | Peer representations (people/groups) with async background reasoning | Continuous inference updates representations; dialectic Q&A over the model of a peer | LongMemEval-S 90.4 (vendor evals) | AGPL-3.0 | 8,646 |\n| [LangMem](https://github.com/langchain-ai/langmem) | LangGraph store; semantic / episodic / procedural memory types | Hot-path memory tools plus background extraction and consolidation | LoCoMo 58.10 when run by the Mem0 paper (2025, gpt-4o-mini; not vendor-run) | MIT | 1,836 |\n| [A-mem](https://github.com/agiresearch/A-mem) | Zettelkasten-style linked notes with LLM-generated keywords/tags/context | New notes trigger link creation and evolution of neighbouring notes | LoCoMo 48.38 when run by the Mem0 paper (2025; not vendor-run) | MIT (research repo) | 1,247 |\n\n**How to read this table:** pick by storage shape and update semantics first (facts that change → temporal graph; agent-owned state → Letta; drop-in personalization → Mem0/Hindsight), then run LongMemEval/LoCoMo/BEAM on your own harness before believing any score above.\n"

COMPARISON_ZH = '## 记忆系统对比（核查于 2026-12-31）\n\n> Star 数与 license 于 2026-12-31 读自各项目 GitHub 仓库 / LICENSE 文件。Benchmark 分数除注明外均为**厂商自报**，答题/判分模型与 harness 各不相同——跨厂商差距只能当营销级参考，不是受控排名（见 Mem0 ↔ Zep 的 LoCoMo 争议）。来源：各项目 README/论文与 aiagentmemory.org 2026-12-29 对比页。\n\n| 系统 | 存储方式 | 更新 / 遗忘机制 | 公开 benchmark（自报） | License | GitHub stars（2026-12-31） |\n|---|---|---|---|---|---:|\n| [Mem0](https://github.com/mem0ai/mem0) | 向量库（平台版加图/KV），user/session/agent 三级作用域 | LLM 抽取后 ADD/UPDATE/DELETE/NOOP 对账；有删除 API，默认不自动衰减 | LoCoMo 92.5、LongMemEval 94.4、BEAM-1M 64.1（Mem0 README/研究页） | Apache-2.0 | 71,173 |\n| [Letta](https://github.com/letta-ai/letta)（原 MemGPT） | 分层：core（上下文块）/ recall（消息历史）/ archival（向量搜索），Postgres 或 SQLite | Agent 用工具自改记忆；上下文压缩/摘要；archival 只追加可搜索 | 纯文件系统 agent LoCoMo 74.0，gpt-4o-mini（Letta 博客，2025） | Apache-2.0 | 25,876 |\n| [Zep / Graphiti](https://github.com/getzep/graphiti) | 时序知识图谱（Neo4j/FalkorDB/Neptune），episodes+实体+事实 | 双时态边：新事实使旧事实失效而非删除，保留有效期 | DMR 94.8%（Zep 论文）；LongMemEval 90.2、LoCoMo 94.7（Zep 研究页，gpt-5.4 判分） | Graphiti Apache-2.0；Zep 托管版商业（社区版已弃用） | Graphiti 34,058；Zep 示例仓库 5,063 |\n| [Hindsight](https://github.com/hindsightai/hindsight) | PostgreSQL+pgvector，四类网络（世界事实/经历/观点/观察），bank 隔离 | retain/recall/reflect；后台整合重建 observations 与 mental models | LongMemEval-S 94.6、LoCoMo 92.0、BEAM-1M 73.9（厂商）；论文 LongMemEval 91.4、LoCoMo 89.61 | MIT（完整服务端） | 77,222 |\n| [MemOS](https://github.com/MemTensor/MemOS) | 混合记忆 OS：明文/激活/参数记忆装进 MemCube，混合检索 | 记忆调度、合并与跨任务技能复用，自演化更新 | LoCoMo 88.83、LongMemEval 89.20（MemOS README，2026-11-02 读） | Apache-2.0 | 12,733 |\n| [Cognee](https://github.com/topoteretes/cognee) | 知识图谱+向量库，ECL（抽取-认知-加载）流水线 | 新数据重新 cognify；图修剪/memify 操作 | MemOS 跑的 OmniMemEval 对比中 LoCoMo 83.48、LongMemEval 51.80（竞品跑分，非厂商） | Apache-2.0 | 34,312 |\n| [Supermemory](https://github.com/supermemoryai/supermemory) | 记忆/上下文引擎，用户画像+文档搜索，可本地优先 | 从对话与文档抽取并更新画像 | LongMemEval 85.2，Gemini-3 Pro（厂商报告） | MIT（仓库） | 32,380 |\n| [Honcho](https://github.com/plastic-labs/honcho) | Peer（人/群体）表征，异步后台推理 | 持续推断更新表征；对 peer 模型做辩证问答 | LongMemEval-S 90.4（厂商评测） | AGPL-3.0 | 8,646 |\n| [LangMem](https://github.com/langchain-ai/langmem) | LangGraph store；语义/情景/程序三类记忆 | 热路径记忆工具加后台抽取与整合 | Mem0 论文跑分 LoCoMo 58.10（2025，gpt-4o-mini，非厂商） | MIT | 1,836 |\n| [A-mem](https://github.com/agiresearch/A-mem) | Zettelkasten 式链接笔记，LLM 生成关键词/标签/上下文 | 新笔记触发建链并演化邻近笔记 | Mem0 论文跑分 LoCoMo 48.38（2025，非厂商） | MIT（研究仓库） | 1,247 |\n\n**怎么读这张表：** 先按存储形态与更新语义选（事实会变→时序图；agent 自有状态→Letta；开箱个性化→Mem0/Hindsight），再用自己的 harness 跑 LongMemEval/LoCoMo/BEAM，别直接信上面的分数。\n'


def build_en():
    c = Counter(x["type"] for x in entries)
    header = f"""<div align="center">

# 🧠 Awesome LLM Memory

### Your agent forgets. This list helps it remember — correctly.

![Awesome LLM Memory social preview](assets/social-preview.svg)

A curated map of **LLM & agent memory**: **{len(entries)} papers, frameworks, benchmarks and datasets**, organized by the memory problem you're solving — representations, writing & forgetting, evaluation — not just dumped in a pile.

[![Stars](https://img.shields.io/github/stars/chenhuiyu/awesome-llm-memory?style=social)](https://github.com/chenhuiyu/awesome-llm-memory/stargazers)
[![Forks](https://img.shields.io/github/forks/chenhuiyu/awesome-llm-memory?style=social)](https://github.com/chenhuiyu/awesome-llm-memory/network/members)
[![License](https://img.shields.io/github/license/chenhuiyu/awesome-llm-memory)](LICENSE)
[![Last commit](https://img.shields.io/github/last-commit/chenhuiyu/awesome-llm-memory)](https://github.com/chenhuiyu/awesome-llm-memory/commits)
[![CI](https://github.com/chenhuiyu/awesome-llm-memory/actions/workflows/auto-update.yml/badge.svg)](https://github.com/chenhuiyu/awesome-llm-memory/actions/workflows/auto-update.yml)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

[Why bookmark this](#why-bookmark-this-list) · [Table of Contents](#table-of-contents) · [Starter Paths](#0-starter-paths-researcher--builder--product) · [中文版](./README.zh-CN.md) · [Contributing](CONTRIBUTING.md)

**Last updated: {date.today().isoformat()}** · **Stats:** {len(entries)} entries · Paper {c.get('Paper', 0)} · Repo {c.get('Repo', 0)} · Benchmark {c.get('Benchmark', 0)} · Dataset {c.get('Dataset', 0)}

</div>

> ⭐ **Star this repo if it saves you a week of paper-hunting.** Stars help other agent builders find it — and they're the signal to keep the daily updates coming.

### Which part of memory failed?

A customer switches from order A to B. The assistant still answers about A. Before choosing a benchmark, inspect three artifacts in order.

| Artifact | Diagnostic question | What to measure |
| --- | --- | --- |
| Stored record | Was B written with the right owner and timestamp? | Correct updates per requested change |
| Retrieved context | Did B appear in the evidence for this turn? | Recall at a fixed context budget |
| Final answer | Did the answer use B when both records were present? | Correct entity selection given sufficient evidence |

Keep the answer model and context budget fixed when comparing retrieval methods. For an application example, see [Support Memory](https://github.com/chenhuiyu/support-memory).

## Why bookmark this list?

- 🗺️ **Organized by problem, not by hype** — summary / vector / graph / hybrid representations, writing, updating and forgetting, each in its own section with the key idea in one line.
- 🏗️ **Real systems, not only papers** — Mem0, Letta (MemGPT), Zep / Graphiti, A-mem, MemOS, Hindsight and more, side by side with the research behind them.
- 🧪 **Evaluation included** — {c.get('Benchmark', 0)} benchmarks and {c.get('Dataset', 0)} datasets (LongMemEval, LOCOMO, BEAM, MemoryAgentBench…) so you can prove memory works instead of only demoing it.
- 🚀 **Starter paths for three audiences** — researcher, builder and product reading routes in [docs/starter-paths.md](docs/starter-paths.md), plus a [taxonomy](docs/taxonomy.md) to place any new paper in minutes.
- 🔄 **Kept fresh automatically** — a daily arXiv + seed-list scan regenerates the entries and opens an update PR, so the list doesn't rot.
- 🌏 **Bilingual** — a full [中文版](./README.zh-CN.md) alongside the English original.

## Table of Contents

- [Why bookmark this list?](#why-bookmark-this-list)
- [Choose a memory problem](#choose-a-memory-problem)
- [0. Starter Paths (Researcher / Builder / Product)](#0-starter-paths-researcher--builder--product)
- [1. Surveys & Taxonomies](#1-surveys--taxonomies) — {len(bucket.get('surveys_taxonomies', []))} entries
- [2. Systems & Frameworks](#2-systems--frameworks-stateful-agents--memory-managers) — {len(bucket.get('systems_frameworks', []))} entries
- [3. Memory Representations — summary/notes](#3-memory-representations--summarynotes) — {len(bucket.get('repr_summary_notes', []))} entries
- [4. Memory Representations — vector / retrieval memory](#4-memory-representations--vector--retrieval-memory) — {len(bucket.get('repr_vector_retrieval', []))} entries
- [5. Memory Representations — graph / knowledge memory](#5-memory-representations--graph--knowledge-memory) — {len(bucket.get('repr_graph_knowledge', []))} entries
- [6. Memory Representations — hybrid / hierarchical](#6-memory-representations--hybrid--hierarchical) — {len(bucket.get('repr_hybrid_hierarchical', []))} entries
- [7. Writing / Updating / Forgetting](#7-writing--updating--forgetting) — {len(bucket.get('write_update_forget', []))} entries
- [8. Benchmarks & Evaluation](#8-benchmarks--evaluation) — {len(bucket.get('benchmarks_evaluation', []))} entries
- [9. Datasets](#9-datasets) — {len(bucket.get('datasets', []))} entries
- [10. Related Awesome Lists](#10-related-awesome-lists) — {len(bucket.get('related_awesome', []))} entries
- [Memory systems compared](#memory-systems-compared-checked-2026-12-31)
- [FAQ](#faq)
- [Contributing](#contributing)
- [Star History](#star-history)

## Choose a memory problem

| Observed failure | Start with | Check on a held-out conversation |
| --- | --- | --- |
| A correction leaves the old fact active | [Updates and forgetting](#7-writing--updating--forgetting) | Ask again after correcting a preference |
| A retrieval hit comes from the wrong session | [Benchmarks](#8-benchmarks--evaluation) | Repeat names across unrelated conversations |
| The system cannot explain where a fact came from | [Datasets](#9-datasets) | Keep the source turn with each gold answer |

For an implementation exercise, follow a repeated ticket through [Support Memory](https://github.com/chenhuiyu/support-memory) and compare the original evidence with the reused answer."""
    footer = """## FAQ
- **How is this different from a RAG list?** RAG retrieves documents; memory decides what to write, update, forget and recall across sessions. Retrieval is one section here, not the whole story.
- **How often is it updated?** Daily — an automated arXiv + seed-list scan regenerates the entries and opens a PR (see the CI badge at the top).
- **Does this list guarantee quality or safety?** No. This is best-effort curation and is continuously improved.
- **How to add entries?** Follow [CONTRIBUTING.md](CONTRIBUTING.md) and open a PR.

## Contributing
See [CONTRIBUTING.md](CONTRIBUTING.md). Missing a paper, framework or benchmark? PRs are welcome — one entry, one line, key idea included. New entries should include `key_idea` (English) and `key_idea_zh` (中文) in `data/entries.yaml`; README files are generated by `scripts/build_readme.py`, so edit the data/template, not the README.

## License
[CC0 1.0 Universal](LICENSE) — public domain dedication. Copy, remix and reuse freely.

## Star History

[![Star History Chart](https://api.star-history.com/svg?repos=chenhuiyu/awesome-llm-memory&type=Date)](https://star-history.com/#chenhuiyu/awesome-llm-memory&Date)"""
    lines = header.split("\n")
    lines.append("")
    lines.append("## 0. Starter Paths (Researcher / Builder / Product)")
    lines.append("- See [docs/starter-paths.md](docs/starter-paths.md)")
    lines.append("")
    lines.append(COMPARISON_EN)

    for idx, (title, key) in enumerate(SECTIONS_EN, start=1):
        lines.append(f"## {idx}. {title}")
        items = bucket.get(key, [])
        if items:
            lines.extend(table_header("en"))
            for e in items:
                lines.append(row(e))
        else:
            lines.append("_No entries yet — know a related awesome list? [Contributions welcome](CONTRIBUTING.md)._")
        lines.append("")

    lines.extend(footer.split("\n"))
    return "\n".join(lines)

def build_zh():
    c = Counter(x["type"] for x in entries)
    lines = []
    lines.append("# awesome-llm-memory")
    lines.append("")
    lines.append('<div align="center">')
    lines.append("")
    lines.append("![Awesome LLM Memory social preview](assets/social-preview.svg)")
    lines.append("")
    lines.append("</div>")
    lines.append("")
    lines.append("> LLM/Agent Memory 资源清单：论文、仓库、评测、数据集。")
    lines.append("")
    lines.append(f"**最后更新：{date.today().isoformat()}**")
    lines.append(f"**统计：** 共 {len(entries)} 条 · Paper {c.get('Paper',0)} · Repo {c.get('Repo',0)} · Benchmark {c.get('Benchmark',0)} · Dataset {c.get('Dataset',0)}")
    lines.append("")
    lines.append("[English](./README.md) | 中文")
    lines.append("\n### 记忆在哪一步出错？\n\n用户从订单 A 切换到 B，助手却还在回答 A。先查三个中间结果，再挑评测基准。\n\n| 检查位置 | 诊断问题 | 适合记录的指标 |\n| --- | --- | --- |\n| 存储记录 | B 是否写入正确的用户和时间范围？ | 请求更新中正确写入的比例 |\n| 检索上下文 | 这一轮的证据里能找到 B 吗？ | 固定上下文预算下的召回率 |\n| 最终回答 | A、B 同时出现时，回答用了哪一单？ | 证据充分时的实体选择准确率 |\n\n对比检索方法时固定回答模型和上下文预算。应用案例见 [Support Memory](https://github.com/chenhuiyu/support-memory)。")
    lines.append("")
    lines.append("## 0. 入门路径（研究 / 工程 / 产品）")
    lines.append("- 见 [docs/starter-paths.md](docs/starter-paths.md)")
    lines.append("")
    lines.append(COMPARISON_ZH)

    for idx, (title, key) in enumerate(SECTIONS_ZH, start=1):
        lines.append(f"## {idx}. {title}")
        items = bucket.get(key, [])
        if items:
            lines.extend(table_header("zh"))
            for e in items:
                lines.append(row(e, "zh"))
        else:
            lines.append("_暂无条目——欢迎[提交 PR](CONTRIBUTING.md)补充。_")
        lines.append("")

    lines.append("## FAQ")
    lines.append("- **这个列表保证质量或安全性吗？** 不保证。这是 best-effort 的持续维护型整理。")
    lines.append("- **如何新增条目？** 在 `data/entries.yaml` 加条目（含英文 `key_idea` 与中文 `key_idea_zh`），README 由 `scripts/build_readme.py` 生成，不要直接改 README。")
    lines.append("")
    lines.append("## 参与贡献")
    lines.append("见 [CONTRIBUTING.md](CONTRIBUTING.md)")
    lines.append("")
    lines.append("## License")
    lines.append("[CC0 1.0 Universal](LICENSE)——公有领域奉献，可自由复制、改编与复用。")
    return "\n".join(lines)


Path("README.md").write_text(build_en())
Path("README.zh-CN.md").write_text(build_zh())
print("README.md and README.zh-CN.md generated")
