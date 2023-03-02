# 2023-03-01 · cs.CV · Part 1/1

> 论文数：62 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑03‑01 cs.CV 每日研究动态报告**  
（共62篇论文，全部基于摘要原文撰写，未作任何捏造或推断）

---

## 一、热点方向概览

| 方向 | 主要技术路线 | 代表性论文（编号） |
|------|--------------|-------------------|
| **生成模型与扩散‐Diffusion** | 将 diffusion 迁移到连续函数、层级控制、任意尺寸恢复、非自回归生成 | 3、15、25、57 |
| **视觉‑语言/多模态对齐** | CLIP‑style 视觉‑语言预训练、跨模态检索、图文匹配、文档图像预训练 | 5、6、35、42、17 |
| **3D / NeRF 重建与导航** | 隐式 SDF、可渲染神经辐射图、街景 NeRF、室内平面约束 | 12、20、56、14 |
| **点云与三维感知** | 动态卷积实例分割、最近邻适配器、LiDAR 全局特征聚合、跨模态 anomaly detection | 14、50、38、46 |
| **人脸/表情分析 & 质量评估** | 多任务情感模型、基于 CLIP 的 FER、姿态质量评估、可解释多标签 | 4、6、39、40 |
| **安全/对抗 & DeepFake 相关** | 逆向背标触发、特征层攻击、稀疏对抗轮廓、提升检测聚焦 | 9、11、16、47、58 |
| **医学图像与弱监督分割** | RECIST‑驱动的弱监督分割、病理无监督检测、质量感知自监督 pre‑train | 10、48、41、42 |
| **遥感与航拍分析** | UAV 交通监测、建筑轮廓序列预测、跨尺度变化描述、快速多模态匹配 | 24、19、26、22 |
| **自监督/高效微调** | 结构化视觉提示、领域感知三元组损失、统一调参框架 U‑Tuning、细粒度标签约束 | 7、60、49、30 |
| **新数据/基准发布** | 纱线参数数据集、合成自行车姿态、海底伪装检测、橄榄品种数据集 | 1、53、62、33 |

> **科普小贴士**  
> - **Diffusion**：一种把噪声逐步“去噪”而生成图像的概率模型；近年与 **GAN**、**NeRF** 竞争，优势在于训练更稳。  
> - **NeRF**（Neural Radiance Field）：把 3D 场景压进一个连续体素函数，通过体渲染合成全新视角。  
> - **视觉‑语言预训练（CLIP）**：把图片和文字映射到同一向量空间，实现“看图说话”。  
> - **对抗攻击**：在图像中埋入肉眼难辨的扰动，使模型产生错误预测；“反向攻击”即尝试恢复原始触发器。  

---

## 二、代表性工作详细解读

### 1. 生成模型与扩散（Diffusion）  

| 编号 | 关键创新 | 方法概述 | 任务/实验 |
|------|----------|----------|----------|
| **3** | **Diffusion Probabilistic Fields (DPF)** | 将 diffusion 直接建模在 **连续函数（field）** 上，摆脱传统需要把场映射到潜向量的限制。只用单一去噪网络即可在 2D 图像、3D 几何、甚至非欧几里得空间上训练。 | 在多模态基准上展示同一网络即能生成图像、点云、体积分布。 |
| **15** | **Collage Diffusion** | 通过 **层 (layer) + alpha‑mask** 的方式把用户提供的对象分层，利用 **文本‑图像交叉注意力** 与 **ControlNet** 对每层独立调和，实现 **局部可编辑、全局和谐** 的图像生成。 | 与前沿层控制方法对比，保持对象位置、属性更好，支持交互式编辑。 |
| **25** | **Unlimited‑Size Diffusion Restoration** | 通过 **Mask‑Shift**（局部遮罩平移）和 **Hierarchical Restoration** 消除分块恢复的边缘不连续，实现 **任意分辨率零样本图像恢复**。不需要任何额外参数。 | 在超分、去噪、去模糊任务上验证，无缝拼接大图像，显著降低伪影。 |
| **57** | **StraIT (Stratified Image Transformer)** | 把图像分层 **(stratified tokenization)**，在每层上采用 **非自回归 (NAR)** 生成，大幅提升 **采样速度**（比 AR、Diffusion 快 10‑100 倍）且 **FID=3.96**（256×256）→ **3.36**（加 classifier‑free guidance）。 | 与最新 Diffusion、AR 对比，保持图像质量并显著加速，展示领域转移（风格迁移、domain transfer）潜力。 |

**共性与趋势**  
- **统一模型**：DPF 证明 diffusion 可以统一处理欧式/非欧式连续域，预示未来会出现 **跨模态统一生成框架**。  
- **用户可控性**：Collage Diffusion 与 StraIT 都在 **层/ token 级别** 为用户提供精细控制，符合“生成‑编辑‑迭代”工作流的需求。  
- **大尺寸实用化**：Unlimited‑Size 方法通过 **局部‑全局协同**（Mask‑Shift + Hierarchical）解决了部署时的尺寸限制，推动 diffusion 在工业图像恢复中的落地。

### 2. 视觉‑语言 & 多模态对齐  

| 编号 | 关键创新 | 方法概述 | 任务/实验 |
|------|----------|----------|----------|
| **5** | **Selectively Hard Negative Mining (SelHN)** | 在图文匹配的 **triplet loss** 中，依据 **梯度消失条件** 动态决定是否使用硬负样本，防止早期梯度趋于 0。 | 在 Flickr30K、MS‑COCO 上实现 SOTA，显著提升收敛速度。 |
| **6** | **CLIPER** | 基于 **CLIP** 的统一框架，加入 **Multiple Expression Text Descriptors (METD)**，将表情的细粒度文本描述注入对比学习，提高 **静态/动态 FER** 的解释性和准确率。 | 在 FER2013、RAF‑DB、AffectNet 上刷新 SOTA。 |
| **35** | **CKSTN**（Style Transformer with Common Knowledge Optimization） | 在轻量 Transformer 中加入 **Common Knowledge Adaptor (CKA)**，其中 **Style Embedding Extractor (SEE)** 捕获跨层风格信息，**Common Knowledge Optimizer (CKO)** 动态学习多模态共通概念。 | 在 MS‑COCO、Flickr30K 上超越已有检索模型，且参数更轻。 |
| **42** | **RAMM**（Retrieval‑augmented Biomedical VQA） | 采集 **PMCPM**（医学图文对）做大规模预训练；在微调时 **检索相似图文** 并通过 **retrieval‑attention** 融合，提高 **医学 VQA** 的准确率。 | 在 Med‑VQA2019、2021、VQARAD、SLAKE 上均得到显著提升。 |
| **17** | **StrucTexTv2** | 采用 **text‑region‑level masking** 同时做 **Masked Image Modeling** 与 **Masked Language Modeling**，只需要图像输入（无需 OCR），提升文档图像理解的 **文本语义捕获**。 | 在 DocVQA、PubLayNet、TableBank 等任务上实现或超过 SOTA。 |

**共性与趋势**  
- **从硬负样本到自适应采样**（SelHN）显示跨模态对齐训练正从 **“一次采样”** 向 **“动态梯度感知”** 迁移。  
- **语言标签化** 已成为提升视觉任务解释性的核心（CLIPER、CKSTN），即 **“文字→语义约束→视觉”** 的闭环。  
- **检索增强**（RAMM）证明在 **数据稀缺** 的专业领域，**先检索后推理** 能显著压缩标注成本。  

### 3. 3D / NeRF 重建与导航  

| 编号 | 关键创新 | 方法概述 | 任务/实验 |
|------|----------|----------|----------|
| **12** | **P²SDF**（Pseudo Plane‑regularized Signed Distance Field） | 通过 **颜色相似像素 → 伪平面** 估计平面，利用 **两阶段权重分配** 在训练阶段正则化 SDF，配合 **关键点‑导向光线采样**，提升低纹理（墙、地）区域的重建质量。 | 在 Manhattan、非 Manhattan 室内数据集上取得竞争性表现；不依赖额外布局假设。 |
| **20** | **Renderable Neural Radiance Map (RNR‑Map)** | 以 **grid‑wise latent codes** 存储各像素的视图嵌入，可直接转化为 **NeRF** 用于渲染；基于此构建 **定位**（单图检索）与 **导航**（图‑目标导航）框架。 | 在 NRNS 数据集上实现 65.7% 成功率，较前沿方案提升 18.6%。 |
| **56** | **S‑NeRF**（Street‑view NeRF） | 针对 **大尺度、稀疏、非重叠** 的街景，改进 **场景参数化** 与 **相机姿态**，并使用 **稀疏 LiDAR** 提供深度先验及置信度，进一步扩展至 **运动车辆的渲染**。 | 在 nuScenes、Waymo 上相比基线降低 MSE 7‑40%，PSNR 提升 45%。 |
| **14** | **ISBNet** | **Cluster‑free 实例分割**：通过 **Instance‑aware Farthest Point Sampling** 生成 **instance kernel**，利用 **Box‑aware 动态卷积** 将 3D 包围盒注入解码，提高密集对象分离能力。 | 在 ScanNetV2、S3DIS、STPLS3D 上刷新 AP，推理仅 237 ms/场景。 |

**共性与趋势**  
- **场景约束 + 数据驱动**：P²SDF 与 S‑NeRF 都通过 **几何先验（平面、LiDAR、相机）** 与 **深度学习** 的融合，显著改善 **低纹理/稀疏视角** 的重建。  
- **可渲染的嵌入（RNR‑Map）** 为 **定位/导航** 提供了“**记忆‑渲染**” 双重功能，预示着 **“地图即模型”** 的新范式。  
- **实例化 kernel**（ISBNet）显示 **点云实例分割** 正向 “**无聚类、端到端**” 方向迈进，减少对手工聚类质量的依赖。

### 4. 点云与三维感知  

| 编号 | 创新点 | 方法概述 | 实验 |
|------|-------|----------|------|
| **14** (同上) | **动态卷积** + **实例‑aware采样** | 见上 | 同上 |
| **38** | **ORCHNet** | 将 **多种全局特征聚合**（max‑pool, attention, etc.）融合为 **鲁棒全局描述子**，专用于 **果园 LiDAR 场景**，跨季节鲁棒性显著。 | 在夏季/秋季数据上均优于 SOTA。 |
| **50** | **SN‑Adapter** | **Nearest‑Neighbor Adapter**：利用已训练网络的特征库构建 **空间原型**，推理时检索 K‑NN 并线性混合输出，**零额
