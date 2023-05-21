# 2023-05-19 · cs.CV · Part 1/1

> 论文数：58 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2023‑05‑19 cs.CV 每日研究动态报告  
**统计**：共 58 篇论文，覆盖 **Transformer 高效化、跨模态融合、动作/姿态预测、视觉‑语言自监督、生成模型、低功耗部署、医学/生物视觉、数据与评测** 等七大热点方向。下面按照主题对全文进行系统梳理，先给出每一方向的整体概览，再逐篇阐释核心贡献、技术要点、实验场景与值得关注的创新点。

---

### 一、热点方向总览

| 方向 | 代表性论文（编号） | 关键技术关键词 | 主要应用场景 |
|------|-------------------|----------------|--------------|
| 1️⃣ **Transformer 体系结构的强化与轻量化** | 1、6、7、8、16、38、39 | 双膨胀注意力、混合注意力块、动态 Token Merge、残差投影分解、动态向量量化 | 视频动作分割、单图超分辨率、实时语义分割、视频预测、轻量图像恢复、点云配准 |
| 2️⃣ **多模态融合与视觉‑语言对齐** | 4、9、10、11、17、45、46、48、55 | 多粒度 Token 合并、跨模态对齐（EMD、CLIP）、等变自监督、跨模态 Masked Self‑Distillation、可组合扩散 | 文档理解、RGB‑D+热感、few‑shot 学习、图像融合、指代分割、跨模态生成、GAN 检测 |
| 3️⃣ **动作/姿态/人体行为建模** | 1、5、14、15、31、34、41 | 双向膨胀注意力、因子化记忆检索、时空序列描述、拓扑感知 GCN、梯度一致性、脑-视频解码 | 第三人称/第一视角动作分割、长时序姿态预测、视觉定位、3D 人体重建、视频注意力 |
| 4️⃣ **自监督 / 大模型预训练在专业域** | 12、18、30、32、33、36、47、51、58 | MAE‑Masking、点云自回归、NeRF‑+Diffusion、Saliency‑Diversified Ensemble、少量数据域适配、语言‑视觉嵌入、进度感知 Transformer、阈值 GCN 校准 | 手术视频、点云分类/检索、3D 场景生成、OOD 检测、少样本 3D 生成、机器人手术问答、图像到统计形状、视觉‑语言导航 |
| 5️⃣ **生成模型 & Diffusion 的可控/多模态扩展** | 23、29、30、48、49、50、55 | Late‑Constraint Diffusion、左侧参考填充、文本‑驱动 NeRF、Composable Diffusion、航拍图‑驱动多智能体行为、基于 2D Diffusion 的 3D 人体、无艺术训练的艺术创作 | 条件图像合成、视图合成、跨模态同步生成、自动驾驶模拟、3D 人体数字化、创意绘画 |
| 6️⃣ **低功耗/嵌入式实现** | 7、28、38、57 | JetBlock、JetConv、VAE‑驱动的轻量立体匹配、残差投影分解、3D 渲染数据增强 | 嵌入式 GPU 实时分割、车载立体视觉、点云配准、合成对齐数据 |
| 7️⃣ **医学/生物视觉** | 20、26、34、36、43、44、45、46、55 | LLM‑CXR、中文 Stable Diffusion、脑‑视频解码、手术 VQA、植被/浮游生物识别、空间描述、CLIP‑驱动 VQA、VQ‑VAE‑2 单类检测 | 胸片问答、中文文本‑图像生成、脑信号↔视频、手术辅助问答、海洋生态监测、三维空间语言 |
| 8️⃣ **数据集、评测与综述** | 9、13、22、25、43、53、54、56、57 | RGB‑D+热融合、Latent‑to‑Latent 重定向、SAM‑shadow、贫数据植物病、自动浮游生物识别、作物田地检测、作物分类多模态、Sim‑Agents 挑战、Synthetic Alignment 数据 | 多传感器配准、视线重定向、模型评估基准、低质量数据利用、农业遥感、自动驾驶仿真、对齐/恢复数据 |

---

### 二、详细论文解读

#### 1️⃣ Transformer 体系结构的强化与轻量化

| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|------|----------|----------|-----------|
| **1** | **Enhancing Transformer Backbone for Egocentric Video Action Segmentation** | 两层创新：① **双膨胀注意力 (dual dilated attention)** 捕获局部→全局、全局→局部层次表征；② **Encoder‑Decoder Cross‑Connection** 防止解码器丢失局部上下文。并结合最新视觉‑语言特征提取，显著提升 GTEA 与 HOI4D Office Tools 上的分割准确率。 | 通过可变感受野的膨胀注意力实现跨尺度信息流；跨块残差连接保持细粒度动作线索。 | 代码公开；消融实验验证每个模块的效益。 |
| **6** | **Efficient Mixed Transformer for Single Image Super-Resolution** | 提出 **Mixed Transformer Block (MTB)**：在多层 Transformer 中交替使用 **Pixel Mixer (PM)** 代替 Self‑Attention，实现局部像素聚合且 **零参数、零 FLOPs**；采用 **Striped Window Self‑Attention (SWSA)** 利用图像各向异性进行高效全局建模。 | PM 通过像素平移实现局部信息混合；SWSA 将注意力窗口划分为条纹形，减少计算。 | 在常用 SR 基准（DIV2K、Set5 等）上获得 SOTA，代码已开源。 |
| **7** | **JetSeg: Efficient Real-Time Semantic Segmentation Model for Low-Power GPU-Embedded Systems** | 设计 **JetNet** 编码器 + **RegSeg** 解码器；核心 **JetBlock** 通过 **非对称+对称卷积 + Depthwise‑Dilated** 组合、通道 shuffle、轻量激活实现参数/显存显著削减；引入 **JetLoss** (Precision+Recall+IoU) 提升分割质量。 | 整体参数 ↓46.7M、GFLOPs ↓5.14%，在 NVIDIA Titan RTX 与 Jetson Xavier 上实现 **2×** 加速。 | 在 Cityscapes、CamVid 等实时分割基准上优于现有实时模型。 |
| **8** | **PastNet: Introducing Physical Inductive Biases for Spatio-temporal Video Prediction** | 将 **Fourier‑domain Spectral Convolution** 融入预测网络，引入物理律的归纳偏置；使用 **Memory Bank + Intrinsic Dimensionality 估计** 对局部特征进行离散化，降低高分辨率视频预测的计算成本。 | 频域卷积在保持全局物理一致性的同时实现 O(1) 计算；记忆库通过自适应维度压缩特征。 | 在 KTH、Human3.6M、Moving MNIST 等视频预测基准上显著优于 SOTA，尤其在高分辨率场景。 |
| **16** | **Reciprocal Attention Mixing Transformer for Lightweight Image Restoration** | 引入 **维度互惠注意力混合 (Dimensional Reciprocal Attention Mixing, D‑RAMiT)**：空间 Self‑Attention 与通道 Self‑Attention 并行、不同多头数目；随后 **层级互惠注意力混合 (H‑RAMi)** 结合像素层级与语义层级信息。 | 通过双维注意力互补克服单一尺度的感受野限制；在 MobileNet V1/V2 基础上加入高效卷积，使整体模型极轻。 | 在超分辨率、去噪、低光增强、去雨等六大轻量 IR 任务上均刷新轻量级 SOTA。 |
| **38** | **Efficient and Deterministic Search Strategy Based on Residual Projections for Point Cloud Registration with Correspondences** | 提出 **残差投影分解** 将 6‑DOF 配准问题拆解为 **三组 2‑DOF 子问题**，随后在 BnB 中嵌入 **Interval Stabbing**，实现更快的全局确定性搜索。 | 与传统将 6‑DOF 拆成 2×3‑DOF 不同，残差投影更细粒度，搜索空间从 6 维降至 2 维。 | 在 KITTI、MVS 等合成与真实点云配准基准上，速度提升 2‑3 倍且保持同等鲁棒性。 |
| **39** | **Towards Accurate Image Coding: Improved Autoregressive Image Generation with Dynamic Vector Quantization** | 两阶段：① **Dynamic‑Quantization VAE (DQ‑VAE)** 根据信息密度为不同区域生成 **可变长码**；② **DQ‑Transformer** 采用 **层级堆叠 Transformer** 先生成粗粒度（少码）再细粒度（多码），实现更高效的自回归图像生成。 | 动态码本解决固定码长导致的冗余/信息缺失；堆叠 Transformer 同时建模位置信息与内容信息。 | 在 CIFAR‑10、ImageNet 生成任务上达成更高 PSNR、FID，并显著提升采样速度。 |

**趋势解读**  
- **局部‑全局协同**：双膨胀注意力、Pixel Mixer、Striped Window 等方法均在 **减小全局注意力计算量的同时保留细粒度局部信息**，表明 Transformer 在视觉任务中正向 “局部‑全局混合” 方向快速演进。  
- **结构化轻量化**：JetBlock、Residual Projection、Dynamic Quantization 体现 **在保证准确性的前提下，针对特定硬件（嵌入式 GPU、车载平台）进行算子级裁剪**，未来可能出现更多 **硬件感知的 Transformer 变体**。  

---

#### 2️⃣ 多模态融合与视觉‑语言对齐

| 编号 | 题目 | 贡献要点 | 跨模态技术 | 评测数据 |
|------|------|----------|------------|----------|
| **4** | **Fast‑StrucTexT: An Efficient Hourglass Transformer with Modality‑guided Dynamic Token Merge for Document Understanding** | 在 **StrucTexT** 基础上加入 **Hourglass** 架构；设计 **Modality‑guided Dynamic Token Merging** 使模型在 **文字‑行‑段落** 多粒度上自适应剪枝；提出 **Symmetry Cross‑Attention (SCA)** 允许单模态作为 Query 与另一模态进行双向交叉注意。 | 文本 + 布局图像 (视觉+结构) | 在 FUNSD、SROIE、CORD 上达到 SOTA，推理速率提升约 1.9×。 |
| **9** | **RGB‑D And Thermal Sensor Fusion: A Systematic Literature Review** | 首次系统化梳理 **RGB‑D+热感** 融合的 **校准‑配准‑特征‑深度学习** 四大技术链；分类 3D 重建、分割、检测等应用；指出公开数据集稀缺是阻碍该方向的主要瓶颈。 | 深度 + 红外 + 彩色 | 综述本身不提供实验；提供未来数据集建设方向。 |
| **10** | **Few‑Shot Learning with Visual Distribution Calibration and Cross‑Modal Distribution Alignment** | ① **Selective Attack**：可学习适配器生成空间注意力图，对无关区域进行扰动，校准视觉特征分布。② **Cross‑Modal Distribution Alignment**：为每类构造 **Vision‑Language prototype**，使用 **Earth Mover’s Distance (EMD)**（上界）进行对齐。③ **数据增强**：图像 + 文本 Prompt 多样化。 | 图像 + 文本 (CLIP) | 在 11 个 Few‑Shot 基准上统一超越 SOTA。 |
| **11** | **Equivariant Multi‑Modality Image Fusion (EMMA)** | 提出 **等变自监督** 训练范式：利用自然成像对 **变换等变性** 约束；包括 **Fusion Module**、**Pseudo‑Sensing Module**、**Equivariant Fusion Module** 三部分，实现无标签 **红外‑可见 / 医疗影像** 融合。 | 多模态（红外/可见/医学） | 在 Infrared‑Visible、Medical 融合数据上取得 SOTA，并提升后续分割/检测效果。 |
| **17** | **CM‑MaskSD: Cross‑Modality Masked Self‑Distillation for Referring Image Segmentation** | 将 **CLIP** 的视觉‑语言对齐知识迁移至 RIS；通过 **Masked Multimodal Modeling + Self‑Distillation** 实现 **几乎无参数增加** 的细粒度图‑文对齐；主/自蒸馏分支权重共享。 | 图像 + 文本 (CLIP) | 在 RefCOCO / RefCOCO+ / G‑Ref 三数据集上刷新 SOTA。 |
| **45** | **Enhancing Vision‑Language Pre‑Training with Jointly Learned Questioner and Dense Captioner** | 提出 **JADE**：利用预训练多模态模型对 **CC3M** 自动生成 **VQA** 与 **Dense Caption** 三元组，形成 **CC3M‑QA‑DC** 大规模任务数据；多任务预训练显著提升 downstream VQA、Caption、检索等。 | 图像 + 文本 (CLIP) | 在 VQA、 Retrieval、Caption 多任务上均超过同等规模基线。 |
| **48** | **Any‑to‑Any Generation via Composable Diffusion (CoDi)** | 建立 **可组合的多模态 Diffusion** 框架，输入/输出均可为 **语言、图像、视频、音频** 任意组合；通过 **模态对齐**（在 Diffusion 过程里对齐）实现 **零样本跨模态生成**（如同步视频＋音频）。 | 多模态（文本/图像/视频/音频） | 在 Image、Text、Audio、Video 单模态基准均达到或接近 SOTA，且实现跨模态同步生成。 |
| **55** | **Inventing art styles with no artistic training data** | 两种 **无艺术数据的绘画风格生成**：① 通过 **艺术媒介的归纳偏置 + 重建损失** 实现抽象风格；② 通过 **自然图像作为“灵感”** 进行风格迁移。目标是 **避免侵犯人类艺术版权**。 | 图像 + 文本 (Diffusion) | 定性展示多样化新创作风格，未使用任何艺术图像。 |

**趋势解读**  
- **跨模态对齐的显式约束**（EMD、CLIP prototype、SCA）正逐步取代单纯的特征拼接，**对齐误差的可解释度提高**。  
- **自监督跨模态学习**（EMMA、CM‑MaskSD）利用 **等变性、mask‑
