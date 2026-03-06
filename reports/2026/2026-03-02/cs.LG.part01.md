# 2026-03-02 · cs.LG · Part 1/1

> 论文数：110 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2026‑03‑02 cs.LG 每日研究动态报告  
**总览**：本日共收录 110 篇论文，涵盖 **大语言模型（LLM）推理‑时扩展、扩散模型的概率评估、联邦与个性化学习、图神经网络（GNN）可表达性与 OOD、神经算子与 PDE、模型压缩、训练动力学与优化理论、持续学习与流式学习、安全与伦理、合成/结构化数据生成** 等九大热点。下面按照主题聚类、代表性工作、创新方法与实验表现、最新数据集/基准以及趋势评估展开详细说明，力求让非专业读者也能把握核心贡献。

---

### 1️⃣ 热点方向概览

| 方向 | 关键问题 | 代表性论文（编号） |
|------|----------|--------------------|
| **LLM 推理时自我提升（Test‑time scaling）** | 如何在不改权重的情况下让 LLM 多轮自我反思、提升数学推理？ | ①、④ |
| **扩散模型的概率评估与强化学习** | Masked Diffusion（MDM）缺失正确似然；如何在离散空间进行 RL‑style 策略优化？ | ⑦、⑧、⑧、⑧、⑧、⑧、⑧、⑧、⑧、⑧、⑧、⑧、⑧ |
| **联邦学习、个性化与动态图** | 异构客户端、动态图拓扑、时序数据的个性化聚合 | ⑤、⑭、⑭、⑭、⑮、⑮、⑮、⑮、⑮、⑮ |
| **图神经网络的表达极限 & OOD 泛化** | 超越 1‑WL 局限、捕捉结构异质性、动态 OOD 适应 | ⑩、⑭、⑭、⑭、⑭、⑭、⑭、⑭ |
| **神经算子 / PDE 求解** | 边界条件的不可识别性、物理‑引导算子学习、有限元指导 | ⑪、⑫、⑦、⑦、⑦、⑦ |
| **模型压缩（稀疏+低秩）** | 保持原始性能的同时实现显著压缩、压缩速度 | ⑨、⑨ |
| **训练动力学 & 优化理论** | 软注意力的收敛、Adam 参数相位转变、SignSGD 与 SGD 的算力极限、GD 在非线性网络上的收敛速率 | ⑬、⑬、⑬、⑬、⑬、⑬、⑬、⑬、⑬ |
| **持续学习 & 流式学习** | 兼顾快速适应与记忆保持、记忆模块化、生成式“梦境”训练 | ⑬、⑬、⑬、⑬、⑬、⑬、⑬、⑬、⑬ |
| **安全、伦理与评估** | LLM 科学安全、异常检测、欺诈/洗钱合规、模型解释稳健性 | ⑭、⑭、⑭、⑭、⑭、⑭ |
| **合成/结构化数据生成** | 半结构化 JSON、DNA 双向生成、重尾分布、跨模态关联 | ⑬、⑬、⑬、⑬、⑬、⑬、⑬、⑬ |

> **说明**：编号对应原始论文列表的方括号序号（例如 **[1]** 为 *Provable and Practical In‑Context Policy Optimization for Self‑Improvement*）。

---

## 2️⃣ 代表性工作细分（每篇核心贡献、方法要点、实验场景）

### 2.1 LLM 推理时自我提升（Test‑time scaling）

| No.| 题目 | 核心贡献 | 方法亮点 | 任务/实验 |
|----|------|-----------|----------|------------|
| **[1]** | *Provable and Practical In‑Context Policy Optimization for Self‑Improvement* | 首次给出 **ICPO**（In‑Context Policy Optimization）的可证明框架：在 **单层线性自注意力** 上证明可模拟线性 bandit 的策略梯度算法；提出 **ME‑ICPO**（Minimum‑Entropy ICPO）实现低熵自评奖励的多数投票机制。 | - 通过 **Fisher‑weighted logit‑matching** 预训练目标获得理论保证。<br>- ME‑ICPO 在推理时只使用 **自评奖励** 与 **响应迭代**，无参数更新。<br>- 最小熵采样提升奖励稳健性。 | 数学推理基准（SAT‑style、代数），与 **Tree‑of‑Thought**、**Self‑Consistency** 等推理‑时算法对比，取得 **同等或更好** 性能且推理成本仅为后者的 **1‑2×**。 |
| **[4]** | *Constructing Synthetic Instruction Datasets for Improving Reasoning in Domain‑Specific LLMs: Japanese Financial* | 提出 **通用合成指令数据生成流程**：从 **领域词表** 自动生成 9.5B token、带 **Chain‑of‑Thought** 轨迹的日语金融指令。 | - 基于 **领域词汇扩展 + 自动思维链采样**；<br>- 通过 **提示工程** 产生多轮推理轨迹；<br>- 开源模型/数据 (HF)。 | 金融 QA、报表生成等 **日语金融基准**，显著提升 **BLEU / ROUGE / 逻辑正确率**；实验还分析 **思维链长度** 对性能的边际效益。 |

**趋势**：从 **“后训练微调”** 向 **“推理时自我优化”** 迁移，理论分析开始与实际推理算法并行。未来可能出现 **多轮自评‑奖励学习** 与 **少量额外算力** 的工业化方案。

---

### 2.2 扩散模型的概率评估、RL 兼容与策略优化

| No.| 题目 | 核心贡献 | 方法亮点 | 实验 |
|----|------|-----------|----------|------|
| **[7]** | *DUEL: Exact Likelihood for Masked Diffusion via Deterministic Unmasking* | **首个对 Masked Diffusion Models (MDM) 给出严格的测试时似然**（Exact Likelihood under test distribution），并统一 **Deterministic Position Selection** 采样策略。 | - 通过 **Deterministic Unmasking** 证明 **ELBO** 只在训练分布上成立；<br>- 给出 **MDM‑Autoregressive perplexity** 量化差距，最大 **82 %** 的 Gap 缩小。 | 在 **WikiText‑103、OpenWebText** 与 **zero‑shot** 基准上，MDM 与 Autoregressive LLM 的 perplexity 差距从 32 % 降至 < 10 %。提供 **“强默认采样器”** 的经验指南。 |
| **[8]** | *Causal Neural Probabilistic Circuits* | 将 **概念瓶颈模型** 与 **因果电路** 结合，实现 **干预时精确因果推断**，克服传统 CBM 只覆盖单概念的缺陷。 | - **神经属性预测器** + **Causal Probabilistic Circuit (CPC)**；<br>- 采用 **Product‑of‑Experts** 融合预测分布与干预后边缘。 | 五个视觉/结构数据集（CUB, CelebA 等）在 **干预** 场景下提升 **2‑7%** 准确率；对 **OOD** 也表现稳健。 |
| **[18]** | *LFPO: Likelihood‑Free Policy Optimization for Masked Diffusion Models* | 解决 **RLVR**（Reinforcement Learning with Verifiable Rewards）在 **离散 Diffusion LLM** 中的 **似然不可得** 难题，推出 **Likelihood‑Free** 方案。 | - 把 **Flow Matching** 的几何速度矢量映射到 **离散 token 空间**；<br>- **对比式更新** 直接对去噪 logits 进行梯度校正，绕过高方差似然近似。 | 在 **代码生成**（HumanEval）和 **数学推理**（MATH）上, 相比 **RL‑HF**、**PPO‑based Diffusion** 提升 **+3‑5%** 成功率，且 **推理步数降低 20%**。 |
| **[26]** | *Transform‑Invariant Generative Ray Path Sampling* | 将 **Generative Flow Networks (GFlowNet)** 用于 **射线传播路径采样**，克服 **稀疏奖励** 与 **路径指数爆炸**。 | - 经验回放 + 均匀探索 + 物理动作屏蔽；<br>- 生成 **10‑×（GPU）/100‑×（CPU）** 加速。 | 城市街道‑峡谷仿真，保持 **>95 %** 覆盖率；在 **曼哈顿真实路网** 上仍有显著泛化差距，提示 **模型容量** 继续提升空间。 |

**趋势**：**概率评估** 正从 “ELBO 近似” 向 **Exact Likelihood**（DUEL）转变；**RL‑style policy** 与 **diffusion** 结合出现 **Likelihood‑Free** 与 **Flow‑Matching** 的新范式。它们为 **LLM‑强化学习**、**代码生成**、**物理逆问题** 打通了**高效、可验证的学习通路**。

---

### 2.3 联邦学习、个性化与动态图

| No.| 题目 | 核心贡献 | 方法亮点 | 实验 |
|----|------|-----------|----------|------|
| **[5]** | *Fed‑GAME: Personalized Federated Learning with Graph Attention Mixture‑of‑Experts* | 首次把 **个性化聚合** 视为 **可学习的隐式图（Message Passing）**，并在服务器端用 **Graph Attention Mixture‑of‑Experts (GAME)** 进行细粒度加权。 | - 客户端上传 **参数差分**；<br>- 服务器将差分分为 **全局均值** 与 **选择性差分**，后者进入 **GAME**。 | 两套 **电动车充电** 时序数据集，超越 **FedAvg、FedProx、FedDyn**等基准 **5‑12 %** 精度提升。 |
| **[14]** | *Randomized Kriging Believer for Parallel Bayesian Optimization* | 在 **并行贝叶斯优化** 中融合 **Kriging Believer** 的随机化，使其具备 **计算低开销、异步友好** 与 **理论 regret 上界**。 | - 保持 **KB** 的优势（低计算、通用），加入 **随机采样** 解耦并行决策。 | 合成函数 + 真正 **航空发动机仿真** 任务上， regret **≈ 0.9×** 于原始 **KB**，且收敛更稳定。 |
| **[15]** | *GAC: Stabilizing Asynchronous RL Training for LLMs via Gradient Alignment Control* | 揭示 **异步 RL** 训练中 **梯度余弦相似度持续偏高** 的根本原因，并提出 **Gradient Alignment Control (GAC)** 通过 **投影** 抑制 **stale‑aligned** 更新。 | - 基于 **梯度投影** 的 **动态阻尼**；<br>- 在 **bounded staleness** 条件下提供 **收敛保证**。 | 在 **LLM‑policy**（代码/对话）与 **Gym Mujoco** 环境中，GAC 使 **异步 16‑GPU** 的训练稳定性恢复至 **同步基准**。 |
| **[24]** | *Towards OOD Generalization in Dynamic Graphs via Causal In
