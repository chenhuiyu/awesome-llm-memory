# awesome-llm-memory

> Curated resources for LLM/Agent memory: papers, repos, benchmarks, and datasets.

**Last updated: 2026-12-26**
**Stats:** 117 entries · Paper 70 · Repo 16 · Benchmark 24 · Dataset 7

English | [中文](./README.zh-CN.md)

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
| [Ramulus: A Multi-Agent System for Sustained Research, from First Idea to Closure](http://arxiv.org/abs/2612.41434v1) | 2026 | Paper | long | Recent arXiv memory-related paper; note to be curated by maintainers. |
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
| [At the Edge of Medical Understanding: Benchmark for Prediction and Insight Generation on Anomalous Cases](http://arxiv.org/abs/2612.41419v1) | 2026 | Paper | short | Recent arXiv memory-related paper; note to be curated by maintainers. |
| [ATM-Bench](https://arxiv.org/pdf/2603.01990) | 2026 | Paper | short | Auto-added from curated seed lists; verify and refine notes. |
| [CloneMem](https://arxiv.org/pdf/2601.07023) | 2026 | Paper | long | Investigates memory-aware modeling to improve long-context reasoning, persistence, and adaptation. |
| [Cross-Carrier Composition Attacks: A Novel Attack Surface in Pluggable LLM Agent Harnesses](http://arxiv.org/abs/2612.41392v1) | 2026 | Paper | long | Recent arXiv memory-related paper; note to be curated by maintainers. |
| [DemenCare: Caregiver-Centric Metrics and Pilot Evaluation for Informal Dementia Caregiver Support](http://arxiv.org/abs/2612.41338v1) | 2026 | Paper | short | Recent arXiv memory-related paper; note to be curated by maintainers. |
| [Evaluating LLMs on Formal Models Coursework](http://arxiv.org/abs/2612.41375v1) | 2026 | Paper | short | Recent arXiv memory-related paper; note to be curated by maintainers. |
| [Finite Groups have no Nontrivial Periodic Automorphism Towers](http://arxiv.org/abs/2612.41406v1) | 2026 | Paper | short | Recent arXiv memory-related paper; note to be curated by maintainers. |
| [GroundedRUA: Local Physical Grounding for Long-Horizon Robot-Use Agents](http://arxiv.org/abs/2612.41320v1) | 2026 | Paper | long | Recent arXiv memory-related paper; note to be curated by maintainers. |
| [Looped Weight-Space Programming: LLM-Written Transformers for Long Algorithmic Reasoning](http://arxiv.org/abs/2612.41429v1) | 2026 | Paper | long | Recent arXiv memory-related paper; note to be curated by maintainers. |
| [Mem-Gallery](https://arxiv.org/pdf/2601.03515) | 2026 | Paper | long | Investigates memory-aware modeling to improve long-context reasoning, persistence, and adaptation. |
| [NumericBridge: Mitigating Numerical Discrepancies in Existing GPU and NPU Stacks at Scale](http://arxiv.org/abs/2612.41332v1) | 2026 | Paper | short | Recent arXiv memory-related paper; note to be curated by maintainers. |
| [RealMem](https://arxiv.org/pdf/2601.06966) | 2026 | Paper | long | Investigates memory-aware modeling to improve long-context reasoning, persistence, and adaptation. |
| [RSI-Galaxy: Evolve, Scale and Internalize Harness for General Agents](http://arxiv.org/abs/2612.41351v1) | 2026 | Paper | long | Recent arXiv memory-related paper; note to be curated by maintainers. |
| [Seasoned Place: Benchmarking Spatial Understanding for Seasoned Robots](http://arxiv.org/abs/2612.41437v1) | 2026 | Paper | short | Recent arXiv memory-related paper; note to be curated by maintainers. |
| [Strongly Language-Centric Causal World Models](http://arxiv.org/abs/2612.41443v1) | 2026 | Paper | short | Recent arXiv memory-related paper; note to be curated by maintainers. |
| [When Can a Disconnected Agent Act? Budgeted Policy Leases and Safe Abstention Under Stale State](http://arxiv.org/abs/2612.41316v1) | 2026 | Paper | long | Recent arXiv memory-related paper; note to be curated by maintainers. |
| [WorldShop: Training-Free Scene Editing for Interactive World Models](http://arxiv.org/abs/2612.41450v1) | 2026 | Paper | short | Recent arXiv memory-related paper; note to be curated by maintainers. |
| [Docs & benchmarks](https://github.com/jaylfc/taosmd/blob/master/docs/benchmarks.md) | Unknown | Repo | short | Auto-added from curated seed lists; verify and refine notes. |
| [GitHub](https://github.com/strangeadvancedmarketing/Adam) | Unknown | Repo | short | Auto-added from curated seed lists; verify and refine notes. |
| [Interactive Proof](https://strangeadvancedmarketing.github.io/Adam/showcase/ai-amnesia-solved.html) | Unknown | Paper | short | Auto-added from curated seed lists; verify and refine notes. |
| [Live Demo](https://strangeadvancedmarketing.github.io/Adam/) | Unknown | Paper | short | Auto-added from curated seed lists; verify and refine notes. |
| [LoCoMo study](https://github.com/pinto-notes/memory-study) | Unknown | Repo | short | Auto-added from curated seed lists; verify and refine notes. |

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
| [Rethinking Scene Graphs in the Foundation Model Era: From Visual Relations to World-State Abstractions](http://arxiv.org/abs/2612.41456v1) | 2026 | Paper | long | Recent arXiv memory-related paper; note to be curated by maintainers. |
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
| Name | Year | Type | Memory Scope | Key Idea |
|---|---:|---|---|---|

## FAQ
- **Does this list guarantee quality or safety?** No. This is best-effort curation and is continuously improved.
- **How to add entries?** Follow [CONTRIBUTING.md](CONTRIBUTING.md) and open a PR.

## Contributing
See [CONTRIBUTING.md](CONTRIBUTING.md)