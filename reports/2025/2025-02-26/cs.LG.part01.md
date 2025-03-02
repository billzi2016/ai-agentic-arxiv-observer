# 2025-02-26 · cs.LG · Part 1/1

> 论文数：97 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑02‑26  cs.LG（机器学习）日度研究动态报告**  
（共 97 篇论文，全文基于摘要，未作任何虚构或推断）

---

## 一、热点概览

| 方向 | 关键议题 | 代表性工作 | 近期趋势 |
|------|----------|------------|----------|
| **大模型 / 多模态** | LLM 在图、音、视频、文本、表格等多模态场景的适配、评估与训练效率 | M2‑omni、Exploring Graph Learning Tasks with Pure LLMs、TabGLM、HEART、ICU‑BERT、DreamNet | ① **统一序列建模**（M2‑omni） ② **多模态基准与数据泄漏分析**（LLM‑Graph） ③ **跨模态嵌入解释**（DreamNet） |
| **强化学习与对齐** | RLHF 中奖励设计、样本效率、对抗奖励破解 | Reward Shaping to Mitigate Reward Hacking in RLHF、Can RLHF be More Efficient with Imperfect Reward Models?、Distilling Reinforcement Learning Algorithms for In‑Context Model‑Based Planning、Efficient Reinforcement Learning by Guiding Generalist World Models with Non‑Curated Data | ① **奖励形状理论**（Bounded、快速增长） ② **利用不完美奖励模型转移**（TPO） ③ **离线数据再利用**（经验回放 + 指导） |
| **持续学习 / 在线学习** | 记忆‑free、延迟/带宽受限反馈、梯度失衡 | From Offline to Online Memory‑Free and Task‑Free Continual Learning via Fine‑Grained Hypergradients、Bandit and Delayed Feedback in Online Structured Prediction、Optimal Stochastic Trace Estimation in Generative Modeling、Adversarial Combinatorial Semi‑bandits with Graph Feedback | ① **伪逆估计**实现 **K‑无关** regret（Bandit） ② **细粒度超梯度**缓解梯度失衡（CL） |
| **资源调度与边缘/云协同** | 深度强化学习在调度、资源分配、边缘计算中的应用 | Research on Edge Computing and Cloud Collaborative Resource Scheduling Optimization Based on Deep Reinforcement Learning、VEM: Environment‑Free Exploration for Training GUI Agent with Value Environment Model | ① **DRL 改进传统调度**（延迟、迁移） ② **无环境 RL** 通过离线值模型实现 GUI 自动化 |
| **模型合并、稀疏化、效率提升** | 参数合并、自然梯度、稀疏化、低精度注意力 | CAMEx: Curvature‑aware Merging of Experts、CABS: Conflict‑Aware and Balanced Sparsification for Enhancing Model Merging、PASA: Online Pseudo‑average Shifting Attention、Blockwise Learning Rate (Sharpness Disparity Principle) | ① **自然梯度**捕获曲率（CAMEx） ② **冲突感知稀疏**降低参数冲突（CABS） ③ **块级学习率**实现 2× 预训练加速（Blockwise LR） |
| **数据稀缺与合成** | 数据增强、少样本、跨域、合成偏好 | FSPO: Few‑Shot Optimization of Synthetic Preferences Personalizes to Real Users、BatteryLife 数据集与 CyclePatch、BeamVQ、Dynamic Classification、A Pipeline of Augmentation and Sequence Embedding for Classification of Imbalanced Network Traffic | ① **大规模电池寿命基准**（BatteryLife） ② **向量量化 + Beam Search** 解决极端事件稀缺（BeamVQ） ③ **单样本 Steering Vector** 直达安全行为（One‑shot SV） |
| **因果推断与长期效应** | 区分短期/长期因果、异构长效估计、动态因果模型 | Nonparametric Heterogeneous Long‑term Causal Effect Estimation via Data Combination、Long‑term Causal Inference via Modeling Sequential Latent Confounding、A Theoretical Perspective: How to Prevent Model Collapse in Self‑consuming Training Loops | ① **两阶段非参数估计**（propensity / regression / 多重稳健） ② **序列潜在混杂假设扩展** ③ **递归稳定性理论**解释自生成数据循环的成功/失败 |
| **理论与评估** | 规模律、信息度量、对齐评估、模型逆向、鲁棒性 | (Mis)Fitting: A Survey of Scaling Laws、INFO‑SEDD、Universality of Conformal Prediction、A Model‑Centric Review of Deep Learning for Protein Design（综述） | ① **规模律细节复核**（变量影响） ② **离散数据 CTMC 信息估计**（INFO‑SEDD） ③ **Conformal 预测的最优性** |

---

## 二、方向详解与代表性工作

### 1. 大模型的多模态扩展与评估  

| 论文 | 核心贡献 | 方法亮点 | 任务/数据 | 关键实验 |
|------|----------|----------|-----------|----------|
| **M2‑omni** | 首个开源 omni‑MLLM 达到 GPT‑4o 竞争水平 | 统一 **多模态序列建模**，Step‑balance 处理不同模态数据量差异；动态自适应平衡在指令调优阶段保证各模态同步收敛 | 任意组合的音、视频、图像、文本输入，输出可交叉混合 | 在多个跨模态基准上与 GPT‑4o 对齐，保持纯文本任务的强鲁棒性 |
| **Exploring Graph Learning Tasks with Pure LLMs** | 系统评估 LLM 在图学习任务（节点分类、图分类、连通性预测等）中的表现 | 比较 **off‑the‑shelf** 与 **instruction‑tuned** LLM，关注 **few‑shot / zero‑shot**、结构理解、域迁移、鲁棒性；分析数据泄漏与计算开销 | 10+ 图学习基准，覆盖同构/异构图、稀疏/稠密 | LLM（特别是指令调优后）在 few‑shot 上显著优于传统 GNN，展现强域迁移与鲁棒性 |
| **TabGLM** | 首创 **表格 → 图 + 文本** 双模态自监督框架，提升异构特征学习 | 行 → 完全连通图 + 序列化文本；两端 **多模态自监督一致性最小化**；参数量显著低于现有深度表格模型 | 25 个公开表格基准（金融、医学、广告等） | AUC‑ROC 平均提升 5.56%；在特征异构程度高的表格上优势尤为明显 |
| **HEART** | 在空气质量（四种污染物）时序预测中加入 **Hybrid Enhanced Autoregressive Transformer**（注意力前置） | 将卷积‑解码器与 **注意力层** 串联，针对每种污染物自适应不同注意力布局 | 西班牙多个城市的多源气象+预测数据 | MSE 改善最高 22%，平均 7.5%；不同污染物对注意力布局敏感性被证实 |
| **ICU‑BERT** | 针对 ICU（MIMIC‑IV）异构时序数据的 **Transformer** 预训练 | 多任务预训练（预测 5 项临床指标），输入为 **多 token** 结构，结合 **生物医学 LLM** 的 dense embedding | 5+ ICU 监护任务，跨 4 个额外 ICU 数据集 | 在多数任务上与 SOTA 基准持平或超越，展示跨任务通用表征能力 |
| **DreamNet** | 首个 **梦境文本+REM‑EEG** 多模态情感/语义分析框架 | Transformer‑based 多模态注意力，支持纯文本（DNet‑T）与文本+EEG（DNet‑M）两种模式 | 1,500 条匿名梦境 + 同时段 EEG | 纯文本准确率 92.1% → 融合 EEG 提升至 99%，情感关联 (落‑焦虑 r=0.91) 获得显著验证 |

> **趋势**：从单模态向**全模态统一序列**转变；评价不仅关注**准确率**，还检视**跨模态一致性、数据泄漏、计算成本**等实际部署因素。

---

### 2. 强化学习、对齐与奖励设计  

| 论文 | 核心贡献 | 方法要点 | 实验/数据 |
|------|----------|----------|-----------|
| **Reward Shaping to Mitigate Reward Hacking in RLHF** | 系统化奖励形状原则：**奖励有界**、**快速上升后平缓收敛**；提出 **PAR (Preference As Reward)**，直接利用奖励模型内部偏好 | PAR 通过奖励模型的潜在偏好信号驱动 RL，具备 **方差降低** 与 **早停容忍** 两大特性 | 在 Gemma2‑2B 上，用 Ultrafeedback‑Binarized、HH‑RLHF 两数据集评测；AlpacaEval2.0 胜率提升 ≥5% |
| **Can RLHF be More Efficient with Imperfect Reward Models?** | 引入 **policy coverability** 概念，证明 **KL‑正则化** 让子最优策略仍能覆盖最优策略；提出 **TPO (Transfer Policy Optimization)** 理论框架 | TPO 在不完美奖励模型上进行 **策略迁移**；提供**子优化目标**的显式上界 | 在摘要生成任务上，结合 DPO、IPO、XPO 等基线，显著提升 win‑rate 与计算效率 |
| **Distilling Reinforcement Learning Algorithms for In‑Context Model‑Based Planning (DICP)** | 将 **模型‑基规划** 与 **Transformer** 的 **in‑context RL** 结合，**不显式学习 dynamics**，而是 **在上下文中共同学习** | 同时训练 **环境模型** 与 **策略改进**，在离线数据上实现 **元‑RL** | Darkroom、Meta‑World 等离散/连续环境；比现有模型‑自由及模型‑基方法表现更好，且交互成本更低 |
| **Efficient Reinforcement Learning by Guiding Generalist World Models with Non‑Curated Data** | 使用 **非整理、无
