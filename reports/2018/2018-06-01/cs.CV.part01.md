# 2018-06-01 · cs.CV · Part 1/1

> 论文数：19 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2018‑06‑01 cs.CV 研究动态报告（第 1 / 1 部分）**  
*共计 19 篇论文，覆盖医学影像、轻量化卷积网络、无监督/自监督学习、跨模态视频描述、几何深度学习等热点方向。以下报告严格依据摘要内容，不作任何推断或增补。*

---

## 1️⃣ 医学影像深度学习的最新进展  

### 1.1 共同特征与研究热点  
- **端到端的 k‑space/图像空间学习**：从原始频域（k‑space）直接学习校正或重建映射，避免传统的物理先验或手工流程。  
- **多模态/多通道信息融合**：利用多线圈、多相位、空间金字塔、注意力等手段提升局部与全局上下文感知。  
- **数据稀缺下的学习策略**：增量学习、伪标签、域适应、少量标注的分割网络等方法被频繁提出，以缓解标注成本。  
- **速度与精度的平衡**：多数工作在保证或提升重建/分割质量的前提下，显著加速推理（从数十小时降至分钟甚至毫秒级）。  

### 1.2 代表性工作  

| 编号 | 题目 | 方法亮点 | 任务/数据 | 关键实验结果 |
|------|------|----------|-----------|--------------|
| **[1]** | *k‑Space Deep Learning for Reference‑free EPI Ghost Correction* | 将 **k‑space** 的相位失配视为插值问题；使用 **结构化低秩 Hankel 矩阵** 与 **深度卷积网络** 的等价性，构建两通道（偶/奇相位）+多线圈输入；一次性估计缺失的虚拟 k‑space；同一网络兼容加速采样。 | 高场（3 T、7 T）EPI 数据（有/无加速） | 与已有方法相比，图像质量显著提升；计算时间大幅缩减；对高场 MRI 无需额外参考扫描。 |
| **[7]** | *Combining Pyramid Pooling and Attention Mechanism for Pelvic MR Image Semantic Segmentation* | 提出 **APNet**：融合 **金字塔池化**（捕获多尺度局部上下文）与 **注意力机制**（提取全局语义）＋针对 MR 的专用 **数据增强**。构建 **50 类盆腔器官** 的细粒度分割数据集。 | 盆腔 MR 图像分割 | 在所有评测指标上显著超越现有分割基线，表现出对器官大小、形状多样性的鲁棒性。 |
| **[8]** | *Learn the new, keep the old: Extending pretrained models with new anatomy and images* | 设计 **增量学习框架** 用于医学分割；提出 **代表性样本选择** 策略，保证旧知识不被遗忘；支持 **新解剖结构** 或 **新图像来源** 的逐步加入。 | 多中心 MR 数据集（分割任务） | 在不同增量情境下验证了方法的学习容量提升，标注成本得到有效削减。 |
| **[9]** | *Automatic Detection of Neurons in NeuN‑stained Histological Images of Human Brain* | 基于 **各向异性扩散 PDE 模型** 对高分辨率组织切片进行预处理；采用新颖的 **模型训练/评估** 方式，考虑专家间标注差异，构建更可靠的金标准。 | 人脑皮层 NeuN‑染色切片 | 在三位专家标注的测试集上检测率 > 95%，运行时间显著快于同类方法。 |
| **[10]** | *Domain Adaptation for MRI Organ Segmentation using Reverse Classification Accuracy* | 引入 **逆分类准确率 (RCA)** 预测目标域上模型表现；基于 RCA 进行 **样本选择**，只标注最有价值的少量目标域样本进行 **迁移学习**。 | 两中心 MR 脏器分割（跨扫描仪/序列） | 通过 RCA‑驱动的样本挑选，可在保持分割精度的前提下大幅降低新域标注量。 |
| **[17]** | *Spatially Localized Atlas Network Tiles Enables 3D Whole Brain Segmentation from Limited Data* | 将 **3D FCN** 划分为 **空间局部子网络 (SLANT)**，每块覆盖标准解剖空间的子体积；利用 **MAS 生成的伪标签** 对 5111 份无标注扫描进行预训练，再在少量真实标注上微调。 | 全脑结构分割（> 100 类） | Dice 分数在三个验证集上分别提升至 0.78/0.73/0.71；推理时间从 > 30 h 降至 ≈ 15 min。 |
| **[19]** | *Neural Proximal Gradient Descent for Compressive Imaging* | 将 **proximal gradient** 迭代映射嵌入 **残差网络**，形成循环结构；对 **腹部 MRI** 超抽样和 **自然人脸** 超分辨任务进行端到端训练。 | 高度欠采样的傅里叶数据、面部超分辨 | 相比非循环 ResNet 提升约 2 dB SNR；相较传统 CS‑Wavelet 方法提升 4 dB SNR，且重建速度加速 100 倍。 |

### 1.3 小结  
- **端到端 k‑space 学习** 正在取代传统参考扫描，尤其在高场 MRI 中展示出鲁棒性。  
- **分割网络的模块化/增量化**（如 SLANT、增量学习框架）在显存受限、标注稀缺的情形下提供了可扩展的解决方案。  
- **域适应与样本选择**（RCA）为跨中心多模态医学影像的实用部署提供了降标注成本的关键技术。  

---

## 2️⃣ 轻量化与高效卷积网络设计  

### 2.1 研究趋势  
- **结构化稀疏 & 低秩组合**：在保持表达能力的同时显著削减参数和 FLOPs。  
- **注意力驱动的卷积加速**：通过限制卷积核的感受野或激活范围，实现“更少卷积”而不损失精度。  

### 2.2 代表性工作  

| 编号 | 题目 | 方法核心 | 评测任务 | 关键结论 |
|------|------|----------|----------|----------|
| **[2]** | *IGCV3: Interleaved Low‑Rank Group Convolutions for Efficient Deep Neural Networks* | **交叉低秩组卷积 (Interleaved Group Convolutions + low‑rank bottleneck)**；引入 **超通道 (super‑channel)** 级别的宽松互补约束，以生成稠密卷积核。 | CIFAR、ImageNet 分类；COCO 目标检测 | 与 IGCV2、MobileNetV2 相比，显著提升分类与检测精度，验证了稀疏+低秩组合的有效性。 |
| **[16]** | *Targeted Kernel Networks: Faster Convolutions with Attentive Regularization* | **Attentive Regularization (AR)**：让每个卷积核学习专属 **Region‑of‑Interest (ROI)**；通过可微注意力模块自动约束激活范围；保持网络规模不变。 | 多任务合成与自然图像（合成 2D/3D、自然图像） | 相比基线，前向卷积次数下降约 1 order‑of‑magnitude，且在所有实验中实现更好或相当的精度。 |

### 2.3 小结  
- **结构化稀疏 + 低秩** 已成为轻量网络的主流设计思路，IGCV3 在公开基准上验证了该思路的通用性。  
- **注意力正则化** 为卷积计算的硬件友好实现提供了新路径，能够在不扩大模型体积的前提下实现显著的加速。  

---

## 3️⃣ 无监督/自监督学习与生成模型  

### 3.1 关注点  
- **利用未标注视频/图像学习视觉表征**；  
- **GAN 判别器的特征可用于定位**（但多样性与定位之间存在冲突）；  
- **自监督的前景‑背景分类** 作为学习视觉特征的桥梁。

### 3.2 工作概览  

| 编号 | 题目 | 方法要点 | 任务/数据 | 主要发现 |
|------|------|----------|------------|----------|
| **[4]** | *Video Description: A Survey of Methods, Datasets and Evaluation Metrics* | 综合回顾 **基于模板、统计、深度学习** 的视频描述方法；系统比较 **SPICE、CIDEr、ROUGE、BLEU、METEOR、WMD** 等评估指标；指出数据多样性不足、语言结构复杂度不足以及评估难点。 | 视频 ↔ 文本生成 | 虽为综述，但明确指出当前深度模型仍受数据/评价体系限制，研究仍处于**起步阶段**。 |
| **[6]** | *Generative Adversarial Networks for Unsupervised Object Co‑localization* | 分析 **GAN 判别器** 对目标像素的激活；发现 **图像多样性** 越高，定位效果越差；提出基于判别层可视化的 **无监督共定位** 方法，性能可媲美弱监督基线。 | 多公开基准（无标签） | 证实了 GAN 多样性与定位精度的负相关，为设计兼顾生成质量与定位需求的 GAN 提供依据。 |
| **[14]** | *A Classification approach towards Unsupervised Learning of Visual Representations* | 通过 **前景/背景二分类** 任务在 **150k 未标注视频** 中自动抽取补丁；在 PASCAL VOC 2007 上训练后得到 **45.3 mAP**，接近最优无监督特征学习方法。 | 无监督特征学习 | 展示了仅靠二分类任务即可学习具备迁移能力的视觉特征，且实现代码已开源。 |
| **[15]** | *Surgical Activity Recognition in Robot‑Assisted Radical Prostatectomy using Deep Learning* | 构建 **RP‑Net**（基于 InceptionV3 的改进）对手术视频帧进行任务级别分类；在 100 例 RARP 手术（12 个任务）上评估。 | 手术活动识别 | 平均精度 80.9 %，召回 76.7 %，显著优于其他 RNN/CNN 基线，为手术质量评估提供技术基础。 |
| **[18]** | *AGIL: Learning Attention from Human for Visuomotor Tasks* | 收集 **Atari 游戏** 中的人类操作与眼动数据；先训练 **gaze网络** 预测人类视线，再将其注意力特征注入 **policy网络** 中。 | 人机协同视觉‑动作学习 | 融入人类注意力后，策略网络的行为预测精度和游戏表现均显著提升。 |

### 3.3 小结  
- **自监督前景‑背景分类** 与 **GAN 判别器可视化** 为无标签学习提供了两条不同的思路：前者侧重学习通用特征，后者揭示生成模型内部的空间注意分布。  
- **视频描述仍在萌芽**：数据与评价标准的不足限制了模型的真正进步。  
- **跨领域的注意力学习**（手术视频、Atari 游戏）显示了人类行为信息在强化学习/模仿学习中的价值。  

---

## 4️⃣ 几何深度学习与图结构方法  

| 编号 | 题目 | 方法概述 | 数据集/任务 | 关键结果 |
|------|------|----------|--------------|----------|
| **[13]** | *Adapted and Oversegmenting Graphs: Application to Geometric Deep Learning* | **迭代图适配**：节点被驱动至图像特征上；基于适配图的 **saliency** 生成 **双图 (dual graph)**，在特征线上形成 **过分割图**。提供两种 **距离度量**。| 合成图像、自然图像、MNIST 手写数字分类 | 在 MNIST 上使用 **Deep Geometric Learning** 框架实现 **97.86 %** 的分类精度，超过同类图方法的记录。 |
| **[12]** | *Radio Galaxy Morphology Generation Using DNN Autoencoder and Gaussian Mixture Models* | 采用 **深度自编码器 (DNNAE)** 提取 FRI/FRII 图像特征；随后用 **三分量 GMM** 随机采样特征向量并解码生成新形态。对 **特征长度、损失函数、BN vs dropout** 进行消融。| 实际射电星系图像 | 生成的形态在视觉上与真实图片高度吻合，展示了在天文形态学模拟中的潜力。 |

### 小结  
- **图自适应 + 过分割** 为几何深度学习提供了高效、可并行的特征提取方式，可直接用于分类等下游任务。  
- **深度自编码+GMM** 为天体形态学的合成提供了可控、概率驱动的生成框架，标志着机器学习在天文学模拟中的初步落地。  

---

## 5️⃣ 其它值得关注的技术与应用  

| 编号 | 题目 | 关键技术 | 应用场景 |
|------|------|----------|----------|
| **[3]** | *Hyperspectral Image Denoising Employing a Spatial‑Spectral Deep Residual CNN* | **空间‑光谱双通道 ResCNN**；多尺度特征提取 + 多层特征融合 | 高光谱图像去噪；实验显示在定量指标、视觉效果以及后续分类准确率上均优于主流方法。 |
| **[5]** | *Deep Imbalanced Learning for Face Recognition and Attribute Prediction* | **Cluster‑based Large Margin Local Embedding (CLMLE)**：在超球面上对簇间/簇内角度加大间隔；结合 **k‑nearest cluster** 分类。 | 人脸识别 / 人脸属性预测（类别不平衡） | 在严重类别不平衡的场景下显著提升识别/属性预测准确率。 |
| **[11]** | *Accurate and Efficient Similarity Search for Large Scale Face Recognition* | 将大规模 **MS‑Celeb‑1M** 分类任务改为 **相似度检索**；采用 **单一深度特征提取网络 (CASIA‑Webface 预训练)**。 | 百万级身份规模的人脸识别 | 通过检索策略实现 1 ms/图像的搜索速度，排名第 3 名。 |
| **[19]**（已在 1.2 中出现） | *Neural Proximal Gradient Descent for Compressive Imaging* | 递归 **Proximal Gradient** + **ResNet** 近端映射；理论分析收敛性
