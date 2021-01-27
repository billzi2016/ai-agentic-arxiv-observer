# 2021-01-26 · cs.CV · Part 1/1

> 论文数：39 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑01‑26 计算机视觉（cs.CV）‑ 当日研究动态报告**  

> 本报告基于当日 arXiv 所收录的 39 篇论文，遵循“只写出现的内容、保留专有名词、信息密度高、兼顾科普”的原则，对每篇工作进行核心提炼，并在此基础上归纳热点方向、代表性工作、创新方法与值得关注的趋势。  

---  

## 一、热点方向概览  

| 方向 | 关键议题 | 代表性论文（编号） |
|------|----------|--------------------|
| 1️⃣ **视频理解 & 内容摘要** | 事件边界检测、视频摘要评估、密集语义预测、质量评估、超分辨率 | 2、3、21、29、32、25 |
| 2️⃣ **3D 感知、重建与渲染** | NLOS 成像、纹理一致化、实时神经 SDF、共动相机、立体匹配、光谱检测 | 1、15、31、20、26、18 |
| 3️⃣ **对抗鲁棒性 & 可解释性** | 雷达/视觉对抗攻击、跨模态攻击、解释方法、伪造检测 | 7、8、14、16、36、35 |
| 4️⃣ **跨域、通用与长尾学习** | 图结构迁移、残差长尾、局部监督、原型自监督、超像素、少样本对比学习 | 10、12、13、27、30、34、24 |
| 5️⃣ **数据集与基准建设** | 大规模音视频、光谱高亮、漫画自动生成、关键点描述、视野算法 | 3、18、24、26、32、33、38、39 |
| 6️⃣ **生物特征 / 医学影像** | 耳部识别、轻度认知障碍、组织切片生存分析 | 5、11、37 |
| 7️⃣ **其他新颖任务** | 轨迹预测、情感识别、人物再识别、RGB‑D 语义分割、图像字幕 | 9、22、19、23、25、28 |

从整体上看，**视频内容感知**和**跨模态/跨域通用模型**仍是当前最活跃的研究热点；与此同时，**对抗安全**与**可解释 AI**在实际部署（如智能家居、自动驾驶）中的重要性日益突显。  

---  

## 二、代表性工作详述  

### 1. Video Understanding 系列  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|------|----------|----------|-----------|
| **2** | *Generic Event Boundary Detection: A Benchmark for Event Segmentation* | 提出 **GEBD** 任务：在无 taxonomy 限制的情况下检测视频中的自然事件边界。 | ① 新标注指南；② 构建 **Kinetics‑GEBD** 基准，规模超过 ActivityNet、EPIC‑Kitchens。③ 基准上评估多种监督/无监督模型。 | 人类实验验证标注一致性；在 TAPOS 与 Kinetics‑GEBD 上公开代码。 |
| **3** | *How Good is a Video Summary?…* | 建立 **VISIOCITY** 长视频摘要数据集，覆盖 6 类、丰富概念标注。 | ① 自动生成多参考摘要（间接标签），与人工摘要等价。② 提出多特征损失（连续性、意图、 diversidade）统一学习。 | 在 VISIOCITY 上对比 SOTA，展示多参考学习显著提升；提供评估框架避免单一指标偏差。 |
| **21** | *Dense Semantic Forecasting in Video by Joint Regression of Features and Feature Motion* | 首次将 **特征‑到‑运动 (F2M)** 与 **特征‑到‑特征 (F2F)** 双模块结合，用于像素级未来语义预测。 | ① 可分离运动与“新出现”场景的影响；② 使用可形变卷积与空间相关性；③ 可直接挂在任意单帧网络上。 | 在语义、实例、全景分割三大任务上刷新 SOTA，展示对运动与新场景的泛化能力。 |
| **29** | *RAPIQUE: Rapid and Accurate Video Quality Prediction of User Generated Content* | 提出 **RAPIQUE**—融合自然场景统计 (NSS) 与深层卷积特征的无参考视频质量模型。 | ① 同时建模空间‑时间带通统计；② 轻量实现，速度比同等精度的 SOTA 快 1‑2 量级。 | 在多个 UGC 质量数据库上实现首屈一指的效果，代码已开源。 |
| **32** | *Deep Burst Super-Resolution* | 利用 **BurstSR** 数据集，实现多帧 RAW 图像的对齐‑融合超分辨率。 | ① 像素‑级光流对齐深层嵌入；② 注意力融合模块自适应加权；③ 端到端 RAW→RGB 超分辨率。 | 在智能手机 burst 数据上显著优于单帧 SR 与传统 MFSR，提供真实场景基准。 |
| **25** | *CPTR: Full Transformer Network for Image Captioning* | 将 **Transformer** 完全用于图像字幕（无 CNN 特征提取），直接对 **序列化原始图像块** 进行编码。 | ① 端到端全 Transformer；② 通过自注意力捕获全局空间上下文；③ 可视化 “patch‑to‑word” 注意力。 | 在 MS‑COCO 上超越传统 “CNN+Transformer” 基线，展示纯注意力架构的潜力。 |

> **趋势解读**：视频理解正从“单一任务（动作/检测）”向**通用、跨尺度、跨模态**方向演进。数据集规模化（VISIOCITY、Kinetics‑GEBD）和 **多参考学习** 成为提升模型鲁棒性与真实感的重要手段；同时，**轻量化、实时评估**（RAPIQUE）以及 **纯 Transformer** 架构（CPTR）预示着模型将进一步摆脱重型卷积依赖。

---

### 2. 3D 感知、重建与渲染  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|------|----------|----------|-----------|
| **1** | *Fast Non-line-of-sight Imaging with Two-step Deep Remapping* | 首次使用 **商用 Lidar** + **两步生成式深度映射** 完成 **NLOS** 成像，实现毫秒级响应、毫米级精度。 | ① 经济硬件替代高端瞬态探测；② 两阶段生成网络（粗到细）保证高保真。 | 在合成与真实彩色物体实验中均达成毫秒级、毫米级重建。 |
| **15** | *Consistent Mesh Colors for Multi-View Reconstructed 3D Scenes* | 基于 **跨视图相关性** 直接生成 **空间一致的纹理图**，无需显式全局优化。 | ① 通过视图‑面交叉相关得到颜色先验；② 用该先验加权最佳视图纹理。 | 在 Matterport3D 等数据集上实现更一致的纹理且计算更快。 |
| **31** | *Neural Geometric Level of Detail: Real-time Rendering with Implicit 3D Shapes* | 用 **八叉树特征体** + **离散 LOD** 表示 **神经 SDF**，实现 **实时渲染** （2‑3 量级加速）。 | ① 仅对必要 LOD 进行查询；② 连续 LOD 通过 SDF 插值实现。 | 在复杂几何上保持 SOTA 重建误差，同时帧率足以应用于交互式图形。 |
| **20** | *CoMo: A novel co‑moving 3D camera system* | 研发 **双相机同步旋转平台**，可在飞行鸟群等长轨迹场景下持续跟踪。 | ① 通过帧‑级标定融合静态姿态与动态转动；② 提出 “3D 测试” 评估校准误差 ~1%。 | 系统与校准方法对大规模动物行为研究具有普适价值。 |
| **26** | *Semi-synthesis: A fast way to produce effective datasets for stereo matching* | 揭示 **纹理渲染** 对立体匹配比 **几何建模** 更关键，提出 **半合成** 数据生成管线。 | ① 高逼真纹理 + 简化几何；② 大规模快速生成。 | 在 Middlebury、KITTI、ETH3D 上取得 SOTA，显示合成‑真实 gap 可大幅缩小。 |
| **18** | *LIGHTS: LIGHT Specularity Dataset for specular detection in Multi-view* | 发布 **18 场高质量建筑渲染**、**2603 视角** 的光谱高光数据集，专用于 **specular highlight 检测**。 | ① 物理渲染确保光照可控；② 提出基于聚合的快速检测方法（提升 3.6% 精度、降低两个数量级时间）。 | 为多视图光照感知提供首个大规模基准。 |

> **趋势解读**：**硬件成本降低 + 深度生成** 正在打破传统 3D 成像的高昂门槛；同时，**结构化特征体（八叉树、跨视图先验）** 与 **轻量化渲染** 让隐式形状实现实时交互成为可能。数据合成策略（半合成、光谱渲染）在提升训练效果方面展示了可复制的通用思路。  

---

### 3. 对抗鲁棒性 & 可解释性  

| 编号 | 题目 | 核心发现 | 方法亮点 | 实验/数据 |
|------|------|----------|----------|-----------|
| **7** | *Investigating the significance of adversarial attacks and their relation to interpretability for radar‑based human activity recognition systems* | Radar‑CNN **同样易受白盒/黑盒对抗攻击**，且攻击可仅改动 **padding**。 | ① 四种威胁模型实验；② 用 **Grad‑CAM** 揭示攻击聚焦关键特征。 | 验证对抗样本与解释热图高度相关，提示防御需兼顾解释性。 |
| **8** | *SkeletonVis: Interactive Visualization for Understanding Adversarial Attacks on Human Action Recognition Models* | 首个交互式可视化系统 **SkeletonVis**，帮助人类洞察 **姿态模型** 的对抗攻击机制。 | ① 实时渲染骨架扰动；② 与 Grad‑CAM、姿态关键点关联。 | 用户实验显示该系统能显著提升对攻击根因的理解。 |
| **14** | *Visual explanation of black-box model: Similarity Difference and Uniqueness (SIDU) method* | 提出 **SIDU**——通过 **相似度差异** 与 **唯一性** 双指标定位负责预测的整块对象区域。 | ① 多层次评估（应用、人工、功能性）证明优越性；② 在对抗攻击下仍保持鲁棒解释。 | 代码已开源，适用于任意黑箱视觉模型。 |
| **16** | *Towards Universal Physical Attacks On Cascaded Camera‑Lidar 3D Object Detection Models* | 通过 **单一 3D 网格 + 可微渲染** 同时扰动 **RGB 与点云**，对 **Frustum‑PointNet** 在 KITTI 上降低检测率 **≈73%**。 | ① **跨模态** 物理可实现攻击；② 统一几何‑纹理优化框架。 | 证明了多传感器感知系统的统一脆弱性。 |
| **36** | *The Effect of Class Definitions on the Transferability of Adversarial Attacks Against Forensic CNNs* | 在 **法医图像检测** 场景中，**类定义微调**（即使只改动标签顺序）即可导致 **攻击不可转移**。 | ① 系统性对比多种攻击在结构相同但标签不同的网络上的转移率。 | 对防御设计提出新思路：通过“类定义多样化”提升鲁棒性。 |
| **35** | *Deep Video Inpainting Detection* | 首个 **VIDNet** 用于检测 **视频内插**（inpainting）位置，结合 **Error Level Analysis** 与 **Quad‑directional Local Attention**。 | ① 双流 encoder‑decoder + ConvLSTM 捕捉时空关联；② 局部四向注意提升细粒度检测。 | 在多种伪造视频上显著优于已有检测方法，具备跨域泛化能力。 |

> **趋势解读**：对 **多模态感知**（雷达、相机、点云）进行 **统一对抗攻击** 已不再是理论，而是可落地的安全隐患；与此同时，**解释性方法**（SIDU、Grad‑CAM 结合）与 **交互式可视化**（SkeletonVis）在帮助研发者定位漏洞、设计防御方面扮演关键角色。对标记体系的细微变动也能显著影响攻击转移性，为 **防御硬化** 提供了新思路。  

---

### 4. 跨域、通用与长尾学习  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|------|----------|----------|-----------|
| **10** | *Graphonomy: Universal Image Parsing via Graph Reasoning and Transfer* | **图推理 + 迁移** 框架统一不同语义层级的图像解析任务（人解析、全景分割）。 | ① **Intra‑Graph Reasoning**（域内语义图）+ **Inter‑Graph Transfer**（跨域图）<br>② 融合标签层次与人类知识的图结构。 | 在多个数据集上 surpass SOTA，且可实现 **多粒度人解析**。 |
| **12** | *ResLT: Residual Learning for Long‑tailed Recognition* | 通过 **残差分支融合**
