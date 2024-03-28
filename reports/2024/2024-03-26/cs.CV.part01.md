# 2024-03-26 · cs.CV · Part 1/1

> 论文数：101 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑03‑26 cs.CV 研究动态报告  
（共 101 篇论文，全文中文撰写，专有名词、模型、数据集均保留英文原词）

---

## 一、热点概览  

| 方向 | 关键技术/概念 | 代表性论文（数量） |
|------|-------------|------------------|
| **自动驾驶感知与鲁棒性** | 物理对抗攻击、稀有目标、数据自动生成、领域适应 | 1、2、9、11、12、31、58 |
| **3D 重建、人体/姿态 & 动作生成** | 单目深度、全局轨迹、Gaussian Splatting、NeRF、点云注册、双手交互、视觉‑姿态融合 | 6、15、16、24、26、30、33、36、45、46、48、51、66、68、86 |
| **视觉‑语言导航/检索/理解** | IVLN、LLM 与开放词汇检测、Omnigraph、Dual‑Memory、跨模态适配 | 3、27、40、42、56、57、59、71、77、78、82、101 |
| **Diffusion 与生成模型** | 新型采样引导、图像‑文本一致性、纹理合成、生成式检测、噪声建模、提示优化 | 10、17、18、20、25、31、41、44、49、50、61、72、73、85、90 |
| **无监督/自监督域适应** | UDA、CoDA、SE‑VAE、RCNN、SA‑VQA、UDA3D、MMVP、DD‑Gaze | 8、14、19、28、30、34、35、38、43、47、55、63、68、80、84 |
| **医学影像 AI** | LLM‑编码、CT‑CLIP、Template‑引导解释、噪声‑2‑噪声、3D‑CT 语言模型、MedMNIST、CT‑RATCHET | 5、23、57、58、62、70、75、79、88、95、96、100 |
| **视频理解、跟踪与分割** | 视频‑对象跟踪、视频‑对象分割、视频‑字幕、动态 Transformer、长期记忆、跨模态对话 | 33、44、45、49、53、54、60、71、76、77、79、89、92、93 |
| **数据集、基准与评测** | 新数据集（GTA‑HDR、MMVP、Panonut360、SpectralWaste、Sen2Fire、QuakeSet等），评测工具与发现 | 4、21、22、28、29、40、41、50、66、70、84、87、91、98、99 |
| **新模型与理论探索** | Mamba/PlainMamba、State‑Space‑Transformer、Hypercomplex、随机耦合神经网络、低维注意力 | 39、54、61、67、71、74、87、94、97 |

> **趋势**：  
> 1. **跨模态大模型**（LLM、CLIP、Vision‑Language）与 **结构化记忆 / 图结构**（Omnigraph、Dual‑Memory）正向更复杂的导航与检索任务渗透。  
> 2. **物理可实现的对抗攻击** 与 **鲁棒性提升** 正在从 2D Patch 向 3D 纹理、天气‑鲁棒方向升级（3D$^2$Fool）。  
> 3. **Diffusion 采样技巧**（Perturbed‑Attention Guidance、Moving‑Average Sampling）在无监督图像恢复、控制任务（ControlNet）等下取得显著提升。  
> 4. **大规模合成数据集**（GTA‑HDR、Sen2Fire、SpectralWaste）被用于填补真实标注稀缺，促进 HDR、消防、废品分拣等应用。  
> 5. **高效轻量网络**（PlainMamba、DyTrack、FastCAR）兼顾速度与精度，推动移动端、实时 AR/VR 场景落地。  

---

## 二、细分方向与代表性工作

### 1. 自动驾驶感知与鲁棒性  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|------|----------|----------|-----------|
| **[1]** | **Physical 3D Adversarial Attacks against Monocular Depth Estimation in Autonomous Driving** | 首个针对单目深度估计的 **3D 纹理** 对抗攻击（3D$^2$Fool），实现跨视角、恶劣天气（雨、雾）鲁棒性 | 通过优化 3D 纹理，使其对多种 MDE 网络和车型均具攻击性；在真实车辆模型上打印纹理，误差 >10 m | 在多车、多个 MDE 模型、雨雾合成以及真实打印实验中验证 |
| **[2]** | **Staircase Localization for Autonomous Exploration in Urban Environments** | 基于单目 **RGB‑D** 相机的梯级定位流水线（检测‑线段‑定位），模块化、可替换 | 使用深度学习的楼梯检测 + Deep Line Segment Detection，定位姿态、方向，支持阴影、污渍、遮挡等 | 真实城市楼梯（包括结构化与非结构化）实验展示 10 cm 级定位精度 |
| **[9]** | **AIDE: An Automatic Data Engine for Object Detection in Autonomous Driving** | 引入 **LLM+视觉语言** 循环自动数据收集、自动标注、场景生成，实现 **开放世界检测** 的自我迭代提升 | 通过 LLM 自动发现模型缺陷、生成合成场景、自动标签、闭环校验；提出 **Open‑World Detection Benchmark** | 在 AV 数据集上（例如 nuScenes）显著提升 AP，标注成本下降 70% |
| **[11]** | **Decoupled Pseudo‑labeling for Semi‑Supervised Monocular 3D Object Detection** | 发现 2D/3D 伪标签质量不一致与深度梯度冲突，提出 **DPG** 与 **DGP** 双层解耦 | DPG：独立生成 2D、3D 伪标签；基于 **homography** 在 BEV 中筛选可靠 3D 伪标签； DGP：分离深度梯度，去除冲突 | KITTI 上 SSM3D‑OD AP 提升 5%+ |
| **[12]** | **SSF3D: Strict Semi‑Supervised 3D Object Detection with Switching Filter** | 仅保留 **真值判定** 的伪标签，利用 **strict threshold + filter switching** 提升点云检测质量 | 通过切换过滤器改变训练目标分布，打破模型瓶颈 | 在 KITTI 点云 3D 检测上超越 SOTA |
| **[31]** | **UADA3D: Unsupervised Adversarial Domain Adaptation for 3D Object Detection with Sparse LiDAR and Large Domain Gaps** | 面向稀疏 LiDAR（车载 & 移动机器人）的大域差距，提出 **adversarial** 方式实现 **domain‑invariant** 特征学习 | 无需 teacher‑student，直接对抗学习特征；在车载与机器人两大场景均实现显著提升 | 对 KITTI、nuScenes、Robot‑LiDAR 长距离数据实验验证 |
| **[58]** | **GTA‑HDR: A Large‑Scale Synthetic Dataset for HDR Image Reconstruction** | 通过 GTA‑V 渲染 **大规模 HDR** 合成数据，填补真实 HDR 数据缺口 | 包含多光照、天气、场景、对象变化；同时提供 **多任务**（3D 姿态、分割）标注 | 在 HDR 重建、3D 姿态估计、分割等任务上显著提升 SOTA 表现 |
| **[65]** | **Sen2Fire: A Challenging Benchmark Dataset for Wildfire Detection using Sentinel Data** | 建立 **Sentinel‑2 / Sentinel‑5P** 多光谱 + 气溶胶数据的野火检测基准 | 通过波段选择、光谱指数（NBR、NDVI）实验，证明 **特定波段组合** 优于全波段；融合 Sentinel‑5 增强检测 | 公开 2 466 张 13‑波段 512×512 图像，提供标注与基准代码 |
| **[71]** | **TC4D: Trajectory‑Conditioned Text‑to‑4D Generation** | 将 **轨迹条件**（spline‑parameterized 全局变换）与 **局部变形** 融合，实现可控长时域 4D 场景合成 | 首次将全局刚体轨迹与局部 deformation 分离，提升运动真实感 | 与 Text‑to‑video 基准对比，人类评估显示显著提升 |

> **综合评述**：上述工作表明，自动驾驶与感知的研究正从 “单模态模型提升” 向 “跨模态、数据自循环、物理对抗及大规模合成数据” 跨越。**3D 纹理对抗**、**自适应数据引擎**、**半监督/无监督伪标签解耦** 成为提升鲁棒性和降低标注成本的关键技术。

---

### 2. 3D 重建、姿态与动作生成  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|------|----------|----------|-----------|
| **[6]** | **TRAM: Global Trajectory and Motion of 3D Humans from in‑the‑wild Videos** | 两阶段恢复 **全局相机轨迹 + 人体运动**，使用 **VIMO** video‑transformer 预测 kinematic motion | SLAM 处理动态人；利用背景估计运动尺度；VIMO 直接回归 3D 关节 | 在 wild video 数据上全局位姿误差大幅下降 |
| **[15]** | **InterHandGen: Two‑Hand Interaction Generation via Cascaded Reverse Diffusion** | 首次把 **两手交互** 生成建模为 **分解的单手分布**（无条件 + 条件）并通过 **diffusion** 采样 | 采用 **conditioning dropout**，结合 anti‑penetration 与 classifier‑free guidance，生成多样且物理可行的双手姿势；评估协议评估 plausibility & diversity | 在两手生成基准上显著领先，帮助单幅图像两手重建 |
| **[24]** | **NeRF‑HuGS: Improved Neural Radiance Fields in Non‑static Scenes Using Heuristics‑Guided Segmentation** | 通过 **Heuristics‑Guided Segmentation (HuGS)** 融合手工启发式 + 语义分割，消除移动物体/阴影对 NeRF 的干扰 | 组合 **SfM‑based** 与 **color residual** 两种启发式；可自动生成静态‑动态掩码 | 在多场景非静态 NeRF 训练中显著降低 Ghosting |
| **[26]** | **DeepMIF: Deep Monotonic Implicit Fields for Large‑Scale LiDAR 3D Mapping** | 引入 **non‑metric monotonic implicit field**，不直接拟合 LiDAR 原始点，使用 **monotonicity loss** 消除噪声 | 对稀疏、冲突的 LiDAR 数据进行 **全局单调约束**，实现密集重建 | 在 Mai City、Newer College、KITTI 大规模地图实验中取得最高密度与精度 |
| **[30]** | **AniArtAvatar: Animatable 3D Art Avatar from a Single Image** | 单张艺术画像 → 可动画 3D 头像（表情、头姿、肩部），利用 **view‑conditioned 2D diffusion** 生成多视角图像，随后 **SDF‑based neural surface** 重建 | 通过 2D diffusion + ControlNet 生成纹理/法线；SDF 网络提取 3D 点；使用 **3DMM** 拉取关键点进行驱动 | 在多风格艺术图像上实现高质量动画，且无需再训练 |
| **[33]** | **Exploring Dynamic Transformer for Efficient Object Tracking** | 动态路由机制 **DyTrack**：根据帧难易度自适应 **计算路径** 与 **特征回收**，实现高帧率（256 fps）且保持精度 | 通过 **terminating branches** 与 **target‑aware self‑distillation** 让易帧早停；特征回收重用前置层输出 | LaSOT、TrackingNet 等基准上实现 64.9% AUC，速度与精度兼顾 |
| **[36]** | **Manifold‑Guided Lyapunov Control with Diffusion Models** | 用 **diffusion** 学习 **Lyapunov‑stable** 向量场，实现 **zero‑shot** 动系统控制 | 训练模型产生 **asymptotically stable** 向量场 + 对应 Lyapunov 函数；在未见系统上快速生成控制器 | 在 2‑D/3‑D 动力学系统实验中验证控制有效性 |
| **[44]** | **FastPerson: Enhancing Video Learning through Effective Video Summarization that Preserves Linguistic and Visual Contexts** | 兼顾 **音频转写** 与 **屏幕文字** 的 **lecture 视频摘要**，实现 53% 观看时间下降且保持同等理解 | 通过音视频同步转写 + 关键帧抽取，提供章节切换功能；用户实验 40 人验证效果 | ① 课件类视频实验；② 文字/语音信息均被保留 |
| **[53]** | **DN‑Splatter: Depth and Normal Priors for Gaussian Splatting and Meshing** | 在 **3D Gaussian splatting** 中加入 **深度 + 法线** 先验，提升室内纹理缺失场景的几何约束 | 使用 **adaptive depth loss**、局部平滑、单目深度网络辅助；同时提供 **直接 mesh extraction** | 在 ScanNet、Replica 等室内数据上提升 PSNR、几何质量 |
| **[66]** | **2D Gaussian Splatting for Geometrically Accurate Radiance Fields** | 将 3D Gaussians **投影为 2D 定向平面 Gaussian disk**，实现视角一致的几何表示 | 引入 **透视校正 2D splatting**、深度歪曲与法线一致性约束；直接支持 **mesh extraction** | 在多视图合成任务上保留 3DGS 的渲染速度，同时解决几何扭曲 |
| **[68]** | **Octree‑GS: Towards Consistent Real‑time Rendering with LOD‑Structured 3D Gaussians** | 为 **3D Gaussian splatting** 加入 **LOD‑octree** 结构，实现大场景渲染的一致帧率 | 动态选择多分辨率 Gaussian 锚点，避免大视野下的渲染瓶颈 | 在大型室外/城市场景实现实时渲染（>30 fps） |
| **[86]** | **Global Point Cloud Registration Network for Large Transformations** | **ReLaTo** 通过 **softmax pooling** 找到双向共识匹配，结合 **加权 SVD** 与 **目标‑导向去噪**，完成 **大变换** 点云配准 | 兼顾粗配准（大变换）与细配准（局部几何），端到端训练 | 在 ModelNet40、KITTI 大变换配准基准上提升 10%+ 精度 |

> **合成评述**：3D 视觉的研究正从 **局部几何（深度、法线）** 向 **全局一致性（全局相机轨迹、跨帧一致）** 迁移；**Diffusion** 成为 **姿态/交互生成** 的新范式；**Gaussian splatting** 通过
