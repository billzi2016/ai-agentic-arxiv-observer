# 2025-02-07 · cs.CV · Part 1/1

> 论文数：55 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑02‑07 cs.CV 每日研究动态报告  

**总览**  
本日共收录 55 篇计算机视觉（cs.CV）方向的最新预印本，内容涉及 **多模态大模型、3D 重建与渲染、视觉 Transformer（ViT）优化与安全、数据高效学习与自监督、医学/生物视觉以及视觉安全/伦理** 等多个热点。  
下面按主题进行归类，先概括每个热点的共性进展，再逐篇罗列核心贡献、技术要点、实验任务及应用场景，最后点评值得关注的趋势与潜在影响。

---

## 1. 热点方向及共性进展

| 热点方向 | 论文数量 | 主要技术趋势 |
|----------|----------|--------------|
| **多模态大模型·长文本/长视频** | 9（4、24、31、40、45、46、47、48、55） | ① 基于 **Transformer** 或 **Diffusion Transformer** 的跨模态对齐（如 **Long‑VITA、QLIP、FlashVideo、Goku、Hummingbird、AutoSketch**）<br>② 大规模长上下文处理（1 M token、4 K 帧）<br>③ 通过 **token‑level量化/自回归** 兼顾生成质量与计算效率 |
| **3D 场景重建、渲染与感知** | 11（5、13、18、20、28、31、32、43、44、54、57） | ① **Gaussian Splatting** 成为统一的几何/渲染表示（SC‑OmniGS、Auto‑Occ、GaussRender、Fillerbuster、AuraFusion360）<br>② 多传感器融合（RGB + Depth + Event）提升高帧率 3D 捕获（Sensor Fusion Splatting）<br>③ 自动标注与稀疏视图补全技术（PoI、Auto‑Occ、PoI‑based SCR）|
| **视觉 Transformer（ViT）量化、鲁棒性与轻量化** | 7（4、8、13、25、31、41、42） | ① **后训练量化（PTQ）** 通过低秩补偿、动态聚焦等手段显著降低权重量化误差（AIQViT）<br>② 通过 **神经元屏蔽** 与层级分析提升对抗鲁棒性（NeuroShield‑ViT）<br>③ **等价/对称网络**（Flopping）在保持 FLOPs 与参数数相当的前提下实现几何不变性 |
| **自监督 / 数据高效学习 / NAS** | 8（12、15、27、29、30、36、37、51） | ① 通过 **对比学习、颜色化、in‑painting** 为 capsule、医学图像提供更好预训练（Self‑Supervised Capsule）<br>② **无标签/无需训练的 NAS 代理**（基于 Fisher 信息的 Variance of Knowledge）<br>③ **信任感知数据蒸馏**（Trust‑Aware Diversion）以及 **自监督 conformal prediction** 在无真值条件下提供可靠不确定度 |
| **医学 & 生物视觉** | 7（10、22、26、34、51、53、58） | ① 专用 **跨模态 ViT**（SelaFD）针对雷达 HAR<br>② 大规模标注 **Whole‑Slide 图像 + 基因/生存信息**（SurGen）<br>③ **3D 医学 VLLM**（DCFormer）用分解卷积降低计算负担<br>④ **稀疏对比学习 & homeomorphism** 解决医学密集对比学习的 FP&N 问题 |
| **视觉安全、伦理与可解释** | 7（16、33、35、39、48、49、52） | ① **安全基准**（ELITE、ToxicBench）与 **文本‑图像有害内容检测**（Beautiful Images, Toxic Words）<br>③ **时间理解**（Lost in Time）暴露 MLLM 在时序视觉推理上的薄弱环节<br>④ **可解释故障检测**（Interpretable Failure Detection）通过概念级别信号降低误报率 |
| **特定任务的检测/分割创新** | 6（7、17、23、38、45、59） | ① **多分支/异构特征融合**（MHAF‑YOLO、MAFPN、GHFKS、RepHMS）提升小目标检测<br>② **层次递进关系建模**（LP‑DETR）改善 DETR 收敛速度<br>③ **增量语义分割**（IPSeg）通过图像后验对齐缓解语义漂移 |

> **整体趋势**：  
> 1. **跨模态 & 长上下文** 成为主流，模型架构更倾向统一的自回归或 diffusion‑Transformer，追求“一站式”视觉‑语言／视频任务。  
> 2. **几何信息的显式建模**（graph、Gaussian splatting、3D 卷积分解）在 3D 重建、遥感融合、医学影像中得到广泛采用。  
> 3. **轻量化 & 资源受限部署**（Flopping、轻量 VSR、LoRA‑composition、低秩量化）仍是工业落地的关键。  
> 4. **安全/鲁棒/可解释** 报告数量激增，反映社区对 **AI 生成内容（AIGC）安全** 与 **模型对抗鲁棒性** 的高度关注。  

以下对每篇论文进行 **细化解读**，按主题顺序列出。

---

## 2. 多模态大模型、长文本/长视频

| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验对象/任务 | 应用前景 |
|------|------|----------|----------|----------------|----------|
| **4** | **AIQViT: Architecture‑Informed Post‑Training Quantization for Vision Transformers** | 通过 **low‑rank compensation** 与 **dynamic focusing quantizer** 同时抑制权重与激活量化误差。 | ① 可学习的低秩权重补偿；② 对 post‑Softmax 激活做动态区间聚焦；③ 在 5 大视觉任务（分类、检测、实例分割、点云分类/分割）上均优于 SOTA PTQ。 | ViT 系列模型（包括图像、点云任务） | 大幅降低部署成本，适用于移动/边缘设备的 ViT 应用。 |
| **24** | **Goku: Flow Based Video Generative Foundation Models** | 首个 **joint image‑and‑video** 生成框架，基于 **Rectified Flow Transformer**，在 **GenEval**、**DPG‑Bench**、**VBench** 上创纪录。 | ① 大规模数据管线；② 流式建模统一图像/视频生成；③ 训练‑推理基础设施优化。 | 文本到图像/视频生成 | 为通用多模态生成模型提供参考基准，助力内容创作与虚拟现实。 |
| **31** | **GaussRender: Learning 3D Occupancy with Gaussian Rendering** | 将 **可微高斯 splatting** 用于 **投影一致性约束**，显著提升 3D 占用网格的表面定位精度（RayIoU）。 | ① 2D 投影监督；② 与现有 TPVFormer、SurroundOcc、Symphonies 无缝集成；③ 无推理改动。 | nuScenes、KITTI‑360 等自动驾驶占用预测 | 为自动驾驶感知提供更准确的 3D 语义占用图，降低感知误差。 |
| **45** | **Long‑VITA: Scaling Large Multi‑modal Models to 1 Million Tokens** | 通过 **多阶段长序列微调**、**上下文并行** 与 **logits‑masked LM head** 扩展到 **1 M token**，并在多模态短上下文基准保持领先。 | ① 17M 公共样本的训练数据；② 8 GPU 单机实现 **2×** 预填充加速与 **4×** 上下文扩展。 | 图像、视频、文本长序列理解 | 为需要长时间跨度视频/文档分析的行业（安防、媒体）提供可扩展基础模型。 |
| **46** | **QLIP: Text‑Aligned Visual Tokenization Unifies Auto‑Regressive Multimodal Understanding and Generation** | **二元球面量化** 自编码器同时兼顾 **高保真重建** 与 **语言对齐**，实现 LLaVA 与 LlamaGen 的“一站式”视觉‑语言前置。 | ① 动态平衡重建与对齐损失；② 两阶段大批量训练兼容重构内存瓶颈。 | 零样本图像分类、文本‑条件图像生成 | 为多模态大模型提供统一的视觉 tokenizer，降低跨模型迁移成本。 |
| **47** | **FlashVideo: Flowing Fidelity to Detail for Efficient High‑Resolution Video Generation** | **两阶段 DiT**：低分辨率提升文本‑视频对齐，高分辨率用 **flow‑matching** 细化细节，仅需少量 NFEs。 | ① 可在第一阶段预览并修改 Prompt；② 在第二阶段采用降解策略保证 ODE 平滑。 | Text‑to‑video（高分辨率） | 降低高分辨率视频生成的计算成本，促进商业化实时视频创作。 |
| **39** | **Hummingbird: High Fidelity Image Generation via Multimodal Context Alignment** | 首个 **多模态上下文对齐**（参考图+文本）生成器，融合 **全局语义奖励** 与 **细粒度一致性奖励**，在 **MME‑Perception、Bongard HOI** 上显著提升保真度。 | ① 多模态上下文评估器；② 保证场景属性与文本一致的同时保持多样性。 | 视觉问答、HOI 推理的图像生成 | 为 VQA、HOI 等需要场景信息的视觉任务提供更可信的合成数据。 |
| **55** | **AutoSketch: VLM‑assisted Style‑Aware Vector Sketch Completion** | 利用 **预训练 VLM** 自动抽取草图风格描述，结合 **diffusion prior** 与 **可执行风格代码** 完成风格一致的向量草图。 | ① 将自然语言风格映射到矢量笔画；② 通过 VLM 生成风格调节代码。 | 草图补全（多风格） | 在设计、教育、交互式绘图工具中实现智能草图延伸。 |

**小结**：这些工作显示 **Transformer / Diffusion** 已从单一模态扩展到 **跨模态长序列**，并通过 **高效量化、分层微调、两阶段生成** 兼顾 **算力/质量**，预示着“通用视觉‑语言生成”正进入可大规模部署阶段。

---

## 3. 3D 场景重建、渲染与感知

| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验对象/任务 | 应用前景 |
|------|------|----------|----------|----------------|----------|
| **5** | **High‑Speed Dynamic 3D Imaging with Sensor Fusion Splatting** | 首次 **RGB + Depth + Event** 三模态融合，统一 **可变形 3D Gaussian** 场景表示，实现微秒级动态捕捉。 | ① 高速运动下的联合优化；② 在低光、窄基线场景仍保持高渲染 fidelity。 | 合成与真实高速动态场景 | 机器人、航空动力学、进化生物学的高速 3D 捕获。 |
| **13** | **SC‑OmniGS: Self‑Calibrating Omnidirectional Gaussian Splatting** | 直接在球面上进行 **全局相机姿态校准 + 3D Gaussian 优化**，无需立方体映射，适配 **360° 相机** 大视角。 | ① 可微全景相机模型；② 加权球面光度损失统一内外参数优化。 | 360° 摄像头数据（噪声姿态、宽基线） | 全景 AR/VR、全景地图构建的统一重建方案。 |
| **20** | **PoI: A Filter to Extract Pixel of Interest from Novel Views for Scene Coordinate Regression** | 将 **3DGS + 单步 diffusion** 产生新视图，并用 **投影误差像素过滤** 保证 SCR 训练像素的可信度。 | ① 结构化噪声‑扩散细化；② 逐像素可信度筛选。 | 7Scenes、Cambridge Landmarks（定位） | 通过高质量合成视图提升基于像素的定位精度，促进 SLAM 数据增广。 |
| **28** | **AutoOcc: Automatic Open‑Ended Semantic Occupancy Annotation via Vision‑Language Guided Gaussian Splatting** | 将 **视觉‑语言模型注意力图** 与 **可微 Gaussian splatting** 融合，实现 **无人工标注** 的 3D 语义占用自动生成。 | ① 语义‑感知 Gaussian；② 累计 Gaussian→Voxel splatting。 | 静态与动态场景（室内/室外） | 大规模 3D 语义映射、自动驾驶、机器人感知的标注瓶颈突破。 |
| **43** | **Fillerbuster: Unified Generative Scene Completion Model for Casual Captures** | 采用 **多视图 latent diffusion transformer**，在 **未标定** 条件下同时恢复 **相机姿态** 与 **缺失视图**。 | ① 大规模输入帧上下文；② 统一的 inpainting + pose 推断。 | 多视图稀疏捕获数据集 | 为即时 3D 内容创作（AR/VR、数字孪生）提供“一键”补全工具。 |
| **44** | **AuraFusion360: Augmented Unseen Region Alignment for Reference‑based 360° Unbounded Scene Inpainting** | 基于 **Gaussian Splatting** 的 360° 场景修复，提出 **深度感知遮挡 mask**、**Zero‑shot 适应性深度扩散** 与 **SDEdit 细化** 三阶段方案。 | ① 参考图驱动的未见区域对齐；② 零样本深度点布置。 | 360° 无界场景（新数据集 360‑USID） | 360° 虚拟旅游、建筑可视化中的对象删除与空洞填补
