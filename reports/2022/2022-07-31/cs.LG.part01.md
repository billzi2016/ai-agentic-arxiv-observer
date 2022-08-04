# 2022-07-31 · cs.LG · Part 1/1

> 论文数：12 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022‑07‑31 cs.LG 日度研究动态报告**  
（共 12 篇论文，按照主题归类后逐篇概述，兼顾非专业读者的理解）

---

## 1. 报告概览

| 主题 | 涉及论文 | 主要关注点 |
|------|----------|------------|
| **优化理论与算法保障** | ① Convex duality for SSP, ⑩ Formal guarantees for heuristic optimization, ⑫ Online Decentralized Frank‑Wolfe | 对经典或新颖的梯度类算法给出 **凸/非凸** 条件下的收敛/适应性理论，填补经验主义与理论之间的空白。 |
| **模型部署的鲁棒性 & 低资源化** | ③ Symmetry Regularization & SatNL, ⑥ Adaptive Temperature Scaling, ⑦ Vector‑Based EEG‑ET, ⑧ Robot Policy Learning (AWET) | 通过 **正则化、饱和非线性、温度标定、优势加权、早停** 等手段，提高网络在 **量化、数据分布漂移、实时控制** 场景下的稳定性。 |
| **可解释/符号学习** | ② Chat Incremental Pattern Constructor | 把 **符号规则抽取** 看作在 **token 图** 上的增量学习，提供可读的因果解释。 |
| **绿色/可持续 AI** | ⑤ Eco2AI | 开源工具 **eco2AI** 用于 **能源消耗 & CO₂ 等价排放** 计量，推动 “绿色 AI” 评价体系。 |
| **有限标注 / 主动学习** | ⑪ Deep Active Learning with Budget Annotation | 结合 **不确定性 + 信息量** 双指标并利用 **预训练模型** 降低标注成本。 |
| **领域专项应用** | ④ TBM 参数决策, ⑨ CHAD for timber trade, ⑦ EEG‑ET, ⑧ 机器人示教, ⑫ Smart‑building | 把机器学习嵌入 **隧道掘进、非法木材检测、脑电眼动、机器人任务学习、智慧建筑** 等具体场景，验证方法的实用价值。 |

> **总体趋势**：2022 年 7 月底，cs.LG 方向的研究正快速向 **“理论可解释 + 资源友好 + 领域落地”** 的方向融合。算法层面的 **收敛保证** 与 **部署鲁棒性** 并行发展，且 **能源与碳足迹** 正被系统化计量。

---

## 2. 代表性工作及其核心贡献

### 2.1 优化理论与收敛保证

1. **《Convex duality for stochastic shortest path problems…》**  
   - **研究对象**：Stochastic Shortest Path (SSP) 在**已知**与**未知**环境下的求解。  
   - **方法亮点**：将 **Extended Value Iteration (EVI)** 与 **凸规划** 关联，分别给出 **ℓ₁‑norm、sup‑norm、KL‑divergence** 等多种距离度量对应的 **对偶问题**，证明 **强对偶性**。进一步分析了 **Neu & Pike‑Burke** 提出的有限视界误差界在这些 EVI 变体上的可迁移性，发现新算子往往 **非单调**，收敛行为更为复杂（出现振荡）。  
   - **意义**：为 SSP 提供了统一的 **凸优化视角** 与 **对偶结构**，并指出现有理论在新算子上的局限，提出了后续**算子设计**的开放问题。

2. **《Formal guarantees for heuristic optimization algorithms used in machine learning》**  
   - **研究对象**：常用的 **AdaGrad、指数/余弦步长、动量** 等经验性学习率调度。  
   - **主要成果**：  
     - **Delayed AdaGrad** 在 **凸/非凸** 环境下的 **几乎必然收敛** 条件；给出 **高概率** 收敛界。  
     - 首次为 **指数步长 / 余弦步长** 在 **光滑非凸** 与 **PL** 条件下提供 **收敛证明**，并展示它们在噪声自适应上的优势。  
     - 对 **常动量的最后一次迭代** 给出 **凸下界**，并设计 **FTRL‑基** 的 **递增动量 + 收敛更新** 算法，证明其 **最优收敛速率**。  
   - **影响**：把几个在实践中被“胡乱使用”的调度策略搬上 **严谨的理论平台**，为后续 **自适应学习率** 的设计提供了基准。

3. **《Online Decentralized Frank‑Wolfe: From theoretical bound to applications in smart‑building》**  
   - **核心**：在 **去中心化网络** 中对 **非凸** 损失执行 **在线 Frank‑Wolfe (FW)**，只使用 **局部梯度** 与 **邻居通信**。  
   - **理论**：给出 **累计残差 regret** 与 **通信复杂度** 的上界，说明在 **强凸/非凸** 场景下仍能保持 **子线性收敛**。  
   - **应用**：在真实 **智慧楼宇** 中进行 **能耗调度**，展示了 **数据隐私** 与 **算力受限** 环境下的可行性。

> **共性解读**：这三篇均把 **算法的数学结构**（凸对偶、对数/余弦步长、投影自由的 FW）与 **实际系统需求**（未知环境、分布式部署）结合，以 **理论收敛保证** 为核心，为工程实现提供了可验证的可靠性基石。

### 2.2 低资源部署与鲁棒性

1. **《Symmetry Regularization and Saturating Nonlinearity for Robust Quantization》**  
   - **目标**：提升网络在 **低比特量化**（PTQ 与 QAT）下的 **误差容忍度**。  
   - **三个洞察**：① **误差传播抑制**，② **范围钳位**（Range Clamping）减少极值误差，③ **继承式鲁棒性**（Inherited robustness）使网络对量化自适应。  
   - **提出方法**：  
     - **SymReg**：在训练损失中加入 **对称性正则**，强迫权重分布关于 0 对称，减小量化偏移。  
     - **SatNL**：使用 **饱和非线性激活**（如 Hard‑tanh）限制激活幅值，使后续量化误差不被放大。  
   - **实验**：在 CIFAR‑10、ImageNet 上均显著提高 **不同位宽**（4‑8‑bit）下的 Top‑1 精度。

2. **《Adaptive Temperature Scaling for Robust Calibration of Deep Neural Networks》**  
   - **任务**：后置 **置信度校准**（confidence scaling），让网络输出的概率更可信。  
   - **方法族**：**Adaptive Temperature Scaling (ATS)**，在传统 **Temperature Scaling** 基础上允许 **温度随样本特征自适应**。  
   - **关键创新**：  
     - **Entropy‑based Temperature Scaling**：依据 **预测熵** 动态调节温度（熵大 → 温度高 → 置信度降低），实现简单且解释性强。  
     - 在 **样本稀缺**（如医学诊断）情境下表现尤佳，复杂模型易过拟合而 ATS 则保持稳健。  
   - **实验**：在 CIFAR‑100、ImageNet、医学影像数据集上均取得 **SCE / ECE** 指标的最新最优。

3. **《Vector‑Based Data Improves Left‑Right Eye‑Tracking Classifier Performance After a Covariate Distributional Shift》**  
   - **背景**：利用 **EEG** 预测眼球左/右视线，面临 **分布漂移** 与 **噪声干扰**。  
   - **方法**：将原本的 **二元离散特征** 拓展为 **细粒度向量特征**（包括时频、空间信息），并在 **分布漂移**（covariate shift）下做对比实验。  
   - **结果**：细粒度特征的模型在 **同分布** 与 **异分布** 测试集上均表现更稳，尤其在 **跨场景**（实验室 → 真实环境）时误差下降约 **20%**。  
   - **启示**：在 **跨域 EEG** 应用中，**特征细化** 能显著提升模型的 **鲁棒性**。

4. **《Robot Policy Learning from Demonstration Using Advantage Weighting and Early Termination (AWET)》**  
   - **目标**：结合 **离线专家示教** 与 **在线强化学习**，在真实机器人上快速收敛。  
   - **核心技术**：  
     - **Critic loss 加权**：使用 **Agent Advantage**（即当前策略相对专家的优势）对离线数据的值函数损失进行加权，强化与专家轨迹的一致性。  
     - **自动 Early Termination**：在 rollout 产生的轨迹与专家轨迹相似度低于阈值时提前终止，避免无效探索导致的 **策略漂移**。  
   - **实验**：在四个标准机器人任务（如 Fetch‑Reach、Pick‑Place）上，相比 **DAC, DAPG, SQIL** 等基线，收敛轮数减少 **30‑45%**，最终成功率提升 **5‑12%**。  

> **共性解读**：四篇工作都围绕 **“在有限硬件/数据/时间资源下保持性能”** 展开，分别从 **权重结构、输出标度、特征细化、学习过程控制** 四个维度提供 **通用的鲁棒化思路**。

### 2.3 可解释/符号学习

- **《Rule Extraction in Machine Learning: Chat Incremental Pattern Constructor》**  
  - **核心概念**：把 **文本** 视作 **token 图**，在图上增量构建 **有序转移规则**（token‑to‑token）。  
  - **系统组成**：  
    1. **知识库**（token ↔ definition）  
    2. **定义扩展**（Definition‑based expansion）  
    3. **相似度评分**（Jaccard on bitsets + linguistic bonuses）  
    4. **响应生成**（基于相似度的候选集合）  
  - **创新点**：  
    - **增量学习**：每收到新句子即更新图结构，无需重新训练全模型。  
    - **规则可视化**：输出的 **token‑transition rules** 直接可读，便于人类审查。  
    - **实现细节**：提供了 **词性缓存、二进制持久化、版本控制** 等工程化措施。  
  - **价值**：在 **对话系统** 与 **知识库构建** 场景提供了一条 **轻量级、可解释** 的规则抽取路径。

### 2.4 绿色/可持续 AI

- **《Eco2AI: carbon emissions tracking of machine learning models as the first step towards sustainable AI》**  
  - **产品**：开源 Python 包 **eco2AI**。  
  - **功能**：  
    - **实时监测** GPU/CPU 能耗（借助 **nvidia‑smi / psutil**）。  
    - **地区化 CO₂ 换算**（依据当地电网碳因子）。  
    - **报告生成**：包括 **训练/推理** 阶段的 **kWh 与 kg‑CO₂**，并可输出 **HTML/JSON** 报告。  
  - **技术要点**：对 **计量精度** 与 **地区因子库** 进行校准，兼容 **PyTorch、TensorFlow、JAX**。  
  - **意义**：为 **“绿色 AI”** 提供了 **可操作的计量工具**，有望在学术/工业评价体系中成为 **硬指标**。

### 2.5 主动学习与标注成本

- **《Deep Active Learning with Budget Annotation》**  
  - **问题**：大规模未标注数据易得，标注成本高，尤其在 **专业领域**。  
  - **方法**：  
    1. **不确定性度量**（如软最大概率） + **信息量度量**（如 **Expected Model Change**） 双重打分。  
    2. **Budget Annotator**：在设定的标注预算内自动对高分实例进行 **伪标签**（利用 **预训练大模型** 的预测），仅对剩余疑难实例请求人工标注。  
  - **实验**：在 **CIFAR‑10、ImageNet‑subset、医学影像** 数据集上，标注量降低 **30‑45%** 时保持 **1‑2%** 的精度差距。  
  - **创新点**：将 **主动学习** 与 **大模型** 的 **knowledge distillation** 融合，实现 **预算感知** 的标注策略。

### 2.6 领域专项应用

| 论文 | 领域 | 方法 | 实验/结果 |
|------|------|------|-----------|
| ④ **Intelligent decision-making method of TBM operating parameters** | 隧道掘进机（TBM） | 引入 **岩石破碎规律**，形成 **物理‑规则 + 数据挖掘 双驱动映射**；作为目标函数与约束进行 **多约束优化**。 | 在杭州第二水源工程现场验证，**渗透率提升 11.3%**，**整体成本下降 10%**。 |
| ⑨ **Scrutinizing Shipment Records To Thwart Illegal Timber Trade** | 木材贸易监控 | **Contrastive Learning‑based Heterogeneous Anomaly Detection (CHAD)**，针对 **异构表格数据**（数值+类别）进行无监督异常检测。 | 在公开基准与实际 **Bill of Lading** 数据上均优于 **Isolation Forest, DAGMM, Deep SVDD**；大幅降低超参数调优工作量。 |
| ⑦ **Vector‑Based Data Improves Left‑Right Eye‑Tracking Classifier** | EEG‑眼动 | 细粒度 **向量特征** vs. 粗粒度 **二元标签**，并在 **协变量漂移** 条件下评估鲁棒性。 | 细粒度模型在跨域测试上误差降低约 **20%**，表明特征细化能抵御分布漂移。 |
| ⑧ **Robot Policy Learning from Demonstration Using Advantage Weighting and Early Termination** | 机器人任务学习 | **AWET**：优势加权的价值函数 + 自动早停 | 四项机器人基准任务表现超出 **DAC、DAPG**，收敛速度提升 **30‑45%**。 |
| ⑫ **Online Decentralized Frank‑Wolfe…** | 智慧建筑能源调度 | **去
