# 2023-06-08 · cs.LG · Part 1/1

> 论文数：73 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑06‑08 cs.LG 每日研究动态报告  
（共 73 篇论文，全文基于摘要原文撰写，未做任何捏造或推断）

---

## Ⅰ. 生成模型与扩散模型的快速进展  

| 方向 | 代表性论文 | 主要贡献与技术亮点 | 任务/实验 | 备注 |
|------|-----------|-------------------|-----------|------|
| **Diffusion 视角的理论解释与采样改进** | 2. *Interpreting and Improving Diffusion Models from an Optimization Perspective* | 将去噪扩散模型视为对欧氏距离函数的近似梯度下降；提供 DDIM 采样的收敛分析；基于该分析设计 **梯度估计采样器**，在 5–10 次函数评估内实现 CIFAR‑10、CelebA 的最先进 FID。 | 生成高质量图像 | 将去噪看作投影，理论与实践双管齐下。 |
| **大规模 OD 网络生成** | 4. *Complexity‑aware Large Scale Origin‑Destination Network Generation via Diffusion Model* | 为城市 OD 矩阵设计 **图去噪扩散模型**，学习节点‑边的条件联合分布；采用 **两阶段级联**（拓扑 + 边权），并配合 **节点属性增强 + Graph Transformer**。在 3 城市数据上实现网络统计与真实 OD 矩阵高度吻合，显著优于基线。 | 城市交通流量模拟 | 首个关注全网络结构的 OD 生成方法。 |
| **离线强化学习中的时序条件扩散** | 5. *Instructed Diffuser with Temporal Condition Guidance for Offline RL* | 将 **时间条件**（历史、即时、未来）抽取为三类非重叠的条件分支；提出 **Temporally‑Composable Diffuser (TCD)**，以这些条件显式引导扩散生成；在多个离线 RL 基准上匹配或超越 SOTA。 | 离线 RL 决策序列生成 | 解决了扩散模型在序列任务中缺乏时间信息的问题。 |
| **时间序列预测的非自回归扩散** | 27. *Non‑autoregressive Conditional Diffusion Models for Time Series Prediction* | **TimeDiff**：两大条件机制——**Future Mixup**（教师强迫式使用部分真实未来） 与 **Autoregressive Initialization**（用短期趋势初始化）。在 9 个真实数据集上超越现有扩散、Transformer 与 FiLM 基线。 | 多步时间序列预测 | 将强大的生成建模能力搬到预测场景。 |
| **扩散模型在 RL 中的控制** | 41. *Decision S4: Efficient Sequence‑Based RL via State Spaces Layers* | 将 **S4**（基于状态空间层的长依赖建模）替代 Transformer 作为 Decision Transformer 的 backbone，提供 **离线轨迹训练** 与 **递归 on‑policy 训练** 两套流程；在多项 RL 基准上显著降低延迟、参数量和训练时间。 | 离线/在线 RL 轨迹建模 | 证明了 S4 在序列决策中的优越性。 |
| **扩散在图结构生成的创新** | 20. *CoCo: A Coupled Contrastive Framework for Unsupervised Domain Adaptive Graph Classification* | 在 **图卷积网络 (GCN)** 与 **层次图核网络** 两条视角上进行 **耦合对比学习**，实现跨域图分类；对齐跨域语义相同的图对，降低域差距。 | 图分类跨域 | 对比学习与多视图结合的典范。 |
| **基于扩散的跨域软传感** | 11. *A Deep Probabilistic Flow‑Based Framework for Unsupervised Cross‑Domain Soft Sensing* | 引入 **Deep Variational Potential Flow (DVPF)**，在 RNN 提取特征后使用 **潜在流 (Potential Flow)** 完成精确后验推断，实现跨域软传感的无监督学习。 | 工业多相流软传感 | 将流模型与时序特征相结合。 |

**趋势**  
1. **理论驱动的采样改进**——从投影/梯度视角解释 DDIM，直接催生更高效的采样器。  
2. **条件化扩散**成为主流：时间条件、跨域条件、图结构条件等，使扩散能够处理序列、图、空间‑时间多维任务。  
3. **模型结构替代**：S4、Graph Transformer、Hybrid‑Diffusion 在效率/长依赖方面均表现优异，展示了对传统 Transformer 的挑战。  

---

## Ⅱ. 联邦学习、隐私与分布式优化  

| 论文 | 关键问题 | 方法/框架 | 实验/评估 | 亮点 |
|------|----------|----------|-----------|------|
| 3. *A Systematic Literature Review on Client Selection in Federated Learning* | 客户端选择导致的异构、资源、通信与公平问题 | 系统性回顾 47 篇工作，归纳挑战、方案、评价指标（主要是 **测试准确率 vs 通信轮次**） | 综述 | 为后续研究提供完整定位图。 |
| 42. *FLEdge: Benchmarking Federated Machine Learning Applications in Edge Computing Systems* | 边缘设备异构与通信瓶颈 | 创建 **FLEdge** 基准，模拟 14K–80M 参数模型在嵌入式硬件上的计算/通信；发现内存是主要瓶颈，边缘训练时间比数据中心慢 4×。 | 边缘 FL 基准 | 为硬件‑FL 交叉评估提供工具。 |
| 50. *Federated Linear Contextual Bandits with User‑level Differential Privacy* | 联邦线性上下文 Bandit 在 **用户级 DP** 下的回报‑隐私折衷 | 统一框架涵盖 **中心 DP (CDP)** 与 **本地 DP (LDP)**；提出 **ROBIN** 算法，实现几乎最优的 $M$（客户端数）与 $\varepsilon$（隐私预算）之间的 regret‑privacy 关系。 | 理论上下界 | 首个在联邦 Bandit 场景给出 DP‑regret 近似最优界。 |
| 54. *Federated Learning under Covariate Shifts with Generalization Guarantees* | 客户端间/内部 **协变量偏移** | 提出 **FTW‑ERM**（加权经验风险最小化）与通信高效变体 **FITW‑ERM**；基于 **密度比匹配** 进行加权，理论证明比普通 ERM 更小的泛化误差。 | 合成和真实非 i.i.d. 环境 | 为分布漂移下的 FL 提供可解释的提升手段。 |
| 68. *PeFLL: Personalized Federated Learning by Learning to Learn* | 个性化 FL 的 **泛化、计算、通信** 三难 | 使用 **学习‑to‑learn**：**Embedding 网络**把客户端映射到潜在描述符，**Hypernetwork** 根据描述符输出完全个性化模型；无需客户端额外微调，支持未来新用户快速部署。 | 多任务 FL 基准 | 兼顾精度、效率和理论可推广性。 |
| 70. *Decentralized Randomly Distributed Multi‑agent Multi‑armed Bandit with Heterogeneous Rewards* | 多智能体 MAB 在 **随机图** 联网下的协同 regret | 采用 **随机图生成 + 共识 + 加权 UCB** 的框架，摆脱双随机假设；给出 **log‑T** 与 **√T log T** 级别的高概率 regret 上界。 | 合成与真实分布实验 | 将去中心化网络不确定性正式纳入 regret 分析。 |
| 55. *A Crystal‑Specific Pre‑Training Framework for Crystal Material Property Prediction* | 晶体属性预测的 **标签稀缺 & 周期不变性** | **Mutex mask** + **周期不变多图模块** 进行自监督预训练，提升 8 项任务的预测性能。 | 材料科学基准 | 体现了自监督在高维科学数据上的潜力。 |

**趋势**  
- **系统化评估**：从 SLR（3）到专用基准（42、57），研究者正构建可重复、可对比的评测平台。  
- **隐私与公平并重**：DP‑Bandit（50）与用户级 DP、协变量加权（54）体现了对 **差分隐私** 与 **分布漂移** 同时考量的需求。  
- **个性化与元学习**：PeFLL（68）展示了通过 **元‑学习** 直接生成个性化模型的可能，减少客户端负担。  

---

## Ⅲ. 鲁棒性、校准与对抗性  

| 论文 | 关注点 | 方法 | 实验/结果 | 备注 |
|------|--------|------|-----------|------|
| 15. *LayerAct: Advanced Activation Mechanism for Robust Inference of CNNs* | 激活函数的噪声鲁棒性 | 基于 **Layer Normalization** 的 **LayerAct**，在理论上降低输入位移的上界；在 3 套噪声/干净图像分类基准上超越传统激活。 | 实验显示对噪声更稳健 | 解决了 LN 在 CNN 中导致“同质化”缺点。 |
| 17. *Robust Learning with Progressive Data Expansion Against Spurious Correlation* | 防止模型学习 **伪特征** | **PDE**：从 **组平衡子集** 开始，逐步扩展数据，以引导模型学习核心特征；在合成与真实基准上提升最差组准确率 2.8% 并加速 10 倍。 | 对 ResNet/Transformer 均有效 | 提供了理论驱动的 **分组平衡 → 逐步扩展** 训练流程。 |
| 19. *Conservative Prediction via Data‑Driven Confidence Minimization* | 保守预测（OOD 检测/选择性分类） | 通过在 **不确定数据集** 上最小化置信度；提供 **DCM** 框架，无需对已知样本进行过滤。 在 4 个选择性分类任务、12 对 OOD 对比中显著降低 FPR。 | 与 Outlier Exposure 对比大幅提升 | 给出 **辅助数据** 选取的理论指导。 |
| 21. *Beyond Probability Partitions: Calibrating Neural Networks with Semantic Aware Grouping* | 校准误差的 **分区定义** | 引入 **Partitioned Calibration Error (PCE)**，用 **语义感知分组**（基于特征+logits）对数据进行划分，并为每个子集学习单独校准函数。 | 在多数据集、多网络上实现显著 F1/误差提升 | 说明 **分区粒度** 与校准质量的直接关系。 |
| 24. *Generalizable Lightweight Proxy for Robust NAS against Diverse Perturbations* | NAS 在 **多种扰动** 下的稳健性 | 通过 **零成本代理** 衡量 **特征、参数、梯度** 在干净/扰动图像的 **一致性**，快速搜索鲁棒结构。 | 在多数据集/搜索空间上显著领先现有零‑shot 与对抗 NAS | 将鲁棒性指标内嵌到搜索阶段。 |
| 56. *RDumb: A simple approach that questions our progress in continual test‑time adaptation* | TTA 在 **持续扰动** 环境的崩塌 | 建立 **Continually Changing Corruptions (CCC)** 基准；发现几乎所有 SOTA TTA 方法在长时间后劣于不适配模型；提出 **RDumb**（周期性恢复到预训练权重）表现更好或相当。 | 系统评估 7+ 方法 | 警示了 **“永续适配”** 的根本挑战。 |
| 66. *Enhancing Noise‑Robust Losses for Large‑Scale Noisy Data Learning* | 大规模噪声标签下的 **loss 设计** | 引入 **logit bias**（在正确类 Logit 加 $\epsilon$）缓解噪声鲁棒 loss 在初始化阶段梯度消失的问题；可直接推导最优 $\epsilon$ 与类别数的关系，无需数据调参。 | 在 WebVision（1000 类）等上取得 SOTA | 为噪声鲁棒 loss 提供 **可解释的超参数选择**。 |
| 67. *Robust Explainer Recommendation for Time Series Classification* | 多种 **时间序列解释器** 的质量评估 | **AMEE** 框架：对解释器输出进行 **数据扰动**，测量分类准确率下降，以此量化解释信息量；在合成、真实 & 专家标注数据上推荐最可靠解释器。 | 首个统一评估时间序列解释器的基准 | 解决了解释器“谁更好”缺乏客观度量的问题。 |

**趋势**  
- **从单一指标到多维度评估**（如 PCE、DCM、AMEE）体现了对 **鲁棒性/校准/解释性** 更细致的量化需求。  
- **数据驱动的训练策略**（PDE、LayerAct、RDumb）展示了 **渐进、分组或重置** 等简单手段在防止模型“过拟合噪声/伪特征”方面的强大效用。  

---

## Ⅳ. 自监督、表征学习与元学习  

| 论文 | 主题 | 创新点 | 实验 |
|------|------|--------|------|
| 7. *In‑Context Learning through the Bayesian Prism* | 大语言模型的 **In‑Context Learning (ICL)** | 将 **层次化元学习** 任务映射到 **贝叶斯预测** 框架；通过 **层次化 meta‑ICL** 证明高容量 Transformer 能逼近贝叶斯预测；分析 **超出贝叶斯** 的学习行为。 | 多类线性/非线性函数族实验 |
| 8. *Understanding Masked Autoencoders via Hierarchical Latent Variable Models* | **MAE** 理论解释 | 将 MAE 视为 **层次潜变量模型** 的最大似然估计；证明 **遮掩比例 & patch 大小** 决定恢复的潜在层级，阐明大/
