# 2022-04-12 · cs.CV · Part 1/1

> 论文数：50 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑04‑12 cs.CV 研究动态报告  

**总体概览**  
2022 年 4 月 12 日的 arXiv cs.CV 版面共收录 50 篇论文，研究热点集中在 **多模态融合 + Transformer**、**轻量级/移动端视觉 Transformer**、**持续学习与分布外 (OOD) 检测**、**开放集/开放世界检测与识别**、**知识蒸馏与模型压缩**、**图像生成与重建** 以及 **新数据集/基准**。下面按主题展开，先概述共性，再逐篇解析核心贡献、方法细节、任务场景及实验对象，最后给出值得关注的趋势与潜在研究方向。  

---  

## Ⅰ. 多模态融合与 Transformer 的新进展  

### 1. 方向共性  
- **融合视觉与非视觉（热、深度、雷达）信息**：利用不同模态间的物理属性差异提升感知能力。  
- **Transformer 作为跨模态特征交互的核心**：多数工作在注意力机制上进行改进（如多模态注意力、跨模态融合模块、跨模态层次结构）。  
- **数据集/基准新建**：为验证跨模态方法，作者们往往同步发布配套数据集（如 RGB‑Thermal、V2X、夜间图像）。  

### 2. 代表性论文  

| 编号 | 题目 | 方法亮点 | 任务/数据集 |
|------|------|----------|--------------|
| **[1]** | *Glass Segmentation with RGB‑Thermal Image Pairs* | 新的 **多模态注意力融合模块**，结合 **CNN + Transformer**，专为玻璃透明性差异设计；收集 **5551 对** RGB‑Thermal 配对图像。 | 玻璃分割（像素级） |
| **[2]** | *Are Multimodal Transformers Robust to Missing Modality?* | 系统性评估 **Transformer** 在缺失模态下的鲁棒性，提出 **自动搜索最优融合策略**；实验验证三大基准。 | 多模态分类/检索（缺失模态情形） |
| **[15]** | *Towards Reliable Image Outpainting: Learning Structure‑Aware Multimodal Fusion with Depth Guidance* | **Depth‑Guided Outpainting Network**：双模态（RGB + LiDAR 稀疏深度）跨模态特征融合，包含 **Multimodal Learning Module** 与 **Depth Guidance Fusion Module**；引入 **Cross‑modal Loss** 与 **Edge Loss**。 | 图像外推（场景补全）使用 KITTI、Waymo |
| **[20]** | *SwinNet: Swin Transformer drives edge‑aware RGB‑D and RGB‑T salient object detection* | **Swin Transformer** 作为双流特征提取器，结合 **空间对齐 + 通道再标定** 与 **边缘引导解码器**，实现跨模态显著目标检测。 | RGB‑D / RGB‑T 显著目标检测（多个公开数据集） |
| **[19]** | *DAIR‑V2X: A Large‑Scale Dataset for Vehicle‑Infrastructure Cooperative 3D Object Detection* | 首个真实场景 **VIC3D**（Vehicle‑Infrastructure Cooperative 3D 检测）数据集，包含 71 254 对 LiDAR & Camera 帧；提出 **Time Compensation Late Fusion (TCLF)** 基准。 | 车辆‑基础设施协同 3D 检测 |
| **[41]** | *VisCUIT: Visual Auditor for Bias in CNN Image Classifier* | 交互式可视化系统，帮助用户定位 CNN 分类器偏差；通过 **子群体可视化** 与 **神经元概念解释** 揭示误分类根源。 | CNN 分类偏差审计（通用） |
| **[13]** | *NightLab: A Dual‑level Architecture with Hardness Detection for Segmentation at Night* | 两层（全图 + 区域）模型，包含 **hardness detection** 与 **night‑aware loss**，在 **NightCity**、**BDD100K** 上实现 SOTA。 | 夜间语义分割 |
| **[10]** | *TopFormer: Token Pyramid Transformer for Mobile Semantic Segmentation* | **Token Pyramid** 结构将多尺度 token 融合进入 **ViT**，实现移动端 **语义分割**；ADE20K 上 mIoU 提升 5% 同时延迟下降。 | 移动端语义分割 |
| **[21]** | *Automatic detection of glaucoma via fundus imaging and artificial intelligence: A review* | 综述类工作，系统梳理 **AI‑驱动的青光眼检测** 两大路线：规则‑基与机器学习‑基。 | 医学图像（眼底）诊断 |
| **[22]** | *On the Equity of Nuclear Norm Maximization in Unsupervised Domain Adaptation* | 引入 **equity** 概念，提出 **Class Weighted Squares Maximization (CWSM)** 与 **Normalized Squares Maximization (NSM)**，实现更平衡的类别预测。 | 无监督域适应（图像分类） |
| **[24]** | *Towards Open‑Set Object Detection and Discovery* | 首次定义 **OSODD** 任务，双阶段 **未知‑对象检测 + 无监督聚类**，在 MS‑COCO 上验证。 | 开放集目标检测与新类发现 |
| **[31]** | *Back to the Roots: Reconstructing Large and Complex Cranial Defects using an Image‑based Statistical Shape Model* | 基于 **统计形状模型 (SSM)** 直接在分割掩码上建模，面对复杂颅骨缺损时比 CNN 更具鲁棒性。 | 医学重建（颅骨植入） |
| **[32]** | *GARF: Gaussian Activated Radiance Fields for High Fidelity Reconstruction and Pose Estimation* | **Gaussian 激活** 替代传统位置嵌入，无需 coarse‑to‑fine 结构，提升 NeRF 重建与姿态估计准确性。 | NeRF 重建 & 相机位姿估计 |
| **[33]** | *LifeLonger: A Benchmark for Continual Disease Classification* | 基于 **MedMNIST** 构建 **持续疾病分类** 基准，覆盖 **任务/类别/跨域增量** 三种设置。 | 医学图像持续学习 |
| **[34]** | *Multi‑View Hypercomplex Learning for Breast Cancer Screening* | 使用 **参数化超复数网络 (PHNN)** 捕获乳腺 X‑光四视图间的关联，提出 **PHResNet、PHYBOnet、PHYSEnet** 三种架构。 | 乳腺癌多视图分类 |
| **[35]** | *EVOPS Benchmark: Evaluation of Plane Segmentation from RGBD and LiDAR Data* | 提供 10 k RGB‑D 与 7 k LiDAR 帧的 **平面分割** 标注，配套评测工具。 | 平面分割（SLAM） |
| **[36]** | *Adaptive Cross‑Attention‑Driven Spatial‑Spectral Graph Convolutional Network for Hyperspectral Image Classification* | 将 **空间 GCN** 与 **光谱 GCN** 用 **跨模态注意力** 融合，支持自适应图结构学习。 | 高光谱图像分类 |
| **[37]** | *Probabilistic Compositional Embeddings for Multimodal Image Retrieval* | 将图像/文本嵌入建模为 **概率分布**，通过 **概率组合规则** 支持任意数量的多模态查询。 | 多模态图像检索 |
| **[38]** | *Bootstrap Motion Forecasting With Self‑Consistent Constraints* | 引入 **Dual Consistency Constraints** 与 **self‑ensembling teacher**，在 Argoverse 与 Waymo 上显著提升轨迹预测。 | 车辆运动预测 |
| **[40]** | *Exploring Event Camera‑based Odometry for Planetary Robots* | 提出 **EKLT‑VIO**：事件相机前端 + 滤波后端，实现对火星类高动态场景的鲁棒 VIO。 | 行星机器人定位 |
| **[42]** | *Label Distribution Learning for Generalizable Multi‑source Person Re‑identification* | 在线生成 **标签分布**，强化跨域类间关系，提升多源 Re‑ID 泛化。 | 跨域人物再识别 |
| **[43]** | *Few‑shot Forgery Detection via Guided Adversarial Interpolation* | 通过 **教师网络指导的对抗插值** 扩增少数伪造样本，构建 **few‑shot 伪造检测** 基准。 | 人脸伪造检测 |
| **[44]** | *Arch‑Graph: Acyclic Architecture Relation Predictor for Task‑Transferable Neural Architecture Search* | 将 NAS 建模为 **有向无环图预测**，利用 **任务嵌入** 与 **Maximal Weighted Acyclic Subgraph** 优化搜索。 | 多任务 NAS |
| **[45]** | *RL‑CoSeg: A Novel Image Co‑Segmentation Algorithm with Deep Reinforcement Learning* | 将 **A3C** 与 **Siamese 对齐** 结合，以 MDP 形式解决图像共分割，无需人工提示。 | 图像共分割 |
| **[46]** | *Localization Distillation for Object Detection* | 首次在检测蒸馏中引入 **定位蒸馏 (LD)** 与 **有价值定位区域**，证明 **logit 模仿** 可优于特征模仿。 | 目标检测蒸馏 |
| **[47]** | *Video Captioning: a comparative review of where we are and which could be the route* | 综合 105 篇 2016‑2021 年文献，归纳数据集、评价指标、主流方法与未来方向。 | 视频描述综述 |
| **[48]** | *ReCLIP: A Strong Zero‑Shot Baseline for Referring Expression Comprehension* | 将 **CLIP** 迁移到 **指代表达理解**，加入 **空间关系解析器**，实现零样本基准大幅提升。 | 指代表达理解（零样本） |
| **[49]** | *AGQA 2.0: An Updated Benchmark for Compositional Spatio‑Temporal Reasoning* | 对原 AGQA 进行更严格的答案平衡，提供更新版评测。 | 视频问答基准 |
| **[50]** | *Open‑World Instance Segmentation: Exploiting Pseudo Ground Truth From Learned Pairwise Affinity* | 引入 **Pairwise Affinity (PA)** 预测器生成伪标签，训练 **Generic Grouping Networks (GGNs)**，实现跨类别实例分割。 | 开放世界实例分割 |

### 3. 趋势解读  

1. **模态缺失鲁棒性**：论文 [2] 明确指出 *Transformer* 并非天生对缺失模态鲁棒；后续工作可能会围绕 **自适应模态自检** 与 **动态路由** 进行。  
2. **结构感知的跨模态融合**：在 **深度‑Guided Outpainting**、**NightLab**、**SwinNet** 中，融合不仅是特征拼接，而是 **空间结构（深度、hardness）** 引导的注意力或损失，预示跨模态感知将进一步向几何约束靠拢。  
3. **轻量级 Transformer 的多尺度 token 金字塔**：TopFormer、HiTPR 等通过 **层级 token** 或 **局部‑全局 transformer** 实现移动端实时，这将催生 **“Mobile‑ViT”** 系列的标准化设计。  
4. **数据集驱动的跨模态突破**：RGB‑Thermal、DAIR‑V2X、EVOPS、LifeLonger 等数据集的同步发布，为跨领域、跨模态评测提供统一基准，预计会引导 **多任务/多模态统一框架** 的出现。  

---  

## Ⅱ. 持续学习、无监督/自监督与 OOD 检测  

| 编号 | 题目 | 方法要点 | 评价数据 |
|------|------|----------|----------|
| **[3]** | *Out‑Of‑Distribution Detection In Unsupervised Continual Learning* | 将 **输出偏置校正** 与 **任务判别性增强** 结合，形成可直接嵌入 UCL 的 OOD 检测；在 **CIFAR‑100** 上验证。 | CIFAR‑100（UCL） |
| **[26]** | *Continual Predictive Learning from Videos* | **Predictive Experience Replay** + **非参数任务推断**，在 **RoboNet、KTH** 上实现视频预测的持续学习。 | RoboNet、KTH |
| **[33]** | *LifeLonger: A Benchmark for Continual Disease Classification* | 基于 **MedMNIST** 的三种增量学习设置（任务、类别、跨域），提供 **基准代码与划分**。 | MedMNIST |
| **[38]** | *Bootstrap Motion Forecasting With Self‑Consistent Constraints* | **Dual Consistency Constraints**（空间/时间）+ **自蒸馏**，提升 Argoverse、Waymo 轨迹预测。 | Argoverse、Waymo |

### 共同点与差异  
- **共同点**：均关注 **新任务出现时的知识保持** 与 **分布变化检测**，采用 **额外的约束或后处理**（如偏置校正、经验回放）来缓解灾难性遗忘。  
- **差异**：  
  - **[3]** 关注 **图像分类任务的 OOD 判别**，属于 **离线检测**；  
  - **[26]** 则是 **视频生成** 场景的 **持续预测**，利用 **经验回放**；  
  - **[33]** 提供 **标准化基准**，而不是新方法；  
  - **[38]** 通过 **自一致约束** 改进 **运动预测** 的鲁棒性。  

### 趋势预测  
- **统一框架**：未来可能出现兼顾 **预测、分类与检测** 的 **统一持续学习平台**，以共享记忆库（如经验回放）和 **自适应 OOD 检测器**。  
- **轻量 OOD 判别**：针对移动端/嵌入式场景，研发 **低计算开销的 OOD 探测**（如 [3] 的偏置校正）将更受关注。  

---  

## Ⅲ. 开放集 / 开放世界检测与识别  

| 编号 | 题目 | 关键创新 | 主要实验 |
|------|------|----------|----------|
| **[12]** | *Open‑set Text Recognition via Character‑Context Decoupling* | 将 **字符视觉特征** 与 **上下文（时间+语言）** 解耦，使用 **Detached Temporal Attention** 与 **Decoupled Context Anchor**。 | 多种开放/闭合文本数据集 |
| **[24]** | *Towards Open‑Set Object Detection and Discovery* | 提出 **OSODD**：先检测 “未知”，再 **无监督聚类** 发现新类别；在 **MS‑COCO**
