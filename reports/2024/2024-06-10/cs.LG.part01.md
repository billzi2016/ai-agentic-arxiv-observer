# 2024-06-10 · cs.LG · Part 1/1

> 论文数：85 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑06‑10  cs.LG（机器学习）每日研究动态报告**  
（共 85 篇论文，按主题划分，兼顾技术细节与科普解读）

---

## 1️⃣ 本日热点方向概览  

| 方向 | 核心议题 | 代表性论文（题目） |
|------|----------|-------------------|
| **强化学习 (RL) & 正则化** | 正则化如何随动作空间变化而失效；离线RL 多解学习；RL 预训练的泛化 | 1. *Decoupling regularization from the action space* ； 6. *Discovering Multiple Solutions from a Single Task in Offline Reinforcement Learning*； 11. *Investigating Pre‑Training Objectives for Generalization in Vision‑Based Reinforcement Learning* |
| **大语言模型（LLM）高效推理 & 稀疏化** | 激活稀疏化、乘法‑less 重参数化、低秩量化、手机端部署 | 2. *Turbo Sparse*； 4. *ShiftAddLLM*； 34. *Low‑Rank Quantization‑Aware Training for LLMs*； 27. *PowerInfer‑2* |
| **图神经网络（GNN）及其应用** | 在线匹配的 VTG 估计、图解释可攻击性、图机器学习框架、GKAN 新架构 | 3. *MAGNOLIA*； 37. *Explainable Graph Neural Networks Under Fire*； 10. *GraphStorm*； 45. *GKAN: Graph Kolmogorov‑Arnold Networks* |
| **医疗/生物AI 的可信性与可解释性** | 医疗大模型的信任度基准、心理健康 XAI 调查、医学报告去幻觉 | 8. *CARES*； 5. *Explainable AI for Mental Disorder Detection via Social Media*； 52. *Direct Preference Optimization for Suppressing Hallucinated Prior Exams in Radiology Report Generation* |
| **离线/批量学习的理论分析** | 核方法在非 i.i.d. 场景下的一致性、测试学习多项式阈值函数、PAC‑Bayes 再校准、正则化连续学习的统计界 | 14. *On the Consistency of Kernel Methods with Dependent Observations*； 15. *Testably Learning Polynomial Threshold Functions*； 23. *PAC‑Bayes Analysis for Recalibration in Classification*； 22. *A Statistical Theory of Regularization‑Based Continual Learning* |
| **结构化稀疏/矩阵、压缩与硬件友好** | 通过几何正则化稀疏 RNN、结构化矩阵代替全连接层、混合精度压缩、推理时解码 | 28. *Geometric sparsification in recurrent neural networks*； 26. *Compute Better Spent*； 24. *Efficient Neural Compression with Inference‑time Decoding* |
| **物理模拟与神经算子** | Message‑Passing Transformer、连续时间图扩散、神经算子中的注意力、控制仿真随机特征 | 12. *Learning Physical Simulation with Message Passing Transformer*； 42. *Cometh*； 48. *Continuum Attention for Neural Operators*； 56. *Random Features Approximation for Control‑Affine Systems* |
| **多模态/大规模数据集与基准** | 农作物产量多模态数据集、Epidemic ML 工具箱、数据‑驱动功率流线性化、Java OOP 代码生成基准 | 13. *CropNet*； 9. *EpiLearn*； 85. *Data‑driven Power Flow Linearization: Theory*； 84. *JavaBench* |
| **联邦学习（FL）安全、效率、个性化** | 食品领域 FL、后门攻击在个性化 FL、统计异构下的 FL 参数调优、去中心化个性化 FL、二阶 FL（Fed‑Sophia） | 20. *Federated learning in food research*； 21. *Lurking in the shadows: Unveiling Stealthy Backdoor Attacks against Personalized Federated Learning*； 31. *Optimisation of federated learning settings under statistical heterogeneity variations*； 58. *Decentralized Personalized Federated Learning*； 64. *Fed‑Sophia* |
| **自动机器学习 / 结构搜索** | 多目标 NAS 为内存计算、强化学习中的计划层次、NAS 生成对抗鲁棒网络 | 72. *Multi‑Objective Neural Architecture Search for In‑Memory Computing*； 75. *PlanDQ*； 74. *Reinforced Compressive Neural Architecture Search for Versatile Adversarial Robustness* |
| **优化与自然梯度** | 改进经验 Fisher、忘记机制在 SAM、自然梯度的投影问题 | 39. *An Improved Empirical Fisher Approximation for Natural Gradient Descent*； 67. *Forget Sharpness: Perturbed Forgetting of Model Biases Within SAM Dynamics* |
| **因果发现 & 系统辨识** | 图划分加速高维因果搜索、代数约束判别、跨数据集的因果关系学习 | 32. *Causal Discovery over High‑Dimensional Structured Hypothesis Spaces with Causal Graph Partitioning*； 83. *Efficiently Deciding Algebraic Equivalence of Bow‑Free Acyclic Path Diagrams*； 77. *On Learning what to Learn: heterogeneous observations of dynamics* |
| **公平、审计、数据治理** | 数据集公平性策划、分类集的多校准、长期公平、模型后门审计 | 36. *A Taxonomy of Challenges to Curating Fair Datasets*； 49. *When is Multicalibration Post‑Processing Necessary?*； 70. *Long‑Term Fairness Inquiries and Pursuits in Machine Learning*； 41. *LLM Dataset Inference: Did you train on my dataset?* |

> **科普小贴士**：  
> - **正则化**是给强化学习或深度网络“加点约束”，防止它们在训练过程中“跑偏”。如果约束随动作数目不一致，就会出现“过正则化”——本报告第一篇论文正是针对这个问题提出了解耦方案。  
> - **稀疏化**指的是在推理阶段只激活网络中很小的一部分神经元，类似于只点亮少量灯泡，却仍能照亮整幅画。它是实现**手机端大模型**的关键技术。  

---

## 2️⃣ 代表性工作深度解读  

### 2.1 Decoupling regularization from the action space (Paper [1])  
- **问题**：在 **entropy‑regularized RL** 中，正则项会随可用动作数目成比例放大，导致高维或状态依赖动作空间出现“过度正则”。  
- **方法**：① 引入 **静态温度** 与 **动态温度** 两种温度调节机制，使正则化强度不随动作空间变化；② 在状态‑依赖动作空间中，温度能够随状态自适应。  
- **实验**：在 DeepMind Control Suite 与生物序列设计任务上，静/动态温度均显著提升成功率，证明了解耦后的正则化更稳健。  

### 2.2 Turbo Sparse (Paper [2])  
- **创新**：设计 **dReLU**（可分离的 ReLU 变体）提升激活稀疏度；利用 **Mixture‑of‑Experts (MoE)** 中的专家激活稀疏性；在 Mistral、Mixtral 上只激活 **2.5‑4.3 B** 参数（相较于全模型 30‑50 B），实现 **2‑5×** 解码加速。  
- **意义**：在移动端实现 **11 token/s** 的 47 B 模型推理，为 LLM 在边缘设备上提供了可行路径。  

### 2.3 MAGNOLIA (Paper [3])  
- **核心**：使用 **Graph Neural Network (GNN)** 学习在线双向匹配的 **Value‑to‑Go (VTG)** 估计——即如果当前匹配某对，后续最优匹配的期望权重。  
- **理论贡献**：在空间众包（如 ridesharing）中证明 **局部邻域** 能够捕获 VTG，帮助解释为何 GNN 在该任务上表现优异。  
- **实验**：在多种在线拍卖与配对数据集上，MAGNOLIA 生成的匹配质量接近已知的最优在线算法。  

### 2.4 ShiftAddLLM (Paper [4])  
- **技术**：把 **矩阵乘法** 重新参数化为 **二进制掩码 + 组尺度因子**，随后使用 **位移 + 加法** 实现计算。  
- **优势**：在 3/2 bit 量化下，保持或提升 perplexity（-5.6 / -22.7），内存/能耗降低 **>80%**。  
- **实用性**：支持 5 大 LLM 系列（包括 Llama‑2、Mistral）后处理，免除从头训练的高成本。  

### 2.5 CARES (Paper [8])  
- **任务**：评价 **Med‑LVLM**（如 MedPaLM、Flamingo‑Med）在 **信任度**（真实度、公平性、安全、隐私、鲁棒性）五维上的表现。  
- **发现**：这些模型在医学图像 QA 中普遍出现 **事实错误**、**族群偏差**、**对攻击脆弱**，且缺乏隐私保护意识。  
- **影响**：为监管机构和模型研发者提供了首个系统化的 **可信度基准**，推动后续 **安全迭代**。  

### 2.6 Testably Learning Polynomial Threshold Functions (Paper [15])  
- **理论**：在 **测试学习** 框架下，证明 **任意常数阶多项式阈值函数**（PTF）可在 **n^{poly(1/ε)}** 时间内学习，且误差上界与标准 **agnostic** 学习相同。  
- **技术要点**：构造 **矩阵‑匹配（fooling）** 分布，使其前 **poly(1/ε)** 阶矩估计匹配高斯，从而骗过 PTF 判别器。  
- **意义**：表明 **测试学习** 在更复杂概念类上不必付出额外代价，对 **可验证机器学习** 具有里程碑价值。  

### 2.7 Fed‑Sophia (Paper [64])  
- **算法**：结合 **加权梯度移动平均**、**梯度裁剪** 与 **Hessian 对角线估计**，实现 **二阶信息** 在大规模联邦学习中的轻量化使用。  
- **实验**：在 FEMNIST、CIFAR‑10、StackOverflow 等真实异构数据上，收敛速度与鲁棒性均优于 FedAvg、FedAdam、FedNL。  

### 2.8 JavaBench (Paper [84])  
- **贡献**：针对 **Java OOP** 场景创建 **项目级别** 基准（4 项目、389 方法），覆盖 **封装、继承、聚合**，并提供 **三种上下文、五种生成策略** 的系统评估框架。  
- **结果**：现有主流 LLM 在 *项目级* Java 生成上仍远不及本科生（最高 Pass@5 ≈ 41%），凸显 **跨语言/跨层级** 代码生成的挑战。  

---

## 3️⃣ 新颖方法与技术亮点  

| 方法/技术 | 创新点 | 适用场景 | 关键实验/结果 |
|----------|--------|----------|----------------|
| **dReLU + 高质量混合数据**（TurboSparse） | 激活稀疏度可调、兼容 MoE专家 | 大规模 LLM 推理加速 | 2‑5× 解码加速；手机端 11 tokens/s |
| **Shift‑Add 重参数化**（ShiftAddLLM） | 乘法‑less 计算 + 多目标位宽分配 | 资源受限服务器、边缘设备 | 在 2‑3 bit 量化下 perplexity 提升，内存/能耗下降 >80% |
| **静态/动态温度解耦**（Decoupling regularization） | 让正则化与动作空间分离 | Entropy‑RL、状态依赖动作空间 | DeepMind 控制套件显著提升成功率 |
| **VTG‑估计 GNN**（MAGNOLIA） | 用 GNN 近似在线最优匹配的“价值‑前瞻” | 广告、众包、血缘匹配 | 在众多在线匹配基准上匹配或超越最优在线算法 |
| **Geometric sparsification (moduli regularization)**（RNN） | 通过几何约束直接指导稀疏结构 | RNN 导航、语言模型、计数任务 | 90% 稀疏度仍保持原始性能 |
| **结构化矩阵 (Monarch, BTT)**（Compute Better Spent） | 统一视角的 **Maximal Update Parameterization** 调参 | 替代全连接层的高效算子 | 在 CIFAR‑100、ImageNet‑1k 上比同算力的 dense 更快收敛 |
| **Continuous‑time Discrete‑state Diffusion**（Cometh） | 单一随机游走编码 + 连续时间逆过程 | 分子/非分子图生成 | VUN‑样本 99.5%（平面图） |
| **NC
