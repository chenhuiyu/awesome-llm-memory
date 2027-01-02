# awesome-llm-memory

<div align="center">

![Awesome LLM Memory social preview](assets/social-preview.svg)

</div>

> LLM/Agent Memory 资源清单：论文、仓库、评测、数据集。

**最后更新：2027-01-02**
**统计：** 共 240 条 · Paper 153 · Repo 38 · Benchmark 32 · Dataset 17

[English](./README.md) | 中文

### 记忆在哪一步出错？

用户从订单 A 切换到 B，助手却还在回答 A。先查三个中间结果，再挑评测基准。

| 检查位置 | 诊断问题 | 适合记录的指标 |
| --- | --- | --- |
| 存储记录 | B 是否写入正确的用户和时间范围？ | 请求更新中正确写入的比例 |
| 检索上下文 | 这一轮的证据里能找到 B 吗？ | 固定上下文预算下的召回率 |
| 最终回答 | A、B 同时出现时，回答用了哪一单？ | 证据充分时的实体选择准确率 |

对比检索方法时固定回答模型和上下文预算。应用案例见 [Support Memory](https://github.com/chenhuiyu/support-memory)。

## 0. 入门路径（研究 / 工程 / 产品）
- 见 [docs/starter-paths.md](docs/starter-paths.md)

## 记忆系统对比（核查于 2026-12-31）

> Star 数与 license 于 2026-12-31 读自各项目 GitHub 仓库 / LICENSE 文件。Benchmark 分数除注明外均为**厂商自报**，答题/判分模型与 harness 各不相同——跨厂商差距只能当营销级参考，不是受控排名（见 Mem0 ↔ Zep 的 LoCoMo 争议）。来源：各项目 README/论文与 aiagentmemory.org 2026-12-29 对比页。

| 系统 | 存储方式 | 更新 / 遗忘机制 | 公开 benchmark（自报） | License | GitHub stars（2026-12-31） |
|---|---|---|---|---|---:|
| [Mem0](https://github.com/mem0ai/mem0) | 向量库（平台版加图/KV），user/session/agent 三级作用域 | LLM 抽取后 ADD/UPDATE/DELETE/NOOP 对账；有删除 API，默认不自动衰减 | LoCoMo 92.5、LongMemEval 94.4、BEAM-1M 64.1（Mem0 README/研究页） | Apache-2.0 | 71,173 |
| [Letta](https://github.com/letta-ai/letta)（原 MemGPT） | 分层：core（上下文块）/ recall（消息历史）/ archival（向量搜索），Postgres 或 SQLite | Agent 用工具自改记忆；上下文压缩/摘要；archival 只追加可搜索 | 纯文件系统 agent LoCoMo 74.0，gpt-4o-mini（Letta 博客，2025） | Apache-2.0 | 25,876 |
| [Zep / Graphiti](https://github.com/getzep/graphiti) | 时序知识图谱（Neo4j/FalkorDB/Neptune），episodes+实体+事实 | 双时态边：新事实使旧事实失效而非删除，保留有效期 | DMR 94.8%（Zep 论文）；LongMemEval 90.2、LoCoMo 94.7（Zep 研究页，gpt-5.4 判分） | Graphiti Apache-2.0；Zep 托管版商业（社区版已弃用） | Graphiti 34,058；Zep 示例仓库 5,063 |
| [Hindsight](https://github.com/hindsightai/hindsight) | PostgreSQL+pgvector，四类网络（世界事实/经历/观点/观察），bank 隔离 | retain/recall/reflect；后台整合重建 observations 与 mental models | LongMemEval-S 94.6、LoCoMo 92.0、BEAM-1M 73.9（厂商）；论文 LongMemEval 91.4、LoCoMo 89.61 | MIT（完整服务端） | 77,222 |
| [MemOS](https://github.com/MemTensor/MemOS) | 混合记忆 OS：明文/激活/参数记忆装进 MemCube，混合检索 | 记忆调度、合并与跨任务技能复用，自演化更新 | LoCoMo 88.83、LongMemEval 89.20（MemOS README，2026-11-02 读） | Apache-2.0 | 12,733 |
| [Cognee](https://github.com/topoteretes/cognee) | 知识图谱+向量库，ECL（抽取-认知-加载）流水线 | 新数据重新 cognify；图修剪/memify 操作 | MemOS 跑的 OmniMemEval 对比中 LoCoMo 83.48、LongMemEval 51.80（竞品跑分，非厂商） | Apache-2.0 | 34,312 |
| [Supermemory](https://github.com/supermemoryai/supermemory) | 记忆/上下文引擎，用户画像+文档搜索，可本地优先 | 从对话与文档抽取并更新画像 | LongMemEval 85.2，Gemini-3 Pro（厂商报告） | MIT（仓库） | 32,380 |
| [Honcho](https://github.com/plastic-labs/honcho) | Peer（人/群体）表征，异步后台推理 | 持续推断更新表征；对 peer 模型做辩证问答 | LongMemEval-S 90.4（厂商评测） | AGPL-3.0 | 8,646 |
| [LangMem](https://github.com/langchain-ai/langmem) | LangGraph store；语义/情景/程序三类记忆 | 热路径记忆工具加后台抽取与整合 | Mem0 论文跑分 LoCoMo 58.10（2025，gpt-4o-mini，非厂商） | MIT | 1,836 |
| [A-mem](https://github.com/agiresearch/A-mem) | Zettelkasten 式链接笔记，LLM 生成关键词/标签/上下文 | 新笔记触发建链并演化邻近笔记 | Mem0 论文跑分 LoCoMo 48.38（2025，非厂商） | MIT（研究仓库） | 1,247 |

**怎么读这张表：** 先按存储形态与更新语义选（事实会变→时序图；agent 自有状态→Letta；开箱个性化→Mem0/Hindsight），再用自己的 harness 跑 LongMemEval/LoCoMo/BEAM，别直接信上面的分数。

## 1. 综述与分类法
| 名称 | 年份 | 类型 | Memory Scope | 核心点 |
|---|---:|---|---|---|
| [A Survey on LLM based Autonomous Agents](https://arxiv.org/abs/2308.11432) | 2023 | Paper | long | 按构建/应用/评测组织的综述，能看清记忆在整个栈里的位置。 |
| [CoALA: Cognitive Architectures for Language Agents](https://arxiv.org/abs/2309.02427) | 2023 | Paper | long | CoALA 框架：工作/情景/语义/程序记忆加动作空间，至今多数 agent 记忆工作还在借这套分类。 |
| [Retrieval-Augmented Generation for LLMs: A Survey](https://arxiv.org/abs/2312.10997) | 2023 | Paper | long | 朴素/高级/模块化 RAG 综述，读完就知道记忆比检索多做了什么。 |
| [The Rise and Potential of LLM Based Agents: A Survey](https://arxiv.org/abs/2309.07864) | 2023 | Paper | long | 大而全的 agent 综述，记忆只是画像、规划、行动旁的一个模块。 |
| [A Survey on the Memory Mechanism of LLM based Agents](https://arxiv.org/abs/2404.13501) | 2024 | Paper | long | 较早的综述，把记忆来源、形态与操作拆开讲，适合先看地图再钻系统。 |
| [Continual Learning of Large Language Models: A Comprehensive Survey](https://arxiv.org/abs/2404.16789) | 2024 | Paper | long | 持续学习综述：改权重又不灾难性遗忘，是外部记忆的参数版孪生问题。 |
| [Memory in the Age of AI Agents](https://arxiv.org/abs/2512.13564) | 2025 | Paper | long | Classifies agent memory by representation, function, and dynamics, distinguishing it from RAG and context engineering. |
| [From Storage to Experience](https://aclanthology.org/2026.findings-acl.2069/) | 2026 | Paper | long | Organizes agent memory evolution into storage, reflection, and abstraction of experience. |
| [Graph-based Agent Memory: Taxonomy, Techniques, and Applications](https://arxiv.org/pdf/2602.05665) | 2026 | Paper | long | Systematically reviews memory methods, organizes design dimensions, and highlights open research gaps. |
| [Learning to Remember](https://arxiv.org/abs/2610.35089) | 2026 | Paper | long | Surveys nonparametric and parametric memory plus agent evolution across the memory lifecycle. |
| [Memory for Autonomous LLM Agents](https://arxiv.org/abs/2603.07670) | 2026 | Paper | long | Reviews agent memory mechanisms, evaluation, and engineering trade-offs across the write, manage, and read lifecycle. |
| [When Does Prediction Help Planning? A Survey of World Models for Language Agents](http://arxiv.org/abs/2612.51000v1) | 2026 | Paper | long | Recent arXiv memory-related paper; note to be curated by maintainers. |

## 2. 系统与框架（有状态 Agent / 记忆管理）
| 名称 | 年份 | 类型 | Memory Scope | 核心点 |
|---|---:|---|---|---|
| [Khoj](https://github.com/khoj-ai/khoj) | 2024 | Repo | user | 私有 AI 第二大脑，查你的文档和网页；可自托管的个人记忆产品。 |
| [MemoryLLM repo](https://github.com/wangyu-ustc/MemoryLLM) | 2024 | Repo | long | Explicit memory tokens with retrieval-augmented updates. |
| [A-mem](https://github.com/agiresearch/A-mem) | 2025 | Repo | long | Agentic memory pipeline for write/retrieve decisions. |
| [Cognee](https://github.com/topoteretes/cognee) | 2025 | Repo | long | 图加向量记忆平台，ECL 流水线把数据炼成知识图谱。 |
| [Honcho](https://github.com/plastic-labs/honcho) | 2025 | Repo | user | 推理优先的记忆，异步后台推断，长期建模人/群体的画像。 |
| [LangMem](https://github.com/langchain-ai/langmem) | 2025 | Repo | long | LangChain 的记忆 SDK：热路径工具加后台抽取/整合，专配 LangGraph。 |
| [Memobase](https://github.com/memodb-io/memobase) | 2025 | Repo | user | 基于用户画像的聊天机器人长期记忆：从对话里更新画像槽位。 |
| [Memori](https://github.com/MemoriLabs/Memori) | 2025 | Repo | long | Agent 原生、模型无关的记忆基础设施，从执行轨迹抽结构化实体/事件/事实。 |
| [OpenMemory (Mem0 MCP)](https://github.com/mem0ai/mem0-mcp) | 2025 | Repo | user | 把 Mem0 记忆暴露成 MCP 服务，记忆变成共享工具而不是各应用孤岛。 |
| [Supermemory](https://github.com/supermemoryai/supermemory) | 2025 | Repo | user | 很快的记忆/上下文引擎兼应用，可本地跑，用户画像加文档搜索一个 API 搞定。 |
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

## 3. 记忆表征——摘要/笔记
| 名称 | 年份 | 类型 | Memory Scope | 核心点 |
|---|---:|---|---|---|
| [Recurrent Memory Transformer](https://arxiv.org/abs/2207.06881) | 2022 | Paper | long | Maintains recurrent memory states across segments to scale sequence modeling beyond fixed windows. |
| [WebShop](https://arxiv.org/pdf/2207.01206) | 2022 | Paper | short | Investigates memory-aware modeling to improve long-context reasoning, persistence, and adaptation. |
| [ChatDB](https://arxiv.org/abs/2306.03901) | 2023 | Paper | long | 符号化 SQL 记忆：把聊天历史当数据库表用记忆链操作。 |
| [CRITIC](https://arxiv.org/abs/2305.11738) | 2023 | Paper | short | 与工具交互式批评：拿外部证据核对并修正输出。 |
| [ExpeL: LLM Agents Are Experiential Learners](https://arxiv.org/abs/2308.10144) | 2023 | Paper | long | 从过去轨迹提炼可复用经验，放进经验池供以后任务用。 |
| [Generative Agents](https://arxiv.org/abs/2304.03442) | 2023 | Paper | long | Combines observation, reflection, and planning to simulate believable long-term agent behavior. |
| [Generative Agents (repo)](https://github.com/joonspk-research/generative_agents) | 2023 | Repo | long | Smallville 代码：记忆流、反思与规划，模拟可信的人。 |
| [LongMem](https://arxiv.org/abs/2306.07174) | 2023 | Paper | long | Enhances transformers with long-term memory modules for better extrapolation to lengthy contexts. |
| [MemoChat](https://arxiv.org/abs/2308.08239) | 2023 | Paper | long | 把备忘录当显式长期记忆：跨会话写、改、读 memo。 |
| [MemoryBank](https://arxiv.org/abs/2305.10250) | 2023 | Paper | long | 借艾宾浩斯遗忘曲线的记忆库加人格摘要，面向长期陪伴。 |
| [MemWalker](https://arxiv.org/abs/2310.05029) | 2023 | Paper | long | 长文本摘要树，agent 在树上走，找对粒度的那一层。 |
| [Recursively Summarizing Enables Long-Term Dialogue Memory](https://arxiv.org/abs/2308.15022) | 2023 | Paper | long | 递归摘要对话历史；花哨记忆都该先打赢这个简单基线。 |
| [Retroformer](https://arxiv.org/abs/2308.02151) | 2023 | Paper | long | 复盘失败轨迹，把反思存成文字版梯度再重试。 |
| [Self-Refine](https://arxiv.org/abs/2303.17651) | 2023 | Paper | short | 迭代自我反馈精修；对自己草稿与批评的短期工作记忆。 |
| [Voyager](https://arxiv.org/abs/2305.16291) | 2023 | Paper | short | Builds a lifelong skill library in Minecraft using iterative prompting, memory, and automatic curriculum. |
| [WebArena](https://arxiv.org/pdf/2307.13854) | 2023 | Paper | short | Investigates memory-aware modeling to improve long-context reasoning, persistence, and adaptation. |
| [DialSim](https://arxiv.org/pdf/2406.13144) | 2024 | Paper | short | Investigates memory-aware modeling to improve long-context reasoning, persistence, and adaptation. |
| [EM-LLM: Human-inspired Episodic Memory](https://arxiv.org/abs/2407.09450) | 2024 | Paper | long | 按惊讶度/话题切换切情景事件，像海马体一样回忆。 |
| [HOMER](https://arxiv.org/pdf/2404.10308) | 2024 | Paper | short | Investigates memory-aware modeling to improve long-context reasoning, persistence, and adaptation. |
| [LaMP](https://aclanthology.org/2024.acl-long.399.pdf) | 2024 | Paper | short | Investigates memory-aware modeling to improve long-context reasoning, persistence, and adaptation. |
| [Larimar](https://arxiv.org/abs/2403.11901) | 2024 | Paper | long | 情景记忆模块，在潜空间记忆库上选择性读写，不动权重。 |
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

## 4. 记忆表征——向量/检索记忆
| 名称 | 年份 | 类型 | Memory Scope | 核心点 |
|---|---:|---|---|---|
| [FAISS](https://github.com/facebookresearch/faiss) | 2017 | Repo | long | 十亿级相似搜索库，本表一半向量记忆的底座。 |
| [kNN-LM](https://arxiv.org/abs/1911.00172) | 2019 | Paper | long | 语言模型与历史上下文 kNN 插值，不重训就有记忆。 |
| [Milvus](https://github.com/milvus-io/milvus) | 2019 | Repo | long | 云原生向量库，扛超大记忆语料。 |
| [Weaviate](https://github.com/weaviate/weaviate) | 2019 | Repo | long | 带混合搜索与模块的向量库，对象间有类图连接。 |
| [ColBERT](https://arxiv.org/abs/2004.12832) | 2020 | Paper | long | 后期交互检索：token 级记忆匹配，质量速度平衡点至今能打。 |
| [Dense Passage Retrieval (DPR)](https://arxiv.org/abs/2004.04906) | 2020 | Paper | long | 双塔稠密检索，让向量记忆在开放问答里真正可用。 |
| [Fusion-in-Decoder (FiD)](https://arxiv.org/abs/2007.01282) | 2020 | Paper | long | 检索段落分别编码、解码器里融合，经典的多记忆读取法。 |
| [REALM](https://arxiv.org/abs/2002.08909) | 2020 | Paper | long | 检索增强预训练，隐式知识检索器靠反向传播学会。 |
| [Retrieval-Augmented Generation (original RAG)](https://arxiv.org/abs/2005.11401) | 2020 | Paper | long | RAG 原点：参数模型加非参数检索记忆，端到端训练。 |
| [Contriever](https://arxiv.org/abs/2112.09118) | 2021 | Paper | long | 无监督对比检索预训练，零样本记忆搜索也能用。 |
| [pgvector](https://github.com/pgvector/pgvector) | 2021 | Repo | long | Postgres 里的向量搜索，难怪几个记忆系统不用单独向量库。 |
| [Qdrant](https://github.com/qdrant/qdrant) | 2021 | Repo | long | Rust 向量库带载荷过滤，自托管记忆的常见后端。 |
| [RETRO](https://arxiv.org/abs/2112.04426) | 2021 | Paper | long | 检索增强 Transformer，注意力看向万亿 token 数据库里的块。 |
| [SPLADE](https://arxiv.org/abs/2107.05720) | 2021 | Paper | long | 稀疏学习型词面检索，倒排索引上的可解释记忆。 |
| [Atlas](https://arxiv.org/abs/2208.03299) | 2022 | Paper | long | 带检索的少样本学习：小模型加大记忆打赢更大的冻结模型。 |
| [Text Embeddings by Weakly-Supervised Contrastive Pre-training (E5)](https://arxiv.org/abs/2212.03533) | 2022 | Paper | long | E5 向量：很多记忆库背后的主力编码器。 |
| [Chroma](https://github.com/chroma-core/chroma) | 2023 | Repo | long | 面向 LLM 应用的向量库，快速上手记忆的默认选择。 |
| [In-Context Retrieval-Augmented Language Models](https://arxiv.org/abs/2302.00083) | 2023 | Paper | long | 把检索文本拼到冻结模型前面就行，强得让人尴尬的简单基线。 |
| [LanceDB](https://github.com/lancedb/lancedb) | 2023 | Repo | long | 嵌入式多模态向量库，记忆直接住在应用进程里。 |
| [RAGAs](https://arxiv.org/abs/2309.15217) | 2023 | Paper | short | Provides reference-free metrics to evaluate retrieval-augmented generation pipelines end-to-end. |
| [REPLUG](https://arxiv.org/abs/2301.12652) | 2023 | Paper | long | 给黑盒语言模型插检索，检索器靠模型反馈信号调。 |
| [SELF-RAG](https://arxiv.org/abs/2310.11511) | 2023 | Paper | short | Trains models to self-retrieve and self-critique, improving controllability and factual grounding in generation. |
| [Knowing What is Missing: Efficient Conversational Memory via Explicit Evidence-Gap Tracking](https://arxiv.org/abs/2512.20237) | 2025 | Paper | long | Tracks evidence and unresolved gaps to route retrieval, reflection, and answering within compact conversational memory state. |
| [Mem0 paper](https://arxiv.org/abs/2504.19413) | 2025 | Paper | user | Extracts and consolidates salient conversational memories with retrieval and an optional graph representation. |

## 5. 记忆表征——图/知识记忆
| 名称 | 年份 | 类型 | Memory Scope | 核心点 |
|---|---:|---|---|---|
| [GraphRAG](https://arxiv.org/abs/2404.16130) | 2024 | Paper | long | 微软图索引加社区摘要，回答语料级全局问题。 |
| [HippoRAG](https://arxiv.org/abs/2405.14831) | 2024 | Paper | long | 海马体启发：LLM 建知识图加个性化 PageRank 做多跳回忆。 |
| [LightRAG](https://arxiv.org/abs/2410.05779) | 2024 | Paper | long | 双层图加向量检索，增量更新比 GraphRAG 便宜。 |
| [MemoRAG](https://arxiv.org/abs/2409.05591) | 2024 | Paper | long | 记忆启发 RAG：全局记忆模型先拟线索，再引导检索。 |
| [RAPTOR](https://arxiv.org/abs/2401.18059) | 2024 | Paper | long | 递归聚类加摘要树，多抽象层级检索。 |
| [A-MEM: Agentic Memory for LLM Agents](https://arxiv.org/abs/2502.12110) | 2025 | Paper | long | Builds interconnected memory notes with contextual attributes and evolving links. |
| [HippoRAG 2](https://arxiv.org/abs/2502.14802) | 2025 | Paper | long | 给 HippoRAG 图记忆加段落节点与更深上下文整合。 |
| [MiniRAG](https://arxiv.org/abs/2501.06713) | 2025 | Paper | long | 轻量图 RAG，小模型在端侧也能跑。 |
| [Zep: A Temporal Knowledge Graph Architecture for Agent Memory](https://arxiv.org/abs/2501.13956) | 2025 | Paper | long | Integrates conversation and business data into a temporal graph that preserves evolving relationships. |
| [Understanding State Tracking in Multimodal LLMs: A Study of Final-State Sufficiency in Graph Reasoning](http://arxiv.org/abs/2612.51111v1) | 2026 | Paper | long | Recent arXiv memory-related paper; note to be curated by maintainers. |
| [Graphiti](https://github.com/getzep/graphiti) | Unknown | Repo | long | Builds continuously updated temporal knowledge graphs for agent memory. |

## 6. 记忆表征——混合/层级
| 名称 | 年份 | 类型 | Memory Scope | 核心点 |
|---|---:|---|---|---|
| [Memory Networks](https://arxiv.org/abs/1410.3916) | 2014 | Paper | long | 显式记忆组件加存储事实推理，Transformer 之前的时代。 |
| [Neural Turing Machines](https://arxiv.org/abs/1410.5401) | 2014 | Paper | long | 可微外部记忆加读写头，可学习记忆的起点。 |
| [End-To-End Memory Networks](https://arxiv.org/abs/1503.08895) | 2015 | Paper | long | 记忆槽多跳注意力，端到端训练。 |
| [Differentiable Neural Computer](https://arxiv.org/abs/1610.08601) | 2016 | Paper | long | 放大版 NTM：动态记忆分配加时序链接。 |
| [Key-Value Memory Networks](https://arxiv.org/abs/1606.03126) | 2016 | Paper | long | 键寻址与值内容分离，KV 记忆库的祖先。 |
| [Compressive Transformers](https://arxiv.org/abs/1911.05507) | 2019 | Paper | long | 旧激活压缩成更粗的记忆，而不是直接扔掉。 |
| [Transformer-XL](https://arxiv.org/abs/1901.02860) | 2019 | Paper | long | 段间循环传递隐状态记忆，长上下文技巧的祖先。 |
| [BigBird](https://arxiv.org/abs/2007.14062) | 2020 | Paper | long | 稀疏注意力（局部+全局+随机），附图灵完备论证。 |
| [Longformer](https://arxiv.org/abs/2004.05150) | 2020 | Paper | long | 滑动窗口加全局注意力处理长文档。 |
| [Memorizing Transformers](https://arxiv.org/abs/2203.08913) | 2022 | Paper | long | 对过去激活做 kNN 记忆，近似检索把上下文扩到 65k+。 |
| [AutoGen](https://arxiv.org/abs/2308.08155) | 2023 | Paper | long | 多 agent 对话，共享聊天历史就是集体记忆。 |
| [LongNet](https://arxiv.org/abs/2307.02486) | 2023 | Paper | long | 膨胀注意力，原理上把上下文扩到十亿 token。 |
| [Mamba](https://arxiv.org/abs/2312.00752) | 2023 | Paper | long | 选择性状态空间模型：线性时间序列记忆，内容门控。 |
| [MemGPT](https://arxiv.org/abs/2310.08560) | 2023 | Paper | long | Introduces virtual memory-style paging to extend LLM context with persistent long-term memory. |
| [RetNet](https://arxiv.org/abs/2307.08621) | 2023 | Paper | long | Retention 机制：并行训练、循环推理、分块长记忆。 |
| [RWKV](https://arxiv.org/abs/2305.13048) | 2023 | Paper | long | RNN 与 Transformer 混合，常量大小状态记忆加并行训练。 |
| [Infini-attention](https://arxiv.org/abs/2404.07143) | 2024 | Paper | long | 注意力内压缩记忆，有界计算处理无限长上下文。 |
| [Test-Time Training (TTT)](https://arxiv.org/abs/2407.04620) | 2024 | Paper | long | 隐状态本身是测试时梯度更新的模型，在线学习的记忆。 |
| [Hindsight paper](https://arxiv.org/abs/2512.12818) | 2025 | Paper | long | Separates facts, experiences, entity summaries, and beliefs through retain, recall, and reflect operations. |
| [MemOS](https://arxiv.org/abs/2507.03724) | 2025 | Paper | long | Introduces an operating-system abstraction for managing multiple memory representations and their lifecycles. |
| [MIRAS](https://arxiv.org/abs/2504.13173) | 2025 | Paper | long | 把序列模型统一成联想记忆：保留门加记忆偏置。 |
| [Titans](https://arxiv.org/abs/2501.00663) | 2025 | Paper | long | 神经长期记忆模块，测试时学习记忆，惊讶度门控写入。 |
| [Agent Zero Memory: Provenance-Aware Long-Term Memory for LLM Agents](https://arxiv.org/abs/2608.29606) | 2026 | Paper | long | Combines episodic timelines, entity graphs, and citation-grounded hierarchical documents with routed retrieval. |
| [EverMemOS](https://arxiv.org/abs/2601.02163) | 2026 | Paper | long | Converts dialogue streams into episodic memory cells and organizes them for long-horizon reasoning. |
| [Long-Term Agent Memory through Complementary Curation and Consolidation](https://arxiv.org/abs/2610.39790) | 2026 | Paper | long | Combines episodic and relational memory with consolidation for long-horizon dialogue. |
| [MMMem](https://arxiv.org/abs/2611.30287) | 2026 | Paper | long | Consolidates source-linked text, image, and document evidence into reusable task-specific multimodal experience. |

## 7. 写入 / 更新 / 遗忘
| 名称 | 年份 | 类型 | Memory Scope | 核心点 |
|---|---:|---|---|---|
| [Elastic Weight Consolidation (EWC)](https://arxiv.org/abs/1612.00796) | 2016 | Paper | long | 惩罚移动对旧任务重要的权重，参数空间的遗忘控制。 |
| [iCaRL](https://arxiv.org/abs/1611.07725) | 2016 | Paper | long | 样本排练加最近均值分类，做类别增量学习。 |
| [Gradient Episodic Memory (GEM)](https://arxiv.org/abs/1706.08840) | 2017 | Paper | long | 过去任务的情景记忆约束持续学习的梯度更新。 |
| [Extracting Training Data from LLMs](https://arxiv.org/abs/2012.07805) | 2020 | Paper | long | 记忆可被提取出来，所以记忆系统需要隐私与删除设计。 |
| [Deduplicating Training Data Makes LMs Better](https://arxiv.org/abs/2107.06499) | 2021 | Paper | long | 去重减少记忆化又提质量，写入侧卫生很重要。 |
| [AutoCompressor](https://arxiv.org/abs/2305.14788) | 2023 | Paper | long | 摘要向量当软记忆跨段传递，端到端训练。 |
| [Gist Tokens](https://arxiv.org/abs/2304.08467) | 2023 | Paper | short | 把指令压成 gist token，跨查询复用。 |
| [H2O: Heavy-Hitter Oracle](https://arxiv.org/abs/2306.14048) | 2023 | Paper | short | 按累积注意力淘汰 KV 缓存：留重头，忘其余。 |
| [In-context Autoencoder (ICAE)](https://arxiv.org/abs/2307.06945) | 2023 | Paper | short | 把长上下文压进几个记忆槽，模型以此为条件。 |
| [LLMLingua](https://arxiv.org/abs/2310.05736) | 2023 | Paper | short | 按困惑度压缩提示：留有信息的 token，扔其余。 |
| [LongLLMLingua](https://arxiv.org/abs/2310.06839) | 2023 | Paper | short | 问题感知压缩，顺带修中间遗忘的排序问题。 |
| [Prompt Cache](https://arxiv.org/abs/2311.04934) | 2023 | Paper | short | 可复用的预计算注意力状态，配反复出现的提示模块。 |
| [Reflexion](https://arxiv.org/abs/2303.11366) | 2023 | Paper | short | Improves agents via verbal self-reflection that updates future decision-making without weight updates. |
| [RET-LLM: read-write memory](https://arxiv.org/abs/2305.14322) | 2023 | Paper | long | Adds explicit read-write external memory to improve long-context reasoning and factual consistency. |
| [Scalable Extraction of Training Data](https://arxiv.org/abs/2311.17035) | 2023 | Paper | long | 发散攻击从对齐模型里挖出多得多的记忆文本。 |
| [Selective Context](https://arxiv.org/abs/2310.06201) | 2023 | Paper | short | 剪掉低自信息 token，质量损失很小。 |
| [SGLang / RadixAttention](https://arxiv.org/abs/2312.07104) | 2023 | Paper | short | 基数树 KV 缓存跨请求共享，系统级前缀记忆。 |
| [StreamingLLM](https://arxiv.org/abs/2309.17453) | 2023 | Paper | short | 注意力汇加滑动窗口，固定 KV 缓存无限流式生成。 |
| [CacheBlend](https://arxiv.org/abs/2405.16444) | 2024 | Paper | short | 融合多个检索块的缓存 KV，选择性重算。 |
| [LLMLingua-2](https://arxiv.org/abs/2403.12968) | 2024 | Paper | short | 蒸馏 token 分类器，快速忠实压缩提示。 |
| [MUSE: Machine Unlearning Six-Way Evaluation](https://arxiv.org/abs/2407.06460) | 2024 | Paper | long | 六维遗忘评测：逐字/知识遗忘对效用与隐私泄漏。 |
| [SnapKV](https://arxiv.org/abs/2404.14469) | 2024 | Paper | short | 生成前用观察窗口投票决定留哪些 KV 位置。 |
| [TOFU: Task of Fictitious Unlearning](https://arxiv.org/abs/2401.06121) | 2024 | Paper | long | 让模型按需忘掉虚构作者的遗忘基准。 |
| [xRAG](https://arxiv.org/abs/2405.13792) | 2024 | Paper | short | 一篇检索文档压成一个向量 token 喂给模型。 |
| [Memory-R1](https://arxiv.org/abs/2508.19828) | 2025 | Paper | long | Uses reinforcement learning to train agents to manage and exploit external memories. |
| [AgeMem](https://arxiv.org/abs/2601.01885) | 2026 | Paper | long | Learns unified short-term and long-term memory management through explicit tool actions. |
| [Forgetting Is the Easy Part: What Continual Learning Actually Requires, from Corrections to Shared Memory](http://arxiv.org/abs/2612.51095v1) | 2026 | Paper | long | Recent arXiv memory-related paper; note to be curated by maintainers. |
| [MEMOIR](https://arxiv.org/abs/2611.07631) | 2026 | Paper | long | Screens memory merges for evidence preservation and revises retrieval priorities using answer attribution. |
| [Memory as a Controlled Process: Learned Adaptive Memory Management for LLM Agents](https://arxiv.org/abs/2607.13591) | 2026 | Paper | long | Learns backend-agnostic memory retrieval and consolidation policies online using contextual bandits and task feedback. |
| [MemRefine](https://arxiv.org/abs/2606.13177) | 2026 | Paper | long | Uses an LLM judge to merge, delete, or preserve memories under a fixed storage budget. |
| [The Epistemics of Agent Memory](https://arxiv.org/abs/2609.33013) | 2026 | Paper | long | Studies consolidation decisions and evaluates when experience should be abstracted under token constraints. |
| [WorldRW: Consistent Long-Range World Generation by Learning to Read and Write an Online 3D Gaussian Scene](http://arxiv.org/abs/2612.51184v1) | 2026 | Paper | long | Recent arXiv memory-related paper; note to be curated by maintainers. |

## 8. 基准与评测
| 名称 | 年份 | 类型 | Memory Scope | 核心点 |
|---|---:|---|---|---|
| [BEIR](https://arxiv.org/abs/2104.08663) | 2021 | Benchmark | short | Seed-curated memory resource for LLM/agent memory workflows. |
| [MTEB](https://arxiv.org/abs/2210.07316) | 2022 | Benchmark | short | Seed-curated memory resource for LLM/agent memory workflows. |
| [SCROLLS](https://arxiv.org/abs/2201.03533) | 2022 | Paper | long | 标准化长文档基准套件（摘要、问答、推理）。 |
| [AgentBench](https://arxiv.org/abs/2308.03688) | 2023 | Benchmark | long | 多环境 agent 基准，长程任务同时压测记忆与规划。 |
| [GAIA](https://arxiv.org/abs/2311.12983) | 2023 | Benchmark | long | 通用助手问题，需要工具、浏览与多步状态跟踪。 |
| [L-Eval](https://arxiv.org/abs/2307.11088) | 2023 | Paper | long | 长上下文评测套件，20 个任务统一指标。 |
| [LongBench](https://arxiv.org/abs/2308.14508) | 2023 | Benchmark | long | Defines evaluation settings and metrics for long-horizon memory, retrieval quality, and consistency. |
| [Lost in the Middle](https://arxiv.org/abs/2307.03172) | 2023 | Paper | short | 模型忽视上下文中间信息，每个记忆评测都该测的位置失效。 |
| [Mind2Web](https://arxiv.org/abs/2306.06070) | 2023 | Benchmark | long | 真实网站上的 web agent 基准，页面历史就是工作记忆。 |
| [SWE-bench](https://arxiv.org/abs/2310.06770) | 2023 | Benchmark | long | 真实 GitHub issue，考代码库记忆与长程编辑。 |
| [ZeroSCROLLS](https://arxiv.org/abs/2305.14196) | 2023 | Paper | long | SCROLLS 任务的零样本长文本理解基准。 |
| [AppWorld](https://arxiv.org/abs/2407.18901) | 2024 | Benchmark | long | 模拟应用生态，任务跨应用且状态持久。 |
| [BABILong](https://arxiv.org/pdf/2406.10149) | 2024 | Benchmark | long | Presents mechanisms for persistent agent memory across tasks, sessions, or long-horizon workflows. |
| [HELMET](https://arxiv.org/abs/2410.02694) | 2024 | Benchmark | long | 128k 长上下文评测：回忆、RAG、重排、引用与摘要全覆盖。 |
| [InfiniteBench](https://arxiv.org/abs/2402.13718) | 2024 | Paper | long | 十万 token 以上任务：超长输入上的检索、问答、数学与代码。 |
| [L-CiteEval](https://arxiv.org/pdf/2410.02115) | 2024 | Benchmark | short | Seed-curated memory resource for LLM/agent memory workflows. |
| [LOCOMO](https://aclanthology.org/2024.acl-long.747.pdf) | 2024 | Benchmark | short | Seed-curated memory resource for LLM/agent memory workflows. |
| [LongBench V2](https://arxiv.org/pdf/2412.15204) | 2024 | Benchmark | long | Defines evaluation settings and metrics for long-horizon memory, retrieval quality, and consistency. |
| [LongMemEval](https://arxiv.org/pdf/2410.10813) | 2024 | Benchmark | long | Seed-curated memory resource for LLM/agent memory workflows. |
| [MADial-Bench](https://arxiv.org/abs/2409.15240) | 2024 | Benchmark | short | Defines evaluation settings and metrics for long-horizon memory, retrieval quality, and consistency. |
| [OSWorld](https://arxiv.org/abs/2404.07972) | 2024 | Benchmark | long | 真实桌面任务，agent 必须记住文件、设置与前序步骤。 |
| [RULER](https://arxiv.org/pdf/2404.06654) | 2024 | Benchmark | short | Investigates memory-aware modeling to improve long-context reasoning, persistence, and adaptation. |
| [tau-bench](https://arxiv.org/abs/2406.12045) | 2024 | Benchmark | long | 工具-agent-用户交互基准，带数据库状态校验。 |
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

## 9. 数据集
| 名称 | 年份 | 类型 | Memory Scope | 核心点 |
|---|---:|---|---|---|
| [NarrativeQA](https://arxiv.org/abs/1712.07040) | 2017 | Dataset | long | 整本书/电影问答，长文档记忆问答。 |
| [EmpatheticDialogues](https://arxiv.org/abs/1811.00207) | 2018 | Dataset | user | 情绪 grounded 对话，情感状态即对话记忆。 |
| [HotpotQA](https://aclanthology.org/D18-1259.pdf) | 2018 | Dataset | short | Seed-curated memory resource for LLM/agent memory workflows. |
| [MultiWOZ](https://arxiv.org/abs/1810.00278) | 2018 | Dataset | short | 多领域任务对话，跨轮跟踪信念状态。 |
| [PersonaChat](https://arxiv.org/abs/1801.07243) | 2018 | Dataset | user | 人格条件闲聊，记住自己是谁就是任务。 |
| [Wizard of Wikipedia](https://arxiv.org/abs/1811.01241) | 2018 | Dataset | long | 知识 grounded 对话，检索句充当外部记忆。 |
| [SAMSum](https://arxiv.org/abs/1911.12237) | 2019 | Dataset | short | 聊天式对话摘要，把聊天压成记忆笔记。 |
| [Blended Skill Talk](https://arxiv.org/abs/2004.08449) | 2020 | Dataset | user | 一个对话数据集融合人格、共情与知识技能。 |
| [DialogSum](https://arxiv.org/abs/2109.01694) | 2021 | Dataset | short | 真实生活对话摘要带话题标签。 |
| [Multi-Session Chat (MSC) / Beyond Goldfish Memory](https://arxiv.org/abs/2108.07267) | 2021 | Dataset | long | 多会话对话数据集带人格摘要，经典的长期聊天记忆数据。 |
| [MuSiQue](https://arxiv.org/abs/2108.00573) | 2021 | Dataset | short | Seed-curated memory resource for LLM/agent memory workflows. |
| [Qasper](https://arxiv.org/abs/2105.03011) | 2021 | Dataset | long | NLP 论文问答带证据片段，有出处的文档记忆。 |
| [QuALITY](https://arxiv.org/abs/2112.08608) | 2021 | Dataset | short | Seed-curated memory resource for LLM/agent memory workflows. |
| [MemDaily (MemSim)](https://arxiv.org/pdf/2409.20163) | 2024 | Dataset | user | Synthetic daily-life interactions and question-answer pairs generated by a Bayesian simulator for personal assistant memory. |
| [PerLTQA](https://aclanthology.org/2024.sighan-1.18.pdf) | 2024 | Dataset | short | Seed-curated memory resource for LLM/agent memory workflows. |
| [Natural Questions](https://ai.google.com/research/NaturalQuestions) | Unknown | Dataset | short | Seed-curated memory resource for LLM/agent memory workflows. |
| [TriviaQA](http://nlp.cs.washington.edu/triviaqa/) | Unknown | Dataset | short | Seed-curated memory resource for LLM/agent memory workflows. |

## 10. 相关 Awesome 列表
| 名称 | 年份 | 类型 | Memory Scope | 核心点 |
|---|---:|---|---|---|
| [Awesome LLM Apps (Shubhamsaboo)](https://github.com/Shubhamsaboo/awesome-llm-apps) | 2024 | Repo | long | 可运行的 LLM 应用集（agent 与 RAG），记忆功能常在这里演示。 |
| [Awesome AI Agents (NipunaRanasinghe)](https://github.com/NipunaRanasinghe/awesome-ai-agents) | 2025 | Repo | long | Agent 框架/工具列表，有专门的 Memory 章节。 |
| [Awesome Agent Infrastructure (Backblaze)](https://github.com/backblaze-labs/awesome-agent-infrastructure) | 2026 | Repo | long | Agent 基础设施列表：记忆库、向量库、沙箱、MCP、可观测与评测。 |
| [Awesome Agentic Memory (Anandesh-Sharma)](https://github.com/Anandesh-Sharma/awesome-agentic-memory) | 2026 | Repo | long | 同题材记忆列表，含分类法、框架与基准争议说明。 |
| [Awesome AI Agents (aloth)](https://github.com/aloth/awesome-ai-agents) | 2026 | Repo | long | 精选 agent 框架、平台、论文与资源，贡献规则严格。 |
| [Awesome AI Memory Systems (awelist)](https://github.com/awelist/awesome-ai-memory-systems) | 2026 | Repo | long | 记忆框架、向量库、上下文管理与个性化资源。 |

## FAQ
- **这个列表保证质量或安全性吗？** 不保证。这是 best-effort 的持续维护型整理。
- **如何新增条目？** 在 `data/entries.yaml` 加条目（含英文 `key_idea` 与中文 `key_idea_zh`），README 由 `scripts/build_readme.py` 生成，不要直接改 README。

## 参与贡献
见 [CONTRIBUTING.md](CONTRIBUTING.md)

## License
[CC0 1.0 Universal](LICENSE)——公有领域奉献，可自由复制、改编与复用。