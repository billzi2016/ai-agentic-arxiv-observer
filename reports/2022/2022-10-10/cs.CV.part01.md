# 2022-10-10 · cs.CV · Part 1/1

> 论文数：68 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022‑10‑10 计算机视觉（cs.CV）日度研究动态报告**  
*共 68 篇论文（第 1/1 部分），覆盖视频质量评估、医学影像分割、Transformer 视觉模型、点云与三维重建、少样本学习、跨域适应、数据增强、可解释性等多条热点方向。下面按研究主题归类、概括核心贡献，并给出每篇工作的关键细节与实验说明，旨在为非专业读者提供清晰的技术全景，同时帮助研究者快速定位最新进展。*  

---

## 1. 热点方向概览  

| 方向 | 代表性子主题 | 关键技术/模型 | 主要数据集/实验 |
|------|--------------|---------------|-----------------|
| **视频质量评估 & 视频理解** | 无参考视频质量（NR‑VQA） | DCVQE / Divide‑and‑Conquer Transformer (DCTr) | LSVQ、KoNViD‑1k、LIVE‑VQC 等 |
| **医学影像分割 & 领域自适应** | Fundus 视网膜、半监督语义分割、少标签 UDA | Multi‑style Invariant Mechanism、Prototype Consistency、Prototype‑based Consistency Regularization | REFUGE、DRIVE、Cityscapes、Pascal VOC |
| **Transformer 在医学/生物/遥感等专业领域的迁移** | 超声视频、遥感 VQA、三维点云、主动学习 | HiCo、VBFusion、Memory Transformer Network、SpectralGV、LED‑Bert | 超声数据集（5 种），RS‑VQA（RSVQAxBEN/RSVQA‑LR），Waymo、KITTI |
| **少样本 / 增量 / 类别演进学习** | Few‑Shot 类增量、FSCIL、持续学习、LECO | Margin‑Based FSCIL、MTN、ARUBA loss、LECO 协议、FS‑DETR (prompting) | CIFAR‑100、miniImageNet、ImageNet‑1k、iNaturalist、COCO |
| **点云 / 三维重建 & NeRF 系列** | 点云检索、几何验证、无监督 3D 分割、NeRF 加速与改进 | SpectralGV、OGC、SiNeRF、NerfAcc、EVA3D | 3DMatch、Waymo Open Dataset、KITTI‑360、NeRFMM 基准 |
| **生成模型 & 跨模态编辑** | 文本驱动图像编辑、全景合成、Diffusion‑caption、DAAM 解释 | CSLA、HORIZON、CLIP‑Diffusion‑LM、DAAM | StyleGAN、Stable Diffusion、Flickr8k/Flickr30k |
| **数据增强、对抗与鲁棒性** | 视觉 RL 增强、Universal Adversarial Perturbations、标签噪声校正、噪声模型、Denoising Masked AutoEncoders | 对抗训练 + adapters、PLS 伪标签权重、Poisson‑Gaussian modeling、DMAE | ImageNet‑C、VisDA‑C、CIFAR‑10、ImageNet |
| **多任务与嵌入式部署** | 多任务 SLAM、边缘多任务感知、视觉‑语言嵌入、视觉问答偏置 | RDS‑SLAM、VBFusion、Multi‑Modal Fusion Transformer、DePT、Mask Query Transformer | TUM‑RGBD、RSVQAxBEN、Argoverse/Interaction/NuScenes |
| **工业与应用场景** | Logo 检测、商品视觉搜索、鸟类监测、雨雪去除、船舶定位、面部遮罩识别 | 跨域视觉搜索、LidarNAS、ARUBA、LMQFormer、Masked Face Recognition Ensemble | Flipkart 数据、Waterbird Aerial、GTAV‑NightRain、LFW‑Mask等 |

---

## 2. 代表性工作细分

### 2.1 视频质量评估（NR‑VQA）  
**[1] DCVQE: A Hierarchical Transformer for Video Quality Assessment**  
- **核心思路**：模拟人工标注的“分而治之”过程。首先提取帧级质量嵌入（QE），再把序列划分为若干 clip，使用两层 Transformer（分别负责 clip‑level QE 学习与帧‑level QE 更新），最后通过第三个 Transformer 将所有 clip‑level QE 融合为视频级 QE。该层级结构被称为 **Divide‑and‑Conquer Transformer (DCTr)**。  
- **创新点**：  
  1. **层次化特征更新**（帧 ↔︎ clip ↔︎ 视频），可重复多次提升质量特征表达。  
  2. **Correlation loss**：在训练时显式约束预测质量与标注顺序的相关性，提高对主观评分趋势的捕捉。  
- **实验**：在 LSVQ、KoNViD‑1k、LIVE‑VQC 等四个公开 NR‑VQA 数据集上显著超过现有基线（如 VSFA、RIRNet），且对不同压缩方式表现出强鲁棒性。  

### 2.2 医学影像分割 & 域自适应  
| 论文 | 任务 | 方法亮点 | 数据集 |
|------|------|----------|--------|
| **[2] Unsupervised Domain Adaptive Fundus Image Segmentation with Few Labeled Source Data** | 视盘/杯分割 | 1）**多样式搜索机制** 增强少量源数据的多样性；2）**前景原型一致性** 促使不同风格下的相同组织对齐；3）**跨风格自监督** 提升目标域分割精度。 | REFUGE、DRIVE、RIM‑ONE |
| **[3] Semi-supervised Semantic Segmentation with Prototype‑based Consistency Regularization** | 语义分割（半监督） | 融合 **线性预测器** 与 **原型预测器** 的一致性正则，强制同类特征聚向最近原型；结合 **CutMix** 与 **原型维护策略**；在 **Pascal VOC、Cityscapes** 上取得 SOTA。 |
| **[4] LAPFormer: A Light and Accurate Polyp Segmentation Transformer** | 胃肠道息肉分割 | **层次 Transformer Encoder** + **CNN Decoder**；提出 **Progressive Feature Fusion、Feature Refinement、Feature Selection** 模块，兼顾全局语义与局部纹理；在 **Kvasir、CVC‑Clinic、CVC‑ColonDB、CVC‑T、ETIS‑Larib** 上实现高精度、轻量化。 |
| **[5] Deep Learning for Logo Detection: A Survey** | LOGO 检测综述 | 系统梳理 **公开数据集**（如 FlickrLogos‑32、Logo‑2K），分析 **检测策略、学习范式**，并展望 **智能交通、品牌监控、版权合规** 场景的挑战。 |

### 2.3 深度度量学习与特征对齐  
| 论文 | 贡献 | 关键技术 |
|------|------|----------|
| **[6] Contrastive Bayesian Analysis for Deep Metric Learning** | 将 **贝叶斯后验** 融入对比学习，直接建模 **特征相似度 → 类标签** 的条件概率；提出 **Contrastive Bayesian Loss** 与 **Metric Variance Constraint**，提升对未见类的泛化。 | 对比贝叶斯分析、方差约束 |
| **[25] BoundaryFace: A mining framework with noise label self‑correction for Face Recognition** | 从 **决策边界** 视角出发，设计 **硬样本挖掘 + 噪声标签自纠正** 模块，解决大规模人脸数据的标签噪声问题；在 **MegaFace、LFW、ICDAR** 等基准上取得领先。 | 噪声自纠正、边界聚焦 |

### 2.4 持续学习 / 类别增量  
| 论文 | 任务 | 方法要点 |
|------|------|----------|
| **[7] A Simple Baseline that Questions the Use of Pretrained‑Models in Continual Learning** | 经典 **Split‑CIFAR‑100、CoRe‑50** | 只使用 **冻结的预训练特征 + 最近均值分类 (NMC)**，不进行任何微调；在 10‑Split‑CIFAR‑100 上达 **88.53%**，超过多数基于同一预训练 Transformer 的 SOTA。 |
| **[12] A Memory Transformer Network for Incremental Learning** | 类增量学习 (ImageNet‑1k、Google‑Landmarks‑1k) | 将 **记忆库** 与 **Transformer** 融合，在预测时显式聚合最近邻信息，实现 **记忆‑Transformer 聚合**，显著提升新旧类保持。 |
| **[17] Margin‑Based Few‑Shot Class‑Incremental Learning** | FSCIL | 通过 **类级过拟合 (Class‑Level Overfitting, CO)** 视角解释 “margin‑冲突”，并在训练时加入 **额外约束** 抑制 CO，实验在 CIFAR‑100、CUB‑200、miniImageNet 上刷新记录。 |
| **[61] Continual Learning with Evolving Class Ontologies** | 逐步细化类别本体 (LECO) | 提出 **LECO 协议**，比较 “重新标注旧数据” vs “新增标注新数据”，并结合 **半监督/部分标签学习** 达到几乎 “oracle” 水平。 |
| **[64] Fast Hierarchical Learning for Few‑Shot Object Detection** | Few‑Shot 检测 | 将新类视为 **基类的子类**，采用 **层次化优化** 替代 SGD，显著加速收敛且不牺牲基类性能。 |
| **[46] FS‑DETR: Few‑Shot Detection Transformer with prompting** | Few‑Shot 检测 (无需微调) | 在 DETR 框架中加入 **视觉 Prompt** 与 **伪类嵌入**，实现 **即插即用** 的检测，匹配甚至超越微调基线。 |

### 2.5 点云、3D 分割与 NeRF 系列  
| 编号 | 任务 | 方法核心 |
|------|------|----------|
| **[8] Spectral Geometric Verification** | 点云检索、度量定位 | **SpectralGV**：利用两点云对应图的最优谱分数作为几何兼容度，无需逐对配准，计算并行，显著提升大型定位系统的召回与姿态精度。 |
| **[9] OGC: Unsupervised 3D Object Segmentation from Rigid Dynamics of Point Clouds** | 完全无监督 3D 分割 | 通过 **刚体运动一致性** 为监督信号，联合 **对象分割网络、场景流估计器、几何一致性模块**；在室内外 5 大数据集上实现 **类实例分割** 的领先水平。 |
| **[19] SiNeRF: Sinusoidal Neural Radiance Fields** | Joint pose 与场景重建 | 引入 **Sinusoidal 激活** 与 **Mixed Region Sampling (MRS)**，解决 NeRFmm 在 joint 优化中的系统性次优问题，提升图像合成质量与姿态估计精度。 |
| **[47] NerfAcc: A General NeRF Acceleration Toolbox** | NeRF 加速 | 基于 **Instant‑NGP** 提供 **Python API**，兼容 **静态/动态/无界** 场景，显著降低渲染时间，已对 **Instant‑NGP、Mip‑NeRF 等** 进行 benchmark。 |
| **[54] EVA3D: Compositional 3D Human Generation from 2D Image Collections** | 3D 人体生成 | 将人体拆解为 **局部体素 (part‑wise NeRF)**，配合 **姿态引导采样**，在仅 2D 图像的情况下实现几何与纹理的高保真生成。 |
| **[65] LidarNAS** | 3D 点云网络 NAS | 将 3D 网络抽象为 **视图变换 + 神经层** 的模块化描述，进而进行 **进化 NAS**；在 Waymo Open Dataset 上突破 SOTA，发现 **车辆 / 行人** 共享宏观结构。 |

### 2.6 多模态 / 跨模态生成与编辑  
| 论文 | 应用 | 创新点 |
|------|------|--------|
| **[13] Bridging CLIP and StyleGAN through Latent Alignment (CSLA)** | 文本驱动图像编辑、GAN 逆向、文字‑图像生成 | 1）**数据无依赖的潜空间映射训练**；2）**时间相对一致性** 解决不同潜空间的分布偏差；3）**自适应风格混合** 精细控制编辑方向；实现 **Zero‑Optimization** 多模态编辑。 |
| **[16] HORIZON: High‑Resolution Semantically Controlled Panorama Synthesis** | 360°全景合成 | 通过 **球面建模 + 并行解码** 解决畸变与边界不连续；支持 **图像 & 文本双向语义控制**，在室内/室外数据上取得 **SOTA** 定量/定性结果。 |
| **[20] CLIP‑Diffusion‑LM** | 图像标题生成（非自回归） | 将 **扩散概率模型** 用于 **文本解码**，仅需少量迭代即可生成 caption；在 **Flickr8k / Flickr30k** 上取得 **BLEU‑4 0.2470**（全数据混合）。 |
| **[52] What the DAAM: Interpreting Stable Diffusion Using Cross Attention** | 大模型可解释性 | 将 **Stable Diffusion** 的交叉注意力映射上采样聚合生成 **像素级归因图**；分析 **句法依存** 对图像像素的影响，首次在大规模扩散模型层面提供 **可视语言** 解释。 |
| **[51] SCAM! Transferring humans between images with Semantic Cross Attention Modulation** | 主体/姿态迁移（跨图像） | 采用 **Semantic Attention Transformer Encoder** 为每个语义区域生成多潜向量，并通过 **Cross‑Attention Modulation** 完成 **subject transfer**（保留细节、背景同步），在 **iDesigner、CelebAMask‑HD** 上刷新 SOTA。 |

### 2.7 数据增强、对抗鲁棒与噪声建模  
| 论文 | 关键方法 | 实验结论 |
|------|----------|----------|
| **[22] A Comprehensive Survey of Data Augmentation in Visual Reinforcement Learning** | 综述 **DA 在视觉 RL** 的系统框架、分类与实验基准 | 提供统一 taxonomy，覆盖 **随机、策略、视觉‑几何、域随机化** 等；对比显示 **DA 能显著提升样本效率与跨域泛化**。 |
| **[30] Universal Adversarial Perturbations: Efficiency on a small image dataset** | 重现 **UAP** 在小网络/小数据集上的效率 | 证实在 **CIFAR‑10** 小模型上也能找到高效通用扰动，验证 UAP 的普适性
