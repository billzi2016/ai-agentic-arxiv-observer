# 2025-11-11 · cs.LG · Part 1/1

> 论文数：99 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑11‑11  cs.LG（机器学习）每日研究动态报告**  
（共 99 篇论文，全文基于摘要，未做任何捏造或推断，专有名词、模型、数据集、方法名均保留原文）  

---

## Ⅰ. 本日热点研究方向概览  

| 序号 | 方向（关键词） | 关注度（≈论文数） |
|------|----------------|-------------------|
| 1 | **强化学习与奖励结构创新**（RLVR、离线 Goal‑conditioned RL、探索‑利用平衡） | 12 |
| 2 | **优化与决策学习**（调度、混合整数规划、贝叶斯优化、递归决策‑聚焦学习） | 10 |
| 3 | **大模型训练、隐私与效率**（Schedule‑Free/Polyak 步长、DP‑AdamW、零阶优化、低位量化） | 13 |
| 4 | **多模态/大模型自监督与可解释性**（MLLM‑RLVR、Feedback Descent、PrefPoE、SERL、BACL） | 11 |
| 5 | **图神经网络与图结构学习**（Graph‑Transformers、图‑对比学习、OGNN、谱贝叶斯优化） | 9 |
| 6 | **时间序列与预测**（混合增强、双分支 DTAF、EMAformer、TabPFN‑2.5、边缘预测） | 9 |
| 7 | **生成模型与约束采样**（Rectified Noise、HardFlow、SpecQuant、BayesQ、NeuCLIP） | 7 |
| 8 | **安全、可靠性与隐私**（安全滤波器集成、DP‑优化、可持续性评估、FAIRPLAI） | 7 |
| 9 | **理论与通用框架**（通用逼近模块、偏差‑方差 Bregman、几何场论、Coherence Self‑Improvement） | 8 |
| 10 | **其他新颖领域**（细粒度硬件编程、物理驱动的神经算子、生物信息学、AI 伦理等） | 13 |

下面按照以上方向展开， **先综述共性，再逐篇指出每篇论文的独特贡献、方法要点、实验场景与主要结果**。  

---

## Ⅱ. 强化学习与奖励结构创新  

### 1. 方向共性  
- **离线/无环境交互**：多数工作基于已有日志数据（offline RL、offline GCRL、RLVR），强调 **reward / 价值函数的可靠估计**。  
- **多步 / 长时程学习**：使用 **多步 Monte‑Carlo 返回**、**轨迹价值传播** 或 **优势引导探索** 来提升对长期目标的感知。  
- **噪声/标签不确定性**：通过 **熵最大化 → 熵最小化**、**回报区间**、**多轮反馈** 等手段提升对噪声标注的鲁棒性。  

### 2. 代表性工作 & 关键创新  

| 论文 | 主要贡献 | 方法亮点 | 任务/实验 | 关键结果 |
|------|----------|----------|-----------|----------|
| **[2] Multistep Quasimetric Learning for Scalable Goal‑conditioned RL** | 首次把 **多步 Monte‑Carlo** 目标距离（quasimetric）与 **离线 GCRL** 融合，实现 **4000 步** 长时程任务。 | 用 **multistep MC 返回** 拟合准度量；在视觉观测下仍保持优势；实现 **跨任务 stitching**（Bridge）在真实机器人 **Bridge** 场景。 | 复杂模拟（4000 步） + 真实机器人抓取 | 在离线 GCRL 基准上 **显著优于** 现有方法，尤其在长目标上提升 8‑12%。 |
| **[4] From Exploration to Exploitation: A Two‑Stage Entropy RLVR Approach for Noise‑Tolerant MLLM Training** | 为 **多模态大语言模型（MLLM）** 提出 **两阶段 token‑级熵优化**：探索阶段最大熵，利用阶段最小熵。 | 动态切换的 **token‑level entropy** 有效防止噪声标签过拟合；与 **GRPO** 结合提供更稳健的奖励梯度。 | 三种 MLLM 骨干（Qwen2‑VL‑2B/7B、Qwen2.5‑VL‑3B）| 在全部噪声设置下 **提升 3–6%**，统一并超越外部/内部/熵基方法。 |
| **[9] MURPHY: Feedback‑Aware GRPO with Retrospective Credit Assignment for Multi‑Turn Code Generation** | 将 **GRPO** 扩展为 **多回合**（self‑correcting）代码生成框架，能够 **向后归因** 早期的错误反馈。 | 构造 **feedback‑conditioned rollout 树**；两种奖励传播（MARS、MERS）并加入 **剪枝** 降低成本。 | HumanEval、MBPP、LiveCodeBench‑v6 四种基准 + Qwen3‑1.7B/4B、OLMo‑2‑7B | 在 Pass@1 上 **最高提升 6%**，对难度更高的子集提升超过 **4.3%**。 |
| **[12] Algorithm‑Relative Trajectory Valuation in Policy Gradient Control** | 通过 **Trajectory Shapley** 研究 **梯度算法对轨迹价值的依赖**，揭示 **持久激励 (PE) 与梯度方差** 的负相关机制。 | 解析式证明 “高 PE → 低方差 → 低即刻价值”；对 **状态白化 / Fisher 预置** 的实验验证了 **价值正相关** 的翻转。 | 不确定 LQR 环境 | 揭示 **算法相对价值** 的新概念，提供 **Trajectory Shapley** 与 **Leave‑One‑Out** 两种补充评价手段。 |
| **[16] Test‑driven Reinforcement Learning in Continuous Control** | 受 **satisficing theory** 启发，引入 **多测试函数**（pass‑fail + 指示性）替代单一奖励，兼顾 **任务定义简化** 与 **多目标优化**。 | 设计 **lexicographic heuristic** 计算轨迹到最优集合的相对距离；证明 **最大熵** 优化在此度量下收敛至更优策略。 | DeepMind Control Suite（多任务） | 与手工奖励相比 **同等或更好**，并天然支持多目标。 |
| **[20] SERL: Self‑Examining Reinforcement Learning on Open‑Domain** | 让 LLM 同时充当 **Actor 与 Judge**，通过 **Copeland‑style 配对比较** 与 **自一致性奖励** 完成 **完全无外部信号** 的自我提升。 | 两种内部奖励互相强化：① 基于配对比较的相对分数；② 促进 Judge **内部一致性** 的自监督奖励。 | Qwen3‑8B 在 AlpacaEval 2 评测 | **LC 胜率** 从 52.37% → **59.90%**，接近 4 倍更大的 Qwen3‑32B。 |
| **[42] PrefPoE: Advantage‑Guided Preference Fusion for Learning Where to Explore** | 将 **优势引导的偏好网络** 与主策略通过 **Product‑of‑Experts (PoE)** 融合，实现 **软 Trust‑Region** 探索。 | 训练 **preference network** 把高优势动作概率放大；PoE 融合实现 **探索‑利用平衡**，防止熵崩溃。 | 连续/离散控制任务（HalfCheetah‑v4、Ant‑v4、LunarLander‑v2） | 在 HalfCheetah‑v4 上 **+321%**（1276→5375），其他任务亦显著提升。 |
| **[50] LPPG‑
