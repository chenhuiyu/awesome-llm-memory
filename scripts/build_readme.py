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


def row(e):
    link = e["links"][0]
    return f"| [{e['name']}]({link}) | {e['year']} | {e['type']} | {e['scope']} | {e['key_idea']} |"


def build_en():
    c = Counter(x["type"] for x in entries)
    header = f"""<div align="center">

# 🧠 Awesome LLM Memory

### Your agent forgets. This list helps it remember — correctly.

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
- [10. Related Awesome Lists](#10-related-awesome-lists)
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
See [CONTRIBUTING.md](CONTRIBUTING.md). Missing a paper, framework or benchmark? PRs are welcome — one entry, one line, key idea included.

## Star History

[![Star History Chart](https://api.star-history.com/svg?repos=chenhuiyu/awesome-llm-memory&type=Date)](https://star-history.com/#chenhuiyu/awesome-llm-memory&Date)"""
    lines = header.split("\n")
    lines.append("")
    lines.append("## 0. Starter Paths (Researcher / Builder / Product)")
    lines.append("- See [docs/starter-paths.md](docs/starter-paths.md)")
    lines.append("")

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
    lines.append("> LLM/Agent Memory 资源清单：论文、仓库、评测、数据集。")
    lines.append("")
    lines.append(f"**最后更新：{date.today().isoformat()}**")
    lines.append(f"**统计：** 共 {len(entries)} 条 · Paper {c.get('Paper',0)} · Repo {c.get('Repo',0)} · Benchmark {c.get('Benchmark',0)} · Dataset {c.get('Dataset',0)}")
    lines.append("")
    lines.append("[English](./README.md) | 中文")
    lines.append("")
    lines.append("## 0. 入门路径（研究 / 工程 / 产品）")
    lines.append("- 见 [docs/starter-paths.md](docs/starter-paths.md)")
    lines.append("")

    for idx, (title, key) in enumerate(SECTIONS_ZH, start=1):
        lines.append(f"## {idx}. {title}")
        items = bucket.get(key, [])
        if items:
            lines.extend(table_header("zh"))
            for e in items:
                lines.append(row(e))
        else:
            lines.append("_暂无条目——欢迎[提交 PR](CONTRIBUTING.md)补充。_")
        lines.append("")

    lines.append("## FAQ")
    lines.append("- **这个列表保证质量或安全性吗？** 不保证。这是 best-effort 的持续维护型整理。")
    lines.append("- **如何新增条目？** 按 [CONTRIBUTING.md](CONTRIBUTING.md) 的格式提交 PR。")
    lines.append("")
    lines.append("## 参与贡献")
    lines.append("见 [CONTRIBUTING.md](CONTRIBUTING.md)")
    return "\n".join(lines)


Path("README.md").write_text(build_en())
Path("README.zh-CN.md").write_text(build_zh())
print("README.md and README.zh-CN.md generated")
