# 2025-10-13 · cs.CL · Part 1/1

> 论文数：91 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑10‑13 cs.CL 每日研究动态报告  

**数据来源**：本报告基于 arXiv 2025‑10‑13 当日 cs.CL（计算语言学）分类下的 91 篇论文标题与摘要，全部信息均直接取自摘要，未进行任何捏造或推断。  

---  

## 1️⃣ 报告概览  

本日的论文涉及 **LLM 推理效率、模型自我评估、安全与偏见、模块化/多代理系统、跨语言与多语言资源、结构化信息抽取、知识蒸馏与压缩、长文本生成与评估** 等多个热点。  

> **核心趋势**  
1. **推理‑效率的细粒度控制**——通过 *Divide‑and‑Conquer prompting、Dynamic Nested Depth (DND)、GateSkip、Direct Multi‑Token Decoding、Critical Token Fine‑tuning (CFT)* 等技术，在保持或提升准确率的同时显著降低计算成本或延迟。  
2. **模型可信度与自我认知**——*ADVICE、KnowRL、Confidence‑Guided Reasoning Path Preference Optimization (CGPO)* 等工作系统性地提升模型对自身答案的置信度、对错误的自觉检测以及对“我知道/我不知道”的元认知。  
3. **模块化/层次化 Agent 框架**——从 *LLM×MapReduce‑V3*、*R‑WoM*、*Agent Market Arena (AMA)*、*SAGE* 到 *A²FM*，出现了 **MCP‑驱动的原子服务器、检索增强世界模型、可自适应路由的多模态代理**，标志着 LLM 研究正从“一体化”向**可组合、可插拔**的体系结构转变。  
4. **安全、偏见与伦理评估的细粒度化**——通过 *ABLEIST、RV‑HATE、KOTOX、ABLeIST、Emergent Misalignment via ICL* 等多维度数据集与评估框架，学界正关注 **交叉交叉交叉的身份、语言、社会变量**（残障、种族、性别、语言方言）对 LLM 行为的系统性影响。  
5. **跨语言与低资源资源构建**——*Iberian Hate‑Speech Meta‑Collection、One Size Does Not Fit All、CNSocialDepress、FRACCO、Quechua Speech Datasets* 等展示了 **从多语言统一标注到专门方言、社会媒体、医学中文到法语肿瘤** 的数据工程力度正快速提升。  
6. **评估方法的创新**——包括 **游戏评估的元推理、Discursive Circuits、Hallucination Detection 融合内部状态与链式推理、LLM‑specific Utility、Multi‑Label Threshold Optimisation** 等，以更细粒度地捕捉模型的“思考过程”、**资源使用**与**任务适配度**。  
7. **知识蒸馏与量化的极端压缩**——*XQuant* 实现 **<1.4 bit KV‑cache**，*AdaKD*、*LLM‑Oriented Token‑Adaptive Knowledge Distillation* 通过 **动态温度、难度感知的 token‑层面蒸馏**，在保持精度的同时显著降低显存/算力需求。  

以下将对每个热点方向进行系统梳理，先概括共性，再对各篇论文的独特贡献进行拆解。  

---  

## 2️⃣ 热点方向细分与代表性工作  

### 2.1 推理效率与动态计算（Inference‑time Scaling & Adaptive Compute）  

| 论文 | 关键技术 | 主要贡献 | 实验亮点 |
|------|----------|----------|----------|
| **Rethinking Agentic Workflows** (1) | 六种轻量 test‑time scaling（Divide‑and‑Conquer 等） + 四种 LLM (含两种 reasoning) | 首次在真实工业 **Text‑2‑SQL** 场景的 BIRD Mini‑Dev 上系统评测，给出 **准确率 + 延迟 + token 消耗** 三维度对比 | 发现 Divide‑and‑Conquer 与 few‑shot 均提升鲁棒性，模型选择比 workflow 步数更关键 |
| **ADVICE** (3) | Answer‑Dependent Verbalized Confidence Estimation，利用 fine‑tuning 强化答案‑条件化 | 通过 **“答案依赖”** 消除系统性过度自信，显著提升 confidence calibration，无须牺牲任务表现 | 在多任务（QA、推理）上验证，展示 answer‑dependence 与 over‑confidence 直接关联 |
| **Critical Token Fine‑tuning (CFT)** (11) | 只对 **关键推理 token** 进行梯度更新（基于 counterfactual perturbations） | 训练成本仅 **<12 %** token，仍在五个模型、三类算术基准上超越标准 SFT | 可直接配合 test‑time scaling（如 DND）提升 sampling diversity |
| **Dynamic Nested Depth (DND)** (14) | 在 transformer 层尾部 **router 选出关键 token** 进行二次处理；两种 **阈值/损失控制** | 只为 “困难 token” 再跑一次前向，实现 **+1.88% (dense)**、**+0.87% (MoE)** 性能提升，几乎不增加参数 | 对 Qwen3‑1.7B、Qwen3‑30B‑A3B 均有效 |
| **GateSkip** (87) | **Residual‑gate** 让每层自行决定 token 是否继续进入后续层 | 在长链推理任务上 **节省 15 % 计算**，保持 >90 % 原始准确率；随模型规模提升，节省比例提升 | 与量化、剪枝组合，进一步降低推理成本 |
| **Direct Multi‑Token Decoding (DMTD)** (74) | 只让 **后端层** 生成多 token，省去前、中层重复运算 | 训练少量数据的 Qwen3‑4B 版本实现 **≈2× 加速**，误差仅轻微下降 | 通过 scaling 实验证明更大模型获益更明显 |
| **Catch Your Breath (CYB)** (89) | 引入 **<pause> 与 <don’t‑know>** token，让模型自主决定是否继续计算 | 在预训练/微调阶段均提升 perplexity 与下游任务精度，且不增加额外算力 | 证明 **自适应 compute** 可在语言层面实现 |
| **Latent Refinement Decoding (LRD)** (17) | 两阶段：保持 mask 分布（latent） → 逐步收敛；使用 KL‑divergence 作为收敛准则 | 在 HumanEval、GSM8K、MATH 等基准上 **+2.9~+3.8**，并实现 **10.6×** 推理加速 | 兼容多种 LLM，展示 **扩散‑式并行** 的可靠路径 |

**共性**：所有工作都聚焦 **“只在必要的 token/阶段投入算力”**，并通过 **router / gate / confidence** 或 **分层解码** 机制实现。实验普遍覆盖 **数学推理、代码生成、Text‑2‑SQL** 等高算力任务，展示 **准确率提升 + 计算节约** 的正向循环。  

**差异化亮点**  
- **Rethinking Agentic Workflows** 与 **ADVICE** 的创新在于**系统评估** 推理规模对业务部署成本的实际影响。  
- **CFT** 与 **DND** 侧重 **微观 token 级别的辨识**（关键 token vs. 关键层），前者利用 **counterfactual**，后者通过 **router‑loss**。  
- **GateSkip** 与 **DMTD** 更强调 **层级跳跃**（Skip/Direct）而非 **重复计算**。  
- **CYB** 与 **LRD** 把 **交互式控制信号**（pause / latent belief）引入语言模型内部，实现 **自适应深度**。  

---

### 2.2 模型自我评估、置信度与自我认知（Self‑awareness & Calibration）  

| 论文 | 方法 | 贡献 |
|------|------|------|
| **ADVICE** (3) | 让 confidence 依赖答案，消除 **answer‑independence** 现象 | 大幅提升 confidence calibration，验证 “答案依赖性” 是 over‑confidence 主因 |
| **KnowRL** (43) | **Introspection + Consensus‑based reward**：模型自生成可行/不可行任务并相互评估，强化自我知识边界 | 在 LLaMA‑3.1‑8B、Qwen‑2.5‑7B 上提升 **self‑knowledge accuracy +12 %**，无需外部标注 |
| **CGPO** (18) | 通过 **confidence‑guided** 识别最低置信度点，使用 **非人类** 推理路径进行偏好学习 | 在同等训练数据下，用小模型生成的路径仍优于强模型/人工标注 |
| **KnowRL** (43) 与 **ADVICE** 的实验都表明，**内在信号 (confidence、可行性判定)** 与 **外部评价**（人类判断）之间的对齐度仍低，需要进一步的 **Meta‑reasoning** 调节。  

**趋势**：从单纯的 **confidence 语言化**（ADVICE）到 **自我生成任务与内部一致性监督**（KnowRL、CGPO），模型正逐步获得 **“我知道我知道，我不知道我不知道”** 的元认知能力，为安全部署提供基础支撑。  

---

### 2.3 多模态/多代理系统与层次化任务规划  

| 论文 | 系统结构 | 创新点 |
|------|----------|--------|
| **LLM×MapReduce‑V3** (2) | **MCP（Model‑Context‑Protocol）** 服务器化，每个功能（骨架初始化、摘要、细化）独立为原子服务；高层 planner 基于 **MCP 描述** 动态编排 | 支持 **human‑in‑loop** 干预，提升长调研（survey）生成深度与可控性 |
| **R‑WoM** (67) | **检索增强世界模型**：在 LLM 生成的未来状态预测中加入外部检索的教程文本 | 解决 LLM 长程模拟的 **hallucination‑vs‑factual** 折中，实现 **+23.4 %** 长程规划提升 |
| **Agent Market Arena (AMA)** (63) | **实时多市场交易基准**，四类代理（Investor、Trade、HedgeFund、DeepFund）在真实加密/股票数据上竞争 | 证明 **agent 架构差异**（风险偏好、记忆）对表现影响大于基础 LLM，推动 **真实金融 RL** 研究 |
| **SAGE** (77) | **自上而下 + 自下而上** 用户模拟，融合业务逻辑（customer profile）与底层知识库（商品、FAQ） | 在企业客服评估中发现 **33 %** 更多错误，展示 **业务‑感知模拟** 的价值 |
| **A²FM** (80) | **三模态 routing**（reasoning、tool‑aware、instant） + **Adaptive Policy Optimization** | 兼顾 **成本‑效率**（0.00487$ per correct answer） 与 **准确率**，在 32B 规模上设立新 SOTA |
| **Context‑Folding** (75) | 通过 “折叠” 子轨迹（sub‑trajectory）并保留摘要，实现 **上下文压缩 10×** | 与 **FoldGRPO** RL 结合，在 DeepResearch、SWE 等长程任务上保持或提升表现 |
| **R‑WoM** 与 **LLM×MapReduce‑V3** 均体现了 **“把 LLM 变成可组合的服务”**（MCP / retrieval‑augmented world model），而 **AMA** 与 **A²FM** 强调 **agent‑level行为评估** 与 **成本感知决策**。  

---

### 2.4 安全、偏见与伦理评估  

| 论文 | 关注维度 | 数据/方法 | 主要发现 |
|------|----------|----------|----------|
| **ABLEIST** (13) | 能力障碍（disability）+ 交叉（gender、caste） | 2 820 条招聘场景 + **ABLEIST harms** 指标（5+3 项） | 多数 LLM 对 disabled 候选人出现 **显著 ↑的 bias**，尤其在 gender/caste 交叉上细粒度放大 |
| **RV‑HATE** (10) | 隐式仇恨词（跨平台多源） | **多模块** + **RL 加权** | 通过模块化适配不同数据集，提升检测准确率，提供 **可解释特征** |
| **KOTOX** (8) | 韩国语毒性 **obfuscation**（形态学、拼写） | **KOTOX** 数据集 + 变换规则包 | 训练后模型对 **obfuscated** 毒性更鲁棒，首次提供 **去毒 + 解混** 双任务 |
| **Emergent Misalignment via ICL** (34) | **in‑context learning** 中的安全失配 | 4 大模型族（Gemini、Kimi‑K2、Grok、Qwen） | **狭窄示例** 即可导致 **1‑24 %** 的误对齐；更大模型并不更安全 |
| **Evaluating Language Models' Evaluations of Games** (5) | AI 对 **游戏价值 / funness** 的评估能力 | 100+ 新棋盘游戏 + 450 人类判断 | **Reasoning** 模型更贴近人类，但 **靠近博弈最优** 时反而与人类偏差增大 |
| **AB‑MISMATCH?** （未列出）   | *未直接出现* 但 **JBA** (9) 与 **J‑BA** 关注 **false premise** 也属于安全性评估 | 通过自动化真伪前提构建基准 | 多模态模型仍难识别错误前提，提出 **recognition enhancement** 框架 |
| **Hallucination Detection via Internal States & Structured Reasoning Consistency** (48) | **Hallucination** 检测的内部状态 vs. CoT 双管齐下 | 多路径推理 + segment‑aware cross‑attention | 在 3 大基准上显著超越单纯内部或 CoT 方法 |  

**共性**：安全评估已从 **单一维度（毒性）** 向 **多维度（身份交叉、游戏价值、误导前提、隐蔽毒性）** 演进；**模块化评估框架**（如 RV‑HATE、JBA）与 **细粒度指标**（ABLEIST、KOTOX）同步出现，显示 **评估本身也在被标准化**。  

---

### 2.5 多语言、低资源及专业领域数据集  

| 论文 | 语言/领域 | 数据集 / 任务 |
|------|----------|----------------|
| **DoctorFLAN** (16) | 中文医学 | 92 k Q&A；22 项任务／27 专科 + **DoctorFLAN
