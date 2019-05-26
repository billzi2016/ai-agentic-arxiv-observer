# 2019-05-22 · cs.LG · Part 1/1

> 论文数：28 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2019‑05‑22 cs.LG 研究动态报告**  
（共 28 篇论文，按研究主题组织，兼顾技术细节与科普阐释）

---

## 一、热点主题概览

| 主题 | 涉及论文 | 关键技术关键词 |
|------|----------|----------------|
| 跨域迁移与模型提取 | 1、5、9、15、6 | Heterogeneous Domain Adaptation、Network Lasso、Active Learning、Matrix Factorization、GAN 数据增广 |
| 强化学习及其在机器人/安全中的落地 | 2、13、16、19、21、22、24 | Hierarchical RL、CVaR、Deep RL、Curiosity‑Driven Exploration、Empowerment、Imitation‑from‑Observation、Online ADAM |
| 对抗样本、鲁棒训练与检测 | 3、11、17、4 | 训练时对抗扰动、Introspection 检测、对抗训练收敛分析、Fine‑grained 权重约束 |
| 图/网络数据建模与图神经网络 | 5、7、8、12、20 | Networked Exponential Families、GCN 变体、Stochastic Block Model、Thresholding Graph Bandits、Kernel Wasserstein |
| 生成式模型与缺失数据恢复 | 6、23、27、28、25 | Recurrent GAN、GAN‑Imputer、DenseU‑Hierarchical VAE、Eigen‑ANN、Outlier‑Robust ELM |
| 优化算法与理论进展 | 4、14、24、25、20、28 | FG‑SGD、Adaptive‑Norm Newton、Regret‑Bound 分析、ADMM、核技巧、变分原理 |
| 人类决策建模与战略行为 | 26、18 | Cognitive Model Priors、Strategic Decision‑Making、Dynamic Programming、局部搜索 |
| 业务应用（医学、能源、网络安全） | 6、15、16、27 | 睡眠呼吸暂停检测、AI‑驱动药物信息推荐、钓鱼网站检测、智能电网可视化 |

> **科普提示**：上述主题大多围绕 **“如何让机器在信息不完整、环境多变或对手主动干扰的情况下仍然可靠、有效地学习和决策”** 展开，体现了当下机器学习从 **算法本身 → 数据生成 → 环境交互 → 人类社会** 四个层面的系统化趋势。

---

## 二、跨域学习与模型迁移

### 1) **Joint Information Preservation for Heterogeneous Domain Adaptation** (Paper 1)  
- **核心贡献**：在特征空间不一致的 **异构域适配 (HDA)** 场景下，提出 **联合信息保持**（Joint Information Preservation）策略。  
- **方法要点**：  
  1. **配对样本相关性最大化**：利用源、目标域中已有的配对样本，在共享子空间中最大化它们的相关系数。  
  2. **双层结构保持**：同步保留 **局部邻域结构** 与 **全局拓扑结构**（两者往往在传统方法中只能选择其一）。  
  3. **分布匹配**：将上述两种信息保持通过分布匹配（distribution matching）统一进入目标函数。  
- **实验**：在多个公开 HDA 基准上超越最新方法，证明配对信息和结构信息共同作用的必要性。

### 2) **Learning Networked Exponential Families with Network Lasso** (Paper 5)  
- **核心贡献**：将 **网络拓扑** 与 **节点属性** 同时建模，提出 **Networked Exponential Families**（NEF），并用 **Network Lasso** 求解。  
- **技术亮点**：通过 **primal‑dual splitting** 实现 **可扩展的消息传递**，适用于大规模异构网络数据（如社交网络、传感器网）。  
- **意义**：提供一种在 **无监督聚类/池化** 与 **概率建模** 之间的桥梁，对后续图模型学习有直接启发。

### 3) **A framework for the extraction of Deep Neural Networks by leveraging public data** (Paper 9)  
- **核心贡献**：针对 **模型提取攻击**（Model Extraction）提出 **主动学习 + 大规模公共数据** 的新框架，满足以下三点：  
  1. **深度模型**（DNN）可提取；  
  2. **无需领域知识**（仅使用公共数据作查询集合）；  
  3. **查询预算有限**（仅用 30% 公共数据即达 4.7 倍图像任务、2.1 倍文本任务的基线性能）。  
- **实现细节**：通过 **不确定性采样** 与 **查询结果的概率校准**，显著提升在 **黑盒查询** 环境下的提取效率。  

### 4) **Evaluating recommender systems for AI‑driven biomedical informatics** (Paper 15)  
- **核心贡献**：在 **AutoML** 场景下，引入 **矩阵分解推荐系统**（Matrix‑Factorization‑based Recommender）来 **推荐模型+实验配置** 给非专业 biomedical 研究者。  
- **实验**：在数百个生物医学分类任务上，其推荐系统的 **AUROC 0.85±0.02**（败血症预测）与最先进的 Deep Learning 方法持平，却显著降低了 **计算成本**。  
- **启示**：推荐系统在 **自动化机器学习管线** 中的效果可比 **元学习** 更好，尤其在 **数据稀缺、领域知识门槛高** 的生物医学领域。

### 5) **Augmenting Physiological Time Series Data: A Case Study for Sleep Apnea Detection** (Paper 6)  
- **核心贡献**：使用 **循环生成对抗网络 (Recurrent GAN)** 合成 **睡眠呼吸暂停** 的生理信号，解决 **数据不足、类别不平衡、个体差异** 三难题。  
- **创新点**：  
  - 通过 **条件生成** 控制合成样本对应特定受试者的特征；  
  - 生成的平衡数据提升 **KNN、Random Forest、MLP、SVM** 四类分类器的 **敏感度** 与 **kappa 统计量**（提升 0.007~0.182）。  
- **价值**：展示了 **生成模型** 在 **医疗时间序列** 增强中的可行性，为后续 **小样本医学 AI** 提供思路。

> **趋势解读**：跨域学习正从 **特征对齐** 向 **结构信息共享** 与 **大规模公共数据** 的 **主动学习** 方向演进；在医学、能源等数据稀缺领域，**生成模型** 成为提升模型泛化的关键手段。

---

## 三、强化学习、机器人与安全

### 1) **Hierarchical Reinforcement Learning for Quadruped Locomotion** (Paper 2)  
- **创新框架**：**两层层级 RL**：  
  - **高层策略**在 **潜在空间(latent space)** 发出指令，并决定低层执行的时长。  
  - **低层策略**仅利用 **机器人本体传感器** 执行动作。  
- **实验**：在 **动态四足机器人** 上完成 **路径跟随**，并能自动产生 **转向技巧**；随后只迁移低层策略，即可快速适应新任务。  
- **意义**：首次在真实机器人上实现 **端到端层级学习**，证明 **高层抽象** 与 **低层细粒度控制** 的有效解耦。

### 2) **Learning Robust Options by Conditional Value at Risk Optimization** (Paper 13)  
- **问题**：在 **不确定的模型参数**（simulator）下学习 **options**（可复用的子策略）时，传统方法只考虑 **最坏情形** 或 **平均情形**。  
- **方法**：将 **CVaR (Conditional Value at Risk)** 融入 **policy gradient**，同时优化 **平均** 与 **尾部风险**。  
- **实验**：在 **HopperIceBlock、Half‑Cheetah、Walker2D** 三种多关节机器人任务上，得到的 options 在 **最坏情况** 与 **平均表现** 均优于仅优化单一目标的基线。

### 3) **Deep Reinforcement Learning for Detecting Malicious Websites** (Paper 16)  
- **目标**：利用 **深度强化学习** 对 **钓鱼网站 URL** 进行动态检测，克服传统特征工程的静态限制。  
- **思路**：将 **恶意 URL 检测** 建模为 **序列决策**，智能体在不断变化的网页特征空间中学习 **辨别策略**，具备对新出现攻击的自适应能力。

### 4) **COBRA: Data‑Efficient Model‑Based RL through Unsupervised Object Discovery and Curiosity‑Driven Exploration** (Paper 19)  
- **模块化设计**：① **无监督对象发现** → 自动构建 **对象‑层模型**；② **好奇心驱动探索** → 在 **无任务奖励** 环境中收集信息；③ **基于对象模型的模型‑基搜索** → 通过 **少量交互** 完成多任务学习。  
- **实验**：在连续控制环境中实现 **极高的数据效率** 与 **对任务无关的扰动鲁棒性**。

### 5) **The Journey is the Reward: Unsupervised Learning of Influential Trajectories** (Paper 21)  
- **背景**：**Empowerment**（最大化对未来状态的影响力）是信息论驱动的探索目标。  
- **贡献**：提出 **闭环、具内部状态的模型‑自由方法**，利用 **整条轨迹** 而非单一终点评估影响力，实现对 **大动作空间** 的有效探索。  

### 6) **Imitation Learning from Video by Leveraging Proprioception** (Paper 22)  
- **难点**：从 **仅含视觉的示范视频** 学习任务，且示范可能在 **不同环境**。  
- **方案**：把 **机器人自身的 proprioceptive 状态** 作为学习的 **额外监督**，构建 **视觉‑姿态对齐网络**，在 MuJoCo 环境中显著超越传统 **IfO** 基线。

### 7) **Convergence Analyses of Online ADAM Algorithm in Convex Setting and Two‑Layer ReLU Neural Network** (Paper 24)  
- **贡献**：在 **无限流式** 场景下，引入 **滚动窗口 regret** 评估指标；提供 **常数/自适应学习率** 的 **ADAM 系列** 在线算法的 **严格 regret 上界**（√窗口长度）。  
- **重要性**：第一次为 **在线 ADAM** 在 **凸** 与 **两层 ReLU** 网络上提供 **理论收敛保证**，并通过实验验证实际优势。

> **趋势解读**：层级结构、风险敏感优化、好奇心驱动的 **自监督对象发现** 成为强化学习提升 **数据效率** 与 **鲁棒性的主流手段**；同时，对 **在线学习** 与 **流式环境** 的理论分析逐步成熟，为实际工业部署提供可靠性保障。

---

## 四、对抗样本、鲁棒训练与检测

### 1) **Learning to Confuse: Generating Training‑Time Adversarial Data with Auto‑Encoder** (Paper 3)  
- **攻击场景**：在 **训练阶段** 对原始样本添加 **有界扰动**，期望在 **测试时**（面对干净样本）降低受害模型的泛化能力。  
- **模型**：使用 **自编码器‑式网络** 产生扰动；通过 **假想受害分类器**（可微的）进行 **梯度反向传播**，让扰动 **最大化** 受害模型的 **训练误差**。  
- **优化**：将问题视为 **非线性等式约束**，通过 **交替更新**（decoupled alternating) 解决，兼容 **标签‑特定攻击**（可指定误分类规则）。  
- **实验**：在 **CIFAR‑10、ImageNet‑子集** 上验证，扰动在 **不同受害模型** 之间具有 **良好迁移性**。

### 2) **Detecting Adversarial Examples and Other Misclassifications in Neural Networks by Introspection** (Paper 11)  
- **思路**：仅利用 **已训练网络的 logits**（未经过 softmax 的原始得分）训练一个 **三层小网络** 来判断输入是否为 **误分类（包括对抗样本）**。  
- **结果**：在多个基准上实现 **竞争性的检测准确率**，说明 **logits 隐含的置信度信息** 足以支撑 **后置误差检测**。

### 3) **Convergence and Margin of Adversarial Training on Separable Data** (Paper 17)  
- **理论贡献**：对 **线性可分数据** 上
