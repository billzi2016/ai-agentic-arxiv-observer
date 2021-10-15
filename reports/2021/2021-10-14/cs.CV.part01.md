# 2021-10-14 · cs.CV · Part 1/1

> 论文数：43 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑10‑14 cs.CV 每日研究动态报告  

**总览**：本日共收录 43 篇计算机视觉（cs.CV）论文，涉及 **迁移学习、视频理解、弱/半监督分割、模型鲁棒性、跨模态零样本学习、三维重建与形体建模、视觉导航与机器人、数据集/资源建设、轻量化/非深度网络、生成式图像恢复与编辑、以及若干交叉应用**。  
下面按照热点方向进行归类、提炼核心贡献，并在每个方向给出代表性工作、创新方法及未来值得关注的趋势。

---

## 1. 热点方向概览

| 方向 | 涉及篇数 | 关键关键词 |
|------|----------|-------------|
| **迁移学习与预训练模型评估** | 1 | Torchvision、Transfer Learning、SpinalNet |
| **视频行为识别 & 视频‑语言理解** | 4 | 牛只识别、CLIP‑Enhanced、VALUE、Action‑Recognition Challenge、视频检索 |
| **弱监督/半监督语义分割 & 多任务学习** | 5 | WSSS、Pixel‑to‑Prototype Contrast、SemiMTL、Semantics + Depth、BatchNorm SEAT |
| **模型鲁棒性与对抗攻击** | 4 | Nuisance‑label Supervision、SDRO、高层特征对抗扰动、Perturber 可视化平台 |
| **零样本学习与跨模态对齐** | 2 | RSAN、Vision‑Language Inference、CLIP‑Enhanced |
| **三维重建、统计形状建模、点云处理** | 5 | DeepSSM、NeRS、Neural Reflectance Surfaces、非局部点云过滤、DeepMoCap |
| **视觉导航、机器人目标定位** | 3 | SGoLAM、Self‑Supervised Global Map Consistency、Equivariant Augmentation |
| **大规模/专用数据集与资源** | 4 | HUMAN4D、GTA‑Human、Cow‑Video Dataset、Art‑Concept Multimodal Frames |
| **轻量化/非深度网络结构** | 2 | Non‑Deep Networks、Task‑Driven Low‑Memory Enhancement |
| **生成式图像恢复与编辑** | 3 | Blind Deconvolution VBA‑Unroll、RGB‑D Inpainting GAN、Free‑viewpoint Appearance Editing |
| **其他交叉应用** | 7 | 4D 航班轨迹预测、服装风格迁移、口型读取、社交概念建模、声学说话检测、相机校准的动态变形、点云过滤、CNN鲁棒性交互分析、等 |

---

## 2. 代表性工作详解

### 2.1 迁移学习与预训练模型评估  
**[1] A Comprehensive Study on Torchvision Pre‑trained Models for Fine‑grained Inter‑species Classification**  
- **任务**：在四个细粒度数据集（10 猴种、225 鸟种、Fruits‑360、Oxford‑102 Flowers）上比较 Torchvision 中的所有预训练模型。  
- **方法**：统一数据增强、相同训练协议；分别使用标准全连接层和 **SpinalNet**（一种分段式全连接结构）进行特征映射。  
- **核心发现**：多数模型在细粒度任务上受分辨率、类别数影响显著；**SpinalNet** 在 8/9 个实验中提升 0.5%–2.3% 的准确率，说明将全连接层拆分为多段、层级递进的方式有助于细粒度特征的利用。  
- **意义**：提供了实用的模型选型指南，为资源受限的细粒度生物分类提供了“入门模板”。  

### 2.2 视频行为识别 & 视频‑语言理解  
**[2] Video‑based cattle identification and action recognition**  
- **任务**：在真实养牛场环境中，使用单摄像头视频实现 **个体识别** 与 **饮水/吃草行为** 检测。  
- **贡献**：构建首个公开 **牛只视频数据集**（包括原始视频与细粒度标注），并利用两支 **ResNet‑3D** 视频分类网络实现 81.2% 的身份识别、84.4% 的饮水、94.4% 的吃草检测。  

**[6] A CLIP‑Enhanced Method for Video‑Language Understanding**（VALUE Challenge）  
- **方法**：在 VALUE 基准上，将 **CLIP**（图像‑文本对齐的大规模预训练模型）作为视觉‑语言特征提取器，并通过 **多模态融合、时序池化** 等设计，使整体得分从 57.58 提升至 60.00（+2.4%）。  

**[41] “Knights”: First Place Submission for VIPriors21 Action Recognition Challenge**  
- **创新点**：结合 **Temporal Contrast** 自监督预训练、**Video Transformer** 与 **光流** 双模态；在仅 10% 数据量的 Kinetics‑400‑ViPriors 上取得 73% 的 Top‑1 准确率，证明 **自监督+Transformer** 在小样本动作识别中的高效性。  

**[13] Coarse to Fine: Video Retrieval before Moment Localization**  
- **任务**：VCMR（视频语料库时段检索）先检索相关视频，再在检索到的视频中定位精确时段。  
- **技术**：在全局相似度匹配之上加入 **特征融合层**（对 query 文本与 video 多尺度特征进行交叉融合），显著提升检索‑定位一体化的效果。  

### 2.3 弱监督/半监督语义分割 & 多任务学习  
**[3] Weakly Supervised Semantic Segmentation by Pixel‑to‑Prototype Contrast**  
- **核心**：提出 **Pixel‑to‑Prototype Contrast**，在两视图之间施加特征一致性、在同一视图内部实现类内紧凑、类间分散；可无改动接入任意 WSSS 基线。  
- **实验**：在 PASCAL VOC 2012 上，基于 SEAM 的种子 mIoU 从 55.4% 提升至 61.5%；整体分割 mIoU 从 70.8% 提升至 73.6%，刷新 SOTA。  

**[12] Semi‑supervised Multi‑task Learning for Semantics and Depth**  
- **问题**：单一数据集往往缺乏全部任务标注（语义分割 + 深度），导致多任务学习受限。  
- **解决方案**：通过 **Adversarial Domain‑aware Discriminator** 将来自不同数据集的未标记图像拉进统一特征空间；利用 **伪标签** 与 **对抗对齐** 同时优化两个任务分支。  
- **结果**：在 Cityscapes、KITTI、Remote‑Sensing 等跨域基准上，达成 **语义+深度** 双任务的显著提升。  

**[22] Domain Adaptation on Semantic Segmentation with Separate Affine Transformation in Batch Normalization**  
- **创新**：将 Batch Normalization 中的共享仿射变换拆分为 **Separate Affine Transformation (SEAT)**，对每个域独立学习 γ、β。  
- **效果**：在 UDA 设定下（源域 GTA5 → 目标域 Cityscapes）提升 mIoU 超过 2%，且实现 **轻量级、即插即用** 的特性。  

### 2.4 模型鲁棒性与对抗攻击  
**[4] Nuisance‑Label Supervision: Robustness Improvement by Free Labels**  
- **概念**：利用 **“无关标签”(nuisance labels)**（如衣服颜色、背景）作为额外监督，强制特征对这些干扰因素保持不变。  
- **获取方式**：通过 **数据增强**（如随机颜色抖动）或 **合成数据** 自动生成噪声标签，无需额外人工标注。  
- **实验**：在 HMDB51、UCF‑101 动作识别中，对 ImageNet‑C、ImageNet‑P 等图像腐蚀与外观变化的鲁棒性提升显著。  

**[10] Adversarial examples by perturbing high‑level features in intermediate decoder layers**  
- **方法**：在 **Encoder‑Decoder** 结构的 **decoder 中层** 直接施加扰动，使生成的对抗样本在 **高层语义特征** 上产生变化（如鸟喙加长、颜色偏移），而不是像素级噪声。  
- **优化**：最小化 **Wasserstein 距离** 并满足误分类约束，使用 **投影梯度** 保证每一步可行。  
- **结果**：在 MNIST 与 ImageNet 上攻击成功率接近 100%，且对基于 **Steganographic 防御** 或 **对抗训练** 的模型仍保持强攻击力。  

**[35] Interactive Analysis of CNN Robustness (Perturber)**  
- **产品**：基于 Web 的交互式平台，支持 **相机、光照、几何、形变、对抗噪声** 等多维度场景扰动，实时可视化 CNN 激活与预测变化。  
- **价值**：帮助研究者快速定位模型薄弱环节，验证 **对抗训练**、**数据增强** 等鲁棒性手段的实际效果。  

### 2.5 零样本学习与跨模态对齐  
**[5] Region Semantically Aligned Network for Zero‑Shot Learning**  
- **动机**：传统 ZSL 依赖全局特征导致 **区域信息丢失**；未见类别往往与已见类别共享局部视觉片段。  
- **技术**：直接使用 **Image Encoder 的空间特征图**（未池化），为每个 **语义属性** 分配专属区域；通过 **属性回归** 正则化提升视觉‑语义对齐。  
- **实验**：在 CUB、AwA2、SUN 等 ZSL 基准上，平均提升 2–5% 超过最新方法。  

**[8] Semantically Distributed Robust Optimization for Vision‑and‑Language Inference**  
- **目标**：提升 V&L 模型对 **同义、反义、否定、重述** 等语言扰动的稳健性。  
- **方法**：**SDRO** 在训练阶段对输入文本做一系列 **语言变换**，在 **分布式鲁棒优化** 框架中学习统一的损失；推理时采用 **模型集成**（每个变换产生一个子模型）提升鲁棒性。  
- **结果**：在 NLVR²（图像）和 VIOLIN（视频）上均实现显著性能提升，并对 **对抗文字攻击** 有较好防御。  

### 2.6 三维重建、统计形状建模、点云处理  
**[7] DeepSSM: A Blueprint for Image‑to‑Shape Deep Learning Models**  
- **任务**：直接从 3D 医学影像预测 **统计形状模型 (Statistical Shape Model)** 的低维描述符，省去传统的分割‑配准‑优化流水线。  
- **创新**：使用 **两种网络结构**（ResNet‑style 与 UNet‑style）并引入 **模型驱动的数据增强**（在形状空间随机采样），实现从单张 CT/MRI 到形状系数的端到端映射。  
- **表现**：在 3 个医学数据集（肝脏、胸椎、乳腺）上，重建误差与 SOTA SSM 差距 ≤ 3%，并在下游 **疾病分类** 中带来同等或更好效果。  

**[32] NeRS: Neural Reflectance Surfaces for Sparse‑view 3D Reconstruction in the Wild**  
- **核心**：提出 **NeRS**，一种 **隐式表面** (而非体素) 表示，保证 **水密**（无孔洞）且可学习 **BRDF**（漫反射、镜面反射、环境光）分解。  
- **数据**：使用 **在线商城** 的少视角、多视角商品图像（相机参数粗糙）进行实验，展示在视角极度稀
