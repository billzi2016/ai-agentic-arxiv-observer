# 2021-06-06 · cs.CV · Part 1/1

> 论文数：29 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑06‑06 cs.CV 研究动态报告  
（共 29 篇论文，涵盖 **自监督/无监督学习、Transformer 与注意力模型、3D / 点云重建、跨模态融合、视频理解、医学与域泛化、效率与可持续性** 等热点）

> **报告撰写原则**  
> - 仅依据摘要内容进行阐述，绝不增添未出现的信息；  
> - 所有专有名词、模型、数据集均保留原英文形式（如 *Self‑Damaging Contrastive Learning (SDCLR)*、*SADRNet*、*Uformer* 等）；  
> - 结构层次分明，先给出宏观热点概览，再对每一方向的代表性工作逐一展开，帮助非专业读者快速把握技术要点与实际意义。  

---

## 一、热点方向概览

| 方向 | 关键技术/趋势 | 代表性论文（序号） |
|------|----------------|-------------------|
| **1. 自监督 / 无监督学习** | 对抗数据不平衡、稀疏深度、光场、跨域等场景的自监督约束；引入动态对手模型、显式稀疏度感知、光场遮挡感知等新颖机制。 | 1, 2, 3, 5, 11, 18 |
| **2. Transformer 与层次化注意力** | 在视觉任务中用 **Transformer** 替代传统卷积或改进计算效率（层次注意力、局部窗口、深度可分离卷积）；实现“一步到位”多任务、端到端定位。 | 10, 12, 17, 21, 23 |
| **3. 3D / 点云重建与形状恢复** | 通过学习 **稀疏‑稠密拓扑**、自对齐双分支、隐式函数 + 空间模式、混合正态流等方式提升稠密深度、3D人脸、点云生成与重建精度。 | 2, 4, 8, 15, 16 |
| **4. 跨模态融合与数据增强** | **GAN** 生成云图、对象＋文字混合、RGB + NIR 正则化、特征层面风格随机化等，强化少标签或多源数据的学习效果。 | 6, 9, 14, 22 |
| **5. 视频理解与时序建模** | 多粒度时间聚合、零样本动作预测、ROI → 特征变换模块，提升长时序推理与动作识别。 | 19, 20, 21 |
| **6. 医学图像、域泛化、少样本学习** | **iMAML**（隐式梯度）元学习、特征风格随机化、无监督语义分割大规模基准（ImageNet‑S），解决数据稀缺和跨域问题。 | 18, 22, 26 |
| **7. 效率、轻量化与可持续 AI** | **从零开始训练检测器**、模型压缩/剪枝、移动端多人体姿态、研究偏差与碳排放评估，强调高效、低碳的研发范式。 | 13, 27, 29, 1 |

---

## 二、重点方向与代表性工作详解

### 1️⃣ 自监督 / 无监督学习

#### 1.1 解决数据不平衡的 **Self‑Damaging Contrastive Learning (SDCLR)**  【1】  
- **核心思想**：利用网络剪枝产生的“自竞争模型”作为动态负样本，对比学习时自动聚焦“最易忘记”的长尾样本。  
- **技术亮点**：  
  - **自竞争模型**是目标模型的剪枝版，二者对比产生在线样本挖掘。  
  - 不需要类别标签，直接在 **full‑shot** 与 **few‑shot** 设置下提升 **整体精度** 与 **类别平衡性**。  
- **实验**：跨多个数据集与不同不平衡比率验证，显著提升线性评估准确率。  

#### 1.2 基于合成数据的 **Learning Topology from Synthetic Data for Unsupervised Depth Completion**  【2】  
- **任务**：从 **稀疏深度 + RGB** 重建稠密深度图。  
- **创新**：仅用稀疏点云学习 **拓扑先验**（不受图像域偏移影响），随后利用图像的光度一致性进行细化。  
- **优势**：模型参数量更少，却在室内外基准（如 **KITTI**, **NYU**) 上刷新 **SOTA**。  

#### 1.3 **Adaptive Framework for Learning Unsupervised Depth Completion**  【3】  
- **关键**：设计 **annealing** 过程，同时估计 **可视性掩码** 与 **正则化强度**；两者均由当前像素残差驱动。  
- **贡献**：在无需额外可训练参数或推理时间增长的前提下，可直接嵌入现有深度补全网络并提升性能。  

#### 1.4 **Occlusion‑aware Unsupervised Learning of Depth from 4‑D Light Fields**  【5】  
- **任务**：无监督从 **4‑D Light Field** 获得深度。  
- **技术**：利用视角间 **角度一致性** 估计初始深度，并通过 **受约束的无监督损失** 学习每个视角的可靠性；多尺度网络 + 加权光滑损失处理纹理缺失。  
- **结果**：在合成数据上缩小了与 **有监督方法** 的差距，并在真实数据集上有效抑制 **域偏移**。  

#### 1.5 **Deep Matching Prior (DMP)**：测试时优化的稠密对应  【11】  
- **思路**：不再靠预训练的通用匹配模型，而是 **在测试对上** 对未训练的匹配网络进行 **特定图像对的优化**。  
- **实现**：残差匹配网络 + **confidence‑aware contrastive loss**，在每对图像上迭代收敛。  
- **意义**：在无需大规模训练数据的情况下，同样（甚至更好）地匹配几何与语义对应，展示了 **test‑time optimisation** 的潜力。  

#### 1.6 **Large‑scale Unsupervised Semantic Segmentation (LUSS)**  【18】  
- **问题**：在 **ImageNet‑S**（1.2 M 训练图 + 5 0 k 高质量分割标注）上进行 **大规模无监督分割**。  
- **方法**：一个 **简单但有效** 的框架即可在此基准上取得意外的好结果；并系统评估了 **无监督 / 半监督 / 有监督** 方法的差距。  
- **影响**：提供了首个 **ImageNet 规模的分割评测基准**，为后续无监督语义分割研究提供了标准平台。  

---

### 2️⃣ Transformer 与层次化注意力

#### 2.1 **Referring Transformer**：一次性完成 **REC** 与 **RES**  【10】  
- **架构**：视觉‑语言 **Encoder‑Decoder Transformer**；Decoder 直接 **生成语言查询**，再回归 **bbox** 与 **mask**。  
- **亮点**：单一网络兼顾 **短语定位**（REC）与 **分割**（RES），并通过 **跨任务训练** 与 **外部预训练** 获得显著提升（相较于两阶段或专用单任务模型）。  

#### 2.2 **Uformer**：用于 **图像恢复** 的 **U‑形 Transformer**  【12】  
- **两大创新**：  
  1. **Locally‑enhanced Window (LeWin) Transformer**：窗口内自注意力替代全局注意力，降低高分辨率特征的计算成本。  
  2. **多尺度空间偏置（multi‑scale restoration modulator）**：在 Decoder 各层加入可学习的尺度偏置，提升细节恢复。  
- **实验**：在 **去噪、运动/失焦去模糊、去雨** 等四大任务上均达到或接近 **SOTA**，且参数开销极小。  

#### 2.3 **Oriented Object Detection with Transformer (O²DETR)**  【17】  
- **目标**：直接用 **DETR** 框架检测 **任意方向** 的目标，省去旋转锚框的繁琐设计。  
- **加速**：将 Transformer 编码器的 **注意力** 替换为 **depthwise separable convolution**，显著降低显存与计算。  
- **效果**：在 **DOTA** 数据集上比 **Faster R‑CNN** 与 **RetinaNet** 提升 **3.85 mAP**，展示了 Transformer 在 **斜框检测** 的潜力。  

#### 2.4 **Vision Transformers with Hierarchical Attention (H‑MHSA)**  【23】  
- **方法**：先在 **局部 Patch** 上做自注意力（局部关系），再将小 Patch 合并为大 Patch 进行 **全局注意力**，二者交叉融合形成 **Hierarchical‑Attention**。  
- **产出**：构建 **HAT‑Net** 系列，在 **分类、分割、检测、实例分割** 上均实现 **高效且性能竞争** 的结果。  

#### 2.5 **Transformed ROIs (TROI)**  【21】  
- **模块**：插入于 CNN 中，针对 **mid‑level 特征** 建立 **空间‑时序变换关系**（如手‑物体交互），直接在特征图上对 **ROI** 进行几何变换。  
- **贡献**：实现 **跨空间‑时序关联**，在 **Something‑Something‑V2** 与 **EPIC‑Kitchens‑100** 上取得 **SOTA** 动作识别成绩。  

---

### 3️⃣ 3D / 点云重建与形状恢复

| 论文 | 任务 | 关键技术 | 主要成果 |
|------|------|----------|----------|
| **4. SADRNet** | 3D 稠密人脸对齐 & 重建 (wild) | **Self‑aligned Dual Face Regression**：分别预测 **姿态相关** 与 **姿态无关** 两个子脸，再通过 **occlusion‑aware self‑alignment** 融合。 | 在 **AFLW2000‑3D**、**Florence** 两大基准上显著领先现有方法。 |
| **8. Neural Implicit 3D Shapes from Single Images with Spatial Patterns** | 单图 → 隐式 3D 形状 | **Spatial‑Pattern‑aware Convolutional Kernel** + **可变形模式生成器**，在 2D 投影上捕获点采样的几何关系。 | 在合成与真实数据集上都超越传统仅靠外观特征的隐式网络。 |
| **15. Go with the Flows** | 点云生成 / 单视图重建 | **Mixture of Normalizing Flows**：多组件每个为小型 NF，自动在无监督下 **专门化** 于对象的子区域。 | 在 **ShapeNet** 上的生成、自动编码、单视图重建均比单流模型更细致且参数更少。 |
| **16. 3D Convolution Neural Network based Person Identification using Gait cycles** | 基于步态的身份识别 | **3D CNN** 对 **姿态‑骨架**（从 CASIA‑B）进行时空卷积，着重下半身关节角度特征。 | 与使用 silhouette 或单纯骨架特征相比，骨架输入显著提升识别准确率。 |

---

### 4️⃣ 跨模态融合与数据增强

| 论文 | 融合对象 | 方法亮点 | 实验结论 |
|------|----------|----------|----------|
| **6. Using GANs to Augment Data for Cloud Image Segmentation** | **GAN**‑生成云图 + 估计的 **二值掩码** | 通过 GAN 产生新图像并利用 **统计技术** 推断对应的真值掩码，实现数据增广。 | 在云/天空分割任务上取得显著精度提升。 |
| **9. Reducing the feature divergence of RGB and near‑infrared images using Switchable Normalization** | **RGB + NIR** 多光谱 | 将 **Switchable Normalization** 嵌入 **DeepLabV3**，显著降低两模态之间的 **对称 KL 散度**；搭配 **Hybrid Loss** 提升 **mIoU** 约 **10 %**。 | 在航空农业场景的分割上获得新纪录。 |
| **14. MOC‑GAN: Mixing Objects and Captions to Generate Realistic Images** | **Objects**（显式）+ **Captions**（隐式） | 1) 从 Caption 中推断 **隐式关系** 构造 **隐藏状态场景图**；2) 多层表示融合 **对象‑关系‑描述**；3) **分层注意力生成网络** + **phrase‑wise DAMSM** 细粒度监督。 | 在 **COCO** 上的 **Inception Score / FID** 均领先现有方法。 |
| **22. Feature‑based Style Randomization for Domain Generalization** | **特征层级风格随机化** | 将随机噪声注入特征风格，引入 **Progressive Training** 使全网络充分学习；相较于图像层面的 **Style Transfer**，提升 **样本多样性** 与 **目标域鲁棒性**。 | 在 **PACS、VLCS、Office‑Home** 三大 DG 基准上取得 SOTA。 |

---

### 5️⃣ 视频理解与时序建模

| 论文 | 目标 | 创新点 | 数据集 |
|------|------|--------|--------|
| **19. Technical Report: Temporal Aggregate Representations** | 长期视频理解 | **多粒度时间聚合框架**，探索 **时间尺度、上下文范围** 对长时序推理的影响；在 **EPIC‑KITCHENS‑100** 进行扩展实验。 | EPIC‑KITCHENS‑100 |
| **20. Transferring Knowledge from Text to Video: Zero‑Shot Anticipation for Procedural Actions** | 零样本动作预测 | **层次化文本‑视频模型**：从大规模 **文本语料** 学习指令知识，再迁移到视频，实现 **多步自然语言预测**。 | 新建 **Tasty Videos Dataset V2**（4022 条食谱） |
| **21. Transformed ROIs (TROI)** | 动作识别 | **ROI 变换模块** 直接在特征图层面建模 **对象‑对象** 时空交互；Plug‑and‑Play 于任意 CNN。 | Something‑Something‑V2、EPIC‑KITCHENS‑100 |

---

### 6️⃣ 医学图像、域
