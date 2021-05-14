# 2021-05-10 · cs.LG · Part 1/1

> 论文数：45 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑05‑10 cs.LG 当日研究动态报告  

**总览**  
本日 cs.LG（机器学习）板块收录 45 篇论文，涉及 **时序预测、张量分解、图神经网络、联邦学习、强化学习、贝叶斯优化、模型压缩、量化、稀疏、合成数据与隐私、算法公平/偏差、因果推断、鲁棒性与新的损失函数** 等多个热点方向。整体来看，**“把机器学习嵌入真实系统”**（如公共卫生、建筑、能源、海上结构、药物筛选）是最明显的趋势；同时 **“提升模型可部署性”**（通信压缩、量化、稀疏、硬件友好训练）和 **“加强算法公平、可解释与可靠性”**（偏差量化、误差解释、因果学习）也得到大量关注。

下面按主题对每篇论文进行归纳、比较与趋势点评，力求让非专业读者也能把握核心贡献与技术要点。

---

## 1️⃣ 疫情预测与公共健康数据  
| 编号 | 论文 | 核心贡献 | 方法要点 | 任务/实验 |
|------|------|----------|----------|-----------|
| **1** | *Meteorological and human mobility data on predicting COVID‑19 cases…* | 首次将 **气象变量** 与 **人流迁徙** 双重因素引入巴西首都的 COVID‑19 趋势预测。 | - 相关性分析确定显著变量<br>- 提出 **EEMD‑ARIMAX**：先用 **Ensemble Empirical Mode Decomposition**（EEMD）分解时间序列，再用 **ARIMAX** 融合外生变量<br>- 对异常预测使用基于信号处理的 **异常检测** | 在 27 个巴西首都上对比 ARIMAX，RMSE 改善 30.69%；整体预测误差下降 26.73%。 |
| **7** | *Transitioning from Real to Synthetic data: Quantifying the bias in model* | 系统评估 **合成数据** 在 **公平性** 上的偏差放大效应，提供直接的公平度量（DPD、EoD、EoP、DRP）。 | - 比较多种合成数据生成（包括差分隐私）<br>- 用 Tabular 数据集测量偏差变化<br>- 验证特征相关性低的生成方法能够显著降低偏差 | 在一个真实表格数据集上实现 DPD 降低 94%，EoD 降低 82%，EoP 降低 88%，DRP 提升 24%。 |
| **9** | *AutoDebias: Learning to Debias for Recommendation* | 为 **推荐系统** 提出 **元学习** 框架，使去偏参数可以从少量 **均匀采样数据** 中自动学习，兼容多种未知或混合偏差。 | - 将已有去偏方法抽象为 **通用风险差异** 公式<br>- 用 **双层优化**（元学习）在均匀数据上调优去偏系数<br>- 给出 **泛化上界** 证明 | 在两真实数据集 + 一个模拟数据集上显著提升推荐准确率，同时抑制了曝光偏差。 |
| **42** | *DEEMD: Drug Efficacy Estimation against SARS‑CoV‑2…* | 使用 **多实例学习（MIL）** 与 **深度特征提取** 从荧光显微镜图像中自动估计药物对 SARS‑CoV‑2 感染细胞的抑制效果。 | - 先用 CNN 抽取细胞形态特征，形成 **细胞形态谱**<br>- 用 **统计模型** 将形态相似度映射到药效估计<br>- 弱监督定位感染细胞，无像素级标注 | 成功识别已知抑制剂 Remdesivir、Aloxistatin，验证方法在 RxRx19a 数据集上的有效性。 |

**趋势评述**  
- **多源异构信息融合**（气象+人流、图像+统计模型）正成为疫情与药物筛选预测的常规手段。  
- **公平性与偏差量化** 已从传统模型评估扩展到合成数据生成环节，提示数据合成必须同步考虑伦理约束。  
- **元学习** 为处理“未知偏差”提供了自动化路径，未来可能在更多决策系统中普及。

---

## 2️⃣ 大规模张量分解与模型压缩  
| 编号 | 论文 | 核心贡献 | 方法要点 | 实验 |
|------|------|----------|----------|------|
| **2** | *A Coupled Random Projection Approach to Large‑Scale CPD* | 将 **随机投影（RAP）** 推广为 **耦合随机投影（CoRAP）**，产生一组相互耦合的子张量，整体上进行 **耦合 CP 分解（C‑CPD）**。 | - 多个随机投影共同作用，保持原张量的全局结构<br>- 通过 C‑CPD 联合分解，提升分解精度 | 与单一 RAP 对比，在合成及真实大规模张量上误差显著降低。 |
| **12** | *Exploiting Elasticity in Tensor Ranks for Compressing Neural Networks* | 通过 **核范数（Nuclear‑norm）** 最小化在训练期间 **动态搜索张量秩**，实现 CNN 核的 **弹性压缩**。 | - 引入 **NRMF**（Nuclear‑norm Rank Minimization Factorization）<br>- 发现跨层秩之间的相关性，形成统一的压缩策略 | 在多种网络上对比 VBMF，模型体积更小且精度下降更温和。 |
| **15** | *In‑Hindsight Range Estimation for Quantized Training* | 提出 **后视（in‑hindsight）量化范围估计**，利用前一步迭代统计信息直接为当前迭代提供固定量化区间，实现 **静态、无动态量化开销** 的梯度量化。 | - 只需记录激活统计，无需额外硬件<br>- 与现有动态范围估计相比，显著降低内存/通信开销 | 在 MobileNetV2、ImageNet 等上证明了与动态方法相当的精度。 |
| **20** | *A Bregman Learning Framework for Sparse Neural Networks* | 基于 **随机 Bregman 迭代（镜像下降）** 构建 **稀疏训练** 框架，提出 **LinBreg、AdaBreg** 两种加速算法，实现 **自增长稀疏**（从极少参数开始逐步添加重要权重）。 | - 通过 **逆尺度空间** 机制在训练初期只保留关键参数<br>- 提供稀疏参数初始化与收敛理论 | 只使用 3.4% 参数即可在 CIFAR‑10 上达到 90.2% 精度。 |
| **28** | *Accelerating Large Scale Real‑Time GNN Inference using Channel Pruning* | 首次针对 **实时 GNN 推理** 采用 **通道剪枝（Channel Pruning）**，通过 **LASSO 回归** 选出对输出影响最小的特征维度。 | - 两种推理场景（全局推理、批量推理）分别设计剪枝策略<br>- 通过缓存已访问节点特征进一步压缩计算 | 在 5 个图数据集和实际垃圾邮件检测系统上，GPU 上 3.27× 加速，CPU 上 6.67× 加速，精度损失 ≤0.003。 |

**趋势评述**  
- **耦合投影 + 统一分解** 为大规模张量分解提供了更高精度的可伸缩方案。  
- **弹性张量秩** 与 **后视范围估计** 体现了 **“在训练中自适应压缩”** 的新思路，既降低了硬件需求，又保持模型表现。  
- **稀疏化 Bregman 方法** 与 **通道剪枝** 代表了从优化理论到系统实现的完整闭环，预示未来模型压缩将更加 “训练即压缩”。  

---

## 3️⃣ 图神经网络（GNN）与图学习  
| 编号 | 论文 | 核心贡献 | 方法要点 | 实验 |
|------|------|----------|----------|------|
| **11** | *Robust Graph Learning Under Wasserstein Uncertainty* | 用 **Wasserstein 分布鲁棒优化（WDRO）** 处理观测数据的不确定性，提出两种 **图学习模型**（高斯假设 vs 无假设），并给出 **SDP** 与 **专用求解器**。 | - 将不确定性集合定义在观测分布的 Wasserstein 球上<br>- 两种求解路径：内点法 vs 两阶段时间节约算法 | 在合成与真实数据上均能学习到更稳健的图结构。 |
| **26** | *Graph Feature Gating Networks* | 引入 **特征维度门控**（Feature Gating） 让不同特征维度在信息聚合时拥有不同贡献度，提出 **GFGN** 框架及三种图滤波器。 | - 基于 **图信号去噪** 视角构造门控机制<br>- 支持异构特征贡献的可学习权重 | 在多个真实图数据集上提升表示学习的鲁棒性与准确度。 |
| **28** | 见上表（通道剪枝） | 同时是 GNN 推理加速的代表。 |
| **32** | *Optimization of Graph Neural Networks: Implicit Acceleration by Skip Connections and More Depth* | 从 **优化视角** 证明 **skip connection、网络深度、标签分布** 能隐式加速 GNN 的梯度下降过程。 | - 线性化 GNN，证明全局收敛线性率<br>- 通过理论分析解释 skip‑connection 与深层 GNN 的优势 | 实验验证理论对非线性 GNN 的预测效果，示例包括 Cora、Pubmed 等。 |

**趋势评述**  
- **鲁棒图学习** 与 **特征门控** 表明 GNN 正在从“纯结构学习”转向 **考虑数据噪声、特征不均衡** 的更现实场景。  
- **优化理论**（线性化分析、skip‑connection 加速）为 **深层 GNN 设计** 提供了数学依据，解释了近年深层 GNN（如 ResGCN）性能提升的根本原因。  

---

## 4️⃣ 时间序列、拓扑学习与高维分布建模  
| 编号 | 论文 | 核心贡献 | 方法要点 | 实验 |
|------|------|----------|----------|------|
| **3** | *Z‑GCNETs: Time Zigzags at Graph Convolutional Networks for Time Series Forecasting* | 把 **Zigzag 持续同调（Zigzag Persistence）**——一种 **时序拓扑特征**——引入 GCN，形成 **Z‑GCNETs**，在交通流和区块链价格预测上显著超越 13 种 SOTA。 | - 先计算 **Zigzag 持久同调图像（Zigzag Persistence Image）**<br>- 将其作为额外时序拓扑层嵌入 GCN | 在四个时间序列数据集上误差降低 10%~30%。 |
| **13** | *De‑homogenization using Convolutional Neural Networks* | 使用 **CNN** 直接学习 **从粗网格层合参数到细网格拓扑结构的映射**，避开传统最小二乘求解，提升结构拓扑优化的速度与通用性。 | - 两步自定义 loss：1) 周期性约束 2) 局部层压方向匹配<br>- 训练不依赖任何原始结构优化过程 | 在多种载荷/边界条件下，解质量在 7–25% 内，且训练后预测仅需秒级时间。 |
| **30** | *Learning High‑Dimensional Distributions with Latent Neural Fokker‑Planck Kernels* | 将 **Fokker‑Planck 方程** 投射到 **低维潜空间**，用 **神经网络参数化的扩散核** 生成高维分布，兼具 **GAN 灵活性** 与 **概率动力学可解释性**。 | - 通过 **latent‑distribution morphing** 与 **FP‑kernel** 组合<br>- 可与任何 GAN “plug‑
