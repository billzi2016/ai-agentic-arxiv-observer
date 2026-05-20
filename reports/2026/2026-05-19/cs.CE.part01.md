# 2026-05-19 · cs.CE · Part 1/1

> 论文数：9 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑05‑19  cs.CE（计算与信息工程）每日研究动态报告**  
（基于当日 9 篇 arXiv 论文标题与摘要，严格忠实原文，未进行任何推断）

---

## Ⅰ. 研究概览与热点方向

| 序号 | 论文主题（关键词） | 所属热点方向（本报告划分） |
|------|--------------------|----------------------------|
| 1 | AMM（自动化做市商）中的 **Loss‑Versus‑Rebalancing (LVR)** 与 **Collateralized Liquidity Scaling** | **去中心化金融‑风险管理** |
| 2 | 基于 **DIN EN ISO 10140** 的 **有限元** 建筑声学实验室仿真 | **建筑声学‑数值模拟** |
| 3 | **Dual Physics‑Informed Kolmogorov‑Arnold Neural Networks** 用于 **拓扑优化** | **深度学习‑拓扑优化** |
| 4 | **RefineGPT**：专用于炼油 **单元级工艺图** 自动生成的 LLM 系统 | **大模型‑工业流程合成** |
| 5 | **GELATO**：多材料 **凝胶‑弹性体** 拓扑优化框架 | **材料与结构‑可程控软体** |
| 6 | 通过 **Learned Functional Perturbations** 与 **CRPS** 实现 **不确定性感知的机器学习势能** | **机器学习势能‑不确定性量化** |
| 7 | 基于全链上数据的 **Crypto‑Asset 组合** 与 **现代投资组合理论（MPT）** 实证 | **区块链金融‑组合分析** |
| 8 | **Compliance‑Matrix Induced Norms** 在结构 **拓扑优化** 中的比较研究 | **结构拓扑优化‑目标函数设计** |
| 9 | **PyTorch 可微分 PDE 求解器** 与 **RANS 闭合模型校正** 框架 | **可微分物理‑逆问题** |

> **整体趋势**：  
> - **物理‑驱动的深度学习** 正在从单一物理场（结构、流体）向 **多物理耦合** 与 **材料可程控** 扩展。  
> - **可微分编程**（Differentiable Programming）与 **端到端优化** 成为求解 PDE‑约束逆问题的新标准工具。  
> - **行业专化的大模型**（如 RefineGPT）开始出现，强调 **链路式（pipeline）数据抽取 + CoT 细粒度标注** 以桥接自然语言与工程图形的语义鸿沟。  
> - 在 **金融去中心化** 与 **区块链** 场景中，完整账本提供了前所未有的大规模微观数据，使传统金融理论（MPT）得以在全链上严谨检验。  
> - **不确定性量化（UQ）** 仍是机器学习势能模型的瓶颈，本文展示的 **CRPS‑驱动的功能扰动** 方法提供了无需集合（ensemble）即可获得可靠置信度的路径。  

下面逐篇展开核心贡献、技术要点、实验验证及潜在应用。

---

## Ⅱ. 代表性工作详解

### 1. Bounding LVR in AMMs via Secant‑Tangent Divergence and Collateralized Liquidity Scaling
- **研究背景**：在去中心化交易所的 AMM（自动化做市商）中，提供更深的流动性可以降低交易滑点，但也会使流动性提供者（LP）面对更高的 **Loss‑Versus‑Rebalancing (LVR)**，即因套利行为导致的潜在损失。
- **核心贡献**  
  1. **几何分析**：首次用 **Secant‑Tangent Divergence**（执行滑点与边际价格偏差之间的几何分歧）对 LVR 与流动性深度的关系进行定量刻画。  
  2. **Hybrid Liquidity‑Collateral Pool (HLCP)**：提出一种 **N‑scaled 虚拟不变式 + 抵押金缓冲** 的混合池结构，旨在在不增加 LVR 的前提下提升执行质量。  
  3. **触发式抵押注入规则**：基于上述几何分歧设计阈值触发机制，实现自动向池中注入抵押金以防止缓冲一次性耗尽。  
  4. **理论与实验**：  
     - 在 **双寡头（duopoly）模型** 中证明，在高饱和背景流动性、非零波动率或抵押金收益的条件下，采用 HLCP 是 **Nash 均衡** 且 **Pareto 改进** 的策略。  
     - **压力情景（stochastic‑volatility‑with‑jumps）** 模拟显示触发规则可以避免一次性缓冲清空。  
     - 使用 **2025 年 Uniswap V2** 真实交易数据（零抵押金收益）验证：HLCP 相比传统 CPMM 在实现 LVR 下降的同时，LP 的净收益更高。  
- **潜在应用**：可直接嵌入现有 AMM 协议（如 Uniswap、Curve）作为风险缓冲层，提升 LP 的风险/回报比，促进流动性长期稳定。

---

### 2. Building Acoustics 01: Finite Element Model of an Building Acoustics Test Facility to Predict the Sound Transmission Loss Based on DIN EN ISO 10140
- **研究背景**：建筑声学中，需要评估 **声传输损失（STL）** 以预测墙体、隔音材料的噪声抑制效果。传统实验成本高、周期长。
- **技术路线**  
  - 采用 **有限元方法（FEM）** 构建符合 **DIN EN ISO 10140** 标准的 **单层/双层墙体** 测试设施的虚拟原型。  
  - **几何/网格生成** 使用 **SALOME 9.14**，矩阵组装与求解采用机构内部研发的 **elPaSo** 代码。  
  - 通过与商用软件 **COMSOL 6.3** 对小尺度实验装置的对比，完成 **模型验证**。  
  - 对大尺度设施采用 **频率‑与域特定离散化**，在 **1/3 个倍频带（8 Hz–630 Hz）** 计算三种样本的 STL。  
- **实验结果**：双层墙体配合绝缘材料的 STL 与文献给出的理论曲线吻合良好，说明该虚拟原型能够可靠预测不同材料与几何配置的声学性能。  
- **实际意义**：为建筑师在早期概念设计阶段提供 **快速、低成本** 的声学评估手段，帮助实现材料/结构的噪声控制最优化。

---

### 3. A Dual Physics‑Informed Kolmogorov‑Arnold Neural Network Framework for Continuum Topology Optimization
- **研究背景**：拓扑优化（Topology Optimization, TO）需要 **结构分析（PDE 求解）** 与 **设计变量更新（灵敏度分析）** 两大步骤。传统的 **Physics‑Informed Neural Networks (PINNs)** 已尝试替代数值求解，但仍受 **计算成本、谱偏差（spectral bias）** 与 **适用性** 的限制。
- **创新点**  
  1. 引入 **Higher‑Order ReLU‑based Kolmogorov‑Arnold Networks (HRKANs)**，分别构建 **d‑HRKAN**（位移预测） 与 **s‑HRKAN**（灵敏度预测）。  
  2. 通过 **可学习激活函数（learnable activation functions）**，提升网络对 **高频特征** 的表达能力，显著降低 PINN 常见的光谱偏差。  
  3. 将两网络组合命名为 **Dual Physics‑Informed Kolmogorov‑Arnold Networks‑based Topology Optimization (DPIKAN‑TO)**。  
- **实验验证**：在 **线性结构、柔顺机制、流固耦合系统** 三类基准上，DPIKAN‑TO 能在 **相同或更高的优化质量** 下实现 **显著的计算效率提升**（相较于传统 PINN‑TO）。此外，可学习激活函数的通用性使框架易于迁移至 **新型 PDE（如热‑弹耦合）**。  
- **潜在影响**：为 **多物理场** 拓扑优化提供更快速、可扩展的神经网络工具，降低对高性能数值求解器的依赖。

---

### 4. RefiningGPT: Specialized language Models for Automated Refinery Unit‑level Process Diagram Synthesis
- **研究背景**：炼油工业的 **单元级工艺图（Unit‑level Process Diagrams, UPDs）** 是把抽象需求映射为具体装置的关键，但手工绘制耗时且易出错。直接使用通用大语言模型（LLM）难以满足 **化工工艺的严密物理逻辑**。
- **系统架构**  
  - **层次化设计**：  
    - **小型监督微调模型** 负责 **单元选择**（满足设计约束的关键设备，如蒸馏塔、换热器）。  
    - **大型 LLM** 负责 **单元连线与拓扑生成**，形成完整的工艺图。  
  - **数据流水线**：从历史的 **噪声、非结构化工艺图** 中抽取 **潜在工艺模块（latent process motifs）**，并通过 **链式思考（Chain‑of‑Thought, CoT）** 生成 **带有推理过程的高质量标注**。  
- **实验结果**：在内部炼油设计基准上，RefineGPT 对 **拓扑一致性** 与 **化学工程可行性** 的提升幅度显著，证明了 **领域专化+CoT 训练** 能有效弥合自然语言与工程图形之间的语义鸿沟。  
- **行业价值**：可用于 **AI 辅助的工艺规划、快速概念验证**，降低工程师的手工工作量，加速新装置的概念设计。

---

### 5. GELATO: Multi‑Material Topology Optimization of Programmable Gel‑Elastomer Structures
- **研究背景**： **凝胶‑弹性体复合材料** 结合了主动膨胀的水凝胶（hydrogel）与被动弹性体（elastomer），能够在 **多物理场（化学、温度、机械）** 激励下实现 **可编程形变**。传统设计难以处理 **拓扑 + 材料分布** 的联合优化。
- **方法概述**  
  - 采用 **坐标基神经网络（coordinate‑based neural network）** 表示设计变量，实现 **全微分**、**端到端** 的优化。  
  - 基于 **Flory‑Rehner 理论** 建立 **统一本构模型**，同时描述水凝胶的膨胀响应与弹性体的基体刚度。  
  - 引入 **隐式微分（implicit differentiation）**，使得 **目标函数、约束、离散化** 都能够在同一梯度计算图中自动求导。  
- **实验展示**：  
  - **形状编程结构** 与 **软体执行器** 的优化结果显示，能够实现预设的多模态变形路径。  
  - 在 **有机‑凝胶/水凝胶复合体** 中，实现了 **跨化学溶剂的多刺激响应**。  
  - 对 **各向异性水凝胶**，进一步优化了 **纤维取向** 与 **拓扑** 的耦合。  
- **代码公开**：实现基于 **JAX**，已开源以促进 **可重复性** 与 **基准比较**。  
- **应用前景**：适用于 **可穿戴电子、软体机器人、药物递送系统** 等对 **形变可编程** 有高要求的场景。

---

### 6. Uncertainty‑aware Machine Learning Interatomic Potentials via Learned Functional Perturbations
- **研究背景**： **机器学习势能（MLIP）** 能以近 **ab‑initio** 精度提供大规模分子动力学，但在 **分布外（O.O.D）** 配置上可能出现 **静默失效**，迫切需要 **可靠的不确定性量化（UQ）**。
- **技术创新**  
  1. **功能扰动（functional perturbation）**：在已有确定性 MLIP（如 **P‑EGNN**、**Orb‑v3**）之上学习一个 **可微分的扰动函数**，将其转化为 **概率分布输出**。  
  2. **端到端 CRPS 损失**：使用 **连续排名概率得分（Continuous Ranked Probability Score, CRPS）** 作为训练目标，确保预测分布在统计意义上是 **proper scoring rule**。  
  3. **无需 ensembles**：相比于传统的 **贝叶斯或集成** 方法，功能扰动只需增加少量可学习参数，即可实现 **不确定性估计**。  
- **实验评估**  
  - 在 **N‑body 带电粒子基准** 上，**P‑EGNN** 的 CRPS 比最先进的 **BLIP** 提高 **19%‑32%**（不同训练规模）。  
  - 对 **二氧化硅（silica）** 数据集的 **Orb‑v3** 进行微调后，预测不确定性与实际误差的 **Spearman 相关系数** 从 **0.75（BLIP‑Orb）** 上升至 **0.84**。  
- **意义**：提供了一条 **轻量级、可扩展的 UQ 方案**，对 **主动学习**、**高风险 MD 仿真**（如裂纹传播、相变）尤为重要。

---

### 7. Modern Portfolio Theory in the Crypto‑Wilderness
- **研究背景**：传统金融市场中，**现代组合理论（MPT）** 的检验受限于数据获取难度；而 **区块链** 的公开账本为完整资产组合的重建提供了前所未有的机会。  
- **数据规模**：重建了 **2015‑2025** 期间 **116 百万** 个 **Ethereum** 账户的完整资产持仓历程，涵盖所有 ERC‑20 代币的转移记录。  
- **核心发现**  
  1. **进入时机**（即首次持仓的月份）是 **实现收益的主导因素**，解释了 **70%‑79%** 的收益方差。  
  2. **资产配置** 的影响相对较小；多数账户极度 **单一资产持有**（**83.35%** 的账户只持有一种代币），导致 **高度集中**。  
  3. **双资产组合** 在相同资产集合下距离 **约束有效前沿** 最近，但这种接近来源于 **可选资产集合的狭窄
