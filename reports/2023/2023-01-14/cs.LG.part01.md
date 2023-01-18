# 2023-01-14 · cs.LG · Part 1/1

> 论文数：13 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑01‑14 **cs.LG** 研究动态报告  
（共 13 篇论文，全部来自 arXiv）

---

## 一、当日热点方向概览  

| 方向 | 代表性论文（篇号） | 主要关注点 |
|------|-------------------|-----------|
| **联邦学习 + 对比/蒸馏** | ① FedSSC、④ Knowledge Distillation in Federated Edge Learning: A Survey | 通过 **Supervised Contrastive Learning**（对比学习）或 **Knowledge Distillation**（知识蒸馏）缓解异构本地数据导致的性能下降，并兼顾终端算力、隐私。 |
| **图神经网络（GNN）与预训练/蒸馏** | ⑤ CrysGNN、⑥ State of the Art and Potentialities of Graph‑level Learning | 大规模 **无标签晶体图** 预训练 → **蒸馏** 到下游属性预测模型；以及对 **图层级学习**（从传统特征到深度图神经网络）的系统性梳理。 |
| **神经网络安全与可验证性** | ② First Three Years of VNN‑COMP | 国际 **Neural Network Verification Competition** 的历届赛况、方法趋势与未来展望。 |
| **网络训练动力学与频谱偏置** | ③ Understanding the Spectral Bias of Coordinate Based MLPs Via Training Dynamics | 通过 **ReLU MLP** 的激活区域与梯度下降速率关系，解释 **低维频谱偏置** 并说明 **位置编码** 的缓解机制。 |
| **函数式数据的神经网络** | Ⅷ Functional Neural Networks | 将 **FDA**（函数数据分析）思想嵌入 MLP/CNN，得到 **Shift‑Invariant** 的 **Functional Neural Networks (FNNs)**，并在 **EEG** 分类上取得优势。 |
| **深度学习在工程物理建模** | Ⅸ Static, dynamic and stability analysis of multi-dimensional functional graded plate… | 结合 **有限元**（MITC4）与 **Deep Neural Network + Batch Normalization**，对 **功能梯度板**（FG plate）进行快速静/动/屈曲预测。 |
| **语义‑高效通信 + 强化学习** | Ⅹ Semantic and Effective Communication for Remote Control Tasks… | 使用 **VQ‑VAE** 编码 + **DRL** 动态调节量化层级，实现 **远程 POMDP** 中的通信压缩并提升控制性能。 |
| **时间序列 / 能源预测** | Ⅺ Day‑Ahead PV Power Forecasting Based on MSTL‑TFT | 结合 **MSTL**（多季节‑趋势分解）与 **Temporal Fusion Transformer (TFT)**，在 **DKASC** 太阳能数据集上实现更精准的日预报。 |
| **药物组合预测** | Ⅻ Drug Synergistic Combinations Predictions via Large‑Scale Pre‑Training… | 大规模 **多模态预训练** + **图结构学习**（可学习伪关系），在 **AstraZeneca** 数据集上显著提升 AU‑ROC。 |
| **风险规避强化学习** | ⅩⅢ Risk‑Averse Reinforcement Learning via Dynamic Time‑Consistent Risk Measures | 将 **Expected Conditional Risk Measures (ECRMs)** 与 **CVaR** 融合成 **时间一致** 的风险度量，构造等价的 **risk‑neutral MDP** 并实现 **深度 Q‑learning**。 |

> **总体趋向**：  
> 1. **跨域蒸馏/预训练**——从材料科学（CrysGNN）到药物发现（药物组合），大规模无标签或多模态数据的预训练成为提升下游任务的通用手段。  
> 2. **对比学习与知识蒸馏**在**联邦学习**场景中被重新包装，以解决数据异构和算力受限的痛点。  
> 3. **可验证性与安全**逐渐形成社区赛事（VNN‑COMP），推动工具标准化与竞争。  
> 4. **训练动力学解释**（频谱偏置）与 **输入编码**（位置/正弦编码）继续深化对网络本质的理解。  
> 5. **通信感知协同**（VQ‑VAE + DRL）在 **5G+** 场景下展示了“语义通信”概念的可行实现。  

---

## 二、代表性工作详解  

### 1. 联邦学习方向  

#### ① FedSSC: Shared Supervised‑Contrastive Federated Learning  
- **核心贡献**：在传统 **FedAvg** 的基础上，引入 **Supervised Contrastive Learning (SCL)** 作为正则项，使各设备间能够共享 **类内特征平均向量**，并通过 **余弦相似度** 强化同类特征、驱散异类特征。  
- **技术要点**：  
  - 训练时每个设备计算本地特征向量后与其他设备同类的 **平均特征图** 进行对齐（最小化余弦距离），与不同类特征距离最大化。  
  - 该正则与 **Moon** 正则（用于对齐全局特征空间）共同使用，实验表明在 **heterogeneous data** 环境下显著提升精度，优于其他已有正则（如 FedProx、FedAvg+KD 等）。  
- **实验场景**：未细化，但暗示使用常见联邦学习基准（如 CIFAR‑10/100、FEMNIST）进行对比。  

#### ④ Knowledge Distillation in Federated Edge Learning: A Survey  
- **核心贡献**：系统性梳理 **Knowledge Distillation (KD)** 在 **Federated Edge Learning (FEL)** 中的应用，覆盖 **资源限制、个性化、网络异构** 三大挑战。  
- **结构**：  
  1. **KD 基础**（教师‑学生框架、蒸馏损失形式）。  
  2. **FEL 场景**：集中式教师、分布式学生、或交叉蒸馏；针对 **模型压缩、跨设备知识共享** 的多种方案。  
  3. **局限性**：如教师模型同步开销、蒸馏噪声、隐私泄露风险。  
  4. **未来方向**：结合 **差分隐私、联邦对比学习**、以及 **自适应蒸馏策略**。  
- **价值**：为后续研究提供 **技术路线图**，尤其在 **5G/IoT** 场景中实现高效、隐私友好的模型协同。  

> **共同点**：两篇工作都在 **联邦学习** 场景下探索 **信息共享**（对比特征或蒸馏知识）以缓解 **数据非独立同分布 (Non‑IID)** 的负面影响。  
> **差异**：FedSSC 提出具体的 **对比正则** 并在实验中验证；④ 则是 **综述**，重点在 **方法体系与挑战**，没有新算法。  

---

### 2. 图神经网络与预训练  

#### ⑤ CrysGNN : Distilling pre‑trained knowledge to enhance property prediction for crystalline materials  
- **核心贡献**：构建 **CrysGNN**，一种 **大规模无标签晶体图**（≈ 800 K）预训练的 **Graph Neural Network**，捕捉 **节点+全图结构** 信息。随后 **蒸馏** 该预训练模型的知识到若干 **属性预测**（formation energy、bandgap、bulk modulus 等）基线模型。  
- **技术亮点**：  
  - **预训练目标**：可能为 **自监督任务**（未在摘要中明确），但重点是生成 **通用表示**。  
  - **蒸馏方式**：通过教师模型的 **隐藏表征** 或 **软标签** 向学生模型转移，显著提升 **SOTA** 预测精度，且优于单纯 **微调**。  
  - **资源开源**：提供 **预训练模型** 与 **800 K** 晶体图数据集，便于社区直接插拔使用。  
- **实验**：在多个公开属性数据集上进行对比实验，所有 SOTA 方法在加入蒸馏后均超越原始版本（“good margins”）。  

#### ⑥ State of the Art and Potentialities of Graph‑level Learning  
- **核心贡献**：首个**系统化综述**，从 **传统手工特征** 到 **深度图神经网络**、**图池化** 四大分支，对 **graph‑level learning**（输入为“图的集合”）进行 **完整分类**。  
- **内容**：  
  - **传统**：基于子结构、图核的特征提取。  
  - **深度网络**：基于 **全连接/卷积** 的图表示。  
  **- GNN 系列**：Message Passing, GraphSAGE, GIN 等。  
  - **图池化**：DiffPool、SAGPooling 等，将可变大小图压缩为固定维度向量。  
- **评测**：列举 **benchmark 数据集**（MUTAG、PROTEINS、ZINC 等）以及 **评价指标**（ROC‑AUC、MAE、Accuracy），并提出 **12 条未来研究方向**（如可解释性、跨模态图学习、图生成等）。  

> **共同点**：两篇都围绕 **图表示学习**，但 ⑤ 侧重 **具体预训练+蒸馏** 方案并提供实证，⑥ 则提供 **宏观视角**，帮助定位 ⑤ 所在的技术层次（属于 **预训练‑蒸馏** 子类）。  

---

### 3. 神经网络可验证性  

#### ② First Three Years of the International Verification of Neural Networks Competition (VNN‑COMP)  
- **核心贡献**：回顾 **2020‑2022** 三届 **VNN‑COMP**，对 **参赛工具、任务类别**（图像分类安全、神经控制、强化学习、自动驾驶等）进行 **元分析**。  
- **关键要素**：  
  - **赛事流程**：提交 **模型验证器** → 对 **输入‑输出规范**（如鲁棒性、稳健性）进行判定。  
  - **技术趋势**：从早期的 **SMT/ILP** 方案，演进到结合 **abstract interpretation、MILP、深度学习加速** 的混合框架。  
  - **成绩格局**：部分工具在 **高维深度网络** 上已实现 **完整可证明**（无误报）; 但仍受限于 **网络规模、非线性激活**。  
- **展望**：提出 **规范标准化、跨平台工具链、对抗性训练的验证集成** 等方向，期待 **更大规模、更多任务** 的竞赛。  

---

### 4. 频谱偏置与训练动力学  

#### ③ Understanding the Spectral Bias of Coordinate Based MLPs Via Training Dynamics  
- **核心贡献**：提供 **直接的梯度动力学视角**，解释 **ReLU MLP** 为何在 **低维输入** 下出现 **严重的频谱偏置**（只学习低频）。  
- **方法要点**：  
  - 将 **激活区域**（ReLU 划分的线性块）与 **梯度下降收敛速度** 关联，形成 **局部收敛速率‑频率** 的数学映射。  
  - 通过 **空间信息**（信号的局部变化）分析，揭示低维情形下 **梯度在高频区域几乎为零**。  
  - 证明 **正弦位置编码**（高频嵌入）能够 **激活高频激活区域**，从而缓解偏置。  
- **意义**：为 **NeRF、坐标 MLP** 等需要高频细节的应用提供理论依据，超越 **NTK** 与 **全局 Fourier** 的解释框架。  

---

### 5. 函数数据的神经网络  

#### Ⅷ Functional Neural Networks: Shift invariant models for functional data with applications to EEG classification  
- **核心贡献**：将 **函数数据分析（FDA）** 的平移不变性与 **光滑性保持** 融入 **神经网络**，提出 **Functional Neural Networks (FNNs)**。  
- **实现细节**：  
  - 基于 **多层感知机（MLP）** 与 **卷积神经网络（CNN）**，但输入形式为 **函数（连续时间/频率）** 而非离散向量。  
  - 设计 **shift‑invariant** 层，使模型对信号在时间轴上的平移不敏感。  
- **实验**：在 **EEG** 分类任务上，与 FDA 的基准模型（可能是 **functional linear discriminant**）相比，取得 **更高准确率**。  
- **科普解释**：相当于让模型“听到”脑电波的形状，而不在意它出现的具体时刻，从而更稳健地识别脑活动模式。  

---

### 6. 深度学习在工程物理建模  

#### Ⅸ Static, dynamic and stability analysis of multi-dimensional functional graded plate with variable thickness using deep neural network  
- **核心贡献**：将 **深度神经网络（DNN）** 与 **批量归一化（Batch Normalization）** 结合，用于 **多向功能梯度（FG）板** 的 **静态位移、固有频率、临界屈曲载荷** 预测。  
- **工作流**：  
  1. **理论建模**：依据 **Mori‑Tanaka** 微观模型，给出板材三维变量材料分布。  
  2. **有限元（MITC4）** 计算产生高保真数据集（解决剪切锁定）。  
  3. **DNN 训练**：输入 **几何、材料、边界条件等参数** → 输出 **非维化** 的结构响应。  
- **结果**：DNN 能在 **庞大参数空间** 中迅速给出近似解，显示出处理 **高维工程设计数据库** 的潜力。  

---

### 7. 语义高效通信 + 强化学习  

#### Ⅹ Semantic and Effective Communication for Remote Control Tasks with Dynamic Feature Compression  
- **核心贡献**：在 **远程控制**（例如工业机器人）场景下，将 **语义压缩** 与 **动态量化** 结合，以 **降低无线带宽需求** 同时保持控制性能。  
- **技术路线**：  
  - **VQ‑VAE**（向量量化变分自编码器）负责 **特征离散化**，生成不同粒度的压缩码。  
  - **Deep Reinforcement Learning (DRL)** 代理根据当前环境状态及历史消息，动态调整 **量化层级**（即压缩率）。  
  - 整体模型被视作 **Remote POMDP**：观察者→压缩→传输→执行者。  
- **实验**：在经典 **CartPole** 控制任务上，与传统固定压缩或无压缩方案相比，显著提升 **累计奖励** 与 **稳定性**。  
- **实际意义**：为 **5G/6G** 物联网场景下的 **语义通信** 提供可训练的端到端实现。  

---

### 8. 可再生能源时间序列预测  

#### Ⅺ Day‑Ahead PV Power Forecasting Based on MSTL‑TFT  
- **核心贡献**：结合 **M
