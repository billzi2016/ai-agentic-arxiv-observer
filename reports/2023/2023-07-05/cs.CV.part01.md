# 2023-07-05 · cs.CV · Part 1/1

> 论文数：43 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑07‑05 计算机视觉（cs.CV）当日研究动态报告  

**数据来源**：本报告基于 arXiv 当日（2023‑07‑05）cs.CV 类别的 43 篇论文的标题与摘要撰写，所有内容均严格来源于原文摘要，未进行任何捏造或超出摘要范围的推断。  

---

## 1. 当日热点方向概览  

| 热点方向 | 相关论文数 | 关键技术/关键词 |
|----------|------------|-----------------|
| **多模态学习 & Prompt / Prompt‑like 技术** | 7 | Multimodal Prompt Learning、Multimodal Prototypes、Cross‑Modality Vision Transformers、Diffusion‑based Prompt、Multimodal Reaction Generation |
| **Transformer 与自监督 / 自监督任务** | 9 | Vision Transformer（ViT、MSViT、MDViT、MSPT、MSViT、SOV‑STG‑VLA）、Masked AutoEncoder（MAE‑DFER）、Source Identification、Self‑Supervised Stochastic Classifier（S3C） |
| **医学/病理图像分割 & 大规模挑战** | 5 | KiTS21、MDViT（皮肤病灶分割）、MAE‑DFER（面部表情）、MDViT（小数据集）、Multi‑Scale Prototypical Transformer（WSI） |
| **视频理解 / 动作/时序定位** | 5 | Few‑Shot Action Recognition (TSA‑MLT)、Ego4D Moment Queries、Zero‑Shot Dense Video Captioning、Video Object Segmentation (MSDeAOT) 、Weakly‑Supervised Audio‑Visual Video Parsing |
| **生成模型安全 & 去标识化** | 4 | GAN‑based Dental De‑identification、Diffusion‑Generated Image Detection、DragonDiffusion（Drag‑style 编辑）、DeSRA（GAN‑SR Artifact 删除） |
| **图神经网络 / 图交互** | 3 | Social Bot Detection (MSGS)、Remote Sensing Change Detection (BGINet‑CD)、Point‑Set Registration (GAFAR) |
| **对象检测与匹配策略** | 2 | Unbalanced Optimal Transport for Detection、Spherical Feature Pyramid Networks |
| **遥感/三维感知 / 点云** | 3 | Pseudo‑Stereo 3D Detection (SVDM)、Marine Debris Detection (Sentinel‑2)、Building Height Estimation (SSL + OSM) |
| **其他新颖方向** | 4 | Neural Fields for Statistical Dependency Visualization、Interactive Conversational Head Generation、Line Graphics Digitization、Multimodal Reaction Generation |

> **总体趋势**：  
> 1. **多模态+Prompt** 正在向**极少标签**、**跨域**、**跨语言/视觉**方向渗透；  
> 2. **Transformer** 已从纯视觉分类向**稀疏样本学习、跨模态交互、可解释自监督**扩展，且大量工作通过 **轻量化或多尺度 token 化** 来降低计算成本。  
> 3. **医学图像分割** 继续受益于 **大规模挑战赛 (KiTS21)**、**跨域 ViT** 与 **自监督预训练**，在小数据场景下的突破尤为显著。  
> 4. **生成模型的安全与编辑**（GAN 去标识化、Diffusion 检测、Drag‑style 编辑）成为热点，反映出对 AI 生成内容 “可控、可信、隐私” 的共同关注。  
> 5. **少样本/增量学习**（Few‑Shot Action、FSCIL、Few‑Shot HOI）与 **自监督任务设计**（Source Identification、S3C）同步发展，表明社区在 **数据稀缺** 场景下的探索进入系统化阶段。

下面按主题对每篇论文进行**核心贡献、方法要点、实验与应用场景**的详细解读。

---

## 2. 多模态学习 & Prompt‑like 技术  

### 2.1 代表性工作概览  

| 编号 | 题目 | 核心创新 |
|------|------|----------|
| **[2]** | **Multimodal Prompt Learning for Product Title Generation with Extremely Limited Labels** | 首次将 **Prompt** 概念引入 **多模态标题生成**，通过构造 **多模态 Prompt 库**（图像 + 文本）在仅 1% 标注数据的情况下实现 **Few‑Shot** 超越全监督基线。 |
| **[5]** | **Multi‑Modal Prototypes for Open‑World Semantic Segmentation** | 将 **文本类名** 与 **低层视觉特征** 同时解耦为 **多模态原型（Multi‑Modal Prototypes）**，实现 **零/少样本+通用分割** 单一框架。 |
| **[24]** | **Interactive Image Segmentation with Cross‑Modality Vision Transformers** | 设计 **Cross‑Modality Vision Transformer**，在交互分割（点击、scribble）中显式建模 **图像 ↔ 交互信号** 的互信息，提升鲁棒性。 |
| **[15]** | **Prompting Diffusion Representations for Cross‑Domain Semantic Segmentation** | 利用 **Diffusion 模型的“prompt” 输入**（scene prompt + 随机化）提升跨域分割，并提出 **Test‑time Scene Prompt 学习** 的无监督适配。 |
| **[30]** | **RADiff: Controllable Diffusion Models for Radio Astronomical Maps Generation** | 在 **射电天文学** 场景使用 **条件 Diffusion** 生成多样化的合成天图，以 **数据增强** 缓解标注稀缺和类不平衡。 |
| **[32]** | **DragonDiffusion: Enabling Drag‑style Manipulation on Diffusion Models** | 通过 **特征对应的 classifier‑guidance** 与 **多尺度引导** 实现 **“拖拽式”** 图像编辑（平移、缩放、外观替换），无需模型微调。 |
| **[40]** | **MRecGen: Multimodal Appropriate Reaction Generator** | 首个 **多模态（文字、语音、视频）** 人类反应生成系统，能够在给定用户行为后产生 **同步文本、音频、视频** 反馈。 |

### 2.2 详细解读  

#### 2.2.1 极少标签下的多模态标题生成（[2]）  
- **任务背景**：电商新产品往往缺乏大规模标注的商品标题。传统图像标题生成依赖 **图像‑文字对** 的大数据。  
- **方法要点**：  
  1. **构造 multimodal prompts**：从 **图像特征、属性标签、写作风格** 三个模态抽取短句或关键词，形成 **Prompt 库**。  
  2. **检索式 Prompt 使用**：在少量标注（1%）的训练阶段，通过检索最相似的 Prompt 来驱动 **标题生成模型**（基于 Transformer 的 Decoder）。  
  3. **跨域实验**：在 **in‑domain** 与 **out‑of‑domain** 两种新产品类别上均表明，仅 1% 标注即可超过多数全监督基线；全量标注时更是刷新 SOTA。  
- **意义**：示范了 **Prompt‑based 少样本多模态生成** 的可行性，为电商等实际业务的快速上线提供技术路径。

#### 2.2.2 开放世界语义分割的多模态原型（[5]）  
- **挑战**：传统开放‑世界分割要么只依赖 **视觉示例**（few‑shot）要么只利用 **文本类名**（零样本），两者信息互补度低。  
- **创新**：  
  1. **语言多方面原型**：将类名经 **语言模型** 投射为 **多个子原型**（如属性、上下文），捕获语义的细粒度信息。  
  2. **视觉多语义原型**：对 **低层特征图** 进行聚类获取 **多个视觉原型**，保证空间细节。  
  3. **弹性掩码预测模块**：允许 **任意数量/形状的原型** 作为输入，从而统一 **Zero‑Shot、Few‑Shot、Generalized** 三种任务。  
- **实验**：在 **PASCAL‑5^i** 与 **COCO‑20^i** 上均显著超过前沿方法，且 **消融实验** 验证每个原型分支的必要性。  

#### 2.2.3 交互式分割的跨模态 Transformer（[24]）  
- **核心**：将 **点击/scribble** 交互信号视为 **第二模态**，在 **Transformer 的 Cross‑Attention** 中直接计算两模态之间的 **互信息**，而非仅在视觉特征上做自注意力。  
- **优势**：  
  - 对 **噪声点击** 具有更高容错性，实验显示在 **DAVIS、COCO‑S** 等基准上 **错误率下降 10%+**。  
  - **模块轻量**（仅加入跨模态层），易于与现有分割网络集成。  

#### 2.2.4 Diffusion 预训练特征的 Prompt 强化（[15]）  
- **发现**：Diffusion 预训练的特征在 **跨域**（合成 → 真实、晴天 → 雾天）上自然拥有 **更好的泛化**。  
- **两大技巧**：  
  1. **Scene Prompt**：向 Diffusion 主干提供 **场景文字描述**（如 “rainy street”），帮助模型聚焦域不变特征。  
  2. **Prompt Randomization**：训练时随机扰动 Prompt，进一步压制域特定偏差。  
- **Test‑time Adaptation**：在目标域仅用 **无标签图像** 通过 **梯度下降** 学习专属 Scene Prompt，实现 **无需额外网络改动** 的自适应。  

#### 2.2.5 Radio Astronomical Maps 的条件 Diffusion（[30]）  
- **应用价值**：SKA 等大型射电阵列产生的数据标注成本极高。  
- **方法**：使用 **条件 Diffusion** 在 **真实掩码** 或 **全合成掩码** 上生成 **放射源图像**，随后用于 **语义分割** 的数据增强。实验证明：在 **真实数据** 上使用合成图像可提升 **IoU 18%**（真实掩码）和 **4%**（全合成掩码）。  

#### 2.2.6 Drag‑style 图像编辑（[32]）  
- **技术细节**：  
  - **Classifier guidance** 基于 **Diffusion 中间特征对应**，将用户的 **拖拽路径** 转化为 **特征层面的目标梯度**。  
  - **多尺度 Guidance** 同时约束 **语义层** 与 **几何层**，保持内容一致性。  
  - 添加 **Cross‑branch Self‑Attention** 避免编辑后出现结构撕裂。  
- **贡献**：实现 **“拖动 + 直接可视化”** 的交互编辑，且 **无需重新训练** Diffusion 主干，使其适用于 **任意已有文本‑图像生成模型**。  

#### 2.2.7 多模态合适反应生成（[40]）  
- **目标**：在人机交互中提供 **语音、文字、视频** 三模态的自然反应。  
- **框架**：  
  1. **行为编码器** 捕获用户动作/语言信息。  
  2. **多模态生成器** 同时输出 **文本**（语言模型）、**音频**（声码器）和 **短视频**（动态图像生成）。  
- **实验**：在公开的人机交互数据集上达到 **视觉/听觉一致性** 的最先进分数，示例代码已公开。  

> **综述**：多模态 Prompt 与交互式 Prompt 正在从 **任务特定** 向 **跨域、跨模态统一框架** 演进，未来的研究可能围绕 **Prompt 自动生成、跨语言跨视觉对齐** 以及 **实时交互编辑** 进一步展开。

---

## 3. Transformer 与自监督（含稀疏样本）  

### 3.1 代表性工作  

| 编号 | 项目 | 关键技术 |
|------|------|----------|
| **[4]** | Task‑Specific Alignment & Multiple‑Level Transformer (TSA‑MLT) | 视频‑Few‑Shot，帧对齐 + 多层 Transformer + Fusion loss (L2 + OT) |
| **[14]** | MDViT – Multi‑Domain Vision Transformer | 多域适配器 + Mutual Knowledge Distillation |
| **[18]** | MAE‑DFER – Masked AutoEncoder for Dynamic Facial Expression Recognition | LGI‑Former (局部‑全局交互 Transformer) + 时间运动重建 |
| **[19]** | Source Identification (SI) – 新的自监督密集预测任务 | 合成多源图像 → 重建原始图像 |
| **[20]** | S3C – Self‑Supervised Stochastic Classifiers for FSCIL | 随机化类原型 + Self‑supervision |
| **[21]** | Instance‑Level MIL via Contrastive & Prototype Learning | 对比学习 + 原型伪标签 |
| **[26]** | Multi‑Scale Prototypical Transformer (MSPT) for WSI | Transformer + 原型聚类 + MLP‑Mixer 跨尺度融合 |
| **[27]** | MSViT – Dynamic Mixed‑Scale Tokenization | 条件门控选择局部 token 大小 + batch‑shaping loss |
| **[25]** | SOV‑STG‑VLA – Subject‑Object‑Verb decoding + Vision‑Language Advisor | 解耦 DETR‑style 解码 + VLM 融合 |
| **[31]** | Unbalanced Optimal Transport for Object Detection | OT 统一匹配 + 端到端 GPU 实现 |

### 3.2 详细解读  

#### 3.2.1 视频 Few‑Shot 与多层 Transformer（[4]）  
- **问题**：Few‑Shot 视频动作识别需处理 **时序噪声**（无关帧）以及 **多层级特征**（帧、段）。  
- **两大模块**：  
  1. **Task‑Specific Alignment (TSA)**：使用 **仿射变换** 对时间序列进行线性采样，剔除与动作无关的帧，实现 **动作持续时间对齐**。  
  2. **Multiple‑Level Transformer (MLT)**：分别对 **支持集原型** 与 **查询样本** 的 **多层特征**（低层、mid、high）进行 Transformer 编码，提取更丰富的时空信息。  
- **融合损失**：将 **L2 序
