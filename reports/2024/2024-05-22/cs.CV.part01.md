# 2024-05-22 · cs.CV · Part 1/1

> 论文数：79 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑05‑22 cs.CV 每日研究动态报告**  
（共 79 篇论文，约 13 页，约 5 千字）

---

## 1. 本日热点概览（宏观视角）

| 方向 | 代表性趋势 | 关键技术关键词 |
|------|------------|----------------|
| **强化学习+实时视觉感知** | 用深度强化学习直接驱动城市交通灯或机器人行为，强调 **实时摄像头解析 + 多因子 RL**。 | `YOLOv9‑C`、`DQN‑Rainbow`、`OpenAI‑Gym` |
| **生成模型·数据增强** | 采用 **Diffusion**、**Stable Diffusion**、**金融模型类比** 等手段，提升低分辨率/噪声图像质量、实现概念混合、自动标注等。 | `FLARE`、`Class‑conditional self‑reward`、`Directly Denoising Diffusion`、`Curriculum DPO` |
| **Efficient Vision Transformers** | 通过 **稀疏扫描、自适应 token 聚类、频域初始化、指向性位置编码** 等手段，显著降低 **O(N²)** 注意力开销，同时保持或提升精度。 | `S³A`、`SEC`、`DCT‑Attention`、`LookHere` |
| **多模态大语言模型 (MLLM) 与时序对齐** | 把 **时间戳/视频帧**、**安全防护**、**视觉特征密集连接** 融入 LLM，提升视频/图像任务的零样本与安全性表现。 | `VTG‑LLM`、`Safety‑Alignment`、`Dense‑Connector`、`TOPA` |
| **少标注 / 半监督学习** | **主动学习 + 对比学习**、**多教师协作**、**CutMix‑LP**、**Few‑shot实例选择** 等策略，使标注成本在遥感、检测、分割等任务上大幅下降。 | `EuroSAT`、`CTF`、`Label Propagation`、`REPRE`、`Montecarlo` |
| **医学影像与持续学习** | 虚拟染色、手写体 PD 诊断、**continual learning** 框架系统化，兼顾 **灾后快速评估** 与 **低资源训练**。 | `In‑and‑Out Net`、`UPLVP`、`VTG‑LLM`（间接） |
| **3‑D 重建 / SLAM 新范式** | **事件相机+INR**、**Gaussian‑Splatting 分布式训练**、**视觉‑语言闭环**、**混合时空渲染** 等，追求 **高帧率 + 大尺度** 重建。 | `HR‑INR`、`DOGS`、`MG‑SLAM`、`GTM` |
| **跨域/概念漂移 & 公平性** | 对 **概念漂移**、**文化/社会经济多样性**、**偏见消除** 进行系统性探讨，提出 **适配器、去过滤预训练、跨语言对齐** 等对策。 | `Concept‑DriftMLLMs`、`No Filter`、`Safety‑Alignment` |

> **整体趋势**：从“单模态、海量标注、离线训练”向 “**多模态、低标注、实时/在线学习、可解释&安全**”迁移；**效率**（算力、时延、通信）和 **公平性/安全性** 成为重要评估维度。

---

## 2. 章节化技术深度剖析

### 2.1 强化学习 + 实时视觉感知
- **[1] Traffic control using intelligent timing of traffic lights…**  
  - **任务**：利用监控摄像头实时检测车流并通过强化学习决定信号灯配时。  
  - **方法**：车辆检测采用 **YOLOv9‑C**（在伊朗本地车辆上迁移学习提升精度），随后在 **OpenAI Gym** 构建城市道路模拟环境，使用 **DQN‑Rainbow**（Rainbow DQN 的多因子改进）求解最优配时。  
  - **创新点**：① 实时图像流与 RL 环路闭合；② 多因素（车速、车辆数）共同决定奖励函数；③ 迁移学习针对本地车种进行微调。  
  - **实验**：在真实监控视频与模拟环境中均表现出比传统固定配时更高的车流通行效率。

### 2.2 生成模型与数据增强
| 论文 | 目标 | 关键技术 | 结果亮点 |
|------|------|----------|----------|
| **[2] FLARE** | 天文图像噪声、低分辨率 → 高分辨率分类 | 两阶段：① LR→HR 超分 + 标准增强；② Diffusion 生成类‑拼接样本（class‑concatenated prompts） | 细粒度 8 类任务提升 **20.78 %**，跨模型平均提升 **+15 %** |
| **[18] Class‑Conditional self‑reward** | 文本‑到‑图像模型质量自评自动微调 | 通过 **自生成自评数据**（对象检测 + 图像描述 + 词汇检测）构造奖励，细化 **Stable Diffusion** | 在同类商业模型上提升 **≥60 %** 的人类偏好得分 |
| **[23] Directly Denoising Diffusion Models (DDDM)** | 少步采样生成高质量图像 | 训练时使用 **前一步估计的目标图像** 作为条件；引入 **Pseudo‑LPIPS** 稳定度量 | CIFAR‑10 **1‑step FID 2.57**（优于多数 GAN）；1000‑step FID 1.79 与 SOTA 持平 |
| **[29] Curriculum DPO** | 文本‑到‑图像对齐的 **偏好优化** | 先用 **奖励模型** 排序示例 → 难易度递增采样 **Curriculum** 进行 **Direct Preference Optimization** | 在 9 项基准上在文本对齐、审美、用户偏好上全线领先 |
| **[33] Black‑Scholes‑Inspired Concept Blending** | 多提示概念混合（金融模型类比） | 将 **Black‑Scholes** 中的 **Markovian 动力学** 映射到 **Diffusion** 的时序条件 → 无额外训练、无超参数 | 在单/多对象、前景‑背景混合场景中效果优于线性插值、CLIP‑Guided 等 |

### 2.3 高效 Vision Transformer 体系
| 论文 | 主要贡献 | 细节 |
|------|----------|------|
| **[5] Vision Transformer with Sparse Scan Prior** | **S³A**：为每个 token 预设 “兴趣锚点”，只在局部附近做 self‑attention，模拟人眼稀疏扫描。 | 计算量从 **O(N²)** 降至 **≈O(N·K)**（K 为锚点数），在 ImageNet‑1k 上 **Top‑1 84.4 %/85.7 %**（4.4G/18.2G FLOPs） |
| **[6] Semantic Equitable Clustering (SEC)** | 单遍 **语义均衡聚类**，依据全局 token 语义相似度一次性划分，保证每簇 token 数相等，适配多硬件并行。 | 在 ViT、LLaVA 等多模态模型上实现 **≈+1 %** 的检测/分割提升；可直接用于 **MLLM Vision‑Language 连接** |
| **[53] DCT‑Based Decorrelated Attention** | 用 **离散余弦变换 (DCT)** 初始化 Q/K/V 权重，后续截断高频系数实现投影维度压缩。 | CIFAR‑10/Imagenet‑1k 分类均保持或略升；显著降低注意力矩阵存储需求 |
| **[60] LookHere** | **指向式位置编码**：固定视野的 2D 掩码让每个注意力头只关注局部，并实现 **平移等变性**。 | 在 ImageNet‑HR (1024×1024) 上相对 2D‑RoPE **+21.7 %**，对抗鲁棒性提升 **5.4 %** |
| **[31] Spiking Multiscale Attention (SMA)** | 为 **Spiking Neural Networks** 引入多尺度时空注意力与 **Attention ZoneOut** 正则化，缩小 ANN‑SNN 差距。 | 在 ImageNet‑1k 上 104‑层 ResNet‑SNN 达 **77.1 %**，刷新 SNN 性能记录 |

### 2.4 多模态大语言模型（MLLM）与时序对齐
| 论文 | 目标 | 核心机制 |
|------|------|----------|
| **[10] VTG‑LLM** | 为 **Video LLM** 添加 **时间戳知识**，提升 Video Temporal Grounding。 | (1) **时间戳 token** 融入视觉 token；(2) **绝对时间 token** 防止概念漂移；(3) **Slot‑based token compression** 处理海量帧。 |
| **[28] Safety Alignment for VLMs** | 通过 **安全投影、Safety‑Tokens、Safety‑Head** 两阶段训练，提升模型对 **风险图像** 的防御。 | 在 LLaVA‑v1.5 上安全得分 **8.26** > GPT‑4V，整体性能基本不降。 |
| **[44] Dense Connector** | 利用 **多层视觉特征** 替代单层冻结 encoder，提供 **高效、可扩展** 的视觉‑语言桥梁。 | **Efficient Dense Connector** 只用 **25 %** 视觉 token，仍匹配 LLaVA‑v1.5；对视频零 shot 也有效。 |
| **[55] TOPA** | 只用 **文本** 预对齐 LLM 与 **视频**，无需真实视频预训练。 | 生成 **Textual Videos**（CLIP 文本序列）→ 用 CLIP 对齐；把 LLM 直接对齐到视频特征。 |
| **[41] No Filter** | 研究 **文化/社会经济多样性** 对比 **过滤后英文对** 的影响，提出 **全局未过滤预训练 + 微调** 流程。 | 引入 **地理定位** 任务评估多样性，显著提升对非西方文化的理解。 |

### 2.5 少标注 / 半监督学习
| 论文 | 场景 | 方法亮点 |
|------|------|----------|
| **[4] Enhancing Active Learning for Sentinel‑2** | 卫星影像 (Eurosat) | **对比学习 + MC‑Dropout** 估计不确定性，兼顾 **类平衡/不平衡**，显著降低标注需求。 |
| **[8] Collaboration of Teachers Framework (CTF)** | SSOD (COCO‑10% / VOC) | 多 teacher‑student 对 **Data Performance Consistency Optimization**，挑选最优 pseudo‑label 组，避免 EMA 权重耦合。 |
| **[15] Label Propagation for CutMix** | 多标签遥感 (Scene Classification) | 利用 **像素级类别位置信息**（参考地图或解释掩码）对 CutMix 产生的标签进行 **LP** 修正，提升 mAP **2–4 %**。 |
| **[21] What Makes Good Few‑shot Examples for VL Models?** | VL few‑shot | 引入 **REPRE** 与 **Montecarlo** 两种主动学习策略，超越随机或熵/置信度基准。 |
| **[11] Unsupervised Pre‑training with Language‑Vision Prompts (UPLVP)** | 低数据实例分割 (COCO, Cityscapes, CTW1500) | 用 **语言‑视觉模型** 生成伪 mask → **Prompt‑Kernel Matching** 将语义注入 DETR‑style kernels，实现快速收敛。 |
| **[34] Embedding Generalized Semantic Knowledge (HSE)** | 少样本遥感分割 | 将 **类描述 (Class Description, CD)** 融入 **特征提取阶段**（Dense Interaction + Global Modulation），显著提升 FSS 基准，创 SOTA。 |

### 2.6 医学影像、数字病理与持续学习
| 论文 | 任务 | 核心创新 |
|------|------|----------|
| **[3] In‑and‑Out Net** | 虚拟 H&E 染色 (RCM → H&E) | 基于 **GAN**，利用 **AlCl₃** 前处理提升核对比度；无需配准提供像素‑级真实标签。 |
| **[14] Dynamically enhanced static handwriting** | Parkinson 病 (PD) 诊断 | 将 **动态信息** 融入 **静态手写图像**（点绘+笔起），并通过 **迁移学习+集成分类** 超越仅静态或仅动态基线。 |
| **[19] Continual Learning in
