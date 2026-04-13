# 2026-04-11 · cs.CV · Part 1/1

> 论文数：61 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑04‑11 计算机视觉（cs.CV）每日研究动态报告  
**共计 61 篇论文**（按标题顺序编号，摘要全文已完整引用，以下内容全部基于摘要，未出现的推断或捏造一概不写）

---

## 一、热点方向概览

| 热点方向 | 关键技术/概念 | 代表性工作（篇号） | 主要驱动因素 |
|---|---|---|---|
| **视频理解与生成** | 运动特征稳定、轨迹对齐、时序控制、长序列流式生成 | 1、3、13、28、33、61 | 更复杂的运动场景、跨域时空鲁棒性、对长视频的实时生成需求 |
| **跨模态大模型（MLLM / 多模态 Transformer）** | 视觉‑语言对齐、注意力锚点、线性注意力、 hallucination 缓解 | 12、18、22、24、31、38、39、58、62 | 多模态推理的规模化、计算效率、对安全/公平性的关注 |
| **医学影像与辅助诊断** | 文本‑图像融合、解剖先验、质量评估、零样本适配 | 7、34、41、42、54、57 | 医疗场景对精度、可解释性、低质量输入的鲁棒性需求 |
| **合成数据与图像取证** | 光流‑驱动几何变形、Diffusion‑驱动图像生成、合成指纹/手掌、伪造检测鲁棒性 | 2、15、46、35、27 | 数据稀缺、隐私保护、AI‑伪造防御 |
| **遥感与环境监测** | 高光谱 CH₄ 检测、红外超分辨率、卫星‑SAR 配准、跨模态图像对齐、轻量化分割 | 24、30、39、44、52、53、58 | 大规模地球观测、实时处理、边缘/卫星端算力限制 |
| **机器人感知与协同** | 视觉‑语言‑动作闭环、协同感知、类适配器微调、强化学习注册 | 26、25、52、43 | 从实验室到开放世界的长时序任务、资源高效微调 |
| **图像恢复 / 超分 / 去噪** | 不确定性估计、空间‑频率注意、混合卷积核、轻量化网络、事件相机融合 | 4、16、48、47、59 | 对噪声、模糊、低光的实时处理需求 |
| **基础模型的可解释性与公平性** | 计数能力、注意力漂移、跨模态偏差、迁移鲁棒性 | 14、12、50、57 | 让模型在真实应用中更可靠、更公平 |
| **新型评测基准** | 长视频摘要、视频美学、文档检索、小目标检测、指纹/手掌多样性、IR‑Drop 生成 | 11、33、36、5、2、1 | 为快速发展提供统一、细粒度的评估平台 |

---

## 二、详细论文梳理

### 1. 视频 Camouflaged Object Detection（VCOD）与时序建模
| 编号 | 题目 | 贡献要点 | 方法亮点 | 实验与数据 |
|---|---|---|---|---|
| **1** | **YUV20K: A Complexity‑Driven Benchmark and Trajectory‑Aware Alignment Model for Video Camouflaged Object Detection** | - 建立 **YUV20K**：24 295 帧、91 场景、47 类物种，专注大位移、摄像机运动等四类复杂情形。<br>- 提出 **Motion Feature Stabilization (MFS)**：利用帧无关 **Semantic Basis Primitives** 稳定特征；<br>- **Trajectory‑Aware Alignment (TAA)**：轨迹引导的可变形采样实现精准时域对齐。 | - 两模块协同抑制 **Motion‑Induced Appearance Instability** 与 **Temporal Feature Misalignment**。<br>- 在已有公开 VCOD 数据集上显著超越 SOTA；在新 YUV20K 上设立基准。 | - 交叉域实验显示在复杂时空场景下仍保持鲁棒性。<br>- 代码/数据将公开。 |

### 2. 生物特征合成与取证
| 编号 | 题目 | 贡献要点 | 方法亮点 | 实验 |
|---|---|---|---|---|
| **2** | **FlowPalm: Optical Flow Driven Non‑Rigid Deformation for Geometrically Diverse Palmprint Generation** | - 首次通过 **光流** 捕获真实掌纹几何变形分布，解决仅有风格迁移的局限。<br>- 构建 **Progressive Sampling** 与 **Diffusion** 的耦合，实现身份保持的几何多样化。 | - **Optical‑flow‑driven prior** 与 **diffusion** 的分阶段采样。 | - 六大基准数据集上在下游识别任务中显著超越 SOTA 合成方法。 |
| **15** | **Intra‑finger Variability of Diffusion‑based Latent Fingerprint Generation** | - 构建 **latent style bank**（7 个数据集）实现 40+ 种风格的潜在指纹；<br>- 半自动评估指纹脊线与细节点完整性。 | - 分析 **局部细节失真**（新增/删除细节点）与 **全局纹理幻影**（风格嵌入与参考图不匹配）之间的关系。 | - 发现虽然身份保持整体良好，但细节一致性仍有提升空间。 |
| **46** | **EditCrafter: Tuning‑free High‑Resolution Image Editing via Pretrained Diffusion Model** | - 采用 **tiled inversion** + **Noise‑Damped Manifold‑Constrained Classifier‑Free Guidance (NDCFG++)**，在 4K、8K 等极高分辨率上实现编辑，无需额外微调。 | - 通过 **噪声衰减** 与 **流形约束** 保证全局结构一致性。 | - 在多种分辨率、不同长宽比下保持高质量编辑，克服常规 patch‑wise 方法的拼贴失真。 |

### 3. 行为、姿态与人群分析
| 编号 | 题目 | 贡献 | 方法 | 实验 |
|---|---|---|---|---|
| **3** | **Gait Recognition with Temporal Kolmogorov‑Arnold Networks** | - 针对长序列、噪声、服装/携带变异的行人步态识别瓶颈。 | - **Temporal Kolmogorov‑Arnold Network (TKAN)**：可学习的 1‑D 边权函数 + 两层记忆（短期 RKAN、长期开关）。 | - 在 **CASIA‑B** 上实现领先的识别性能，且模型体积极小。 |
| **20** | **Attention‑Guided Dual‑Stream Learning for Group Engagement Recognition** | - 首次从 **个体‑层面运动** 与 **全景‑场景** 两条流融合课堂群体参与度。 | - 主流 **Recurrent All‑Pairs Field Transforms** 捕获光流，Transformer 编码时序；<br>- 次流使用 3D‑ResNet 捕获全局语义；<br>- **Softmax‑Gated Fusion** 动态加权。 | - 在 **Ocean University of China** 数据集上 96.2% 准确率，宏 F1 0.953。 |
| **29** | **VGGT‑HPE: Reframing Head Pose Estimation as Relative Pose Prediction** | - 将绝对姿态回归改为 **相对刚体变换** 预测，显著降低对全局坐标系的依赖。 | - 基于 **通用几何基础模型**（geometry foundation model），仅在合成渲染数据上微调，无真实标注。<br>- 可在测试时自行选取 **锚帧**（近中性或相邻帧）控制难度。 | - 在 **BIWI** 基准上刷新 SOTA，且对 “易‑/难‑对” 场景的相对误差呈线性增长。 |

### 4. 多模态大模型与注意力机制
| 编号 | 题目 | 关键创新 | 实验重点 |
|---|---|---|---|
| **12** | **SinkTrack: Attention Sink based Context Anchoring for Large Language Models** | - 利用 LLM 的 **<BOS> attention sink** 作为信息锚，注入图像/指令关键信息，实现 “训练‑Free” **上下文锚定**。 | - 在 **SQuAD2.0**（+21.6%）和 **M3CoT**（+22.8%）上显著削减幻觉与上下文遗忘。 |
| **18** | **Spotlight and Shadow: Attention‑Guided Dual‑Anchor Introspective Decoding for MLLM Hallucination Mitigation** | - 通过 **Spotlight**（放大视觉事实）与 **Shadow**（抑制文本惯性）双锚点，进行 **对比解码**，实时校正每个 token。 | - 在多个 MLLM 基准上显著降低视觉‑语言不一致的 hallucination。 |
| **22** | **Active Diffusion Matching (ADM)** | - 两个 **分数‑基扩散模型** 交叉迭代实现 **全局变换 + 局部形变** 跨模态眼底图像（SFI ↔ UWFI）对齐。 | - 在私有与公开数据集上分别提升 mAUC 5.2 / 0.4 点，领先现有对齐方法。 |
| **24** | **MAPL‑EMIT** | - 将 **Vision Transformer** 输入完整 EMIT 高光谱辐射光谱，直接回归每像素 CH₄ 增强；利用 3.6M 合成 plume 进行端到端训练。 | - 在真实 EMIT 数据上捕获 79% 已标注 plume，检测数是人工标注的两倍。 |
| **39** | **Are Pretrained Image Matchers Good Enough for SAR‑Optical Satellite Registration?** | - 对 24 种 **Zero‑Shot 预训练匹配器** 在 SpaceNet9 等跨模态基准进行系统性评估，揭示 **几何模型**（如仿射）对误差的影响可达 33×。 | - XoFTR 与 RoMa 在无跨模态训练的情况下达到 3.0 px 均误差。 |
| **58** | **Multi‑modal, multi‑scale representation learning for satellite imagery analysis just needs a good ALiBi** | - 提出 **Scale‑ALiBi**：在 Transformer 注意力中加入 **空间尺度偏置**，实现跨分辨率、跨模态（光学‑SAR）关联。 | - 在 **GEO‑Bench** 上表现提升，公开数据集供后续研究。 |
| **62** | **On The Application of Linear Attention in Multimodal Transformers** | - 将 **Linear Attention** 替代 Quadratic Attention，保持性能的同时将时间复杂度降为线性；在 ViT‑S/B/L + LAION‑400M 上验证 **ImageNet‑21K zero‑shot** 精度保持。 | - 计算量显著下降，为大规模多模态训练提供可扩展路径。 |

### 5. 医学影像分割、报告生成与质量评估
| 编号 | 题目 | 贡献 | 方法 | 实验 |
|---|---|---|---|---|
| **7** | **SwinTextUNet** | - 将 **CLIP 文本嵌入** 融入 **Swin Transformer UNet**，提升低对比度医学影像的分割鲁棒性。 | - 交叉注意力 + 卷积融合，四阶段结构。 | - 在 **QaTaCOV19** 上 Dice 86.47%、IoU 78.2%；消融证实文本指导的贡献。 |
| **34** | **Improving Deep Learning‑Based Target Volume Auto‑Delineation…** | - 引入 **Volume‑Aware Dice loss**（对小体积靶区加权），提升颈部 LN 小结节检测。 | - **Dual Mask** 与 **Selective LN Mask** 两种配置对比。 | - LN Dice 0.758（比基线 0.734）并提升检测灵敏度至 84.93%，但 PT 精度下降，需要权衡。 |
| **41** | **Adapting 2D Multi‑Modal Large Language Model for 3D CT Image Analysis** | - 将 2D MLLM 迁移至 3D CT，保持全部预训练参数。<br>- 引入 **Text‑Guided Hierarchical MoE (TGH‑MoE)**，依据文本提示动态路由任务特化特征。 | - 两阶段训练（共享 + 专属）。 | - 在医学报告生成（MRG）与视觉问答（MVQA）上均超越现有 3D MLLM。 |
| **42** | **MedVeriSeg** | - 提出 **训练‑Free** 真实性验证框架，依据 **[SEG] token 与图像特征相似度图** 的强度、紧凑度、纯度三个维度判别查询是否存在目标。 | - 再结合 GPT‑4o 对热图进行语义审查。 | - 在 **SA‑Med2D‑20M** 小规模基准上实现高准确率的 false‑query 拒绝。 |
| **54** | **Anatomy‑Informed Deep Learning for Abdominal Aortic Aneurysm Segmentation** | - 使用 **TotalSegmentator** 生成的器官排除掩码作为解剖先验，抑制血管外误检。 | - 将排除掩码加入 U‑Net 训练。 | - 在小样本数据上显著降低误报并提升边界一致性。 |
| **57** | **Context Matters: Vision‑Based Depression Detection Comparing Classical and Deep Approaches** | - 对比 **手工特征+SVM** 与 **深度特征+MLP** 两种视觉抑郁检测方法在母子互动与临床访谈两套数据集上的表现。 | - 发现经典方法在准确率与公平性上均优于深度方法；跨场景泛化均有限。 | - 为后续多模态情感计算提供基准参考。 |

### 6. 生成式模型、图像取证与编辑
| 编号 | 题目 | 关键点 | 方法创新 | 实验结论 |
|---|---|---|---|---|
| **4** | **Revisiting the Scale Loss Function and Gaussian‑Shape Convolution for Infrared Small Target Detection** | - 提出 **diff‑based scale loss**（严格单调梯度）和 **Gaussian‑shape convolution**（学习尺度参数匹配红外小目标中心强度） | - 还加入 **rotated pinwheel mask** 用 STE 对齐方向。 | - 在 IRSTD‑1k、NUDT‑SIRST、SIRST‑UAVB 上显著提升 mIoU、Pd、Fa。
