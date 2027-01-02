<div align="center">

# 🧠 Awesome LLM Memory

### Your agent forgets. This list helps it remember — correctly.

![Awesome LLM Memory social preview](assets/social-preview.svg)

A curated map of **LLM & agent memory**: **240 papers, frameworks, benchmarks and datasets**, organized by the memory problem you're solving — representations, writing & forgetting, evaluation — not just dumped in a pile.

[![Stars](https://img.shields.io/github/stars/chenhuiyu/awesome-llm-memory?style=social)](https://github.com/chenhuiyu/awesome-llm-memory/stargazers)
[![Forks](https://img.shields.io/github/forks/chenhuiyu/awesome-llm-memory?style=social)](https://github.com/chenhuiyu/awesome-llm-memory/network/members)
[![License](https://img.shields.io/github/license/chenhuiyu/awesome-llm-memory)](LICENSE)
[![Last commit](https://img.shields.io/github/last-commit/chenhuiyu/awesome-llm-memory)](https://github.com/chenhuiyu/awesome-llm-memory/commits)
[![CI](https://github.com/chenhuiyu/awesome-llm-memory/actions/workflows/auto-update.yml/badge.svg)](https://github.com/chenhuiyu/awesome-llm-memory/actions/workflows/auto-update.yml)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

[Why bookmark this](#why-bookmark-this-list) · [Table of Contents](#table-of-contents) · [Starter Paths](#0-starter-paths-researcher--builder--product) · [中文版](./README.zh-CN.md) · [Contributing](CONTRIBUTING.md)

**Last updated: 2027-01-02** · **Stats:** 240 entries · Paper 153 · Repo 38 · Benchmark 32 · Dataset 17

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
- 🧪 **Evaluation included** — 32 benchmarks and 17 datasets (LongMemEval, LOCOMO, BEAM, MemoryAgentBench…) so you can prove memory works instead of only demoing it.
- 🚀 **Starter paths for three audiences** — researcher, builder and product reading routes in [docs/starter-paths.md](docs/starter-paths.md), plus a [taxonomy](docs/taxonomy.md) to place any new paper in minutes.
- 🔄 **Kept fresh automatically** — a daily arXiv + seed-list scan regenerates the entries and opens an update PR, so the list doesn't rot.
- 🌏 **Bilingual** — a full [中文版](./README.zh-CN.md) alongside the English original.

## Table of Contents

- [Why bookmark this list?](#why-bookmark-this-list)
- [Choose a memory problem](#choose-a-memory-problem)
- [0. Starter Paths (Researcher / Builder / Product)](#0-starter-paths-researcher--builder--product)
- [1. Surveys & Taxonomies](#1-surveys--taxonomies) — 12 entries
- [2. Systems & Frameworks](#2-systems--frameworks-stateful-agents--memory-managers) — 20 entries
- [3. Memory Representations — summary/notes](#3-memory-representations--summarynotes) — 53 entries
- [4. Memory Representations — vector / retrieval memory](#4-memory-representations--vector--retrieval-memory) — 24 entries
- [5. Memory Representations — graph / knowledge memory](#5-memory-representations--graph--knowledge-memory) — 11 entries
- [6. Memory Representations — hybrid / hierarchical](#6-memory-representations--hybrid--hierarchical) — 26 entries
- [7. Writing / Updating / Forgetting](#7-writing--updating--forgetting) — 32 entries
- [8. Benchmarks & Evaluation](#8-benchmarks--evaluation) — 39 entries
- [9. Datasets](#9-datasets) — 17 entries
- [10. Related Awesome Lists](#10-related-awesome-lists) — 6 entries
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

For an implementation exercise, follow a repeated ticket through [Support Memory](https://github.com/chenhuiyu/support-memory) and compare the original evidence with the reused answer.

## 0. Starter Paths (Researcher / Builder / Product)
- See [docs/starter-paths.md](docs/starter-paths.md)

## Memory systems compared (checked 2026-12-31)

> Stars and licenses were read from each project's GitHub repo / LICENSE file on 2026-12-31. Benchmark scores are **vendor self-reported** unless noted, with different answer/judge models and harnesses — treat cross-vendor gaps as marketing-grade, not a controlled ranking (see the Mem0 ↔ Zep LoCoMo dispute). Sources: project READMEs/papers and the 2026-12-29 comparison at aiagentmemory.org.

| System | Storage | Update / forgetting | Published benchmark (self-reported) | License | GitHub stars (2026-12-31) |
|---|---|---|---|---|---:|
| [Mem0](https://github.com/mem0ai/mem0) | Vector store (+ graph/KV on platform), user/session/agent scopes | LLM extraction with ADD/UPDATE/DELETE/NOOP reconciliation; delete API, no automatic decay by default | LoCoMo 92.5, LongMemEval 94.4, BEAM-1M 64.1 (Mem0 README/research page) | Apache-2.0 | 71,173 |
| [Letta](https://github.com/letta-ai/letta) (ex-MemGPT) | Tiered: core (in-context blocks) / recall (message history) / archival (vector search), Postgres or SQLite | Agent self-edits memory via tools; context compaction/summarization; archival is append-and-search | LoCoMo 74.0 with a plain filesystem agent, gpt-4o-mini (Letta blog, 2025) | Apache-2.0 | 25,876 |
| [Zep / Graphiti](https://github.com/getzep/graphiti) | Temporal knowledge graph (Neo4j/FalkorDB/Neptune), episodes + entities + facts | Bi-temporal edges: new facts invalidate old ones instead of deleting; validity windows kept | DMR 94.8% (Zep paper); LongMemEval 90.2, LoCoMo 94.7 (Zep research page, gpt-5.4 judge) | Graphiti Apache-2.0; Zep hosted is commercial (Community Edition deprecated) | Graphiti 34,058; Zep examples repo 5,063 |
| [Hindsight](https://github.com/hindsightai/hindsight) | PostgreSQL + pgvector, four networks (world facts / experiences / opinions / observations) in isolated banks | retain/recall/reflect; background consolidation rebuilds observations and mental models | LongMemEval-S 94.6, LoCoMo 92.0, BEAM-1M 73.9 (vendor); paper: LongMemEval 91.4, LoCoMo 89.61 | MIT (full server) | 77,222 |
| [MemOS](https://github.com/MemTensor/MemOS) | Hybrid memory OS: plaintext / activation / parametric memory in MemCubes, hybrid retrieval | Memory scheduling, merging and cross-task skill reuse; self-evolving updates | LoCoMo 88.83, LongMemEval 89.20 (MemOS README, read 2026-11-02) | Apache-2.0 | 12,733 |
| [Cognee](https://github.com/topoteretes/cognee) | Knowledge graph + vector store, ECL (extract-cognify-load) pipeline | Re-cognify on new data; graph pruning/memify operations | LoCoMo 83.48, LongMemEval 51.80 in MemOS-run OmniMemEval comparison (competitor-run, not vendor) | Apache-2.0 | 34,312 |
| [Supermemory](https://github.com/supermemoryai/supermemory) | Memory/context engine, user profiles + document search, local-first option | Profile extraction and updating from conversations and documents | LongMemEval 85.2 with Gemini-3 Pro (vendor report) | MIT (repo) | 32,380 |
| [Honcho](https://github.com/plastic-labs/honcho) | Peer representations (people/groups) with async background reasoning | Continuous inference updates representations; dialectic Q&A over the model of a peer | LongMemEval-S 90.4 (vendor evals) | AGPL-3.0 | 8,646 |
| [LangMem](https://github.com/langchain-ai/langmem) | LangGraph store; semantic / episodic / procedural memory types | Hot-path memory tools plus background extraction and consolidation | LoCoMo 58.10 when run by the Mem0 paper (2025, gpt-4o-mini; not vendor-run) | MIT | 1,836 |
| [A-mem](https://github.com/agiresearch/A-mem) | Zettelkasten-style linked notes with LLM-generated keywords/tags/context | New notes trigger link creation and evolution of neighbouring notes | LoCoMo 48.38 when run by the Mem0 paper (2025; not vendor-run) | MIT (research repo) | 1,247 |

**How to read this table:** pick by storage shape and update semantics first (facts that change → temporal graph; agent-owned state → Letta; drop-in personalization → Mem0/Hindsight), then run LongMemEval/LoCoMo/BEAM on your own harness before believing any score above.

## 1. Surveys & Taxonomies
| Name | Year | Type | Memory Scope | Key Idea |
|---|---:|---|---|---|
| [A Survey on LLM based Autonomous Agents](https://arxiv.org/abs/2308.11432) | 2023 | Paper | long | Construction/application/evaluation survey; useful for seeing where memory sits in the stack. |
| [CoALA: Cognitive Architectures for Language Agents](https://arxiv.org/abs/2309.02427) | 2023 | Paper | long | The CoALA frame: working/episodic/semantic/procedural memory plus action space — the taxonomy most agent-memory work still borrows. |
| [Retrieval-Augmented Generation for LLMs: A Survey](https://arxiv.org/abs/2312.10997) | 2023 | Paper | long | Naive/advanced/modular RAG survey — read it to know what memory adds beyond retrieval. |
| [The Rise and Potential of LLM Based Agents: A Survey](https://arxiv.org/abs/2309.07864) | 2023 | Paper | long | Broad agent survey where memory is one module among profiling, planning and action. |
| [A Survey on the Memory Mechanism of LLM based Agents](https://arxiv.org/abs/2404.13501) | 2024 | Paper | long | Early survey splitting memory sources, forms and operations; good first map before diving into systems. |
| [Continual Learning of Large Language Models: A Comprehensive Survey](https://arxiv.org/abs/2404.16789) | 2024 | Paper | long | Continual-learning survey: updating weights without catastrophic forgetting, the parametric twin of external memory. |
| [Memory in the Age of AI Agents](https://arxiv.org/abs/2512.13564) | 2025 | Paper | long | Classifies agent memory by representation, function, and dynamics, distinguishing it from RAG and context engineering. |
| [From Storage to Experience](https://aclanthology.org/2026.findings-acl.2069/) | 2026 | Paper | long | Organizes agent memory evolution into storage, reflection, and abstraction of experience. |
| [Graph-based Agent Memory: Taxonomy, Techniques, and Applications](https://arxiv.org/pdf/2602.05665) | 2026 | Paper | long | Systematically reviews memory methods, organizes design dimensions, and highlights open research gaps. |
| [Learning to Remember](https://arxiv.org/abs/2610.35089) | 2026 | Paper | long | Surveys nonparametric and parametric memory plus agent evolution across the memory lifecycle. |
| [Memory for Autonomous LLM Agents](https://arxiv.org/abs/2603.07670) | 2026 | Paper | long | Reviews agent memory mechanisms, evaluation, and engineering trade-offs across the write, manage, and read lifecycle. |
| [When Does Prediction Help Planning? A Survey of World Models for Language Agents](http://arxiv.org/abs/2612.51000v1) | 2026 | Paper | long | Recent arXiv memory-related paper; note to be curated by maintainers. |

## 2. Systems & Frameworks (stateful agents / memory managers)
| Name | Year | Type | Memory Scope | Key Idea |
|---|---:|---|---|---|
| [Khoj](https://github.com/khoj-ai/khoj) | 2024 | Repo | user | Private AI second brain over your docs and the web; personal-memory product, self-hostable. |
| [MemoryLLM repo](https://github.com/wangyu-ustc/MemoryLLM) | 2024 | Repo | long | Explicit memory tokens with retrieval-augmented updates. |
| [A-mem](https://github.com/agiresearch/A-mem) | 2025 | Repo | long | Agentic memory pipeline for write/retrieve decisions. |
| [Cognee](https://github.com/topoteretes/cognee) | 2025 | Repo | long | Graph+vector memory platform with an ECL (extract-cognify-load) pipeline turning data into a knowledge graph. |
| [Honcho](https://github.com/plastic-labs/honcho) | 2025 | Repo | user | Reasoning-first memory that models peers (people/groups) over time with async background inference. |
| [LangMem](https://github.com/langchain-ai/langmem) | 2025 | Repo | long | LangChain's memory SDK: hot-path tools plus background extraction/consolidation for LangGraph agents. |
| [Memobase](https://github.com/memodb-io/memobase) | 2025 | Repo | user | User-profile-based long-term memory for chatbots: profile slots updated from conversation. |
| [Memori](https://github.com/MemoriLabs/Memori) | 2025 | Repo | long | Agent-native, LLM-agnostic memory infra extracting structured entity/event/fact records from execution traces. |
| [OpenMemory (Mem0 MCP)](https://github.com/mem0ai/mem0-mcp) | 2025 | Repo | user | MCP server exposing Mem0 memory to any MCP client — memory as a shared tool, not per-app silo. |
| [Supermemory](https://github.com/supermemoryai/supermemory) | 2025 | Repo | user | Fast memory/context engine and app, runnable locally; profiles plus document search in one API. |
| [Retrieve, Expand, Decide: A Modular Design Framework for Long-Term Memory Access](http://arxiv.org/abs/2612.51061v1) | 2026 | Paper | long | Recent arXiv memory-related paper; note to be curated by maintainers. |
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
| [ChatDB](https://arxiv.org/abs/2306.03901) | 2023 | Paper | long | Symbolic SQL memory: chat history manipulated as database tables with chain-of-memory ops. |
| [CRITIC](https://arxiv.org/abs/2305.11738) | 2023 | Paper | short | Tool-interactive critiquing: verify and revise outputs against external evidence. |
| [ExpeL: LLM Agents Are Experiential Learners](https://arxiv.org/abs/2308.10144) | 2023 | Paper | long | Extracts reusable insights from past trajectories into an experience pool for future tasks. |
| [Generative Agents](https://arxiv.org/abs/2304.03442) | 2023 | Paper | long | Combines observation, reflection, and planning to simulate believable long-term agent behavior. |
| [Generative Agents (repo)](https://github.com/joonspk-research/generative_agents) | 2023 | Repo | long | Smallville code: memory stream, reflection and planning for believable simulated people. |
| [LongMem](https://arxiv.org/abs/2306.07174) | 2023 | Paper | long | Enhances transformers with long-term memory modules for better extrapolation to lengthy contexts. |
| [MemoChat](https://arxiv.org/abs/2308.08239) | 2023 | Paper | long | Memo as explicit long-term memory: model writes, updates and reads memos across sessions. |
| [MemoryBank](https://arxiv.org/abs/2305.10250) | 2023 | Paper | long | Ebbinghaus-inspired memory bank with forgetting curves and persona summaries for long-term companions. |
| [MemWalker](https://arxiv.org/abs/2310.05029) | 2023 | Paper | long | Tree of summaries over long text, agent walks the tree to find the right granularity. |
| [Recursively Summarizing Enables Long-Term Dialogue Memory](https://arxiv.org/abs/2308.15022) | 2023 | Paper | long | Recursive summarization of dialogue history; simple baseline every fancier memory should beat. |
| [Retroformer](https://arxiv.org/abs/2308.02151) | 2023 | Paper | long | Retrospective reflection over failed trajectories, stored as verbal gradients for retry. |
| [Self-Refine](https://arxiv.org/abs/2303.17651) | 2023 | Paper | short | Iterative self-feedback refinement; short-term working memory of own drafts and critiques. |
| [Voyager](https://arxiv.org/abs/2305.16291) | 2023 | Paper | short | Builds a lifelong skill library in Minecraft using iterative prompting, memory, and automatic curriculum. |
| [WebArena](https://arxiv.org/pdf/2307.13854) | 2023 | Paper | short | Investigates memory-aware modeling to improve long-context reasoning, persistence, and adaptation. |
| [DialSim](https://arxiv.org/pdf/2406.13144) | 2024 | Paper | short | Investigates memory-aware modeling to improve long-context reasoning, persistence, and adaptation. |
| [EM-LLM: Human-inspired Episodic Memory](https://arxiv.org/abs/2407.09450) | 2024 | Paper | long | Segments context into episodic events by surprise/topic shift, retrieves like hippocampal recall. |
| [HOMER](https://arxiv.org/pdf/2404.10308) | 2024 | Paper | short | Investigates memory-aware modeling to improve long-context reasoning, persistence, and adaptation. |
| [LaMP](https://aclanthology.org/2024.acl-long.399.pdf) | 2024 | Paper | short | Investigates memory-aware modeling to improve long-context reasoning, persistence, and adaptation. |
| [Larimar](https://arxiv.org/abs/2403.11901) | 2024 | Paper | long | Episodic memory module with selective read/write over a latent memory bank, no weight updates. |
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
| [ATM-Bench](https://arxiv.org/pdf/2603.01990) | 2026 | Paper | short | Auto-added from curated seed lists; verify and refine notes. |
| [Can We Catch Silent Handoff Failures in Agent Teams Before Code Exists? A Metamorphic Testing Approach](http://arxiv.org/abs/2612.51130v1) | 2026 | Paper | long | Recent arXiv memory-related paper; note to be curated by maintainers. |
| [Clio: Long Video Generation with Memory Caching](http://arxiv.org/abs/2612.51172v1) | 2026 | Paper | long | Recent arXiv memory-related paper; note to be curated by maintainers. |
| [CloneMem](https://arxiv.org/pdf/2601.07023) | 2026 | Paper | long | Investigates memory-aware modeling to improve long-context reasoning, persistence, and adaptation. |
| [LaFree World Model: Label-Free Pretraining for Action-Conditioned JEPA World Models](http://arxiv.org/abs/2612.51120v1) | 2026 | Paper | short | Recent arXiv memory-related paper; note to be curated by maintainers. |
| [Mem-Gallery](https://arxiv.org/pdf/2601.03515) | 2026 | Paper | long | Investigates memory-aware modeling to improve long-context reasoning, persistence, and adaptation. |
| [Peacodec: Automatic Compressor Discovery with AI](http://arxiv.org/abs/2612.51023v1) | 2026 | Paper | short | Recent arXiv memory-related paper; note to be curated by maintainers. |
| [RealMem](https://arxiv.org/pdf/2601.06966) | 2026 | Paper | long | Investigates memory-aware modeling to improve long-context reasoning, persistence, and adaptation. |
| [Same Procedure, Different Rules: Continuous Error-Driven Adaptation Across Contexts](http://arxiv.org/abs/2612.51085v1) | 2026 | Paper | short | Recent arXiv memory-related paper; note to be curated by maintainers. |
| [SOFT v3: Fast and Exact Simulation of Fault-Tolerant Quantum Circuits under Coherent Noise](http://arxiv.org/abs/2612.51010v1) | 2026 | Paper | short | Recent arXiv memory-related paper; note to be curated by maintainers. |
| [Spinor-of-adjoint representations in Vogel's theory](http://arxiv.org/abs/2612.51053v1) | 2026 | Paper | short | Recent arXiv memory-related paper; note to be curated by maintainers. |
| [Two Parsers, One Tool Call: Measuring Whether Agent Governance Layers See the Arguments the Tool Receives](http://arxiv.org/abs/2612.50995v1) | 2026 | Paper | long | Recent arXiv memory-related paper; note to be curated by maintainers. |
| [Understanding the Principles and Techniques of Efficient LLM Inference](http://arxiv.org/abs/2612.51082v1) | 2026 | Paper | short | Recent arXiv memory-related paper; note to be curated by maintainers. |
| [When Does Scheduling Help? Rules, Fixed Periods and a Learning Agent for Delta-CRDT Synchronization on Battery-Constrained Replicas](http://arxiv.org/abs/2612.51073v1) | 2026 | Paper | long | Recent arXiv memory-related paper; note to be curated by maintainers. |
| [Docs & benchmarks](https://github.com/jaylfc/taosmd/blob/master/docs/benchmarks.md) | Unknown | Repo | short | Auto-added from curated seed lists; verify and refine notes. |
| [GitHub](https://github.com/strangeadvancedmarketing/Adam) | Unknown | Repo | short | Auto-added from curated seed lists; verify and refine notes. |
| [Interactive Proof](https://strangeadvancedmarketing.github.io/Adam/showcase/ai-amnesia-solved.html) | Unknown | Paper | short | Auto-added from curated seed lists; verify and refine notes. |
| [Live Demo](https://strangeadvancedmarketing.github.io/Adam/) | Unknown | Paper | short | Auto-added from curated seed lists; verify and refine notes. |
| [LoCoMo study](https://github.com/pinto-notes/memory-study) | Unknown | Repo | short | Auto-added from curated seed lists; verify and refine notes. |

## 4. Memory Representations — vector / retrieval memory
| Name | Year | Type | Memory Scope | Key Idea |
|---|---:|---|---|---|
| [FAISS](https://github.com/facebookresearch/faiss) | 2017 | Repo | long | Billion-scale similarity search library; the engine under half the vector memories here. |
| [kNN-LM](https://arxiv.org/abs/1911.00172) | 2019 | Paper | long | Interpolates LM with kNN over a datastore of past contexts — memory without retraining. |
| [Milvus](https://github.com/milvus-io/milvus) | 2019 | Repo | long | Cloud-native vector database for very large memory corpora. |
| [Weaviate](https://github.com/weaviate/weaviate) | 2019 | Repo | long | Vector database with hybrid search and modules; graph-ish links between objects. |
| [ColBERT](https://arxiv.org/abs/2004.12832) | 2020 | Paper | long | Late-interaction retrieval: token-level memory matching, still the quality/speed sweet spot. |
| [Dense Passage Retrieval (DPR)](https://arxiv.org/abs/2004.04906) | 2020 | Paper | long | Dual-encoder dense retrieval that made vector memory practical for open QA. |
| [Fusion-in-Decoder (FiD)](https://arxiv.org/abs/2007.01282) | 2020 | Paper | long | Encodes retrieved passages separately, fuses in decoder — the classic multi-memory read. |
| [REALM](https://arxiv.org/abs/2002.08909) | 2020 | Paper | long | Retrieval-augmented pre-training with a latent knowledge retriever learned by backprop. |
| [Retrieval-Augmented Generation (original RAG)](https://arxiv.org/abs/2005.11401) | 2020 | Paper | long | The original RAG: parametric model plus non-parametric retrieved memory, trained end to end. |
| [Contriever](https://arxiv.org/abs/2112.09118) | 2021 | Paper | long | Unsupervised contrastive retriever pre-training; zero-shot memory search that works. |
| [pgvector](https://github.com/pgvector/pgvector) | 2021 | Repo | long | Vector search inside Postgres — why several memory systems need no separate vector DB. |
| [Qdrant](https://github.com/qdrant/qdrant) | 2021 | Repo | long | Rust vector database with payload filtering; common self-hosted memory backend. |
| [RETRO](https://arxiv.org/abs/2112.04426) | 2021 | Paper | long | Retrieval-enhanced transformer attending to chunks from a trillion-token database. |
| [SPLADE](https://arxiv.org/abs/2107.05720) | 2021 | Paper | long | Sparse learned lexical retrieval — interpretable memory index on inverted files. |
| [Atlas](https://arxiv.org/abs/2208.03299) | 2022 | Paper | long | Few-shot learning with retrieval: small model plus big memory beats bigger frozen models. |
| [Text Embeddings by Weakly-Supervised Contrastive Pre-training (E5)](https://arxiv.org/abs/2212.03533) | 2022 | Paper | long | E5 embeddings: the workhorse encoder behind many memory stores. |
| [Chroma](https://github.com/chroma-core/chroma) | 2023 | Repo | long | Embeddings database aimed at LLM apps; the default quick-start memory store. |
| [In-Context Retrieval-Augmented Language Models](https://arxiv.org/abs/2302.00083) | 2023 | Paper | long | Just prepend retrieved text to a frozen LM; strong, embarrassingly simple baseline. |
| [LanceDB](https://github.com/lancedb/lancedb) | 2023 | Repo | long | Embedded multimodal vector DB on Lance format; memory that lives in your app process. |
| [RAGAs](https://arxiv.org/abs/2309.15217) | 2023 | Paper | short | Provides reference-free metrics to evaluate retrieval-augmented generation pipelines end-to-end. |
| [REPLUG](https://arxiv.org/abs/2301.12652) | 2023 | Paper | long | Plug-in retrieval for black-box LMs, retriever tuned by LM feedback signal. |
| [SELF-RAG](https://arxiv.org/abs/2310.11511) | 2023 | Paper | short | Trains models to self-retrieve and self-critique, improving controllability and factual grounding in generation. |
| [Knowing What is Missing: Efficient Conversational Memory via Explicit Evidence-Gap Tracking](https://arxiv.org/abs/2512.20237) | 2025 | Paper | long | Tracks evidence and unresolved gaps to route retrieval, reflection, and answering within compact conversational memory state. |
| [Mem0 paper](https://arxiv.org/abs/2504.19413) | 2025 | Paper | user | Extracts and consolidates salient conversational memories with retrieval and an optional graph representation. |

## 5. Memory Representations — graph / knowledge memory
| Name | Year | Type | Memory Scope | Key Idea |
|---|---:|---|---|---|
| [GraphRAG](https://arxiv.org/abs/2404.16130) | 2024 | Paper | long | Microsoft's graph index plus community summaries for global questions over a corpus. |
| [HippoRAG](https://arxiv.org/abs/2405.14831) | 2024 | Paper | long | Hippocampus-inspired: LLM-built KG plus Personalized PageRank for multi-hop recall. |
| [LightRAG](https://arxiv.org/abs/2410.05779) | 2024 | Paper | long | Dual-level graph+vector retrieval, cheaper incremental updates than GraphRAG. |
| [MemoRAG](https://arxiv.org/abs/2409.05591) | 2024 | Paper | long | Memory-inspired RAG: a global memory model drafts clues that guide retrieval. |
| [RAPTOR](https://arxiv.org/abs/2401.18059) | 2024 | Paper | long | Recursive clustering+summarization tree for retrieval at multiple abstraction levels. |
| [A-MEM: Agentic Memory for LLM Agents](https://arxiv.org/abs/2502.12110) | 2025 | Paper | long | Builds interconnected memory notes with contextual attributes and evolving links. |
| [HippoRAG 2](https://arxiv.org/abs/2502.14802) | 2025 | Paper | long | Adds passage nodes and deeper context integration to HippoRAG's graph memory. |
| [MiniRAG](https://arxiv.org/abs/2501.06713) | 2025 | Paper | long | Lightweight graph RAG that still works with small on-device models. |
| [Zep: A Temporal Knowledge Graph Architecture for Agent Memory](https://arxiv.org/abs/2501.13956) | 2025 | Paper | long | Integrates conversation and business data into a temporal graph that preserves evolving relationships. |
| [Understanding State Tracking in Multimodal LLMs: A Study of Final-State Sufficiency in Graph Reasoning](http://arxiv.org/abs/2612.51111v1) | 2026 | Paper | long | Recent arXiv memory-related paper; note to be curated by maintainers. |
| [Graphiti](https://github.com/getzep/graphiti) | Unknown | Repo | long | Builds continuously updated temporal knowledge graphs for agent memory. |

## 6. Memory Representations — hybrid / hierarchical
| Name | Year | Type | Memory Scope | Key Idea |
|---|---:|---|---|---|
| [Memory Networks](https://arxiv.org/abs/1410.3916) | 2014 | Paper | long | Explicit memory component with inference over stored facts, pre-transformer era. |
| [Neural Turing Machines](https://arxiv.org/abs/1410.5401) | 2014 | Paper | long | Differentiable external memory with read/write heads — where learnable memory started. |
| [End-To-End Memory Networks](https://arxiv.org/abs/1503.08895) | 2015 | Paper | long | Multi-hop attention over memory slots, trained end to end. |
| [Differentiable Neural Computer](https://arxiv.org/abs/1610.08601) | 2016 | Paper | long | NTM scaled up with dynamic memory allocation and temporal links. |
| [Key-Value Memory Networks](https://arxiv.org/abs/1606.03126) | 2016 | Paper | long | Separate key addressing from value content — ancestor of KV memory stores. |
| [Compressive Transformers](https://arxiv.org/abs/1911.05507) | 2019 | Paper | long | Old activations compressed into coarser memories instead of dropped. |
| [Transformer-XL](https://arxiv.org/abs/1901.02860) | 2019 | Paper | long | Segment recurrence carries hidden-state memory across chunks — the ancestor of long-context tricks. |
| [BigBird](https://arxiv.org/abs/2007.14062) | 2020 | Paper | long | Sparse attention (local+global+random) with Turing-completeness argument. |
| [Longformer](https://arxiv.org/abs/2004.05150) | 2020 | Paper | long | Sliding-window plus global attention for long documents. |
| [Memorizing Transformers](https://arxiv.org/abs/2203.08913) | 2022 | Paper | long | kNN memory over past activations extends context to 65k+ with approximate retrieval. |
| [AutoGen](https://arxiv.org/abs/2308.08155) | 2023 | Paper | long | Multi-agent conversations where shared chat history is the collective memory. |
| [LongNet](https://arxiv.org/abs/2307.02486) | 2023 | Paper | long | Dilated attention scaling context to a billion tokens in principle. |
| [Mamba](https://arxiv.org/abs/2312.00752) | 2023 | Paper | long | Selective state-space model: linear-time sequence memory with content-based gating. |
| [MemGPT](https://arxiv.org/abs/2310.08560) | 2023 | Paper | long | Introduces virtual memory-style paging to extend LLM context with persistent long-term memory. |
| [RetNet](https://arxiv.org/abs/2307.08621) | 2023 | Paper | long | Retention mechanism: parallel training, recurrent inference, chunkwise long memory. |
| [RWKV](https://arxiv.org/abs/2305.13048) | 2023 | Paper | long | RNN-transformer hybrid with constant-size state memory and parallel training. |
| [Infini-attention](https://arxiv.org/abs/2404.07143) | 2024 | Paper | long | Compressive memory inside attention for infinitely long context with bounded compute. |
| [Test-Time Training (TTT)](https://arxiv.org/abs/2407.04620) | 2024 | Paper | long | Hidden state as a model updated by gradient steps at test time: memory that learns online. |
| [Hindsight paper](https://arxiv.org/abs/2512.12818) | 2025 | Paper | long | Separates facts, experiences, entity summaries, and beliefs through retain, recall, and reflect operations. |
| [MemOS](https://arxiv.org/abs/2507.03724) | 2025 | Paper | long | Introduces an operating-system abstraction for managing multiple memory representations and their lifecycles. |
| [MIRAS](https://arxiv.org/abs/2504.13173) | 2025 | Paper | long | Unifies sequence models as associative memory with retention gates and memory bias. |
| [Titans](https://arxiv.org/abs/2501.00663) | 2025 | Paper | long | Neural long-term memory module that learns to memorize at test time, surprise-gated writes. |
| [Agent Zero Memory: Provenance-Aware Long-Term Memory for LLM Agents](https://arxiv.org/abs/2608.29606) | 2026 | Paper | long | Combines episodic timelines, entity graphs, and citation-grounded hierarchical documents with routed retrieval. |
| [EverMemOS](https://arxiv.org/abs/2601.02163) | 2026 | Paper | long | Converts dialogue streams into episodic memory cells and organizes them for long-horizon reasoning. |
| [Long-Term Agent Memory through Complementary Curation and Consolidation](https://arxiv.org/abs/2610.39790) | 2026 | Paper | long | Combines episodic and relational memory with consolidation for long-horizon dialogue. |
| [MMMem](https://arxiv.org/abs/2611.30287) | 2026 | Paper | long | Consolidates source-linked text, image, and document evidence into reusable task-specific multimodal experience. |

## 7. Writing / Updating / Forgetting
| Name | Year | Type | Memory Scope | Key Idea |
|---|---:|---|---|---|
| [Elastic Weight Consolidation (EWC)](https://arxiv.org/abs/1612.00796) | 2016 | Paper | long | Penalizes moving weights important to old tasks — forgetting control in parameter space. |
| [iCaRL](https://arxiv.org/abs/1611.07725) | 2016 | Paper | long | Exemplar rehearsal plus nearest-mean classification for class-incremental learning. |
| [Gradient Episodic Memory (GEM)](https://arxiv.org/abs/1706.08840) | 2017 | Paper | long | Episodic memory of past tasks constrains gradient updates in continual learning. |
| [Extracting Training Data from LLMs](https://arxiv.org/abs/2012.07805) | 2020 | Paper | long | Memorization is extractable: why memory systems need privacy and deletion design. |
| [Deduplicating Training Data Makes LMs Better](https://arxiv.org/abs/2107.06499) | 2021 | Paper | long | Dedup cuts memorization and improves quality — write-side hygiene matters. |
| [AutoCompressor](https://arxiv.org/abs/2305.14788) | 2023 | Paper | long | Summary vectors as soft memory carried across segments, trained end to end. |
| [Gist Tokens](https://arxiv.org/abs/2304.08467) | 2023 | Paper | short | Compresses instructions into gist tokens reused across queries. |
| [H2O: Heavy-Hitter Oracle](https://arxiv.org/abs/2306.14048) | 2023 | Paper | short | Evicts KV cache by accumulated attention: keep heavy hitters, forget the rest. |
| [In-context Autoencoder (ICAE)](https://arxiv.org/abs/2307.06945) | 2023 | Paper | short | Compresses long context into a few memory slots the LM can condition on. |
| [LLMLingua](https://arxiv.org/abs/2310.05736) | 2023 | Paper | short | Prompt compression by perplexity: keep tokens that carry information, drop the rest. |
| [LongLLMLingua](https://arxiv.org/abs/2310.06839) | 2023 | Paper | short | Question-aware compression that also fixes lost-in-the-middle ordering. |
| [Prompt Cache](https://arxiv.org/abs/2311.04934) | 2023 | Paper | short | Reusable precomputed attention states for recurring prompt modules. |
| [Reflexion](https://arxiv.org/abs/2303.11366) | 2023 | Paper | short | Improves agents via verbal self-reflection that updates future decision-making without weight updates. |
| [RET-LLM: read-write memory](https://arxiv.org/abs/2305.14322) | 2023 | Paper | long | Adds explicit read-write external memory to improve long-context reasoning and factual consistency. |
| [Scalable Extraction of Training Data](https://arxiv.org/abs/2311.17035) | 2023 | Paper | long | Divergence attacks extract far more memorized text from aligned models. |
| [Selective Context](https://arxiv.org/abs/2310.06201) | 2023 | Paper | short | Prunes low self-information tokens from context with little quality loss. |
| [SGLang / RadixAttention](https://arxiv.org/abs/2312.07104) | 2023 | Paper | short | Radix-tree KV cache sharing across requests: system-level prefix memory. |
| [StreamingLLM](https://arxiv.org/abs/2309.17453) | 2023 | Paper | short | Attention sinks plus sliding window: infinite streaming with fixed KV cache. |
| [CacheBlend](https://arxiv.org/abs/2405.16444) | 2024 | Paper | short | Fuses cached KV from multiple retrieved chunks with selective recompute. |
| [LLMLingua-2](https://arxiv.org/abs/2403.12968) | 2024 | Paper | short | Distilled token classifier for fast, faithful prompt compression. |
| [MUSE: Machine Unlearning Six-Way Evaluation](https://arxiv.org/abs/2407.06460) | 2024 | Paper | long | Six-way unlearning eval: verbatim/knowledge forgetting vs utility and privacy leakage. |
| [SnapKV](https://arxiv.org/abs/2404.14469) | 2024 | Paper | short | Observation window votes which KV positions to keep before generation. |
| [TOFU: Task of Fictitious Unlearning](https://arxiv.org/abs/2401.06121) | 2024 | Paper | long | Benchmark for making a model forget specific fictitious authors on demand. |
| [xRAG](https://arxiv.org/abs/2405.13792) | 2024 | Paper | short | One retrieved document compressed to a single embedding token for the LM. |
| [Memory-R1](https://arxiv.org/abs/2508.19828) | 2025 | Paper | long | Uses reinforcement learning to train agents to manage and exploit external memories. |
| [AgeMem](https://arxiv.org/abs/2601.01885) | 2026 | Paper | long | Learns unified short-term and long-term memory management through explicit tool actions. |
| [Forgetting Is the Easy Part: What Continual Learning Actually Requires, from Corrections to Shared Memory](http://arxiv.org/abs/2612.51095v1) | 2026 | Paper | long | Recent arXiv memory-related paper; note to be curated by maintainers. |
| [MEMOIR](https://arxiv.org/abs/2611.07631) | 2026 | Paper | long | Screens memory merges for evidence preservation and revises retrieval priorities using answer attribution. |
| [Memory as a Controlled Process: Learned Adaptive Memory Management for LLM Agents](https://arxiv.org/abs/2607.13591) | 2026 | Paper | long | Learns backend-agnostic memory retrieval and consolidation policies online using contextual bandits and task feedback. |
| [MemRefine](https://arxiv.org/abs/2606.13177) | 2026 | Paper | long | Uses an LLM judge to merge, delete, or preserve memories under a fixed storage budget. |
| [The Epistemics of Agent Memory](https://arxiv.org/abs/2609.33013) | 2026 | Paper | long | Studies consolidation decisions and evaluates when experience should be abstracted under token constraints. |
| [WorldRW: Consistent Long-Range World Generation by Learning to Read and Write an Online 3D Gaussian Scene](http://arxiv.org/abs/2612.51184v1) | 2026 | Paper | long | Recent arXiv memory-related paper; note to be curated by maintainers. |

## 8. Benchmarks & Evaluation
| Name | Year | Type | Memory Scope | Key Idea |
|---|---:|---|---|---|
| [BEIR](https://arxiv.org/abs/2104.08663) | 2021 | Benchmark | short | Seed-curated memory resource for LLM/agent memory workflows. |
| [MTEB](https://arxiv.org/abs/2210.07316) | 2022 | Benchmark | short | Seed-curated memory resource for LLM/agent memory workflows. |
| [SCROLLS](https://arxiv.org/abs/2201.03533) | 2022 | Paper | long | Standardized long-document benchmark suite (summarization, QA, NLI). |
| [AgentBench](https://arxiv.org/abs/2308.03688) | 2023 | Benchmark | long | Multi-environment agent benchmark; long-horizon tasks stress memory and planning together. |
| [GAIA](https://arxiv.org/abs/2311.12983) | 2023 | Benchmark | long | General assistant questions needing tools, browsing and multi-step state tracking. |
| [L-Eval](https://arxiv.org/abs/2307.11088) | 2023 | Paper | long | Long-context eval suite with standardized metrics across 20 tasks. |
| [LongBench](https://arxiv.org/abs/2308.14508) | 2023 | Benchmark | long | Defines evaluation settings and metrics for long-horizon memory, retrieval quality, and consistency. |
| [Lost in the Middle](https://arxiv.org/abs/2307.03172) | 2023 | Paper | short | Models ignore middle-of-context info: the positional failure every memory eval should test. |
| [Mind2Web](https://arxiv.org/abs/2306.06070) | 2023 | Benchmark | long | Web agent benchmark over real sites; page history is the working memory. |
| [SWE-bench](https://arxiv.org/abs/2310.06770) | 2023 | Benchmark | long | Real GitHub issues: codebase memory and long-horizon editing under test. |
| [ZeroSCROLLS](https://arxiv.org/abs/2305.14196) | 2023 | Paper | long | Zero-shot long-text understanding benchmark from SCROLLS tasks. |
| [AppWorld](https://arxiv.org/abs/2407.18901) | 2024 | Benchmark | long | Simulated app ecosystem where tasks span apps and persistent state. |
| [BABILong](https://arxiv.org/pdf/2406.10149) | 2024 | Benchmark | long | Presents mechanisms for persistent agent memory across tasks, sessions, or long-horizon workflows. |
| [HELMET](https://arxiv.org/abs/2410.02694) | 2024 | Benchmark | long | Long-context eval across recall, RAG, re-ranking, citation and summarization at 128k. |
| [InfiniteBench](https://arxiv.org/abs/2402.13718) | 2024 | Paper | long | 100k+ token tasks: retrieval, QA, math and code over truly long inputs. |
| [L-CiteEval](https://arxiv.org/pdf/2410.02115) | 2024 | Benchmark | short | Seed-curated memory resource for LLM/agent memory workflows. |
| [LOCOMO](https://aclanthology.org/2024.acl-long.747.pdf) | 2024 | Benchmark | short | Seed-curated memory resource for LLM/agent memory workflows. |
| [LongBench V2](https://arxiv.org/pdf/2412.15204) | 2024 | Benchmark | long | Defines evaluation settings and metrics for long-horizon memory, retrieval quality, and consistency. |
| [LongMemEval](https://arxiv.org/pdf/2410.10813) | 2024 | Benchmark | long | Seed-curated memory resource for LLM/agent memory workflows. |
| [MADial-Bench](https://arxiv.org/abs/2409.15240) | 2024 | Benchmark | short | Defines evaluation settings and metrics for long-horizon memory, retrieval quality, and consistency. |
| [OSWorld](https://arxiv.org/abs/2404.07972) | 2024 | Benchmark | long | Real desktop tasks; agents must remember files, settings and prior steps. |
| [RULER](https://arxiv.org/pdf/2404.06654) | 2024 | Benchmark | short | Investigates memory-aware modeling to improve long-context reasoning, persistence, and adaptation. |
| [tau-bench](https://arxiv.org/abs/2406.12045) | 2024 | Benchmark | long | Tool-agent-user interaction benchmark with database-state checking. |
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
| [NarrativeQA](https://arxiv.org/abs/1712.07040) | 2017 | Dataset | long | Questions over whole books/movies: long-document memory QA. |
| [EmpatheticDialogues](https://arxiv.org/abs/1811.00207) | 2018 | Dataset | user | Emotion-grounded conversations; affective state as dialogue memory. |
| [HotpotQA](https://aclanthology.org/D18-1259.pdf) | 2018 | Dataset | short | Seed-curated memory resource for LLM/agent memory workflows. |
| [MultiWOZ](https://arxiv.org/abs/1810.00278) | 2018 | Dataset | short | Multi-domain task dialogue with belief-state tracking across turns. |
| [PersonaChat](https://arxiv.org/abs/1801.07243) | 2018 | Dataset | user | Persona-conditioned chit-chat; remembering who you are is the task. |
| [Wizard of Wikipedia](https://arxiv.org/abs/1811.01241) | 2018 | Dataset | long | Knowledge-grounded dialogue where retrieved sentences act as external memory. |
| [SAMSum](https://arxiv.org/abs/1911.12237) | 2019 | Dataset | short | Messenger-style dialogue summarization; compressing chat into memory notes. |
| [Blended Skill Talk](https://arxiv.org/abs/2004.08449) | 2020 | Dataset | user | Blends persona, empathy and knowledge skills in one conversation dataset. |
| [DialogSum](https://arxiv.org/abs/2109.01694) | 2021 | Dataset | short | Real-life dialogue summarization with topic labels. |
| [Multi-Session Chat (MSC) / Beyond Goldfish Memory](https://arxiv.org/abs/2108.07267) | 2021 | Dataset | long | Multi-session dialogue dataset with persona summaries — the classic long-term chat memory data. |
| [MuSiQue](https://arxiv.org/abs/2108.00573) | 2021 | Dataset | short | Seed-curated memory resource for LLM/agent memory workflows. |
| [Qasper](https://arxiv.org/abs/2105.03011) | 2021 | Dataset | long | QA over NLP papers with evidence spans; document memory with provenance. |
| [QuALITY](https://arxiv.org/abs/2112.08608) | 2021 | Dataset | short | Seed-curated memory resource for LLM/agent memory workflows. |
| [MemDaily (MemSim)](https://arxiv.org/pdf/2409.20163) | 2024 | Dataset | user | Synthetic daily-life interactions and question-answer pairs generated by a Bayesian simulator for personal assistant memory. |
| [PerLTQA](https://aclanthology.org/2024.sighan-1.18.pdf) | 2024 | Dataset | short | Seed-curated memory resource for LLM/agent memory workflows. |
| [Natural Questions](https://ai.google.com/research/NaturalQuestions) | Unknown | Dataset | short | Seed-curated memory resource for LLM/agent memory workflows. |
| [TriviaQA](http://nlp.cs.washington.edu/triviaqa/) | Unknown | Dataset | short | Seed-curated memory resource for LLM/agent memory workflows. |

## 10. Related Awesome Lists
| Name | Year | Type | Memory Scope | Key Idea |
|---|---:|---|---|---|
| [Awesome LLM Apps (Shubhamsaboo)](https://github.com/Shubhamsaboo/awesome-llm-apps) | 2024 | Repo | long | Runnable LLM apps with agents and RAG; where memory features get demoed. |
| [Awesome AI Agents (NipunaRanasinghe)](https://github.com/NipunaRanasinghe/awesome-ai-agents) | 2025 | Repo | long | Agent frameworks/tools list with a dedicated Memory section. |
| [Awesome Agent Infrastructure (Backblaze)](https://github.com/backblaze-labs/awesome-agent-infrastructure) | 2026 | Repo | long | Agent infra list: memory stores, vector DBs, sandboxes, MCP, observability, evals. |
| [Awesome Agentic Memory (Anandesh-Sharma)](https://github.com/Anandesh-Sharma/awesome-agentic-memory) | 2026 | Repo | long | Sibling memory list with taxonomy, frameworks and contested-benchmark notes. |
| [Awesome AI Agents (aloth)](https://github.com/aloth/awesome-ai-agents) | 2026 | Repo | long | Curated agent frameworks, platforms, papers and resources with strict contribution rules. |
| [Awesome AI Memory Systems (awelist)](https://github.com/awelist/awesome-ai-memory-systems) | 2026 | Repo | long | Memory frameworks, vector DBs, context management and personalization resources. |

## FAQ
- **How is this different from a RAG list?** RAG retrieves documents; memory decides what to write, update, forget and recall across sessions. Retrieval is one section here, not the whole story.
- **How often is it updated?** Daily — an automated arXiv + seed-list scan regenerates the entries and opens a PR (see the CI badge at the top).
- **Does this list guarantee quality or safety?** No. This is best-effort curation and is continuously improved.
- **How to add entries?** Follow [CONTRIBUTING.md](CONTRIBUTING.md) and open a PR.

## Contributing
See [CONTRIBUTING.md](CONTRIBUTING.md). Missing a paper, framework or benchmark? PRs are welcome — one entry, one line, key idea included. New entries should include `key_idea` (English) and `key_idea_zh` (中文) in `data/entries.yaml`; README files are generated by `scripts/build_readme.py`, so edit the data/template, not the README.

## License
[CC0 1.0 Universal](LICENSE) — public domain dedication. Copy, remix and reuse freely.

## Star History

[![Star History Chart](https://api.star-history.com/svg?repos=chenhuiyu/awesome-llm-memory&type=Date)](https://star-history.com/#chenhuiyu/awesome-llm-memory&Date)