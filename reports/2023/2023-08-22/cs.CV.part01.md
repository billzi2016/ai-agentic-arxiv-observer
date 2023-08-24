# 2023-08-22 · cs.CV · Part 1/1

> 论文数：91 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑08‑22 cs.CV 每日研究动态报告**  
（共 91 篇论文，全文依据摘要撰写，未加入任何未出现的信息）

---

## Ⅰ. 本日热点方向概览  

| 方向 | 关键关键词 | 代表性论文（序号） |
|------|-----------|-------------------|
| **Vision‑Language 大模型 & CLIP 系列** | 对比学习、Prompt Tuning、跨模态对齐、隐私、生成式模型 | 7、21、22、40、62、67、74、90 |
| **视频理解 & 长时序建模** | 开放世界定位、时序一致性、长时段动作、视频检索、目标追踪 | 2、11、30、31、44、70、76、69、38、39、29 |
| **高动态范围（HDR）与极端曝光** | LDR→HDR、光照/饱和补偿、无光流对齐 | 6、9 |
| **神经辐射场（NeRF）与新型视图合成** | 单次前向渲染、分布式辐射、结构化跨模态、文本驱动 3D | 8、23、60、88、53、36 |
| **医学/生物图像分割与数据集** | 无监督细胞识别、脑出血多类标注、核分割、3D 点云语义、组织级深度学习 | 10、18、35、50、16、57 |
| **自监督 / 对比学习新范式** | 自动模型评估、对比损失、跨视图聚类、时间调优 | 5、56、14、89 |
| **高效 Transformer 与模型弹性** | 维度 1 批处理、生成式架构搜索、频域 Token Mixer、可伸缩多任务 | 24、51、72、81、43 |
| **多模态融合与配准** | 跨模态对齐、局部差分隐私、密集配准、LiDAR 全局配准 | 15、27、41、73、42 |
| **新数据集/基准** | 3D 室内 ScanNet++、脑出血 BHSD、铁路检测 DL‑Rail、动物 3D、StoryBench | 35、41、48、50、80、75 |

---

## Ⅱ. 代表性工作深度解读  

### 1. Vision‑Language & CLIP 系列（7, 21, 22, 40, 62, 67, 74, 90）

| 论文 | 主要贡献 | 方法亮点 | 任务/实验 |
|------|----------|----------|----------|
| **7 – Random Word Data Augmentation with CLIP for Zero‑Shot Anomaly Detection** | 将 CLIP 的文本编码器当作“合成数据源”，通过随机词汇生成多样的正负样本，构建类别无关的异常检测器。| 1）在 Prompt 中加入随机词，扩大文本空间；2）仅使用 CLIP 产生的特征训练轻量前馈网络；3）无需任何真实训练图像。| 在多个工业异常检测基准上实现 SOTA 零样本性能，省去繁琐的 Prompt 组合。|
| **21 – Knowledge‑Aware Prompt Tuning (KAPT)** | 为 CLIP 等预训练 V‑L 模型设计 **离散+连续** 双模态 Prompt，显式注入外部知识，提升对未见类别的 Few‑Shot 分类。| 离散 Prompt 从类别描述抽取关键词；连续 Prompt 学习全局上下文；视觉适配头聚合显著注意特征。| 在 11 个少样本分类基准上超越 CoCoOp，未见类别准确率提升 3.22%。|
| **22 – ViLLA** | 首次系统评估 **高对偶复杂度**（单图对应多属性/区域）对传统 V‑L 预训练模型的影响，并提出两阶段 **Region‑Attribute 对齐** 框架。| ① 轻量自监督映射将图‑文对拆解为大量 region‑attribute 对；② 对齐阶段使用对比学习学习细粒度表示。| 在合成、商品、医学、自然图四大领域的细粒度检索/检测任务上分别提升 3.6 AP50 / 0.6 mAP 等。|
| **40 – GrowCLIP** | 针对 **在线增长的图文数据**，提出 **自动模型扩张**（Data‑driven architecture growth）而非固定网络。| 动态增长空间 + 参数动量继承（PIM），在每一步搜索最优架构；共享编码器提升跨模态融合。| 在 9 项零样本分类任务上平均 Top‑1 提升 2.3%，零样本图文检索 Top‑1 提升 1.2%。|
| **62 – Composed Image Retrieval using Contrastive Learning and Task‑oriented CLIP‑based Features** | 将 CLIP 作为特征基底，**两阶段**：① 任务导向的 CLIP 微调（图文特征求和），② 学习 **Combiner** 网络融合图文信息进行组合检索。| 通过对比学习统一视觉、文本特征；在 FashionIQ、CIRR 两大组合检索数据集上取得显著优势。|
| **67 – Unsupervised Prototype Adapter (UP‑Adapter)** | 完全 **无标注** 的 CLIP 适配器：用 CLIP 自身的跨模态对齐挑选高置信样本构建类原型，再进行轻量微调并与原 CLIP 预测残差融合。| 只需 8‑shot 级别的类原型，即可在 ImageNet‑sub、Domain‑Generalization 上超越 8‑shot CoOp、Tip‑Adapter。|
| **74 – GOPro** | 将 **自监督学习** 与 **CLIP** 融合：学习可微的图、文投影器（Prompt）并加入 **视觉对比 loss** 与 **Prompt 一致性 loss**。| 通过 CLIP 提取的视觉/风格原语生成任务相关 Prompt，实现跨域鲁棒的零样本分类。|
| **90 – CLIPMH (CLIP Multi‑modal Hashing)** | 利用 CLIP 统一的视觉/文本特征直接生成 **二元哈希码**，提升跨模态检索的精度。| 与现有多模态哈希基线相比，检索 MAP 提升最高 8.38%。|

> **趋势解读**：2023 年 8 月的 Vision‑Language 研究正从 “**如何更好地使用已有的 CLIP**” 向 “**动态、可扩展、隐私安全**” 迁移。Prompt 设计、数据驱动的模型增长、以及利用 CLIP 本身生成训练信号（如随机词、原型）成为热点；同时对高对偶复杂度的真实场景（医学报告、商品属性）展开系统评估，推动细粒度跨模态检索向实用化迈进。

---

### 2. 视频理解、长时序建模（2, 11, 30, 31, 44, 70, 76, 69, 38, 39, 29）

| 论文 | 关键创新 | 方法要点 | 数据/评估 |
|------|----------|----------|-----------|
| **2 – Video OWL‑ViT** | 将 **开放词汇检测**（OWL‑ViT）迁移到视频，通过 **Transformer Decoder** 实现帧间对象表示递归传播。| 时间递归的对象查询 → 前帧输出作为后帧查询；端到端训练。| 在 **TAO‑OW** 基准上实现更好的时序一致性，保持开放词汇能力。|
| **11 – TOPIC** | 提出 **并行关联范式**（Two‑round Parallel Matching）用于 MOT，利用 **运动 & 外观双特征** 动态挑选最适配度量。| 引入 **Attention‑based Appearance Reconstruction Module (AARM)** 强化外观；在 BEE24（复杂运动）上显著降低 FN。| 四大公开 MOT 数据集 + BEE24 达到 SOTA。|
| **29 – LOCATE** | **自监督** 对象发现：将运动信息加入 **Graph‑cut** 边权，产生高质量伪标签；随后 **Bootstrapped Self‑training** 提升分割网络。| 基于光流的运动约束 + 外观相似度；可直接用于 VOS、图像显著性等任务。| 在 DAVIS、FBMS 等多项基准上媲美或超越 SOTA。|
| **30 – Are current long‑term video datasets long‑term?** | 用 **“仅靠短期信息可解”** 的定义检验 **Breakfast / CrossTask / LVU** 三大长时序数据集，发现它们可被短期特征轻易解答。| 通过训练/测试只利用短段特征的模型进行对比实验。| 结论：需要更具长时依赖的基准。|
| **31 – Video BagNet** | **压缩时间感受野**（1/9/17/33 帧）以提升对子动作顺序变化的鲁棒性；对比 **3D ResNet‑50**。| 实验显示短感受野在子动作顺序变化时更稳健。| 在 synthetic & real 长时视频集上验证。|
| **44 – How Much Temporal Long‑Term Context is Needed for Action Segmentation?** | 引入 **稀疏注意力 Transformer** 捕获全视频上下文，系统比较不同上下文长度对 **Temporal Action Segmentation** 的影响。| 在 50Salads、Breakfast、Assembly101 上证明完整上下文是取得最佳性能的关键。|
| **70 – Multi‑event Video‑Text Retrieval (Me‑VTR)** | **新任务**：单视频包含多事件，文本只对应单一事件；提出 **Me‑Retriever** 与 **MeVTR loss**。| 将视频切片聚合为 **关键事件特征** 并进行跨模态对齐。| 在 **MovieNet**（场景分割）与 **TRIPOD**（叙事段落）上分别提升 AP/Total Agreement。|
| **76 – MoMA‑M3T** | **运动感知** 的单目 3D 多目标跟踪框架：① 运动特征；② **Motion Transformer** 捕捉时空依赖；③ **Motion‑aware Matching**。| 在 **nuScenes / KITTI** 上取得竞争性能且可即插即用。|
| **69 – TrackFlow** | 将 **多模态
