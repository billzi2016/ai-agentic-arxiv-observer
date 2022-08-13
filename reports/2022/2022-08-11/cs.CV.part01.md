# 2022-08-11 · cs.CV · Part 1/1

> 论文数：35 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022‑08‑11  cs.CV 研究动态报告（共 35 篇）**  

---  

## Ⅰ. 当日热点方向概览  

| 方向 | 关联论文（编号） | 关键技术关键词 |
|------|----------------|----------------|
| **少样本 / 增量学习** | 1、2、12、15 | Few‑Shot Class‑Incremental Learning、Prototype Smoothing Hard‑mining Triplet、Semi‑Supervised Vision Transformer、Mixup‑Based Self‑KD |
| **跨模态生成与对齐** | 3、4、9、18、19、24、32 | Language‑guided face animation、MaskCLIP、Pixel‑Phrase Matching、跨模态蒸馏 (EEG → infrared video) 、Fairness analysis、Masked Image Pre‑training with language |
| **自监督、蒸馏与动量编码** | 8、13、14、20、22、23、25、28、29 | Dropout‑based Self‑KD、Projector‑only Momentum、Few‑shot Dynamic NeRF、Hybrid Transformer for Deepfake、Joint reconstruction‑segmentation、Differencing Self‑supervised pre‑training、Multi‑task FixMatch、PointTree、RelPose |
| **弱/半监督分割与检测** | 5、6、7、11、30、33、34 | Discriminative Dynamics Learning、Adaptive Implicit Regularization、Partial‑pool key‑point detection、PA‑Seg、Mahalanobis‑based anomaly detection、Anchor‑based detector scaling、Parasitic‑egg challenge |
| **鲁棒性与安全（对抗、检测偏差）** | 10、16、17、24、26、27 | Attentive‑Diversity Attack、PSUMNet、Unsupervised Morphing‑Attack Detection、Deepfake fairness analysis、Quality‑based Morphing Attack Detection、Optimal‑Transport based morphometry |
| **三维/点云/NeRF** | 14、28、29 | Few‑shot Dynamic NeRF、Relaxed K‑D‑tree Point Cloud Encoder、Probabilistic relative rotation |
| **高分辨率医学影像** | 35、30 | High‑resolution Convolutional Transformer (HCT)、Mahalanobis‑based solar‑cell defect detection |
| **产业化/大规模表格与供应链** | 31、32、33 | Table Structure Recognition‑Cell Type Classification、Masked Image Pre‑training with language, Autonoumous‑driving detection|

> **总体趋势**：  
> 1. **自监督 / 少样本** 仍是核心驱动力，尤其与 **蒸馏、动量编码** 结合，力求在数据稀缺或标签昂贵的场景保持性能。  
> 2. **跨模态对齐**（文本‑图像、EEG‑视频、图‑表）正从“粗粒度对齐”向 **细粒度、部件级对齐** 迁移，推动更真实的生成与更稳健的下游任务。  
> 3. **弱监督/半监督** 方法不断融合 **多任务学习**、**自适应正则化** 与 **图结构**，以兼顾标注成本和模型泛化。  
> 4. **安全/公平** 研究从对抗攻击扩展到 **数据偏差、质量驱动检测**，并提供大规模标注基准，凸显实际部署的伦理需求。  
> 5. **高分辨率医学/工业检测** 开始采用 **轻量化 Transformer** 与 **统计‑几何特征**（Mahalanobis、Optimal Transport）来平衡精度与计算资源。  

---  

## Ⅱ. 细分方向深度解读  

### 1. 少样本 / 增量学习  

| 编号 | 题目 | 核心贡献 |
|------|------|----------|
| **[1]** | *Memorizing Complementation Network for Few-Shot Class-Incremental Learning* | 提出 **MCNet**：通过 **ensemble 多模型互补记忆**，缓解旧类不可达与新类样本稀缺的两难。配合 **Prototype Smoothing Hard‑mining Triplet (PSHT) loss**，在特征空间同时拉开新类内部与旧类分布距离。实验在 CIFAR‑100、miniImageNet、CUB‑200 三个 FSCIL 基准上显著领先。 |
| **[2]** | *FIGO: Enhanced Fingerprint Identification Approach Using GAN and One‑Shot Learning* | 结合 **Pix2Pix** 进行低质指纹图像增强，再用 **孪生 CNN**（共享权重）实现 **one‑shot** 特征抽取，实现仅一张样本即可完成高准确率辨识。对比传统 Gabor‑filter 基线，显著提升 AFIS 系统鲁棒性。 |
| **[12]** | *Semi-supervised Vision Transformers at Scale* | 为 **ViT** 设计三阶段 SSL 流程：自监督 pre‑train → 有标签 fine‑tune → **EMA‑Teacher** + **Probabilistic pseudo‑mixup** 的半监督微调。**Semi‑ViT‑Huge** 在仅 1% 标签的 ImageNet 上取得 **80% top‑1**，显示 ViT 可在弱标签下保持竞争力。 |
| **[15]** | *MixSKD: Self‑Knowledge Distillation from Mixup for Image Recognition* | 将 **Mixup** 与 **Self‑KD** 结合：在原图与混合图之间进行 **feature‑map 与概率分布双向蒸馏**，并构建 **self‑teacher**（多层特征聚合）提供软标签。实验在 ImageNet 以及迁移至检测/分割任务上均优于同类自蒸馏和数据增强方法。 |

**共性**：均通过 **数据增强**（GAN、Mixup、伪标签）或 **模型集成**（ensemble、teacher‑student）在 **极少标注** 条件下提升特征区分度。**差异**：  
- **[1]** 侧重 **增量学习** 场景，强调 **旧知识保持**；  
- **[2]** 关注 **跨领域 (指纹)** 的 **one‑shot** 识别，使用 **GAN 生成** 提升图像质量；  
- **[12]** 针对 **Transformer** 架构的 **半监督** 训练技巧，重点是 **EMA‑Teacher 稳定性**；  
- **[15]** 将 **Mixup** 与 **Self‑KD** 融合，强调 **跨图像知识传递**。  

**值得关注的趋势**：少样本学习不再是单一模型的技巧，而是 **多模态/多任务协同**（如 GAN 生成、蒸馏、EMA） 的系统化设计。

---

### 2. 自监督、蒸馏与动量编码  

| 编号 | 题目 | 要点 |
|------|------|------|
| **[8]** | *Self‑Knowledge Distillation via Dropout* | **SD‑Dropout**：利用 **dropout** 采样生成多个子模型，对其 **后验分布** 进行 KL 散度蒸馏。无需额外参数或数据，兼容多种已有 Self‑KD 方法，提升分类、检测、分布迁移的 **泛化、校准、对抗鲁棒**。 |
| **[13]** | *On the Pros and Cons of Momentum Encoder in Self‑Supervised Visual Representation Learning* | 在 **SimCLR** 等 **momentum‑free** 框架中加入 **EMA**，分析动量对 **encoder 各层** 的影响。发现 **后段**（projector）波动大，动量仅在 **projector** 上即可获得与全网络动量相近或更好性能，显著降低 **双向前向** 计算成本。 |
| **[14]** | *FDNeRF: Few‑shot Dynamic Neural Radiance Fields for Face Reconstruction and Expression Editing* | 首个 **few‑shot** 动态 **NeRF**：通过 **Conditional Feature Warping (CFW)** 将不同表达的 2D 特征在 **view‑inconsistent** 条件下对齐，再构建 **radiance field** 实现 **跨人物** 的 3D 脸部重建与任意表情编辑。 |
| **[20]** | *Hybrid Transformer Network for Deepfake Detection* | 将 **XceptionNet** 与 **EfficientNet‑B4** 的特征在 **early‑fusion Transformer** 中融合，配合 **face cut‑out** 与 **random cut‑out** 增强，实现在 **FaceForensics++、DFDC** 上与更复杂模型相当的检测性能，且对 **小样本** 训练仍保持稳健。 |
| **[22]** | *Joint reconstruction‑segmentation on graphs* | 将 **图‑切分** 与 **图‑重建** 同时优化，使用 **交替最小化** 与 **卷积矩阵** 处理大规模图，从而在噪声/模糊图像上的 **重建‑分割** 质量均优于传统两步法。 |
| **[23]** | *Differencing based Self‑supervised pretraining for Scene Change Detection* | **DSP** 方法使用 **特征差分** 进行自监督预训练，学习 **变化区域** 的判别特征，并通过 **时间不变** 正则抑制光照/视角噪声。相比 **Barlow Twins** 与 ImageNet 预训练，在 SCD 数据集上不使用额外标注即可超越。 |
| **[25]** | *MultiMatch: Multi‑task Learning for Semi‑supervised Domain Generalization* | 将 **FixMatch** 扩展为 **多任务** 框架：每个 source 域为 **local task**，所有域共同构成 **global task**，使用 **独立 BN/分类头** 防止域间干扰，融合 **global+local** 伪标签提升 **SSDGl** 效果。 |

**共性**：**无额外标注**、**轻量化**、**跨任务/跨模态** 是这些工作共同的追求。它们通过 **模型内部扰动**（dropout、动量、特征扰动）或 **结构约束**（图、CFW）实现 **自我正则化**。  

**亮点对比**：  
- **[8]** 与 **[13]** 均聚焦 **内部知识蒸馏**，但前者侧重 **随机子模型**，后者侧重 **动量位置的局部化**。  
- **[14]** 将 **NeRF** 与 **few‑shot** 结合，是 **3D 重建** 方向的突破。  
- **[20]** 通过 **Transformer** 融合双 CNN，为 **Deepfake** 检测提供了 **轻量高效的混合架构**。  
- **[22]** 与 **[23]** 分别在 **图模型** 与 **差分自监督** 上探索 **重建‑分割/变化检测** 的统一学习。  

**趋势**：自监督正逐步从 **单模态特征学习** 向 **跨任务、跨模态、跨数据结构（图、3D）** 融合扩展，且 **动量/Dropout** 等“噪声”手段被系统化为 **正则化工具**。

---

### 3. 跨模态生成与对齐  

| 编号 | 题目 | 关键技术 |
|------|------|----------|
| **[3]** | *Language‑Guided Face Animation by Recurrent StyleGAN‑based Generator* | **Recurrent motion generator** 将语言描述的 **语义 + 动作** 转化为连续 motion 向量，送入 **预训练 StyleGAN** 生成多帧高质量人/动漫/犬脸动画；损失包括 **身份保持、路径长度平滑、对比**，实现 **单图 → 多语言驱动视频**。 |
| **[4]** | *ARMANI: Part‑level Garment‑Text Alignment for Unified Cross‑Modal Fashion Design* | 在 CLIP 基础上提出 **MaskCLIP**，对服装进行 **部件级分割**，实现 **纹理‑文本细粒度对齐**。使用 **跨模态码本 + Transformer** 将 **文本 token** 融入离散图像 token，支持 **纯文本、草图、局部图** 多模态控制，显著提升生成真实性。 |
| **[9]** | *PPMN: Pixel‑Phrase Matching Network for One‑Stage Panoptic Narrative Grounding* | 端到端 **Pixel‑Phrase** 对齐，直接把 **语言短语** 映射到 **像素级分割**，并通过 **Language‑Compatible Pixel Aggregation (LCPA)** 多轮 refine，克服两阶段方案的 proposal 质量限制，在 PNG 基准上提升 **4.0% AR**。 |
| **[18]** | *Towards Sequence‑Level Training for Visual Tracking* | 把 **强化学习** 引入视觉跟踪的 **序列层面** 采样、目标函数、数据增强，提升 **SiamRPN++、SiamAttn、TransT、TrDiMP** 在 LaSOT、TrackingNet、GOT‑10k 上的鲁棒性。 |
| **[19]** | *Seeing your sleep stage: cross‑modal distillation from EEG to infrared video* | 建立 **S³VE** 数据集（105 人、154 k 视频），提出 **结构感知对比蒸馏 (SACD)** 将 **EEG** 表征迁移到 **红外视频**，实现无侵入式 **睡眠分期**，性能超过已有跨模态基线。 |
| **[24]** | *Analyzing Fairness in Deepfake Detection With Massively Annotated Databases* | 为 5 大 Deepfake 数据集标注 **47 项属性**（年龄、性别、肤色、配饰等），分析属性对 **检测偏差** 的影响，揭示现有模型在 **人口统计学** 上的显著不公平，并提供公开标注供后续公平性研究。 |
| **[32]** | *MILAN: Masked Image Pretraining on Language Assisted Representation* | 采用 **语言 caption** 作为语义信号，对 **masked autoencoder** 的重建目标从像素
