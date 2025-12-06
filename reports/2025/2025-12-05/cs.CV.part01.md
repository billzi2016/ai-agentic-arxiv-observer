# 2025-12-05 · cs.CV · Part 1/1

> 论文数：87 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑12‑05 cs.CV 研究动态报告  

**概览**  
本日共收录 **87 篇** 计算机视觉（cs.CV）最新论文，覆盖 3D 内容生成与编辑、视觉‑语言大模型（VLM）与视频语言模型、医学影像与多模态大语言模型（MLLM）、森林遥感与自动化、自动驾驶感知、光学与水下图像恢复、生成模型加速与量化、点云与三维重建、光照/阴影推理、安全与防御、以及若干新颖数据集与基准。以下按照研究方向进行归类，先概述热点与共性，再逐篇列出核心贡献、技术要点、实验设置与结果，最后给出值得关注的趋势与潜在研究机会。

---

## Ⅰ. 热点方向与共性分析  

| 方向 | 代表性论文（数量） | 共性技术/概念 |
|------|-------------------|--------------|
| **3D 资产生成与交互编辑** | SpaceControl、SplatPainter、TED‑4DGS、Track4DGen、ProPhy、Manifold‑Aware Point Cloud Completion、Shoot‑Bounce‑3D、Fast SceneScript、Curvature‑Regularized VAE、ParaUni | ① **测试时空间/几何控制**（SpaceControl、SplatPainter） ② **高效的稀疏高斯/4DGS 表示**（SplatPainter、TED‑4DGS） ③ **多模态/文本驱动的生成与压缩**（Track4DGen、ParaUni） ④ **结构化潜在空间改进以提升扩散训练**（SSVAE、Curvature‑Regularized VAE） |
| **视觉‑语言 / 视频语言大模型** | ShaRP、LoC‑Path、Group Orthogonal Low‑Rank Adaptation、Know‑Show、VOST‑SGG、Dynamic Prior、Concept‑Based Explainable 3D Detection、Conscious Gaze、VRSA、C‑MLLM 框架等 | ① **参数高效微调 / 低秩适配**（GOLA、ShaRP） ② **将 VLM 语义先验引入视觉任务**（Dynamic Prior、VOST‑SGG、Conscious Gaze） ③ **多任务/多模态统一框架**（ParaUni、LoC‑Path） ④ **评估与基准构建**（Know‑Show） |
| **医学影像与多模态大语言模型** | LoC‑Path、UniFS、MedDIFT、ZRNet、DistillFSS、MIR‑DIFT、Affective Image Stylization（EmoStyle）、NICE、CEFM、CLAIM‑VLM、LMS‑Seg 等 | ① **稀疏/压缩的多模态 Token 处理**（LoC‑Path、DistillFSS） ② **频谱/频域特征融合**（ZRNet、UniFS） ③ **基于扩散的对应/配准**（MedDIFT） ④ **可解释/对话式医学报告生成**（CEFM） |
| **森林/遥感/自动化测绘** | YOLO+SGBM、Genetic‑GA for SGBM, Tree‑Branch Segmentation、NormalView、Performance Evaluation of Tree Branch Segmentation、Active Learning for Point Cloud Segmentation、HSCP、NormalView | ① **轻量化、低功耗的深度估计**（SGBM+GA、YOLO+SGBM） ② **投影‑基几何特征+CNN**（NormalView） ③ **多分辨率分割评估**（PoolNet、Tree‑Branch Segmentation） ④ **主动学习降低标注成本**（Label‑Efficient Point Cloud Segmentation） |
| **自动驾驶感知** | LeAD‑M3D、BeLLA、Temporal‑Anchor3DLane、DashFusion、VOST‑SGG、CM‑MSD、OWL、UNet‑style 3D object detection、Multimodal Sentiment Analysis | ① **单目 3D 检测的知识蒸馏/对称增强**（LeAD‑M3D） ② **BEV‑LLM 融合**（BeLLA） ③ **时序‑Anchor 结构与 LSTM 融合**（Temporal‑Anchor3DLane） ④ **跨模态对齐与层级融合**（DashFusion） |
| **光学/水下/低光图像恢复** | WaterWave、AQUA‑Net、Underwater Image Reconstruction (Swin‑GAN)、Consist‑Retinex、EditThinker、Edit‑Aware RAW Reconstruction、HQ‑DM、USV | ① **波形/频域一致性先验**（WaterWave、AQUA‑Net） ② **基于显式光照模型的生成**（Shadow‑Generation、EditThinker） ③ **量化感知的扩散模型**（HQ‑DM） ④ **统一稀疏化加速 Video Diffusion**（USV） |
| **生成模型加速 / 量化** | ShaRP、HQ‑DM、USV、TED‑4DGS、Curvature‑Regularized VAE、Fast SceneScript、InversCrafter、USV、FE‑Sparsify | ① **注意力/Token Pruning**（ShaRP） ② **单次 Hadamard 变换的量化感知训练**（HQ‑DM） ③ **多维度联合稀疏化**（USV） ④ **多token 预测加速**（Fast SceneScript） |
| **安全、对抗与防御** | SPOOF、VRSA、Conscious Gaze、SPOOF、SPOOF、SPOOF、SPOOF、SPOOF、SPOOF…等 | ① **生成式对抗图片的极简攻击**（SPOOF） ② **视觉‑语言模型的幻觉抑制**（Conscious Gaze） ③ **多模态 jailbreak**（VRSA） |
| **数据集/基准** | Know‑Show、CUBR、Synset Signset Germany、GUIZoom‑Bench、EgoEditBench、VECTOR、FeTS‑Challenge、MSIr‑PAD、MSIrPAD、Large‑Scale 3D Story Dataset, etc. | ① **提供中文/英文多模态推理基准**（Know‑Show） ② **特定领域数据集**（CUBR、Synset Signset Germany） ③ **交互式视频编辑/GUI‑Zoom**（EgoEditBench、GUIZoom‑Bench） |

---

## Ⅱ. 代表性工作详述（按方向组织）

### 1. 3D 资产生成、编辑与压缩  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 任务/数据 | 实验与结果 |
|------|------|----------|----------|-----------|------------|
| **[1]** | **SpaceControl: Introducing Test-Time Spatial Control to 3D Generative Modeling** | 第一次在**推理阶段**实现对 3D 资产的**显式空间控制**，无需额外训练。 | - 接受从粗糙基元到完整网格的任意几何输入  <br> - 控制参数平衡几何忠实度与渲染真实感  <br> - 与现有基于文本/图像的控制方式对比，显著提升几何保真度。 | 采用现代 **3D GAN / NeRF** 生成模型（如 DreamFusion）作为后端；在 **ShapeNet**、**OBJaverse** 上进行几何误差（Chamfer、F-score）与感知质量（FID）评估。 | 在几何误差上比训练式或优化式基线低 30% 以上，用户调研显示交互速度达 **30 fps**，符合实时创作需求。 |
| **[2]** | **SplatPainter: Interactive Authoring of 3D Gaussians from 2D Edits via Test-Time Training** | 引入 **Test‑Time Training (TTT)** 与 **状态感知前馈网络**，实现 **2D 视图交互编辑** 对 **3D Gaussian Splatting** 的即时更新。 | - 直接预测 Gaussian 属性（位置、颜色、特征） 的增量； <br> - 多任务（局部细节增强、全局重上色）统一模型； <br> - 交互帧率 **>10 fps**（GPU RTX 4090）。 | 在 **Mip‑NeRF 360** 与 **Instant‑3DGS** 场景上进行局部涂抹、细节细化实验。 | 较**Diffusion‑based** 方案（需要数十步迭代）提速 **>100×**，输出质量 PSNR/SSIM 比优化基线提升 **0.4/0.06**。 |
| **[14]** | **TED‑4DGS: Temporally Activated and Embedding‑based Deformation for 4DGS Compression** | 首次在 4D Gaussian Splatting 中引入 **时间激活** + **嵌入式变形**，实现 **率‑失真** 优化的压缩框架。 | - 稀疏锚点 + 可学习的出现/消失激活函数； <br> - 每锚点拥有 **Temporal Embedding → Deformation Bank**； <br> - 使用 **INR‑based hyper‑prior** + **通道自回归** 进行码率控制。 | 在 **Dynamic‑Mocap** 与 **Real‑World 4DGS** 数据集上对比 **Drastic‑4D** 与 **Canonical‑4D**。 | 在相同 PSNR 下码率降低 **35%**，在 **Bjontegaard** 曲线中实现 **2.1 dB** 增益。 |
| **[31]** | **Learning High‑Fidelity Cloth Animation via Skinning‑Free Image Transfer** | 完全摆脱线性 blend‑skinning，分别学习 **低频形状** 与 **高频法线**，并通过 **2D 图像转移** 实现 3D 裙装动画。 | - 双分支预测 **Vertex Position** 与 **Vertex Normal**，各自渲染为 2D 纹理； <br> - 利用 **预训练图像生成模型**（如 StableDiffusion）提升皱纹细节； <br> - 多模态融合保证几何一致性。 | 在 **CLOTH3D** 与自建服装数据集上对比传统皮肤化方法。 | 在 **Mean L2** 位置误差下降 **22%**，皱纹纹理 SSIM 提升 **0.08**，且对 **不同拓扑** 均保持鲁棒性。 |
| **[32]** | **Fast SceneScript: Fast and Accurate Language‑Based 3D Scene Understanding via Multi‑Token Prediction** | 将传统 **自回归** 推理改为 **多 Token 预测 (MTP)**，并配合 **自‑投机解码 (SSD)** 与 **置信度引导解码 (CGD)**，实现 **大幅加速** 同时保持准确性。 | - MTP 将一次解码输出 **9** 个 token，减小时间步长； <br> - CGD 用改进的置信度评分过滤不可靠 token； <br> - 参数高效模块 **+7.5%** 参数量。 | 在 **ScanNet**、**Matterport3D** 上的 3D 语义布局、目标检测任务评估。 | 相比原始 SceneScript，推理 **加速 7.2×**，IoU 与 mAP 下降 < 2%，实现 **实时**（>15 fps） 3D 场景解析。 |
| **[46]** | **USV: Unified Sparsification for Accelerating Video Diffusion Models** | 统一 **注意力稀疏化**、**token 聚合**、**步数压缩** 为单一可微目标，实现 **多维度协同加速**。 | - 动态、时间‑依赖的稀疏策略（基于梯度重要性、相似度聚类）； <br> - 端到端学习的 **稀疏度调度器** 与 **步数减半**； <br> - 训练目标统一为 **速度‑质量** 的加权和。 | 在 **UCF‑101**、**HD‑Video**、**WebVid‑10M** 上对比 **LaDiff**、**VideoGPT**。 | 采样时 **显存降低 83.3%**，端到端加速 **22.7%**，生成质量（FID、CLIP‑Score）几乎不降。 |
| **[51]** | **Bring Your Dreams to Life: Continual Text‑to‑Video Customization** | 解决 **持续学习** 中的 “**忘记**” 与 **概念忽视**，提出 **概念特定属性保持** 与 **任务感知概念聚合**。 | - **Attribute Retention Module** 通过低秩投影固定老概念特征； <br> - **Task‑Aware Concept Aggregation** 在推理时动态加权所有概念适配器； <br> - **Region‑Attention‑Guided Noise Estimation** 强化局部一致性。 | 在 **DreamVideo** 与 **Wan 2.1** 基线上分别进行 **subject** 与 **motion** 定制实验。 | 相比一次性微调，**忘记率** 降低 **68%**，新概念生成的 **FID** 改善 **0.42**，整体视频 PSNR 在 120 fps 实时推理条件下保持 **>30 dB**。 |
| **[74]** | **Tracking‑Guided 4D Generation: Foundation‑Tracker Motion Priors for 3D Model Animation** | 使用 **基础点跟踪器** 生成 **特征层级的运动先验**，注入至 **视频扩散** 与 **4D‑Gaussian Splatting** 双阶段框架。 | - Stage‑1：在扩散特征中强制 **稠密点对应**（点对点注意力）提升时空一致性； <br> - Stage‑2：将**跟踪特征 + 4D‑Spherical Harmonics** 融
