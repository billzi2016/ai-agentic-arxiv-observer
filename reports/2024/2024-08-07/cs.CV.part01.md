# 2024-08-07 · cs.CV · Part 1/1

> 论文数：57 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2024‑08‑07 cs.CV 每日研究动态报告  
**总览**：本日共收录 57 篇稿件，覆盖 **多模态大模型、三维场景表示、医学影像智能诊断、轻量化视觉网络、行业‑专用目标检测** 四大热点。以下报告先综述每一热点的共性与代表性工作，再逐篇列出核心贡献、技术要点与实验验证，最后归纳本日出现的技术趋势与对非专业读者的科普解释。

---

### 1️⃣ 热点方向一：多模态大语言模型（LLM）与视觉‑语言交叉技术  
| 方向 | 代表性论文 | 核心创新 |
|------|------------|----------|
| **模态扩展 / 专家注入** | **MoExtend**（5） | 通过在 **Mixture‑of‑Experts (MoE)** 框架中直接插入新专家（vision、audio 等），实现“**不调微**”的模态适配，避免灾难性遗忘。 |
| **开放词汇 3D 场景查询** | **Query3D**（6） | 用 **LLM（GPT‑3.5‑Turbo）** 生成自然语言短语并与 **Language‑Embedded 3D Gaussians** 联动，实现自治车道的开放词汇分割；小模型在设备端保持实时性能。 |
| **大模型自监督改进** | **e‑Health CSIRO at RRG24**（2） | 在 **Self‑Critical Sequence Training** 中加入 **entropy 正则**，保持 token 分布的高熵，防止报告生成过程“死板”重复。 |
| **量化感知的多模态指令调优** | **QSLAW**（33） | 学习 **group‑wise scale‑factor** 量化权重并通过 **multimodal warm‑up** 防止过拟合，使 **VL‑LLM** 在 1.4× 计算/显存缩减下仍保持或超越全精度性能。 |
| **数字感知（Ordinal）** | **NumCLIP**（18） | 将 **CLIP** 任务拆分为 **粗分类 + 细预测**，并加入 **跨模态排序正则**，补齐其对“数量感”的缺失，在历史图像标年代等任务上提升 10% 以上。 |
| **目标导向信息抽取** | **Target Prompting**（41） | 在 **Vision‑Language Model** 前端加 **Target‑Prompt**，明确聚焦图像局部，提升文档问答的精确度与完整性。 |
| **跨域图像组合（无训练）** | **TALE**（25） | 直接在 **diffusion** 潜空间施加 **Adaptive Latent Manipulation** 与 **Energy‑guided 优化**，实现高质量跨域图像合成，无需额外微调。 |
| **医学报告/超声/胎儿超声** | **MMSummary**（37）| 首个 **多模态（视频‑文本‑结构）** 超声报告生成系统，采用 **关键帧‑caption‑测量** 三阶段管线，实验显示扫描时间缩短约 31.5%。 |
| **解释性医学预测** | **PHOCUS**（26） | 基于 **Physics‑based Deconvolution**（显式 PSF 建模）和 **Implicit Neural Representation**，对普通 B‑mode 超声实现高分辨率恢复，提升 PSNR/SSIM。 |
| **多模态 LLM 任务迁移** | **MoExtend**（5） 同时展示了 **MoE‑LLM** 的 “**新增专家不干扰旧专家**”特性，对后续多模态 AI 生态的快速扩张具有示范意义。 |

**技术要点**  
- **不微调（Plug‑in）策略**：MoExtend、MoExtend‑style 的新专家注入，避免对已有权重的破坏；  
- **LLM‑驱动的语言层**：Query3D、NumCLIP 将语言生成直接用于视觉任务的 **prompt** 或 **ranking**，实现开放词汇与连续数值的桥接；  
- **自监督/熵正则**：RRG24 赛道的 entropy‑augmented SCST、BIDFC 的 weak‑contrastive 学习，均通过保持 **分布多样性** 来提升少样本/噪声鲁棒性；  
- **量化与显存压缩**：QSLAW 首次在 **多模态指令调优** 场景下验证 **可学习的量化尺度** 能有效抵消量化误差；  
- **从视觉到物理**：PHOCUS、MMSummary 把 **物理模型（PSF、测量约束）** 与 **深度学习** 结合，展示医学影像“解释性+高分辨率”的新范式。

---

### 2️⃣ 热点方向二：三维场景表示、重建与渲染（Gaussian Splatting 系列）  
| 方向 | 代表性论文 | 关键创新 |
|------|------------|----------|
| **错误可视化工具** | **VECTOR**（3） | 针对 **Bundle Adjustment** 过程提供 **特征、相机姿态、三维点可视化**，帮助 NASA JPL 团队实时定位 Mars 2020 重建错误。 |
| **实时高质量重光照** | **PRTGS**（8） | 对 **Gaussian Splats** 预计算 **Radiance Transfer**（稠密向量/矩阵），实现 30 fps 以上的软阴影与间接光照，填补 3DGS 在 **动态光照** 下的缺口。 |
| **因子化光照** | **3iGS**（36） | 使用 **Tensorial Factorisation** 表示局部入射光场，并为每个 Gaussian 学习 **BRDF 特征**，显著提升 **高光/视角依赖** 效果，仍保持快速训练/渲染。 |
| **压缩与存储** | **Compact 3DGS**（40） | 通过 **可学习掩码**、**网格式视角颜色** 与 **残差向量量化**，实现 **>25×** 存储压缩且保持渲染质量，对静态场景实现 12× 动态压缩。 |
| **高效渲染** | **PRTGS**（8） 同时提供 **光线追踪+间接光预计算**，在 1080p 108° 环境里保持实时渲染。 |
| **三维重建错误剖析** | **VECTOR**（3） 强调 **“黑箱”** 的可解释性，面向空间测绘与航天任务提供 **交互式错误诊断**。 |

**技术要点**  
- **预计算 + 稀疏表示**：PRTGS 通过离线计算辐射传输矩阵，大幅降低在线光照求解复杂度；  
- **因子化光照**：3iGS 通过 **Tensor‑Factorisation** 将光照场分解为低秩张量，使每个 Gaussian 能够共享全局光照信息，提升 **视角依赖** 质量；  
- **可学习掩码**：Compact 3DGS 直接在训练阶段学习哪些 Gaussian 可被删去，显著压缩点数，保留关键细节；  
- **交互式调试**：VECTOR 的 **特征、姿态、点云联动视图** 为科研人员提供直观定位错误的手段，尤其适用于 **星际/行星探测** 的高风险场景。

---

### 3️⃣ 热点方向三：医学影像与健康监测（AI‑辅助诊断、解释性、数据生成）  
| 方向 | 代表性论文 | 关键创新 |
|------|------------|----------|
| **情感/抑郁检测** | **FacialPulse**（1） | 采用 **双向 RNN (FMMM)** 捕获面部表情的长期时序变化，并通过 **Facial Landmark Calibration** 消除关键点噪声；MAE 减少 21%，速度提升 100%。 |
| **放射科报告生成** | **e‑Health CSIRO**（2） | **Entropy‑augmented SCST** 防止生成报告时的“套话”现象，提高多数据集的通用性。 |
| **超声分辨率提升** | **PHOCUS**（26） | 基于 **Physics‑based PSF 去卷积** 与 **Implicit Neural Representation**，在 B‑mode 超声上实现显著分辨率提升；对血管成像等临床场景有直接价值。 |
| **胎儿超声自动摘要** | **MMSummary**（37） | 三段式 **关键帧‑caption‑测量** 流程，将超声视频转化为结构化报告，实验显示 **31.5%** 的扫描时间节约。 |
| **肝功能预测解释** | **Explainable AI for PHLF**（38） | 采用 **VAE‑MLP** + **Counterfactual** + **Layerwise Relevance Propagation**，在提供诊断建议的同时显著提升医生信心与准确率。 |
| **多模态数据生成（热成像）** | **Edge‑guided Conditional Diffusion**（35） | 用 **可见光边缘信息** 约束 Diffusion 生成 **伪热像素对齐** 图，显著提升 LLVIP 上的生成质量，为热感知模型提供更多标注数据。 |
| **SAR 小样本目标识别** | **BIDFC**（23） | 引入 **弱对比学习**（距离适中而非最大化）并配合 **Dynamic‑Weighted Variance loss**，在 MSTAR 仅 3% 训练数据上实现 91.25% 分类准确率。 |
| **PET‑MRI 联合重建** | **Joint PET‑MRI Diffusion SDE**（57） | 通过 **扩散随机微分方程** 学习 PET 与 MRI 的 **联合概率分布**，既加速 MRI 采集，又提升 PET 的 SNR。 |

**技术要点**  
- **时序建模**：FacialPulse 首次在抑郁检测中使用 **双向 RNN** 加 **门控** 以解决长程梯度消失；  
- **物理约束 + 深度学习**：PHOCUS 与 PET‑MRI 重建均在 **显式物理模型**（PSF、散射）上叠加 **神经网络**，实现可解释且高质量的医学图像提升；  
- **少样本对比学习**：BIDFC 把 **相似度适中** 作为目标，避免过度聚类，使特征在高相似 SAR 场景中保持区分度；  
- **跨模态数据生成**：Edge‑guided Diffusion 用 **可见光边缘** 过滤可见光特有噪声，为热模态提供低成本合成数据，帮助 **热感 AI** 突破数据瓶颈。

---

### 4️⃣ 热点方向四：轻量化与鲁棒视觉网络（边缘设备、可解释性、抗噪声）  
| 方向 | 代表性论文 | 关键创新 |
|------|------------|----------|
| **极低内存 CNN** | **Designing Extremely Memory‑Efficient CNNs**（27） | 三大原则（**Input Segmentation、Patch Tunneling、Bottleneck Reordering**）实现 **63 KB** 仅 61.58% top‑1 ImageNet，远低于 MobileNet/MCUNet。 |
| **高效视觉 Transformer** | **CAS‑ViT**（30） | 用 **Convolutional Additive Token Mixer (CATM)** 替代软max‑注意力，消除矩阵乘法，参数 12 M/21 M，Top‑1 83‑84%，在 iPhone 上实现实时推断。 |
| **Push‑Pull 抑制噪声** | **PushPull‑Net**（52） | 引入 **PushPull‑Conv**（正/负滤波器）模拟大脑抑制机制，显著提升 ResNet 在 ImageNet‑C 上的 **mCE 49.95%**。 |
| **超分辨率+检测** | **Hermit Crab SRR + CRAB‑YOLO**（14） | 先用 **Super‑Resolution Reconstruction (RDN)** 再用改进 **YOLOv8**（CRAB‑YOLO）检测，mAP 69.5%（比 Bicubic 提升 40%）。 |
| **水下垃圾检测** | **Riverbed Litter AASS + RCAN**（15） | **Aerial‑Aquatic Speedy Scanner** + **RCAN SRR** 把图像放大 4×，检测 mAP 78.6%，显著提升低成本水下监测效率。 |
| **红外小目标检测** | **SeRankDet**（31） | **Selective Rank‑Aware Attention** + **Large Selective Feature Fusion**，在保持轻量的同时突破传统 hit‑miss 折中，刷新红外小目标 SOTA。 |
| **影子检测/去除** | **SwinShadow**（7） 与 **SHAU**（32） | SwinShadow 用 **Shifted Window** + **双重注意力** 解决相邻阴影颜色相近问题；SHAU 用 **Soft‑Hard Attention** 与多尺度特征实现 **复杂场景** 阴影去除。 |
| **无监督3D检测** | **Vision‑Language Guided 3D Detection**（39） | 将 **CLIP** 知识迁移到点云聚类上，为 **静/动目标** 赋予语义标签，Waymo/Argoverse2 AP 提升显著。 |
| **可解释图像分类** | **Intuitionistic FCM**（34） | 通过 **直觉模糊认知图** 对分类输出提供 **hesitancy**（不确定度）解释，可组合进任意 CNN。 |
| **异常检测** | **DMDD**（45） | **Decouple Student‑Teacher** + **Dual‑Modeling Distillation** 同时关注异常
