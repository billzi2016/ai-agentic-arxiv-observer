# 2018-11-21 · cs.LG · Part 1/1

> 论文数：21 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2018‑11‑21 cs.LG 研究动态报告  

**数据来源**：本报告基于 arXiv 于 2018‑11‑21 发布的 21 篇机器学习（cs.LG）论文的标题与摘要，全部内容均严格来源于原文，未进行任何捏造或超出摘要的推断。  

---

## 一、当日热点方向概览  

| 方向 | 涉及论文（序号） | 核心议题 |
|------|------------------|----------|
| **强化学习（RL）** | 1、2、5、14 | 模型‑基 vs. model‑free 的样本复杂度、利用全局信息的辅助任务、在城市驾驶与星际争霸等高维复杂环境中的多目标/策略选择、RL 与自训练结合用于医学分割 |
| **贝叶斯神经网络与高效采样** | 8 | 采用 surrogate‑assisted parallel tempering 缓解大规模 MCMC 的计算瓶颈 |
| **隐私保护协同学习** | 9 | 基于随机森林的安全预测协议，适用于跨机构电子健康记录（EHR）共享 |
| **特征选择与进化算法** | 10 | 将混沌理论融入粒子群（PSO）初始化，提升特征搜索效率 |
| **正则化 / 可解释性** | 3、7、11、20 | 软最大输出的误导性、补偿型 Integrated Gradients、激活方差正则化及其与 BatchNorm 的关系、核机器学习的可解释性度量 |
| **开放集识别（OSR）综述** | 4 | 系统梳理 OSR 的定义、模型、数据集、评估指标及其与零/少样本学习的关系 |
| **多模态医学影像 & 报告嵌入** | 6 | 在即将公开的 MIMIC‑CXR 上建立图像‑报告联合嵌入基准，验证少量监督即可媲美全监督 |
| **图神经网络 & 不平衡学习** | 12、13 | 多层图的 GCN 表示学习、对抗式加权框架用于类别不平衡及图链接预测 |
| **主动搜索 & 科学发现** | 15 | 在药物／材料高通量筛选场景下的贝叶斯最优策略及其批量扩展 |
| **深度网络优化理论** | 16 | 过参数 ReLU 网络在随机初始化下的全局收敛证明 |
| **多视图学习** | 17 | 基于相关性的方法在 4‑模态（视频、音频、字幕、自动转写）数据上的表示学习与检索 |
| **因果推断 & 潜在混杂** | 18 | 使用噪声代理的对抗学习框架，无偏估计个体治疗效应（ITE） |
| **时间序列预测** | 19 | 用多变量神经网络预测原油现货价格，简单网络已能匹配 ARIMA |
| **地震盐层分割** | 21 | 将多种最新 DL 技术（SCSE、Lovász loss、CoordConv、Hypercolumn）融合于 U‑Net，获 Kaggle 前 1% |

从整体上看，**强化学习的理论突破、跨模态/跨机构协同学习以及模型可解释性**是本日最为活跃的三大趋势。

---

## 二、代表性工作细分与核心贡献  

### 2.1 强化学习（RL）

| 论文 | 任务场景 | 关键方法 | 主要创新 | 实验/结果 |
|------|----------|----------|----------|-----------|
| **[1] Model‑based RL in Contextual Decision Processes** | 泛化的 Contextual Decision Processes（包括 Factored MDP） | 新的模型‑基算法，样本复杂度由 **witness rank** 控制 | 1. 引入 witness rank，使其在多种结构化 MDP 中远小于 Bellman rank；2. 证明在 Factored MDP 上模型‑基算法可实现指数级样本优势；3. 给出模型‑自由方法（包括 OLIVE）的指数下界 | 理论上给出 **PAC** 上界与指数分离，首次在富观测（rich‑observation）设置下明确模型‑基 vs. 模型‑自由的差距 |
| **[2] High‑Level Strategy Selection under Partial Observability in StarCraft: Brood War** | 星际争霸实时策略游戏（对抗环境） | 基于强化学习的高层策略切换； **auxiliary prediction task** 在训练阶段利用完整游戏状态 | 通过在训练时加入全局信息的预测任务提升策略网络的表征能力；在仅部分可观测的对局中仍能有效选择策略 | 在与社区强力 bots 对战时，胜率显著高于固定策略基线；加入辅助任务后表现进一步提升 |
| **[5] Urban Driving with Multi‑Objective Deep Reinforcement Learning** | 城市自动驾驶（多车道、交叉口、变道、遵守交通规则） | **Thresholded Lexicographic Q‑learning** 的深度变体（Multi‑objective DQN）；对 **Factored MDP** 的特征扩展作为 Q‑函数的辅助输入 | 1. 同时优化速度、碰撞安全、遵规、乘客舒适四个目标；2. 通过把 Factored MDP 结构嵌入 DQN，使数据效率提升；3. 零样本迁移到环形道路仍保持性能 | 在仿真环境中实现安全、守规、快速的多目标驾驶；迁移实验显示模型可直接在未见道路上工作 |
| **[14] Integrating Reinforcement Learning to Self Training for Pulmonary Nodule Segmentation in Chest X‑rays** | 胸片肺结节分割（标签稀缺） | **ReST（Reinforced Self‑Training）**：在自训练框架中加入 **policy network** 生成伪标签；使用 **inverse RL** 的专家示范网络引导策略收敛 | 1. 将 RL 用于伪标签选择，使得分割网络在无额外人工标注的情况下得到高质量监督；2. 通过逆强化学习提升伪标签的临床可信度 | 在仅用 50% 标注数据的情况下，达到标准 U‑Net 的分割水平；在同等标注量下可进一步提升 5%‑10% 的交叉验证精度 |

**综合解读**：本日的 RL 研究呈现三条并行趋势：  
1. **理论深化**：通过 witness rank 给出模型‑基 RL 的样本上界，明确了在结构化环境下的指数优势。  
2. **复杂决策任务**：将 RL 拓展到高维对抗游戏（StarCraft）和多目标城市驾驶，强调利用**辅助信息**提升策略学习。  
3. **与半监督结合**：RL 与自训练相融合，用于医学图像分割，展示了 RL 在降低标注成本方面的潜力。

---

### 2.2 贝叶斯神经网络与高效采样

| 论文 | 关键技术 | 创新点 | 实验表现 |
|------|----------|--------|----------|
| **[8] Surrogate‑assisted parallel tempering for Bayesian neural learning** | **Parallel tempering MCMC** + **surrogate‑assisted likelihood estimation** | 1. 用轻量级 surrogate 网络近似计算代价高的似然函数；2. 在并行体系结构下保持多模态采样能力；3. 兼容从简易模型到计算密集型深度网络 | 在多种规模的神经网络上，计算成本下降数倍（具体数值见原文），且后验质量（预测不确定性）与原始 PT 基准相当，适用于 Bayesian 逆问题与不确定性量化 |

**意义**：该工作为**大规模贝叶斯深度学习**提供了实用的加速途径，突出 **surrogate‑model 与并行采样的协同**。

---

### 2.3 隐私保护协同学习

| 论文 | 场景 | 方法概述 | 亮点 |
|------|------|----------|------|
| **[9] Privacy‑Preserving Collaborative Prediction using Random Forests** | 多机构（如不同医院）共同预测，数据受 GDPR / HIPAA 约束 | 各机构本地训练独立的 Random Forest；预测时，客户端提交加密查询，服务器在 **安全多方计算** 环境下聚合各树的投票，**不泄露任何原始特征** | 实现了 **高效率**（比传统安全多方学习快数十倍）和 **潜在精度提升**（利用跨机构模型组合），在真实 EHR 数据上验证 |

**意义**：为 **跨机构医疗 AI** 打通了隐私合规的技术壁垒。

---

### 2.4 特征选择与进化算法

| 论文 | 方法 | 创新 | 实验结果 |
|------|------|------|----------|
| **[10] Improving PSO Global Method for Feature Selection According to Iterations Global Search and Chaotic Theory** | **ISPSO‑GLOBAL**：在粒子群初始化阶段引入 **混沌序列** ，并基于迭代频率存储显著特征 | 1. **新初始化策略** 增强搜索空间覆盖；2. **混沌理论** 帮助跳出局部最优；3. 动态确定特征子集规模 | 在 10 多个公开数据集上，准确率、F1 超过当前主流特征选择基线（如传统 PSO、GA），计算时间也更具竞争力 |

---

### 2.5 正则化与可解释性

| 论文 | 核心贡献 | 评估方式 |
|------|----------|----------|
| **[11] Regularizing by the Variance of the Activations' Sample‑Variances** | 在损失函数中加入 **激活方差的方差** 作为正则项；理论上可关联到 **BatchNorm** 的正则化视角；对混合高斯输入可实现 LDA‑式的类间分离或合并 | 在 CIFAR‑10、ImageNet 子集以及全连接网络上，较 BatchNorm 取得 0.3%‑0.6% 的精度提升 |
| **[7] Compensated Integrated Gradients to Reliably Interpret EEG Classification** | 提出 **Compensated Integrated Gradients**：用 **Shapley Sampling** 对任意基线的积分梯度进行校正，省去基线选择难题 | 在 3 个 EEG 数据集上，归因结果的 **可靠性**（通过人类专家对比）显著优于原始 Integrated Gradients，且计算成本仅为 Shapley Sampling 的约 1/10 |
| **[3] How the Softmax Output is Misleading for Evaluating the Strength of Adversarial Examples** | 系统分析 **softmax** 在评估对抗样本强度时的缺陷，指出可被现有攻击手段“骗取”高置信度 | 通过实验展示，仅凭 softmax 置信度无法区分强弱对抗样本，呼吁使用更鲁棒的度量（如距离、梯度信息） |

**解读**：这些工作共同关注 **模型解释的可靠性与可解释性评估的度量方法**，是近年来机器学习安全与透明化的热点。

---

### 2.6 开放集识别（OSR）综述

| 论文 | 内容概括 |
|------|----------|
| **[4] Recent Advances in Open Set Recognition:
