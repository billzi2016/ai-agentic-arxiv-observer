# 2023-06-12 · cs.CV · Part 1/1

> 论文数：48 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑06‑12 cs.CV 每日研究动态报告  

**文献总量：48 篇**（涵盖医学影像、遥感、航空、视频、生成模型、跨模态、模型加速与高效、几何等价网络等多个前沿方向）。本报告在严格遵循摘要信息的前提下，对当日出现的研究热点、代表性工作、创新方法以及值得关注的趋势进行系统梳理，力求让非专业读者也能把握每项技术的核心贡献与潜在应用价值。

---

## 1. 当日热点方向概览  

| 方向 | 关键技术/模型 | 代表性论文（题目） |
|------|--------------|-------------------|
| **医‑用影像智能化** | 弱监督信息抽取、关键帧特征中心引导、跨密度适应、局部‑全局特征融合、域适应、跨模态深伪检测 | 1、4、7、12、13、25、41 |
| **多模态视觉‑语言 & 检索** | 大规模贴纸数据集 + StickerCLIP、全局‑局部语义补全（GLSCL）、检索增强对比学习（RECO）、Zero‑shot检测+ImageNet 标签、文本‑图像交叉注意 | 3、27、28、35、42 |
| **生成模型与伪造检测** | 双流交叉注意网络、掩码自编码 Transformer、非关键音素‑唇形关联、生成式 Plug‑and‑Play、正交微调 | 5、6、16、31、39 |
| **Transformer 统一与加速** | 多分辨率 Transformer（AerialFormer）、Fast Diffusion Model、Token Pruning for Detection、Hessian‑based Pruning、MaskedFusion360、Lie Group‑CNN | 2、14、20、18、22、11 |
| **几何等价 / 变换不变网络** | Lie Group‑CNN (Scale‑Rotation‑Equivariant)、Token Pruning 动态率、Hessian‑trace 计算加速、旋转增强集成学习 | 11、20、18、17 |
| **数据稀缺与弱监督** | 合成数据驱动的药品语言模型、Sticker820K 合成标注、合成‑逆向哈希、Zero‑shot检测+图像标签、主动学习驱动的遥感多标签微调 | 1、3、10、8、9 |
| **视频理解 + 大语言模型** | 视频‑LLM 交互助手（Valley）、乳腺超声视频分类引导、结肠镜语义解析、3D 点云编辑（InstructP2P） | 4、12、30、24 |
| **高效/轻量感知模型** | 轻量 CNN‑Transformer 云检测（CD‑CTFM）、低光增强 LUT‑GCE、快速卷积削减、元学习‑采样、元学习‑超参数搜索 | 26、21、18、14 |

> **总体趋势**：  
> 1. **弱监督/合成数据**成为缓解标注成本的主流手段，尤其在医学处方、贴纸、哈希等任务中表现突出。  
> 2. **Transformer 与卷积的混合架构**（AerialFormer、CD‑CTFM）继续主导高分辨率语义分割及跨传感器融合。  
> 3. **跨模态对齐**从 CLIP 基础向**全局‑局部协同**（GLSCL）和**检索增强**（RECO）进化，显示出对细粒度概念学习的强烈需求。  
> 4. **模型加速**不再仅依赖硬件优化，而是通过**动量扩散**、**Hessian 近似**、**Token 动态剪枝**等算法层面手段显著降低训练/推理成本。  
> 5. **鲁棒性**（对抗、图像腐蚀、低光）与**可解释性**（类关联嵌入、全局解释学习）同步提升，凸显实际部署需求。  

下面逐一展开每个方向的代表性工作，详细说明其方法亮点、实验设置与实际意义。

---

## 2. 医疗影像智能化  

### 2.1 弱监督手写处方药名抽取  
- **论文**：*Weakly supervised information extraction from inscrutable handwritten document images*  
- **任务**：从手写处方图像中抽取药品名称，仅提供“图像—药名列表”的弱标签（无位置信息）。  
- **核心方法**：  
  1. **兴趣区域定位**：通过弱标签的出现频次推断药行（medicine line）区域。  
  2. **领域语言模型注入**：使用仅基于**合成手写药名**生成的药品语言模型，对定位结果进行语言约束，提高识别概率。  
- **实验**：在真实药方数据上相比最先进 OCR‑plus‑信息抽取方案提升 **>2.5×** 的药名抽取准确率。  
- **意义**：突破 OCR 错误累积的瓶颈，为临床处方数字化、药品监管提供低成本弱监督方案。

### 2.2 乳腺超声视频分类（KGA‑Net）  
- **论文**：*Boosting Breast Ultrasound Video Classification by the Guidance of Keyframe Feature Centers*  
- **任务**：对乳腺超声**视频**进行良恶性分类，利用公开**BUSV**数据集。  
- **创新**：  
  - 引入 **KGA‑Net**：同时接收**视频片段**与**静态图像**进行多模态训练。  
  - **Coherence loss**：将静态图像的特征中心（class‑wise）作为约束，引导视频帧的注意力聚焦于关键区域。  
- **效果**：在 BUSV 上显著提升分类精度，并通过帧级注意力可视化展示模型解释性。  
- **应用**：为乳腺癌早筛提供更丰富的时序信息，降低对大量标注视频的依赖。

### 2.3 乳腺密度跨域检测（In‑context Cross‑Density Adaptation）  
- **论文**：*In-context Cross-Density Adaptation on Noisy Mammogram Abnormalities Detection*  
- **任务**：在 **VinDr‑Mammo** 数据集中，克服不同乳腺密度（dense vs. fatty）导致的检测性能下降。  
- **方法**：  
  - **Domain Adaptive Object Detection (DAOD)** + **Noise Latent Transferability Exploration (NLTE)** 框架，实现跨密度特征迁移。  
  - **鲁棒增强**：自研数据增强模块在源‑目标域之间构建视觉桥梁。  
- **结果**：整体 mAP 提升约 **5%**，显著优于常规检测模型。  
- **价值**：凸显 **域适应** 在医学影像中对密度分布差异的关键作用。

### 2.4 结肠镜视频语义解析  
- **论文**：*Semantic Parsing of Colonoscopy Videos with Multi‑Label Temporal Networks*  
- **任务**：对结肠镜手术视频进行 **多标签时间序列分割**（包括手术活动、事件、解剖标记）。  
- **技术**：  
  - **多标签时间网络**：可在 **监督** 与 **无监督** 两种模式下训练。  
  - **大规模评估**：在 300+ 手工标注视频上评估，使用消融实验量化各组件贡献。  
- **意义**：为自动报告生成、质量评估提供细粒度时序信息，为临床工作流自动化奠定基础。

### 2.5 长尾医学影像分类（Head‑to‑Tail Feature Fusion）  
- **论文**：*Feature Fusion from Head to Tail for Long‑Tailed Visual Recognition*  
- **任务**：提升 **长尾分布**（少数类）在医学图像（如血细胞、皮肤病）中的识别率。  
- **方法**：  
  - **Head‑to‑Tail Fusion (H2T)**：在 **特征图层面** 将部分 **头类特征** 替换至 **尾类特征**，实现语义信息的“嫁接”。  
  - 在 **分类器调校阶段** 直接插入，无需改动原网络结构。  
- **实验**：在多种长尾基准（包括血细胞数据集、HAM10000）上显著提升尾类准确率，验证了决策边界的优化效果。  

### 2.6 医学影像解释性学习（Class Association Embedding）  
- **论文**：*Active Globally Explainable Learning for Medical Images via Class Association Embedding and Cyclic Adversarial Generation*  
- **任务**：提升医学图像分类的 **全局可解释性**，克服传统局部热图的局限。  
- **关键**：  
  - **类关联嵌入 (CAE)**：编码 **类相关向量** 与 **个体风格向量**，通过循环对抗生成“类转换”合成样本。  
  - **主动 XAI 框架**：在类向量空间上沿特定路径移动，生成对比样本，直观展示类别判别依据。  
- **结果**：在多个医学分类任务上得到更精准的显著图，并能可视化疾病病理特征。  

### 2.7 图像腐蚀鲁棒性分析（MUFIA）  
- **论文**：*Frequency‑Based Vulnerability Analysis of Deep Learning Models against Image Corruptions*  
- **贡献**：提出 **MUFIA**（Multiplicative Filter Attack）自动搜索 **频域** 组合，使模型在保持语义一致的前提下出错。  
- **发现**：即使是针对已知腐败（如 ImageNet‑C）进行鲁棒训练的模型，也会在 **低可视度** 的频率扰动下失效。  
- **启示**：提示后续鲁棒性研究需覆盖更广的 **频谱空间**，而非仅依赖已有的腐败基准。

---

## 3. 多模态视觉‑语言 & 检索  

### 3.1 大规模中文贴纸检索（Sticker820K & StickerCLIP）  
- **任务**：构建 **Sticker820K**（820k 图‑文对），支持 **情感、文字、风格** 多维标注，并在此上进行 **文本‑图检索**。  
- **方法**：  
  - 训练 **StickerCLIP**：在贴纸数据上微调 CLIP，显著提升**Mean Recall** 超 **66 %**。  
  - 通过 **LLM Prompt‑Tuning** 将检索功能扩展至 **指令式** 检索（用户可用自然语言描述需求）。  
- **应用**：即时聊天、社交平台的贴纸推荐、情感计算等场景。

### 3.2 检索增强对比学习（RECO）  
- **论文**：*Retrieval‑Enhanced Contrastive Vision‑Text Models*  
- **核心思路**：在 **CLIP** 基础上加入 **外部记忆检索**，在推理时用 **跨模态检索信息** 对嵌入进行 **轻量融合**（单层 Fusion Transformer）。  
- **性能**：在 **Stanford Cars**、**CUB‑2011**、**OVEN** 等细粒度任务上分别提升 **+10.9、+10.2、+7.3**，在未见类别上甚至超过微调模型。  
- **意义**：展示 **“检索+模型”** 双管齐下可弥补大模型知识缺口，提供了一种低成本提升细粒度零样本能力的路径。

### 3.3 全局‑局部语义补全（GLSCL）  
- **论文**：*Global and Local Semantic Completion Learning for Vision‑Language Pre‑training*  
- **创新**：设计 **GLSCL** 任务，联合 **Masked Global Semantic Completion (MGSC)** 与 **Masked Local Token Completion (MLTC)**，实现 **全局‑局部对齐**。  
  - MGSC：重建 **全局语义向量**（提升跨模态表示的整体一致性）。  
  - MLTC：恢复 **局部融合 token**（增强局部细节捕获）。  
- **实验**：在 **VQA、图文检索、视频‑文检索** 等主流 VLP 基准上刷新 SOTA。  
- **附加**：提出 **ALIGN‑BENCH** 用于评估全局‑局部对齐能力，为后续研究提供统一评测。

### 3.4 零样本检测借助图像标签（ImageNet 标签）  
- **论文**：*Augmenting Zero‑Shot Detection Training with Image Labels*  
- **问题**：ZSD 训练数据稀缺，导致检测模型与 **CLIP** 嵌入空间对齐不足。  
- **方案**：利用 **ImageNet** 的 **图像标签**（不含框信息）作为 **额外监督**，提升检测头的嵌入对齐。  
- **结果**：在 COCO 65/15 分割下，对未见类的 **mAP** 提升 **3.3**（约翻倍于前沿工作）。  

### 3.5 大规模贴纸数据的自动标签 & 生成（Zero‑shot CIR）  
- **论文**：*Zero‑shot Composed Text‑Image Retrieval*  
- **贡献**：提出 **自动化数据构建流水线**（利用 LAION‑5B）生成 **组合检索**（CIR）训练集；并提出 **TransAgg**（Transformer‑based Adaptive Aggregation）融合文本与图像信息。  
- **效果**：在 **CIRR、FashionIQ** 零样本评测中表现 **持平或显著领先** 于已有 SOTA。  

---

## 4. 生成模型与伪造检测  

### 4.1 双流交叉注意 AI‑生成图像检测  
- **论文**：*AI‑Generated Image Detection using a Cross‑Attention Enhanced Dual‑Stream Network*  
- **系统**：由 **残差流（SRM）** 捕获高频纹理与 **内容流** 捕获低频伪造线索构成，二者通过 **跨多头注意力** 信息交互。  
- **数据**：自行构建 **DALLE2** 与 **DreamStudio** 的文本‑图对。  
- **优势**：在各类分辨率图像上超越传统 CG 检测，兼具 **鲁棒性**（跨数据库、噪声扰动）与 **可解释性**（显式纹理 vs 内容特征）。

### 4.2 掩码自编码 Transformer 检测 Deepfake（时空双
