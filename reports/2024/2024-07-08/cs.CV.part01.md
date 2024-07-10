# 2024-07-08 · cs.CV · Part 1/1

> 论文数：115 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑07‑08 Computer Vision (cs.CV) 当日研究动态报告**  
（共 115 篇最新 arXiv 论文，全文基于论文摘要撰写，未做任何捏造或推断）

---

## 一、热点方向概览

| 序号 | 方向 | 论文数量（≈） | 关键关键词 |
|------|------|---------------|------------|
| 1 | **生成模型与图像合成** | 15 | StyleGAN、Diffusion、NeRF、Dynamic NeRF、3D 场景、图像差分描述、图像超分、Wavelet Conv |
| 2 | **多模态、跨模态与大模型** | 12 | 多模态图学习、LLM‑Agent、VLM、医学图谱、语言‑驱动图像/视频、文本‑条件扩散、视频‑文本‑音频生成 |
| 3 | **小样本 / Few‑Shot / 增量学习** | 10 | Ada‑Adapter、MF‑Adapter、Mamba‑FSCIL、CLIP‑Few‑Shot、少量标注的风格迁移 |
| 4 | **可解释性、公平性与鲁棒性** | 9 | SLIM、ESCOUTER、FairDiff、Neural‑Collapse‑Fairness、FALIP、WEAT、WIP‑based解释 |
| 5 | **医学影像 & 临床多任务** | 9 | Transfer / Self‑Supervised、Anatomy‑Pathology Seg、WSI‑VQA、MRI‑SR、血管图生成 |
| 6 | **视觉任务进化（检测、跟踪、分割、识别）** | 14 | GMC、PANS、反射物体检测、CaRe‑Ego、Audio‑Driven Talking‑Head、3D 目标检测、Hand‑Object 分割 |
| 7 | **自动驾驶与时空预测** | 7 | BEVWorld、MapsTP、GeoNLF、MSTF、GeoNLF、轨迹预测、HD Map‑Trajectory |
| 8 | **点云 / 3D 重建 & NeRF 系列** | 8 | Dynamic NeRF (D2RF)、GeoNLF、OSN、Ref‑MC2、CP‑NeRF、Point‑CMAE、3D Vessel Diffusion |
| 9 | **新数据集与基准** | 6 | RODD、MMIS、MiraData、KidSat、RODD、TAPVid‑3D |
| 10 | **其他创新方法** | 7 | Wavelet Conv、WTConv、Hybrid CIR (HyCIR)、Video‑STaR、Tile Compression、Squeeze Connection、Mamba‑UNet 等 |

> **总体趋势**：  
> 1. **生成模型向更高维度、跨模态与更少标注的方向统一**（Diffusion + LLM、NeRF + 深度‑模糊建模、图‑文本‑音频三模态协同）。  
> 2. **小样本学习与局部监督成为主流**（Ada‑Adapter、Momentum Auxiliary Network、HPFF），力图在算力受限或数据稀缺的实际场景中落地。  
> 3. **可解释性、鲁棒性与公平性的度量工具快速完善**（SLIM、ESCOUTER、FairDiff、WEAT），并被直接嵌入新模型的训练/测试流程。  
> 4. **自动驾驶与医学影像继续深化“多源多模态 → 统一表示 → 下游任务”**（BEVWorld、GeoNLF、WSI‑VQA、Anatomy‑Pathology Exchange）。  
> 5. **大规模基准与数据集不断涌现**，为新任务提供真实‑合成混合的评估平台（RODD、MMIS、MiraData、KidSat、TAPVid‑3D）。

---

## 二、代表性工作（每个热点方向挑选 1–2 篇）

### 1. 生成模型与图像合成  
- **Rethinking Image Skip Connections in StyleGAN2**  
  - 通过**数学分析**揭示传统 StyleGAN2 中的 image‑skip connection 本质是信息冗余。提出 **image‑squeeze connection**，在保持或提升合成质量的同时 **显著削减网络参数**。在 FFHQ、AFHQ 等多数据集上对比 SOTA StyleGAN2，验证了 PSNR/LPIPS 的统一提升。  
- **Ada‑Adapter: Fast Few‑shot Style Personalization of Diffusion Model**  
  - 只使用 **预训练 Diffusion + 预训练图像编码器**，在 3–5 张参考图上进行 **数分钟微调** 即可捕获细粒度艺术风格。相比 Zero‑Shot StyleGAN、DreamBooth，输出质量、风格多样性和训练效率均有显著优势。  

### 2. 多模态与跨模态大模型  
- **GTP‑4o: Modality‑prompted Heterogeneous Graph Learning for Omni‑modal Biomedical Representation**  
  - 将临床多模态（影像、基因、报告等）编码为 **异构图**，采用 **modality‑prompted graph completion** 填补缺失模态；引入 **knowledge‑guided hierarchical cross‑modal aggregation**（全局 meta‑path + 局部多关系聚合），在多模态医学基准上刷新 SOTA。  
- **GenArtist: Multimodal LLM as an Agent for Unified Image Generation and Editing**  
  - 将 **多模态 LLM（MLLM）** 设为 **工具调度器**，统一接入 SDXL、DALL‑E 3、Stable Diffusion 等图像生成/编辑工具。LLM 自动进行 **任务分解、子任务树构建、位置自动推理**，实现“生成‑编辑‑自校正”闭环。实验显示在复杂文字‑图‑编辑指令上超越单一模型。  

### 3. 小样本 / Few‑Shot / 增量学习  
- **MF‑Adapter: Learning to Adapt Category Consistent Meta‑Feature of CLIP for Few‑Shot Classification**  
  - 在 CLIP 高层语义特征之外，挖掘 **低层局部特征（LR）** 的类别一致性；通过 **Meta‑Feature Unit** 计算局部相似度并映射到特征空间，实现对新类的快速适配。实验在 miniImageNet、CIFAR‑FS 上显著优于 CoOp、Tip‑Adapter。  
- **Mamba‑FSCIL: Dynamic Adaptation with Selective State Space Model for Few‑Shot Class‑Incremental Learning**  
  - 采用 **线性时间复杂度的 Mamba SSM**，在同一网络内部生成 **Base‑branch（冻结）** 与 **Incremental‑branch（可调）** 两套投影；通过 **class‑sensitive selective scan** 防止新类学习侵蚀旧类特征，实现在 miniImageNet、CUB‑200 上的全新 SOTA。  

### 4. 可解释性、公平性与鲁棒性  
- **SLIM: Spuriousness Mitigation with Minimal Human Annotations**  
  - 通过 **human‑in‑the‑loop attention labeling** 只标记 <3% 样本，即可构建 **attention representation space**，筛选出特征平衡的数据子集，实现对 **spurious correlation** 的高效抑制，实验在 Waterbird、CelebA 等基准上与 SOTA 对手持平或更佳。  
- **ESCOUTER: Explainable Image Recognition via Enhanced Slot‑attention Based Classifier**  
  - 基于 **Slot‑Attention** 改进的分类网络，将解释信息 **直接融入最终置信度**，并提供 **positive/negative 解释**（为何属于/不属于某类）。在多种 XAI 指标上超越 Grad‑CAM、LIME，兼顾高识别准确率。  

### 5. 医学影像 & 临床多任务  
- **Transfer or Self‑Supervised? Bridging the Performance Gap in Medical Imaging**  
  - 在相同源数据上分别 **预训练 Transfer Learning 与 Self‑Supervised Learning**，在 **数据不平衡、稀缺、域不匹配** 场景下系统评估两者的 **准确率、收敛速度、鲁棒性**；提出实用指南帮助科研者在医学任务中快速选型。  
- **APEx: Anatomy‑Pathology Exchange**  
  - 利用 **查询式分割 Transformer** 同时输出 **解剖特征 query** 与 **病理特征 query**，并在 **混合特征空间** 中进行 **交叉混合**，显著提升 FDG‑PET‑CT 与 Chest‑X‑Ray 病理分割（提升 3.3% 以上）。  

### 6. 视觉任务进化（检测、分割、识别）  
- **GMC: A General Framework of Multi‑stage Context Learning and Utilization for Visual Detection Tasks**  
  - 将 **局部、语义、拓扑** 三类上下文统一到 **pre‑processing → training → post‑processing** 三阶段，可插拔到 **Faster‑RCNN、DETR、Transformer‑detectors**，在 **COCO、Pedestrian、Storefront** 上统一突破 SOTA。  
- **PANS: Probabilistic Airway Navigation System for Real‑time Robust Bronchoscope Localization**  
  - 融合 **Monte‑Carlo pose hypotheses** 与 **Depth‑based Motion Inference (DMI)**、**Bronchial Semantic Analysis (BSA)**，在 10 例真实支气管手术中实现 **6‑DOF 实时定位**，显著优于现有视觉定位方案。  
- **CaRe‑Ego: Contact‑aware Relationship Modeling for Egocentric Interactive Hand‑object Segmentation**  
  - 通过 **Hand‑guided Object Feature Enhancer (HOFE)** 与 **Contact‑centric Object Decoupling Strategy (CODS)** 明确手‑物接触关系，提升 Ego‑IHOS 在多域测试集上的 mIoU 超过 5% 以上。  

### 7. 自动驾驶与时空预测  
- **BEVWorld: A Multimodal World Simulator for Autonomous Driving via Scene‑Level BEV Latents**  
  - 将 **LiDAR、摄像头、雷达** 编码成 **统一 BEV latent**，并用 **latent BEV sequence diffusion** 进行 **多模态、长时序场景预测**；在 **nuScenes、Waymo** 上实现高质量未来场景生成，促进感知、规划的端到端训练。  
- **MSTF: Multiscale Transformer for Incomplete Trajectory Prediction**  
  - 针对 **轨迹缺失**（遮挡、感知盲区）引入 **Multiscale Attention Head (MAH)** 与 **Information Increment‑based Pattern Adaptive (IIPA)**，在 **Waymo Open Motion Dataset** 上超越 SOTA，显著降低 ADE/FDE。  

### 8. 点云 / 3D 重建 & NeRF 系列  
- **Dynamic Neural Radiance Field From Defocused Monocular Video (D2RF)**  
  - 在动态 NeRF 基础上加入 **层次化景深 (DoF) 体积渲染**，直接对 **defocus blur** 进行建模，实现 **all‑in‑focus** 的新视图合成，针对缺焦序列构造专用数据集，实验表明在 PSNR/SSIM 上领先 1‑2 dB。  
- **GeoNLF: Geometry guided Pose‑Free Neural LiDAR Fields**  
  - **几何先验**（点云配准）用于指导 **pose‑free NeRF** 的全局重建；引入 **selective‑reweighting** 与 **几何约束** 有效防止稀疏视角导致的局部最小。NuScenes、KITTI‑360 实测优于 Pose‑Free 方案 3%‑5% 的 mAP。  

### 9. 新数据集与基准  
- **RODD: Reflected Object Detection Benchmark**（10 类、21 059 张）提供真实/反射对象的统一标注，基准实验显示五大检测器在**反射对象**上 mAP 下降 15% 以上，凸显该子任务的特殊挑战。  
- **MiraData** 与 **MiraBench**：面向 **长时段、高运动强度** 视频（>30 s）提供结构化四视角描述，配套 **3D‑一致性、轨迹强度** 评价指标，为 Sora、Video‑Diffusion 等大模型的时空一致性提供新评估维度。  

---

## 三、新颖方法细节（按技术路线拆解）

### 1. 网络结构改进与轻量化
| 方法 | 核心创新 | 目的/优势 |
|------|----------|-----------|
| **Image Squeeze Connection**（StyleGAN2） | 将 skip‑connection 中的 **高维
