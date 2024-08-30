# 2024-08-28 · cs.CV · Part 1/1

> 论文数：77 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑08‑28 cs.CV 每日研究动态报告  

**总览**  
当天共收录 77 篇计算机视觉（Computer Vision）论文，覆盖 **生成模型、3D 重建与点云、跨模态大语言模型、轻量化网络、机器人/感知数据集、异常/OOD 检测、医学影像、视觉‑语言问答、模型蒸馏与安全防御** 等多个热点方向。  
在这些工作中，可归纳出 **七大研究主题**，每个主题下面再细分若干子方向，并对代表性工作进行对比、亮点提炼与趋势判断。

---

## Ⅰ. 生成模型与文本‑图像对齐

| 编号 | 题目 | 核心贡献 | 创新点 |
|------|------|----------|--------|
| **1** | Hand1000: Generating Realistic Hands from Text with Only 1,000 Images | 首个只用 1k 手势图像训练即可生成解剖正确的手部图像的系统。 | 三阶段训练：① 手势识别模型提取姿态向量；② 融合姿态向量优化文本嵌入；③ 微调 Stable Diffusion；并提供首个手部专用 text‑to‑image 数据集。 |
| **35** | Defending Text-to-image Diffusion Models: Surprising Efficacy of Textual Perturbations Against Backdoor Attacks | 演示通过对输入文本的细微扰动即可削弱现有的后门攻击。 | 从 **文本嵌入空间** 与 **cross‑attention** 两个角度解释防御机理，提供简单、几乎无代价的防御方案。 |
| **55** | CoRe: Context‑Regularized Text Embedding Learning for Text‑to‑Image Personalization | 通过正则化概念在 CLIP 文本编码器中的上下文交互，实现概念保持与文本对齐的双重提升。 | **Context Regularization** 让概念嵌入在没有图像生成的情况下即可优化，兼作 test‑time 微调。 |
| **57** | DiffAge3D: Diffusion‑based 3D‑aware Face Aging | 首个将 **3D‑aware** 与 **diffusion** 结合的人脸老化模型，支持单张图片、姿态与年龄的独立控制。 | 使用预训练 3D‑GAN 生成的 3D‑aware Aging 数据集，无逆向过程；提出视角感知的 diffusion 目标。 |
| **28** | Merging and Splitting Diffusion Paths for Semantically Coherent Panoramas | 在 **joint diffusion** 框架中引入 **Merge‑Attend‑Diffuse** 操作，提升全景图的语义一致性。 | 通过 **自适应重编 self‑/cross‑attention** 在多路径合并后保持语义连贯，兼容多种预训练 diffusion 模型。 |
| **63** | Distribution Backtracking Builds A Faster Convergence Trajectory for Diffusion Distillation | 提出 **Distribution Backtracking Distillation (DisBack)**，利用教师模型的完整收敛轨迹加速学生模型学习。 | 两阶段：记录教师退化路径 → 让学生沿逆向轨迹回溯，显著提升 FID 及收敛速度。 |
| **53** | LLaVA‑MoD: Making LLaVA Tiny via MoE Knowledge Distillation | 将 **MoE** 融入小模型的语言部分，并采用 **mimic + DPO** 双阶段蒸馏，实现 2B 激活参数的模型在多个多模态基准上超越 7B 大模型。 | 关键在于 **Partial‑expert 激活** 与 **Preference Distillation**，实现“学生超越老师”。 |
| **68** | Eagle: Exploring The Design Space for Multimodal LLMs with Mixture of Encoders | 系统化探索 **多视觉编码器混合** 的设计空间，提出 **Pre‑Alignment** 统一视觉‑语言 token 空间。 | 实验表明 **直接拼接** 多视角特征即可匹配更复杂的混合策略，提供简洁高效的 MLLM 架构。 |
| **36** | MambaPlace: Text‑to‑Point‑Cloud Cross‑Modal Place Recognition with Attention Mamba Mechanisms | 将 **Mamba (state‑space) attention** 迁移到文本‑点云配准，提出 **TAM、PCM、CCAM** 三层跨模态对齐网络。 | 在 KITTI360Pose 上实现当前最优定位误差。 |

**共性**：大多数工作都在 **提升文本‑视觉对齐的精度/鲁棒性**，或 **通过轻量化/蒸馏** 将大模型移植到资源受限场景。  
**亮点差异**：  
- Hand1000 通过 **手势姿态向量** 改进文本对齐，突破小样本学习；  
- CoRe 与 Defending 分别从 **正向学习** 与 **负向防御** 两个方向强化文本嵌入；  
- DiffAge3D 与 Merging‑Attending‑Diffuse 将 **三维几何** 融入 diffusion，突破传统 2D 生成的局限。  

**趋势**：  
1. **高分辨率/3D 感知** 正逐步渗透到文本‑图像生成（Hand100k、DiffAge3D）；  
2. **轻量化/蒸馏**（LLaVA‑MoD、Eagle）成为部署关键；  
3. **安全防御**（Defending）与 **概念保持**（CoRe）同步提升模型可信度。

---

## Ⅱ. 3D 重建、点云感知与空间记忆

| 编号 | 题目 | 核心贡献 | 创新点 |
|------|------|----------|--------|
| **8** | Ray‑Distance Volume Rendering for Neural Scene Reconstruction | 用 **Signed Ray Distance Function (SRDF)** 替代 SDF 进行体渲染，提出 SRDF‑SDF 一致性损失与自监督可视性任务。 | 更符合相机视线的密度估计，提升室内重建与新视点合成质量。 |
| **16** | Geometry‑guided Feature Learning and Fusion for Indoor Scene Reconstruction | 在 **特征学习、特征融合、监督** 三层引入几何先验（view‑dependent、adaptive weight、3D‑normal consistency）。 | 在 ScanNet、7‑Scenes、TUM‑RGBD 上显著提升体素重建精度。 |
| **22** | RIDE: Boosting 3D Object Detection for LiDAR Point Clouds via Rotation‑Invariant Analysis | **Bi‑feature extractor** 同时输出 **object‑aware** 与 **rotation‑invariant** 特征，兼容一/二阶段 LiDAR 检测器。 | 在 KITTI、nuScenes 上分别提升 +5.6% mAP 与 53% 旋转鲁棒性。 |
| **44** | DQFormer: Towards Unified LiDAR Panoptic Segmentation with Decoupled Queries | **Decoupled Query Generator** 为 “thing” 与 “stuff” 生成不同 query； **Mask Decoder** 通过 masked cross‑attention 解码。 | 在 nuScenes、SemanticKITTI 中实现更高 panoptic AP，且查询冲突得到缓解。 |
| **43** | Multi‑view Pose Fusion for Occlusion‑Aware 3D Human Pose Estimation | 用 **绝对单目姿态** 生成 3D 骨架，在多视角下进行 **骨骼融合 + 长度约束** 优化。 | 在 Human3.6M‑Occluded 与真实协作工位上显著超过 SOTA。 |
| **69** | 3D Reconstruction with Spatial Memory (Spann3R) | 引入 **外部空间记忆** 来累积已观测点云，直接预测全局坐标系下的 point‑map。 | 摆脱传统的两阶段对齐（pairwise → global）并实现实时重建。 |
| **23** | μgat: Improving Single‑Page Document Parsing by Providing Multi‑Page Context | 将 **Nougat** 扩展为 **μgat**，在解析当前页时接入前后页上下文，实现跨页元素解析。 | 在 Regesta Pontificum Romanum 上提升跨页引用识别。 |
| **31** | DEAR: Depth‑Enhanced Action Recognition | 将 **深度估计** 与 RGB 特征并行流并融合，提升视频动作识别（Something‑Something V2）。 | 在基于 Side4Video & VideoMamba 的框架上取得显著 mAP 提升。 |
| **34** | Pixels to Prose: Understanding the art of Image Captioning | 综述全链路 **图像‑语言** 生成技术，从基础模型到最新 Transformer、Vision‑Language 对齐。 | 为后续 **HR‑Bench** 与 **LLM‑VQA** 提供理论背景。 |

**共性**：多数工作都在 **让几何信息进入深度网络的不同层级**（特征、融合、监督），并在 **噪声/旋转鲁棒性** 与 **多视角一致性** 上做改进。  
**亮点差异**：  
- Ray‑Distance 用 **光线条件** 重定义密度；  
- Geometry‑guided 通过 **三层几何引导** 实现整体提升；  
- RIDE 通过 **双向特征** 兼顾局部几何与全局不变性；  
- Spann3R 引入 **全局记忆**，摆脱 pairwise 对齐的限制。  

**趋势**：  
1. **几何先验全链路渗透**（从特征到监督）；  
2. **跨模态记忆/融合**（Spann3R、μgat）为大模型提供更长时空上下文；  
3. **旋转/遮挡鲁棒性** 成为 LiDAR 与人体姿态检测的关键评测维度。

---

## Ⅲ. 多模态大语言模型（MLLM）与评估

| 编号 | 题目 | 核心贡献 | 创新点 |
|------|------|----------|--------|
| **9**  | Kangaroo: A Powerful Video‑Language Model Supporting Long‑context Video Input | 构建 **大规模长视频** 语料库并采用 **Curriculum training**（分辨率＋帧数递增），实现 8B 参数模型在长视频基准上超越 10B+ 私有模型。 |
| **11** | Divide, Conquer and Combine: A Training‑Free Framework for High‑Resolution Image Perception in Multimodal LLMs | **HR‑Bench** 首次提供 4K/8K 图像评测； **DC²** 通过 **分块‑描述‑合并** 零训练提升 HR 视觉感知。 |
| **39** | A Survey on Evaluation of Multimodal Large Language Models | 系统梳理 **MLLM 评估维度**（感知、推理、可信度、领域专项），并对 **benchmark 体系** 进行统一划分。 |
| **68** | Eagle: Exploring The Design Space for Multimodal LLMs with Mixture of Encoders | 大规模实验验证 **多视觉编码器混合** 与 **Pre‑Alignment** 对 OCR、文档解析等任务的显著增益。 |
| **36** | MambaPlace (已列于生成方向) | 将 **Mamba** 结构化注意力用于 **文本‑点云** 跨模态定位，示范 LLM 在 **3D 空间** 任务的潜力。 |
| **41** | Visual Prompt Engineering for Vision Language Models in Radiology | 在放射学图像中嵌入 **视觉提示**（箭头、框），提升 CLIP‑zero‑shot 分类 AUROC + 0.185。 | 为 **视觉‑语言模型局部化** 提供实验依据。 |
| **42** | Object Detection for Vehicle Dashcams using Transformers | 基于 **DETR** 的车载摄像头检测系统，展示 transformer 在实时多场景检测的可行性。 |
| **45** | Mining Field Data for Tree Species Recognition at Scale | 利用 **预训练树木检测模型** 自动匹配航空影像与实地树种记录，实现大规模 **无人工标注** 的树种映射。 |
| **46** | SITransformer: Shared Information‑Guided Transformer for Extreme Multimodal Summarization | 引入 **共享信息过滤 + top‑k 选择** 的跨模态摘要框架，提升 XMSMO（极端多模态摘要）质量。 |
| **47** | Network transferability of adversarial patches in real‑time object detection | 实证大模型（更大网络）在 **对抗补丁** 上拥有更好迁移性，为安全评估提供基准。 |
| **64** | ClimDetect: A Benchmark Dataset for Climate Change Detection and Attribution | 首个 **气候变化检测** 大规模 benchmark，提供 **ViT** 在气象时空数据上的实验基线。 |
| **70** | ChartEye: A Deep Learning Framework for Chart Information Extraction | 端到端 **层级 ViT + YOLOv7 + SR‑GAN** 流水线，实现图表类型、文本角色分类及 OCR 增强。 |
| **73** | VLM4Bio: A Benchmark Dataset to Evaluate Pretrained Vision‑Language Models for Trait Discovery from Biological Images | 通过 **469K QA 对** 检测 12 种 SOTA VLM 在生物学特征提取上的零样本能力。 |
