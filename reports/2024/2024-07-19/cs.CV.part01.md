# 2024-07-19 · cs.CV · Part 1/1

> 论文数：88 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑07‑19 cs.CV 研究动态报告  
**共 88 篇论文（第 1/1 部分）**  

> 本报告严格依据摘要内容撰写，所有结论均来自原文。为帮助非专业读者理解，每篇论文的核心贡献、技术要点、任务场景及实验设置均以通俗语言解释；专有名词、模型、数据集、方法名称保持原英文形式不翻译。报告结构为 **热点方向 → 代表性工作 → 新颖方法 → 值得关注的趋势**，并在每一方向下尽量覆盖所有相关论文，突出共性、差异与亮点。

---

## Ⅰ. 热点方向概览  

| 方向 | 涉及篇数 | 关键词（抽取） |
|------|----------|----------------|
| **连续学习 / 增量学习** | 1, 11, 34, 35, 45, 47, 48 | ADDP、Domain Prototypes、Dual‑Bias Reduction、Classifier Pre‑tuning、Non‑Exemplar CIL、Selective Class Attention Distillation、SparseCraft |
| **隐私保护 / 防伪 / 公平性** | 2, 24, 36, 59 | Chameleon / P3‑Mask、Score Normalization、Forbes、Fair Forgery Detection |
| **文本‑到‑3D 生成与多模态 3D 表征** | 3, 7, 62, 66? actually 66 is lung; 70?; 73, 74, 75 | PlacidDreamer、Multi‑modal Relation Distillation、HOTS3D、M2D2M、T2V‑CompBench、CHOPINLLM |
| **视频&图像超分辨率 / 视频帧插值** | 5, 20, 31, 41? (ranking loss), 43? (sign language), 44? not, 48? no | RealViformer、360VFI、Mono‑ViFI、Bucketed Ranking‑Based Loss |
| **点云 & 3D 重建 / 注册 / 分割** | 8, 12, 16, 17, 18, 40, 45, 46, 48? (SparseCraft), 53? (Dyn‑Adapter), 57? no | ClickFormer、PointRegGPT、Dynamic Radiance Fields、DVQ‑VAE、PDCNet、OCTrack/OCTrackB、Dataset Distillation (ATT) |
| **多任务 / 联合感知（检测、分割、追踪、描述）** | 13, 15, 22, 23, 25, 27, 28, 33, 38, 39, 42, 47, 58, 60, 62, 71, 72, 77, 80, 84, 85, 86 | Multi‑modal Relation Distillation, OCTrack, Stable‑Hair, TCBTrack, Zero‑Shot Underwater Gesture, MC‑PanDA, VCR for low‑shot CLIP, Visual Text Generation, Normative Diffusion Auto‑Encoder, Gaussian Splatting Compression, Memory‑Efficient Pseudo‑Labeling, SCAD, etc. |
| **数据增强 / 合成 (GAN / Diffusion) 与噪声优化** | 13, 29, 31, 38, 51, 54, 55, 63, 64, 67 | Diffusion Noise Selection, Shape‑and‑Style GAN, Adaptive Frequency Enhancement, Normative Diffusion Auto‑Encoder, Concept Blending, EmoCAM, Panoptic Segmentation of Mammograms, Multi‑Class Nuclei Augmentation, Co‑synthesis of Histopathology Nuclei, etc. |
| **医学影像与健康诊断** | 9, 19, 46? (not), 55, 66, 68, 69? (motion), 71? not, 77? not | TTA‑OOD (GI), TB detection (CXR), Mammogram Panoptic Segmentation, AttentNet (lung nodule), DEPICT (explanations for classifiers) |
| **新型评估基准 / 数据集** | 15, 20, 30, 42, 50, 56, 61, 71, 73, 77, 81, 82, 87, 88 | OCTrackB, 360VFI, Seismic Fault SAM, GF‑UniDA, OpenSU3D, Straightforward Layer‑wise Pruning, Road Surface Condition dataset, YOLOv8+PCA for layout hotspot, etc. |
| **效率提升（轻量、压缩、快速推理）** | 4, 23, 41, 53, 56, 58, 70, 73? (speed), 79, 83, 84 | Deep Feature Surgery, TCBTrack, Bucketed Ranking‑Based Loss, Dyn‑Adapter, SLS, Evolutionary s‑rep, PD‑APE, LORTSAR, etc. |
| **公平/解释/可视化** | 24, 59, 60, 61, 62? not, 68, 69? (explanation), 70? not | Score Normalization, Fair Forgery Detection, DEAL, Counterfactual Explanations for Report Generation, etc. |

> **总体趋势**：  
1. **连续学习与无记忆增量** 继续渗透到生理测量、视觉分类、语义分割等传统 CV 任务，出现了 **非样本（non‑exemplar）** 方法（如 PASS++、NeST）以及 **领域原型** 的新型记忆机制。  
2. **隐私与公平** 受监管与伦理推动，出现针对人脸识别的 **个性化遮蔽 mask（P3‑Mask）** 与 **后处理分数归一化** 的方法，兼顾安全与可用性。  
3. **文本‑到‑3D 与多模态 3D 表征** 正在突破生成一致性与细节饱和的瓶颈，**PlacidDreamer** 通过统一多视角扩散模型以及 **Balanced Score Distillation** 解决饱和冲突；**MRD、HOTS3D** 等则在 CLIP‑引导下提升跨模态对齐。  
4. **生成模型的噪声层面** 研究（如 “Not All Noises Are Created Equally”）表明 **噪声选择/优化** 可显著提升扩散模型的生成质量，这为后续 **Diffusion‑based 数据增强** 提供了新思路。  
5. **高效推理** 仍是热点：从 **Multi‑exit 网络的 Deep Feature Surgery** 到 **Bucketed Ranking‑Based Loss**，旨在 **降低训练/推理 FLOPs** 与 **内存占用**，尤其在 **Transformer‑based 检测** 与 **大规模多模态** 场景。  
6. **自监督与对比学习** 继续深化，**BOD‑VCL** 通过 Koopman 理论分离 static 与 dynamic 语义，解决了对比学习中静态‑动态互相掩盖的问题。  
7. **跨域与开放集** 评估基准（OCTrackB、OpenSU3D、Seismic Fault SAM）不断完善，为 **开放世界感知** 与 **无源域适应** 打下基准层面支撑。  

---

## Ⅱ. 代表性工作详解  

### 1. 连续学习 / 增量学习（共 7 篇）

| 编号 | 核心贡献 | 方法亮点 | 任务/数据集 | 主要实验 |
|------|----------|----------|------------|----------|
| **[1] ADDP** | 首个针对 **远程光体积描记 (rPPG)** 的连续学习框架，解决训练数据逐步到达导致的**灾难性遗忘**。 | - 使用 **Adapter** 进行高效微调<br>- 引入 **Domain Prototypes**（针对回归任务）<br>- **特征增强** 与 **推理简化** 将可能被遗忘的任务转化为熟悉任务 | rPPG 信号回归；构建 **rPPG Continual Learning Protocol**（首个此类协议） | 在多个公开 rPPG 数据集上显著降低遗忘率，代码开源 |
| **[11] PASS++** | 在 **非样本** 类增量学习 (Non‑Exemplar CIL) 中提出 **双偏差降低框架**，既解决 **表示偏差** 又解决 **分类器偏差**。 | - **Self‑Supervised Transformation (SST)** 丰富输入空间特征<br>- **Prototype Augmentation (protoAug)** 在特征空间中生成旧类原型<br>- **Hardness‑aware** 与 **Multi‑view Ensemble** 进一步提升 | 多类分类（CIFAR‑100、ImageNet‑S、COCO‑LT） | 与最先进的基于记忆的 CIL 方法在不保存任何旧样本的情况下达到相近甚至更好性能 |
| **[34] NeST** | **分类器预调 (Classifier Pre‑tuning)** 思路：在正式训练前学习 **旧分类器 → 新分类器** 的映射，防止新任务学习时对特征提取器的剧烈扰动。 | - 利用 **Cross‑task Class Similarity** 初始化映射矩阵<br>- **两阶段训练**：先预调再正式训练 | Pascal VOC 2012、ADE20K | 提升了所有基线的增量分割表现，尤其在 **背景漂移** 场景下 |
| **[35] RAPF** | 将大规模 **CLIP** 预训练模型用于 **类增量学习**，提出 **自适应表示调整** 与 **参数融合** 两步机制。 | - **Representation Adjustment**：利用文本特征衡量新老类冲击<br>- **Decomposed Parameter Fusion**：在适配层微调时融合旧参数 | 多个类增量分类基准（ImageNet‑R、CIFAR‑100） | 在保持 **零样本迁移** 能力的同时，显著缩小忘记率 |
| **[45] CPP (Continual Panoptic Perception)** | 将 **多模态统一持续学习** 拓展到 **像素级分类、实例分割、图像级描述** 三任务，首次在遥感图像上实现 **全景感知的增量学习**。 | - **Collaborative Cross‑Modal Encoder (CCE)** 同时输出 **分割** 与 **caption**<br>- **Task‑Interactive Knowledge Distillation (TKD)** 及 **Task‑Asymmetric Pseudo‑Labeling** 防止遗忘<br>- **Joint Optimization** 端到端 | Fine‑grained Panoptic Perception 数据集（遥感） | 相比单任务增量学习提升 **13%+** 的全景质量 (PQ) |
| **[47] SCAD** | 面向 **多标签** 连续学习，提出 **Selective Class Attention Distillation**：仅将教师网络中 **相关类注意力** 传递给学生，避免无关信息干扰。 | - **Attention‑based Representation Distillation**<br>- **Selective Transfer**：基于类关系过滤 | 两个多标签数据集（如 VOC‑Multi‑Label、COCO‑Multi‑Label） | 超越所有现有多标签 CL 方法，验证了多标签环境的独特挑战 |
| **[48] SparseCraft** | 在 **少样本 3D 重建** 场景下，结合 **SDF** 与 **Radiance Field** 并通过 **几何线性化** 降低噪声敏感性。 | - **Implicit Neural Shape Linearization** 使 SDF 在等值面附近尽可能线性<br>- **MVS‑guided** 约束提升稀疏视图的鲁棒性 | 常用稀疏视图基准（DTU、BlendedMVS） | 训练时间 <10 min，重建与新视图合成均超过现有方法 |

> **趋势解读**：  
- **原型‑记忆**（Domain Prototypes、Prototype Augmentation）与 **自监督变换** 成为非样本增量学习的关键。  
- **跨模态/全景** 增量学习开始出现（CPP），表明未来会有 **统一感知** 的持续学习系统。  
- **多标签** 仍是未被充分解决的难点，SCAD 展示了 **注意力蒸馏** 的潜力。

---

### 2. 隐私保护、面部防伪与公平性（共 4 篇）

| 编号 | 核心贡献 | 方法亮点 | 任务/实验 |
|------|----------|----------|-----------|
| **[2] Chameleon** | 生成 **用户专属的 P3‑Mask**，让同一用户只需一次 mask 即可在所有图像上防护，兼顾 **即时保护** 与 **高视觉质量**。 | - **Cross‑image Optimization**（一次生成多图）<br>- **Perceptibility Optimization**（保持图片自然）<br>- **Focal Diversity‑optimized Ensemble** 对未知 FR 模型提升鲁棒性 | 两大人脸识别基准（MS‑Celeb‑1M、LFW） | 在对抗攻击下优于三种 SOTA，且可用作 **FR 授权密钥** |
| **[24] Score Normalization for Demographic Fairness** | 通过 **后处理**（Z‑norm、T‑norm）并加入 **人口统计信息**，在 **高安全门限** 下提升人脸识别的 **公平性**。 | - **Demographic‑aware normalization**<br>- 同时考虑 **genuine / impostor** 同类协同 | 两个人口统计数据集（性别、种族） | 提升 5‑8% 的公平性指标且不牺牲 AUC |
| **[36] Forbes** | 生成 **人类不可辨认、机器可辨识** 的人脸遮蔽图像。先通过 **多随机遮蔽变换** 破坏人类可识别特征，再 **反向传播微调参数** 使机器模型仍能识别身份。 | - **Backpropagation Refinement Scheme**<br>- **两阶段渲染**：随机+优化 | 多个公开人脸数据集 | 同时实现 **100%** 人类不可辨认 与 **几乎不降** 机器识别率 |
| **[59] Fair Forgery Detection (FairFD)** | 首个 **种族公平** 评估与提升的图像伪造检测数据集、评测指标与 **后处理微调**（BPFA）。 | - **FairFD**：平衡种族、规模最大伪造数据集<br>- **Bias Pruning with Fair Activations (BPFA)**：不需重新训练即可提升公平性 | 12 种主流伪造检测模型 | 在公平性指标上取得 **SOTA**，且对新模型同样有效 |

> **趋势解读**：  
1. **个性化防护**（Chameleon、Forbes）正在取代传统 **对每张图像单独扰动** 的方式。  
2. **公平性** 研究从 **模型训练阶段** 向 **后处理**（Score Normalization）以及 **数据集层面**（FairFD）扩展，逐步形成 **完整评估–改进闭环**。  
3. 兼顾 **隐私** 与 **可用性**（如 Chameleon 的 de‑obfuscation key）成为新设计目标。

---

### 3. 文本‑到‑3D 生成 & 多模态 3D 表征（共 9 篇）

| 编号 | 核心贡献 | 方法亮点 | 任务/数据 |
|------|----------|----------|-----------|
| **[3] PlacidDream
