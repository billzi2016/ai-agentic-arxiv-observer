# 2022-06-22 · cs.CV · Part 1/1

> 论文数：41 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022‑06‑22 cs.CV 每日研究动态报告**  
（共 41 篇论文，按照研究主题归类并逐篇阐释核心贡献、方法亮点和实验结果，兼顾非专业读者的理解）

---

## 一、热点方向概览

| 方向 | 主要研究议题 | 代表性工作（本日） |
|------|--------------|-------------------|
| **图像/视频恢复与去噪** | 雨幕/雨积、阴影、光流约束的帧插值、盲面部恢复 | 1、17、13、35 |
| **生成模型与大规模文本‑图像合成** | 高分辨率、内容丰富的文本‑图像生成、艺术风格迁移 | 2、41 |
| **对抗攻击与安全** | 黑盒攻击、纹理平滑、无检测器的目标消失 | 3、21、22 |
| **视觉与大脑的语义对齐** | 用功能磁共振 (fMRI) 将 ANN 与人脑视觉语义耦合 | 4 |
| **工业/远程感知与缺陷检测** | 纹理表面缺陷、玻璃检测、森林砍伐监测、道路分割 | 5、34、6、40 |
| **三维/几何感知** | 隐式表面表示、极坐标 3D 检测、全景深度估计、光学流正则化 | 12、19、37、13 |
| **多模态检索与跨模态学习** | 文本驱动的车辆检索、跨语言检索、主动说话人检测、视频检索 | 11、23、24、25、29、16 |
| **医学影像与病灶分析** | 病理切片 MIL、手术场景 VQA | 10、25 |
| **姿态与行为理解** | 多人姿态、轨迹预测、动作预判、行人姿势、步态识别 | 14、15、9、26、20 |
| **自动驾驶与交通感知** | 场景交互 Transformer、极坐标 DETR、玻璃障碍检测 | 15、19、34 |
| **数据集与基准建设** | HDR 立体多曝光、ArtBench、RGB‑D 玻璃检测、360V、AR/VR HDR  数据 | 27、38、34、37 |
| **解释性与鲁棒性** | 稀疏网络鲁棒性、特征重要性监督、可解释艺术检索 | 18、32、28 |
| **迁移学习/域适应** | OT + MixUp 对噪声标签的鲁棒对齐 | 30 |
| **证据可验证的姿态/定位** | 可证实的 3D Pose、证书学习 | 33 |
| **其他前沿** | 视觉语言大模型、Transformer 在表面检测、GAN 用于活体攻击检测等 | 2、31、39、7、8 |

> **总体趋势**：  
> 1. **跨模态大模型**（如 Parti、ProtoCLIP）通过扩大模型规模/数据规模显著提升零样本能力。  
> 2. **真实数据驱动**：从合成到真实（雨幕、玻璃、HDR、森林）数据集的构建成为提升方法可信度的关键。  
> 3. **可解释/安全并重**：对抗攻击、特征重要性监督、可证实姿态估计等方向聚焦于“模型可解释、输出可验证”。  
> 4. **轻量化与边缘部署**：FMR‑Net、极坐标 DETR、超像素‑CNN+CRF 等工作针对边缘计算/实时要求做了深入优化。  

---

## 二、代表性工作详解

### 1. 图像/视频恢复与去噪

| 编号 | 题目 | 关键贡献 & 方法 | 任务场景 | 数据/实验 | 亮点解读 |
|------|------|----------------|----------|-----------|----------|
| **1** | **Not Just Streaks: Towards Ground Truth for Single Image Deraining** | - 收集了首个真实雨天 → 干净图像 **配对** 数据集（控制非雨变化）。 <br>- 提出 **rain‑robust loss**，在配对训练中最小化雨前后差异。 <br>- 同时提供量化评估基准。 | 单幅雨天图像去雨（雨条纹 + 雨积）。 | 真实世界多场景雨图/干净图对，广泛实验表明在真实雨图上超越所有合成训练的 SOTA。 | 为雨天去雾领域拆除了“合成‑真实”壁垒，使得以后方法可直接在真实数据上比较。 |
| **17** | **SpA‑Former: Transformer image shadow detection and removal via spatial attention** | - 单阶段 **Transformer + 两轮空间注意** 网络，直接学习阴影→无阴影映射。 <br>- 采用 **Joint Fourier Transform Residual Blocks** 与 **Two‑wheel joint spatial attention** 进行频域/空间特征融合。 | 单幅图像阴影去除（需兼容不同语义区域阴影）。 | 在公开阴影数据集上实现 **实时** 处理并取得领先的 PSNR/SSIM。 | 把传统的 “检测+去除” 两步合并为一体，显著简化流水线并提升速度。 |
| **13** | **Optical Flow Regularization of Implicit Neural Representations for Video Frame Interpolation** | - 将 **INR** 的导数约束到 **光流约束方程**，实现帧间运动一致性。 <br>- **无需额外训练数据**，仅依赖目标视频本身的光流。 | 视频帧插值（中等运动范围）。 | 在多个基准（如 VFI datasets）上实现 SOTA，且对网络宽度的需求大幅降低。 | 把隐式神经场的“微分能力”用于传统光流约束，打开了 INR 在视频压缩/插值的潜力。 |
| **35** | **Towards Robust Blind Face Restoration with Codebook Lookup Transformer** | - 将盲面部恢复表述为 **离散码本查询** 任务。 <br>- **CodeFormer**（Transformer）负责从低质量输入预测码本索引；<br>- **可控特征变换模块** 用于在保真度与视觉质量之间平衡。 | 人脸低质量（噪声、模糊）到高质量恢复。 | 在多种真实/合成降质数据上显著超越当前最强方法，在感知质量 (LPIPS) 与保真度 (PSNR) 双向提升。 | 用一个“离散先验”大幅降低盲恢复的不确定性，展示了 **代码本 + Transformer** 的强大组合。 |
| **12** | **KiloNeuS: A Versatile Neural Implicit Surface Representation for Real-Time Rendering** | - 将 **Signed Distance Function (SDF)** 隐式表面划分为 **上千小 MLP**，每个负责局部空间。 <br>- 通过 **GPU‑in‑shader** 神经推理实现 **46 FPS** 实时渲染。 | 任意视角的 3D 场景渲染（需要表面法线、全局光照）。 | 与单 MLP 版本相比在几何保真度与渲染速度上均取得优势。 | 开创了 **分块神经网络 + 实时光线投射** 的组合，为实时神经渲染奠定基础。 |
| **19** | **Polar Parametrization for Vision-based Surround-View 3D Detection** | - 将 3D 目标位置、速度等全部 **极坐标** 表示，利用四周摄像头的对称性做 **归纳偏置**。 <br>- 基于此提出 **PolarDETR**（Transformer 检测器）。 | 多目环视摄像头的 3D 目标检测与追踪（自动驾驶）。 | 在 **nuScenes** 上获得 **AP/AR** 双榜首，且推理速度满足车规要求。 | 极坐标参数化显式把“视角对称”嵌入模型，极大提升了环视系统的学习效率。 |

### 2. 生成模型与大规模文本‑图像合成

| 编号 | 题目 | 关键贡献 & 方法 | 任务场景 | 数据/实验 | 亮点解读 |
|------|------|----------------|----------|-----------|----------|
| **2** | **Scaling Autoregressive Models for Content‑Rich Text‑to‑Image Generation** (Parti) | - 将文本‑图像生成视为 **seq2seq**（文本 → 图像离散 token）任务。 <br>- 使用 **ViT‑VQGAN** 进行图像离散化。 <br>- 将 **Transformer 编码‑解码器** 扩展至 **20B 参数**，实现 **zero‑shot FID 7.23**、**finetune FID 3.22**（MS‑COCO）。 | 生成高保真、复杂场景的图像（需要世界知识）。 | 在 **Localized Narratives**、**PartiPrompts** 两大新基准上均领先。 | 证明 **大规模自回归模型** 同样能够在图像领域复制语言模型的 scaling law，开启 “文本到图像” 的新纪元。 |
| **41** | **A Fast Text‑Driven Approach for Generating Artistic Content** | - 完整流水线：**文本 → 多风格艺术图像 → 超分辨率细化**。 <br>- 通过 **艺术超分辨率模块** 注入画家特有的纹理/笔触。 | 为创意艺术家提供 **可控、快速** 的文本驱动艺术生成工具。 | 虽未给出公开数值，但展示了**风格多样性**与 **生成速度** 明显提升。 | 将 **文本指令 + 超分辨率** 结合，突破了传统风格迁移“一张风格图” 的限制。 |

### 3. 对抗攻击与安全

| 编号 | 题目 | 关键贡献 & 方法 | 任务场景 | 实验结果 | 亮点解读 |
|------|------|----------------|----------|----------|----------|
| **3** | **SSMI: How to Make Objects of Interest Disappear without Accessing Object Detectors?** | - 采用 **语义分割** 定位目标，再用 **背景像素替换**（局部邻域）形成 **难以被肉眼察觉** 的扰动。 <br>- 通过 **模型逆向** 重建机器可识别的对抗图像。 | 黑盒目标检测器的攻击，使目标在检测结果中“消失”。 | 与同类攻击相比 **标签新增率 +16%**，**mAP 下降 36%**。 | 证明即使不直接访问检测模型，**语义分割 + 背景替换** 也能高效实现攻击。 |
| **21** | **AdvSmo: Black‑box Adversarial Attack by Smoothing Linear Structure of Texture** | - 用 **Gabor 滤波** 对输入纹理进行 **线性结构平滑**，生成对抗样本。 <br>- 设计 **imperceptibility‑success trade‑off** 约束，实现高度转移性。 | 黑盒攻击（无模型内部信息）且需规避防御。 | 在 CIFAR‑10、Tiny‑ImageNet 上的 **平均成功率** 分别比最强基线提升 **9% / 16%**。 | 通过 **纹理平滑** 而非梯度扰动，实现了更强的 **跨模型转移** 与 **隐蔽性**。 |
| **22** | **Identity Documents Authentication based on Forgery Detection of Guilloche Pattern** | - 两阶段：① **CNN 提取特征**，学习文档间相似性；② **相似度度量** 判断真伪，聚焦 **Guilloche 防伪纹理**。 | 移动/在线身份认证（护照、驾驶证等）。 | 在 **MIDV‑2020** 数据集上显著提升鉴别率（细节未给出，但强调“高辨识度”）。 | 首次系统化利用 **复杂防伪纹理** 进行文档真伪判别，为数字身份安全提供新思路。 |

### 4. 视觉与大脑的语义对齐

| 编号 | 题目 | 关键贡献 & 方法 | 实验对象 | 关键发现 |
|------|------|----------------|----------|----------|
| **4** | **Coupling Visual Semantics of Artificial Neural Networks and Human Brain Function via Synchronized Activations** | - 提出 **Sync‑ACT** 框架，用 **自然电影 nfMRI** 数据同步 ANN 与人脑功能网络（FBN）激活。 <br>- 通过 **同步激活** 为 CNN 神经元赋予 **生物学解释**。 | 两套公开电影观看 nfMRI 数据集 + 多种 CNN（ResNet、VGG 等）。 | (a) ANN 与 FBN 的视觉语义显著相关； (b) 语义相似度与 **分类性能** 正相关。 | 为 **脑‑机协同 AI** 提供了首批量化、可量化的耦合方法，暗示未来 **脑启发** 的网络设计有理论依据。 |

### 5. 工业/远程感知与缺陷检测

| 编号 | 题目 | 方法概述 | 应用场景 | 实验与结果 |
|------|------|----------|----------|------------|
| **5** | **A Feature Memory Rearrangement Network for Visual Inspection of Textured Surface Defects** | - **无监督** 异常检测框架：<br>1) 多尺度编码 → 2) **CMFM**（对比学习记忆特征）构建 **normal feature bank**；<br>3) **GFRM** 抑制残余缺陷的重建；4) 解码恢复背景。<br>- 两阶段训练＋多模态噪声鲁棒定位。 | 纹理表面（织物、金属）缺陷检测，适用于 **边‑云协同** 生产线。 | 在公开纹理缺陷基准上实现 **SOTA**，并在边缘部署实验中表现稳健。 |
| **34** | **Leveraging RGB‑D Data with Cross‑Modal Context Mining for Glass Surface Detection** | - 首个 **RGB‑D 玻璃检测** 数据集 **RGB‑D GSD**（3,009 对图像）。 <br>- 双模块：① **CCM**（跨模态上下文挖掘）学习 RGB 与深度的互补特征；② **DAA**（缺深注意）专注深度缺失区域。 | 自动驾驶 / 机器人在玻璃建筑环境的碰撞规避。 | 在该数据集上显著超越仅 RGB 方法，验证 **深度缺失** 是强有效信号。 |
| **6** | **MultiEarth 2022 Deforestation Challenge – ForestGump** | - 融合 **Sentinel‑1 (SAR)**、**Sentinel‑2**、**Landsat‑8** 多光谱/雷达通道，使用 **UNet** 进行像素级森林砍伐分割。 | 亚马逊地区大尺度森林砍伐监测（气候 / 生物多样性影响）。 | 在挑战官方验证集上取得 **高准确率**，证明 **光学+SAR 融合** 能克服天气限制。 |
| **40** | **Efficient fine‑grained road segmentation using superpixel‑based CNN and CRF models** | - 将图像先划分为 **不规则超像素**，显著压缩 CNN 输入尺寸。 <br>- 在超像素边界处加入 **CRF** 精细化，兼顾 **速度 vs. 精度**。 | ADAS 级别道路分割（实时需求）。 | 在 **KITTI road** 基准上达到接近最优 **mIoU**，且推理时间满足 **实时**（< 30 ms）。 |

### 6. 三维/几何感知

| 编号 | 题目
