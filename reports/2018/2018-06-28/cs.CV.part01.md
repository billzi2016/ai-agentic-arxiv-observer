# 2018-06-28 · cs.CV · Part 1/1

> 论文数：29 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2018‑06‑28 计算机视觉（cs.CV）每日研究动态报告  

**本文档基于当日 arXiv（cs.CV）共计 29 篇论文的标题与摘要编写，全部信息均来自原文，未作任何虚构或推断。**  

---  

## 一、总体概览  

- **论文数量**：29 篇，覆盖图像超分辨率、医学影像配准、目标检测与跟踪、网络训练技巧、生成模型、时空建模、无监督/自监督学习等多个子方向。  
- **技术趋势**：  
  1. **深度模型与传统先验的融合**（如 “Deep CNN Denoiser + 多层邻域嵌入” 用于人脸超分辨率、HDR 两层编码中加入直方图打包）。  
  2. **对计算/存储效率的关注**（低秩分解、自动秩选择、Switchable Normalization 对小批量的鲁棒性、轻量化眼睛注视网络）。  
  3. **弱标注与自监督的广泛探索**（利用未标记社交媒体数据进行时尚目标检测、无监督图像块嵌入、基于注意力的 Subject2Vec、概率约束聚类）。  
  4. **生成模型的完整性与多样性提升**（CR‑GAN 双路径学习、复数潜空间的多样化人脸 GAN）。  
  5. **医学影像的端到端深度方案**（Ki67 细胞分割、PD‑L1 自动评分、CT‑MRI 配准、3D 实例分割弱标注）。  
- **应用场景**：从消费级摄像头的眼睛注视、社交媒体时尚分析，到手术室内的内镜配准、脑卒中 CT 监测、肺部 COPD 严重度评估，技术向实际场景的渗透正在加速。  

---  

## 二、热点方向与代表性工作  

### 1. 图像超分辨率、去雾、去栅栏与其他低层视觉恢复  

| 论文 | 关键贡献 | 方法亮点 | 任务/实验对象 |
|------|----------|----------|---------------|
| **[1] Deep CNN Denoiser and Multi‑layer Neighbor Component Embedding for Face Hallucination** | 将 **Deep CNN 去噪先验** 融入基于拉普拉斯正则化的超分辨率优化框架；提出 **多层邻域组件嵌入** 用于面部高频细节恢复。 | 先验模型 + 判别推断的统一；对极小输入 LR 人脸仍能保持细节。 | 人脸超分辨率（tiny LR face） |
| **[2] Two‑layer Lossless HDR Coding considering Histogram Sparseness with Backward Compatibility to JPEG** | 采用 **直方图打包（histogram packing）** 针对 HDR 图像稀疏直方图，实现比 JPEG XT 更好的无损压缩；无需为每张图像调参。 | 两层编码 + 直方图稀疏性利用；兼容传统 JPEG。 | HDR 图像无损压缩 |
| **[6] Accurate and efficient video de‑fencing using convolutional neural networks and temporal information** | 通过 **CNN‑驱动的栅栏分割** + 基于光流的 **时域恢复**，显著提升视频去栅栏的分割与重建质量。 | 分割网络 + 光流引导的快速恢复；在自建复杂数据集上取得 SOTA。 | 视频去栅栏（多场景） |
| **[15] Deep learning for dehazing: Comparison and analysis** | 对 **DehazeNet** 与传统去雾方法在基准数据集上的对比分析；指出深度模型仍依赖 **Koschmieder 成像模型**，在该框架下的局限性。 | 评价实验 & 模型局限性讨论。 | 单幅彩色图像去雾 |
| **[25] Adversarial and Perceptual Refinement for Compressed Sensing MRI Reconstruction** | 在基于 MSE 的 CS‑MRI 重建网络之上加入 **对抗 + 感知损失** 的视觉细化模块；提出 **语义可解释性得分** 评估重建对下游分析的影响。 | 混合损失 + 语义评分；在 8× undersampling 心脏 MRI 上显著提升。 | 磁共振成像（CS）重建 |
| **[24] CR‑GAN: Learning Complete Representations for Multi‑view Generation**（虽为生成任务，但涉及 **多视角图像重建**）| 通过 **双路径（重建路径＋生成路径）** 共享参数，学习更完整的潜在空间；能够利用标记与未标记数据进行自监督学习。 | 双路 GAN，提升对 “未见” 输入的生成能力。 | 单视图到多视图图像生成 |

**共性分析**  
- **深度先验 + 传统约束**：多篇工作（[1]、[2]）在深度网络之外引入模型化正则或直方图统计，以弥补仅靠数据驱动的不足。  
- **时序信息的利用**：在去栅栏 ([6]) 与 MRI 重建 ([25]) 中，光流或压缩感知的时域先验被用于恢复缺失区域。  
- **评价指标的多元化**：除了 PSNR/SSIM，出现了 **语义可解释性得分**（[25]）和 **人眼主观评分**（[25]），体现向实际可用性评估转变。  

### 2. 医学影像分析、配准与组织学自动化  

| 论文 | 关键贡献 | 方法亮点 | 数据/实验 |
|------|----------|----------|-----------|
| **[3] Towards automatic initialization of registration algorithms using simulated endoscopy images** | 使用 **单帧内镜视频** 通过神经网络预测相对于术前解剖图的位姿，实现配准的粗初始化（76.5% 准确率）。 | 仅需少量训练，无需超参数调优；提供开源代码。 | 模拟内镜场景 |
| **[11] CT Image Registration in Acute Stroke Monitoring** | 为急性脑卒中监测提供 **基于新相似度度量的 CT‑CT 配准系统**，实现对过去与当前病灶的演化追踪。 | 新相似度度量；降低成本、加快评估过程。 | 脑卒中 CT 序列 |
| **[12] DeepSDCS: Dissecting cancer proliferation heterogeneity in Ki67 digital whole slide images** | 采用 **Hypercolumn** 描述子和 **Simultaneous Detection and Cell Segmentation (DeepSDCS)** 网络，实现 Ki67 阳性/阴性细胞的高精度分割与分类（99.06% / 89.59%）。 | VGG16 迁移 + 超像素/超列特征；两阶段分类。 | 乳腺癌 Ki67 Whole‑slide & Biopsy |
| **[19] Deep Semi Supervised Generative Learning for Automated PD‑L1 Tumor Cell Scoring on NSCLC Tissue Needle Biopsies** | 为 NSCLC 针刺活检的 **PD‑L1 TC 评分** 提供首个自动化、客观的深度学习方案；对比半监督与全监督学习，证明在少标注情况下仍能匹配病理学家评分。 | 半监督生成‑判别框架；多病理学家对比实验。 | NSCLC Needle Biopsy IHC |
| **[21] Deep Learning Based Instance Segmentation in 3D Biomedical Images Using Weak Annotation** | 仅使用 **3D 包围盒 + 少量全体素标注** 训练两阶段 3D 实例分割网络，性能可媲美全标注方法。 | 弱标注策略 + 两阶段网络；在多个生物医学数据集验证。 | 多种 3D 生物医学影像 |
| **[22] 3D Normal Coordinate Systems for Cortical Areas** | 提出 **基于两层三角网格的可微分坐标生成**，利用皮层柱的正交假设生成从灰/白到灰/脑脊液的法向坐标线；可用于皮层厚度测量。 | 表面‑到‑体积的 diffeomorphic 演化；在人类/猫听觉皮层案例中展示。 | 脑皮层结构分析 |
| **[26] Subject2Vec: Generative‑Discriminative Approach from a Set of Image Patches to a Vector** | 设计 **注意力‑驱动的局部‑全局聚合** 框架，将可变数量的肺部 CT 补丁映射为疾病严重度的可解释向量；在 COPD 大规模 CT 研究中取得 SOTA。 | 三模块协同（判别、注意力、生成）；提供区域重要性解释。 | COPD 肺CT |

**共性分析**  
- **从弱标注到自监督**：多篇工作（[21]、[26]）用 **弱或无标注** 数据实现高质量分割或预测，降低人工标注成本。  
- **融合传统医学度量**：如 CT‑CT 配准中引入自定义相似度（[11]），或在 MRI 重建中评估 **语义可解释性**（[25]），显示深度模型正向医学测量标准靠拢。  
- **多任务与层次结构**：[12] 同时完成 **细胞检测+分割+分类**；[19] 将 **半监督生成学习** 与临床评分直接对接，体现端到端临床决策流程的趋势。  

### 3. 目标检测、跟踪与姿态估计  

| 论文 | 关键贡献 | 方法亮点 | 场景/数据 |
|------|----------|----------|-----------|
| **[4] State‑aware Anti‑drift Robust Correlation Tracking** | 引入 **全局上下文 + 颜色可靠掩码** 共同训练的 **SAT** 相关滤波器；在 Fourier 域通过 ADMM 高效求解。 | 同时建模判别信息与可靠性；兼容手工特征和 CNN 特征。 | OTB‑100 视觉跟踪基准 |
| **[7] How To Extract Fashion Trends From Social Media?** | 先在 60K 未标记社交图片上 **自监督预训练**，再用 8.2K 标记的 Open Images V4 微调，实现 72.7% mAP，尤其提升小目标检测。 | 兼容无标签数据的预训练；对小目标友好。 | 时尚社交媒体图片 |
| **[14] Efficient CNN Implementation for Eye‑Gaze Estimation on Low‑Power/Low‑Quality Consumer Imaging Systems** | 设计 **硬件友好的轻量 CNN**，在保持或提升注视估计精度的同时，大幅降低计算量。 | 与现有外观‑基 CNN 对比，算力需求大幅下降。 | 消费级摄像头、驾驶员监控 |
| **[27] Active query‑driven visual search using probabilistic bisection and convolutional neural networks** | 将 **CNN 作为噪声预测器**，配合 **概率二分算法** 在每维上独立查询，实现比滑动窗口快 ≥10× 的定位，误差下界与联合查询等价。 | 主动查询+CNN 置信度；理论误差分析。 | 人脸定位实验 |
| **[18] Robust pose tracking with a joint model of appearance and shape** | 将 **形状约束** 加入 **Flexible Mixture of Parts (FMP)**，形成 **shape‑consistent FMP (scFMP)**，在实验中显著提升小动物 2D 姿态估计。 | 融合外观、空间关系、形状；级联式过滤。 | 小实验动物视频 |
| **[17] Modeling Spatio‑Temporal Human Track Structure for Action Localization** | 提出 **RecLNet**（双层 GRU）分别处理外观与光流流，配合人检测与跟踪，实现对时间段的动作定位显著提升。 | 专注于 **轨迹层面的时序建模**；在 UCF101‑24、DALY 上领先。 | 视频动作时空定位 |

**共性分析**  
- **跨模态信息融合**：SAT ([4]) 与 RecLNet ([17]) 同时考虑外观与额外信号（全局上下文、光流）提升鲁棒性。  
- **轻量化与硬件友好**：眼睛注视估计 ([14]) 与 SAT 的 Fourier‑域求解体现了 **实时/低功耗** 的需求。  
- **主动/自监督查询**：Probabilistic Bisection ([27]) 与时尚检测的自监督预训练 ([7]) 展示了 **利用未标记或少量查询** 来提升检测效率的趋势。  

### 4. 网络结构、训练技巧与模型压缩  

| 论文 | 关键贡献 | 方法亮点 | 对应任务 |
|------|----------|----------|----------|
| **[5] Differentiable Learning‑to‑Normalize via Switchable Normalization** | 提出 **Switchable Normalization (SN)**，在 **通道 / 层 / Mini‑batch** 三种统计之间学习加权，可在极小 batch（如 2）下仍保持高性能。 | 自动选择归一化方式，无需调节 group 数；在 ImageNet、COCO、CityScapes 等均优于对手。 | 各类视觉任务的通用归一化 |
| **[8] Beyond One‑hot Encoding: lower dimensional target embedding** | 用 **随机投影** 与 **特征值分解** 将标签嵌入低维空间；显著加
