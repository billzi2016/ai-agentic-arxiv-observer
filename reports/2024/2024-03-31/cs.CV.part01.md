# 2024-03-31 · cs.CV · Part 1/1

> 论文数：48 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2024‑03‑31 cs.CV 每日研究动态报告  
**总览**：本日共收录 48 篇论文，涉及 **大模型跨模态、三维视觉/NeRF、图像恢复与去噪、数据集与标注创新、视觉检索与不确定性、交互式/自监督分割、安全防御** 等七大热点方向。以下按主题组织，先概括共性，再逐篇细述核心贡献、技术要点、实验场景及应用前景，力求让非专业读者也能把握每项工作的“创新点”和“意义”。

---

### Ⅰ 热点方向一：大模型在视觉任务中的跨模态迁移与零样本能力  

| 方向 | 代表性工作 | 关键技术 | 主要实验/数据 | 价值与趋势 |
|------|------------|----------|---------------|-----------|
| **LLM 直接用于动作识别** | **LLMs are Good Action Recognizers**（[5]） | 将骨骼序列映射为 “action sentence”，利用大型语言模型（LLM）进行分类；加入语言投影层、软标签平滑等提升投射质量。 | NTU RGB‑D、NW‑UCLA 等骨骼数据集；对比传统骨骼 GCN 与 ViT。 | 打通视觉‑语言桥梁，展示 LLM 具备强大的时序模式理解能力，暗示以后可直接用 LLM 处理更多姿态、行为等结构化信号。 |
| **LLM+VLM 零样本单类分类** | **LLM meets Vision‑Language Models for Zero‑Shot One‑Class Classification**（[31]） | 两步：① 用 LLM 生成“混淆对象”词汇；② 用 CLIP 对正负样本进行相似度判别。 | 构建 iNaturalist‑OneClass 基准，负样本取同属不同层级的类。 | 将纯语言推理与跨模态检索融合，实现“仅有类名”即能构造有效判别器，预示大模型将在稀缺标注场景中发挥更大作用。 |
| **跨模态大模型在医学 3D 分析** | **M3D‑LaMed**（[13]） & **Memory‑based Cross‑modal Semantic Alignment for Radiology Report Generation**（[14]） | - M3D‑LaMed：构建 120K 3D 图‑文对 + 662K 指令‑响应，对齐 3D 卷积特征与 LLM；<br>- MCSAM：长‑期临床记忆库 + 跨模态语义对齐（SAM）模块，使用可学习记忆 token 促进报告生成。 | M3D‑Data 包含多任务（检索、分割、定位等），MIMIC‑CXR 用于报告生成。 | 医学影像正从 2D 向 3D 跨模态大模型迁移，尤其是指令式交互和报告自动化，将加速临床决策支持。 |
| **提示学习提升 Vision‑Language 通用化** | **Weak Distribution Detectors Lead to Stronger Generalizability of Vision‑Language Prompt Tuning**（[17]） | 利用 OOD 检测预测样本是 “基分布” 还是 “新分布”，动态加权零样本 + few‑shot 分类器（CoOp / ProGrad）。 | 11 个分类数据集的 base‑to‑novel 场景。 | 证明即便是弱 OOD 探测器也能显著提升 VLM 的跨域鲁棒性，提示未来会有更多 “检测‑调度” 的自适应微调策略。 |
| **LLM 辅助医学图像问答**（未正式发表但在 **M3D‑LaMed** 中体现） | 同上 | LLM 通过指令学习实现 3D VQA、报告生成等 | 多模态基准 M3D‑Bench | 用语言模型直接生成医学解释，降低专业标注成本。 |

**趋势解读**  
- **语言模型的“认知层”** 正向视觉感知层渗透，越来越多工作把视觉序列直接视作“句子”，利用 LLM 的语义推理、常识库进行分类或生成。  
- **跨模态对齐技术**（记忆库、指令调教）成为提升大模型在医学、机器人等专业领域可用性的关键路径。  
- **自适应提示/检测** 为大模型零样本迁移提供了轻量、无需再训练的实现方式，预计将成为实际部署的首选方案。

---

### Ⅱ 热点方向二：三维视觉、NeRF 与点云生成  

| 方向 | 代表性工作 | 创新点 | 数据/实验 |
|------|------------|--------|-----------|
| **动态 NeRF + 先验知识** | **Knowledge NeRF**（[30]） | 先在单姿态下训练静态 NeRF，随后通过“投影模块”把已有的 NeRF 知识迁移至新姿态，仅需 5 张图像完成动态重建。 | 动态人体、机械臂等 3D 动画数据，显著提升少视角下的质量。 |
| **全景/360° 动态视图重建** | **OmniLocalRF**（[32]） | 采用多分辨率运动掩码 + 双向光线优化，实现 360° 视频中动态目标抹除并完成高质量静态视图渲染。 | Real‑world 360° 视频；对比 MonoSDF、NeRF‑Warp 等。 |
| **全景 SDF 与自适应 Binoctree** | **OmniSDF**（[33]） | 将 SDF 表示嵌入球形 Binoctree，基于广度优先遍历自适应细分，克服小基线、远深度的采样难题。 | 小径径向扫描视频；显著降低体素数目同时提升几何精度。 |
| **LiDAR 生成的 Diffusion 方向** | **LiDAR Diffusion Models (LiDMs)**（[48]） | 三大设计：曲线压缩、点坐标监督、Patch‑wise 编码，使 diffusion 在点云中保持曲线与几何真实性，兼具 100 倍推理加速。 | 64‑beam KITTI、nuScenes；支持语义图、相机视角、文本条件。 |
| **3D 医疗大模型**（见方向Ⅰ） | 同上 | 通过 3D 图‑文对和指令微调，实现 3D 图像检索、报告生成等。 | M3D‑Data、M3D‑Bench。 |
| **3D 人体姿态增强 Transformer** | **KTPFormer**（[26]） | 注入解剖学 Kinematics Prior Attention 与 Trajectory Prior Attention，跨帧学习运动轨迹，提升 3D 姿态估计的空间‑时间一致性。 | Human3.6M、MPI‑INF‑3DHP、HumanEva。 |
| **三维可控肖像动画** | **Export3D**（[21]） | 通过 tri‑plane 生成器与 3DMM 表情参数映射，实现“一张图像 → 任意视角、表情可控” 的渲染；对比基于图像扭曲的方案，解决跨身份表情迁移的“外观泄漏”。 | FFHQ、VoxCeleb；定量 PLCC、FID。 |

**趋势解读**  
- **先验知识复用**（Knowledge NeRF）正在成为解决“少视角动态重建”瓶颈的核心思路，利用已有静态模型的表征快速适配新姿态。  
- **全景/点云 Diffusion** 通过结构化的几何约束（曲线压缩、局部空间坐标）弥补传统点云生成的几何失真，预示 3D 场景合成将在自动驾驶和数字孪生中得到更广泛应用。  
- **Transformer‑增强的 3D 姿态估计** 通过显式的结构先验提升长序列建模，可推广至动作捕捉、AR/VR 等交互式系统。

---

### Ⅲ 热点方向三：图像恢复、去噪与超分辨率的高效新范式  

| 论文 | 方法亮点 | 数据/实验 |
|------|----------|-----------|
| **Denoising Low‑dose Images Using Deep Learning of Time Series Images**（[2]） | 将时序视频拆分为 2D 空间‑时间张量后进行深度去噪，显著抑制 ultra‑low dose 电子显微镜中的机器学习伪影。 | 电子显微镜实拍低剂量视频；对比传统 CNN 去噪。 |
| **DeeDSR: Towards Real‑World Image Super‑Resolution via Degradation‑Aware Stable Diffusion**（[27]） | 两阶段：① 对低分辨率图像做对比学习得到退化表征；② 将退化特征注入 ControlNet‑style Diffusion，分别处理全局语义与局部细节。 | 实际退化数据集（RealSR、DPED），显著提升 PSNR/SSIM。 |
| **DRCT: Saving Image Super‑resolution away from Information Bottleneck**（[40]） | 引入 Dense‑Residual‑Connected Transformer，防止特征图在深层被压制（信息瓶颈），通过层间密集残差保持空间信息。 | NTIRE‑2024 x4 SR 挑战，跑分领先。 |
| **GAMA‑IR: Global Additive Multidimensional Averaging for Fast Image Restoration**（[47]） | 轻量化全局加法多维平均块，兼顾大感受野与极低延迟；在 SIDD 实际噪声去噪上超越现有 SOTA 0.11 dB，速度提升 2‑10×。 | SIDD、Real‑World Denoising。 |
| **Parameter and Data‑Efficient Spectral StyleDCGAN**（[16]） | 仅 6.5M 参数、4.7k 条狗脸数据即可生成 64×64 高质量人脸，展示 “极少数据/参数” 下的生成潜力。 | AFHQ‑Dog 子集。 |
| **IPT‑V2: Efficient Image Processing Transformer using Hierarchical Attentions**（[20]） | 融合 Focal Context Self‑Attention (局部) 与 Global Grid Self‑Attention (全局)；结构重参数化提升 FFN 能力，兼顾去噪、去模糊、去雨等任务。 | 多任务实验（Denoising、Deblurring、Deraining），在 FLOPs/性能比上领先。 |
| **Deep Instruction Tuning for Segment Anything Model**（[24]） | 两种深度指令微调（端到端、层级）把 SAM 的图像编码器转变为强 vision‑language 学习器，显著提升 RIS（referring image segmentation）表现。 | RefCOCO、RefCOCO+、Flickr30k‑Entities。 |
| **Learning to Rank Patches for Unbiased Image Redundancy Reduction**（[35]） | 自监督利用高遮挡率 Masked Image Modeling 的重建差异评估 patch “信息密度”，进而排名并删减冗余，避免监督的类别偏置。 | ImageNet‑1k、COCO 目标检测，展示更通用的稀疏表示。 |

**趋势解读**  
- **时序‑空间联合去噪**（[2]）显示在低剂量科学成像中，时间维度是提升信噪比的关键资源。  
- **退化感知 Diffusion**（[27]）与 **全局‑局部混合注意力**（[20]）正逐步替代传统卷积‑GAN，提供更灵活的“先学习退化再逆向恢复”框架。  
- **轻量化全局块**（[47]）证明在实时嵌入式场景（如手机摄像头）仍可保持 SOTA 质量，提示业界对 **速度‑质量平衡** 的需求将持续驱动结构创新。  

---

### Ⅳ 热点方向四：数据集、标注与蒸馏技术的创新  

| 方向 | 关键工作 | 创新点 | 评估 |
|------|----------|--------|------|
| **长时室内 VPR 数据集** | **NYC‑Indoor‑VPR**（[1]） | 36k+ 图像、13 场景、跨一年多的光照变化；半自动注释流程把视频对齐 → 位姿对。提供 VPR 真实长期基准。 | 多种 SOTA VPR 算法在此数据上显著性能下降，验证挑战性。 |
| **图像匹配不确定性基准** | **On the Estimation of Image‑matching Uncertainty in Visual Place Recognition**（[8]） | 首次系统比较检索式、数据驱动、几何验证三类不确定性估计；提出 SUE（利用参考图位姿的 L2 距离）作为强基线。 | 实验表明 SUE 超越所有轻量方法，且与几何验证互补。 |
| **合成叶片数据集** | **LAESI**（[15]） | 100k 合成叶片（带语义掩码、面积标签），结合 3D 程序化模型 + 生成式 AI，验证在真实叶片上可达人类标注误差水平。 | 叶面积回归、分割任务均优于仅用真实小数据训练的模型。 |
| **Dataset Distillation 新约束** | **Exploiting Inter‑sample and Inter‑feature Relations in Dataset Distillation**（[12]） | 引入 “类中心化” 与 “协方差匹配” 两约束，使合成小数据集的特征分布更紧凑、匹配度更高。 | CIFAR10/100、SVHN、TinyImageNet 上提升 2‑6%；跨架构鲁棒性提升。 |
| **3D 医疗多模态数据 & 基准** | **M3D‑Data / M3D‑LaMed
