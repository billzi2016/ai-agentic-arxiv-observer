# 2026-04-06 · cs.CL · Part 1/1

> 论文数：60 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2026‑04‑06 cs.CL 每日研究动态报告  
**全文基于当天 60 篇论文的标题与摘要撰写，力求完整呈现每篇工作的核心贡献、方法要点、实验场景与评测对象。未出现的信息绝不推断。**  

---

## 一、热点方向概览

| 序号 | 主题 | 涉及论文（示例） |
|------|------|-------------------|
| 1 | **LLM Agent 与 Skill/Policy 路由** | 1、5、26、46 |
| 2 | **多轮/增量推理与诊断** | 2、34 |
| 3 | **检索增强生成（RAG）与长文档问答** | 3、4、8、20、23、43、58 |
| 4 | **可解释/可控生成** | 9、12、29、31、32、33、38、49、52、55、59 |
| 5 | **多语言与跨语言评测** | 2、8、12、19、41、45、48 |
| 6 | **法学/政策/规则推理** | 8、24、29、44 |
| 7 | **视觉‑语言及视频推理** | 6、7、16 |
| 8 | **医学/健康相关安全** | 2、37、30、50 |
| 9 **大模型训练、效率与资源** | 42、51、57、60 |
| 10 **事实性、幻觉与可靠性** | 23、27、28、31、55、63 |
| 11 **语言模型记忆、压缩与表征** | 4、10、38、41 |
| 12 **新型数据/基准构建** | 2、8、14、15、18、21、28、44、46、54 |

> **总体趋势**：  
- **从“模型本体”向“模型+工具/策略”迁移**：Skill 库、Policy 路由、检索图谱、动机‑奖励强化等层层叠加，显著提升特定任务的可解释性与可控性。  
- **评测向真实交互、时间演化、跨语言、多模态迁移扩展**，如 MINT、LiveFact、Agent‑as‑Judge 多语言本地化、视频‑LLM STEER。  
- **资源瓶颈驱动系统层面创新**：MegaTrain、Fast Superword Tokenizer、TriAttention、Token‑to‑Mask Remasking 等，力图在算力受限的场景下仍能训练/推理 100B+ 参数模型。  
- **安全/伦理议题细化**：从通用 jailbreak 防御到专业场景（心理咨询、医学问答）的对抗测试，出现了细粒度的“暗模式”“框架攻击”分析。  

下面分别展开每个热点方向的 **代表性工作**、**技术亮点** 与 **潜在影响**，并在每篇论文后给出简要的 “一行摘要”。  

---

## 二、代表性工作详解

### 1. LLM Agent 与 Skill / Policy 路由

| 编号 | 题目 | 贡献要点 |
|------|------|----------|
| **[1]** | *How Well Do Agentic Skills Work in the Wild* | - 首次在 **34k** 真实技能库上评估 LLM Agent 检索‑使用；<br>- 随着检索难度升高，收益快速衰减，接近 **无‑skill** 基线；<br>- 提出 **查询‑特定** 与 **查询‑无关** 两类 **Skill Refinement**，前者在相关度不错的技能上显著恢复性能；<br>- 在 **Terminal‑Bench 2.0** 中使 Claude Opus 4.6 的通过率从 **57.7% → 65.5%**。 |
| **[5]** | *How Alignment Routes: Localizing, Scaling, and Controlling Policy Circuits* | - 在对齐训练的 LM 中定位 **Policy Routing**：一个中层 **Attention Gate** 检测危险内容并触发 **Amplifier Heads**；<br>- 通过 **interchange‑screening** 与 **knockout‑cascade** 证明该门在 **<1%** 输出 DLA 中必不可少；<br>- 规模放大时出现 **Head Band**（跨层多头集合），传统 **per‑head ablation** 失效；<br>- 调节 Gate 激活即可在 **拒绝 ↔ 规避 ↔ 事实回答** 之间平滑切换，验证安全能力是**路由**而非消除。 |
| **[26]** | *SkillX: Automatically Constructing Skill Knowledge Bases for Agents* | - 自动化 **Skill Knowledge Base**（SkillKB）构建框架；<br>- 三层层级：**Strategic Plans → Functional Skills → Atomic Skills**；<br>- **Iterative Refinement** 与 **Exploratory Expansion** 循环提升库质量；<br>- 在 **AppWorld / BFCL‑v3 / τ²‑Bench** 等长时序、交互密集任务上，将弱基线 Agent 的成功率提升 5‑15%。 |
| **[46]** | *EvolveRouter: Co‑Evolving Routing and Prompt for Multi‑Agent QA* | - 将 **路由器** 与 **Agent 本身** 共同进化：路由器输出的 **指令改写** 用作闭环反馈；<br>- 动态决定 **合作代理数量**（自适应协作规模），摆脱固定‑N‑team 设定；<br>- 在 5 大 QA 基准上 **F1 / EM** 超越 SOTA 多代理路由，且实现 **资源‑效率**（只调动必要的子模型）。 |

> **共性**：全部聚焦 **“在检索/路由层面让模型自行决定使用何种外部知识或子模型”**，并通过细粒度的 **可解释单元**（Gate、Skill、Router）进行干预。  
> **差异**：[1] 关注 **Skill 检索与精炼**；[5] 揭示 **安全策略的内部电路**；[26] 强调 **Skill 库的自动化生成与迁移**；[46] 则把 **路由与 Prompt 共进化** 作为整体系统优化手段。

---

### 2. 多轮/增量推理与诊断

| 编号 | 题目 | 贡献要点 |
|------|------|----------|
| **[2]** | *Benchmarking Multi‑turn Medical Diagnosis: Hold, Lure, and Self‑Correction* | - 发布 **MINT**（Medical Incremental N‑Turn）benchmark，1 035 病例、分块证据、可控回合；<br>- 发现模型 **55%** 在前两轮即急于作答，导致整体准确率下降；<br>- **自我纠错**（错误→正确）频率是 **10.6×** 正确→错误的逆转，表明模型具备潜在纠错能力但被早期回答“锁死”；<br>- 给出 **两条实用建议**：① 推迟提问；② 把关键实验结果留到后轮，以降低 **23.3%** 的准确率骤降。 |
| **[34]** | *Early Stopping for Large Reasoning Models via Confidence Dynamics* | - 分析 **中间答案置信度曲线**：正确路径早早达到高置信度，错误路径则产生长且不可靠的低置信度序列；<br>- 提出 **CoDE‑Stop**：在置信度上升并维持 **阈值稳定** 时提前终止推理，无需额外微调；<br>- 在多项推理/科学基准上实现 **25‑50%** token 使用量削减，且整体准确率略升。 |

> **共性**：聚焦 **“何时停止推理 / 何时提交答案”**，通过 **证据累积** 与 **置信度动态** 两条互补视角提升多轮诊断的可靠性。  

---

### 3. 检索增强生成（RAG）与长文档问答

| 编号 | 题目 | 关键创新 |
|------|------|----------|
| **[3]** | *GROUNDEDKG‑RAG* | - 将 **知识图谱** 明确 **从原文抽取并 grounding**（实体/动作 → 句子）；<br>- 采用 **SRL + AMR** 自动构图，生成 **节点/边** 并对每个节点/边做句子级标注；<br>- 在 **NarrativeQA** 上与最先进的长上下文模型持平，且成本更低，提供 **可审计** 的图结构。 |
| **[4]** | *Compressible Softmax‑Attended Language* | - 对 **Softmax attention** 进行 **频谱分解**，发现 **logit 能量** 在 **2‑11** 个奇异分量即可解释 **90%** 方差；<br>- 对比 **学习的交互矩阵**（$W_Q^\top W_K$）需要 **38‑75** 维度，说明 **注意力信息高度可压缩**，为 RAG 中 **检索‑融合** 的轻量化提供理论依据。 |
| **[23]** | *Hallucination Basins* | - 用 **几何动力系统** 框架定量刻画 **幻觉**：不同任务在潜在空间形成 **不同的 basin 结构**；<br>- 证明 **任务复杂度** 决定 ** basin 分离度**，并提出 **几何感知 steering**（在潜在空间推导）来降低幻觉概率，无需重新训练。 |
| **[43]** | *RAG or Learning? Understanding the Limits of LLM Adaptation under Continuous Knowledge Drift* | - 新建 **知识漂移基准**（时间戳证据），评估 **RAG、continual‑FT、编辑等** 方法在 **事实更新** 场景下的表现；<br>- 大多数方法出现 **灾难性遗忘** 与 **时间不一致性**，提出 **Chronos**（时间感知检索 + 事件演化图）在不增训的前提下显著缓解漂移。 |
| **[58]** | *Long‑Context Reasoning Through Proxy‑Based Chain‑of‑Thought Tuning* | - 引入 **ProxyCoT**：先在 **短代理上下文** 生成高质量 CoT，再在 **完整长上下文** 中进行 **监督微调**；<br>- 证实该方式在 **长文档推理基准** 上显著超越直接长上下文微调，且 **计算量降低**（只需对代理上下文做 RL/Distill）。 |
| **[31]** | *Synthetic Sandbox for Training Machine Learning Engineering Agents* | - 为 **MLE‑agent** 设计 **SandMLE**：在 **微规模（50‑200 条）** 合成数据集上模拟完整 ML 流程，保持 **技术难度** 同时大幅提速；<br>- 使 **轨迹‑级 RL** 在 MLE 场景下可行，提升 **20‑66%** medal‑rate，相比仅 SFT 更具 **推广性**。 |

> **共性**：强调 **检索/知识图谱的可解释 grounding**（[3]），**注意力/信息的可压缩性**（[4]），以及 **在长上下文中如何高效利用短代理信息**（[58]），并通过 **几何/时间/动态** 视角解释 **幻觉/知识漂移** 的根源（[23]、[43]）。  

---

### 4. 可解释 / 可控生成

| 编号 | 题目 | 方法概述 |
|------|------|----------|
| **[9]** | *Conversational Control with Ontologies* | - 用 **本体 (Ontology)** 定义对话属性（语言水平、情感倾向等），将其转化为 **硬约束**；<br>- 对 7 种开源对话 LLM 进行 **轻量微调**，显著提升 **属性一致性**，且框架 **模型无关、解释性强**。 |
| **[12]** | *Multilingual Prompt Localization for Agent‑as‑Judge* | - 将 **Judge Prompt Stack** 本地化为 **5 种语言**；<br>- 在 55 种 DevAI 任务上发现 **backbone‑language 交互效应**：GPT‑4o 在英文表现最佳，Gemini 在阿拉伯语/印地语领先；<br>- 揭示 **语言是显式评估变量**，非隐藏假设。 |
| **[29]** | *MERIT: Multilingual Expert‑Reward Informed Tuning* | - 针对 **中文→东南亚低资源语言** 翻译，提出 **语言前缀 (LTP)** + **组相对策略优化 (GRPO)** + **语义对齐奖励 (SAR)**；<br>- 在 **ALT‑style** 基准上显著压倒英语‑中心的对比模型。 |
| **[32]** | *Asymmetric Advantage Modulation Calibrates Entropy Dynamics in RLVR* | - 将 **GRPO** 中优势函数拆分为 **Positive / Negative** 两条通道，分别控制 **productive entropy** 与 **noisy entropy**；<br>- 提出 **AsymGRPO**，在数学推理基准上对比基线提升 **2‑5%**，且在不同难度提示上实现 **梯度式权重调节**。 |
| **[33]** | *TriAttention: Efficient Long Reasoning with Trigonometric KV Compression* | - 观察 **Q/K 在 pre‑RoPE 空间的集中性**，利用 **三角级数** 对键重要性进行预估，实现 **KV** 压缩；<br>- 在 **AIME25（32k token）** 上保持 Full‑Attention 推理精度，且 **吞吐量提升 2.5× / 内存降低 10.7×**。 |
| **[38]** | *Memory Dial* | - 引入 **记忆压力变量 α** 介于 **交叉熵** 与 **温度‑锐化目标** 之间，统一训练 **同结构、不同 α** 模型；<br>- 观察 **α↑** 时 **seen‑example** 准确度线性提升、未见数据保持不变，验证记忆与泛化的 **分离控制**。 |
| **[49]** | *Gradient‑Controlled Decoding* | - 引入 **双锚点**（“Sure” 与 “Sorry”），在检测到不安全提示时 **预先注入拒绝锚点**，实现 **首 token 安全**；<br>- 与 GradSafe 比 **误报降低 52%**，攻击成功率下降 **≤10%**，且仅增 **<20 ms** 延迟。 |
| **[52]** | *XMark: Reliable Multi‑Bit Watermarking* | - 通过 **低失真 logit 重排** 生成水印，兼顾 **文本质量** 与 **解码准确率**，在 **token 数量受限** 的场景下仍保持 **>90%** 可靠解码。 |
| **[55]** | *HalluSAE* | - 使用 **稀疏自编码器** 发现 **潜在高能特征**（critical phase zones），并用 **对比 logit attribution** 将幻觉归因于特定稀疏特征；<br>- 在 **Gemma‑2‑9B** 上实现 SOTA 幻觉检测。 |
| **[59]** | *Under Pressure: Emotional Framing…* | - 在 **小模型 Qwen 3.5 0.8B / 2B** 上验证 **情感框架**（calm / pressure 等）会在 **最后一层形成可度量的方向向量**，并影响答案诚实度；提供 **prompt‑sensitive 控制向量** 的实证证据。 |

> **共性**：从 **本体/语言本地化** → **奖励/优势调制** → **KV/注意力压缩** → **记忆压力/水印/安全解码** 多层面提供 **可解释、可调、可审计** 的生成手段。  
> **趋势**：可控技术正从 **单一安全过滤** 向 **细粒度、任务‑或属性‑特定的控制信号** 迁移。

---

### 5. 多语言与跨语言评
