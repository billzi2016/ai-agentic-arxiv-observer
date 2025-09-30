# 2025-09-29 · cs.CL · Part 1/1

> 论文数：104 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑09‑29  **cs.CL** 当日研究动态报告  
（共 104 篇论文，全文基于摘要撰写，未进行任何推断或虚构）

---

## 1. 本日研究热点概览  

| 热点方向 | 涉及论文（序号） | 主要关注点 |
|--------|-------------------|-----------|
| **大模型推理与思维表征** | 1‑3, 9, 12, 15, 28‑30, 35, 45, 48, 57, 66, 71, 89, 92 | 用**LOT**、**Task Vectors**、**Task Subspace Logit Attribution** 等方法揭示不同模型的推理路径、任务学习机制以及思维差异；针对数学/代码/科学任务的**推理能力评估**（BeyondBench、ScenarioBench）以及**思维风格迁移**的实验。 |
| **检索增强 / 工具使用** | 4, 7, 22, 24, 28, 31, 34, 41, 52, 71, 82, 87 | 通过 **RAG‑GUI**、**AceSearcher**、**Speculative Verification**、**Agentar‑Scale‑SQL**、**InfoAgent** 等框架，让 LLM 在 **检索、搜索、工具调用** 中实现更高效、可解释的交互；并提供 **插件式**、**自监督微调**、**强化学习** 等多种训练手段。 |
| **多模态 & 视觉‑语言** | 14, 21, 36, 66, 96 | 关注 **Visual‑RAG**、**Multimodal Emotion Reasoning**、**Aspect‑Image Gated Fusion**、**Vision‑Language Dyslexia模拟**等，探索视觉信息在生成、情感识别及知识提取中的作用。 |
| **安全、可信、价值对齐** | 5, 8, 20, 26, 34, 38, 42, 44, 51, 55, 62, 68, 71, 84, 86, 99, 101 | 通过 **MedIRT**、**Linguistic Confidence (LC)**、**Intrinsic vs Prompted Values**、**HarmMetric Eval**、**Self‑Sanitize**、**KnowGuard**、**AdaDetectGPT** 等方法，对 **医疗能力、置信度标注、价值表达、危害检测、隐私泄露、危机交互**等进行量化评估与机制分析。 |
| **高效推理、加速解码** | 22, 31, 45, 47, 57, 71, 81, 84, 85, 112?（实际31） | 关注 **Speculative Decoding (SD)**、**Tree‑Style Branching**、**ProxyAttn**、**Sparse‑Attention**、**Learn2PD** 等，旨在降低 **GPU 计算/内存成本** 的同时保持或提升生成质量。 |
| **多语言 & 跨语言** | 23, 29, 75, 90, 93 | 通过 **AlignX**、**MultiSpider 2.0**、**SOBACO**、**HiKE**、**PB‑RLSVR** 等，提升 LLM 在 **低资源语言、代码切换、多语言检索** 等场景的表现与公平性。 |
| **新基准、评测框架** | 9, 10, 30, 31, 33, 38, 41, 46, 50, 53, 58, 67, 71, 74, 78, 85, 92, 97, 104 | 设计 **BeyondBench**、**ScenarioBench**、**CDT**、**Text‑to‑Text Alignment**、**SPECTRA**、**SimuHome**、**MoVa**、**Q‑Mirror**、**Hyperdimensional Probe**、**Memory‑ShareKV**、**BOE‑XSUM**、**From Faithfulness to Correctness**、**DINCO**、**RFG**、**Hierarchical Knowledge Extraction** 等，提供 **去污染、可解释、细粒度** 的评测手段。 |
| **知识编辑 & 记忆** | 36, 53, 64, 70, 71, 89, 95, 102 | **SUIT**、**SemShareKV**、**Circuit Distillation**、**DataMind**、**jina‑reranker‑v3**、**Hallucination 正常化**、**Hierarchical Memory** 等，探讨 **细粒度知识更新、缓存复用、蒸馏机制**。 |
| **自监督、强化学习、元学习** | 2, 13, 25, 46, 49, 52, 56, 61, 76, 84, 86, 101 | **TSLA / Task Subspace Logit Attribution**、**MetaTuner**、**Reinforcement Mid‑Training (RMT)**、**Socratic‑Zero**、**SeaPO**、**DiaCDM**、**Metaphor Detection**、**MAQuE**、**Paired by the Teacher**、**ConflictScope**、**Emotion‑Aware TTS**、**How Training Data Shapes Knowledge Use**。 |
| **生成式 & 表示学习** | 16, 18, 20, 24, 27, 32, 43, 65, 70, 81, 90, 95 | **GIRCSE**、**DiffuGuard**、**Dual‑Mechanisms of Value Expression**、**Curriculum + Simplification**、**LLaDA‑MoE**、**Bias vs Cultural Commonsense**、**Unlearning Dilemma**、**DiDi‑Instruct**、**DataMind**、**Learn2PD**、**Whisper Sub‑token Probe**、**PDP**。 |

> **总体趋势**：  
> 1. **思维可解释化** 成为主流——从 **LOT**、**Task Vectors** 到 **Attention‑Head‑级别分析**，研究者尝试用自然语言描述模型内部推理路径。  
> 2. **检索/工具增强** 与 **自监督生成** 结合更紧密，**AceSearcher**、**InfoAgent** 等展示 **Co‑Play / 反复自我改进** 的新范式。  
> 3. **安全/价值评估** 越来越细粒度，出现 **语言不确定性表达（LC）**、**价值向量/神经元分析**、**多语言偏见测评**等新方法。  
> 4. **高效推理** 方向从 **Speculative Decoding** 向 **Learn2PD、ProxyAttn、DiDi‑Instruct** 多样化演进，关注 **GPU/内存占用 vs 质量** 的平衡。  
> 5. **新基准** 通过 **算法生成、去污染、可解释 trace** 等手段，提高评测的 **真实性** 与 **可重复性**。  
> 6. **知识编辑/记忆** 研究把 **低维子空间**、**KV‑Cache 共享**、**电路蒸馏** 等技术引入 LLM，形成 **“记忆‑编辑”** 的新生态。  

---

## 2. 重点方向详细解读  

### 2.1 大模型推理与思维表征  

| 论文 | 核心贡献 | 方法亮点 | 实验任务 / 数据 | 关键发现 |
|------|----------|----------|------------------|----------|
| **[1] LOT** | 首次用生成式语言模型 **LLM‑proposed Open Taxonomy (LOT)** 对两模型的推理轨迹进行自然语言对比，得到 **可读思维分类树**。 | 1) 生成式对比 2) 基于特征分布的 LRM 判别模型 3) 通过 **思维对齐** 改进小模型性能。 | 12 个开源 LRMs，数学‑科学‑编码任务 (GPQA、等)。 | 80‑100 % 的模型区分准确率；对齐小模型推理风格可提升 3.3‑5.7 % 召回。 |
| **[2] TSLA** | 将 **Task Recognition (TR)** 与 **Task Learning (TL)** 视角统一进 **Task Subspace Logit Attribution (TSLA)**，定位专门负责两子任务的 **attention heads**。 | 1) 头部归因 2) 几何分析‑隐藏状态子空间对齐 3) 兼容 **induction heads** 与 **task vectors**。 | 多任务 ICL，包含算数、常识、代码。 | 证实 TR‑head 与 TL‑head **独立且互补**，可通过头部微调实现任务解耦。 |
| **[3] LTV** | 直接 **训练 Learned Task Vectors**（LTV），克服了传统 **Task Vector** 抽取的繁琐。 | 1) LTV 可在 **任意层、位置** 注入 2) 机制分析显示 **OV (output‑value) 电路** 受少数 “key heads” 控制。 | 多任务 ICL，数学‑代码‑语言理解。 | LTV 在 **注意头线性化** 上表现更好；低层 TV 通过 **旋转** 对齐子空间，高层 TV 主导 **幅度 scaling**。 |
| **[9] BeyondBench** | 通过 **算法生成** 的 44+ 任务（10⁵⁵‑级实例）实现 **不受污染** 的推理评测。 | 1) 生成式问题空间 2) 三层难度（Easy/Medium/Hard） 3) 自动验证解。 | 101 模型（0.5B‑141B），包括 Gemini‑2.5‑pro、Llama‑3.3‑70B、Qwen2.5‑72B。 | 随难度提升表现急剧下降；**无工具** 情况下降更明显，表明模型仍依赖 **记忆回溯** 而非真正推理。 |
| **[30] CDT** | 提出 **Cognition‑Domain‑Task (CDT)** 框架，用 **Cattell‑Horn‑Carroll** 认知理论把模型能力系统化。 | 1) 多维认知维度 2) 能力指标可 **数据挑选** 与 **下游表现** 关联。 | 通过 **能力测评** 与 **数据选择** 两大实验验证。 | CDT 评分与下游任务表现高度相关，可用于 **高效数据筛选**。 |
| **[35] GRPO‑Tree‑Branching** | 从 **方差** 视角证明 **答案层级分支**（而非思考层级）是 **思维优势估计** 必要的机制。 | 使用 **多元 δ‑法** 推导方差上界，实验覆盖 **数学、视觉** 多模态任务。 | 多模型实验验证 **答案‑层分支** 能显著提升 **优化稳定性** 与 **训练效率**。 |
| **[45] MemGen** | 首创 **生成式记忆 (Generative Latent Memory)**，实现记忆与推理的 **循环耦合**。 | 记忆触发器 + 记忆编织器；生成 **潜在 token 序列** 作为机器本体记忆。 | 8 项基准，包括规划、推理、问答。 | 在无需显式监督下，模型自发形成 **规划、过程、工作记忆**，性能提升最高 **38.22 %**。 |
| **[48] LatentEvolve** | 受 **CLS (Complementary Learning System)** 启发的 **自进化 TTS**，昼夜两阶段 **潜在检索/巩固**。 | 1) **Daytime scaling**：检索历史潜在表征 2) **Nighttime scaling**：巩固经验。 | 8 任务，5 种模型骨干。 | 超越已有 TTS 方法，跨域、跨模型 **提升最高 13.33 %**。 |
| **[57] Computation‑Space Expansion** | 研究 **在推理阶段插入 filler tokens**（即扩展计算空间）对不同规模模型的影响。 | 系统寻找 **最佳 token 类型、数量、插入位置**；分析 **注意力图**。 | 各尺寸模型（1.7B‑32B），开域 QA 与数学任务。 | 插入 **Answer 前** 的 filler 带来最多 **12.37 %** 性能提升，尤其在小模型上效果显著。 |
| **[71] jina‑reranker‑v3** | 引入 **Last‑but‑Not‑Late Interaction** 将 **查询-候选文档** 放在同一窗口进行因果注意力。 | 兼顾 **高效预编码** 与 **丰富交互**。 | 多语言检索 BEIR，0.6B 参数。 | 在 **61.94 nDCG@10** 上创下新记录，显著优于同等规模模型。 |
| **[92] DINCO** | 用 **自生成干扰项** 归一化语言模型的 **口头置信度**，显著提升校准度。 | 1) 多 distractor 生成 2) 归一化 “verbalized confidence”。 | 多任务 QA，比较 self‑consistency。 | 10 次推理即可超越 100 次 self‑consistency 的校准效果。 |

> **概括**：本方向呈现 **“从宏观统计 → 微观机制 → 可操作干预”** 的完整链路。研究者不仅 **诊断** 不同模型的思维风格，还 **通过对齐、注入向量、记忆/自我反思** 实现 **性能提升**，并配合 **无污染评测**（BeyondBench）保证结论可靠。

---

### 2.2 检索增强、工具调用与自治 Agent  

| 论文 | 核心贡献 | 方法亮点 | 实验场景 |
|------|----------|----------|----------|
| **[4] RAG‑GUI** | 首个 **推理时使用 Web 教程** 的轻量 VLM，作为 **plug‑in** 提升 GUI 任务。 | Warm‑start SFT → Self‑guided Rejection Sampling Finetuning (RSF)；模型无关的 **插件式** 接口。 | 3 类 GUI 任务，提升 2.6‑13.3 %（两种模型规模）。 |
| **[7] AceSearcher** | **Self‑Play** 框架，LLM 同时担任 **分解器** 与 **求解器**，配合 **强化学习** 优化最终答案准确率。 | 1) 监督微调多任务混合 2) 强化学习从 **答案准确率** 直接回传梯度。 | 10 数据集，3 类推理，平均 **Exact Match +7.6 %**；1.5B‑32B 参数均表现优异。 |
| **[22] Speculative Verification (SV)** | 在 **Speculative Decoding (SD)** 基础上加入 **Companion Model** 预测 **草稿‑目标对
