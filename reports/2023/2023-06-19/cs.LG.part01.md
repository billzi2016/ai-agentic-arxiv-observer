# 2023-06-19 · cs.LG · Part 1/1

> 论文数：53 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑06‑19  cs.LG 研究动态报告（第 1/1 部分，共 53 篇）**  

> 本报告全部依据论文摘要撰写，未对未出现的信息进行推断。文中所有模型、数据集、方法名称均保留原英文，便于检索。为帮助非专业读者理解，每个技术点均配以简要科普解释。  

---

## 一、热点主题概览  

| 主题 | 涉及篇数 | 关键技术/方法 | 典型代表 |
|------|----------|--------------|----------|
| **高维稀疏/隐私‑联邦学习** | 6 | Masked AutoEncoder、层次联邦（HFL）+移动性、自动化子抽样、自动调节步长、局部自适应学习率 | VHGM‑MAE、Data‑Heterogeneous Hierarchical FL、AdaSelection、Δ‑SGD、Adaptive Federated Learning、Partial Hypernetworks |
| **时空图、交通与城市感知** | 5 | 对抗式对比学习的图增强、细粒度交通图、道路‑黑点检测、异常检测（光网络） | GraphST、FDTI、Deep learning based black spot identification、Machine Learning for Real‑Time Anomaly Detection in Optical Networks、Spatial‑Temporal Graph Learning |
| **强化学习（RL）样本效率、稳健性与理论** | 6 | 模型失配鲁棒性、分离模型模仿、任务适配检索、样本塑性 (Plasticity)、统计检验 AdaStop、对抗训练非零和博弈 | On the Model‑Misspecification in RL、SeMAIL、Deep RL with Task‑Adaptive Retrieval via Hypernetwork、PLASTIC、AdaStop、Adversarial Training Should Be Cast as a Non‑Zero‑Sum Game |
| **大模型 / Transformer 在图、代码、时间序列** | 7 | 单层全局注意、结构化表示学习、代码仓库上下文、跨域迁移、LLM 金融解释 | SGFormer、NAR‑Former V2、RepoFusion、Transformer Training Strategies for Load Forecasting、Temporal Data Meets LLM、CAT‑Walk、Sparse Modular Activation (SMA) |
| **可解释性、因果与公平性** | 9 | SHAP、Shapley分解、因果效应正则化、自动特征重加权、交叉属性公平、模型‑数据解释交互 | Detection of Sensor‑To‑Sensor Variations using XAI、Explaining the Model and Feature Dependencies by Decomposition of the Shapley Value、Causal Effect Regularization、Simple and Fast Group Robustness by Automatic Feature Reweighting、Fairness‑aware Message Passing for GNN、Insufficiently Justified Disparate Impact、Confidence‑Based Model Selection、Front‑door Adjustment Beyond Markov Equivalence、Causal Effect Regularization |
| **鲁棒性认证、对抗与安全** | 3 | 动态规划鲁棒认证、非零和对抗训练、投资组合 RL 稳健性 | BNN‑DP、Adversarial Training Should Be Cast as a Non‑Zero‑Sum Game、Benchmarking Robustness of Deep Reinforcement Learning approaches to Online Portfolio Management |
| **其他新兴方向** | 6 | 低预算主动学习、PAC‑Chernoff 泛化界、误差校正负荷预测、低功耗硬件协同、气候模型解释、对手建模 | Taming Small‑sample Bias in Low‑budget Active Learning、PAC‑Chernoff Bounds、An Error Correction Mid‑term Electricity Load Forecasting Model、Co‑design Hardware and Algorithm for Vector Search、Neuro‑Symbolic Bi‑Directional Translation、Learning Models of Adversarial Agent Behavior under Partial Observability |

> **整体趋势**：  
> 1. **跨模态与高维稀疏数据** 的生成、补全与隐私保护成为核心需求；  
> 2. **时空图与城市感知** 继续向“对抗式自监督+多视图增强”发展，以提升对噪声和缺失数据的鲁棒性；  
> 3. **强化学习** 正在从“单纯采样效率”转向 **理论层面的模型失配鲁棒性** 与 **统计可信度**；  
> 4. **Transformer** 在 **大规模图 / 代码 / 时间序列** 场景的 **轻量化** 与 **跨域迁移** 仍是热点；  
> 5. **可解释性、因果与公平** 研究逐渐从 **后置解释** 向 **因果驱动的正则化** 与 **自动化特征重加权** 迁移。  

---

## 二、代表性工作细评  

### 1. 高维稀疏/隐私‑联邦学习  

| 编号 | 论文标题 | 核心贡献 | 方法特点 | 任务/实验 |
|------|-----------|----------|----------|-----------|
| **[1]** | **Virtual Human Generative Model: Masked Modeling Approach for Learning Human Characteristics** | 首个面向 2000+ 医疗属性的 **联合概率生成模型**（VHGM），提出 **VHGM‑MAE**（Masked AutoEncoder）专为高维稀疏健康数据设计。 | - 采用 **Likelihood‑based** 异构分布建模<br>- **Transformer‑MAE** 捕获观察与缺失属性间复杂依赖<br>- 通过多样缺失模式的训练方案缓解 **small‑n‑large‑p** 问题 | 在缺失值填补与合成数据生成两项任务上均显著优于基线 |
| **[3]** | **Data‑Heterogeneous Hierarchical Federated Learning with Mobility** | 将 **车辆移动性** 视为 **降低数据异质性** 的资源，给出 **收敛上界** 并验证移动性可提升模型精度至 **+15.1%**（CIFAR‑10, CNN）。 | - 层次联邦（HFL）框架<br>- 理论分析移动性对收敛的正向影响 | 仿真验证，强调 **移动性 → 数据多样性 → 精度提升** |
| **[11]** | **AdaSelection: Accelerating Deep Learning Training through Data Subsampling** | 提出 **AdaSelection**：在每个 mini‑batch 中自适应挑选信息量最大的样本，兼容任意基线抽样策略。 | - 结合 **方法级重要性** 与 **样本级重要性**<br>- 记录每条样本的前向/反向信息以指导抽样 | 在图像、语言分类及回归任务上，训练时间显著缩短且精度不降 |
| **[53]** | **Adaptive Federated Learning with Auto‑Tuned Clients** | **Δ‑SGD**：每个客户端根据本地函数光滑度自适应步长，无需全局超参同步。 | - 客户端局部 **自适应学习率** 规则<br>- 提供理论收敛证明 | 多种 FL 场景实验表明收敛更快、对异构性更鲁棒 |
| **[10]** | **Partial Hypernetworks for Continual Learning** | 将 **Hypernetwork** 的权重生成限制在模型后几层（**Partial**），并 **冻结前层**；实验显示冻结层数与任务流分布相似度正相关，显著降低计算开销且对噪声流更稳健。 | - 受 **latent replay** 启发的 **层级生成**<br>- 在 **Split CIFAR‑100 / TinyImageNet** 上对比表现优于完整 Hypernetworks | 重点解决 **持续学习中的遗忘与计算成本** |
| **[2]** *（也属于时空图，但在自监督抽样中使用了对抗式对比学习）* | **Spatial‑Temporal Graph Learning with Adversarial Contrastive Adaptation** | **GraphST**：自监督对抗式对比学习 + **跨视图对比**，自动挑选 **hard samples**，提升图结构噪声下的表示鲁棒性。 | - **Adversarial Contrastive** 生成多视图增强<br>- **Cross‑view contrastive** 捕获视图间依赖 | 在城市犯罪、交通流预测等真实数据集上取得显著提升，代码已开源 |

**趋势解读**  
- **Mask‑based 自监督**（MAE、GraphST）正在成为高维稀疏数据的标准工具，能够在缺失/噪声严重的真实场景下仍有效学习。  
- **移动/异构性** 不再仅是通信挑战，而被主动利用以提升 **数据多样性**，这为 **移动边缘联邦** 提供了理论依据。  
- **局部自适应**（Δ‑SGD、AdaSelection）展示了在 **大规模分布式训练** 中通过 **样本/学习率自适应** 达到 **加速 + 稳定** 的双重目标。

---

### 2. 时空图、交通与城市感知  

| 编号 | 论文标题 | 核心贡献 | 方法特点 | 任务/实验 |
|------|-----------|----------|----------|-----------|
| **[2]** | **Spatial‑Temporal Graph Learning with Adversarial Contrastive Adaptation** | 见上表 | 对抗式自监督、多视图对比 | 城市犯罪、交通流预测 |
| **[8]** | **FDNet: Focal Decomposed Network for Efficient, Robust and Practical Time Series Forecasting** | 打破 “全局特征映射” 思路，仅利用 **局部细粒度特征**；提出 **focal 输入序列分解** 解决 **长序列时间输入（LSTI）** 问题。 | - 理论证明本地特征足以预测<br>- **不依赖任何时序先验**（只有自回归） | 在 6 大真实基准上 MSE 平均降低 **38.4%**；对比 13 种 SOTA |
| **[12]** | **Deep learning based black spot identification on Greek road networks** | 构建公开数据集 **BSNG**，提出 **高精度黑点检测** 方法，帮助发现道路事故高密度区域。 | - 融合警察与政府事故报告<br>- 解决 **数据稀缺、质量低** 的痛点 | 在希腊北部道路网络上实现对 **黑点** 的精确定位 |
| **[13]** | **Machine Learning for Real‑Time Anomaly Detection in Optical Networks** | 使用 **Encoder‑Decoder（ED）+递归单元** 对 **QoT**（传输质量）进行 **多步预测**，再基于 **统计假设检验** 实时捕获异常。 | - **预测软故障演化**（多天）<br>- 无需标注异常，避免传统 **监督/无监督** 的局限 | 实验证明 QoT 预测信息是异常检测的关键 |
| **[28]** | **FDTI: Fine‑grained Deep Traffic Inference with Roadnet‑enriched Graph** | 首次在 **城市级别** 进行 **1 分钟粒度** 交通预测；构建 **信号驱动的细粒交通图**，并加入 **动态移动卷积** 与 **流量守恒** 约束。 | - **物理可解释的动态图卷积**<br>- **Roadnet‑enriched** 捕获信号调度影响 | 在多个城市数据集上获得 SOTA，首次实现 **city‑scale** 细粒度预测 |

**趋势解读**  
- **对抗式自监督** 与 **跨视图对比** 正在成为时空图学习的主流，以克服 **图结构噪声、缺失与不完整** 的难题。  
- **局部/细粒度特征**（FDNet、FDTI）正替代传统的全局特征工程，尤其在 **长序列、快速变化** 的交通/光网络场景中表现卓越。  
- **跨模态融合**（QoT 预测 → 异常检测）展示了 **预测+检测** 的统一框架，可显著降低对标注数据的依赖。

---

### 3. 强化学习（RL）样本效率、稳健性与理论  

| 编号 | 论文标题 | 核心贡献 | 方法特点 | 任务/实验 |
|------|-----------|----------|----------|-----------|
| **[4]** | **On the Model‑Misspecification in Reinforcement Learning** | 统一理论框架证明 **value‑based 与 model‑based** 方法在 **局部模型失配** 下可实现 **鲁棒 regret**（$\widetilde{O}(\sqrt{K}+K\zeta)$），并给出 **无需先验 $\zeta$** 的实用算法。 | - 通过 **精细算法设计 + 复杂分析** 处理 **general function approximation**<br>- 强调 **局部误差** 与 **整体鲁棒性** 的关系 | 理论证明 + 实验验证在函数逼近场景下的优势 |
| **[5]** | **SeMAIL: Eliminating Distractors in Visual Imitation via Separated Models** | 将 **环境动力学** 按 **任务相关/无关** 分离（由动作决定），分别建模，从而在 **视觉模仿** 中剔除移动干扰。 | - **Separated Model‑based Adversarial Imitation Learning**（SeMAIL）<br>- 仅在 **任务相关状态空间** 进行轨迹想象 | 在多种视觉控制任务（含不同背景）上实现 **近专家** 性能 |
| **[6]** | **Deep Reinforcement Learning with Task‑Adaptive Retrieval via Hypernetwork** | 引入 **任务条件 Hypernetwork** 生成检索网络参数，实现 **从历史任务经验中检索最相关信息** 并与决策网络协同。 | - **两层检索 → 决策** 动态调节机制<br>- 在 **Minigrid 多任务** 环境中显著优于基线 | 说明 **人类海马体** 类比的可行实现 |
| **[9]** | **PLASTIC: Improving Input and Label Plasticity for Sample Efficient Reinforcement Learning** | 将 **输入塑性**（平滑 loss 最小点）与 **标签塑性**（梯度传播改进）分别量化，提出 **PLASTIC** 同时提升两者，使 **多次更新** 不导致过拟合。 | - 通过 **更平滑的 loss** 与 **改进的梯度流** 实现<br>- 在 **Atari‑100k** 与 **DeepMind Control** 上竞争 SOTA | 强调 **保持模型塑性** 是提升样本效率的关键 |
| **[26]** | **
