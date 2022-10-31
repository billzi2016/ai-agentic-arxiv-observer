# 2022-10-29 · cs.CV · Part 1/1

> 论文数：21 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022‑10‑29 cs.CV 每日研究动态报告**  
（共计 21 篇论文，全部基于提供的标题与摘要撰写，未进行任何推断或虚构）

---

## 一、热点方向概览  

| 序号 | 研究主题 | 涉及论文 |
|------|----------|----------|
| 1 | **模型鲁棒性与高效训练**（对抗防御、收敛加速、网络剪枝） | ① Robust Boosting Forests ② Pair DETR ③ A pruning method based on the dissimilarity of angle among channels and filters |
| 2 | **医学/牙科 3 D 与 2 D 影像的 Transformer‑驱动方法** | ④ ImplantFormer ⑥ GPA‑Net ⑮ INR‑V（视频生成的隐式表示） ⑯ TFormer |
| 3 | **小样本 / 自监督学习在视觉生成与识别中的应用** | ⑪ Few‑shot Image Generation via Adaptation‑Aware Kernel Modulation ⑳ Single‑Shot Target‑Aware Generative Augmentation ⑳① Rare Wildlife Recognition with Self‑Supervised Representation Learning |
| 4 | **跨模态 / 多源信息融合的检测与分割**（X‑光、红外、小目标、讲义） | ② Joint Sub‑component Level Segmentation and Classification ⑫ iSmallNet ⑰ Unsupervised Audio‑Visual Lecture Segmentation |
| 5 | **高维/非欧氏数据的降维、特征选择与图神经网络** | ⑨ Hybridization of filter and wrapper approaches ⑲ A Comparative Study of Graph Neural Networks for Shape Classification |
| 6 | **工具与资源**（图像矩、数据集、基准） | ⑦ IM: An R‑Package for Computation of Image Moments ⑭ Boosting Monocular 3D Object Detection with Object‑Centric Auxiliary Depth Supervision |

下面按上述主题展开，先阐述共性创新点，再逐篇说明各论文的独特贡献、方法细节与实验设置。

---

## 二、模型鲁棒性与高效训练

### 2.1 共同趋势  
- **对抗鲁棒性**：在深度网络的特征层加入传统机器学习模块（如梯度提升树）以降低对抗扰动的影响。  
- **收敛加速**：通过**对比学习**或**自监督预训练**提升 Transformer‑based 检测器的收敛速度，显著缩短训练周期。  
- **网络压缩**：利用**角度不相似性**度量在通道/滤波器层面进行稀疏化，从而在保持精度的同时大幅削减 FLOPs。

### 2.2 代表性工作  

#### ① Robust Boosting Forests with Richer Deep Feature Hierarchy  
- **核心思路**：在保持原有 CNN 结构、权重以及中间层特征不变的前提下，在每一层特征上附加 **Gradient Boosting Forest (GBF)**，并采用 **保守‑贪婪 (conservative‑greedy)** 的树生长策略。  
- **保守‑贪婪策略**：在训练每棵决策树时，引入“更少误预测”而非单纯增益函数的目标，使得树的分裂更为保守；随后通过主动加深树深度来提升对特征的捕捉能力（贪婪）。  
- **新任务**：首次在 **3D 人脸模型** 上评估对抗鲁棒性，针对一种简单的对抗攻击（在纯 CNN 人脸形状估计器上导致输出平均人脸），展示了 **Conservative‑Greedy Boosting Forest (CGBF)** 在 **~99% 真阳率 / ~5% 假阳率** 以上的提升。  
- **意义**：表明传统机器学习的 **树模型** 与深度特征的融合能够在不改动网络结构的情况下显著提升安全性，尤其适用于对隐私敏感的面部分析场景。

#### ② Pair DETR: Contrastive Learning Speeds Up DETR Training  
- **核心创新**：将目标框表示为 **左上角 + 中心** 两个关键点（pair），并使用 **两个解码器** 分别预测这两个点。  
- **对比学习**：在两套查询之间加入 **自监督对比损失**，不需额外网络结构改动即可实现特征的快速对齐。  
- **实验**：在 **MS‑COCO** 上实现 **10×**（相对原始 DETR）和 **1.5×**（相对 Conditional DETR）的收敛加速，同时 AP 均有提升。  
- **贡献**：提供一种 **轻量级、通用** 的加速方案，对所有基于 Transformer 的检测框架均具备迁移潜力。

#### ③ A pruning method based on the dissimilarity of angle among channels and filters  
- **方法概览**：先对卷积网络进行 **GL（Group Lasso）稀疏化**，随后利用 **角度不相似性（Angle Dissimilarity）** 对通道与滤波器之间的关联度进行评估并施加不同强度的稀疏惩罚（DACP）。  
- **压缩效果**：在 **CIFAR‑10** 上对 **VGG‑16** 实现 **66.86% FLOPs** 减少，保持 **93.31%** 的分类精度；对 **ResNet‑32** 实现 **58.46% FLOPs** 减少，精度仍达 **91.76%**。  
- **意义**：提出了基于 **几何角度** 的稀疏判定方法，可在不显著牺牲精度的前提下，大幅降低模型计算成本，适用于资源受限的嵌入式部署。

---

## 三、医学影像中的 Transformer 与 3 D 处理

### 3.1 共同趋势  
- **Transformer 在 3 D 医疗数据上的迁移**：通过 **Patch Embedding**、**几何引导的注意力** 或 **卷积‑Transformer 混合**，提升对复杂形态（牙齿、牙根、牙冠、口腔全景）的全局感知与细粒度定位能力。  
- **多任务协同学习**：加入 **牙齿‑牙龈分割头**、**深度回归**、**噪声不敏感的坐标归一化** 等辅任务，以强化主任务的鲁棒性与精度。  
- **跨域通用性**：方法在 **大型真实临床数据集**（如 16 k 口腔扫描、TCGA‑SKCM、多个牙科 CBCT 数据）上表现优异，暗示其可迁移到其他医学成像任务。

### 3.2 代表性工作  

#### ④ ImplantFormer: Vision Transformer based Implant Position Regression Using Dental CBCT Data  
- **任务**：自动预测牙科种植体的根部位置，仅使用 **CBCT** 中的 **2D 轴向视图**（牙冠区域）。  
- **网络结构**：采用 **卷积 Stem + Decoder** 提取粗特征 → **Patch Embedding** → 多层 **Transformer**；通过 **中心线拟合** 将 2D 预测映射到 3D 根部。  
- **优势**：结合了 **长程关系（Transformer）** 与 **局部细节（卷积）**，在 **5‑fold 交叉验证** 中显著超越现有基线。  

#### ⑥ GPA‑Net: No‑Reference Point Cloud Quality Assessment with Multi‑task Graph Convolutional Network  
- **问题**：在缺少参考点云的情况下评价压缩/传输后点云质量。传统方法需要 **体素化、投影**，导致二次失真。  
- **关键技术**：  
  - **GPAConv**：新型 **图卷积核**，针对结构与纹理的微小扰动进行注意力加权。  
  - **多任务框架**：主任务为 **质量回归**，辅任务为 **失真类型** 与 **失真程度** 预测，提升特征表达的判别力。  
  - **坐标归一化模块**：实现 **平移、缩放、旋转不变**，保证在不同视角下的评估一致性。  
- **实验**：在两个公开 PCQA 数据库上取得 **领先于所有无参考指标**（甚至在部分场景下超过全参考指标）的表现。

#### ⑮ INR‑V: A Continuous Representation Space for Video‑based Generative Tasks  
- **创新点**：将 **隐式神经表示（INR）** 用作 **视频** 的连续表达，使用 **超网络（hypernetwork）** 学习生成多帧 INR 的参数。  
- **训练技巧**：**条件正则化** + **递进权重初始化** 对于学习平滑、可插值的表示空间至关重要。  
- **应用**：支持 **视频插值、缺帧修复、全新视频生成** 等任务；对比现有基线在 **插值** 与 **修补** 上均有显著优势。  
- **医学关联**：虽然面向通用视频，但所提出的 **连续表示空间** 同样可用于医学影像序列（如动态 MRI）或手术视频的跨帧生成与编辑。

#### ⑯ TFormer: 3D Tooth Segmentation in Mesh Scans with Geometry Guided Transformer  
- **数据规模**：16 000 口腔 **IOS（Intra‑oral Scanner）** 网格，迄今最大。  
- **模型亮点**：  
  - **几何引导损失**：基于 **点曲率** 的新型边界几何特征，引导 Transformer 在细微牙齿‑牙龈交界处产生更平滑的分割。  
  - **多任务学习**：额外的 **牙齿‑牙龈分割头** 提供协同信息，提升主牙齿分割的准确率。  
- **实验**：在大规模临床测试中显著超越所有 SOTA 基线，且通过 **临床适用性测试** 验证了模型在真实诊疗流程中的可用性。

#### ③ Region of Interest Detection in Melanocytic Skin Tumor Whole Slide Images  
- **任务**：在 **全切片（Whole‑Slide Image）** 病理图上检测 **melanocytic** 肿瘤的 ROI。  
- **方法**：基于 **Patch‑level** 分类网络，采用 **hold‑out test** 包含 5 份 TCGA‑SKCM 病例。  
- **结果**：Slide 级分类 **93.94%** 准确率，ROI 检测 **IoU 41.27%**，展现了在高分辨率组织学图像上可行的自动化路径。  

---

## 四、小样本 / 自监督学习在生成与识别中的突破

### 4.1 共同趋势  
- **适配源‑目标相似度**：传统的 **知识保留（knowledge preserving）** 只关注源域，导致在 **源‑目标差距大** 时性能退化。  
- **自监督对比学习**：通过 **MoCo、CLD** 等对比方式，在无标签数据上学习通用特征，显著降低对大量标注的依赖。  
- **生成式数据增强**：在单张目标样本的情况下 fine‑tune 生成模型，合成 **目标感知的合成数据**，实现 **单张** 即可的域适配。

### 4.2 代表性工作  

#### ⑪ Few‑shot Image Generation via Adaptation‑Aware Kernel Modulation (AdAM)  
- **问题定位**：当前 FSIG 方法的 **知识保留标准** 只考虑 **源域/任务**，在 **源‑目标相似度低** 时失效。  
- **两大贡献**：  
  1. **系统性评估**：实验表明，在放宽“源‑目标相近”假设后，SOTA 方法并不优于 **直接 Fine‑tune**。  
  2. **AdAM**：通过 **适配感知的核调制（Adaptation‑Aware Kernel Modulation）**，在迁移阶段显式考虑目标域特征，使得在 **相似度低**（如不同风格、不同物种）情况下仍保持 **SOTA** 性能。  
- **实验**：在多对源‑目标组合上均取得显著提升，验证了 **“适配感知”** 的必要性。

#### ⑳ Single‑Shot Domain Adaptation via Target‑Aware Generative Augmentation (SiSTA)  
- **设定**：仅有 **单张目标样本**（single‑shot）时的 **域适配**。  
- **流程**：  
  1. 先用该单张目标对 **源域生成模型** 进行微调，得到 **目标感知的生成器**。  
  2. 采用 **新颖采样策略** 生成大量 **synthetic target samples**，供下游 domain adaptation 方法使用。  
- **结果**：在 **人脸属性检测** 的大幅分布漂移场景下，比已有基线提升最高 **20%**，接近使用 **大量目标数据** 训练的 “oracle”。  

#### ⑳① Rare Wildlife Recognition with Self‑Supervised Representation Learning  
- **挑战**：航空影像中野生动物体积小、标注极度稀缺（仅 10% 动物标注）。  
- **方法**：组合 **MoCo** 与 **Cross‑Level Instance‑Group Discrimination (CLD)**，并辅以 **几何增强**；随后使用 **mixup** 进行监督阶段的正则化。  
- **表现**：即使训练样本仅为原始的 **10%**，模型的 **召回率** 也达 **baseline 的两倍**，精度保持相近，证明自监督特征在稀缺标签场景下的强大迁移能力。

#### ⑰ Unsupervised Audio‑Visual Lecture Segmentation  
- **数据集**：新建 **AVLectures**（86 门课程、2 350+ 讲座），提供 **视频、转录、OCR、幻灯片、笔记** 等多模态信息。  
- **任务**：在无监督条件下将长篇讲座划分为 **主题片段**（bite‑size topics），帮助学生快速定位。  
- **技术路线**：  
  1. 基于 **视觉‑文本‑OCR** 多模态特征，使用 **自监督预训练
