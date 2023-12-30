# 2023-12-28 · cs.CV · Part 1/1

> 论文数：65 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑12‑28 cs.CV 日度研究动态报告**  
（共 65 篇论文，按主题聚类、先概述共性，再逐篇阐释核心贡献，兼顾科研概览与面向非专业读者的科普解释）

---

## Ⅰ 热点主题概览

| 主题 | 代表性子方向 | 关键技术关键词 |
|------|--------------|----------------|
| **① 细粒度计数与检测** | 人群计数、害虫/路面/车牌/车道检测、智能停车、异常检测 | scale‑aware、adaptive Gaussian、ROI‑ViT、Mask‑aware IoU、Block Pruning、Active Learning |
| **② 3D/4D 动态场景建模与渲染** | 动态视图合成、3D GAN + Diffusion、服装/人物动态、光场/稀疏占用、流体模拟、四维 Gaussian、全息渲染 | Spacetime Gaussian、DiffusionGAN3D、SR‑LIVO、DualFluidNet、SparseOcc、DreamGaussian4D、HISR |
| **③ 跨模态大模型与轻量化** | 多模态大语言模型（MLLM）、移动端 VLM、统一多模态架构、视觉‑语言解释 | TinyGPT‑V、MobileVLM、Unified‑IO 2、MIVC、Q‑Align、3VL |
| **④ 图像增强·恢复·低光** | 超轻量低光增强、扩散约束恢复、文本‑图像降噪、个性化修复 | DarkShot、Restoration by Generation、Improving Image Restoration through Removing Degradations in Textual Representations、Personalized Restoration |
| **⑤ 对抗安全与鲁棒性** | 对抗攻击、对抗补丁、对抗蒸馏防御、鲁棒检测 | FGSM、DOEPatch、Adversarial Patches、Adversarial Attacks on Image Classification |
| **⑥ 自监督/合成数据** | 无监督图像分割、时间等变自监督、全合成视觉预训练、光流域自适应 | 3DTINC、SynCLR、FlowDA、U2Seg |
| **⑦ 系统/交互应用** | 机器人角色驱动、驾驶疲劳检测、AR Tracker、自动化创意解析 | InsActor、Multi‑Attention Fusion Drowsy Driving Detection、ARTrackV2、Intelligent Parsing、RL‑LOGO |

> **总体趋势**  
> 1. **“Hybrid + Zero‑Shot”**：从 **SACC‑Net** 的尺度感知误差校正、到 **ZONE** 的零‑shot指令编辑，再到 **DiffusionGAN3D** 把 3D GAN 与文本‑图像 diffusion 结合，显示出对 **可变尺度、噪声标注、跨模态先验** 的系统化建模兴趣。  
> 2. **轻量化 + 边缘部署**：从 **DarkShot**、**TinyGPT‑V**、**MobileVLM**、**Res‑Attn**、**Block Pruning** 等工作，凸显 **低计算、低内存、实时** 成为新硬件（移动、嵌入式、量子）驱动的必然需求。  
> 3. **全局统一的多模态生成/理解**：**Unified‑IO 2**、**MIVC**、**Q‑Align**、**3VL** 把 **视觉‑语言‑音频‑动作** 融为同一 Transformer，预示“一体化大模型”将成为主流。  
> 4. **可解释/安全**：从 **Visual Explanations of Image‑Text Representations**、**M2IB**、**Adversarial Attacks**、**DOEPatch** 等可视化与防御手段，说明 **可信 AI** 已经进入视听模型的核心议题。  

---

## Ⅱ 细粒度计数与检测

### 1️⃣ 计数与标注误差建模  
**[1] Scale‑Aware Crowd Count Network (SACC‑Net)**  
- **核心贡献**：首次在 **crowd counting** 中同时建模 **标注噪声（均值）** 与 **尺度变化（方差）**，使用 **空间可变 Gaussian 核** 生成细粒热图。  
- **方法亮点**：低秩近似自适应方差，使模型在远距、人群密集场景下仍能保持收敛效率；对 **UCF‑QNRF、UCF‑CC‑50、NWPU、ShanghaiTech** 四大基准实现了全方位 **SOTA** 超越。  
- **应用场景**：大规模公共场所监控、交通流量统计。

### 2️⃣ 目标检测中的 ROI 与多尺度注意力  
**[19] ROI‑Aware Multiscale Cross‑Attention Vision Transformer (ROI‑ViT)**  
- **共性**：所有针对小目标（害虫）的问题均面临 **背景干扰 + 尺度不匹配**。  
- **创新**：构建 **双分支 (Pest branch / ROI branch)**，通过 **软分割 + 类激活图** 生成 ROI 再进行 **跨尺度注意力融合**，实现对 **IP102、D0、SauTeg** 的高精度识别，尤其在 **IP102(CBSS)**（高背景复杂度）上保持 81.81% 的稳健性。  

**[30] Generalized Mask‑aware IoU (GmaIoU)**  
- **共性**：传统实例分割仅基于 **bbox IoU**，忽视 **mask 形状**。  
- **创新**：将 **mask 信息** 融入 IoU 计算，配合 **ATSS** 框分配器，使 **YOLACT** 在 **COCO** 上提 **~1.0–1.5 mask AP**，并显著 **降低 Anchor 数量 → 推动实时分割**（25% 推理加速）。  
- **趋势**：**mask‑aware** 的指标正在渗透到更广泛的检测/分割任务。

### 3️⃣ 轻量化检测与边缘部署  
**[17] Block Pruning**  
- **核心**：直接 **“删除 block”** 而非代理指标，对 **ResNet‑50** 在 **ImageNet** 上实现 **大幅剪枝**（保持高精度）并适用于 **edge‑computing**。  

**[21] DeLR – Active Learning for Object Detection**  
- **共性**：标注成本是检测系统的瓶颈。  
- **创新**：**Decouple Localization & Recognition**：当定位已足够准确时，仅查询 **类别标签**；若定位不准，则提供 **伪标签** 辅助。实现 **区域级** 查询，大幅降低标注预算。  

### 4️⃣ 应用系统  

- **[15] Chaurah**（基于 Raspberry Pi3 的 **ANPR**）通过 **双CNN** 完成车牌定位 + OCR，配合 **Flutter + Firebase** 实现全流程智能停车。  
- **[2] RL‑LOGO**：利用 **深度强化学习** 在无定位标注的情况下自动发现 logo 区域，显著提升 **Logo‑2K+** 数据集上 **+18%** 的分类准确率。  
- **[34] Multi‑Attention Fusion Drowsy Driving Detection**：在 **局部 occlusion / 低光** 条件下，凭借 **多注意力融合** 达到 **96.8%** 的检测准确率，展示对 **安全驾驶** 的实际价值。  

---

## Ⅲ 3D/4D 动态场景建模与渲染

### 1️⃣ 动态视图合成 & Gaussian Splatting  
**[7] Spacetime Gaussian Feature Splatting**  
- **创新**：在 **3D Gaussians** 中加入 **时间不透明度、位移/旋转参数**，形成 **Spacetime Gaussians**；使用 **Neural Feature 替代 SH**，实现 **8K@60 FPS** 的实时渲染，且模型体积极小。  

**[43] DreamGaussian4D (DG4D)**  
- **共性**：在 4D（时空）内容生成中，**优化时间耗时** 与 **运动可控性** 是难点。  
- **方法**：先用 **DreamGaussianHD** 合成 **静态 3D Gaussian**，再通过 **HexPlane‑based 动态生成** 与 **视频‑to‑video 纹理细化**（基于预训练 diffusion）实现 **分钟级** 生成、**可控运动**、高质量动态渲染。  

**[50] 4DGen**  
- **创新**：把 **单目视频** 或 **图像‑to‑视频** 作为 **运动约束**，使用 **动态 3D Gaussians** + **3D‑aware Score Distillation**，实现 **空间‑时间一致** 的 4D 内容生成，显著提升对 **运动可编辑性** 的控制。

### 2️⃣ 3D GAN + Diffusion 融合  
**[8] DiffusionGAN3D**  
- **核心**：把 **预训练 3D GAN（EG3D）** 与 **文本‑图像 diffusion** 结合，利用 diffusion 作为 **方向性先验** 对 GAN 进行 **文本驱动域适配**。  
- **亮点**：引入 **相对距离 loss** 与 **可学习 triplane**，提升 **多样性** 与 **纹理细化**（progressive refinement），在 **avatar** 生成与 **domain adaptation** 两大任务上均取得 **SOTA**。  

### 3️⃣ 动态服装与人体重建  
**[9] Dynamic Appearance Modeling of Clothed 3D Human Avatars**  
- **难点**：服装的 **二次运动** 与 **时间上下文** 产生的 **几何歧义**。  
- **方案**：**显式** 预测 **点云残差 + 纹理特征**（对 2D 渲染差异进行监督），**隐式** 网络融合获得 **运动‑依赖几何+纹理**，实现 **物理上合理的二次运动**。  

**[48] HISR – Hybrid Implicit Surface Representation**  
- **创新**：将 **不透明层**（SDF + surface 渲染）与 **半透明层**（体渲染）相结合，自动分割 **衣服/皮肤/头发**，在 **细节保真** 与 **渲染效率** 上实现 **SOTA**。  

### 4️⃣ SLAM 与稀疏占用  

**[5] SR‑LIVO**  
- 采用 **Sweep Reconstruction**，让 **LiDAR‑Inertial Odometry** 对每一帧图像 **对齐**，显著提升 **姿态精度** 与 **计算效率**（相较于传统 VIO‑LIO 混合系统）。  

**[40] Fully Sparse 3D Occupancy Prediction (SparseOcc)**  
- **核心**：从 **相机序列** 直接构建 **稀疏 3D 点云**，通过 **稀疏查询 + mask‑guided sampling** 避免密集体素，配合 **RayIoU** 指标实现 **实时（17 FPS）**、 **RayIoU = 34.0** 的占用预测。  

### 5️⃣ 流体与物理模拟  

**[11] DualFluidNet**  
- **双管线 + Attention‑Fusion**：上层 **全局流体控制**，下层 **物理法则约束**，再加 **Type‑aware Input** 处理 **流体‑固体耦合**；在新建 **Tank3D** 数据集上显著超越前沿。  

**[42] InsActor**  
- 使用 **diffusion‑based 动作模型** + **低维技能空间**，将 **自然语言指令** 转化为 **物理驱动的角色运动**，实现 **长时序指令驱动** 与 **物理可行性** 双重保证。  

---

## Ⅳ 跨模态大模型与轻量化

### 1️⃣ 小型高效 MLLM  

**[10] TinyGPT‑V**  
- **结构**：`Phi‑2 (2.8 B)` 与 **预训练视觉编码器** + **映射模块**；仅 **24 GB** 训练、**8 GB** 推理即可在 **VQA、IC** 上匹配大模型。  

**[14] MobileVLM**  
- 采用 **1.4 B / 2.7 B** 轻量语言模型 + **CLIP‑style 视觉编码**，在 **Snapdragon 888** CPU 上达 **21.5 tokens/s**，在 **Orin GPU** 上达 **65.3 tokens/s**，性能接近 **数十倍** 更大的模型。  

**[20] Res‑Attn**  
- 在 **Res‑Tuning** 框架下加入 **低秩并行多头注意力**，实现 **更高效的适配**，在 **判别/生成任务** 上均表现优于传统 **LoRA / Adapter**。  

### 2️⃣ 统一多模态生成与理解  

**[46] Unified‑IO 2**
