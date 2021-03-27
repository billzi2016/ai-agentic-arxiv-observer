# 2021-03-23 · cs.LG · Part 1/1

> 论文数：52 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑03‑23 **cs.LG** 当日研究动态报告  

> 本报告严格依据 52 篇论文的标题与摘要撰写，所有专有名词、模型、数据集均保留英文原词。为便于非专业读者理解，报告在每个技术点后加入了简要科普说明。  

---

## 一、当日热点研究方向概览  

| 序号 | 方向 | 涉及论文（标题） |
|------|------|-------------------|
| **1** | **自适应重要抽样、方差降低与在线学习的优化方法** | [1] Adaptive Importance Sampling for Finite‑Sum Optimization and Sampling with Decreasing Step‑Sizes; [13] Bandits with many optimal arms; [19] Improved Analysis of the Tsallis‑INF Algorithm; [33] How to decay your learning rate |
| **2** | **多保真（multifidelity）与梯度增强的函数逼近** | [2] Gradient‑enhanced multifidelity neural networks for high‑dimensional function approximation |
| **3** | **图神经网络（GNN）安全、鲁棒性与防御** | [3] Spatio‑Temporal Sparsification for General Robust Graph Convolution Networks; [8] ReCU: Reviving the Dead Weights in Binary Neural Networks (间接提升 GNN 量化鲁棒性) |
| **4** | **信息瓶颈、可解释表示与离散压缩** | [4] Drop‑Bottleneck: Learning Discrete Compressed Representation for Noise‑Robust Exploration; [6] Contrastive Reasoning in Neural Networks; [23] CLIP: Cheap Lipschitz Training of Neural Networks |
| **5** | **可解释/可验证的医学影像与决策辅助** | [5] IAIA‑BL: A Case‑based Interpretable Deep Learning Model for Classification of Mass Lesions in Digital Mammography; [47] Embracing the Disharmony in Medical Imaging: A Simple and Effective Framework for Domain Adaptation |
| **6** | **异常检测、OOD 检测与多模态不确定性建模** | [7] Joint Distribution across Representation Space for Out‑of‑Distribution Detection; [30] Are all outliers alike?; [31] Pairwise Adjusted Mutual Information (用于聚类评估，间接支撑 OOD 区分) |
| **7** | **强化学习理论、样本复杂度下界与新型策略搜索** | [32] Replacing Rewards with Examples: Example‑Based Policy Search via Recursive Classification; [36] An Exponential Lower Bound for Linearly‑Realizable MDPs with Constant Suboptimality Gap; [37] Benign Overfitting of Constant‑Stepsize SGD for Linear Regression |
| **8** | **元学习、迁移学习与自适应优化** | [38] Meta‑Adversarial Inverse Reinforcement Learning; [39] Promoting Fairness through Hyperparameter Optimization; [40] Policy Information Capacity; [45] Fisher Task Distance and Its Application in Neural Architecture Search |
| **9** | **高效大规模模型训练、系统与库** | [15] Efficient Deep Learning Pipelines for Accurate Cost Estimations Over Large Scale Query Workload; [28] DIG: A Turnkey Library for Diving into Graph Deep Learning Research; [27] BoXHED2.0: Scalable boosting of dynamic survival analysis |
| **10** | **特定行业应用（金融、能源、需求预测）** | [11] Volume‑Centred Range Bars; [14] Health Status Prediction with Local‑Global Heterogeneous Behavior Graph; [22] On gray‑box modeling for virtual flow metering; [25] Uncovering Dominant Features in Short‑term Power Load Forecasting; [52] Reframing demand forecasting: a two‑fold approach for lumpy and intermittent demand |
| **11** | **新颖的数值/组合优化方法** | [29] Genetic column generation for high‑dimensional multi‑marginal optimal transport; [46] Online Learning in Budget‑Constrained Dynamic Colonel Blotto Games; [48] A High‑order Tuner for Accelerated Learning and Control |
| **12** | **模型修复、鲁棒性与安全** | [26] NNrepair: Constraint‑based Repair of Neural Network Classifiers; [42] JFB: Jacobian‑Free Backpropagation for Implicit Networks |

> **总体趋势**：  
> 1. **“自适应”**成为关键词——从重要抽样（Avare）到学习率调度（ABEL），再到动态权重复活（ReCU）和元学习适配（Meta‑AIRL）。  
> 2. **“混合信息源”**——梯度＋多保真、物理模型＋数据驱动、标签扩展＋图结构，体现了跨模态/跨领域融合的需求。  
> 3. **可解释性与安全性**同步提升：信息瓶颈、对抗鲁棒、OOD 检测、模型修复、对抗攻击防御等多维度并进。  

---

## 二、代表性工作深度解读  

### 1. Adaptive Importance Sampling – **Avare**（[1]）  
- **核心贡献**：在有限和抽样优化/采样任务中，引入**动态 regret**的自适应重要抽样算法 Avare，兼容 **SGD** 与 **SGLD**，并在 **O(1/t)** 步长下取得 $\mathcal{O}(T^{2/3})$（SGD）与 $\mathcal{O}(T^{5/6})$（SGLD）的动态 regret。  
- **技术要点**：结合在线学习的 **bandit feedback** 与方差降低的 **variance‑reduced stochastic optimization** 思路，通过对算法内部动态的显式建模，利用 **online‑to‑offline** 转换实现理论突破。  
- **实验**：在若干基准任务上验证显著加速收敛，尤其在噪声较大的抽样场景表现突出。  

### 2. Gradient‑Enhanced Multifidelity Neural Networks（GEMFNN）— **[2]**  
- **核心贡献**：在高维函数逼近中首次将 **梯度信息** 与 **多保真度**（不同仿真成本的数据）结合，形成 **GEMFNN**。  
- **实验亮点**：在 1、2、20 维解析函数上，GEMFNN 在 20 维情形下仅需 600 个高保真样本（相较于 10,000+）即可达到 $R^2=0.99$，显示出 **梯度+多保真** 的乘数效应。  
- **实际意义**：为航空、材料等需要高维仿真且昂贵的场景提供了样本效率大幅提升的可行路径。  

### 3. ST‑Sparse：时空稀疏化防御（GNN）— **[3]**  
- **核心贡献**：提出 **Spatio‑Temporal Sparsification (ST‑Sparse)**，在 GCN 隐层节点表示上进行类似 **Dropout** 的稀疏化，以提升对 **对抗攻击** 的通用鲁棒性。  
- **实验结果**：在多数攻击设置下 **鲁棒准确率提升 ≤6%**；同时在干净数据上 **ST‑SparseGCN** 甚至超越原始 GCN，显示出“防御+正则化”双重效益。  

### 4. Drop‑Bottleneck 与噪声鲁棒探索（RL）— **[4]**  
- **核心贡献**：一种 **离散信息瓶颈** 方法，直接 **删除** 与目标变量无关的特征，得到 **确定性的压缩表示**；随后用于 **噪声、奖励稀疏** 的强化学习探索任务。  
- **优势对比**：相较于 **Variational Information Bottleneck (VIB)**，在 **对抗鲁棒性**、**维度压缩** 上均有显著提升；在 **VizDoom** 与 **DMLab** 迷宫任务中实现 **state‑of‑the‑art** 探索性能。  

### 5. IAIA‑BL：案例‑基解释的乳腺影像诊断（医学）— **[5]**  
- **核心贡献**：设计 **案例（case‑based）推理** 的可解释深度学习框架，能够同时 **利用全图标注** 与 **像素级标注**。  
- **实验发现**：在小样本（仅数百张）乳腺影像上，模型在 **质量（mass margin classification）** 与 **可解释性** 上均不逊于黑箱网络，且能突出 **病灶相关区域** 而非健康组织。  

### 6. 对比推理（Contrastive Reasoning）— **[6]**  
- **核心概念**：将 **因果推断** 从 “cause → effect” 逆转为 **“effect → cause”**，引入 **contrast**（特征变化）进行 **abductive** 推理。  
- **实验**：在受噪声、失真数据集（CIFAR‑10C、noisy STL‑10、VisDA）上分别提升 **3.47%、2.56%、5.48%** 的平均准确率，并提供可视化解释。  

### 7. LSGM：基于表示空间的 OOD 检测—— **[7]**  
- **核心思路**：仅利用 **内部层的隐特征**，构建 **Latent Sequential Gaussian Mixture (LSGM)**，把每层的 **GMM** 按推理轨迹连接，形成 **联合分布**。  
- **优势**：不需要任何 **OOD 样本** 进行训练或调参，能够自然揭示 **ID 与 OOD** 的差异。实验在标准 OOD 基准上超越现有 **state‑of‑the‑art** 方法。  

### 8. ReCU：复活二值网络的“死权重” — **[8]**  
- **技术创新**：识别并 **revive** 在二值神经网络（BNN）训练过程中几乎不更新的 **dead weights**，使用 **Rectified Clamp Unit (ReCU)** 与 **自适应指数调度器**。  
- **理论洞见**：阐明 **量化误差** 与 **信息熵** 的内在矛盾，证明复活 dead weights 可降低量化误差并提高 **信息熵**。  
- **实验**：在 CIFAR‑10 与 ImageNet 上实现 **SOTA** 表现，同时显著加快收敛。  

### 9. 攻击与防御：对线性分类器的 **Poisoning**（无双层优化）— **[9]**  
- **核心贡献**：针对 **线性模型** 的 **可用性中毒**（availability poisoning），提出 **高效启发式** 方案，摆脱传统 **双层优化** 的计算负担。  
- **技巧**：使用 **再参数化** 降低变量维度，实验显示在相同攻击目标下 **计算效率** 大幅提升且 **攻击成功率** 不逊色于传统方法。  

### 10. Neural ODE Processes（NDP）— **[10]**  
- **创新点**：把 **Neural ODE** 与 **Neural Processes** 融合，形成 **随机过程** 的分布式 ODE 表示。  
- **功能**：能够 **实时适配** 新到达的数据点（解决 NODE 的不可适应问题），并提供 **不确定性估计**（解决 NP 缺少时间流动建模的问题）。  
- **实验**：在 **低维系统** 与 **高维旋转 MNIST** 上均表现出优秀的学习与泛化能力。  

### 11. 量化金融特征—— **Volume‑Centred Range Bars**（[11]）  
- **贡献**：提出 **基于成交量‑价格** 的金融时间序列表示方法，使其更适配机器学习模型。  
- **实验**：在多个金融品种上，使用 **SHAP** 与自研特征交互度量验证 **分类性能** 明显优于传统 **price‑levels** 表示，尤其在流动性高的市场更具优势。  

### 12. 深度 KKL：基于观测的非线性系统预测（[12]）  
- **核心**：将 **Kazantzis‑Kravaris/Luenberger (KKL) 观测器** 与数据驱动学习框架结合，提出仅依赖 **少量轨迹** 的 **输出预测器**。  
- **实验**：在若干非线性系统上实现 **有效**、**高效** 的预测，展示了控制理论与机器学习的桥接潜力。  

### 13. 带多最优臂的 **Bandits**（[13]）  
- **理论贡献**：在 **无限或极多最优臂** 的随机臂带模型中，给出 **累计 regret** 与 **最佳臂识别** 的 **下界** 与 **匹配上界**（UCB‑style 算法），并证明 **需要已知最优臂比例 $p^*$** 才能实现最优参数校准。  

### 14. 健康状态预测—本地‑全局异构行为图（[14]）  
- **模型**：构建 **local‑global heterogeneous behavior graph**，局部子图使用 **异构 GNN** 学习短期上下文，全球子图使用 **自注意力网络** 捕获长程依赖。  
- **实验**：在 **StudentLife** 数据集上验证 **健康状态预测** 的有效性，表明图结构化建模在可穿戴传感器多源数据上的优势。  

### 15. **Prestroid**——大规模查询工作负载成本预测（[15]）  
- **系统**：基于 **树卷积** 的 **Prestroid** 管线，针对 **Presto** OLAP 查询，显著降低 **内存占用（13.5×）** 与 **训练时间（3.45×）**。  
- **业务价值**：在 **Grab**
