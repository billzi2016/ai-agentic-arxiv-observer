# 2018-11-28 · cs.LG · Part 1/1

> 论文数：24 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2018‑11‑28  cs.LG 研究动态报告**  
（共 24 篇论文，全部基于提供的标题与摘要撰写，未经任何推断或虚构）

---

## 一、当日研究热点概览  

| 热点方向 | 代表性论文（序号） | 关键关键词 |
|----------|-------------------|------------|
| **个体化医学模型 & 临床预测** | 1、23 | Individual Survival Distribution、Deep Learning、ICD‑code prediction |
| **多标签/多任务学习与搜索空间自动化** | 2、9、15 | MEKA、GIRNet、阈值结构、Online learning |
| **强化学习中的无监督/样本高效控制** | 3、8、21、15 | Non‑Parametric Discriminative Rewards、Trajectory imitation、Motor primitives、阈值策略 |
| **生成模型、半监督与跨模态学习** | 6、7、14、24 | BiGAN、Triplet loss、Deep Collective Matrix Factorization、WaveletNet、Cost‑prediction |
| **安全、鲁棒性与可解释性** | 4、5、11、16、20、19 | Formal verification、Adversarial GAN、Gradient‑free attack、公平性、解释型 IDS、共享表示几何 |
| **分布式与联邦学习** | 10 | Federated Distillation、Federated Augmentation、非 IID |
| **持续学习与经验回放** | 18 | Experience Replay、Catastrophic forgetting |
| **数据质量、算法选择与不确定性管理** | 12、17、22 | Automated algorithm selection、Uncertainty quantification、Unrepresentative video data |
| **时间序列与预测模型** | 13 | Ridge Polynomial Neural Network、Error‑Output Feedback |

> **总体趋势**：2020 年前后，机器学习研究正从“模型性能突破”转向 **模型可靠性、可解释性、数据质量以及资源受限环境的高效训练**。本日论文集中，多篇工作提出 **新颖评估指标、系统级验证框架或轻量化网络结构**，显示学术界对 **安全、公平、效率** 的共同关注。

---

## 二、代表性工作细分与核心贡献  

### 1. 个体化医学模型与临床预测  
- **[1] Effective Ways to Build and Evaluate Individual Survival Distributions**  
  - **问题**：传统 Cox‑hazard、单时间点模型、Kaplan‑Meier 均只能给出风险分数或整体的生存曲线，缺乏对单个患者随时间的完整生存概率分布。  
  - **贡献**：系统化提出 **Individual Survival Distribution (ISD)** 的概念，比较 **Cox 扩展、Accelerated Failure Time、Random Survival Forests 扩展、Multi‑Task Logistic Regression** 四类 ISD 方法。  
  - **评估创新**：除了 **Concordance、1‑Calibration、Brier score、L1‑loss**，首次引入 **D‑Calibration** 来检验模型概率估计的意义（即预测分布是否在统计上可靠）。  
  - **实验**：在多个公开生存数据集上对比，展示 D‑Calibration 与其他度量的差异与互补性。  

- **[23] Disease phenotyping using deep learning: A diabetes case study**  
  - **问题**：ICD 码虽是临床信息抽取的标准，但编码质量参差不齐，影响基于码的队列检索与流行病学分析。  
  - **方法**：构建 **深度学习** 模型（具体网络结构未在摘要中说明），输入包括 **人口统计信息、实验室结果、用药记录、历史 ICD 码**，并考虑 **编码者决策过程的建模**。  
  - **结果**：在糖尿病、急性肾功能衰竭、慢性肾疾病三类病症上均达到 **高准确率**；并通过 **盲测临床专家** 对比，模型在纠正编码错误方面优于人工编码。  

> **意义**：两篇工作均强调 **从个体层面提供可解释且可量化的医学预测**，为精准医疗提供更加细粒度的决策依据。

---

### 2. 多标签/多任务学习与搜索空间自动化  

- **[2] Multi-label classification search space in the MEKA software**  
  - **工作**：系统化梳理 **MEKA**（多标签学习）与 **WEKA**（单标签学习）中共 **54** 种算法（26 种 MLC + 28 种 SLC），并给出每种算法的 **超参数、依赖关系、约束**。  
  - **创新**：提出 **上下文无关文法 (context‑free grammar)**，形式化描述所有合法的 **算法组合搜索空间**，为自动化的 **算法配置/选择** 提供理论基础。  

- **[9] GIRNet: Interleaved Multi-Task Recurrent State Sequence Models**  
  - **任务**：在 **代码切换（code‑switched）** 文本或需要 **位置敏感** 标签的任务中，如何利用已有的 **辅助任务**（如整体情感分类）提升主任务的标注质量。  
  - **模型**：**GIRNet** 通过 **门控（gated）** 将多个 **auxiliary RNN** 的状态序列在每个时间步 **动态融合** 成 **复合状态**，随后用于主任务的预测。  
  - **优势**：相比 **cross‑stitch**、**sluice** 等多任务网络，GIRNet 能在 **位置粒度** 上选择最合适的“专家”。在 **代码切换情感分类、POS 标注** 与 **单语段落目标情感标注** 三个任务上均实现 **新纪录**。  

- **[15] A Structure‑aware Online Learning Algorithm for Markov Decision Processes**  
  - **背景**：对 **无限时域平均奖励 MDP**，在特定条件下最优策略为 **阈值策略**（policy is a step function of a state variable）。  
  - **方法**：提出 **结构感知（structure‑aware）** 在线 RL 算法，在学习过程中 **强制搜索空间只包含阈值型策略**，显著降低存储与计算代价。  
  - **实验**：在 **能耗传感** 与 **队列管理** 两类真实场景中，收敛速度比传统 Q‑learning、SARSA 快数倍。  

> **共同点**：三篇工作均围绕 **“怎样在大规模模型/任务空间中快速找到合适子结构”**，通过 **搜索空间约束 (grammar / gating / 阈值结构)** 提升 **学习效率** 与 **可解释性**。

---

### 3. 强化学习、模拟与运动控制  

- **[3] Unsupervised Control Through Non‑Parametric Discriminative Rewards**  
  - **目标**：在 **无奖励**、**无专家轨迹** 情形下让智能体学会达成感知目标。  
  - **核心**：同时学习 **目标条件策略** 与 **基于相似度的奖励函数**（非参数判别式），形成 **合作博弈**；奖励衡量 **可控特征的相似度**，而非像素空间的欧氏距离。  
  - **实验**：在 **Atari、DeepMind Control Suite、DeepMind Lab** 三大基准上，能够 **无监督** 学到多样化目标达成行为。  

- **[8] Trajectory‑based Learning for Ball‑in‑Maze Games**  
  - **挑战**：**Ball‑in‑Maze** 具有 **极稀疏奖励**，传统深度 RL 需要极多交互。  
  - **策略**：利用 **模拟器** 自动生成 **有限数量的轨迹**（非人工），在学习阶段作为 **示例** 引导策略搜索。  
  - **结果**：相比纯粹的深度 RL，样本效率提升 **2‑3 倍**；同时指出 **轨迹质量、分布偏差** 对稀疏奖励任务的影响。  

- **[21] Neural probabilistic motor primitives for humanoid control**  
  - **任务**：为高维 **仿真 humanoid** 学习 **单一的运动模块** 能够覆盖多种行为。  
  - **架构**：**逆模型 + 潜变量瓶颈** 的 “Motor Primitive” 网络，离线压缩 **数千专家策略** 成 **嵌入空间**。  
  - **特性**：  
    1. **一次性** 通过 **线性反馈策略克隆** 完成离线复制（两种克隆方法对比）。  
    2. **一键模仿**（one‑shot imitation）未见轨迹即可生成自然运动。  
    3. 可再训练上层控制器复用该嵌入，实现 **新任务的快速迁移**。  

> **趋势**：强化学习正向 **利用少量结构化信息（轨迹、运动原语）** 迁移学习与 **离线批量学习** 方向倾斜，以突破 **样本稀缺** 与 **高维控制** 的瓶颈。

---

### 4. 生成模型、半监督学习与轻量化网络  

- **[6] Semi‑supervised learning with Bidirectional GANs**  
  - **创新点**：在 **BiGAN**（生成器–逆生成器）框架中加入 **Triplet loss**，对潜空间的 **判别式表示** 进行约束。  
  - **效果**：在 **CIFAR‑10** 与 **SVHN** 上，所学潜在特征既可用于 **生成新图像**，也在 **分类、图像检索** 中表现优于仅使用对抗损失的基线。  

- **[7] Deep Collective Matrix Factorization for Augmented Multi‑View Learning**  
  - **背景**：**CMF** 通过共有潜因子在多矩阵间传递信息，但线性假设限制了对 **复杂非线性交互** 的表达。  
  - **方法**：提出 **dCMF**，使用 **深度神经网络** 替代线性映射，以捕捉高阶交互；并通过 **多任务贝叶斯优化** 同时调优所有子模型的超参数。  
  - **实验**：在 **推荐系统** 与 **基因‑疾病关联预测** 两大任务上显著超越传统 CMF 与最新的 **矩阵补全** 方法。  

- **[14] WaveletNet: Logarithmic Scale Efficient Convolutional Neural Networks for Edge Devices**  
  - **设计**：在 **depthwise convolution** 基础上，引入 **wavelet convolution** 与 **depthwise fast wavelet transform** 两个新层。  
  - **计算优势**：通过 **打破通道对称性** 与 **快速小波算法**，将每个卷积块的复杂度压缩至 **O(log D / D)**（D 为通道数），远低于普通 depthwise‑sep‑conv。  
  - **实验**：在 **CIFAR‑10** 与 **ImageNet** 上，与 **MobileNetV2** 等同类轻量网络相比保持或提升精度，同时显著降低 FLOPs 与存储。  

- **[24] Predicting the Computational Cost of Deep Learning Models**  
  - **问题**：传统 **线性 FLOPs ↔︎ 时间** 估计在 **数据加载、并行瓶颈** 等场景失效。  
  - **方案**：训练一个 **专用深度网络** 预测 **子模块执行时间**（如卷积、BN、全连接），再将子模块时间相加得到 **整体训练时长** 估计。  
  - **优势**：能够捕捉 **非线性因素**（内存带宽、GPU 调度等），并对 **未见硬件‑模型组合** 具备一定的外推能力，为 **硬件选型与资源规划** 提供更可靠的决策依据。  

> **共性**：这些工作均在 **模型表达能力** 与 **资源/效率** 两方面进行创新，体现了 **“高效深度学习”** 的研究潮流。

---

### 5. 安全、鲁棒性与可解释性  

| 论文 | 关键技术 | 主要贡献 |
|------|----------|-----------|
| **[4] Formal Verification of CNN‑based Perception Systems** | MILP 编码、局部鲁棒性（affine + photometric 变换） | 将 **CNN** 与 **输入变换** 同时映射为 **混合整数线性规划**，实现对 **MNIST** 训练网络的可达性验证；指出传统的 **ε‑球鲁棒性** 不能覆盖光度/仿射扰动。 |
| **[5] Adversarial Machine Learning And Speech Emotion Recognition** | 黑盒对抗攻击、GAN 防御 | 首次提出 **针对 SER 系统的黑盒攻击**，并用 **对抗训练 + GAN** 生成鲁棒样本提升模型安全性。实验表明 GAN‑based 防御在 **情感识别** 场景下显著提升抗攻击能力。 |
| **[11] A randomized gradient‑free attack on ReLU networks** | 直接在 **线性区域** 上优化、随机梯度‑free | 基于 ReLU 网络的 **分段线性结构**，在每个线性区间内进行 **随机搜索 + 局部优化**，在 18 项基准中 17 项优于 **Carlini‑Wagner** 攻击，提升 **最小扰动**
