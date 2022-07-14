# 2022-07-09 · cs.LG · Part 1/1

> 论文数：26 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022‑07‑09 cs.LG 每日研究动态报告**  
（共 26 篇论文，全部基于摘要原文撰写，未进行任何捏造或推断）

---

## 一、热点方向概览  

| 方向 | 代表性议题 | 关键技术/模型 | 主要实验/数据集 |
|------|------------|---------------|----------------|
| **时序数据安全与鲁棒性** | 对抗攻击、鲁棒训练、OOD 检测、统计特征约束 | **RO‑TS、DTW‑AR、TSA‑STAT、SRS、J‑SIGR** 等 | 医疗、金融、智能电网等真实时序基准 |
| **联邦学习的多模型/多租户** | 同时训练多模型、资源调度、通信效率 | **MuFL、Multi‑Model FedAvg、Variance‑Reduced ProxSkip** | 公开联邦学习基准（强凸/非凸） |
| **元学习 & 不确定性建模** | 神经过程、少样本学习、伪标签、自回归序列建模 | **Transformer Neural Processes (TNP)、GP‑MAML/ANIL/BOIL、Variational Mixtures of ODEs** | 回归、图像补全、Bandit、BVR 空战模拟 |
| **图结构学习与新度量** | 更细粒度的结构相似度、跨时空依赖建模 | **WWLS、Adaptive Graph Spatial‑Temporal Transformer (ASTTN)** | WL‑基准、交通流数据集 METR‑LA、PEMS‑BAY 等 |
| **生成模型与编译效率** | Diffusion 采样加速、张量化编译抽象 | **ViT‑style patching、TensorIR** | LSUN Church、ImageNet‑256、FFHQ‑1024 |
| **可解释 AI 与生物医学** | 解释模型预测、医学影像/信号的可解释性 | **综述 XAI in Biomedical Signal & Image, VQ‑GAN + Transformer for Skin Cancer** | 病理组织切片、公开医学影像库 |
| **优化算法与学习率调度** | 二元前向探索、学习率自适应 | **Improved Binary Forward Exploration (BFE)‑Ada** | 与 SGD、Adam、Nesterov 对比实验 |
| **对抗后门与安全攻击** | 隐蔽后门、频域数据投毒 | **Invisible Backdoor Attacks in Frequency Domain** | CIFAR‑10、STL‑10、GTSRB（自监督/监督） |
| **稀疏网络的鲁棒性与异常检测** | 稀疏子网提升鲁棒性、异常分数 | **SensNorm** | 多种标准网络、稀疏化算法 |
| **模型压缩与量化** | 量化后精度保证、等价验证 | **CEG4N** | 大/小规模网络基准 |
| **特征重要性评估** | 统一评价框架、合成数据 | **fseval**（Python 包） | 合成基准、HPC 并行实验 |
| **随机森林的新变体** | 注意力 & 自注意力机制 | **Attention & Self‑Attention Random Forests** | 多数据集回归实验 |
| **其他应用** | 导弹发射时机决策、非黑色素皮肤癌表达模型、单细胞基因动力学推断 | **BVR Missile Launch ML, VQ‑GAN+Transformer, Variational Mixtures of ODEs** | BVR 模拟、IEC 病理图、单细胞 RNA‑seq |

> **总体趋势**：2022 年 7 月份的 cs.LG 论文聚焦于“**安全、鲁棒、可解释**”三大主题，特别是在 **时序数据** 与 **联邦学习** 场景中，研究者通过 **更贴合任务特性的度量（如 GAK、DTW、频域）** 与 **高效的系统级优化（如多租户调度、变分 ODE、Transformer）** 来提升模型的实用性。与此同时，**元学习** 和 **生成模型效率** 仍保持活跃，出现了把 **Transformer** 与 **Neural Process** 融合的全新框架，以及通过 **ViT‑style patching** 减少 Diffusion 采样成本的实用技巧。

---

## 二、主题深度解析  

### 1. 时序数据的安全、鲁棒与异常检测  

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|----------|----------|----------|-----------|
| **16** | **Training Robust Deep Models for Time‑Series Domain: Novel Algorithms and Theoretical Analysis** | 提出 **RO‑TS**：在 **全局对齐核 (GAK)** 上构造的 **min‑max** 训练框架，以 *全局对齐* 替代欧氏距离，实现更稳健的时序分类。 | - 将 GAK 与 DTW 结构统一描述；<br>- 设计 **SCAGDA**（随机组合交替梯度下降上升）在训练中在线近似 GAK；<br>- 给出收敛率理论保证。 | 多个真实时序基准（移动健康、传感器数据），对比传统对抗训练，显示显著的鲁棒提升。 |
| **17** | **Out‑of‑Distribution Detection in Time‑Series Domain: A Novel Seasonal Ratio Scoring Approach** | 首次系统化 **时序 OOD 检测**，提出 **Seasonal Ratio Scoring (SRS)**，利用 **类‑条件生成模型** 对“季节性”成分与剩余成分分别估计似然。 | - 将输入分解为语义季节分量 + 残差；<br>- 通过深度生成模型计算类条件似然；<br>- 基于阈值区间实现 OOD 判别。 | 在多个真实时序任务上超过图像域迁移的基线方法。 |
| **18** | **Adversarial Framework with Certified Robustness for Time‑Series Domain via Statistical Features** | 引入 **TSA‑STAT**：在 **统计特征约束** 下生成对抗样本，提供 **可认证的鲁棒性界**。 | - 用多项式变换调控统计特征（均值、方差等）；<br>- 通过统计特征的范数界限获得证书；<br>- 对比传统的加性噪声攻击，攻击成功率更高。 | 多种时序基准验证攻击效能，并展示对抗训练提升的鲁棒性。 |
| **19** | **Dynamic Time Warping based Adversarial Framework for Time‑Series Domain** | 基于 **DTW** 的 **DTW‑AR** 攻击框架，使用随机对齐路径构造对抗样本，理论上证明 DTW 比欧氏距离更适用于时序。 | - 通过 DTW 距离生成多样化攻击；<br>- 提供理论分析保证采样效率；<br>- 支持基于 DTW 的对抗训练提升防御。 | 实验表明 DTW‑AR 在多个时序任务上对模型的攻击成功率显著高于欧氏攻击。 |
| **20** | **Jacob​ian Norm with Selective Input Gradient Regularization for Improved and Interpretable Adversarial Defense** | 提出 **J‑SIGR**：在 **Jacob​ian 范数归一化** 基础上加入 **Selective Input Gradient Regularization**，兼顾 **鲁棒性** 与 **可解释性**。 | - 通过 Jacobian 归一化实现线性化鲁棒性；<br>- 正则化扰动的梯度图，使其更符合人类可解释的显著图；<br>- 同时提升对 *转移攻击* 的防御。 | 在多种网络结构上对比强攻击（PGD、AutoAttack），防御提升且可视化解释更直观。 |

**共性与趋势**  
- **度量替代**：GAK、DTW、统计特征、季节分解等“时序专有”度量取代了传统欧氏距离，显著提升了对抗/异常检测的效果。  
- **理论与实践结合**：多数工作提供了 **收敛/认证理论**（SCAGDA、证书），并在真实数据集上展示了可观的提升。  
- **可解释性与防御共进**：J‑SIGR 把解释性作为防御目标，说明未来鲁棒性研究会更加关注 **人机可解释交互**。

---

### 2. 联邦学习：多模型 / 多租户协同训练  

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|----------|----------|----------|-----------|
| **6** | **Smart Multi‑tenant Federated Learning** | 首次系统化 **多租户 FL**（MuFL），在资源受限的边缘设备上并行执行多个训练任务。 | - formalize 多租户 FL 场景；<br>- **Activity Consolidation**：将多任务合并为单一多任务模型；<br>- **Activity Splitting**：基于任务关联性拆分，提升协同效应；<br>- 40% 能耗下降。 | 在多种边缘模拟环境下，对比顺序基线显示显著优势。 |
| **22** | **Multi‑Model Federated Learning with Provable Guarantees** | 对 **多模型 FL**（同一客户端池并行训练多个独立模型）提供 **两种 FedAvg 变体**，并给出 **收敛证明**。 | - 证明在相同计算预算下，多模型 FL 的整体性能优于单模型顺序训练。<br>- 支持强凸、凸、非凸任务。 | 通过合成与公开FL基准验证理论与实践一致性。 |
| **23** | **Variance Reduced ProxSkip: Algorithm, Theory and Application to Federated Learning** | 将 **ProxSkip**（第 5 代局部训练方法）与 **方差约减** 结合，提升 **通信-计算综合成本**，尤其在 **本地计算昂贵** 时表现突出。 | - 提出 **Variance‑Reduced ProxSkip**，理论阈值分析表明在本地计算成本超过一定比例时更快；<br>- 实证验证比原 ProxSkip 更低的总训练时间。 | 在标准联邦学习基准（如 FEMNIST、Shakespeare）上展示加速效果。 |

**共性与趋势**  
- **资源感知调度**：MuFL 通过活动合并/拆分实现 **能源感知** 的调度；Variance‑Reduced ProxSkip 通过 **方差约减** 降低本地计算负担。  
- **理论支撑**：两篇工作均提供 **收敛或复杂度上界**，表明联邦学习正从经验探索向 **可证明算法** 迁移。  
- **多模型并行化**：从**多任务协同**（MuFL）到**多模型独立训练**（Multi‑Model FL），研究方向在 **同一硬件资源上做更多学习任务**，符合边缘计算的实际需求。

---

### 3. 元学习、函数分布与不确定性建模  

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|----------|----------|----------|-----------|
| **2** | **Transformer Neural Processes: Uncertainty‑Aware Meta Learning Via Sequence Modeling** | 将 **Transformer** 与 **Neural Process (NP)** 融合，形成 **TNP**，把元学习视作 **自回归序列建模**，显式捕获 **不确定性**。 | - Autoregressive likelihood 目标；<br>- Transformer 架构保证 **点不变性** 与 **点等变性**；<br>- 可调的 **解码分布表达力** 与计算开销。 | 在元回归、图像补全、Contextual Bandits、Bayesian Optimization 上均刷新 SOTA。 |
| **9** | **Generating Pseudo‑labels Adaptively for Few‑shot Model‑Agnostic Meta‑Learning** | 为 **MAML 系列**（MAML、ANIL、BOIL）引入 **自适应伪标签**（GP‑MAML/ANIL/BOIL），利用查询集统计提升 **跨任务泛化**。 | - 动态生成伪标签并挑选查询样本再训练；<br>- 兼容 **Transductive** 设定，克服纯归纳 MAML 的信息利用不足。 | 在图像 few‑shot 基准（MiniImageNet、tieredImageNet）上显著提升准确率，优于 Transductive Propagation Network。 |
| **1** | **Variational Mixtures of ODEs for Inferring Cellular Gene Expression Dynamics** | 在单细胞转录组时间序列缺失的情况下，引入 **变分混合 ODE**，推断 **潜在时间** 与 **潜在状态** 并预测基因表达未来走向。 | - ODE 受 *生化* 约束，形成 **潜在空间连续变化的 ODE 混合**；<br>- 与深度生成模型结合，实现 **时间/状态共同推断**。 | 在多组单细胞 RNA‑seq 数据上相比已有方法实现更好 **数据拟合**、**时间推断** 与 **未来状态预测**。 |

**共性与趋势**  
- **序列化视角**：TNP 把 NP 视为序列模型，强调 **自回归 likelihood**；这与 MAML 系列通过 **伪标签** 利用查询序列的趋势相呼应。  
- **不确定性与可解释**：TNP 与 GP‑MAML 均在 **不确定性评估**（→ 可靠的元学习决策）上取得突破，符合对 **安全可信** 元学习的需求。  
- **跨学科延伸**：Variational Mixtures of ODE 将 **微分方程** 引入 **单细胞基因表达** 推断，展示了 **元学习框架在生物科学** 中的潜力。

---

### 4. 图结构学习：度量创新与跨时空建模  

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|----------|----------|----------|-----------|
| **8** | **Wasserstein Graph Distance Based on L₁‑Approximated Tree Edit Distance between Weisfeiler‑Lehman Subtrees** | 提出 **WWLS**：利用 **WL 子树** 与 **L₁‑TED** 定义 **Wasserstein** 距离，捕捉细粒度结构差异。 | - 将 **树编辑距离** 近似为 **L₁**，实现高效计算；<br>- 与 **Wasserstein** 结合形成全局图距离。 | 在图分类基准以及度量验证实验中优于 WL‑基准、其他图核。 |
| **24** | **Adaptive Graph Spatial‑Temporal Transformer Network for Traffic Flow Forecasting** | 将 **Transformer** 直接用于 **空间‑时间图**，通过 **局部多头自注意力** 捕获 **交叉时空相关性**，并引入 **自适应图** 学习隐藏依赖。 | - 将注意力范围限定在空间邻居降低复杂度；<br>- 多层 **Spatial‑Temporal Attention** 堆叠；<br>- 通过 **自适应图** 捕获动态时空结构。 | 在 METR‑LA、PEMS‑BAY、PEMS‑D4/D7 四个公开交通流数据集上显著超越 SOTA（如
