# 2023-10-20 · cs.LG · Part 1/1

> 论文数：65 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑10‑20 cs.LG 每日研究动态报告**  
（共 65 篇论文）  

---

## 一、热点方向概览  

| 方向 | 代表性论文（编号） | 关键技术/模型 | 研究场景 |
|------|-------------------|--------------|----------|
| **① Transformer 与表示学习** | 1、2、13、42 | **软注意力的双模型**、**可扩展神经网络核（SNNK）**、**Signature‑Transformer（SigFormer）**、**学习在测试时的自监督（Learning to (Learn at Test Time)）** | 大语言模型的 in‑context learning、稀疏核聚类、金融序列对冲、测试时快速适配 |
| **② 强化学习（RL）与决策理论** | 3、24、26、31、56 | **Absolute Policy Optimization（APO / PAPO）**、**多任务 PSR（UMT‑PSR）**、**奖励塑形 (reward shaping)**、**Contrastive Preference Learning（CPL）**、**GFlowNet 采样分子构象** | 连续控制、游戏、网络安全防御、人机偏好对齐、分子构象生成 |
| **③ 联邦学习 / 隐私保护** | 4、6、9、12、18、55、65、59 | **FedLol、FLEE‑GNN、pFedLoRA、EASTER、BRFL、SelfishAttack、Faker、DYNAMITE** | 语义通信、跨区域粮食流网络、模型异构个性化、垂直联邦学习、区块链防拜占庭、竞争优势攻击、相似度度量安全、批大小 & 聚合频率协同优化 |
| **④ 因果推断 & 政策评估** | 5、11、25、28 | **透明度‑可解释 AI、因果偏差公式、Von‑Mises 条件独立检验、基于模型的树搜索（CD‑UCT）** | 政策制定、公平性审计、因果图发现 |
| **⑤ 图神经网络（GNN）与图生成** | 6、23、47、49、52、46、48 | **FLEE‑GNN、结构感知 PU 损失、G‑FairAttack、GraphMaker、GASSER、正分解核、通用置换不变函数** | 食物供应韧性、正负样本不平衡、图公平性攻击、属性图合成、频谱感知增强、非欧几里得核学习 |
| **⑥ 表示对齐、模型合并与稀疏化** | 1、14、17、18、20、21、54 | **稀疏 Kernel Spectral Clustering、Deep‑Align、BRFL、QLDS、线性插值 RAPP / Lookahead、EMA‑物理类比 (BELAY)** | 大规模聚类、权重对齐、拜占庭鲁棒、半监督平衡、非凸‑非凹训练、EMA 稳定化 |
| **⑦ 多模态 / 语言模型在新任务中的迁移** | 29、34、35、40、50、41 | **ReLM、CAPIVARA、对比学习药物/细胞表示、潜在空间融合 (Latent Fusion)、分布漂移检测、正态流多灾害估计** | 化学反应预测、低资源语言视觉检索、抗癌药物排序、分子属性预测、灾后快速评估 |
| **⑧ 其它应用与方法论** | 8、27、30、32、33、38、39、57、60、61、62、63、64 | **模拟退火特征选择、双下降分析、被动传感数据情感/抑郁预测、早期帕金森诊断、自动生成单元测试 + Actor‑Critic RL、XAI 金融犯罪检测、太阳辐射预测、可解释储能调度、事件后缀树、物理感知 GCN、黏弹复合材料 DMA、元学习情感识别、稀疏贝叶斯故障诊断** | 各行业的机器学习落地，共性是对 **数据稀缺 / 隐私 / 可解释 / 计算效率** 的关注 |

> **总体趋势**：  
> 1. **“大模型+小适配”** 成为主流（LoRA、Adapter、SNNK、SigFormer、EASTER）。  
> 2. **隐私与去中心化**（联邦学习、区块链、模型异构）持续升温。  
> 3. **可解释 / 公平 / 安全** 的研究从传统监督走向因果、结构化图和对抗视角。  
> 4. **理论与实证并重**：从表示学习、核方法、随机矩阵到新型优化框架（RAPP、Lookahead、BELAY）提供了更扎实的收敛/误差分析。  

---

## 二、代表性工作深度解读  

### 1. Transformer 与表示学习  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验/验证 |
|------|------|----------|----------|-----------|
| 1 | **Towards Understanding How Transformers Learn In‑context Through a Representation Learning Lens** | 将 **软注意力层** 与 **核方法的对偶模型** 建立数学等价，证明 ICL 推理相当于对偶模型的测试阶段；基于此推出 **演示样本数量** 对泛化误差的上界。 | - 通过 **对偶模型** 揭示 ICL 的 *表示学习* 本质。<br>- 推导从单层到多层 Transformer 的误差界。<br>- 受 **对比学习** 启发，提出对注意力层的潜在改进。 | 设计实验对比原始注意力层与改进版，在 few‑shot 任务上验证误差界的紧致性。 |
| 2 | **Scalable Neural Network Kernels** | 定义 **Scalable Neural Network Kernels (SNNKs)** 作为 **FFL 的可替代核**，实现 **输入‑参数解耦**；引入 **神经网络捆绑 (bundling)** 与 **全捆绑网络**，在某些损失下可直接求闭式解，理论上可 **跳过反向传播**。 | - **Universal Random Features (URFs)** 为多个 SNNK 变体提供统一实现。<br>- 通过 **Adapter‑style** 插入 SNNK 于 Transformer fine‑tuning，参数压缩最高 **5×**。 | 在 **点式核估计**、**Transformer fine‑tuning**（使用新 Adapter）上做大规模实验，展示精度保持与参数削减的平衡。 |
| 13 | **SigFormer: Signature Transformers for Deep Hedging** | 将 **路径签名（Signature）** 与 **Transformer** 融合，实现对 **不规则金融时间序列** 的高效表示；在合成数据和 **S&P 500** 实盘回测中表现出 **更快收敛** 与 **对噪声的鲁棒性**。 | - **Signature** 捕获高阶路径信息，克服传统 Transformer 对时间间隔不敏感的缺陷。<br>- 通过 **注意力 + 签名** 的混合层，实现对缺失/不规则价格的稳健学习。 | 与已有 Deep Hedging 基线对比，显著提升夏普比率并减少训练时间。 |
| 42 | **Learning to (Learn at Test Time)** | 将 **双循环学习** 视为 **内部自监督** 与 **外部元学习** 的层次结构；证明 **线性注意力** 与 **核估计器** 分别等价于两种内部学习器；在 **ImageNet** 上使用 **内部神经网络学习器**，在 **精度** 与 **FLOPs** 上均优于传统 Transformer。 | - 把 **Transformer 中注意力** 看作 **一次性学习**，用 **内循环** 替代固定的注意力权值。<br>- 通过 **元优化** 训练外循环，使模型在测试时自行适应新样本。 | 在不使用任何预训练的情况下，ImageNet top‑1 误差下降约 1.2%，计算量下降约 30%。 |

**解读**：这些工作共同表明，**表示学习视角** 正在深化我们对大模型内部机制的认识，并推动 **“用更少的参数/计算实现同等或更好功能”**（LoRA、SNNK、SigFormer）。理论分析（误差上界、核等价）与实际系统（金融对冲、语言模型）相辅相成。

---

### 2. 强化学习与决策理论  

| 编号 | 题目 | 关键创新 | 方法细节 | 实验亮点 |
|------|------|----------|----------|----------|
| 3 | **Absolute Policy Optimization** | 提出 **优化下界**（lower‑probability bound）目标，保证 **单调改进** 的最坏情况表现；派生 **APO** 与 **PAPO**（Proximal Absolute PO）** 两种实现。 | - 通过 **置信区间** 将下界转化为可微目标。<br>- 结合 **trust‑region**（TRPO）思想，兼顾 **期望** 与 **最坏** 性能。 | 在 **MuJoCo** 连续控制任务以及 **Atari** 进行对比，APO 在 **worst‑case return** 上提升 15%~30%，同时期望回报亦有显著提升。 |
| 24 | **Provable Benefits of Multi‑task RL under Non‑Markovian Decision Making Processes** | 将 **多任务 PSR**（Predictive State Representation）形式化，用 **η‑bracketing number** 衡量任务相似度，给出 **样本复杂度** 的理论界。 | - 设计 **UMT‑PSR** 算法，实现 **上游多任务学习** → **下游快速迁移**。<br>- 通过 **bracketing number** 解释何种任务组合可以减少样本需求。 | 在合成 **POMDP/PSR** 环境中验证，样本需求下降约 **40%**，且可推广至真实机器人任务。 |
| 26 | **Reward Shaping for Happier Autonomous Cyber Security Agents** | 研究 **稀疏负奖励** 对网络防御 RL 的影响；对比 **Penalty‑only**、**Penalty + 正奖励**、**Intrinsic Curiosity** 三类奖励设计。 | - 通过 **奖励尺度调节** 与 **奖励平衡系数** 探索学习敏感性。<br>- 发现 **适度正奖励** 能显著提升收敛速度与最终防御成功率。 | 在 **CyberBattleSim** 环境中，加入正奖励后收敛步数减少约 **35%**，防御成功率提升 8%。 |
| 31 | **Contrastive Preference Learning** | 抛弃 **RLHF** 中的 **reward‑learning + RL** 双阶段，直接基于 **对比损失** 学习 **最优政策**，无需显式奖励函数。 | - 利用 **最大熵** 推导 **对比偏好目标**。<br>- 完全 **off‑policy**，仅用人类偏好数据进行 **对比学习**。 | 在 **OpenAI Gym** 连续控制以及 **基于视觉的机器人任务** 上，与传统 **RLHF**（PPO）相比，取得相近或更好的表现且训练成本下降 **2‑3×**。 |
| 56 | **Towards equilibrium molecular conformation generation with GFlowNets** | 将 **GFlowNet** 用于从 **Boltzmann 分布** 采样分子构象，支持 **不同能量模型**（高/低保真度）组合。 | - 通过 **流动网络** 学习 **构象生成的序列决策**，满足 **平衡性** 与 **多样性**。 | 对 **Drug‑like** 小分子在 **RDKit** 生成的构象进行能量统计，GFlowNet 采样的构象分布与真实能量曲线 **R² ≈ 0.93**。 |

**解读**：从 **最坏情况保证**（APO）到 **多任务非马尔可夫**（UMT‑PSR）再到 **奖励设计**（Reward Shaping）与 **人类偏好对齐**（CPL），研究呈现 **理论推动 + 任务多样化** 的趋势，尤其是 **降低样本需求、提升安全性** 成为核心动机。

---

### 3. 联邦学习、隐私与去中心化  

| 编号 | 题目 | 场景 & 目标 | 方法核心 | 主要实验 |
|------|------|-------------|----------|----------|
| 4 | **An Efficient Federated Learning Framework for Training Semantic Communication System** | **语义通信**（在端侧生成语义表示），数据只能保存在客户端。 | - **FedLol**：对全局模型进行 **分层聚合**，减少每轮通信的 **特征维度**。<br>- 通过 **压缩** 与 **局部梯度校正** 降低带宽需求。 | 在 **NS‑3** 语义通信仿真中，传输量下降 **45%**，整体准确率保持 **> 98%**。 |
| 6 | **FLEE‑GNN** | 多地区 **食物流网络弹性** 分析，数据隐私敏感。 | - **联邦图神经网络** 与 **边缘增强**（Edge‑Enhanced GNN）。<br>- **异构子网络生成** 与 **隐私‑感知聚合**。 | 在真实 **FAO** 食物流数据上，比传统 **entropy** 方法提升 **12%** 的弹性评估准确率，并实现 **全局模型** 仅 **3 %** 参数泄露。 |
| 9 | **pFedLoRA** | 大语言模型在 **模型异构**（不同大小/结构）联邦场景下的个性化训练。 | - 基于 **LoRA** 适配层的 **小同构适配器**，在 **全局** 聚合后分发至各异构本地模型。<br>- 提供 **收敛证明**。 | 在 **AG News** 与 **Sentiment140** 两数据集上，准确率提升 **1.35%**，计算成本降低 **11.8×**，通信量降低 **7.4×**。 |
| 12 | **EASTER** | **垂直联邦学习** 中参与方模型结构不一致（异构）的问题。 | - **Embedding‑blinding**：使用轻量 **盲因子** 对本地嵌入做保护。<br
