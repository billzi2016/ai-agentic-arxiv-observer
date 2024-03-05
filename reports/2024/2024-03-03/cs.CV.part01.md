# 2024-03-03 · cs.CV · Part 1/1

> 论文数：34 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑03‑03 cs.CV 当日研究动态报告**  
（共 34 篇论文，涵盖深度估计、三维重建、弱监督分割、跨模态大模型、扩散模型、医学/遥感等多个热点）

---

## Ⅰ. 热点方向概览

| 方向 | 代表性论文 | 关键技术趋势 |
|------|-----------|--------------|
| **单张图像深度估计 & 多任务融合** | 1、12、29 | Transformer‑Encoder / Pyramid注意力  +  复合损失 (SSIM+MSE) / 梯度损失 / 大规模无标注视频数据（SlowTV/CribsTV）提升跨场景泛化 |
| **弱监督/结构感知道路提取** | 2 | 基于 **Structure‑aware Mixup** 的场景复杂度提升 + 不依赖先验的 **Invariance Learning** |
| **点云/三维几何表示** | 3、5、11、13、34 | Region‑growth + Self‑Attention（Region‑Transformer）<br>全新 **Unsigned Orthogonal Distance Fields (UODF)**<br>参数高效 **Dynamic Adapter + Prompt Tuning**<br>实时 **3D‑Gaussian** 流媒体 + 传感器融合 |
| **跨模态大模型（LVLM、LLM+V）** | 7、10、19、28 | 自动生成 **Style‑consistent Keyframes + QA**（DreamFrame）<br>LLM‑驱动的描述增强（MiniGPT‑4）<br>高分辨率视觉窗口 + 轻量交叉注意力（InfiMM‑HD）<br>场景偏置对齐的 **Scene‑aware Video‑Text Alignment** |
| **训练‑free / 少样本计数与检索** | 6、9、26 | 基于 **SAM** 的无训练计数基线 + 超像素、语义丰富编码<br>**Image2Sentence** 异构检索框架，轻量查询端 + 对比蒸馏<br>自监督+多模态学习提升 HSI 分类/检索 |
| **知识蒸馏与模型压缩** | 8、22 | **Logit 标准化 (Z‑score)** 解决温度不匹配<br>**Stochastic Consistency Distillation (SCott)** 将 SDE 融入一致性蒸馏，实现 2‑4 次采样的高质量文本‑图像生成 |
| **视频时序理解 & 动作计数** | 10、25、28 | LLM 生成的帧描述 + 相似度锚点提升 **Moment Retrieval**<br>**Dynamic Queries** 线性复杂度的重复动作计数<br>跨域开放词汇动作识别基准 XOV‑Action |
| **医学/遥感标注与域自适应** | 16、33 | 小规模 X‑ray 专域数据对 Landmark 检测几乎无增益<br>**AIO2** 在线纠正不完整标签，利用 Mean‑Teacher + 空间信息 |
| **生成式对抗防御 & 假图像溯源** | 14、20 | **GuardT2I** 用 LLM 转换文本嵌入检测对抗 Prompt<br>基于 **Prompt‑inverse‑Regeneration** 的无训练假图像归属 |
| **光学/光谱/多传感器感知** | 4、15、21、34 | **Learnable Under‑sampling Mask ViT**（LUM‑ViT）实现 10% 采样的极低精度损失<br>**多视角子空间聚类** 对 HSI 融合图卷积与注意力<br>物理先验驱动的 **PA‑Diff** 扩散模型用于水下图像增强<br>**OccFusion** 融合 LiDAR、雷达、摄像头提升 3D 语义占用预测 |
| **评估度量与可解释性** | 17、32 | **Color Classified Colorization (CCC)** 将颜色映射为 215 类，提出 **CNR** 指标<br>**Spectrum AUC Difference (SAUCD)** 基于拉普拉斯‑贝特拉米谱，学习人类感知权重 |

> **总体趋势**：Transformer 与自注意力继续渗透到视觉几何、深度估计、跨模态对齐等核心任务；**无监督/弱监督** 与 **训练‑free** 方法通过大模型（SAM、CLIP、LLM）实现从“需要标注”向“只需少量或无标注”转变；**扩散模型** 正在向 **物理先验**、**随机微分方程** 的方向演进，以兼顾生成质量与推理速度；多传感器融合和 **高分辨率多模态 LLM** 成为提升实用化鲁棒性的关键手段。

---

## Ⅱ. 代表性工作细分

### 1. 单图像深度估计（Depth Estimation）

| 论文 | 关键贡献 | 方法亮点 | 数据集 / 评估 |
|------|----------|----------|----------------|
| **1. Depth Estimation Algorithm Based on Transformer‑Encoder and Feature Fusion** | 首次将 **Transformer‑Encoder** 用于 NYU 与 KITTI 单张图像深度预测；提出 **SSIM+MSE 复合损失**，兼顾结构一致性与像素误差；有效缓解 MSE 导致的过平滑。 | - Transformer 捕捉全局空间关系<br>- 复合损失提升结构保真度 | NYU Depth、KITTI，报告在两数据集上均超过现有基线 |
| **12. Pyramid Feature Attention Network for Monocular Depth Prediction** | 通过 **Dual‑scale Channel Attention (DCAM)** 与 **Spatial Pyramid Attention (SPAM)** 对高层语义与低层空间特征进行层次化融合；引入 **scale‑invariant gradient loss** 加强深度不连续区域的惩罚。 | - 多尺度通道与空间注意力模块<br>- 梯度损失提升边缘细节 | KITTI，实验显示在该数据集上取得最先进成绩 |
| **29. Kick Back & Relax++: Scaling Beyond Ground‑Truth Depth with SlowTV & CribsTV** | 构建 **SlowTV / CribsTV** 两个 2M 帧的 YouTube 大规模自监督数据集，覆盖森林、海岸、豪宅、珊瑚礁等多样场景；使用 **Transformer‑based 架构 + 关键增强 (学习相机内参、宽高比增强、随机支撑帧、灵活运动估计)**，实现 **零样本跨域** 深度估计，超越所有自监督与部分监督模型。 | - 大规模多场景自监督数据<br>- 现代 Transformer + 多项训练技巧 | 在 X‑ray、城市、自然等跨域基准上均实现领先性能，代码、数据公开 |

**共性**：均通过 **全局注意力** 或 **多尺度特征融合** 来提升深度图的结构细节；复合或梯度损失被广泛用于约束深度连续性。**差异** 在于 1）Transformer‑Encoder（纯注意力） vs 2）金字塔特征注意力 vs 3）大规模无标注视频与自监督学习。

---

### 2. 弱监督与结构感知道路提取

| 论文 | 关键贡献 | 方法亮点 | 数据集 |
|------|----------|----------|--------|
| **2. SA‑MixNet: Structure‑aware Mixup and Invariance Learning for Scribble‑supervised Road Extraction** | 提出 **Structure‑aware Mixup** 将道路片段跨图粘贴、制造更复杂场景；随后使用 **Invariance Regularization** 强制原图与混合图预测一致；加入 **Discriminator‑based Regularization** 进一步提升道路连通性。 | - 完全数据驱动的场景复杂度提升<br>- 兼容多数据集的 plug‑and‑play 框架 | DeepGlobe、Wuhan、Massachusetts，IoU 提升 1.47%~4.09% |

**趋势**：弱标注（scribble）已不再依赖手工先验，而是通过 **结构感知混合** 与 **不变性约束** 自动提升模型对复杂场景的鲁棒性。

---

### 3. 点云 & 三维几何表示

| 论文 | 关键贡献 | 方法亮点 | 任务 / 数据 |
|------|----------|----------|------------|
| **3. Region‑Transformer** | 首创 **Self‑Attention 区域生长** 框架，用 Self‑Attention 为每一步的区域扩张/收缩提供局部上下文；仅需 **实例标签**（无语义标签）进行训练。 | - 区域生长 + 自注意力的融合<br>- 类别无关（class‑agnostic） | 室内点云数据集，聚类指标优于前沿方法 |
| **5. Unsigned Orthogonal Distance Fields (UODFs)** | 提出 **UODF**：每个点仅在 **单一正交方向** 计算最小无符号距离，避免传统 SDF/UDF 多方向插值误差；直接从 UODF 获得精确表面点。 | - 单方向距离消除插值误差<br>- 兼容 watertight 与非 watertight 形状 | 多种 3D 形状重建实验，展示对空洞、内部结构的高保真恢复 |
| **11. Dynamic Adapter Meets Prompt Tuning (DAPT)** | 在预训练点云模型上冻结全部参数，加入 **Dynamic Adapter** 为每个 token 生成动态尺度；配合 **Internal Prompts** 捕获实例特征，实现 **参数高效微调**（参数缩减 95%）。 | - 动态尺度适配器 + Prompt Tuning<br>- 训练显存降低 35% | 五个点云基准，性能超过全微调 |
| **13. 3DGStream** | 使用 **3D Gaussians** 表示动态场景，配合 **Neural Transformation Cache (NTC)** 只存储变换而非每帧完整优化；实现 **12 s/帧** 的在线重建，**200 FPS** 实时渲染。 | - NTC 大幅压缩训练/存储<br>- 自适应 3DG 增量添加处理新物体 | 动态真实场景，渲染速度与质量均优于 SOTA |
| **34. OccFusion** | 融合 **摄像头、LiDAR、雷达** 多传感器特征，预测 **3D 语义占用网格**；在 nuScenes、SemanticKITTI 夜间 / 雾天等极端条件下取得领先。 | - 多传感器特征融合框架<br>- 对光照、天气鲁棒 | nuScenes、semanticKITTI |

**共性**：利用 **自注意力** 或 **稀疏表示**（3DG、UODF）提升对几何细节的捕获；**参数高效** 与 **多模态融合** 成为提升实际部署可行性的关键方向。

---

### 4. 跨模态大模型（LVLM、LLM+Vision）

| 论文 | 关键贡献 | 方法亮点 | 实验/数据 |
|------|----------|----------|-----------|
| **7. DreamFrame** | 自动生成 **电影式关键帧 + QA 对**：LLM 负责剧情展开与风格信息，Style Immobilization 通过嵌入学习保持视觉风格一致；构建约 **1k** 视频 + **100k** QA 数据集。 | - LLM‑驱动剧本 & 结构化生成<br>- 风格不变性嵌入 | 在多种 LVLM（如 LLaVA、MiniGPT‑4）上微调，DreamFrame‑7B 超越同规模基线 |
| **10. GPTSee** | 两阶段：MiniGPT‑4 生成帧描述并改写查询；随后 **相似度锚点** 作为解码器的先验，实现 **Moment Retrieval & Highlight Detection**；仅用锚点+相似度得分即可定位。 | - LLM 生成细粒度描述<br>- 语义相似度作为定位先验 | 在多个 MR/HD 基准上刷新 SOTA，定位精度优于 Moment‑DETR |
| **19. InfiMM‑HD** | 设计 **Cross‑attention + Visual Window** 结构，使高分辨率图像的计算开销仅随窗口数线性增长；四阶段训练使模型在 4K‑级别图像上仍保持高效感知。 | - 高分辨率视觉窗口降低 FLOPs<br>- 四阶段大模型训练 pipeline | 多模态 LLM 基准显示显著提升 |
| **28. Rethinking CLIP‑based Video Learners in Cross‑Domain Open‑Vocabulary Action Recognition** | 建立 **XOV‑Action** 跨域开放词汇动作识别基准；提出 **Scene‑aware video‑text alignment**，通过显式区分 “scene” 与 “action” 文本，学习 **场景无关** 的视频表征。 | - 场景偏置对齐<br>- 跨域零样本评估 | 在 XOV‑Action 上显著提升，验证了跨域挑战 |

**趋势**：**大语言模型（LLM）生成结构化视觉/语言数据**，配合 **视觉微调**，显著降低人工标注成本；**高分辨率处理** 通过窗口化/跨模态注意力实现；**场景偏置** 已被识别为跨域性能瓶颈，正通过对齐技术加以缓解。

---

### 5. 训练‑free / 少样本计数、检索与自监督

| 论文 | 关键贡献 | 方法亮点 | 结果 |
|------|----------|----------|------|
| **6. A Simple‑but‑effective Baseline for Training‑free Class‑Agnostic Counting** | 发现四大技术：超像素初始化、语义更强的图像编码器、**多尺度** 与 **Transductive Prototype** 更新；在不进行任何微调的情况下，使性能逼近训练式方法。 | - 超像素 Prompt 生成<br>- 替换 SAM 编码器<br>- 多尺度 + 转导原型 | 在 CAC 基准上与训练方法持平 |
| **9. Image2Sentence based Asymmetric Zero‑shot Composed Image Retrieval (ISA)** | 使用 **Adaptive Token Learner** 将查询图像映射为词向量句子，与文本修饰词拼接；查询侧部署轻量模型，库侧使用大 VL 模型；通过 **全局对比蒸馏 + 局部对齐正则** 实现高效匹配。 | - Asymmetric 架构（轻量查询 / 大模型库）<br>- 仅需未标注图像 | 在多场景检索中提升准确率与部署效率 |
| **26. Hyperspectral Image Analysis in Single‑Modal and Multimodal setting using Deep Learning Techniques** | 综合 **1D Conv / RNN**、视觉注意力、反馈连接；引入 **LiDAR / SAR** 多模态融合、对抗学习与知识蒸馏解决 **域差异 / 缺模态**；自监督 autoencoder 缓解标注稀缺。 | - 多模态（光谱+LiDAR+SAR）<br>- 对抗 + 蒸馏 + 自监督 | 在多 HSI 数据集上持续领先 |

**共性**：利用 **大模型的通用特征**（SAM、CLIP、LLM）配合 **轻量前处理**（超像素、Token Learner）实现 **无训练或极少数据** 场景的高效推理；对 **多模态** 的自监督学习在光谱数据中愈
