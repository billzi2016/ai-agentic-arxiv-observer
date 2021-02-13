# 2021-02-08 · cs.LG · Part 1/1

> 论文数：47 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑02‑08 cs.LG 当日研究动态报告  

> **报告撰写原则**  
> 1. 仅依据摘要内容进行阐述，严禁捏造或推断未出现的信息。  
> 2. 专有名词、模型、数据集、方法名称全部保留原英文形式。  
> 3. 结构分层、信息密度高，力求让非专业读者也能抓住核心贡献。  

---

## 一、热点方向概览  

| 方向 | 涉及篇数 | 关键关键词 |
|---|---|---|
| **通信与信号处理** | 3 | DRN decoder、稀疏信号恢复、Decentralized PCA、通信‑高效 k‑means |
| **联邦学习 & 分布式优化** | 5 | 双动量、Adaptive Quantization、VS‑Quant、DeEPCA、RTSCV（未知未知） |
| **表示学习、元学习 & 自监督** | 9 | disentanglement、Meta Discovery、ConservNet、Contrastive Embeddings、Talos、Mask‑GVAE、Density‑Matrix + Random Features、ACE、Multi‑objective Pareto学习 |
| **强化学习 & 决策理论** | 7 | 虚拟曲率（ViOlin）、Grid‑to‑Graph、Implicit Attention、Adversarially Guided Actor‑Critic、RL‑Scope、Centralized vs Decentralized Critics、Markov‑Game Optimistic GDA |
| **图神经网络 & 大图学习** | 4 | HAG‑Net、Graph Traversal via Tensor Functionals、Mask‑GVAE、CS‑GAN |
| **隐私保护 & 对抗安全** | 5 | 对比学习隐私风险 (Talos)、基于不确定性的对抗攻击、Patch 证书 (BagCert)、截断重尾噪声的 SGD、梯度驱动离散采样 (Oops I Took A Gradient) |
| **理论分析 & 学习曲线** | 4 | Ising ℓ₁‑LinR、学习曲线理论、近似随机顺序 k‑median、非线性 Bandit/ RL 的虚拟曲率 |
| **跨学科应用** | 5 | 人群运动因果估计、fNIRS 步态分类、苹果病诊断 (CMAB)、EEG‑GAN 增强、Shader 程序轨迹学习 |

总体来看，**“高效分布式学习”“表示学习的可解释性与自监督”“强化学习的可推广性”** 仍是本日最活跃的研究聚焦点；与此同时，**隐私安全与对抗鲁棒性** 也出现了多篇交叉方法，显示出安全需求在机器学习全链路中的渗透。

---

## 二、代表性工作细分

### 1. 通信与信号处理新范式  
| 编号 | 论文 | 核心贡献 | 方法要点 | 适用场景 |
|---|---|---|---|---|
| **[1]** | *Doubly Residual Neural Decoder* | 通过“双残差”结构在保持模型小、计算低的前提下显著提升信道译码性能。 | **残差输入** + **残差学习** 双向引入，使信息流在网络中多次回环，提升表现且不增加参数量。 | 各类线性/非线性信道码（如 LDPC、Polar）在硬件受限的通信终端。 |
| **[3]** | *Reconstruction of Sparse Signals under Gaussian Noise and Saturation* | 引入基于**负对数似然**的饱和测量一致性数据保真函数，能够在高斯噪声下处理饱和压缩感知。 | 证明该保真函数**凸**且满足 **Restricted Strong Convexity**，并给出误差上界。 | 受动态范围限制的传感器（如光学、雷达）在压缩感知中的信号恢复。 |
| **[8]** | *DeEPCA: Decentralized Exact PCA with Linear Convergence Rate* | 第一次实现 **通信轮数独立于目标精度** 的去中心化 PCA，且通信复杂度最优。 | 采用 **子空间跟踪** 与 **幂迭代** 的组合，使每轮通信只需一次子空间投影。 | 大规模传感网络、边缘计算节点的协同特征提取。 |
| **[27]** | *Communication-efficient k-Means for Edge-based Machine Learning* | 将 **降维（DR）→基数约简（CR）→量化（QT）** 三步协同，理论上实现 **近线性时间 + 常数/对数通信** 的近似 k‑means。 | 阐明 **DR 与 CR 先后顺序** 对复杂度的影响，量化层进一步压缩传输带宽。 | 边缘设备（IoT、移动端）在聚类前置处理的资源受限场景。 |
| **[24]** | *Mask‑GVAE: Blind Denoising Graphs via Partition* | 通过 **图拉普拉斯低阶特征** 的稳健性和 **变分自编码器** 对大规模离散图进行盲去噪。 | 把图分解为 **稳定子簇**，在每个子簇上进行概率平滑后解码，显著提升 **PSNR / WL** 相似度。 | 社交网络、共著网络等噪声图结构的质量提升。 |

> **共性**：均强调 **在受限资源（计算、通信、传感器动态范围）下** 通过 **结构化算法** 或 **新颖的损失/投影** 达到 **性能‑复杂度平衡**。  
> **差异**：[1] 侧重 **深度残差网络**；[3] 侧重 **统计一致性与凸优化**；[8]/[27] 关注 **去中心化/边缘协同**；[24] 引入 **生成模型** 对 **图结构** 进行去噪。

---

### 2. 联邦学习 & 分布式优化的动量、量化与未知未知  
| 编号 | 论文 | 核心贡献 | 方法要点 | 关键实验 |
|---|---|---|---|---|
| **[2]** | *Coordinating Momenta for Cross‑silo Federated Learning* | 引入 **双动量缓冲**（服务器动量 + 本地动量）并通过 **动量融合** 抑制非 i.i.d. 导致的 client drift。 | 理论首次给出 **服务器+本地动量 SGD** 的收敛分析。 | 在多种深度 FL 基准上优于 FedAvg 与传统动量 SGD。 |
| **[41]** | *Adaptive Quantization of Model Updates for Communication‑Efficient Federated Learning* | 提出 **AdaQuantFL**：训练过程自适应调节量化层级，兼顾通信效率与误差收敛。 | 量化位数随迭代动态变化，避免固定量化带来的高方差。 | 实验显示在相同精度下通信位数大幅下降。 |
| **[42]** | *VS‑Quant: Per‑vector Scaled Quantization for Accurate Low‑Precision Neural Network Inference* | 将 **尺度因子** 细化至 **每小向量 (≈16‑64 元素)**，在保持低位宽的同时大幅提升推理精度。 | 两级量化校准实现硬件友好 **int‑scale**，并在 **ResNet‑50 / BERT** 上验证。 | 4‑bit 权重/激活实现 37% 区域、24% 能耗削减；精度基本不降。 |
| **[46]** | *Last‑iterate Convergence of Decentralized Optimistic Gradient Descent/Ascent in Infinite‑horizon Competitive Markov Games* | 首个在 **竞争 Markov 博弈** 中提供 **去中心化**、**最后迭代收敛** 的 **Optimistic GDA** 算法。 | 每状态独立运行 Optimistic GDA，critic 通过缓慢学习价值函数。 | 同时满足 **理性、收敛、无信息假设、对称** 四大属性。 |
| **[16]** | *Model Rectification via Unknown Unknowns Extraction from Deployment Samples* | 通过 **RTSCV** 框架在部署阶段 **抽取未知未知 (u.u.s)**，并用交叉验证在 **无主动查询** 情况下纠正模型盲区。 | 采用 **随机测试抽样 + 交叉验证** 扩充训练集，理论上保证性能提升。 | 在 7 个表格/视觉基准上最大提升 41%。 |

> **共性**：聚焦 **训练/推理阶段的资源瓶颈**（通信、算力、未知分布），通过 **动量协同、动态量化、局部优化** 或 **部署后纠正** 提升系统鲁棒性。  
> **亮点**：[2] 首次对 **服务器与本地动量** 进行统一分析；[41] 与 [42] 分别在 **训练** 与 **推理** 两端实现自适应量化；[46] 将 **去中心化** 与 **博弈收敛** 结合；[16] 将 **未知未知** 视作可通过 **交叉验证** 自动发现的结构性缺陷。

---

### 3. 表示学习、元学习与自监督的多元突破  
| 编号 | 论文 | 关键创新 | 实验验证 |
|---|---|---|---|
| **[5]** | *DEFT: Distilling Entangled Factors by Preventing Information Diffusion* | 通过 **信息冻结点 (IFP)** 与 **多阶段训练**（多组编码器、分段 disentanglement 压力），抑制信息在潜在空间的 **扩散**，实现高质量解耦。 | 在 dSprite、SmallNORB 上取得 **低方差、高水平** 解耦分数，尤其在相关因素上胜过 TC‑based 方法。 |
| **[9]** | *Meta Discovery: Learning to Discover Novel Classes given Very Limited Data* | 揭示 **NCD** 与 **元学习** 共享 **高层语义特征** 假设，提出 **元学习‑NCD 框架**，显著降低未标记数据需求。 | 在多种 NCD 基准上只用极少数据即可实现聚类，证明“采样而非标注” 更符合实际采集流程。 |
| **[10]** | *Discovering conservation laws from trajectories via machine learning* | **ConservNet**：使用 **噪声‑方差损失** 学习 **组内不变量**，从多维轨迹自动发现守恒量。 | 成功恢复模拟系统和真实双摆实验的守恒量，抗噪声能力优于基线。 |
| **[15]** | *Quantifying and Mitigating Privacy Risks of Contrastive Learning* | 首次系统评估 **对比学习** 的 **成员推断** 与 **属性推断** 隐私风险，提出 **Talos**（对抗训练）抑制属性泄露。 | 在图像数据集上，Talos 在保持模型效用的同时显著降低属性推断成功率。 |
| **[20]** | *MetaTune: Meta‑Learning Based Cost Model for Fast and Efficient Auto‑tuning* | 将 **卷积核代码** 编码为相似图结构，使用 **GNN 元学习** 在极少数据上训练 **成本模型**，实现快速超参数预测。 | 四个 CNN 模型平均 **8‑13%** 推理加速，跨平台转移学习提升 10%。 |
| **[21]** | *Contrastive Embeddings for Neural Architectures* | 对 **Neural Architecture Search**（NAS）空间使用 **对比学习** 产生 **与参数化无关的架构嵌入**，实现跨搜索空间迁移学习。 | 嵌入驱动的黑箱优化在多个 NAS 任务中达到 **SOTA**，首次展示 **搜索空间间的迁移**。 |
| **[34]** | *Learning with Density Matrices and Random Features* | 将 **密度矩阵** 与 **随机傅里叶特征** 结合，构建可微分的 **概率分布逼近**、**分类/回归** 模型。 | 在标准基准上展示与深度模型竞争的性能，且可无梯度训练。 |
| **[38]** | *Arbitrary Conditional Distributions with Energy* | **ACE** 用 **高表达能量函数** 同时学习 **所有子集的条件密度**，仅需学习 **一维条件** 即可恢复高维分布。 | 在条件生成与缺失值填补任务上实现 **SOTA**。 |
| **[44]** | *Multi‑Objective Learning to Predict Pareto Fronts Using Hypervolume Maximization* | 引入 **基于超体积梯度的多目标损失**，在 **单样本层面** 学习逼近 **Pareto 前沿**，无需预先设定权衡向量。 | 三个多
