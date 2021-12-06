# 2021-12-02 · cs.LG · Part 1/1

> 论文数：69 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑12‑02 cs.LG 当日研究动态报告  

**数据来源**：本报告基于 arXiv cs.LG 类别 2021‑12‑02 当天发布的 69 篇论文（标题+摘要），严格遵循原文信息，未进行任何捏造或推断。所有专有名词、模型、数据集、方法均保留英文原文。

---

## 1. 本日热点方向概览

| 方向 | 代表性论文（编号） | 关键技术关键词 |
|------|-------------------|----------------|
| 可解释/解释性机器学习 | 1、2、20、36、41、48、66 | Counterfactual、Prototype、Target Editing、Class Hierarchy、Residual Pathway Priors、Target Propagation |
| 联邦学习 & 分布式深度学习 | 4、10、25、43、47、63、46 | Hierarchical FL、Personalized FL、Vertical‑Horizontal FL、Robust Aggregation、Decentralized SGD、Adaptive Split Learning、训练效率 |
| 图神经网络 & 图学习 | 2、9、24、29、32、35、54 | Prototype GNN、Source‑Free Domain Adaptation、Graph4Rec Toolkit、AutoGEL、CAPGNN、Self‑Distillation、SparRL |
| 强鲁棒/安全强化学习 | 5、13、34、52、53、59 | Reward‑Free Attack、Adversarial Recommender、Contrastive RNN‑SSM、Safe Voltage Control、Robust RL (RMDP)、差分隐私探索 |
| 概率模型 & 变分推断 | 3、6、14、38、60、64 | HyperSPN、DPVI、C‑GMVAE、正则化PGM、HMC+Normalizing Flow、Probabilistic Contrastive Loss |
| 训练动力学 & 优化理论 | 16、17、27、31、41、49、57、58、68、69 | Feature Diversity、Fokker‑Planck、Permutation BO、Bagel 框架、Residual Pathway Priors、Target Propagation、调度学习、Jensen‑Rényi Divergence、Predictive Coding、Equal‑Bit Binarization |
| 应用驱动的跨域/多模态学习 | 12、15、18、19、21、26、45、62、65、70‑71 | Counterfactual Augmentation、Recommendation via Recommendations、Transfer‑Learning for Cyber‑Attack、EEG Artifact Removal、Spatial Planning Transformers、ShuttleNet、LiDAR‑Embedding、Photo‑Acid Generator, NIDS‑集成 |

> 以上表格仅列出每个方向的“代表性”论文，后续章节将对同方向的所有工作进行系统梳理并指出细节差异。

---

## 2. 解释性与可解释机器学习

### 2.1 共同主题  
- **生成可解释的反事实或原型**：SharpShooter（1）通过在潜在空间投影‑插值生成二分类的最小改变；ProtGNN（2）将 **prototype learning** 与 GNN 融合，使解释直接参与推断；Editing a classifier（20）提出 **prediction‑rule rewriting**，无需额外数据即可修改模型行为。  
- **利用模型内部结构构造层次/类层级**：Computing Class Hierarchies from Classifiers（36）仅依赖分类器的 **confusion matrix** 生成层次结构；Residual Pathway Priors（41）把硬等变性约束软化为 **先验**，并在训练中自行适配。  
- **对特征多样性或学习动力学的理论解释**：Trap of Feature Diversity（16）分析 MLP 第一期特征多样性下降的原因并给出四种缓解操作；On Large Batch Training and Sharp Minima（17）用 **Fokker‑Planck** 方程解释大批量 SGD 收敛速度与极小值锐度的关系。

### 2.2 论文细节与创新点  

| 编号 | 核心贡献 | 方法特点 | 任务/实验 |
|------|----------|----------|-----------|
| 1 | **SharpShooter**：一种在潜在空间上投影‑插值生成二分类反事实的方法 | 先对输入进行 **target‑class 投影**，再在投影与原始之间的插值线上采样；通过 **latent representation** 传递样本核心特征 | 在表格数据与图像数据上比较了 **realism、Speed、质量指标**，比两种基线快数十倍 |
| 2 | **ProtGNN / ProtGNN+**：自解释的 GNN，解释即模型推断的一部分 | 引入 **prototype learning**，每个原型在潜在空间中学习；ProtGNN+ 进一步加入 **conditional subgraph sampling** 以指明原型对应的子图 | 在多个图分类/节点分类基准上，保持 **准确率≈非解释模型** 并提供案例分析 |
| 20 | **编辑分类器**：通过直接 **重写预测规则** 改变模型行为，无需额外数据 | 使用 **gradient‑based rule modification**，可用于新环境适配或去除 spurious features | 代码已公开，可在多个公开分类任务上验证改写效果 |
| 36 | **从分类器中自动构造类层次**：基于 **混淆矩阵** 推导层次结构 | 对 CIFAR‑10、语言识别、音乐流派等模型进行实验，层次结构可用于解释和 **层次化推断** | 对比手工层次，展示层次对 **模型压缩/迁移学习** 的潜在价值 |
| 41 | **Residual Pathway Priors (RPP)**：将硬等变性约束软化为 **可学习的残差路径先验** | 在 **动态系统、表格数据、RL** 中使用 RPP，表现出对 **近似或错误对称性** 的鲁棒性；在 **Mujoco** 任务中超越无约束基线 | 与完全等变模型对比，展示等变性缺失时 RPP 的优势 |
| 48 | **DRiLLS**：利用 **伪可逆网络 (PRNN)** 与 **局部最小二乘** 进行高维函数的 **维度约减** 与 **层集学习** | PRNN 放宽 RevNet 的逆映射约束，允许 **自适应样本加权**；回归模块使用 **欧氏距离邻域** 进行多项式拟合 | 在多种高维基准函数上优于 **Nonlinear Level Set** 与 **Active Subspace** 方法 |
| 66 | **Deep Epsilon‑Greedy**：为深度策略学习提供 **收敛与 regret 上界** | 通过 **cubic‑root exploration** 实现最优上界；在 **MNIST** 人工强化学习任务中验证收敛性 | 对比高、低噪声设置下的收敛情况，验证理论预测 |

### 2.3 趋势与洞察  

1. **解释即推断**：从独立的后置解释（如 LIME/SHAP）转向 **模型内部自解释机制**（prototype、规则编辑），表明学界正尝试让可解释性成为模型结构的一部分。  
2. **从离散层次到软约束**：RPP 将硬等变性转为 **软先验**，显示出对 **约束可学习化** 的兴趣；同时 **Target Propagation**（49）和 **Residual Pathway Priors** 体现了对 **BP 替代方案** 的持续探索。  
3. **理论驱动的解释**：大批量 SGD 与特征多样性等工作将 **训练动力学** 与 **解释性** 结合，提供更系统的解释框架。

---

## 3. 联邦学习 & 分布式深度学习

### 3.1 共同挑战  
- **异构数据与通信预算**：HFL 客户端选择（4）需在 **时变连通性** 与 **运营商预算** 下最大化参与度；Personalized FL for Driver Prediction（10）处理 **高度异构的驾驶行为**。  
- **全局信息的利用**：VHFL（25）尝试把 **中心服务器的全局特征** 整合进 **水平 FL**，在不增加通信轮次的前提下提升精度。  
- **鲁棒聚合与安全**：FedRAD（43）在 **模型中毒** 场景下用 **中位数统计 + 知识蒸馏** 进行鲁棒聚合；AdaSplit（63）在 **资源受限的 Split Learning** 场景下平衡 **带宽、计算、收敛**。  
- **去中心化优化**：Loss Landscape Dependent Learning Rates（47）揭示 **DPSGD** 自带的噪声可自动调节学习率，帮助大批量训练不发散；Training Efficiency & Robustness（46）通过 **hard‑negative mining** 与 **梯度聚类** 加速收敛并提升对抗鲁棒性。  

### 3.2 论文细节  

| 编号 | 方法名称 | 核心创新 | 实验/评价 |
|------|----------|----------|----------|
| 4 | **COCS**（Context‑aware Online Client Selection） | 基于 **Contextual Combinatorial Multi‑Armed Bandit (CC‑MAB)**，利用 **计算/传输上下文** 在每轮做子集选择，理论上实现 **子线性 regret** | 在真实数据集上模拟 HFL 场景，证明显著提升训练速度与模型质量 |
| 10 | **Personalized FL for Driver Prediction** | 通过 **personalized FL** 让每辆 AV 学习 **针对各地区/司机的轨迹预测模型**，兼顾 **隐私** 与 **模型鲁棒性** | 在 **CARLA / CARLO** 仿真中相较标准 FL 提升 **2×** 预测准确率 |
| 25 | **VHFL**（Vertical‑Horizontal FL） | 将 **全局特征** 像垂直 FL 那样 **共享** 给本地客户端，无额外通信轮次；分析 **延迟、丢包** 对收敛的影响 | 在 **交通流预测** 任务上证明比纯水平 FL 准确率提升 |
| 43 | **FedRAD**（Federated Robust Adaptive Distillation） | 以 **中位数统计** 检测恶意更新，随后进行 **自适应集成蒸馏**；兼顾 **异构（Non‑IID）** 数据 | 在多种公开 FL 基准（如 FEMNIST、CIFAR‑10）下对抗模型中毒攻击，表现领先 |
| 47 | **DPSGD‑Landscape Adaptive** | 解析 **DPSGD** 引入的 **噪声项** 与 **损失曲面平滑** 的关系，证明可在 **大批量** 场景下安全使用更高学习率 | 在 **CIFAR‑10、ImageNet‑1K、ASR** 上对比 SSGD，展示 DPSGD 在大学习率下仍收敛 |
| 63 | **AdaSplit** | 为 **Split Learning** 提供 **自适应带宽‑计算 trade‑off**，引入 **C3‑Score** 综合评估资源约束下的性能 | 与 FedAvg、传统 Split Learning 对比，在 **低算力客户端** 上显著降低通信并提升收敛速度 |
| 46 | **Training Efficiency & Robustness** | 提出 **hard‑negative mining**（无需额外计算）与 **梯度聚类** 两个在 **训练数据冗余检测** 上的策略；对 **线性模型** 给出最大对抗鲁棒性的理论证明 | 在视觉‑语义嵌入任务上验证收敛加速，在对抗攻击评估中取得 **更高鲁棒性** |

### 3.3 趋势与洞察  

- **从“全局聚合”向“全局感知”转变**：VHFL 与 COCS 表明 **中心服务器的全局信息** 正被重新利用，甚至在水平 FL 中也能“看到”全局特征。  
- **安全与鲁棒性并重**：FedRAD 的 **中位数+蒸馏** 方案、AdaSplit 的 **资源自适应**、以及 DPSGD 的 **噪声自调**，共同展示了 **安全、可资源感知、可扩展** 的新方向。  
- **个性化与跨域学习结合**：Personalized FL 与 **Transfer Learning for Cyber‑Attack Detection**（18）显示，联邦学习正与 **迁移学习**、**多任务学习** 融合，以解决 **数据标签不足** 与 **特征不匹配** 的现实难题。

---

## 4. 图神经网络 (GNN) 与图学习

### 4.1 共同关注点  

1. **自解释的图模型**（ProtGNN、SOGA），让 **原型/模型** 成为解释依据。  
2. **源‑Free 域适配**（SFUGDA）在 **隐私受限** 场景中仅使用 **预训练模型** 而不暴露源图。  
3. **自动化与通用工具**（Graph4Rec、AutoGEL），提供 **统一的 GNN 训练流水线** 与 **显式链路建模**。  
4. **高效传播与自适应**（CAPGNN、Contrastive Adaptive Propagation），利用 **Personalized PageRank + Attention** 实现 **局部‑高阶邻居自适应加权**。  
5. **强化学习驱动的图稀疏化**
