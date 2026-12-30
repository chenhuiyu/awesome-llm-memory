<div align="center">

# 🧠 Awesome LLM Memory

### Your agent forgets. This list helps it remember — correctly.

A curated map of **LLM & agent memory**: **96 papers, frameworks, benchmarks and datasets**, organized by the memory problem you're solving — representations, writing & forgetting, evaluation — not just dumped in a pile.

[![Stars](https://img.shields.io/github/stars/chenhuiyu/awesome-llm-memory?style=social)](https://github.com/chenhuiyu/awesome-llm-memory/stargazers)
[![Forks](https://img.shields.io/github/forks/chenhuiyu/awesome-llm-memory?style=social)](https://github.com/chenhuiyu/awesome-llm-memory/network/members)
[![License](https://img.shields.io/github/license/chenhuiyu/awesome-llm-memory)](LICENSE)
[![Last commit](https://img.shields.io/github/last-commit/chenhuiyu/awesome-llm-memory)](https://github.com/chenhuiyu/awesome-llm-memory/commits)
[![CI](https://github.com/chenhuiyu/awesome-llm-memory/actions/workflows/auto-update.yml/badge.svg)](https://github.com/chenhuiyu/awesome-llm-memory/actions/workflows/auto-update.yml)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

[Why bookmark this](#why-bookmark-this-list) · [Table of Contents](#table-of-contents) · [Starter Paths](#0-starter-paths-researcher--builder--product) · [中文版](./README.zh-CN.md) · [Contributing](CONTRIBUTING.md)

**Last updated: 2026-12-30** · **Stats:** 96 entries · Paper 52 · Repo 13 · Benchmark 24 · Dataset 7

</div>

> ⭐ **Star this repo if it saves you a week of paper-hunting.** Stars help other agent builders find it — and they're the signal to keep the daily updates coming.

## Why bookmark this list?

- 🗺️ **Organized by problem, not by hype** — summary / vector / graph / hybrid representations, writing, updating and forgetting, each in its own section with the key idea in one line.
- 🏗️ **Real systems, not only papers** — Mem0, Letta (MemGPT), Zep / Graphiti, A-mem, MemOS, Hindsight and more, side by side with the research behind them.
- 🧪 **Evaluation included** — 24 benchmarks and 7 datasets (LongMemEval, LOCOMO, BEAM, MemoryAgentBench…) so you can prove memory works instead of only demoing it.
- 🚀 **Starter paths for three audiences** — researcher, builder and product reading routes in [docs/starter-paths.md](docs/starter-paths.md), plus a [taxonomy](docs/taxonomy.md) to place any new paper in minutes.
- 🔄 **Kept fresh automatically** — a daily arXiv + seed-list scan regenerates the entries and opens an update PR, so the list doesn't rot.
- 🌏 **Bilingual** — a full [中文版](./README.zh-CN.md) alongside the English original.

## Table of Contents

- [Why bookmark this list?](#why-bookmark-this-list)
- [Choose a memory problem](#choose-a-memory-problem)
- [0. Starter Paths (Researcher / Builder / Product)](#0-starter-paths-researcher--builder--product)
- [1. Surveys & Taxonomies](#1-surveys--taxonomies) — 5 entries
- [2. Systems & Frameworks](#2-systems--frameworks-stateful-agents--memory-managers) — 11 entries
- [3. Memory Representations — summary/notes](#3-memory-representations--summarynotes) — 25 entries
- [4. Memory Representations — vector / retrieval memory](#4-memory-representations--vector--retrieval-memory) — 4 entries
- [5. Memory Representations — graph / knowledge memory](#5-memory-representations--graph--knowledge-memory) — 3 entries
- [6. Memory Representations — hybrid / hierarchical](#6-memory-representations--hybrid--hierarchical) — 7 entries
- [7. Writing / Updating / Forgetting](#7-writing--updating--forgetting) — 8 entries
- [8. Benchmarks & Evaluation](#8-benchmarks--evaluation) — 26 entries
- [9. Datasets](#9-datasets) — 7 entries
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

For an implementation exercise, follow a repeated ticket through [Support Memory](https://github.com/chenhuiyu/support-memory) and compare the original evidence with the reused answer.

## 0. Starter Paths (Researcher / Builder / Product)
- See [docs/starter-paths.md](docs/starter-paths.md)

## 1. Surveys & Taxonomies
| Name | Year | Type | Memory Scope | Key Idea |
|---|---:|---|---|---|
| [Memory in the Age of AI Agents](https://arxiv.org/abs/2512.13564) | 2025 | Paper | long | Classifies agent memory by representation, function, and dynamics, distinguishing it from RAG and context engineering. |
| [From Storage to Experience](https://aclanthology.org/2026.findings-acl.2069/) | 2026 | Paper | long | Organizes agent memory evolution into storage, reflection, and abstraction of experience. |
| [Graph-based Agent Memory: Taxonomy, Techniques, and Applications](https://arxiv.org/pdf/2602.05665) | 2026 | Paper | long | Systematically reviews memory methods, organizes design dimensions, and highlights open research gaps. |
| [Learning to Remember](https://arxiv.org/abs/2610.35089) | 2026 | Paper | long | Surveys nonparametric and parametric memory plus agent evolution across the memory lifecycle. |
| [Memory for Autonomous LLM Agents](https://arxiv.org/abs/2603.07670) | 2026 | Paper | long | Reviews agent memory mechanisms, evaluation, and engineering trade-offs across the write, manage, and read lifecycle. |

## 2. Systems & Frameworks (stateful agents / memory managers)
| Name | Year | Type | Memory Scope | Key Idea |
|---|---:|---|---|---|
| [MemoryLLM repo](https://github.com/wangyu-ustc/MemoryLLM) | 2024 | Repo | long | Explicit memory tokens with retrieval-augmented updates. |
| [A-mem](https://github.com/agiresearch/A-mem) | 2025 | Repo | long | Agentic memory pipeline for write/retrieve decisions. |
| [EverOS (formerly EverMemOS)](https://github.com/EverMind-AI/EverOS) | Unknown | Repo | long | Provides a portable local-first memory layer shared across agents and applications. |
| [Haystack](https://github.com/deepset-ai/haystack) | Unknown | Repo | short | Seed-curated memory resource for LLM/agent memory workflows. |
| [Hindsight](https://github.com/hindsightai/hindsight) | Unknown | Repo | long | Implements structured agent memory with retention, retrieval, and reflection. |
| [LangGraph](https://github.com/langchain-ai/langgraph) | Unknown | Repo | long | Seed-curated memory resource for LLM/agent memory workflows. |
| [Letta (formerly MemGPT)](https://github.com/letta-ai/letta) | Unknown | Repo | long | Virtual context paging for persistent agent memory. |
| [LlamaIndex](https://github.com/run-llama/llama_index) | Unknown | Repo | short | Seed-curated memory resource for LLM/agent memory workflows. |
| [Mem0](https://github.com/mem0ai/mem0) | Unknown | Repo | user | Memory layer for extracting, storing, and retrieving user and agent memories. |
| [MemOS repo](https://github.com/MemTensor/MemOS) | Unknown | Repo | long | Implements persistent memory, hybrid retrieval, and reuse of task skills. |
| [Zep](https://github.com/getzep/zep) | Unknown | Repo | long | Persistent agent memory service backed by a temporal knowledge graph. |

## 3. Memory Representations — summary/notes
| Name | Year | Type | Memory Scope | Key Idea |
|---|---:|---|---|---|
| [Recurrent Memory Transformer](https://arxiv.org/abs/2207.06881) | 2022 | Paper | long | Maintains recurrent memory states across segments to scale sequence modeling beyond fixed windows. |
| [WebShop](https://arxiv.org/pdf/2207.01206) | 2022 | Paper | short | Investigates memory-aware modeling to improve long-context reasoning, persistence, and adaptation. |
| [Generative Agents](https://arxiv.org/abs/2304.03442) | 2023 | Paper | long | Combines observation, reflection, and planning to simulate believable long-term agent behavior. |
| [LongMem](https://arxiv.org/abs/2306.07174) | 2023 | Paper | long | Enhances transformers with long-term memory modules for better extrapolation to lengthy contexts. |
| [Voyager](https://arxiv.org/abs/2305.16291) | 2023 | Paper | short | Builds a lifelong skill library in Minecraft using iterative prompting, memory, and automatic curriculum. |
| [WebArena](https://arxiv.org/pdf/2307.13854) | 2023 | Paper | short | Investigates memory-aware modeling to improve long-context reasoning, persistence, and adaptation. |
| [DialSim](https://arxiv.org/pdf/2406.13144) | 2024 | Paper | short | Investigates memory-aware modeling to improve long-context reasoning, persistence, and adaptation. |
| [HOMER](https://arxiv.org/pdf/2404.10308) | 2024 | Paper | short | Investigates memory-aware modeling to improve long-context reasoning, persistence, and adaptation. |
| [LaMP](https://aclanthology.org/2024.acl-long.399.pdf) | 2024 | Paper | short | Investigates memory-aware modeling to improve long-context reasoning, persistence, and adaptation. |
| [MemoryLLM](https://arxiv.org/abs/2402.04624) | 2024 | Paper | long | Uses dedicated memory tokens and retrieval to maintain long-horizon information across interactions. |
| [MT-Mind2Web](https://arxiv.org/pdf/2402.15057) | 2024 | Paper | short | Investigates memory-aware modeling to improve long-context reasoning, persistence, and adaptation. |
| [SCBENCH](https://arxiv.org/abs/2412.10319) | 2024 | Paper | short | Defines evaluation settings and metrics for long-horizon memory, retrieval quality, and consistency. |
| [StreamBench](https://arxiv.org/pdf/2406.08747) | 2024 | Paper | short | Defines evaluation settings and metrics for long-horizon memory, retrieval quality, and consistency. |
| [IMPLEXCONV](https://aclanthology.org/2025.emnlp-main.580.pdf) | 2025 | Paper | short | Investigates memory-aware modeling to improve long-context reasoning, persistence, and adaptation. |
| [LOCCO](https://aclanthology.org/2025.findings-acl.1014.pdf) | 2025 | Paper | short | Investigates memory-aware modeling to improve long-context reasoning, persistence, and adaptation. |
| [Minerva](https://arxiv.org/pdf/2502.03358) | 2025 | Paper | short | Investigates memory-aware modeling to improve long-context reasoning, persistence, and adaptation. |
| [MM-Needle](https://aclanthology.org/2025.naacl-long.166.pdf) | 2025 | Paper | short | Investigates memory-aware modeling to improve long-context reasoning, persistence, and adaptation. |
| [PersonaFeedback](https://arxiv.org/pdf/2506.12915) | 2025 | Paper | short | Investigates memory-aware modeling to improve long-context reasoning, persistence, and adaptation. |
| [PERSONAMEM](https://arxiv.org/pdf/2504.14225) | 2025 | Paper | long | Investigates memory-aware modeling to improve long-context reasoning, persistence, and adaptation. |
| [PERSONAMEM-v2](https://www.arxiv.org/pdf/2512.06688) | 2025 | Paper | long | Investigates memory-aware modeling to improve long-context reasoning, persistence, and adaptation. |
| [StoryBench](https://arxiv.org/pdf/2506.13356) | 2025 | Paper | short | Defines evaluation settings and metrics for long-horizon memory, retrieval quality, and consistency. |
| [WebChoreArena](https://arxiv.org/pdf/2506.01952) | 2025 | Paper | short | Investigates memory-aware modeling to improve long-context reasoning, persistence, and adaptation. |
| [CloneMem](https://arxiv.org/pdf/2601.07023) | 2026 | Paper | long | Investigates memory-aware modeling to improve long-context reasoning, persistence, and adaptation. |
| [Mem-Gallery](https://arxiv.org/pdf/2601.03515) | 2026 | Paper | long | Investigates memory-aware modeling to improve long-context reasoning, persistence, and adaptation. |
| [RealMem](https://arxiv.org/pdf/2601.06966) | 2026 | Paper | long | Investigates memory-aware modeling to improve long-context reasoning, persistence, and adaptation. |

## 4. Memory Representations — vector / retrieval memory
| Name | Year | Type | Memory Scope | Key Idea |
|---|---:|---|---|---|
| [RAGAs](https://arxiv.org/abs/2309.15217) | 2023 | Paper | short | Provides reference-free metrics to evaluate retrieval-augmented generation pipelines end-to-end. |
| [SELF-RAG](https://arxiv.org/abs/2310.11511) | 2023 | Paper | short | Trains models to self-retrieve and self-critique, improving controllability and factual grounding in generation. |
| [Knowing What is Missing: Efficient Conversational Memory via Explicit Evidence-Gap Tracking](https://arxiv.org/abs/2512.20237) | 2025 | Paper | long | Tracks evidence and unresolved gaps to route retrieval, reflection, and answering within compact conversational memory state. |
| [Mem0 paper](https://arxiv.org/abs/2504.19413) | 2025 | Paper | user | Extracts and consolidates salient conversational memories with retrieval and an optional graph representation. |

## 5. Memory Representations — graph / knowledge memory
| Name | Year | Type | Memory Scope | Key Idea |
|---|---:|---|---|---|
| [A-MEM: Agentic Memory for LLM Agents](https://arxiv.org/abs/2502.12110) | 2025 | Paper | long | Builds interconnected memory notes with contextual attributes and evolving links. |
| [Zep: A Temporal Knowledge Graph Architecture for Agent Memory](https://arxiv.org/abs/2501.13956) | 2025 | Paper | long | Integrates conversation and business data into a temporal graph that preserves evolving relationships. |
| [Graphiti](https://github.com/getzep/graphiti) | Unknown | Repo | long | Builds continuously updated temporal knowledge graphs for agent memory. |

## 6. Memory Representations — hybrid / hierarchical
| Name | Year | Type | Memory Scope | Key Idea |
|---|---:|---|---|---|
| [MemGPT](https://arxiv.org/abs/2310.08560) | 2023 | Paper | long | Introduces virtual memory-style paging to extend LLM context with persistent long-term memory. |
| [Hindsight paper](https://arxiv.org/abs/2512.12818) | 2025 | Paper | long | Separates facts, experiences, entity summaries, and beliefs through retain, recall, and reflect operations. |
| [MemOS](https://arxiv.org/abs/2507.03724) | 2025 | Paper | long | Introduces an operating-system abstraction for managing multiple memory representations and their lifecycles. |
| [Agent Zero Memory: Provenance-Aware Long-Term Memory for LLM Agents](https://arxiv.org/abs/2608.29606) | 2026 | Paper | long | Combines episodic timelines, entity graphs, and citation-grounded hierarchical documents with routed retrieval. |
| [EverMemOS](https://arxiv.org/abs/2601.02163) | 2026 | Paper | long | Converts dialogue streams into episodic memory cells and organizes them for long-horizon reasoning. |
| [Long-Term Agent Memory through Complementary Curation and Consolidation](https://arxiv.org/abs/2610.39790) | 2026 | Paper | long | Combines episodic and relational memory with consolidation for long-horizon dialogue. |
| [MMMem](https://arxiv.org/abs/2611.30287) | 2026 | Paper | long | Consolidates source-linked text, image, and document evidence into reusable task-specific multimodal experience. |

## 7. Writing / Updating / Forgetting
| Name | Year | Type | Memory Scope | Key Idea |
|---|---:|---|---|---|
| [Reflexion](https://arxiv.org/abs/2303.11366) | 2023 | Paper | short | Improves agents via verbal self-reflection that updates future decision-making without weight updates. |
| [RET-LLM: read-write memory](https://arxiv.org/abs/2305.14322) | 2023 | Paper | long | Adds explicit read-write external memory to improve long-context reasoning and factual consistency. |
| [Memory-R1](https://arxiv.org/abs/2508.19828) | 2025 | Paper | long | Uses reinforcement learning to train agents to manage and exploit external memories. |
| [AgeMem](https://arxiv.org/abs/2601.01885) | 2026 | Paper | long | Learns unified short-term and long-term memory management through explicit tool actions. |
| [MEMOIR](https://arxiv.org/abs/2611.07631) | 2026 | Paper | long | Screens memory merges for evidence preservation and revises retrieval priorities using answer attribution. |
| [Memory as a Controlled Process: Learned Adaptive Memory Management for LLM Agents](https://arxiv.org/abs/2607.13591) | 2026 | Paper | long | Learns backend-agnostic memory retrieval and consolidation policies online using contextual bandits and task feedback. |
| [MemRefine](https://arxiv.org/abs/2606.13177) | 2026 | Paper | long | Uses an LLM judge to merge, delete, or preserve memories under a fixed storage budget. |
| [The Epistemics of Agent Memory](https://arxiv.org/abs/2609.33013) | 2026 | Paper | long | Studies consolidation decisions and evaluates when experience should be abstracted under token constraints. |

## 8. Benchmarks & Evaluation
| Name | Year | Type | Memory Scope | Key Idea |
|---|---:|---|---|---|
| [BEIR](https://arxiv.org/abs/2104.08663) | 2021 | Benchmark | short | Seed-curated memory resource for LLM/agent memory workflows. |
| [MTEB](https://arxiv.org/abs/2210.07316) | 2022 | Benchmark | short | Seed-curated memory resource for LLM/agent memory workflows. |
| [LongBench](https://arxiv.org/abs/2308.14508) | 2023 | Benchmark | long | Defines evaluation settings and metrics for long-horizon memory, retrieval quality, and consistency. |
| [BABILong](https://arxiv.org/pdf/2406.10149) | 2024 | Benchmark | long | Presents mechanisms for persistent agent memory across tasks, sessions, or long-horizon workflows. |
| [L-CiteEval](https://arxiv.org/pdf/2410.02115) | 2024 | Benchmark | short | Seed-curated memory resource for LLM/agent memory workflows. |
| [LOCOMO](https://aclanthology.org/2024.acl-long.747.pdf) | 2024 | Benchmark | short | Seed-curated memory resource for LLM/agent memory workflows. |
| [LongBench V2](https://arxiv.org/pdf/2412.15204) | 2024 | Benchmark | long | Defines evaluation settings and metrics for long-horizon memory, retrieval quality, and consistency. |
| [LongMemEval](https://arxiv.org/pdf/2410.10813) | 2024 | Benchmark | long | Seed-curated memory resource for LLM/agent memory workflows. |
| [MADial-Bench](https://arxiv.org/abs/2409.15240) | 2024 | Benchmark | short | Defines evaluation settings and metrics for long-horizon memory, retrieval quality, and consistency. |
| [RULER](https://arxiv.org/pdf/2404.06654) | 2024 | Benchmark | short | Investigates memory-aware modeling to improve long-context reasoning, persistence, and adaptation. |
| [BEAM (Beyond a Million Tokens)](https://arxiv.org/abs/2510.27246) | 2025 | Benchmark | long | Tests conversational memory across dialogues reaching millions of tokens and multiple memory abilities. |
| [HaluMem](https://arxiv.org/pdf/2511.03506) | 2025 | Benchmark | long | Investigates memory-aware modeling to improve long-context reasoning, persistence, and adaptation. |
| [LifelongAgentBench](https://arxiv.org/pdf/2505.11942) | 2025 | Benchmark | long | Defines evaluation settings and metrics for long-horizon memory, retrieval quality, and consistency. |
| [LongGenBench](https://arxiv.org/pdf/2409.02076) | 2025 | Benchmark | long | Evaluates long-form generation under explicit constraints at 16K and 32K output lengths. |
| [MemBench](https://aclanthology.org/2025.findings-acl.989.pdf) | 2025 | Benchmark | long | Defines evaluation settings and metrics for long-horizon memory, retrieval quality, and consistency. |
| [MemoryAgentBench](https://arxiv.org/pdf/2507.05257) | 2025 | Benchmark | long | Defines evaluation settings and metrics for long-horizon memory, retrieval quality, and consistency. |
| [MemoryBench](https://arxiv.org/pdf/2510.17281) | 2025 | Benchmark | long | Defines evaluation settings and metrics for long-horizon memory, retrieval quality, and consistency. |
| [MiniLongBench](https://aclanthology.org/2025.acl-long.560.pdf) | 2025 | Benchmark | long | Defines evaluation settings and metrics for long-horizon memory, retrieval quality, and consistency. |
| [PersonaBench](https://aclanthology.org/2025.findings-acl.49.pdf) | 2025 | Benchmark | short | Defines evaluation settings and metrics for long-horizon memory, retrieval quality, and consistency. |
| [PREFEVAL](https://arxiv.org/pdf/2502.09597) | 2025 | Benchmark | short | Seed-curated memory resource for LLM/agent memory workflows. |
| [Agent Memory Leaderboard (AML)](https://github.com/AML-memory/agent-memory-leaderboard) | 2026 | Benchmark | long | Provides a shared evaluation platform with textual, coding, and multimodal agent memory tracks. |
| [Harness the Memory: A Holistic Evaluation of Memory Substrates in Memory Agents](https://arxiv.org/abs/2608.15008) | 2026 | Paper | long | Compares memory substrates across agent tasks, revealing retrieval, scalability, and efficiency trade-offs. |
| [KnowMe-Bench](https://arxiv.org/abs/2601.04745) | 2026 | Benchmark | short | Defines evaluation settings and metrics for long-horizon memory, retrieval quality, and consistency. |
| [LongMemEval-V2](https://arxiv.org/abs/2605.12493) | 2026 | Benchmark | long | Evaluates whether agents can accumulate practical experience in customized environments over long trajectories. |
| [Remembering Is Not Being Right: Long-Horizon Agents Hold State but Do Not Check It](https://arxiv.org/abs/2612.11030) | 2026 | Benchmark | long | Uses controlled vendor onboarding tasks to isolate state preservation failures from failures to verify stored state. |
| [MemEval](https://github.com/ProsusAI/MemEval) | Unknown | Repo | long | Provides a common harness for evaluating memory systems on LoCoMo and LongMemEval. |

## 9. Datasets
| Name | Year | Type | Memory Scope | Key Idea |
|---|---:|---|---|---|
| [HotpotQA](https://aclanthology.org/D18-1259.pdf) | 2018 | Dataset | short | Seed-curated memory resource for LLM/agent memory workflows. |
| [MuSiQue](https://arxiv.org/abs/2108.00573) | 2021 | Dataset | short | Seed-curated memory resource for LLM/agent memory workflows. |
| [QuALITY](https://arxiv.org/abs/2112.08608) | 2021 | Dataset | short | Seed-curated memory resource for LLM/agent memory workflows. |
| [MemDaily (MemSim)](https://arxiv.org/pdf/2409.20163) | 2024 | Dataset | user | Synthetic daily-life interactions and question-answer pairs generated by a Bayesian simulator for personal assistant memory. |
| [PerLTQA](https://aclanthology.org/2024.sighan-1.18.pdf) | 2024 | Dataset | short | Seed-curated memory resource for LLM/agent memory workflows. |
| [Natural Questions](https://ai.google.com/research/NaturalQuestions) | Unknown | Dataset | short | Seed-curated memory resource for LLM/agent memory workflows. |
| [TriviaQA](http://nlp.cs.washington.edu/triviaqa/) | Unknown | Dataset | short | Seed-curated memory resource for LLM/agent memory workflows. |

## 10. Related Awesome Lists
_No entries yet — know a related awesome list? [Contributions welcome](CONTRIBUTING.md)._

## FAQ
- **How is this different from a RAG list?** RAG retrieves documents; memory decides what to write, update, forget and recall across sessions. Retrieval is one section here, not the whole story.
- **How often is it updated?** Daily — an automated arXiv + seed-list scan regenerates the entries and opens a PR (see the CI badge at the top).
- **Does this list guarantee quality or safety?** No. This is best-effort curation and is continuously improved.
- **How to add entries?** Follow [CONTRIBUTING.md](CONTRIBUTING.md) and open a PR.

## Contributing
See [CONTRIBUTING.md](CONTRIBUTING.md). Missing a paper, framework or benchmark? PRs are welcome — one entry, one line, key idea included.

## Star History

[![Star History Chart](https://api.star-history.com/svg?repos=chenhuiyu/awesome-llm-memory&type=Date)](https://star-history.com/#chenhuiyu/awesome-llm-memory&Date)