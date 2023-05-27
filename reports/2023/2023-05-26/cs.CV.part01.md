# 2023-05-26 · cs.CV · Part 1/1

> 论文数：64 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑05‑26 计算机视觉（cs.CV）每日研究动态报告**  
*共计 64 篇论文（第 1/1 部分）*  

---

## 一、热点方向概览

| 方向 | 主流任务/应用 | 代表性创新点 | 关键论文（序号） |
|------|--------------|--------------|------------------|
| **大规模标注数据与自动标注流水线** | 行为识别、文档线段检测、工业缺陷检测 | 预检测‑跟踪+专家校正、利用自监督特征进行数据清洗 | ①、31、40 |
| **跨模态检索与多模态对齐** | 图文检索、开放词汇视频实例分割、跨模态零样本学习 | 列表式排序（Smooth‑NDCG）、InstFormer‑CLIP‑Adapter、概念感知适配器 | ②、23、24 |
| **多光谱/多模态目标检测** | RGB‑T 行人检测、热成像目标检测、医学/水下检测 | 目标感知特征融合（TFDet）、实例占据预测（BEV‑IO） | ③、22、62 |
| **开放世界/零样本推理** | 动作推理、视频分割、部分分割、OOD 检测 | 神经符号推理框架 ALGO、CAS‑SAM、OpenVIS‑InstFormer、HEAT、One‑Class‑Anything | ④、13、19、30、48 |
| **持续学习 / 记忆受限学习** | 在线连续学习、增量少样本学习 | 记忆摘要（SSD）、平衡监督对比学习（Balanced S‑CL） | 5、12 |
| **医学与农业专用检测** | 乳腺病灶、舌咽镜、畜牧行为、脑影像疾病诊断 | 完全专用检测+NAS（FSD）、几何‑图卷积（GEVNet） | 6、7、8、11 |
| **网络结构与训练技巧** | 视觉语言模型轻量适配、特征图增强、视觉 Transforme r 参数压缩 | Concept‑aware adapters（CAILA）、三塔对齐（3T）、Prompt Condensation、COMCAT ViT 压缩 | 9、34、52、53 |
| **生成模型在视觉中的新应用** | 文本驱动视频编辑、图像隐写、脑‑图像解码、快速逆扩散 | ControlVideo‑LoRA、CRoSS‑Diffusion、双对比自编码 + Diffusion、Shortcut Sampling | 43、27、49、29 |
| **视觉推理与导航** | 视觉‑语言导航、嵌入式对象检索、几何增强导航 | NavGPT‑零‑shot推理、GeoVLN‑Slot‑Attention、Task‑Driven Lens Design | 33、44、46 |
| **其它实用工具 & 数据集** | 代码库、工具箱、数据质量审计、文档对象检测 | SelfClean、SSSegmenation、Live‑ASL‑Letter、CVB、CVAT 注解流水线 | 1、31、40、41、47 |

> **总体趋势**：  
> 1. **从“闭域‑大模型”向“开放世界‑少标注”转移**——多篇工作借助大型预训练模型（CLIP、Stable Diffusion、GPT‑类）配合符号知识或自监督特征，实现零样本或少监督的任务扩展。  
> 2. **多模态融合更注重噪声抑制与特征对比**——目标感知融合（TFDet）与实例占据预测（BEV‑IO）等方法在保持高精度的同时显著降低误检。  
> 3. **记忆与数据质量成为在线学习瓶颈**——SSD 通过对流数据进行梯度级摘要、SelfClean 用自监督特征捕获数据污染，表明“数据本身的质量”和“记忆的利用率”已成为提升模型鲁棒性的关键。  
> 4. **生成模型不再仅是合成**——Diffusion 在隐写、视频编辑、脑‑图像解码等跨学科场景得到落地，展示了“生成模型+任务特化” 的新范式。  

---

## 二、详细论文拆解

### 1. 数据集与自动化标注

| 编号 | 题目 | 任务 & 数据集 | 方法亮点 | 实验/结果 |
|------|------|-------------|----------|-----------|
| **①** | **CVB: A Video Dataset of Cattle Visual Behaviors** | 502 条 15 s 牧场牛群视频，11 种行为标签；使用 CVAT 体系。 | 先用预训练检测‑跟踪模型自动生成轨迹 → 专家在 CVAT 中微调；将数据转为 AVA 格式并基于 SlowFast 进行行为识别。 | 初步 SlowFast 结果显示能够高置信度定位牛只并识别常见行为，为后续农牧业行为识别提供标准基准。 |
| **31** | **Linear Object Detection in Document Images using Multiple Object Tracking** | 文档线段（划线、删线、波纹等）检测；复现 1994 年 Kalman‑MOT 方法。 | **MOT 框架**+公开数据集与评估指标；对比现代分割检测器，展示在曲线、擦除、交叉等复杂情况的优势。 | 公开实现并提供多种 tracking 策略，复现结果表明在像素级分割上优于最新语义分割模型。 |
| **40** | **Intrinsic Self-Supervision for Data Quality Audits** | 检测 ImageNet‑1k、Food‑101N、STL‑10 等公开数据集中的离题图、重复图、标注错误。 | 结合上下文感知自监督特征 + 距离指示器，实现 **ranking** 与 **scoring** 两种清洗模式。 | 在真实污染数据上发现约 16% 问题，清洗后显著提升模型评估可信度，刷新了数据清洗的 SOTA。 |

> **趋势**：自动化标注+自监督质量审计正逐步取代人工密集标注，尤其在稀缺或大规模场景（畜牧行为、文档结构）表现突出。

---

### 2. 跨模态检索与多模态对齐

| 编号 | 题目 | 任务 | 创新点 | 实验亮点 |
|------|------|------|--------|----------|
| **②** | **Integrating Listwise Ranking into Pairwise-based Image-Text Retrieval** | 图文检索（ITR） | 在传统 **triplet / pairwise** 框架上引入 **Relevance Score Calculation** 与 **Smooth‑NDCG**（可微 NDCG）实现列表式排序；插件化，可直接挂到任意 pairwise ITR 模型。 | 在 Flickr30K、MS‑COCO 等基准上提升 Recall@1/5/10，代码已公开。 |
| **23** | **OpenVIS: Open-vocabulary Video Instance Segmentation** | 视频实例分割 + 开放词汇 | **InstFormer**：① 开放世界 mask 提议网络 + 对比实例 margin loss；② **InstCLIP**（CLIP + Instance Guidance Attention）提供跨模态 token；③ **Universal Rollout Association** 把追踪转为预测下一帧 token。 | 在 OpenVIS 基准（全类目+全帧）取得 SOTA；在传统全监督 VIS 任务上亦保持竞争性能。 |
| **24** | **PlaNeRF: SVD Unsupervised 3D Plane Regularization for NeRF Large-Scale Scene Reconstruction** | 大规模场景 NeRF 重建（几何精度） | **SVD‑Plane** 正则化 + **SSIM** 初始化，引入 **语义图**（仅 RGB+语义）实现几何约束；无需任何几何先验。 | 在 KITTI‑360 NVS 上渲染质量居首，几何误差显著低于其它正则化方案。 |

> **趋势**：跨模态检索从对齐方式向 **全列表**、**全视频** 拓展；对比学习与大模型（CLIP）结合成为提升开放词汇能力的主流。

---

### 3. 多光谱/多模态目标检测

| 编号 | 题目 | 任务 | 方法核心 | 性能概述 |
|------|------|------|----------|----------|
| **③** | **TFDet: Target‑Aware Fusion for RGB‑T Pedestrian Detection** | 多光谱（RGB+热成像）行人检测 | 目标感知特征对比提升 **特征对比度**，显著抑制假阳性；实现 **target‑aware fusion**。 | 在 KAIST、LLVIP、FLIR、M3FD 基准上实现 SOTA，且推理效率与传统模型相近。 |
| **22** | **BEV‑IO: Enhancing Bird's‑Eye‑View 3D Detection with Instance Occupancy** | 单目/多目 3D 检测（BEV 表示） | 新增 **Instance Occupancy Prediction (IOP)**（点级占据） + **Geometry‑aware Feature Propagation (GFP)**，对每条射线做自注意力加权。 | 在 nuscenes、Waymo 开放数据集上提升 0.2% 参数、0.24% FLOPs 下的检测 mAP，几何信息更完整。 |
| **62** | **DeepSeaNet: Improving Underwater Object Detection using EfficientDet** | 水下目标检测（噪声/浑浊） | 采用 **BiSkFPN**（BiFPN + skip）提升特征融合鲁棒性；对抗学习提升扰动下稳定性；提供 CAM 可解释性。 | 在 Brackish‑Dataset 上 mAP 达 98.63%，IoU 88.54%，显著优于 YOLO 系列与原 EfficientDet。 |
| **51** | **VoxDet: Voxel Learning for Novel Instance Detection** | 新实例检测（2D‑3D 跨模态） | **Template Voxel Aggregation (TVA)** 将多视图 2D 转为紧凑 3D voxel；**Query Voxel Matching (QVM)** 先估计旋转再比对 voxel。 | 在 LineMod‑Occlusion、YCB‑video、RoboTools 基准上超越多数 2D 方法，且速度更快。 |

> **趋势**：多光谱融合不再是简单拼接，而是 **目标感知**、**占据感知**或 **体素感知** 级别的深层融合，以降低噪声导致的误检。

---

### 4. 开放世界 / 零样本推理

| 编号 | 题目 | 任务 | 关键技术 | 实验表现 |
|------|------|------|----------|-----------|
| **④** | **Discovering Novel Actions from Open World Egocentric Videos with Object‑Grounded Visual Commonsense Reasoning** | 开放世界 egocentric 动作推断 | **ALGO**：① 神经‑符号 prompting（对象‑语言模型做噪声 oracle）② 基于 **能量模型** 与 **符号模式理论** 探索 plausible actions。 | 在 EPIC‑Kitchens、GTEA、Charades‑Ego 四数据集上实现竞争性零样本表现，证明可在未知标签空间中发现合理动作。 |
| **13** | **Detect Any Shadow: Segment Anything for Video Shadow Detection** | 视频阴影分割（使用 SAM） | 将 **Segment Anything Model (SAM)** 在 ViSha 上微调，配合 **Long‑Short‑Term Attention** 将首帧阴影 mask 传播至后续帧。 | 在 MAE、IoU 上显著超越现有方法，且推理速度更快。 |
| **19** | **Towards Open‑World Segmentation of Parts** | 类别‑无关的物体部位分割 | 将所有部位视作单一类别进行 **class‑agnostic** 训练；加入 **object‑aware** 约束（部位是对象的子集）以及 **pixel‑clustering + 对比学习** 的自监督迭代。 | 在 PartImageNet、Pascal‑Part 上取得持续提升，展示跨对象部位分割的可行路径。 |
| **30** | **Hybrid Energy Based Model in the Feature Space for Out‑of‑Distribution Detection** | OOD 检测 | **HEAT**：在预训练 backbone 的特征空间上融合 **Gaussian Mixture Model** 与 **Energy‑Based Model**，实现更稳健的密度估计。 | 在 CIFAR‑10/100 与 ImageNet OOD 基准上创下 SOTA。 |
| **48** | **Building One‑class Detector for Anything: Open‑vocabulary Zero‑shot OOD Detection Using Text‑image Models** | 零样本 OOD 检测（文本‑图像模型） | 利用 CLIP 等预训练 **text‑image** 模型，构造 **多粒度描述**（细粒度、粗粒度、自然语言）实现 **one‑class** OOD 检测。 | 在多种细粒度和分布迁移基准上均显著优于已有方法。 |
| **53** | **COMCAT: Towards Efficient Compression and Customization of Attention‑Based Vision Models** | ViT 结构压缩 | 通过对 **multi‑head attention** 的 **分解与重组**，实现高效压缩；在 DeiT‑small/base 上保留或提升精度。 | 参数降低约 30% 仍保持或提升 Top‑1，且对文本‑图像扩散模型的定制化训练加速 2.6×。 |

> **趋势**：**符号知识**、**能量模型**、**大模型的文本‑图像对齐**成为打开“未知标签空间”的关键手段，且多数方案兼具 **零样本** 与 **高效推理**。

---

### 5. 持续学习、记忆受限在线学习

| 编号 | 题目 | 任务 | 方法要点 | 效果 |
|------|------|------|----------|------|
| **5** | **Summarizing Stream Data for Memory‑Constrained Online Continual Learning** | 在线连续学习（记忆受限） | **SSD**：对流数据梯度信息进行 **摘要**（保持训练梯度与任务关系），生成信息量更大的压缩样本。 | 在 CIFAR‑100 连续学习设置下，记忆极限下提升 3%+ 准确率。 |
| **12** | **Balanced Supervised Contrastive Learning for Few‑Shot Class‑Incremental Learning** | FSCIL（少样本增量学习） | **Balanced Sup‑Contrastive Loss** 同时提升新任务特征与旧任务保持；统一 **classifier 初始化**；对基类/增量类同等对待。 | 在 CUB‑200、CIFAR‑100、mini‑ImageNet 上超过所有前沿方法，显著提升新任务学习与防忘记效果。 |

> **趋势**：在 **记忆极限** 和 **少样本** 环境下，**信息摘要** 与 **平衡对比学习** 正成为提升 replay 效率的核心思路。

---

### 6. 医学与专用检测（农业、医学、脑影像）

| 编号 | 题目 | 应用 | 方法亮点 |
|------|------|------|----------|
| **6** | **FSD: Fully‑Specialized Detector via Neural Architecture Search** | 医学病灶检测（DeepLesion） | 全自动 **NAS** 设计 backbone 与 task‑specific head；在二分类（二元病灶）上提升 3.1 mAP，参数削减约 40%。 |
| **7** | **Higher Order Gauge Equivariant CNNs on Riemannian Manifolds and Applications** | 球面 MNIST、神经影像（DLB/AD/PD） | **GEVNet**：基于 **Gauge‑Equivariant Volterra** 高阶卷积，实现空间扩展非线性交互且保持 **SO(3)** 等距性。 | 在球面 MNIST 上参数更省；在 dMRI 病理分类上结合 CKN 获得更佳微/宏观特征融合效果。 |
| **8** |
