# 2025-10-14 · cs.CV · Part 1/1

> 论文数：97 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑10‑14 计算机视觉 (cs.CV) 当日研究动态报告  
（共 97 篇论文）**  

---  

## 一、总体趋势概览  

| 方向 | 论文数量（约） | 关键技术 | 研究重点 |
|------|---------------|----------|----------|
| **Diffusion / 生成模型在视频/图像编辑、超分、重建中的应用** | 12 | Diffusion‑Transformer (DiT)、LoRA、Mask‑CFG、统一‑Transformer、流模型 | 运动保持编辑、长时序生成、跨模态控制、效率提升 |
| **几何先验驱动的 3D 重建与 Gaussian Splatting** | 13 | Geometry‑Guided Gaussian Splatting、Prior‑guided visibility masks、优先级‑自适应 Pruning | 高质量几何恢复、未观测区域补全、实时渲染、动态场景 |
| **大规模/多模态数据集与基准的发布** | 9 | 3D 场景/室内布局、旧照片、航拍多光谱 MOT、脊柱 VQA、艺术 VQA、Logo 幻觉检测 | 为 LLM、LLM‑视觉、跨域学习提供高质量标注 |
| **跨域 / 连续适应与增量学习** | 8 | Domain Adaptation、Continual Test‑Time Adaptation、Federated Unsupervised Generalization、Parallel Adapters | 处理数据分布漂移、无标注增量、低通信开销 |
| **视觉‑语言 / 多模态 LLM 评估、蒸馏与解释** | 7 | Attention‑Distillation、Compositional Reasoning、Vision‑Language Prompting、自监督推理 | 提升视觉感知、降低计算、增强可靠性 |
| **专用任务的轻量高效网络** | 7 | Edge‑Guided Restormer、Adaptive Dual‑network、Lightweight Encoder、Mamba、State‑Space Prompting | 移动端解码、实时去模糊、低功耗姿态估计 |
| **图像/视频质量提升（去噪、去模糊、老照片）** | 6 | Self‑Supervised Selective‑Guided Diffusion、Cross‑Frequency Consistency、Condition Flow Matching | 老照片恢复、真实场景去噪、实时去模糊 |
| **其他（安全、隐私、医学、交互）** | 4 | Sentinel 图像、Meta‑Captioner、Federated HUG、深度注意力子采样 | 数据防盗、跨语言 3D 场景生成、低成本医学报告、分布感知子采样 |

> **核心趋势**  
1. **Diffusion 体系化**：从单帧图像扩散向 **长视频、音频驱动、多人动画** 跨模态扩展，辅以 **LoRA、Mask‑CFG、奖励反馈** 等轻量化微调手段，实现“高质量+低成本”。  
2. **几何先验与 Gaussian Splatting**：大量工作把 **精确几何（深度、平面约束）** 融入 **3‑D Gaussian Splatting**，显著提升未观测区域的一致性，同时通过 **优先级自适应 pruning、动态不确定性估计** 把渲染速度推向 300+ FPS，满足实时驾驶/AR 场景。  
3. **大模型驱动的数据垂直化**：发布 **IL3D、VintageFace、SpineBench、VQArt‑Bench、MMOT、HoneyBee** 等专业化基准，推动 **LLM / MLLM** 在特定行业（室内布局、医学、航拍、艺术）上的深度适配。  
4. **跨域/增量学习与联邦**：通过 **Adapter‑Parallel、最小偏差聚合、动态标签分布控制** 等手段，在 **无标注、异构、长尾** 环境下实现 **高效增量** 与 **分布鲁棒**。  
5. **安全与隐私**：**ImageSentinel** 通过“哨兵图像 + 检索密钥”实现对 RAIG（检索增强生成）系统的防盗；**MS‑GAGA** 与 **MS‑GAGA** 等对抗攻击进一步完善生成模型安全评估。  

---  

## 二、热点方向细分与代表性工作  

### 1. Diffusion / 生成模型在视频/图像编辑与超分  
| 编号 | 题目 | 核心贡献 | 方法亮点 | 适用场景 |
|------|------|----------|----------|----------|
| **[2] VIDMP3** | Video Editing by Representing Motion with Pose and Position Priors | 通过 **姿态+位置先验** 学习统一的运动表示，实现结构/语义灵活的运动保持编辑 | 1）Pose/Position 先验驱动的时空嵌入 2）对比 SOTA 质量与一致性 | 创意视频剪辑、影视特效 |
| **[4] Playmate2** | Training‑Free Multi‑Character Audio‑Driven Animation via Diffusion Transformer with Reward Feedback | 首个 **训练‑free** 多角色音频驱动动画框架；引入 **LoRA‑based 参数冻结 + Reward‑Feedback** 细化口型与全身运动 | 1）位置偏移推理保证长时序连贯 2）Mask‑CFG 实现多角色同步，无需专用数据集 | 虚拟主播、游戏角色、AR 交互 |
| **[24] BIGFix** | Bidirectional Image Generation with Token Fixing | 在 **自回归/多‑token 预测** 中加入 **随机 token 注入 + 修复机制**，显著提升并行生成质量 | 1）训练阶段随机噪声 token 增强鲁棒 2）采样阶段循环“修正”避免结构冲突 | 高速图像/视频生成（实时应用） |
| **[64] FlashVSR** | Towards Real‑Time Diffusion‑Based Streaming Video Super‑Resolution | **一‑步流式** Diffusion 框架，结合 **三阶段蒸馏 + 稀疏局部注意力 + 轻量解码器**，实现 17 FPS 超高分辨率 (768×1408) | 1）流水线蒸馏降低采样步数 2）稀疏注意力削减计算 | 视频流媒体、直播超分、AR‑VR |
| **[53] There is No VAE** | End‑to‑End Pixel‑Space Generative Modeling via Self‑Supervised Pre‑training | 两阶段：**自监督 encoder 预训练 + 随机初始化 decoder 端到端微调**，在 **Pixel‑Space Diffusion** 达到 ImageNet FID 1.58（显著优于 VAE‑based） | 1）无需 VAE 编码器 2）训练效率提升 8.75× | 高分辨率像素生成、艺术创作 |
| **[52] LayerSync** | Self‑aligning Intermediate Layers for Diffusion | **内部层自监督对齐**：高层语义表示指导低层，提高生成质量且无额外参数 | 1）自动寻找最语义丰富层 2）通用跨模态（音频、视频） | 通用 Diffusion 加速与质量提升 |
| **[55] WaterFlow** | Explicit Physics‑Prior Rectified Flow for Underwater Saliency Mask Generation | 将 **水下成像物理模型** 融入 **Rectified Flow**，提升显著性检测精度 | 1）显式光学先验 2）时序建模 | 海底探测、潜水机器人 |
| **[56] Zero‑Shot CFC** | Fast Real‑World Image Denoising based on Cross‑Frequency Consistency | 利用 **跨频带纹理一致性** 设计轻量网络，实现 **单图零样本** 去噪，避免噪声假设 | 1）无噪声分布假设 2）极简网络 | 现场摄像、移动端去噪 |
| **[57] On the Use of Hierarchical Vision Foundation Models for Low‑Cost Human Mesh Recovery and Pose Estimation** | 使用层次化视觉基础模型的轻量 HMR / HPE | 只采用 **前两/三层特征** 并通过 **LoRA 正交适配**，在计算受限设备上实现与全模型相当的姿态/网格恢复 | 1）特征分层使用 2）高效 LoRA 适配 | 移动端 AR、可穿戴设备 |
| **[62] Beyond Seeing** | Evaluating Multimodal LLMs on Tool‑Enabled Image Perception, Transformation, and Reasoning | 首个 **VisualToolBench** 基准，评估 LLM 在 **图像编辑/工具使用** 场景下的思考‑与‑图像能力 | 1）603 单轮 + 601 多轮任务 2）评估工具交互能力 | LLM‑机器人、智能助手 |

> **趋势解读**：  
- **跨模态控制**（音频→动画、姿态→图像）正逐步从 **“后处理”** 向 **“生成过程内嵌”** 迁移。  
- **轻量微调**（LoRA、Mask‑CFG、Reward‑Feedback）成为高质量生成的标准做法，兼顾 **成本‑质量‑可扩展**。  
- **实时/流式** 需求推动 **一‑步蒸馏、稀疏注意力、低参数解码** 等技术突破，已接近 30 FPS 级别的实用部署。

### 2. Geometry‑Guided 3D Reconstruction & Gaussian Splatting  

| 编号 | 题目 | 关键创新 | 代表性实验/数据集 | 影响 |
|------|------|----------|-------------------|------|
| **[7] G4Splat** | Geometry‑Guided Gaussian Splatting with Generative Prior | 将 **平面结构** 用于生成 **度量尺度深度**，贯穿整个生成管线（可见性 mask、视图选择、视频 Diffusion） | Replica、ScanNet++、DeepBlending、Mip‑NeRF 360 | 把 **几何监督** 前置到 **生成‑inpainting**，显著提升未观测区域的形状/外观 |
| **[17] UniGS** | Unified Geometry‑Aware Gaussian Splatting for Multimodal Rendering | **可微分光栅化** 同时输出 RGB、Depth、Normal、Semantic；引入 **解析梯度** 直接优化高斯旋转/尺度 | 广泛公示的多模态数据 (JPEG‑SLAM) | 为 **多模态感知**（深度+语义）提供统一表示 |
| **[31] PAGS** | Priority‑Adaptive Gaussian Splatting for Dynamic Driving Scenes | **语义‑导向 Pruning + Depth 预遍历**，把安全关键对象保留，显著加速渲染 >350 FPS | Waymo、KITTI | 为 **自动驾驶仿真** 提供低延迟高保真重建 |
| **[45] BSGS** | Bi‑Stage 3D Gaussian Splatting for Camera Motion Deblurring | 两阶段：**相机位姿粗优化 → 全局刚性变换细化**；引入 **子帧梯度聚合** 与 **动态阈值** 防止噪声激活 | 各类运动模糊实拍 | 把 **相机运动估计** 与 **Gaussian Splatting** 结合，解决实际拍摄模糊 |
| **[71] Uncertainty Matters in Dynamic Gaussian Splatting** | USplat4D | **不确定性感知**：为每个高斯估计时间‑空间可观测度，构建 **spatio‑temporal graph** 引导优化 | 多套真实/合成动态场景 | 解决 **遮挡/稀视** 导致的漂移问题 |
| **[68] Voronoi‑Assisted Diffusion** | Computing Unsigned Distance Fields from Unoriented Points | **Voronoi‑引导的双向法线分配 + 扩散**，实现 **网络‑FREE** UDF 计算，兼容开放/非流形几何 | 各类点云（watertight、开口） | 为 **几何先验生成** 奠定理论基础 |
| **[38] Scene Coordinate Reconstruction Priors** | 通过 3‑D 点云 Diffusion 提供场景坐标先验 | 用 **点云 Diffusion** 学习 **合理的场景坐标分布**，在 SCR 训练中注入先验，提高相机定位与新视图合成 | Indoor 3 套数据 | 让 **深度学习几何** 与 **传统 SfM** 更好融合 |
| **[46] Voronoi‑Assisted Diffusion** *(重复，已在 71 中列出)* |  |  |  |  |
| **[65] SPORTS** | Simultaneous Panoptic Odometry, Rendering, Tracking and Segmentation | 将 **视频全景分割 + VO + 渲染** 融为统一迭代框架；采用 **自适应注意力几何融合** 与 **后匹配** 提升动态对象跟踪 | 多公共数据集 | **全栈感知** 示例，适用于 **Embodied AI** |

> **趋势解读**  
- **几何先验 + 生成先验** 的双向结合（G4Splat、UniGS）已成为 **3‑D 重建** 的新范式，可在 **单视图/无位姿** 情况下保持高几何一致性。  
- **不确定性、优先级感知** 与 **动态 pruned** 正在解决 **动态场景** 与 **实时渲染** 的根本瓶颈，显著提升自动驾驶、AR/VR 的可用性。  
- **可微分光栅化** 与 **多模态渲染**（深度、法线、语义）让 **单一网络** 同时提供感知与渲染，促进 **感知‑决策‑渲染** 的闭环。

### 3. 大规模
