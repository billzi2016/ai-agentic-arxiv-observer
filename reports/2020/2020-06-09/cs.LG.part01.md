# 2020-06-09 · cs.LG · Part 1/1

> 论文数：61 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2020‑06‑09 cs.LG 每日研究动态报告**  
（共 61 篇论文，全文依据摘要原文撰写，专有名词、模型、数据集均保持英文原形）

---

## 一、热点方向概览  

| 方向 | 代表性问题 | 关键技术/方法 | 主要实验/数据集 |
|------|-----------|---------------|-------------------|
| **1️⃣ 无监督领域自适应 & 类不平衡** | 域内类不平衡、跨域类分布漂移 | *Implicit Class‑Conditioned Domain Alignment*（采样式隐式对齐） | 多个视觉迁移基准（实验细节见论文 [1]） |
| **2️⃣ 深度强化学习（RL）安全、约束与效率** | 模型提取、约束 RL、元学习、模型‑基 RL、算法选择 | ① *Imitation‑learning‑based DRL extraction* [4] ② *Constrained episodic RL* [8] ③ *Variational Model‑Based Policy Optimization* (VMBPO) [45] ④ *Meta‑Learning Bandit Policies* [15] ⑤ *Regret‑Balancing Model Selection* [51] | Atari、MuJoCo、CartPole 等公共基准；现实临床模拟（[3]）、疾病传播 ABM（[7]） |
| **3️⃣ 图神经网络（GNN）& 结构化模型** | 信息瓶颈/over‑squashing、黑盒攻击、图‑Transformer、隐私保护 | *Bottleneck analysis* [28]；*PageRank‑like importance score* [9]；*GRaph‑Aware Transformer (GRAT)* [29]；*Locally Private GNN* (LDP) [56] | Cora、Pubmed、QM9、真实社交网络 |
| **4️⃣ 鲁棒性、隐私与安全** | 对抗攻击、成员推断、稳健分类、模型蒸馏 | *Robust‑optimal Bayes classifiers* [23]；*正则化对 Membership Inference 攻击的影响* [35]；*自蒸馏即实例标签平滑* [10] | 合成 Gaussian 分类、MNIST、CIFAR‑10、ImageNet |
| **5️⃣ 模型压缩、部署与硬件感知** | 端侧部署、稀疏化、张量分解、无数据剪枝 | *自动化设计空间探索* (RL‑驱动) [26]；*Iterative Synaptic Flow Pruning (SynFlow)* [47]；*MPS Tensor‑Train for LSTM* [44] | Arm Cortex‑A 系列、VGG/ResNet/CIFAR‑10/100、Tiny‑ImageNet |
| **6️⃣ 学习理论与可解释性** | 稳定预测、凸网络、PAC‑约束学习、核‑技巧 | *Stable Prediction via Seed Variable* [12]；*Input‑Output Convex Neural Nets (IOC‑NN)* [16]；*NP‑hard性与完全记忆的最优持续学习* [27]；*Coreset 规模与正则化* [42‑49] | 合成数据、MNIST、SVHN、真实医学数据 |
| **7️⃣ 生成模型、序列与不确定性预测** | 预测区间、时序 GAN、VAE 改进、图生成 | *PIVEN*（区间+值） [18]；*Conditional Sig‑WGAN* [41]；*Super‑Resolution VAE* [30]；*Disentangled Graph Generation* [36] | CARLA、QM9、CIFAR、金融时间序列 |
| **8️⃣ 医疗/临床与因果探索** | 剂量分配安全、早期预警、因果结构学习、缺失数据 | *Safe Efficacy Exploration Dose Allocation (SEEDA)* [3]; *机器学习早期预警系统* [53]; *因果发现‑RL* [58]; *VAE 处理缺失数据* [34] | 合成临床试验、巴西六家医院 EHR、真实药物实验 |
| **9️⃣ 元学习、Meta‑RL 与多任务** | Bandit 元学习、任务选择、MTL 表达式学习 | *Meta‑Learning Bandit Policies by Gradient Ascent* [15]; *Learning Functions to Study Multitask Learning* [59] | 合成 Bandit、序列标注（NER/QA） |
| **🔟 其他创新** | 递归深度自适应、显式 MPC‑ReLU 互译、交互式注意力学习、自动化学习‑概念漂移适应等 | *Learning‑to‑Stop* [13]；*Explicit Gradient Learning (EGL)* [61]; *Isotropic SGD* [14]; *Adaptive AutoML for Concept Drift* [60] | 多任务、自动驾驶、图像分类、概念漂移数据流 |

> **总体趋势**：  
> 1) **从算法到系统**——越来越多工作把单一算法提升到跨层次、跨硬件、跨隐私的系统级实现（如 [26]、[38]、[56]）。  
> 2) **安全与隐私并重**——模型提取、成员推断、对抗鲁棒性形成完整闭环研究链（[4]、[23]、[35]）。  
> 3) **理论驱动的可解释/稳健学习**——凸网络、稳定预测、PAC‑约束、Coreset 都在为大模型提供可解释的安全保证（[12]、[16]、[42‑49]）。  
> 4) **跨模态/结构化生成**——从图‑Transformer 到基于签名的时序 GAN，生成模型正向更高维、更多结构信息迈进（[29]、[41]、[36]）。  

---

## 二、代表性工作细化  

### 1️⃣ 隐式类条件域对齐（[1]）  
- **核心贡献**：提出一种 *sampling‑based implicit alignment*，摆脱对目标域伪标签的显式梯度优化，缓解伪标签偏差导致的误差累积。  
- **方法要点**：利用伪标签引导的采样策略实现隐式对齐；理论上证明“domain‑discriminator shortcut”在未对齐类中出现，并给出相应的对抗学习改进。  
- **实验**：在存在 **类内部不平衡** 与 **跨域类分布漂移** 的场景下显著优于传统对齐方法。  

### 2️⃣ DRL 模型提取攻击（[4]）  
- **核心贡献**：首个针对 **深度强化学习** 的模型抽取攻击，将抽取过程等价于 **模仿学习**。  
- **技术路线**：① 构建分类器识别目标 DRL 的训练算法族（基于行为输出）; ② 采用最新的模仿学习（如 GAIL、Behavioral Cloning）复制策略。  
- **实验**：在 Atari、MuJoCo 环境中恢复模型的策略与原始模型 **高保真度**；展示两大危害：提升对抗攻击成功率、规避 DNN 水印。  

### 3️⃣ GNN 信息瓶颈与 Over‑Squashing（[28]）  
- **发现**：在长路径上聚合信息时，消息被压缩到固定维度向量，导致 **信息过度压缩**（over‑squashing）。  
- **比较**：GCN、GIN 更易受瓶颈影响；GAT、GGNN 通过自适应注意力缓解程度更低。  
- **修复实验**：简单的 **图结构重连**（增加跨层边）即可显著提升多项长距离任务的 SOTA 结果。  

### 4️⃣ 稳定预测（[12]）  
- **问题**：在未知测试分布（可能与训练分布完全不同）下，传统模型依赖的 **非因果** 相关性会导致不稳定。  
- **方案**：基于 **种子变量** 的条件独立性检验，自动分离 **因果变量** 与 **噪声变量**；仅使用因果变量进行预测。  
- **理论**：证明在因果变量与响应之间的因果关系不随分布变化而改变，算法能够 **精确辨别** 因果/非因果特征。  
- **实验**：在合成与真实医学数据上均优于最先进的稳健学习方法。  

### 5️⃣ 输入‑输出凸神经网络（[16]）  
- **约束**：除第一层外所有权重 **非负**，激活函数 **单调且凸**（如 Softplus）。  
- **发现**：① 自正则化，显著抑制过拟合；② 与普通 MLP/普通 ConvNet 性能相当；③ 对噪声标签具有天然鲁棒性。  
- **实验**：在 CIFAR‑10/100、MNIST、Fashion‑MNIST 使用三种网络结构验证。  

### 6️⃣ 自动化设计空间探索（[26]）  
- **系统**：一个 **RL‑驱动的搜索框架**，在 **Arm Cortex‑A** CPUs 上联合考虑 **模型结构、算子实现、量化/剪枝** 等多层次优化。  
- **结果**：在 ResNet‑50、MobileNet‑V2 等 SOTA DNN 上实现 **最高 4× 加速**、**>2× 内存降低**，精度几乎不损失。  

### 7️⃣ 无数据剪枝（SynFlow）—[47]  
- **创新**：提出 **Synaptic Flow Conservation Law**，解释传统梯度剪枝在初始化阶段出现的 **layer‑collapse**；基于该守恒律设计 **Iterative Synaptic Flow Pruning**，全程不访问训练数据。  
- **表现**：在 VGG‑16、ResNet‑50、CIFAR‑10/100、Tiny‑ImageNet 上在 **99.99%** 稀疏度仍保持竞争或更佳的准确率。  

### 8️⃣ 预测区间 + 具体值网络（PIVEN）—[18]  
- **目标**：同时输出 **置信区间 (PI)** 与 **点预测**，且点预测必在区间内。  
- **损失**：上下界共同决定点预测，避免额外的网络分支；对 PI 分布不作假设。  
- **实验**：在 UCI 回归基准、ImageNet‑Regression 任務以及大型图像数据集上均实现 **更紧的区间** 与 **相当的点预测误差**。  

### 9️⃣ 兼顾隐私的 GNN（[56]）  
- **隐私模型**：采用 **Local Differential Privacy (LDP)** 对每个节点的特征进行随机化编码；提出 **KProp**（多跳聚合）在服务器端进行去噪。  
- **理论**：提供形式化的 LDP 隐私保证；证明在噪声注入后仍能保留 **可接受的分类精度**。  

### 🔟 其他亮点  

| 论文 | 关键点 | 实验/数据 |
|------|--------|------------|
| **[2]** | 将 **ReLU DNN** 与 **Piecewise‑Affine (PWA)** 关联，用于 **显式 MPC** 表示与逆向  | 线性/二次规划逆向问题 |
| **[3]** | **SEEDA**：安全剂量分配，兼顾累计疗效与毒性约束；推出 **SEEDA‑Plateau** 适用于效力上升‑平台型药物 | 合成 + 真实临床数据 |
| **[5]** | 基于 **语义观测** 的逆强化学习，学习交通规则；利用 **CARLA** 语义分割 | CARLA 驾驶模拟 |
| **[6]** | **Neural Physicist (NeurPhy)**：VAE + Neural Process + 非线性
