# 2025-03-24 · cs.CV · Part 1/1

> 论文数：158 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑03‑24 计算机视觉（cs.CV）每日研究动态报告**  
（共 158 篇 arXiv 论文，全部基于标题＋摘要进行客观提炼，未加入任何未出现的信息）

---

## Ⅰ. 热点方向概览

| 方向 | 代表性子主题 | 关键技术/概念 | 主要贡献 |
|------|-------------|--------------|----------|
| **3D 形状与几何** | 形状对应、点云压缩、Gaussian Splatting、神经辐射场、纹理/材质生成 | Surface‑aware embedding、Space‑to‑Channel (S2C) 上下文、StableGS、DashGaussian、NeRFPrior、MoST、MetaSpatial、NexusGS、4DGC、GS‑Marker、LLGS | 通过自监督或稀疏矩阵重参数化提升对应精度、显著压缩点云体积、解决 floaters 与渲染效率问题、将 NeRF 作为多模态先验、在少量数据下学习 3D 语义特征、实现实时可编辑 3D 高质量纹理等。 |
| **视觉‑语言大模型（VLM / LVLM）** | Token 剪枝、缓存噪声、跨模态检索、对话/编辑、可解释性、图表理解 | TopV、CRG、Cache‑Residual‑Gaussian、Co‑Spy、CO‑Spy‑Bench、Instruct‑CLIP、I‑CLIP、I‑CLIP‑based loss、I‑CLIP‑refinement、VLM‑Guided Motion Policy、Instruction‑Aligned Visual Attention、Chart perception bottleneck | 用对比学习或优化问题实现视觉 token 重要性判别、在测试时消除缓存噪声、通过语义+像素特征提升 AI‑合成图鉴别、在指令编辑场景中自动对齐标签、让 VLM 为物体交互生成奖励函数、显式消除图表理解中的视觉编码瓶颈。 |
| **数据集/基准与标注** | 多视角追踪、语义分割、欺诈检测、跨领域任务、语义‑实例‑文本统一标注 | TrackID3x3、Co‑Spy‑Bench、MaSS13K、ATARS、PM4Bench、Multi‑Modal‑Semantic‑Segmentation‑Robustness‑Benchmark、EgoSurgery‑HTS、Aerial‑Traffic‑Atomic‑Activity (ATARS) 等 | 首个 3×3 篮球全场追踪＋姿态数据集、面向 AI 合成图像的 5+22 大真实/合成基准、4K 分辨率语义分割 13K 图像集、用于多模态鲁棒性的 MM‑SS‑Robustness 基准、专业手术视频分割标注、航空视角交通原子行为标注等。 |
| **高效训练 / 参数‑高效微调（PEFT）** | 低秩/稀疏矩阵、图过滤视角、混合专家、子空间调优 | Coeff‑tuning、SPMTrack、MoST、Coefficient‑tuning、Mixture‑of‑Experts‑Tuning (TMoE)、Graph‑filter subspace、Low‑rank‑Kronecker、Stable Distribution Alignment (SDA) 等 | 在保持原模型表达力的前提下，仅用极少参数实现跨任务适配，尤其在 3D 表示学习、视觉追踪、连续学习和跨域适配中取得 SOTA。 |
| **生成模型与扩散** | 超高分辨率图像、纹理/服装动画、负向采样、责任感控制、颜色/频率引导 | Diffusion‑4K、Diff‑Palm、Plug‑and‑Play Responsible T2I、Inversion Preference Optimization (DDIM‑InPO)、Latent‑Space Super‑Resolution (LSRNA)、Frequency‑Dynamic Convolution (FDConv)、Wavelet‑Based Fine‑tuning、R‑module (RPE‑2D) 等 | 直接在 4K 分辨率上训练、利用多项式掌纹生成高保真手掌、在不改模型的前提下实现公平安全图像生成、通过 DDIM 参数化实现人类偏好对齐、通过潜在空间放大提升高分辨率生成质量、在卷积层中加入频率分组提升适配性。 |
| **异常 / 合成检测** | 合成图像检测、结构/组合异常、跨模态异常 | Co‑Spy、LogSAD、CO‑SPY‑Bench、Domain‑erasing (LanCE) 等 | 通过语义+像素特征自适应融合显著提升 AI‑生成图像检测鲁棒性；无训练的多模态异常检测框架在逻辑与结构异常上均跑赢监督基准；对抗性概念擦除提升跨域分类的 OOD 鲁棒性。 |
| **时间序列 / 动作 / 交互** | 动作分割、姿态估计、在线检测、运动迁移、视觉‑语言对齐、持续学习 | Cost‑Sensitive Temporal Action Segmentation、CMeRT、SPMTrack、Human‑Object Interaction via VLM‑Guided Motion Policy、MetaSpatial、Human Motion Unlearning、Human‑Object Interaction 视频合成等 | 通过双层优化解决长尾动作分割偏差、在在线检测中消除训练‑推理不匹配、利用 VLM‑指导奖励实现无需手工设计的 HOI 动作生成、强化 3D 空间推理以在元宇宙中实现可信布局。 |
| **量化 / 硬件友好** | 零样本量化、位宽压缩、稀疏编码、深度估计 | GranQ、UniPCGC、StableGS、LLGS、Quantization‑aware LLM (RPE‑2D) 等 | 通过向量化预缩放消除通道量化的运算瓶颈、统一点云几何压缩框架实现可变码率和低复杂度、针对低光环境的隐式颜色分离实现无噪声增强。 |
| **跨域 / 弱监督 / 多模态** | LiDAR‑WSL、跨模态鲁棒、知识图谱增量学习 | LiDAR Remote Sensing Meets Weak Supervision、KG‑GMM、Co‑MP、Co‑MP‑CCL、CalFuse、OCRT 等 | 将弱监督体系统一到 LiDAR 解释/反演、利用知识图谱缓解持续学习遗忘、在多模态连续学习中动态校准 CLIP 特征、通过对象‑概念‑关系三元组提升基础模型的通用性。 |
| **其它应用** | 文本生成、文档理解、OCR、姿态、雨天检测、道路检测、字幕、协同学习等 | LayTokenLLM、OCR‑T、Robust Lane Detection、Vision‑4‑Chart、Audio‑Visual Grounding、SIT‑FER、Food‑Image Recognition (NoisyViT) 等 | 通过单 token 编码实现文档布局、在 OCR‑T 中加入对象‑概念‑关系提升开放世界表现、在雨天/车道检测中加入小波‑增强上下文、利用噪声卷积提升食品分类。 |

> **总体趋势**  
> 1. **自监督 & 少样本**：Surface‑aware 3D 特征、NeRFPrior、MetaSpatial、MoST 等均在极少标注或无标注的情况下实现了高质量学习。  
> 2. **跨模态统一**：从 VLM‑Guided 动作规划到多模态异常检测，再到跨域知识图谱，文字、图像、点云、音频逐步在同一框架中互相约束。  
> 3. **高分辨率生成**：Diffusion‑4K、Wavelet‑Fine‑tuning、RPE‑2D 等实现了从 256→1024 的规模无缝跳跃。  
> 4. **参数‑高效微调**：Coeff‑tuning、MoST、SPMTrack、SDA 等通过子空间/稀疏矩阵或混合专家，在保持原模型表达力的同时把可训练参数压至千分之一。  
> 5. **真正的数据基准化**：TrackID3x3、Co‑Spy‑Bench、MaSS13K、PM4Bench、ATARS、EgoSurgery‑HTS 等确保新方法评估的公平、可重复和跨任务可比性。  

---

## Ⅱ. 关键论文按方向详细拆解

### 1. 3D 形状、点云与渲染

| # | 题目 | 核心贡献 / 方法 | 任务 / 数据集 | 备注 |
|---|------|----------------|----------------|------|
| 1 | **Surface‑Aware Distilled 3D Semantic Features** | 学习表面感知的对齐嵌入空间，使用对比损失保留语义且在表面上区分左右手等同类实例；自监督仅需少量未配对网格 | 3D 对齐、纹理/姿态转移、低数据对应匹配 | 生成统一嵌入，支持 2D→3D、3D→3D 纹理传递 |
| 5 | **Voxel‑based Point Cloud Geometry Compression with Space‑to‑Channel Context** | 分阶段 S2C 上下文模型（Channel‑wise autoregressive） + Geometry Residual Coding + Residual Probability Approximation | 高比特率点云几何压缩 | 在稠密与稀疏点云上均实现比特率削减 |
| 33 | **DashGaussian** | 动态分辨率调度 + 逐层增加 Gaussian 原子数，使 3DGS 优化在 45% 时间内完成 | 3DGS 场景重建 | 兼容多种 3DGS 主干 |
| 51 | **StableGS** | 双 Opacity 架构（几何正则化路径 + 外观细化路径） + 深度一致性 + 全球尺度优化 | 3DGS 重建去浮点 | 首次定位浮点根源并提供完整解决方案 |
| 41 | **4DGC** | 运动感知 4D Gaussian 表示 + 可微分量化 + 小型隐式熵模型，实现码率-失真权衡 | 动态自由视点视频（FVV） | 支持可变码率、显著 RD 改进 |
| 94 | **Hardware‑Rasterized Ray‑Based Gaussian Splatting** | 将 RayGS 的渲染过程映射到传统硬件光栅化 pipeline，提供别名‑自由渲染 | 交互式 VR / MR | 首个在 GPU 上实现高帧率 RayGS |
| 85 | **LLGS** | 引入 M‑Color 分解颜色信息 + 零知识先验方向增强，实现低光图像增强 + 3DGS 兼容 | 低光多视图重建 | 兼顾增强与几何一致 |
| 44 | **LGPS**（虽是医学，但是轻量化 GAN） | MobileNetV2 + ResE 模块 + ConvCRF + 混合损失，实现 1.07M 参数的高效息肉分割 | 结肠镜息肉检测 | 轻量化到 17× 小于最小对手 |
| 70 | **EvAnimate** | 将事件相机异步数据编码为 3‑通道表征 + 双支路扩散网络，实现高时分辨率人体动画 | 事件驱动视频动画 | 对低光、模糊场景鲁棒 |
| 81 | **MetaSpatial** | RL‑驱动的 3D 空间推理，用物理约束和渲染评估循环微调 VLM 布局生成 | 元宇宙/AR/VR 场景布局 | 首个 RL‑based 3D VLM 推理 |
| 57 | **Global‑Local Tree Search in VLMs for 3D Indoor Scene Generation** | 将 VLM 输出映射到 emoji 网格进行离散位置搜索，层次化全局‑局部树搜索 | 3D 室内布局生成 | 打破单一步骤布局生成瓶颈 |
| 25 | **MoST** | 基于结构化 Point Monarch 矩阵的稀疏重参数化，实现 3D 表示学习 PEFT | 3D 分类、检索 | 与低秩、Kronecker 进一步组合 |
| 89 | **Structure‑Aware Correspondence Learning for Relative Pose Estimation** | 结构感知关键点 + 关键点间结构对应建模，摆脱显式匹配依赖 | 6DoF 相对姿态估计 | 在 CO3D/Objaverse 上显著降低角误差 |
| 112 | **NexusGS** | 将深度先验注入 3DGS（光束‑深度融合 + 流‑稳健融合），实现稀疏视角下的高质量新视图 | 稀疏视角 Novel View Synthesis | 显著提升深度准确性和渲染质量 |
| 118 | **3DOT** | 进度式生成 + 视图一致梯度引导 + Prompt‑tuned 梯度，引导 3D Gaussian 对象纹理转移 | 单参考图纹理迁移 | 解决 2D‑to‑3D 纹理跨视图不一致 |
| 131 | **SyncVP** | 多模态扩散（深度+RGB）跨模态交叉注意，实现同步视频预测 | 城市街景、 BAIR、SYNTHIA | 统一视觉‑深度多模态预测 |
| 127 | **Online 3D Scene Reconstruction Using Neural Object Priors** | 动态网格插值 + 预建对象库先验，在线更新对象‑centric 隐式表示 | RGB‑D 视频在线重建 | 改善在线几何完备性 |
| 138 | **Equivariant Image Modeling** | 列式 tokenization + 窗口因果注意，利用平移不变性降低子任务冲突 | 256×256 ImageNet 生成 | 在 AR 生成上实现更高可扩展性 |
| 146 | **Color Transfer with Modulated Flows** | 基于可逆流的颜色转移，学习调制模块生成任意 RGB‑空间映射 | 彩色图像转移 | 4K 处理、状态‑最优传输 |
| 145 | **Color Conditional Generation with Sliced Wasserstein Guidance** | 通过 Sliced 1‑Wasserstein 约束在扩散采样阶段实现颜色条件生成 | 文本到图像 | 对颜色保持与语义一致性 |
| 102 | **Boosting Resolution Generalization of Diffusion Transformers with Randomized Positional Encodings** | 2D 随机位置编码 (RPE‑2D) 让 Transformer 在未见分辨率上仍保持顺序感知 | ImageNet 高分辨率生成 | 达到 512→1024 无额外训练 |

> **共性**：多数工作围绕 **自监督/少标注**、**稀疏或结构化表示**（如 S2C、Point Monarch、Gaussian）以及 **跨模态协同**（纹理+几何、视觉+深度、语言+布局）。  
> **创新点**：从对比损失到混合流、从图形‑约束 RL 到硬件光栅化，每篇论文都在 **效率、可解释性或可扩展性** 上作了特定突破。

---

### 2. 视觉‑语言模型（VLM / LVLM
