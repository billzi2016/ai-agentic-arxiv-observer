# 2021-05-05 · cs.LG · Part 1/1

> 论文数：27 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑05‑05 cs.LG 研究动态报告**  
（共 27 篇论文，按研究主题划分，兼顾理论、方法、实验与应用，力求让非专业读者也能把握核心贡献）

---

## 一、物理约束的深度学习（Physics‑Infused Learning）

**共性：**  
- 传统数据驱动的神经网络往往在**物理规律未知或数据噪声大**时失效。  
- **Physics‑Informed Neural Networks (PINNs)** 通过在损失函数中直接加入 PDE/物理残差，实现“**把方程写进网络**”。  
- 最新工作进一步将 **不确定性传播**、**稀疏/噪声鲁棒性** 与 **迁移学习** 融入 PINNs，显著提升了模型的泛化与训练效率。

### 1.1 论文概览

| 编号 | 题目 | 核心贡献 |
|------|------|----------|
| **[1]** | *Improved Surrogate Modeling of Fluid Dynamics with Physics‑Informed Neural Networks* | - 在传统 PINNs 基础上加入 **物理正则化项**，显著提升噪声数据下的预测精度（噪声极大时误差降低 10×，仅部分物理信息时提升 2‑3 倍）。<br>- 提出 **转移优化**：利用已有模型的参数作为初始化，实现新情景收敛速度提升约 3×，误差亦提升 10 倍。 |
| **[23]** | *Physics‑informed Spline Learning for Nonlinear Dynamics Discovery* | - 结合 **样条插值** 与 **稀疏表示**，在极少且噪声数据下恢复动力学系统的解析方程。<br>- 通过物理残差驱动样条学习，实现对噪声的强鲁棒性，并与两种最新方法对比表现更佳。 |
| **[26]** | *PCE‑PINNs: Physics‑Informed Neural Networks for Uncertainty Propagation in Ocean Modeling* | - 将 **Polynomial Chaos Expansion (PCE)** 与 PINNs 融合，实现 **不确定性传播**（而非仅确定性预测）。<br>- 在局部输运方程上训练、预测参数不确定性，得到 1.5 万倍的加速，并保持较高的误差界限。 |

### 1.2 趋势与意义

1. **从确定性到不确定性**：从仅学习解的逼近（[1]）进化到 **PCE‑PINNs** 的不确定性量化，预示着 PINNs 正向真实工程决策（如气候、海洋）靠拢。  
2. **鲁棒性与小样本学习**：样条‑PINN 方案表明，**稀疏正则 + 物理残差** 能在极端少量、高噪声数据场景下仍然发现有效动力学模型，对实验科学尤为关键。  
3. **迁移与模块化**：转移优化提供了一种 **“物理知识的再利用”** 思路，未来有望在多场耦合仿真（流体‑结构‑热）中实现快速模型切换。

---

## 二、模型压缩、量化与高效训练

**共性：**  
- 随着大模型部署到移动端、边缘服务器，**参数与算力的压缩** 成为热点。  
- 研究聚焦于 **非结构化稀疏、定点量化、训练正则化** 三大方向，并尝试在 **训练阶段即加入压缩约束**，降低推理成本的同时保持或提升精度。

### 2.1 关键技术

| 编号 | 题目 | 方法亮点 |
|------|------|----------|
| **[4]** | *Q‑Rater: Non‑Convex Optimization for Post‑Training Uniform Quantization* | - 直接在 **低比特（≤4bit）** 环境下做 **非凸优化**，通过逐层搜索 **剪裁/四舍五入** 超参数并冻结，实现比传统凸优化更高的精度。 |
| **[5]** | *Encoding Weights of Irregular Sparsity for Fixed‑to‑Fixed Model Compression* | - 设计 **序列化固定‑到‑固定 (fixed‑to‑fixed) 编码**，将细粒度稀疏（CSR）转化为 **高度规则的存储结构**，几乎达到熵上限压缩率（Transformer、ResNet‑50）。 |
| **[6]** | *Modulating Regularization Frequency for Efficient Compression‑Aware Model Training* | - 将 **压缩频率**（每多少 minibatch 执行一次剪枝/低秩约束）作为正则化超参，证明 **调频 + 适当压缩比** 能显著提升收敛速度与最终精度（相较于每批次压缩的传统做法）。 |
| **[14]** | *Non‑Autoregressive vs Autoregressive Neural Networks for System Identification* | - 对比 **GRU、TCN** 两种结构的 **自回归与非自回归** 形式，发现非自回归在 **推理速度** 上快 5‑10 倍且同等或更好精度，提示在实时系统识别中可放弃传统递归。 |
| **[8]** | *CoSA: Scheduling by Constrained Optimization for Spatial Accelerators* | - 将 DNN **调度**（空间/时间映射）抽象为 **混合整数规划 (MIP)**，一次求解得到全局最优调度，性能提升 **几何均值 2.5×**，搜索时间缩短约 **90×**。 |
| **[20]** | *Scalable Graph Neural Network Training: The Case for Sampling* | - 综述 **全图 vs 采样** 两大训练范式，论证 **采样训练**（邻居抽样、子图抽样）是大规模 GNN 的唯一可扩展路径，并列举几套实现系统（DGL, PyG 等）。 |

### 2.2 趋势与实用价值

- **非凸后训练量化**（[4]）突破了传统量化只能在高比特下保持精度的瓶颈，为 **Edge AI**（手机、IoT）打开低功耗部署大模型的大门。  
- **固定‑到‑固定编码**（[5]）解决了细粒度稀疏在硬件上难以并行的问题，为 **专用加速器**（如稀疏 Tensor Core）提供了直接的输入格式。  
- **正则化频率**（[6]）提示压缩并非单纯“压得越多越好”，而是 **与训练节奏耦合的调度问题**，为 **高效压缩感知训练框架**（如 DeepCompression 2.0）提供理论依据。  
- **调度 MIP**（[8]）与 **采样训练**（[20]）共同指向一个方向：**系统层面的自动化搜索**（硬件‑软件协同）将取代手工调参，降低 DNN 部署门槛。

---

## 三、可解释、稳健的医疗人工智能

**共性：**  
- 医疗场景对 **安全、可解释性、对抗鲁棒性** 要求极高。  
- 近期工作在 **药物推荐、对抗检测、癫痫预测、ICU 预后** 四大任务上，分别引入 **残差递归、图神经网络、对抗解释、特征量化** 等技术，实现更高准确率、更低风险或更快推理。

### 3.1 论文要点

| 编号 | 题目 | 主要创新 |
|------|------|----------|
| **[7]** | *Change Matters: Medication Change Prediction with Recurrent Residual Networks* | - 提出 **MICRON**，利用 **残差递归结构** 只依据本次就诊新特征预测药物变化，显著节约历史记忆成本。<br>- 在住院/门诊数据集上提升 **F1** 3.5%（住院）/7.8%（门诊），训练时间缩至 38.3 s/epoch（1.5× 加速）。 |
| **[13]** | *Attack‑agnostic Adversarial Detection on Medical Data Using Explainable Machine Learning* | - 基于 **解释模型（如 SHAP、LIME）** 的异常检测框架，不依赖特定攻击方式。<br>- 在 MIMIC‑III EHR 与 MIMIC‑CXR 上分别取得 **77%/88%** 检测率，领先已有方法 >10%。 |
| **[24]** | *SafeDrug: Dual Molecular Graph Encoders for Recommending Effective and Safe Drug Combinations* | - 同时编码 **药物分子结构**（全局 MPNN）与 **药物‑患者交互图**（局部二分图），并通过 **可控损失** 调节 **DDI** 风险。<br>- 与基线相比降低 **DDI** 19.43%，Jaccard 相似度提升 2.88%，参数量、推理时间均约减半。 |
| **[25]** | *A Novel Multi‑scale Dilated 3D CNN for Epileptic Seizure Prediction* | - 采用 **3D 多尺度膨胀卷积** 捕获 EEG 时‑频‑通道三维关联，单模型即达到 **80.5% 准确率、85.8% 灵敏度**，超越现有方法。 |
| **[27]** | *Predicting ICU Length of Stay and Mortality Using Patient Vital Signs* | - 基于 **MIMIC** 数据，构建两套 **Random Forest** 预测模型（死亡率 89% 准确率，LOS 65%）。<br>- 引入 **Quantiles 特征工程**（21 维）提升模型在少特征情况下的鲁棒性。 |

### 3.2 医疗 AI 的新动向

1. **从“全局记忆”转向“增量更新”**（MICRON），降低对长期历史的依赖，适合 **实时监护** 场景。  
2. **解释驱动的对抗检测**（[13]）显示，利用 **可解释模型内部特征** 可以实现 **攻击无关** 的安全防护，这在法规严格的医疗领域尤为关键。  
3. **结构化药物图谱+可控 DDI**（SafeDrug）展示了 **多模态图神经网络** 在药物推荐中的潜力，为 **个性化用药** 提供更安全的自动化方案。  
4. **多尺度 3D CNN** 在 EEG 上的成功验证了 **时空卷积** 对于捕获生理信号中的微弱预兆的有效性。  

---

## 四、理论分析与泛化测度

**共性：**  
- 传统学习理论（VC 维度、Rademacher 复杂度）难以直接解释深层网络。  
- 近期工作从 **经验估计、噪声记忆、函数空间视角** 入手，提出 **更贴合实际 DNN** 的泛化界与收敛解释。

### 4.1 论文概要

| 编号 | 题目 | 关键结论 |
|------|------|----------|
| **[3]** | *A Theoretical‑Empirical Approach to Estimating Sample Complexity of DNNs* | - 在 **零训练误差** 与 **最近邻距离线性误差模型** 假设下，得到误差上界 **O(1/(δ N^{1/d}))**，其中 **d** 为网络感知的有效维度，**δ** 为半径常数。<br>- 实验在多任务、真实网络上验证该估计可预测所需训练样本量，对 **安全关键系统**（自动驾驶）数据规划有直接指导价值。 |
| **[15]** | *Understanding Short‑Range Memory Effects in Deep Neural Networks* | - 通过 **梯度噪声的自相关** 发现 SGD 更适合作为 **分数布朗运动 (FBM)** 的离散化，而非传统的纯高斯噪声模型。<br>- 推导 **首通时间** 与 **Hurst 参数** 的关系，解释为何 **更大 Hurst**（长记忆）使优化过程停留在 **平坦最小**，从而提升泛化。 |
| **[19]** | *How Fine‑Tuning Allows for Effective Meta‑Learning* | - 为 **MAML 类** 的微调提供 **统一的风险上界**，说明在任务共享相同底层表示时，微调可在 **梯度下降** 中实现 **指数收敛**。<br>- 与 “冻结表示” 的对比给出最坏情形下 **无优势** 的证明，理论上证实 **微调的必要性**。 |
| **[17]** | *Two‑layer neural networks with values in a Banach space* | - 将 **两层网络** 推广到 **Banach‑Riesz 空间**（含函数空间、向量值输出），在 **正向/逆向近似** 与 **Monte‑Carlo 速率** 上给出全新分析。<br>- 对 **测度学习、无穷维控制** 场景提供数学框架。 |

### 4.2 趋势解读

- **从容量度量到经验尺度**：[3] 通过 **最近邻距离** 直接关联样本分布与误差，摆脱了高维 VC 维度的不可计算性。  
- **SGD 的记忆效应**（[15]）为解释 **为何小批量 SGD 能收敛到更好解** 提供了全新视角，暗示 **调节批大小、学习率** 可间接控制 “记忆长度”。  
- **Fine‑tuning 的理论价值**（[19]）帮助解释 **Meta‑Learning** 在少样本学习中持续的成功，也为 **预训练‑微调** 流派提供了学术支撑。  
- **无穷维网络分析**
