# 2023-07-06 · cs.CV · Part 1/1

> 论文数：49 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑07‑06 cs.CV 当日研究动态报告  

**论文总量**：49 篇  
**报告结构**  
1. 热点方向概览（4‑5 条主线）  
2. 代表性工作与核心贡献（按方向逐篇展开）  
3. 新颖方法与技术亮点  
4. 值得关注的趋势与未来展望  
5. 附：所有论文列表（标题 + 关键要点）  

> **阅读提示**：本报告严格依据各篇摘要撰写，未对未出现的信息进行猜测。专有名词、模型、数据集均保留原英文写法，方便检索。为帮助非专业读者，每个技术点后均给出通俗解释。

---

## 1. 热点方向概览

| 方向 | 关键技术/关键词 | 涉及论文（编号） |
|------|----------------|-------------------|
| **① Diffusion‑模型在图像/视频生成与编辑中的深化** | Diffusion、条件扩散、颜色调色板、少量人类反馈、全景外推、动态图像生成 | 1、6、11、38、39 |
| **② 多模态学习与跨模态检索** | 多模态数据、视觉‑语言、视频问答、动作质量评估、跨模态数据分析、医学 VQA、跨模态数据评估 | 2、18、26、30、37、41、46、49 |
| **③ 医疗影像中的公平性、域适应与小样本学习** | 医学图像分割/诊断、子群可分离性、半监督/自监督、对抗式数据增强、预训练策略 | 9、10、12、15、23、36、47 |
| **④ 计算机视觉安全（Deepfake、反欺诈、对抗攻击）** | Deepfake 检测、序列恢复、面部活体检测、对抗样本生成、图像恶意使用检测 | 3、16、13、32、42 |
| **⑤ 大规模数据、模型压缩与结构搜索** | NAS、搜索空间收缩、数据过滤、蒸馏、轻量化模型、无监督预训练 | 33、34、35、40、44、45 |
| **⑥ 3D/点云、光场与几何重建** | LiDAR 实例分割、光场重建、参考视频超分辨率、全景深度生成、光场渲染 | 20、22、28、38、43 |
| **⑦ 细粒度动作分析与姿态估计** | Figure‑skating 多模态动作数据、手势/姿态自监督、动作质量评估 | 2、27 |
| **⑧ 数据高效学习（主动学习、少样本、对比预训练）** | 主动学习、对比自监督、少量标注、Few‑Shot、Proto‑CLIP | 4、30、31、34 |

> **总体趋势**：  
1. **Diffusion 模型正从“高质量生成”转向“可控编辑、跨任务迁移”和“极少人类监督”**；  
2. **多模态大模型（Vision‑Language、Video‑Foundation）在医学、视频问答等专业场景的落地需求上升**；  
3. **公平性、偏差与可解释性成为医学影像 AI 的核心评估维度**；  
4. **安全问题（Deepfake、对抗样本、未授权数据使用）日益受到系统性研究**；  
5. **大模型的训练/推理成本推动了 NAS、蒸馏、轻量化模型以及数据过滤技术的快速发展**。

---

## 2. 代表性工作与核心贡献（按方向逐篇展开）

### 2.1 Diffusion‑模型在图像/视频生成与编辑

| 编号 | 题目 | 核心贡献 & 方法 | 任务/实验 |
|------|------|----------------|-----------|
| **1** | **Dequantization and Color Transfer with Diffusion Models** | - 首创在 **量化图像**（即 8‑bit 颜色）上训练 Diffusion，利用 **调色板** 作为可解释、可约束的控制信号。<br>- 提出 **加权二分匹配** 实现调色板迁移；<br>- 通过 **纹理条件（亮度、梯度、阈值梯度）** 实现颜色与纹理同步控制，解决传统上色不能改变亮度的问题。<br>- 支持 **局部重染** 与 **整体重上色** 两类编辑。 | 对 23,000+ 图像进行定量/定性评估，实验显示在极端调色板迁移下仍保持自然感。 |
| **6** | **Censored Sampling of Diffusion Models Using 3 Minutes of Human Feedback** | - 将 **“审查”(censoring)** 任务转化为在预训练 Diffusion 上训练 **奖励模型**；<br>- 人类仅提供 **几分钟** 的二分类标注，即可生成 **不包含不良内容** 的样本。<br>- 证明 **极低标注成本** 已足以显著抑制有害生成。 | 在公开的 **Stable Diffusion** 基线上进行对比实验，展示生成质量保持不变且误生成率降低。 |
| **11** | **Single Image LDR to HDR Conversion using Conditional Diffusion** | - 将 **LDR→HDR** 看作 **条件图像‑到‑图像** 翻译任务，使用 **Classifier‑Free Guidance** 的 **DDPM**。<br>- 引入 **深度 CNN 自动编码器** 以提升条件特征表示；<br>- 设计 **Exposure Loss**，直接对曝光区域梯度方向进行约束，提升暗部/高光细节恢复。 | 在 **HDR+、Kalantari** 数据集上实现比传统三段管线（去噪、对齐、融合）更简洁且性能相当的结果。 |
| **38** | **PanoDiffusion: 360° Panorama Outpainting via Diffusion** | - 采用 **Latent Diffusion Model (LDM)** 处理 **RGB‑D** 双模态，训练时使用深度信息，推理时仅需 **RGB**。<br>- 引入 **渐进相机旋转**（在每一步扩散中旋转视角），确保生成的全景在环形上无接缝。 | 在 **室内 360° 数据** 上比最新 GAN‑based 方法在视觉一致性和深度质量上领先。 |
| **39** | **Text‑Guided Synthesis of Eulerian Cinemagraphs** | - 创新**图像双胞**概念：同一文本生成 **艺术化图像** 与 **自然风格图像**，后者用于 **运动分割与光流** 推断。<br>- 将 **运动信息** 从自然图像迁移到艺术图像，实现 **静‑动双重控制** 的 cinemagraph。 | 在 **自然与艺术场景** 上的用户研究表明，文本到动图的真实性与艺术满意度显著优于同类方法。 |

#### 亮点解读（非专业读者）  
- **“调色板”**相当于给模型一个颜色参考表，模型会在保持原有纹理的情况下把图像的颜色调到用户指定的配色。  
- **“少量人类反馈”**说明即便只让模型看几分钟的标记，它也能学会“不生成违规内容”。  
- **“LDR→HDR”** 传统摄影需要硬件和复杂的多帧合成，本文只用单张低动态范围的图片，通过扩散模型直接“想象”出高亮部细节。  

---

### 2.2 多模态学习与跨模态检索

| 编号 | 题目 | 主要数据/任务 | 方法亮点 |
|------|------|----------------|----------|
| **2** | **Fine‑grained Action Analysis: A Multi‑modality and Multi‑task Dataset of Figure Skating** | - 新建 **MMFS** 数据集：11671 条片段，256 类动作 + 质量评分。<br>- 包含 **RGB、骨骼(skeleton)** 两种模态。 | 首次在同一数据集中提供 **空间/时间细粒度标签** 与 **动作质量评估**，为细粒度动作识别提供基准。 |
| **18** | **MomentDiff: Generative Video Moment Retrieval from Random to Real** | - 视频时段检索（语言 ↔ 视频）。<br>- 两套 **抗偏置数据集**：Charades‑STA‑Len、Charades‑STA‑Mom。 | 通过 **噪声→真实片段** 的扩散过程实现 **从随机初始化逐步收敛**，克服数据集时间偏置。 |
| **26** | **Multi‑modal multi‑class Parkinson disease classification using CNN and decision level fusion** | - PD、SWEDD、健康三类分类。<br>- 融合 **MRI（灰/白质）+ DTI（FA、MD）** 四种模态。 | 四个独立CNN的 **加权融合** 达到 **95.53%** 精度，展示跨模态信息的互补性。 |
| **30** | **Proto‑CLIP: Vision‑Language Prototypical Network for Few‑Shot Learning** | - 将 **CLIP** 的视觉、语言嵌入转化为 **类别原型**。<br>- 通过 **原型对齐** 提升少样本分类。 | 支持 **无训练 (training‑free)** 与 **微调** 两种模式，在机器人感知等实际场景中表现优异。 |
| **37** | **VideoGLUE: Video General Understanding Evaluation of Foundation Models** | - 3 大任务（动作识别、时序定位、时空定位）+ 8 数据集。<br>- 对 **7 种视频/图像基础模型** 进行统一评估。 | 发现 **视频原生模型** 在动作与时序任务上优势明显；**适配方式**（冻结 vs. fine‑tune）对性能差异关键。 |
| **41** | **Adaptive Generation of Privileged Intermediate Information for Visible‑Infrared Person Re‑Identification** | - V‑I 跨光谱行人再识别。 | 生成 **中间特征域**（privileged images），通过 **对抗训练** 缩小 V 与 I 的分布差距，提升匹配准确率。 |
| **46** | **It is not Sexually Suggestive, It is Educative. Separating Sex Education from Suggestive Content on TikTok Videos** | - 新建 **SexTok** 多模态数据集（视频+转写文本），标注三类：暗示、教育、其他。 | 基于 **Transformer** 的二分类实验表明任务“可学习但具挑战”，为平台内容审核提供基准。 |
| **49** | **Read, Look or Listen? What's Needed for Solving a Multimodal Dataset** | - 通过 **小规模人工标注** 解析 TVQA 等数据集对 **单/多模态需求**。 | 发现 **70%+** 的问题可单模态解答，提示当前数据集对 **真正跨模态融合** 的考验不足。 |

#### 亮点解读  
- **MMFS** 为 **细粒度体育动作**（如花样滑冰）提供了前所未有的细致标注，帮助模型学会区分微小的姿态差异和技术评分。  
- **MomentDiff** 用 “随机噪声 → 正确时间段” 的生成式思路，避免了传统检索中必须预设候选框的偏见。  
- **Proto‑CLIP** 把大模型 CLIP 的强大语义对齐能力搬到 **原型网络**，让少量样本也能产生可靠的分类中心。

---

### 2.3 医疗影像中的公平性、域适应与小样本学习

| 编号 | 题目 | 关注问题 | 方法核心 |
|------|------|----------|----------|
| **9** | **The Role of Subgroup Separability in Group‑Fair Medical Image Classification** | 子群可分离性 ↔ 偏差 | 通过理论与实验展示 **子群可分离度** 与 **算法公平性** 的关联；在 TB、肺结节等多模态医学图像上验证。 |
| **10** | **Semi‑supervised Domain Adaptive Medical Image Segmentation through Consistency Regularized Disentangled Contrastive Learning** | SSDA（少量目标标注） | 两阶段：① 用 **内容‑域解耦对比学习 + 像素级一致性** 预训练编码器；② 在 **半监督** 环境中微调分割头。 |
| **12** | **Bundle‑specific Tractogram Distribution Estimation Using Higher‑order Streamline Differential Equation** | 高阶纤维束追踪 | 提出 **Bundle‑specific Tractogram Distribution (BTD)** 估计框架，采用 **高阶流线微分方程**，在全局层面约束纤维走向。 |
| **15** | **Revisiting Computer‑Aided Tuberculosis Diagnosis** | TB 检测、标注稀缺 | 建立 **TBX11K** (11k CXR + 框注) 数据集，提出 **SymFormer**（对称搜索注意力 + 对称位置编码），针对胸片的左右对称性设计特征学习。 |
| **23** | **DisAsymNet: Disentanglement of Asymmetrical Abnormality on Bilateral Mammograms using Self‑adversarial Learning** | 乳腺对称性异常 | 使用 **不对称异常变换 + 自对抗学习** 分离异常与对称影像，辅助 **异常分类、分割、定位**。 |
| **36** | **Achieving Reliable and Fair Skin Lesion Diagnosis via Unsupervised Domain Adaptation** | 多源 UDA 与公平性 | 对比 **单源 / 合并源 / 多源 UDA** 策略，证实多源 UDA 能提升 **少标签目标域** 的准确率并缓解少数族裔偏差。 |
| **47** | **To pretrain or not to pretrain? A case study of domain‑specific pretraining for semantic segmentation in histopathology** |
