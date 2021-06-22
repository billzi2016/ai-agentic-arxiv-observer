# 2021-06-20 · cs.CV · Part 1/1

> 论文数：22 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑06‑20 Computer Vision（cs.CV）研究动态报告**  
（共 22 篇论文，均来自 arXiv，内容严格依据摘要撰写，保留所有英文专有名词）

---

## 一、热点概览

| 方向 | 代表性论文 | 关键技术关键词 |
|------|------------|----------------|
| 文档结构与信息抽取 | TGRNet、TCPN、FloorPP‑Net | 表格图重构、弱监督序列标注、点柱 (Point Pillars) |
| 图像合成与生成 | ReGO、Deepfake Detection (AutoML)、Unpaired Image Captioning、Adversarial Attack & Explain | 参考图像引导、NAS、语义关系探索、几何扰动可视化 |
| 表示学习 / 自监督 | GLCNet、NCL、Manifold‑Matching | 全局‑局部对比学习、邻域正负样本、度量学习 |
| 视频理解 / 时空定位 | Augmented 2D‑TAN、LGBM‑Net、PRN、Occlusion‑aware Tracking | 双流时间定位、局部‑全局背景建模、提案关系网络、递归特征传播 |
| 医疗/可解释可视化 | WAU、Quality‑Aware Memory Net、CAMERAS | Transformer‑Decoder 上采样、交互式记忆、分辨率高的类激活映射 |
| 3D 重建 & BIM | NeuS、DeepMesh、FloorPP‑Net (Scan‑to‑BIM) | 隐式 SDF、可微分等值面提取、点柱‑特征预测 |
| 远程感知·农业 | GLCNet (Remote Sensing), Plant Disease Detection | 对比学习‑像素级分割、传统图像处理+机器学习 |
| 大规模噪声 / 长尾分类 | AliProducts Challenge Solution | CNN+Transformer、噪声清洗、权重归一化、TTA |

整体来看，**自监督/对比学习**、**跨模态（视觉‑语言）**、**可解释与交互式**、以及**高质量3D/隐式表面重建**是本日的两大技术潮流。下面对每个主题进行细致拆解，兼顾科研贡献与科普解读。

---

## 二、文档结构与信息抽取  

### 1. TGRNet: Table Graph Reconstruction Network  
- **任务**：从 PDF、扫描件等文档中自动恢复表格的行‑列结构。  
- **核心创新**：把表格结构视作 **图 (Table Graph)**，在网络中同步预测 **空间位置**（检测单元格）和 **逻辑位置**（第几行第几列）。网络由 **cell detection branch** 与 **cell logical location branch** 两条支路组成，实现端到端训练。  
- **实验**：在三大公开表格数据集以及新构建的 **TableGraph‑350K**（含图结构标注）上均取得显著提升。代码与标注计划公开，推动后续研究复现。  

### 2. TCPN: Tag‑Copy‑or‑Predict Network for Visual Information Extraction  
- **任务**：从文档图片的 OCR 结果中抽取关键信息（如发票、表单字段）。  
- **技术要点**：  
  - **统一编码器** 同时捕获 **语义** 与 **布局**（2‑D 位置信息）；
  - **弱监督** 只使用 **关键信息序列**（不需要完整 token‑level 标注），大幅降低标注成本；
  - **双模式解码器**：① **Copy‑or‑Predict** 在每一步可以直接拷贝输入 token 或生成新 token；② **Tag** 模式一次性对输入序列进行标注。  
- **结果**：在多个公开 VIE 基准上刷新 SOTA，证明弱监督与灵活解码的有效性。  

### 3. FloorPP‑Net: Reconstructing Floor Plans using Point Pillars for Scan‑to‑BIM  
- **任务**：将建筑楼层的点云（通过激光扫描得到）转换为 **BIM** 可用的平面图。  
- **方法**：  
  - 将点云投射为 **Point Pillars (PP)**，即在二维网格上堆叠高程特征，形成类似于 BEV (Bird‑Eye‑View) 的稠密表示；  
  - 网络直接输出 **拐角点** 与 **边缘**，实现端到端 **Scan‑to‑Floor‑Plan**。  
- **成绩**：在 **CVPR‑2021 Scan‑to‑BIM Challenge** 中排名第二；后续计划加入通用边缘生成、二维平面正则化以及完整三维 BIM 重建。  

> **科普解读**：这三篇工作共同解决了“机器如何把纸面信息或点云转化为结构化、机器可读的形式”。TGRNet 用图的视角捕捉表格的行列逻辑；TCPN 用弱监督让系统只学会抓住关键信息，省去繁琐标注；FloorPP‑Net 则把“点云→平面图”的过程全程交给深度网络，大幅提升建筑信息化的自动化程度。

---

## 三、图像合成、生成与对抗解释  

### 1. ReGO: Reference‑Guided Outpainting for Scenery Image  
- **任务**：在已有风景图像的边缘“外推”出合理的内容（图像外延），避免常见的模糊纹理与伪影。  
- **创新**：  
  - **Adaptive Content Selection (ACS)** 模块从 **参考图像** 中挑选最匹配的像素，直接填补目标图的缺失区域，提升纹理真实感。  
  - **Style Ranking Loss** 防止参考图的整体风格侵入目标图，使生成区域与原图保持一致的视觉风格。  
- **评测**：在 **NS6K** 与 **NS8K** 两大风景外延基准上显著超越纯生成对抗模型。  

### 2. Automated Deepfake Detection (AutoML)  
- **任务**：识别视频/图像伪造（deepfake），并估计伪造区域。  
- **方法**：通过 **自动机器学习 (AutoML)** 在大规模搜索空间中寻找最优网络结构，首次实现 **NAS**（Neural Architecture Search）用于 deepfake 检测。  
- **关键技巧**：在分类头之外额外预测 **潜在伪造区域**，提升模型对不同生成方式（GAN、FaceSwap 等）的鲁棒性。  
- **成果**：在两大公开 deepfake 基准上达到与专门手工设计网络相当的精度，且对新出现的伪造手法仍保持较好泛化。  

### 3. Exploring Semantic Relationships for Unpaired Image Captioning  
- **任务**：在没有图文配对数据的情况下生成图片说明。  
- **思路**：利用 **高层语义概念**（从视觉和文本两端分别抽取）搭建 **跨模态桥梁**；随后引入 **Semantic Relationship Explorer** 捕捉概念之间的关系，提升语义完整度。  
- **实验**：在 **MS‑COCO** 上即使完全不使用配对数据，也能得到可读的描述；在配对设置下对五个强基线均实现 **CIDEr** 提升最高 8%。  

### 4. Attack to Fool and Explain Deep Networks  
- **任务**：设计一种 **对抗攻击**，既能让网络错误分类，又能用产生的扰动来解释网络的决策边界。  
- **贡献**：  
  - 通过约束扰动只影响 **目标类别（source class）**，并抑制对 **非源类** 的误导，实现 **几何化、规则化** 的扰动图案。  
  - 将相同的扰动投影为 **可视化解释**，展示网络对“人类语义”概念的内部表征。  
  - 基于该解释能力，进一步实现 **图像生成、修复、交互式编辑**（在对抗鲁棒分类器上进行）。  
- **意义**：从“攻击”转向“解释”，为可解释机器学习提供了一种全新、可操作的工具。  

> **科普解读**：这些工作展示了 **“让机器学会创造、辨别、解释”** 三大能力的最新进展。ReGO 用真实像素补足缺口，提升合成图的细节；AutoML 自动寻找最强 deepfake 检测网络；无配对图像字幕通过语义共享突破数据瓶颈；对抗攻击则把“噪声攻击”变成“观察模型思考方式的放大镜”。  

---

## 四、表示学习与自监督  

### 1. GLCNet: Global and Local Contrastive Self‑Supervised Learning for Semantic Segmentation of HR Remote Sensing Images  
- **任务**：在高分辨率遥感影像上进行像素级语义分割，标注成本极高。  
- **双层对比学习**：  
  - **Global Style Contrastive**：对整幅图像的 **风格特征**（颜色、光照等）进行对比，学习图像级表征。  
  - **Local Matching Contrastive**：对局部区域（像素块）进行匹配，使特征具备 **像素级辨别力**。  
- **效果**：在 **ISPRS Potsdam** 数据集上，以仅 1% 标注量即可提升 Kappa 6% 超过所有 SOTA 自监督与 ImageNet 预训练方法；在跨域转移时甚至超越全监督基线。  

### 2. Neighborhood Contrastive Learning (NCL) for Novel Class Discovery  
- **任务**：在已有已标记类别的基础上，自动发现 **未标记新类别**（NCD）。  
- **核心想法**：  
  - 已标记数据训练的特征提取器能够把 **查询样本** 与其 **邻居** 投射到同一类；利用此属性构造 **伪正样本对** 进行对比学习，强化区分性。  
  - 通过在特征空间 **混合标记/未标记样本** 生成 **hard negative**，防止模型只关注易分样本。  
- **表现**：在 CIFAR‑100 上聚类准确率提升 **+13%**，在 ImageNet 上提升 **+8%**，显著领先当时所有 NCD 方法。  

### 3. Manifold Matching via Deep Metric Learning for Generative Modeling  
- **任务**：将 **生成模型** 与 **度量学习** 融合，实现更自然的图像生成与超分辨。  
- **框架**：  
  - **分布生成器** 负责生成围绕真实数据流形的样本；  
  - **度量生成器** 同时学习 **几何形状描述子**（质心、p‑diameter）与 **近似测地距离**，用于 **流形匹配**。  
- **实验**：在 **无监督图像生成** 与 **感知驱动超分** 两个任务上均取得与主流 GAN/Flow/Diffusion 方法相当或更优的视觉质量。  

> **科普解读**：自监督学习的目标是 **让机器在没有标签的情况下自行发现有用特征**。GLCNet 通过“全局风格 + 局部匹配”两步，使模型在遥感图像上既懂“这张图像的整体气候”，又能区分每一块田地；NCL 则教会模型 “看见邻居的相似性”，帮助它在没有标签的海量数据中把相同的东西聚在一起；Manifold Matching 则把 **几何距离感知** 引入生成模型，让机器在“造”图像时更懂得“形状的自然度”。  

---

## 五、视频理解、时空定位与目标追踪  

### 1. Augmented 2D‑TAN for Human‑centric Spatio‑Temporal Video Grounding (HC‑STVG)  
- **任务**：在长视频中定位 **人** 所在的 **时间段** 与 **空间框**，并与自然语言描述对齐。  
- **两阶段设计**：  
  - **阶段一**：改进 **2D‑Temporal Adjacent Network**（2D‑TAN）为 **Augmented 2D‑TAN**，引入 **Bi‑LSTM 上下文聚合** 替代 max‑pool，提升对连续片段的理解；采用 **Random Concatenation Augmentation (RCA)** 增强训练鲁棒性。  
  - **阶段二**：利用 **MDETR**（跨模态检测器）对每帧生成 **语言查询框**，并通过手工规则在已定位的时间段内挑选最匹配的框。  
- **实验**：在公开 HC‑STVG 基准上取得显著提升，证明时序上下文与跨模态检索的协同效应。  

### 2. Weakly‑Supervised Temporal Action Localization (LGBM‑Net)  
- **任务**：仅使用视频级标签（无时间标注）定位动作的起始与终止。  
- **技术**：  
  - **Local‑Global Background Modeling (LGBM)**：在 **Multi‑Instance Learning** 框架下，对 **背景** 与 **前景** 进行局部细粒度与全局统一建模，缓解缺乏负样本的问题。  
  - 使用 **CSN、SlowFast、TDN、ViViT** 四种强大特征提取器并做模型融合，最终在 **HACS 2021 Challenge** 获得 **22.45% mAP**。  

### 3. Proposal Relation Network (PRN) for Temporal Action Detection  
- **任务**：在未剪辑的长视频中检测并分类多段动作（ActivityNet Challenge 2021）。  
- **改进**：在 **BMN**（Boundary‑Matching Network）基线上加入 **PRN**，学习 **提案之间的关系**（
