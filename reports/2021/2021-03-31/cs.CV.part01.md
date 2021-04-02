# 2021-03-31 · cs.CV · Part 1/1

> 论文数：84 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑03‑31 计算机视觉（cs.CV）日度研究动态报告  
**共 84 篇论文（第 1/1 部分）**  

> 本报告严格依据各篇摘要撰写，所有专有名词、模型、数据集均保留原文英文形式。为帮助非专业读者理解，已在每个技术点后加入通俗解释。结构上先划分热点方向，再在每个方向内部先概括共性，随后逐篇指出创新点、实验设置与主要结果，最后给出本日值得关注的趋势与潜在研究机会。

---

## 1. 医疗影像与多模态重建  

| 编号 | 题目 | 主要贡献 | 任务与数据 |
|------|------|----------|------------|
| **1** | **Deep Simultaneous Optimisation of Sampling and Reconstruction for Multi‑contrast MRI** | 通过已采集的 T1‑加权图像，引导对其他对比（如 T2）进行最优子采样并联合重建；实现了比传统单一对比采样更高的 **PSNR/SSIM**。 | 多对比 MRI（T1/T2 等），利用共享解剖结构提升扫描速度。 |
| **13** | **Self‑Regression Learning for Blind Hyperspectral Image Fusion Without Label** | 提出自回归学习框架：用 **INN** 反演高光谱图像、两层 **FCN** 估计未知观测模型，加入 **SoftMax** 约束、局部一致性与角度损失，提高光谱重建精度。 | HSI 融合，解决实际中观测模型未知、标注对不足的问题；在合成与真实数据上优于 SOTA。 |
| **77** | **MR Slice Profile Estimation by Learning to Match Internal Patch Distributions** | 利用 **GAN** 中的生成器学习切片剖面，使高分辨率平面上 Patch 分布与低分辨率切片方向上分布匹配，进而无需外部标注估计切片响应。 | 用于 2D MR 体数据的 **through‑plane 超分辨**；可直接嵌入已有 SR 流水线。 |
| **84** | **DeepBlur: A Simple and Effective Method for Natural Image Obfuscation** | 虽聚焦隐私，但使用 **预训练生成模型的潜在空间** 进行模糊，展示了生成模型在医学图像去辨识（如人脸）上的可移植性。 | 对抗人脸识别系统；说明生成模型在医学影像隐私保护的潜在价值。 |

### 统一技术趋势  
- **跨模态信息共享**：MRI 论文 1 通过已采集对比引导采样，体现了多模态同源信息的 “共享先验”。  
- **观测模型自学习**：在 HSI 融合（13）与 MR 切片（77）中，都采用 **可逆/生成网络** 同时估计退化模型，突破了“需先验模型”的传统限制。  
- **生成模型的多功能化**：DeepBlur（84）展示了同一生成模型既能用于风格迁移，又可用于隐私模糊，为医学图像匿名化提供新思路。

---

## 2. 视觉‑语言交互与目标跟踪  

| 编号 | 题目 | 创新要点 | 数据/评估 |
|------|------|----------|-----------|
| **2** | **Towards More Flexible and Accurate Object Tracking with Natural Language: Algorithms and Benchmark** | 建立 **TNL2K** 基准（2 k 视频、1 244 340 帧）并提供语言‑驱动追踪的 **adversarial** 与 **modality‑switch** 两大挑战；提出基于 **自适应局部‑全局搜索** 的强基线。 | 对每帧提供一句英文描述 + 目标 BBox，促进语言驱动的跨域跟踪。 |
| **20** | **Embracing Uncertainty: Decoupling and De‑bias for Robust Temporal Grounding** | 把语言查询拆分为 **relation**（名词/动词）与 **modified**（形容词/副词）特征；再通过 **De‑bias** 机制产生多样化预测，解决 **query/label 不确定性**。 | 在 **Charades‑STA** 与 **ActivityNet Captions** 上显著提高鲁棒性。 |
| **49** | **SOON: Scenario Oriented Object Navigation with Graph‑based Exploration** | 任务从 **“固定起点‑指令式导航”** 转向 **“任意起点‑语言描述定位”**；提出 **GBE**（图‑基探索）并发布 **FAO** 大规模基准。 | 用自然语言的属性、关系、区域描述进行 3D 场景导航。 |
| **50** | **Learning Spatio‑Temporal Transformer for Visual Tracking** | 使用 **Encoder‑Decoder Transformer** 直接回归目标四角坐标，省去 proposals/anchor；端到端、无需后处理、实时（6×SiamR‑CNN)。 | 短/长期跟踪基准均取得 SOTA。 |

### 共性与差异  
- **语言层次化**：2 与 20 都把语言信息拆解为 **结构化子块**（关系 vs. 修饰），但 2 侧重 **目标定位**（Bbox），20 侧重 **时序定位**（视频段）。  
- **基准推动**：TNL2K、FAO 以及 Charades‑STA/ActivityNet 新增 **对抗样本** 与 **跨模态切换** 任务，进一步揭示语言‑视觉模型的弱点。  
- **模型范式**：2、49 仍采用 **CNN‑RNN/Transformer+图结构** 进行搜索；而 50 完全抛弃传统检测头，使用 **纯 Transformer 回归**，展示了 “无锚点、无提议” 的新趋势。  

---

## 3. 生成模型、样式迁移与图像隐私  

| 编号 | 题目 | 方法亮点 | 实验/结果 |
|------|------|----------|-----------|
| **3** | **Dual Contrastive Loss and Attention for GANs** | 引入 **dual contrastive loss** 让判别器学习更具判别性的特征；系统性对比 **generator / discriminator attention**，提出 **reference attention**；在多数据集上 **FID** 提升 17.5%–47.5%。 | 通过消除高方差数据集生成的 “可辨识” 痕迹。 |
| **12** | **Multi‑Class Multi‑Instance Count Conditioned Adversarial Image Generation** | 在 **StyleGAN2** 基础上加入 **计数条件** 与 **计数回归子网**，实现“给定类别与数量” 的精准图像生成；推出 **CityCount** 数据集。 | 生成图像在复杂背景下仍能满足计数约束。 |
| **14** | **Spatial Content Alignment For Pose Transfer** | **SCAGAN** 在 **edge‑content 预迁移** 后使用 **Content‑Style DeBlk** 逐步合成，显著提升人物换装细节保真度。 | 与多种 SOTA 方法对比，量化/视觉效果均更佳。 |
| **25** | **ArtFlow: Unbiased Image Style Transfer via Reversible Neural Flows** | 通过 **可逆神经流** 与 **无偏特征转移** 完成前向/反向双向投影，解决多轮风格迁移的 **content leak**。 | 与多数 SOTA 方法在保真度上相当，但避免了内容泄漏。 |
| **51** | **Rethinking Style Transfer: From Pixels to Parameterized Brushstrokes** | 将风格迁移从像素空间搬到 **参数化笔触**，并提供可微渲染；实现对笔触流向的用户可控。 | 主观与客观指标均表明笔刷表现更自然。 |
| **84** | **DeepBlur** （已在前节出现） | 利用 **GAN 潜在空间模糊** 对人脸进行高质量隐私保护，兼顾图像清晰度与防再识别。 | 与 Face++、Microsoft 等商业系统对比，防护力度更强。 |

### 综合解读  
- **对抗训练的多维约束**：从 **dual contrastive loss**（3）到 **计数条件**（12），生成模型正向 **语义/结构** 方向引入更强的监督。  
- **内容保真与可控性**：ArtFlow（25）和笔刷式（51）共同探索 **可逆、可微分的转换**，解决风格迁移中的 **内容泄漏** 与 **可编辑性**。  
- **隐私需求的技术迁移**：DeepBlur（84）展示生成模型在 **图像去辨识**（privacy）领域的应用，提示医学影像、监控视频等场景的潜在需求。  

---

## 4. 语义分割、弱标注与自监督  

| 编号 | 题目 | 关键技术 | 实验/指标 |
|------|------|----------|-----------|
| **4** | **Evaluation of Multimodal Semantic Segmentation using RGB‑D Data** | 大规模 **RGB‑D 融合** 评估，提出 **多数据集学习策略** 以提升对未见对象的检测。 | 四个城市场景数据集，报告了多模态融合带来的精度提升。 |
| **6** | **Weakly‑Supervised Image Semantic Segmentation Using Graph Convolutional Networks** | 将 **随机游走 → GCN**，用 **Laplacian + Entropy** 正则化生成更高质量伪标签；在 **PASCAL VOC 2012** 超越多项 SOTA。 | 仅图像级标签，却得到接近全监督的分割效果。 |
| **21** | **Attention Map‑guided Two‑stage Anomaly Detection using Hard Augmentation** | 两阶段 **Attention‑ADGAN**：先生成只关注正常区域的 **attention map**，再在此基础上训练 **异常检测 GAN**；利用 **hard augmentation** 产生合成异常样本。 | 在多个异常检测基准上实现 SOTA，同时提供异常分割结果。 |
| **43** | **The GIST and RIST of Iterative Self‑Training for Semi‑Supervised Segmentation** | 提出 **GIST**（贪婪） 与 **RIST**（随机）两种 **迭代自训练策略**，在每轮交替使用 **人标** 与 **伪标**，防止性能下降。 | 与普通自训练相比取得显著提升，可与其他 SSL 方法叠加。 |
| **54** | **Long‑Term Temporally Consistent Unpaired Video Translation from Simulated Surgical 3D Data** | 将 **unpaired image translation** 与 **神经渲染** 融合，加入 **全局可学习纹理** 与 **视角一致性损失**，实现手术场景的长期时空一致合成。 | 与现有方法相比在视角一致性上提升显著，助力模拟手术训练。 |
| **65** | **Rethinking Self‑supervised Correspondence Learning: A Video Frame‑level Similarity Perspective** | 用 **Video Frame‑level Similarity (VFS)** 替代复杂 patch‑level 对比；只需 **帧间相似性** 监督即可在 **OTB** 与 **DAVIS** 达到 SOTA。 | 证明“帧相似”即可学到强时空对应特征。 |

### 关键共性  
- **从强监督到弱/自监督的迁移**：4、6、43、65 均展示在 **标注稀缺** 环境下，如何通过 **图结构、正则化或帧相似** 生成可靠伪标签。  
- **多模态与结构约束**：4 的 RGB‑D 融合、21 的 attention‑guided 异常定位、54 的视角一致性，都在 **结构或几何先验** 上加入约束，提高鲁棒性。  
- **迭代自训练的策略化**：GIST 与 RIST（43）提供了 **动态切换** 人标/伪标的实用框架，解决了传统自训练的“伪标漂移”问题。  

---

## 5. 跨域适应、无标签学习与自监督  

| 编号 | 题目 | 方法核心 | 评测结果 |
|------|------|----------|----------|
| **7** | **Prototypical Cross‑domain Self‑supervised Learning for Few‑shot Unsupervised Domain Adaptation** | 引入 **Prototype‑based contrastive learning**（域内）和 **跨域原型自监督**（域间），使特征对齐兼具 **类别结构**；在 **Office**, **Office‑Home**, **VisDA‑2017**, **DomainNet** 上提升 3.5%–13.2%。 |
| **19** | **Fixing the Teacher‑Student Knowledge Discrepancy in Distillation** | 通过 **knowledge‑consistent distillation** 对老师特征通道进行 **student‑dependent 对齐**，解决不同网络/初始化导致的特征不匹配。 | 在 CIFAR‑100、ImageNet、COCO 上均提升 KD 效果，可与多种 SOTA KD 方法叠加。 |
| **35** | **Knowledge Distillation By Sparse Representation Matching** | 用 **稀疏表示** 把老师特征映射为 **像素/图像级标签**，再用于学生的中间层监督，兼容任意架构。 | 在多数据集上显示出对网络结构差异的鲁棒性。 |
| **56** | **Scale‑aware Automatic Augmentation for Object Detection** | 在 **AutoAug** 搜索空间中加入 **scale‑aware** 策略（图像/盒子层面），并用 **Pareto Scale Balance** 指标高效搜索。 | 在 RetinaNet、Faster‑RCNN、Mask‑RCNN、FCOS 等检测器上均显著提升，且搜索成本低。 |
| **58** | **Rainbow Memory: Continual Learning with a Memory of Diverse Samples** | 通过 **不确定性+数据增强** 选样，保持记忆库的 **样本多样性**，解决 “blurry” 任务边界的持续学习。 | 在 MNIST、CIFAR‑10/100、ImageNet 上显著超越 SOTA。 |
| **59** | **FANet: A Feedback Attention Network for Improved Biomedical Image Segmentation** | 利用 **历次训练 epoch 的预测 mask** 作为 hard attention，迭代修正并提升分割质量。 | 在七个生物医学分割数据集上均获得显著提升。 |
| **60** | **Going Deeper with Image Transformers** | 深度 **Vision Transformer** 结构改进＋优化技巧，使模型在 **ImageNet**（86.5% top‑1）无外部数据仍超越现有 SOTA。 | 证明更深的 transformer 可在不增加 FLOPs 的情况下继续提升。 |
| **62** | **StyleCLIP: Text‑Driven Manipulation of StyleGAN Imagery** | 将 **CLIP** 与 **StyleGAN** 结合，实现 **文本驱动的 latent 操作**（优化 + 映射器），无需人工标记。 | 在多个领域的图像编辑任务上实现直观、快速的文本控制。 |
| **68** | **CAMPARI: Camera‑
