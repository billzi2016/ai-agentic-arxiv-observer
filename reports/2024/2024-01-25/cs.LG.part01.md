# 2024-01-25 · cs.LG · Part 1/1

> 论文数：48 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑01‑25 cs.LG 每日研究动态报告**  
（共 48 篇论文，以下内容全部基于摘要，未作任何捏造）

---

## 一、热点方向概览  

| 方向 | 代表性论文数量 | 关键技术/概念 | 主要应用场景 |
|------|----------------|--------------|--------------|
| **图神经网络 / 图结构学习** | 7（[1],[5],[9],[24],[34],[45]） | Edge‑conditional更新、谱聚类、Meta‑Transformer、图分解、流形‑GCN、递归核分析 | 传感器异常检测、离散分布聚类、长期时序预测、结构分布迁移检测、流形特征学习、Reservoir Computing |
| **大模型（LLM）效能与系统** | 6（[6],[12],[21],[32],[33],[25]） | 低开销 MoE、投机检索、FP6 量化、Serverless 推理、专家缓存、空间‑时间 Tokenizer | LLM 训练加速、检索‑增强生成、低比特推理、云‑边协同、个人机器上 MoE 推理、空间‑时间预测 |
| **多模态 / 联邦学习** | 4（[2],[13],[28],[24]） | 跨模态原型、特征漂移防护、动态权重聚类+蒸馏、结构分布迁移 | 自动驾驶、隐私保护协同、通信压缩、图异常检测 |
| **时间序列预测 / 基础模型** | 4（[4],[9],[25],[38]） | Transformer、Meta‑Transformer、STG‑LLM Tokenizer、Regret‑Calibration 框架 | 经济/疫情预测、长期多变量预测、空间‑时间预测评价 |
| **强化学习（RL）新范式** | 4（[8],[29],[46],[23]） | RL‑HMM、自动子任务组成、LLM‑引导的嵌入 RL、连续任务记忆库 | 抑郁症决策建模、稀疏奖励环境、持续学习、嵌入式机器人 |
| **可解释/公平/稳健机器学习** | 5（[10],[14],[15],[31],[43]） | 解释性特征重要性、稀疏通用攻击、Lipschitz SDP 扩展、类属性先验、解释公平性分析 | 交通模式选择、对抗鲁棒性、模型安全性、偏差校正、后置解释公平 |
| **符号回归 / 可解释科学模型** | 3（[3],[47],[17]） | 分层符号回归、可剪枝符号网络、Sinkhorn 梯度流 | 化学极性预测、可解释方程发现、概率分布迁移 |
| **物理‑驱动/科学机器学习** | 4（[18],[27],[41],[44]） | 操作矩阵加速 PINN、极值理论滑坡模型、质量守恒感知器、Cox 过程 BO | 分数阶微分、灾害风险、流域水文、稀疏点过程优化 |
| **其他** | 7（[5],[11],[16],[20],[22],[30],[37]） | 统计聚类、跨域 Few‑Shot、特征筛选+级联 ANN、低位宽累加、等变流形 ODE、文法进化、深度可分离卷积特征聚类 | 统计学习、跨域小样本、风速预测、硬件加速、几何深度模型、乳腺癌诊断、CNN 可解释性 |

> **总体趋势**：  
> 1. **图结构与时序的融合** 正在成为提升异常检测与长预测的核心手段；  
> 2. **大模型的系统层优化**（低比特量化、专家缓存、投机检索）正快速从学术走向工业落地；  
> 3. **多模态联邦学习** 趋向于通过原型、蒸馏等方式填补缺失模态带来的信息鸿沟；  
> 4. **可解释/公平/稳健** 仍是机器学习向真实产业落地的必然瓶颈，相关方法（图解释、稀疏攻击、Lipschitz 约束）出现显著增长；  
> 5. **强化学习与因果/结构学习的结合**（RL‑HMM、CaRiNG）在医学、经济等决策任务中展露潜力。

---

## 二、代表性工作细分  

### 1. 图神经网络与图结构学习  
| 编号 | 论文题目 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|----------|----------|----------|-----------|
| **[1]** | *Edge Conditional Node Update Graph Neural Network for Multi-variate Time Series Anomaly Detection* | 引入 **Edge Conditional Node‑update** 模块，使源节点表示随边属性动态变换，从而克服传统 GNN 对所有目标节点使用统一源表示的局限 | 边条件模块 + 动态变换；在 **SWaT、WADI、PSM** 三个工业控制系统数据集上分别提升 **5.4% / 12.4% / 6.0%** 的 F1 | 实际工业传感器时序异常检测 |
| **[5]** | *Spectral Clustering for Discrete Distributions* | 将 **谱聚类** 与 **MMD / Wasserstein** 相结合，提出 **线性最优传输** 构造亲和矩阵，实现大规模离散分布聚类 | 费用显著低于 Wasserstein barycenter；提供理论成功保证 | 合成与真实图像/文档分布实验 |
| **[9]** | *Dynamic Long-Term Time-Series Forecasting via Meta Transformer Networks* | **MANTRA** 采用 **fast/slow learner** 架构：多个 fast learner 捕捉数据局部分布，slow learner 生成统一表征；使用 **Universal Representation Transformer** 只需少量参数即实现快速适应 | 在 4 个数据集上 **≥3%** 提升，多变量/单变量均有效 | 公开长序列基准 |
| **[24]** | *Alleviating Structural Distribution Shift in Graph Anomaly Detection* | 提出 **Graph Decomposition Network (GDN)**：在特征层面约束异常节点的高异构邻居，使其特征不被异构信息干扰，提升跨分布鲁棒性 | 通过异常特征分解实现对 SDS 的抵抗；在两个基准图异常检测数据集上显著超越 | SDS 场景的实验验证 |
| **[34]** | *Manifold GCN: Diffusion‑based Convolutional Neural Network for Manifold‑valued Graphs* | 两类新层：**流形扩散层**（基于流形扩散方程）与 **切空间 MLP**（向量神经元化）；保证 **节点置换等变性** 与 **流形等距性** | 在合成数据和阿尔茨海默病右海马三角网格分类上超过现有 SOTA | 医学三维形状分析 |
| **[45]** | *Comparison of Reservoir Computing topologies using the Recurrent Kernel approach* | 将 **Leaky / Sparse / Deep RC** 映射到 **Recurrent Kernel** 极限并系统分析收敛性；发现 **最优稀疏度随 Reservoir 大小增长**，以及 **Deep RC** 需递减层规模 | 为 RC 设计提供理论指导，实验验证结构化 RC 的效率优势 | 多种激活函数与超参数的基准 |

### 2. 大模型效能与系统  
| 编号 | 论文 | 贡献 | 关键技术 | 实验 |
|------|------|------|----------|------|
| **[6]** | *LocMoE: A Low‑Overhead MoE for Large Language Model Training* | 通过 **局部路由 + 多层路由** 将跨节点通信转为 **节点内部**；提出 **expert capacity 下界**（基于最大角度偏差） | 在 Ascend 集群上对 **PanGu‑Sigma** 进行实验，训练 epoch 时间缩短 **12.68%–22.24%**，精度保持 | MoE 训练加速 |
| **[12]** | *Accelerating Retrieval‑Augmented Language Model Serving with Speculation* | **RaLMSpec** 采用 **speculation‑based 预取 + 批量验证**，实现迭代检索‑增强模型的 **1.04×–2.39×**（密集/近似检索）和 **最高 7.59×**（KNN‑LM）速度提升 | 支持 **exact dense、approx dense、sparse** 检索器的自动调度 | 四个 QA 数据集全链路评估 |
| **[21]** | *FP6‑LLM: Efficiently Serving Large Language Models Through FP6‑Centric Algorithm‑System Co‑Design* | 首个 **Tensor Core** 支持 **6‑bit floating** 量化的完整堆栈 **TC‑FPx**，配合 **FP6‑LLM** 推理系统 | 单 GPU 可推理 **LLaMA‑70B**，吞吐提升 **1.69×–2.65×**（相较 FP16） | 开源实现 |
| **[32]** | *ServerlessLLM: Low‑Latency Serverless Inference for Large Language Models* | **多层检查点加载**（新格式 + 多层次 I/O），**Live Migration** 与 **启动时调度**，显著降低冷启动延迟 | 实测 **10‑200×** 延迟下降，对比主流 Serverless 框架 | 多模型、真实请求 |
| **[33]** | *MoE‑Infinity: Efficient MoE Inference on Personal Machines with Sparsity‑Aware Expert Cache* | 利用 **single‑batch (B=1)** 场景下专家激活稀疏性，构建 **稀疏感知缓存**，实现 **3.1×–16.7×** 的每 token 延迟下降 | 对 DeepSeek、Mixtral 等 MoE LLM 均有效 | 开源代码 |
| **[25]** | *How Can Large Language Models Understand Spatial‑Temporal Data?* | **STG‑Tokenizer** 将空间‑时间图压缩为语义 token，**STG‑Adapter**（线性编码/解码）少量参数即可让 LLM 直接参与 **时空预测** | 与专用时空预测 SOTA 持平，证明 LLM 可通用化 | 多个时空基准数据集 |

### 3. 多模态 & 联邦学习  
| 编号 | 论文 | 贡献 | 方法要点 | 实验 |
|------|------|------|----------|------|
| **[2]** | *Cross‑Modal Prototype based Multimodal Federated Learning under Severely Missing Modality* | 提出 **MFCPL**：利用完整原型在 **模态共享层** 做交叉正则化，在 **模态特定层** 做跨模态对比；并加入 **跨模态对齐** 约束 | 在三大多模态基准（包含自动驾驶等缺失模态场景）上显著提升鲁棒性 | 综述缺失模态的同步学习 |
| **[13]** | *The Risk of Federated Learning to Skew Fine‑Tuning Features and Underperform Out‑of‑Distribution Robustness* | 发现 **FL** 会导致特征空间偏移，降低 OOD 鲁棒性；提出 **GNP (General Noisy Projection)** 通过 **高斯噪声 + 鲁棒投影** 抵消偏移 | 在多种鲁棒数据集、各种参数高效微调方式上提升 OOD 表现 | 丰富的鲁棒性指标实验 |
| **[28]** | *Communication‑Efficient Federated Learning through Adaptive Weight Clustering and Server‑Side Distillation* | **FedCompress**：动态权重聚类 + 服务器端 **知识蒸馏**，显著降低通信量同时保持模型泛化 | 与多公共数据集对比，通信成本和推理速度均优于基线 | 大规模 FL 场景实验 |
| **[24]**（同上） | *Alleviating Structural Distribution Shift in Graph Anomaly Detection* | 从 **结构分布迁移** 角度提出 **图分解网络**，兼顾 **异构/同构** 特征 | 与上述 FL 方向相呼应，表明 **图结构漂移** 与 **联邦数据漂移** 共同
