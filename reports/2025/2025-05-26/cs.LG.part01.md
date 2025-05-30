# 2025-05-26 · cs.LG · Part 1/1

> 论文数：162 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑05‑26 cs.LG 每日研究动态报告  

**总览**  
本日共收录 162 篇 cs.LG 预印本，涉及 **大语言模型（LLM）安全/对齐、推理效率、联邦学习、时序模型鲁棒性、图神经网络（GNN）及解释性、扩散生成模型、强化学习、跨模态冲突以及基础理论** 等多个热点方向。以下按照主题对论文进行归类、对比，并在每篇论文的核心贡献、技术要点、实验场景上作简要但完整的概括，力求为非专业读者提供清晰的概念解释。

---

## 1️⃣ LLM 安全、对齐与偏好学习  

| 论文 | 核心贡献 | 方法要点 | 实验/数据 |
|------|----------|----------|-----------|
| **[1] Alignment of large language models with constrained learning** | 首次在**约束对齐**框架下给出 **对偶基** 的迭代算法，证明在 LLM 参数空间内可达到最优（除参数化误差外）。 | 交替 **拉格朗日最大化** (更新策略) + **对偶梯度下降**。理论给出 **原始‑对偶间隙** 与 **最优性差距** 的上界。 | PKU‑SafeRLHF、Anthropic HH‑RLHF 两大对齐基准，显著提升约束满足率且不牺牲主要奖励。 |
| **[12] Your Classifier Can Do More** | 将 **Joint Energy‑Based Models (JEM)** 与 **Adversarial Training (AT)** 融合，提出 **EB‑JDAT**，在 **分类、鲁棒性、生成** 三重目标上实现 “三剑客”。 | 通过 **最小‑最大能量优化** 同时对齐 **干净‑对抗** 与 **干净‑合成** 能量分布。 | CIFAR‑10/100、ImageNet 子集；在鲁棒性（PGD 攻击）和生成质量（FID）上均创下新记录。 |
| **[34] Preference Optimization by Estimating the Ratio of the Data Distribution** | 引入 **Bregman Preference Optimization (BPO)**，在 **比率匹配** 视角下统一 DPO、f‑PO 等方法；提出 **SBA** 进行梯度尺度调节。 | 直接学习 **目标政策的似然比**，无需奖励模型；提供 **闭式实现**。 | 在 Llama‑3‑8B‑Instruct 上实现 **55.9 %** 长句控制 Win‑rate，整体性能领先所有 DPO 变体。 |
| **[58] Understanding the Performance Gap in Preference Learning** | 系统化比较 **RLHF** 与 **DPO**：给出 **表示能力差距** 与 **样本复杂度差距** 的理论分解。 | 通过 **奖励模型/策略模型容量** 与 **稀疏奖励** 两个维度建立不等式；构造 **稀疏奖励** 实例证明 RLHF 样本效率更高。 | 以 CIFAR‑style 合成任务验证理论预测，提供实用判别指南。 |
| **[83] The Limits of Preference Data for Post‑Training** | 用 **投票理论** 证明仅靠 **偏好数据**（即使无限、无噪声）也不能实现 **近似最优** 的后训练优化，尤其对 **推理/回溯** 行为限制严重。 | 将 **模型输出选择** 类比 **投票选举**，展示 **不可克服的不可辨识性**。 | 在 GPT‑4、Llama‑2 系列上实验，显示偏好数据导致的 **推理质量瓶颈**。 |
| **[101] SafeDPO** | 基于 **安全约束最优策略** 的闭式解，提出 **SafeDPO**：仅需 **一个额外超参数**，去掉奖励/成本模型、在线采样等复杂组件。 | 采用 **Bradley‑Terry** 形式的安全约束，直接在 **偏好损失** 中加入 **风险比例**。 | PKU‑SafeRLHF‑30K 上实现 **安全率提升 20 %**，帮助度接近 **RLHF+安全** 的最优点。 |
| **[138] Risk‑aware Direct Preference Optimization** | 将 **嵌套风险度量** 纳入 DPO，提出 **Ra‑DPO**，在 **KL‑漂移** 与 **风险约束** 之间实现显式权衡。 | 基于 **序列化风险比** 的 **token‑level 优势函数**，兼顾 **对齐** 与 **风险控制**。 | 在 IMDb、Anthropic HH、AlpacaEval 等 3 大公开数据集上获得 **安全‑帮助度双提升**。 |
| **[151] Learning a Pessimistic Reward Model in RLHF** | 通过 **PET**（Pessimistic Reward Fine‑tuning）学习 **保守的奖励模型**，在无需 KL 正则的情况下抑制 **奖励黑客**。 | 对原始奖励模型加 **逆向置信区间** 约束，直接在 **离线 RL** 中最大化保守奖励。 | TL;DR 摘要任务实验显示 **KL‑无约束** 仍可保持 **高质量** 生成，且避免奖励欺诈。 |
| **[57] Multi‑View Encoders for Performance Prediction in LLM‑Based Agentic Workflows** | 提出 **Agentic Predictor**：使用 **多视图（代码、提示、交互图）** 编码，预测 LLM 代理工作流成功率，显著降低搜索成本。 | **跨域无监督预训练 + 轻量回归**；在 3 大任务域上实现 **30‑40 %** 评估预算削减。 | 对比随机搜索、贝叶斯优化，表现更稳健。 |
| **[59] medDreamer** | 将 **模型‑基** RL 引入 **电子健康记录** 场景，解决 **不规则采样** 与 **缺失模式** 的信息泄露。 | **Adaptive Feature Integration** + **双阶段虚拟轨迹** 训练；对比传统模型‑自由 RL 显著提升临床指标。 | 在两大公开 EHR 数据集（Sepsis、Mechanical Ventilation）上，**累计回报提升 12‑18 %**。 |
| **[69] DISCOVER** | 设计 **目标导向的自动课程（curricula）** 生成方法，帮助稀疏奖励 RL 在 **高维长时序** 环境中实现有效探索。 | 将 **目标‑条件 RL** 与 **乐观探索** 结合，理论给出 **目标可达时间的上界**。 | 在 Mini‑Hack‑the‑Box、DeepMind Lab 等基准上，解决了之前方法的 **探索瓶颈**。 |

**趋势解读**  
1. **对齐约束化**：从单纯奖励最大化转向 **多目标（安全、约束）** 的对偶/能量框架（[1],[12]）。  
2. **偏好学习理论化**：BPO、Ra‑DPO 等把 **比率匹配**、**风险度量** 形式化，提升了 **可解释性** 与 **可调节性**。  
3. **安全性再思考**：SafeDPO、Ra‑DPO、PET 等证明 **安全约束可以直接嵌入偏好目标**，无需额外奖励模型或多阶段管线。  
4. **代理性能预测**：Agentic Predictor 将 **工作流建模** 纳入对齐评估，为 **大模型管线调优** 提供了低成本的前置手段。  
5. **RLHF vs DPO 的实证分叉**：[58] 与 [83] 说明 **RLHF** 在 **稀疏奖励** 场景仍具 **样本效率优势**，提示未来可能需要 **混合式训练**（先 RLHF 再 DPO）。

---

## 2️⃣ LLM 推理加速、稀疏激活与模型压缩  

| 论文 | 核心创新 | 方法概览 | 实验亮点 |
|------|----------|----------|----------|
| **[6] WINA** | 首次 **权重感知稀疏激活**（Weight‑Informed Neuron Activation），兼顾 **隐藏状态幅度** 与 **列‑ℓ₂‑范数**。 | 通过 **列范数阈值** 决定激活，提供 **最优近似误差上界**。 | 在 7 大 LLM 架构上 **稀疏率 70 %** 时，性能提升 **最高 2.94 %**（相较 TEAL）。 |
| **[30] Accelerating Prefilling for Long‑Context LLMs via Sparse Pattern Sharing** | 发现 **跨头注意力模式高度相似**，提出 **head‑共享稀疏模式**，仅对少数 head 进行全注意力计算。 | **模式共享+动态稀疏**；保证 **跨输入一致性**。 | 在 LLaMA‑2‑70B‑Chat 上实现 **3.2×** 加速，且 **BLEU/Perplexity** 基线不下降。 |
| **[44] MoESD: Unveil Speculative Decoding's Potential for Accelerating Sparse MoE** | 将 **Speculative Decoding (SD)** 与 **稀疏 MoE** 结合，展示 **中等 batch** 下 MoE 加速优于密集模型。 | 引入 **目标效率（target‑efficiency）** 指标衡量 **接受率*工作负载** 的综合影响。 | 对 Qwen2‑57B‑A14B 实测 **2.29×** 加速，验证理论模型。 |
| **[46] Zero‑Shot Streaming TTS with Transducer and AR Modeling** | 使用 **Transducer** + **全自回归 (AR)** 结构实现 **低延迟、逐帧生成** 的 TTS，克服传统 look‑ahead 的高延迟。 | **Delete < BOS >** 机制让 AR 模型可获得未来文本信息而延迟极小。 | 主观 MOS 超过 4.3，显著优于现有流式 TTS。 |
| **[53] OCN: Effectively Utilizing Higher‑Order Common Neighbors** | 在 **链接预测** 中通过 **正交化** 消除高阶 CN 冗余，并加入 **归一化** 抑制过平滑。 | **Orthogonal Common Neighbor (OCN)**：两步 **正交化 + 归一化**。 | 在 7 大公开数据集上 **平均提升 7.7 %**，显著超越 SOTA。 |
| **[55] Discrete Markov Bridge** | 为 **离散扩散** 引入 **矩阵学习 + 分数学习** 双模块，突破固定转移矩阵的限制。 | 通过 **矩阵学习** 动态估计转移概率，配合 **分数匹配**。 | 在 Text8 上 ELBO 达 1.38（领先已有方法），在 CIFAR‑10 也保持竞争力。 |
| **[62] Density Ratio‑Free Doubly Robust Proxy Causal Learning** | 采用 **核均值嵌入** 构造 **无密度比双稳健估计器**，适用于 **高维连续处理** 场景。 | 结合 **Treatment‑Bridge** 与 **Outcome‑Bridge**，实现 **闭式解** 与 **统一一致性**。 | 在 PCL 基准上超越所有已有算法，尤其在 **连续处理** 上表现突出。 |
| **[71] Deep Active Inference Agents for Delayed and Long‑Horizon Environments** | 将 **Active Inference** 与 **多步潜在转移** 结合，单步梯度即可完成 **长视界规划**。 | **生成‑政策联合** 结构 + **交替优化**；实现 **一次梯度** 即完成长程决策。 | 在工业级延迟环境（模拟装配线）上比传统 AIF 提升 **30 %** 采样效率。 |
| **[78] Inverse Q‑Learning Done Right** | 通过 **双线性对偶** 求解 **线性 Q‑可实现 MDP** 的 **离线模仿学习**，提供 **ε‑误差** 的样本复杂度界。 | **SPOIL** 算法：对 **Q‑可实现性** 进行 **鞍点求解**。 | 在 D4RL 基准上与行为克隆持平，且对 **非线性 Q** 扩展后仍保持 **O(ε⁻⁴)** 采样率。 |
| **[85] Differential Privacy Analysis of Decentralized Gossip Averaging** | 给出 **Gossip‑DP** 的 **高斯机制等价** 与 **O(T)** 敏感度增长的严格证明。 | 基于 **线性系统** 视角推导 **方差累计**。 | 在强凸损失上证明 **隐私风险** 与中心式相同，提供理论支撑。 |
| **[93] Gradient Inversion Transcript** | 将 **生成式先验模型** 与 **梯度泄漏逆向** 结合，提升 **逆向攻击** 的 **收敛速度** 与 **鲁棒性**。 | 先离线训练 **GIT**（结构匹配网络），后用于 **梯度逆推**；可作为 **后置先验**。 | 在 CIFAR‑10、ImageNet 上均超越现有梯度泄漏方法 10‑15 %。 |
| **[97] Synthetic Time Series Forecasting with Transformer Architectures** | 系统评估 **Autoformer / Informer / PatchTST** 三大 Transformer 在 10 类 **合成时序信号**（包括噪声、混沌）上的表现。 |
