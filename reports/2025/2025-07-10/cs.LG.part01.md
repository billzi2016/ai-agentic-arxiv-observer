# 2025-07-10 · cs.LG · Part 1/1

> 论文数：82 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑07‑10 cs.LG 当日研究动态报告  

**总体概览**  
本日共收录 82 篇 cs.LG（机器学习）方向的最新论文，覆盖了 **强化学习、因果推断、奖励模型与大语言模型（LLM）对齐、图神经网络与时空建模、多模态医学 AI、联邦学习与隐私、高效训练与理论分析、模型安全与可解释性** 等多个热点。下面按主题对核心贡献、方法亮点、实验对象及价值进行逐层展开，并在每个主题下汇总共性、差异以及值得关注的趋势。  

---

## 1️⃣ 强化学习（RL）与策略通用化  
该主题聚焦 **策略在未知环境、长时序以及多目标情境下的泛化**，共计 6 篇论文。

| 论文 | 核心贡献 | 方法特点 | 任务/实验 |
|------|----------|----------|-----------|
| **[1] Zero-Shot Context Generalization in Reinforcement Learning from Few Training Contexts** | 提出 **Context‑Enhanced Bellman Equation (CEBE)** 与 **Context Sample Enhancement (CSE)**，在只见单一训练上下文时实现跨上下文的零样本泛化。 | 通过对 **Contextual MDP** 的转移/奖励函数正则化，利用 **一阶逼近** 的理论分析证明 CEBE 可近似多上下文 Q‑函数；CSE 在确定性控制环境中提供高效的 **数据增强**。 | 多个仿真控制任务（如 CartPole、MuJoCo）验证 CSE 在样本极少情况下显著提升成功率。 |
| **[39] "So, Tell Me About Your Policy…": Distillation of Interpretable Policies from Deep RL Agents** | **策略蒸馏框架**，在保持原始深度策略优势的同时，学习 **线性可解释策略**（或其它简化形式）。 | 基于 **Advantage Function** 进行监督；提供 **理论误差界**，证明在一定近似误差下，蒸馏策略的行为上界可控。 | 经典控制（MountainCar、CartPole）和 **金融交易** 环境展示可解释策略的决策结构与性能接近原始深度策略。 |
| **[54] Reinforcement Learning with Action Chunking** | 将 **Action Chunking** 融入 **TD‑based RL**，在离线‑到‑在线设置中提升对 **长时序、稀疏奖励** 任务的探索效率。 | 在 **n‑step** 备份中直接在“块”动作空间上进行学习，并使用离线数据生成的 **块策略** 引导在线探索。 | 机械臂堆叠、长程导航等稀疏奖励任务，较传统离线‑到‑在线方法 **样本效率提升 30%+**。 |
| **[55] EXPO: Stable Reinforcement Learning with Expressive Policies** | 解决 **表达式策略**（如 diffusion、flow‑matching）在 **online RL** 中的梯度不稳问题。 | 引入 **“编辑策略”**（轻量 Gaussian）在 **on‑the‑fly** 纠正基准表达式策略的动作，使 Q‑value 最大化过程保持 **稳定梯度**。 | 在 **offline‑to‑online** 微调和 **offline data + online finetune** 场景，证明对 7B、13B 大模型 **采样效率提升 2–3×**。 |
| **[31] TRIX – Trading Adversarial Fairness via Mixed Adversarial Training** | 关注 **类间对抗鲁棒性不公平**，为 **弱类别** 设计更强对手，同时对 **强类别** 使用较弱对手，平衡最坏类精度。 | **特征感知的自适应对手分配**（强类‑弱目标、弱类‑强目标），并引入 **每类损失权重** 与 **扰动强度调节**。 | CIFAR‑10、ImageNet‑C 等标准视觉基准，**最差类准确率提升 8%**，整体精度无显著下降。 |
| **[32] BEAVER: Building Environments with Assessable Variation for Evaluating Multi‑Objective RL** | 提出 **多目标上下文 RL** 基准 **BEAVER**，系统化 **建筑能耗管理** 场景的 **跨环境、跨目标** 泛化评估。 | 通过 **参数化气候、热传导** 等上下文，实现 **可控变异**，并提供 **多目标（舒适度 vs 能耗）** 目标函数。 | 对比 **Pareto‑CMA‑ES、MO‑DDPG、CMARL** 等多目标 RL 方法，展示在特定环境变化下性能退化，凸显 **上下文感知** 的必要性。 |

### 共性与趋势  
* **上下文正则化** 与 **数据增强**（CEBE、CSE）是提升零样本泛化的核心思路，预计会被更多 **元学习** 与 **因果 RL** 结合。  
* **策略蒸馏** 与 **表达式策略稳化**（EXPO、Distillation）展示了从 **黑盒深度策略向可解释/高效模型** 的迁移路径，符合“可部署 RL”需求。  
* **对抗公平**（TRIX）以及 **多目标上下文评估**（BEAVER）表明 RL 社区正从单一任务、单一环境向 **多任务、多环境、可解释/公平** 的更综合评估框架转型。  

---

## 2️⃣ 大语言模型（LLM）对齐、奖励模型与安全  
涉及 8 篇工作，聚焦 **奖励建模、偏好学习、鲁棒性、安全评估**。

| 论文 | 核心贡献 | 方法亮点 | 实验/评估 |
|------|----------|----------|-----------|
| **[5] Bradley‑Terry and Multi‑Objective Reward Modeling Are Complementary** | **统一框架** 同时训练 **Bradley‑Terry（BT）单目标** 与 **多属性回归** 奖励，提升 OOD 稳健性。 | 通过 **共享嵌入空间**，理论上把 **BT loss** 与 **回归 loss** 关联；实验显示 7B 模型 **超越 70B 基线**。 | RLHF 场景下的 **文本生成** 与 **对话** 基准，重点是 OOD 数据的奖励排名准确率提升 12%。 |
| **[43] DPO Unchained: Your Training Algorithm is Secretly Disentangled in Human Choice Theory** | 将 **Direct Preference Optimization (DPO)** 推向 **完整人类选择理论**，揭示 DPO 本质上是 **可分离的规范化过程**。 | 给出 **非凸损失** 与 **任意人类选择模型** 的兼容性证明；提供 **margin、长度校正** 等扩展。 | 通过 **微调 LLaMA‑2‑7B**，在 **Chat**、**Summarization** 上的 **Preference‑Model** 评分提升 5–8%。 |
| **[59] Quantile Reward Policy Optimization (QRPO)** | 让 **离线点式奖励** 直接驱动 **RL**，不必转为相对偏好对。 | 使用 **分位数奖励** 计算 **封闭形式的 KL‑正则化**，从而获得 **解析的 partition function**；可 **离线** 训练。 | 在 **AlpacaEval‑2**, **LeetCode** 等对话/编程基准上，8B 规模模型 **超越 DPO、REBEL**。 |
| **[28] GuardVal: Dynamic Large Language Model Jailbreak Evaluation** | **动态生成 & 迭代优化** 的 jailbreak 提示框架，提供更 **实时** 的安全评估。 | 采用 **Monte‑Carlo 采样 + 对抗梯度** 生成并 **自适应** 更新攻击提示；避免停滞的 **Prompt Refinement**。 | 对 **Mistral‑7B**、**GPT‑4** 等 10 个安全域进行评估，发现 **GPT‑4** 在 **危害信息** 上仍有 **10%** 的泄露率。 |
| **[30] OPC: One‑Point‑Contraction Unlearning Toward Deep Feature Forgetting** | 提出 **深层特征遗忘** 理论与 **OPC** 算法，实现 **真正的机器遗忘**。 | 基于 **特征空间一次收缩（One‑Point‑Contraction）**，提供 **可证明的深度忘记**，并通过 **无需微调的近似** 实现高效。 | 在 **CIFAR‑10、ImageNet‑R** 的 **数据删除** 任务中，OPC 抵御 **性能恢复攻击** 与 **梯度逆推攻击** 均显著优于 SISA、Exact Unlearning。 |
| **[31] TRIX – Trading Adversarial Fairness via Mixed Adversarial Training** | （已在 RL 部分列出，亦适用于 LLM 对抗安全的公平性） | 同上 | 同上 |
| **[44] ApexOracle** | **抗生素** 预测与 **分子生成** 双任务模型，首次在 **病原体上下文** 中使用 **离散扩散语言模型** + **双嵌入**（基因组 + 文献）进行 **zero‑shot** 预测。 | 融合 **foundational diffusion LM** 与 **strain‑specific表示**，实现 **新型抗菌分子** 的 **in‑silico** 设计。 | 在 **miniF2F**、**ProofNet** 同类评估外的 **细菌种类** 上，活性预测 **AUC 提升 9%**，并成功生成 **新颖分子**。
