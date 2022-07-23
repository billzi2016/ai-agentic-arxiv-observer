# 2022-07-21 · cs.CV · Part 1/1

> 论文数：91 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022‑07‑21 计算机视觉（cs.CV）每日研究动态报告**  
（共 91 篇论文，全部基于标题与摘要，未加入任何推断或未出现的信息）

---

## 一、热点方向概览

| 热点方向 | 主要关注点 | 代表性工作（论文编号） |
|---------|------------|------------------------|
| **模型高效化 / 参数压缩** | 权重共享、轻量化 MLP、可视化驱动的网络设计、动态量化、稀疏采样 | 【1】SPIN、【3】SplitMixer、【25】VGNetG、【28】CADyQ、【55】Efficient AT‑Adversarial Training、【21】AdaNeRF、【31】LocVTP（提升效率的预训练）|
| **3D‑感知与跨模态融合** | 3D‑aware GAN、NeRF、点云‑图像融合、深度等变卷积、体素/网格表示 | 【5】SURF‑GAN + StyleGAN、【21】AdaNeRF、【24】AutoAlignV2、【61】DeMF、【69】Omni3D / Cube‑R‑CNN、【80】DEVIANT、【57】REMS（轻量化动作识别） |
| **视频理解与时空建模** | 视频目标分割、流估计、视频检索/定位、视频实例分割、视频内插/去噪 | 【6】RAVOS、【33】TSQNet、【35】NSNet、【40】DCNet、【45】StreamYOLO、【62】Fuzzy Metaballs（渲染） |
| **鲁棒性、通用化与公平性** | 对抗训练、多噪声鲁棒、域通用、开放集、数据偏置、性别/种族公平 | 【14】AugRmixAT、【12】GVRT（文本驱动的域通用）、【13】背景类正则化、【41】正则性中断深伪造检测、【2】GBDF、【18】Erasing‑Attention‑Consistency、【55】Efficient AT‑Adversarial Training |
| **自监督 / 无监督学习** | 自监督光流、MVS、异常定位、视觉‑语言跨模态、无标签噪声处理 | 【22】Flow Supervisor、【44】KD‑MVS、【17】Survey of Unsupervised Anomaly Localization、【31】LocVTP、【30】SRT、【68】NCD‑wF |
| **新数据集与基准** | 公平深伪造、视频遮挡、航空激光点云、医学影像、航空遥感、3D 目标检测、音视细粒度、光谱材料、深伪造、车辆航迹等 | 【2】GBDF、【6】OVOS、【10】RFFS‑Net（ALS 点云）、【34】MP‑100、【39】VTP‑TL、【64】Dense Material Segmentation、【73】SSW60、【69】Omni3D、【71】Generalizable Patch‑Based Neural Rendering |
| **生成模型与图像编辑** | 预训练 GAN 的再利用、动态图像生成、图像去噪、图像超分辨率、图像去文字、隐写、圖像雨夜增亮 | 【20】Survey of Pre‑trained GANs、【15】CIS‑Net、【9】CTRNet、【28】CADyQ、【51】Magic ELF、【38】Sobolev Training for INRs、【85】Integrated Quantization、【67】Generative Multiplane Images |

> **趋势判断**  
> 1. **“跨层共享 + 轻量化 ”** 成为提升 FLOPs/参数效率的主流思路，SPIN 与 SplitMixer 通过系统化实验展示了在 ConvMixer、MLP‑Mixer 系列中可显著压缩而不牺牲精度。  
> 2. **3D‑感知正向跨模态深化**：从 SURF‑GAN 注入 3D 控制到 StyleGAN，到 AutoAlignV2 与 DeMF 对点云‑图像的高效特征融合，表明 **多源感知 + 可解释的几何约束** 正在快速成熟。  
> 3. **鲁棒性与公平并行**：在 AugRmixAT、GBDF、GVRT、DeltaGAN 等工作中，研究者已不再只关注单一的鲁棒性提升，而是兼顾 **多维噪声、跨域、属性公平**。  
> 4. **自监督/跨模态预训练**：LocVTP、GVRT、Flow‑Supervisor 等展示了 **语言/文本, 以及光流等多模态信号** 的监督价值，尤其在无标签或少标签场景下显著提升通用性。  
> 5. **数据集驱动**：随着 GBDF、OVOS、MP‑100、Omni3D、SSW60 等大规模、属性平衡或跨模态数据集的公开，**标准评估框架正向更细粒度、更真实世界的方向迈进**。

---

## 二、代表性工作细分与核心贡献

### 1. 模型高效化与压缩
| 论文号 | 标题 | 核心贡献 | 方法亮点 | 适用任务 |
|-------|------|----------|----------|----------|
| **[1] SPIN** | *Sharing Parameters of Isotropic Networks* | 系统化评估跨层权重共享在 ConvMixer、ViT 等同构网络中的效果；提出 **SPIN 设计框架** 和 **高效共享策略**，实现 ConvMixer 1.9×压缩且精度提升。 | 通过实验指导的共享方案，兼顾 FLOPs 与参数；提供代码库。 | 图像分类（ImageNet）等通用视觉任务。 |
| **[3] SplitMixer** | *Fat Trimmed From MLP‑like Models* | 设计 **两类卷积混合**（深度可分 1‑D 空间混合 + 通道分段混合），在 CIFAR‑10/100 上以 **0.28M 参数** 达到 94% 精度，显著优于 MLP‑Mixer。 | 只使用 1‑D depthwise 卷积代替 2‑D，通道分段可共享或不共享，灵活构造多种变体。 | 小规模图像分类，移动端部署。 |
| **[25] VGNetG** | *Efficient CNN Architecture Design Guided by Visualization* | 基于 **特征图 + N×N 卷积核可视化** 提炼 **三条设计准则**，构建 **VGNetG**，在 ImageNet 上 0.99M 参数实现 67.7% Top‑1，显著比同等参数的网络更好。 | 引入 **固定边缘检测卷积** 替代可学习 depthwise，进一步压缩。 | 轻量级移动端图像分类。 |
| **[28] CADyQ** | *Content‑Aware Dynamic Quantization for Image Super‑Resolution* | **局部‑全局自适应位宽选择**：依据图像梯度均值与特征方差决定每层、每块的位宽；在多种 SR 网络上实现 **低于 8‑bit** 的量化且保持或提升 PSNR。 | 引入 **可训练位宽选择模块**，在不同内容区域灵活分配位宽。 | 超分辨率模型的部署（实时或边缘场景）。 |
| **[55] Towards Efficient Adversarial Training on Vision Transformers** | 通过 **Attention‑Guided Patch Dropping** 在对抗训练阶段削减自注意力计算量，仅用 65% 时间即可达到 ImageNet 对抗鲁棒性 SOTA。 | 利用自注意力的显著性信息，动态删除不重要的 patch。 | ViT 对抗训练，为安全关键应用提供可行方案。 |
| **[21] AdaNeRF** | *Adaptive Sampling for Real‑time Rendering of Neural Radiance Fields* | 将 **采样网络** 与 **着色网络** 双分支，训练时逐步稀疏化采样点，实现 **实时渲染** 且保留 NeRF 质量。 | 固定采样位置 + 阶段稀疏，引入 **双网络协同训练**。 | 新视图合成、AR/VR 实时渲染。 |
| **[31] LocVTP** | *Video‑Text Pre‑training for Temporal Localization* | 对 VTP 进行 **细粒度 clip‑word 对齐** 与 **时序感知对比损失**，显著提升检索与定位双任务。 | 兼顾粗/细粒度对齐，提升时序推理能力。 | 视频检索、时序定位。 |

### 2. 3D‑感知、跨模态融合与几何约束

| 论文号 | 标题 | 核心贡献 | 方法亮点 | 任务/应用 |
|--------|------|----------|----------|-----------|
| **[5] SURF‑GAN + StyleGAN** | *Injecting 3D Perception of Controllable NeRF‑GAN into StyleGAN* | 提出 **SURF‑GAN**（可在无监督下学习语义属性的 3D‑aware GAN），并 **蒸馏** 到 StyleGAN，实现 **显式姿态控制** 与高分辨率 3D 生成。 | 结合 NeRF‑GAN 与 StyleGAN 的优势，保持 2D 生成的编辑能力。 | 高保真人像编辑、可解释 3D 生成。 |
| **[24] AutoAlignV2** | *Deformable Feature Aggregation for Dynamic Multi‑Modal 3D Object Detection* | 引入 **Cross‑Domain DeformCAFA**（稀疏可学习采样点）降低全局注意开销，提升跨模态（LiDAR + RGB）特征融合效率；在 nuScenes 上 **NDS 72.4**。 | 通过 **稀疏采样 + 增强容错** 解决标定误差。 | 自动驾驶多模态 3D 检测。 |
| **[61] DeMF** | *Object‑Focused Image Fusion for 3D Object Detection* | **DeMF** 将图像特征投射到点云 2D 投影位置后 **自适应聚合**，在 SUN RGB‑D 上提升 **+2.1 mAP@0.25**。 | 只在目标级别融合，避免全局噪声。 | 室内点云 3D 检测。 |
| **[80] DEVIANT** | *Depth EquiVarIAnt Network for Monocular 3D Object Detection* | 首次在单目检测中使用 **深度等变卷积**（基于尺度等变 steerable block），实现对投影深度的等变性，提升 KITTI / Waymo 上的 **深度一致性**。 | 深度等变性强迫网络学习一致深度估计。 | 单目 3D 检测。 |
| **[69] Omni3D + Cube‑R‑CNN** | *Large Benchmark and Model for 3D Object Detection in the Wild* | 合并 7 公开数据集，创建 **234k 图像、3M 实例、98 类** 的 **Omni3D**；提出 **Cube‑R‑CNN** 能兼容不同相机内参，显著超过已有方法。 | 大规模跨域标注、统一检测框架。 | 通用 3D 检测（城市、室内、无人机等）。 |
| **[71] Generalizable Patch‑Based Neural Rendering** | *Patch‑wise Neural Rendering without Deep Features* | 直接从 **原始图像补丁** 通过 **Transformer** 预测光线颜色，无需深特征或体渲染；在未见场景上优于 SOTA。 | **Epipolar‑based补丁采样 + 线性投影**，显著提升跨场景泛化。 | 新视图合成、跨场景渲染。 |
| **[72] Neural Pixel Composition (NPC)** | *3D‑4D View Synthesis from Multi‑Views* | 构造 **像素级别的颜色‑深度信息聚合**，通过 MLP 完成 **稀疏多视图到连续 3D‑4D** 合成，训练仅几秒‑十分钟即可收敛。 | **像素级累积 + 多层感知机**，极快收敛。 | 多视图合成、稀疏重建。 |

### 3. 视频理解、时空建模与高效推理

| 论文号 | 标题 | 核心贡献 | 方法亮点 | 主要应用 |
|--------|------|----------|----------|----------|
| **[6] RAVOS** | *Region Aware Video Object Segmentation with Deep Motion Modeling* | 引入 **ROI‑驱动** 的 VOS 框架，使用 **运动轨迹记忆** 降低冗余；在 DAVIS 上 **86.1 J&F 42 FPS**。 | 仅在预测 ROI 上提取特征，显著提升速度。 | 半监督 VOS、实时交互分割。 |
| **[33] TSQNet** | *Temporal Saliency Query Network* | 使用 **类‑特定查询** 与 **帧‑级相似度** 来挑选显著帧；在 ActivityNet、FCVID、Mini‑Kinetics 上取得 SOTA。 | 将类别信息嵌入帧筛选过程，避免无意义帧。 | 高效视频分类。 |
| **[35] NSNet** | *Non‑saliency Suppression Sampler* | 生成 **伪标签区分 salient / non‑salient** 帧；多层注意力融合显著帧与非显
