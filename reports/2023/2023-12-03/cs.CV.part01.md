# 2023-12-03 · cs.CV · Part 1/1

> 论文数：42 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑12‑03 cs.CV 每日研究动态报告**  
（共 42 篇论文，约 8 000 字）

---

## 1️⃣ 本日热点方向概览

| 序号 | 方向 | 代表性论文（标题） | 关键技术关键词 |
|------|------|-------------------|----------------|
| A | **Diffusion 模型在生成与控制中的跨界应用** | Meta ControlNet、ViVid‑1‑to‑3、iPromptDiff、DiFace、Stable Messenger、Portrait Diffusion、Generative Rendering、CalliPaint | ControlNet、视频‑Diffusion、视觉‑上下文提示、信息隐藏、跨模态识别 |
| B | **3D 场景理解与点云/NeRF 压缩** | RM3D、MoEC、VideoRF、WavePlanes、Slice3D、SANeRF‑HQ、FlashAvatar、AttriHuman‑3D、T3D | PFH、混合专家、特征流、六面体平面、分段‑3D、Gaussian Embedding |
| C | **多模态视觉‑语言预训练（医学/通用）** | G2D、T3D、LDR、MERLIM、GAPS、Automatic Report Generation、Effectively Fine‑tune Multimodal Radiology、G2D、CT‑3DVLP | Vision‑Language, CLIP‑style, MoE, 跨语言描述 |
| D | **模型高效化：参数分配、稀疏化、量化攻击** | SuperWeight Networks、VPNs、MABViT、QuantAttack、TranSegPGD、D²ST‑Adapter | 超参数共享、视觉‑Prompt、改进‑Attention、动态量化、对抗迁移 |
| E | **鲁棒性、偏差与分布迁移** | TIBET、Robust Computer Vision Survey、QuantAttack、MERLIM、TranSegPGD | 偏差评估、分布漂移、对抗稳健 |
| F | **医学影像专用模型** | Brain Decodes Deep Nets、Automatic Report Generation、G2D、T3D、GAPS、Effectively Fine‑tune Multimodal Radiology | 脑‑映射、报告生成、密集特征对齐 |
| G | **特定任务突破（深度估计、表情识别、驾驶意图）** | IndoorDepth、Facial Emotion Recognition Under Mask、Looking Inside Out、Foveation、Stable Messenger | 自监督深度、遮罩情感、驾驶意图预测、瞳孔聚焦 |
| H | **新颖交互式/编辑式生成** | CityGen、AttriHuman‑3D、FlashAvatar、Portrait Diffusion、CalliPaint | 城市布局、属性分解、实时渲染、训练‑free 样式迁移 |

> **整体观察**  
> 1. **Diffusion 模型**继续向“控制+多模态”方向渗透，尤其是将 ControlNet 与 meta‑learning、视频扩散、跨语言引导相结合，实现 **零样本适配** 与 **少量微调**。  
> 2. **3D 场景表示**从纯点云向 **NeRF 压缩、混合专家、特征流** 迁移，关注 **存储/带宽限制**（VideoRF、WavePlanes）以及 **可编辑的 3D 人体/城市**（AttriHuman‑3D、CityGen）。  
> 3. **视觉‑语言预训练**在医学影像和通用视觉中呈现“双轨”，一方面提升 **细粒度对齐**（G2D、T3D），另一方面通过 **语言驱动的专家选择**（LDR）实现 **按需适配**。  
> 4. **模型高效化** 与 **安全性** 交叉出现：从 **参数共享‑SuperWeight**、**视觉‑Prompt‑稀疏化** 到 **动态量化攻击**，显示社区对 **算力‑成本‑鲁棒性** 的同步关注。  

---

## 2️⃣ 代表性工作细分与核心贡献

### 2.1 Diffusion 模型系列（8 篇）

| 论文 | 主要贡献 | 任务/场景 | 实验关键点 |
|------|----------|------------|------------|
| **Meta ControlNet** | 将 **任务无关元学习** 与 **层冻结** 融合到 ControlNet，实现 **5000→1000 步** 的快速适应；在 **Human Pose** 等非边缘任务上仅需 **100 步微调**，并能 **零样本** 直接用于边缘任务。 | 图像控制、边缘/姿态等多任务 | 在 **MS‑COCO**、**Human3.6M** 上对比现有 Context‑Learning 方法，显著缩短训练步数并提升控制精度。 |
| **ViVid‑1‑to‑3** | 通过 **预训练视频扩散模型** 把 **单视角→全景视频** 的合成过程视作摄像机环绕，利用 **视角‑条件 diffusion** + **视频 diffusion** 双重去噪，解决视图一致性问题。 | 单图新视角合成 | 在 **ShapeNet**、**DTU** 上实现比最新 3D‑Diffusion 方法更高的 PSNR/SSIM，且视角漂移更小。 |
| **iPromptDiff** | 引入 **视觉上下文编码器** → 将视觉示例映射为嵌入向量，再 **调制文本 Prompt** 的 token；结合 **ControlNet**，在 **Normal‑to‑Image**、**Image‑to‑Line** 等任务上实现 **视觉‑in‑context learning**。 | 视觉任务的 in‑context learning | 在 **Few‑shot** 条件下对比 Stable‑Diffusion 基线，提高目标任务成功率 12%‑18%。 |
| **DiFace** | 首次使用 **可控扩散** 将 **文本描述** 转化为面部特征，形成 **文本‑to‑image‑face recognition** 流程；理论上将 **概率传输** 与 **特征匹配** 绑定，实现跨模态人脸匹配。 | 跨模态（文本‑图像）人脸识别 | 在 **LFW‑Text**（自建）上验证，识别准确率显著超出传统 CLIP‑style 基线。 |
| **Stable Messenger** | 提出 **消息准确率** 评价指标，使用 **Log‑Sum‑Exponential (LSE) loss** 优化信息隐藏；设计 **latent‑aware 编码**（Approach）将 **Stable Diffusion** 的潜空间用于隐写图像生成，实现 **图像质量‑消息恢复** 的平衡。 | 图像隐写、信息隐藏 | 在 **CIFAR‑10**、**COCO** 上与传统 Stego‑GAN 对比，LSE loss 提升解码准确率 15%。 |
| **Portrait Diffusion** | 完全 **training‑free** 的人脸风格迁移框架；利用 **文本‑to‑image diffusion** 的逆向潜码，结合 **Style Attention Control** 在注意力空间融合内容/风格；提出 **Chain‑of‑Painting** 渐进细化策略。 | 人脸风格化 | 在 **FFHQ**、**VGG‑Face** 上实现高质量风格化，且不需任何微调数据。 |
| **Generative Rendering** | 将 **低保真 3D 动态网格**（动画渲染网格）作为 **几何对应** 注入 **2D 文本‑to‑image diffusion** 的多个阶段，实现 **4D‑Guided 视频生成**。 | 动态场景视频合成 | 与 **Imagen‑Video**、**Make‑A‑Video** 对比，时序一致性提升约 0.3 LPIPS。 |
| **CalliPaint** | 首次面向 **中文书法** 设计 **扩散‑inpainting** 模型，能够在缺失笔画上进行 **语义‑保真** 的补全。 | 中文书法绘画 | 在自建书法数据集上实现 **PSNR > 28 dB**，比传统 GAN‑inpaint 提升 5%‑10%。 |

> **科普解释**  
> Diffusion 模型的核心是“逐步加入噪声再逆向去噪”，它们已经可以生成高质量图片。上述工作让这个过程 **更可控**（像给机器人下指令），**更快**（元学习把训练次数从 5000 降到 1000），以及 **跨模态**（把文字描述变成人脸匹配），甚至 **隐蔽信息**（把秘密藏进图片）。这些进展预示着未来图像生成会像 **可编程的画家**，用户只需要给几句话或一个草图，就能得到想要的图。

---

### 2.2 3D 场景、点云与 NeRF 压缩（9 篇）

| 论文 | 关键技术 | 目标任务 | 实验/数据 |
|------|----------|----------|------------|
| **RM3D** | 系统比较 **传统 PFH** 与 **学习式 3D 描述子**，并提出 **Region Merging 3D (RM3D)** 融合几何 + 语义相似度进行 **弱监督** 场景解析（分割+检测）。 | 点云弱监督语义/实例分割、目标检测 | 在 **ScanNet**、**S3DIS**、**SemanticKITTI** 等 4 大基准上，使用 **<1%** 标注点仍优于全监督少数方法。 |
| **MoEC** | **Mixture of Experts** 自动学习空间分区并为每个 3D 点指派 **专属 INR**（隐式神经表示），实现 **端到端可学习的压缩分区**。 | 医学 3D 数据（CT/MRI）压缩 | 在 **医学 CT**（6000×压缩）上保持 **PSNR 48.16**，显著优于块式/树结构分区。 |
| **VideoRF** | 将 4D Radiance Field **序列化为 2D 特征图流**，可直接使用 **视频编解码器** 高效压缩并实时解码；配合 **空间映射 + 延迟着色** 实现 **移动端实时渲染**。 | 动态 NeRF 流媒体 | 在 **Mobile GPU** 上 30 fps 渲染，质量接近原始 NeRF（SSIM > 0.92）。 |
| **WavePlanes** | 采用 **离散小波逆变换** 构建 **Hex Plane** 表示，压缩后仅存非零系数（Hash‑Map），兼容 **NeRF** 与 **Gaussian Splatting**。 | 动态新视角合成压缩 | 比 **Instant‑NGP** 大幅减小模型体积（≈ 1/5），在 **Plenoxels** 上保持同等 PSNR。 |
| **Slice3D** | 引入 **多切片推理**：先从单张 RGB 生成若干 **切片图**（U‑Net 或 Diffusion），再用 **坐标‑Transformer** 预测 **SDF** 重建 3D。 | 单视图 3D 重建 | 在 **ShapeNet** 隐蔽部位恢复上比传统 volumetric 方法提升 12%‑18%。 |
| **SANeRF‑HQ** | 将 **Segment Anything Model (SAM)** 与 **NeRF** 融合，通过 **密度+RGB 相似度** 加强跨视角分割一致性，实现 **高质量 3D 分割**。 | NeRF 场景分割 | 在 **NeRF‑Synthetic** 与 **LLFF** 上实现 **IoU > 0.85**，优于前沿方法。 |
| **FlashAvatar** | 使用 **3D Gaussian** 场景表示嵌入于 **参数面部模型**，并学习 **空间偏移** 捕捉细节；渲染速度 **300 FPS**（消费级 GPU） | 头部头像实时渲染 | 与 **NeRF‑Avatar** 对比，保留细节更好且渲染速度提升 10×。 |
| **AttriHuman‑3D** | 将 **属性分解+索引** 融入 **6‑Plane 3D Feature**，加入 **正交投影正则化** 与 **超潜空间训练**，实现 **细粒度属性编辑**（衣服、发型、姿态）。 | 可编辑 3D 人体生成 | 在 **THU‑Human3D** 上属性分离度提升 0.23（LDA），编辑后形态保持高保真。 |
| **CityGen** | 引入 **无限扩展模块** 与 **多尺度细化**，并提供 **草图控制**，将 2D 城市布局 **自动扩展到 3D 高度图**。 | 城市布局生成 | 与 **GAN‑City**、**VAE‑Urban** 对比，在多样性（FID ↓）和交互性上显著领先。 |

> **科普解释**  
> 3D 场景的表示原本需要 **海量存储**（每个像素对应一个颜色和密度），而这些论文通过 **“把 3D 拆成 2D”“用小波压缩”“让神经网络自己划分区域”**，让 **移动设备** 也能实时渲染或编辑大规模 **城市/人形** 场景。想象你在手机上看到的 AR 角色，背后可能就是 **FlashAvatar** 与 **WavePlanes** 这种轻量化技术的结果。

---

### 2.3 视觉‑语言预训练（Medical & General）（7 篇）

| 论文 | 创新点 | 应用领域 | 实验亮点 |
|------|--------|----------|----------|
| **G2D** | 在 VLP 中加入 **伪分割任务**（无需额外标注），实现 **全局‑到‑细粒度** 表征学习；采用 **参数‑自由处理器** 生成伪标签。 | 医疗影像分割、检测 | 在 **6 项任务、25 类疾病** 上，使用 **1%** 标注数据即可匹敌 100% 标注的竞争模型。 |
| **T3D** | 提出 **CT‑3DVLP**（首个公开 3D 体积‑报告数据集）与 **Text‑informed Multi‑view Alignment (TMA)**，在多视角下保持文本语义一致性。 | 3D 医疗影像（CT） | 在 **Zero‑shot** CT 分类、报告生成、分割上均超越已有 2D VLP 基线 5%‑12%。 |
| **LDR** | 通过 **语言驱动的降解先验**（由预训练视觉‑语言模型推断天气种类/强度），使用 **Mixture‑of‑Experts** 动态挑选修复子网络，实现 **单网络多天气** 去噪。 | 天气图像去除（雨、雾、雪、雾霾） | 在 **Rain800 / Foggy Cityscape** 上 PSNR 提升 1.2 dB，且无需额外天气标签。 |
| **MERLIM** | 构建 **300K+** 图像‑问答对的 **多模态评估基准**，专注检测 **“幻觉”**（模型给出答案却未真正看到对应视觉概念）。 | 大模型评估 | 对 **InstructBLIP、FLAVA、CoCa** 等 8 大模型进行系统评估，揭示 **隐藏幻觉** 与 **语言偏差**。 |
| **Brain Decodes Deep Nets** | 使用 **FactorTopy** 将 **深度网络特征** 映射到 **fMRI 脑区**，从空间、层、尺度、通道全维度对齐；分析 **不同训练策略** 对脑‑类层次组织的影响。 | 神经科学 × 计算机视觉 | 发现 **大规模预训练** 与 **层次结构** 更符合脑的层次组织，且 **微调** 时更抗遗忘。 |
| **Automatic Report Generation** | 把 **ViT**（处理 4096×4096 病理切片） 与 **BERT** 结合，形成 **软视觉 Prompt** 引导 LLM，直接生成组织学报告、组织类型预测及患者性别。 | 病理报告自动化 | 在 **TCIA** 数据集上组织
