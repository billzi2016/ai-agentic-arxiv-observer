# 2024-01-21 · cs.CV · Part 1/1

> 论文数：27 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑01‑21 cs.CV 每日研究动态报告  

**总览**  
本日共收录 27 篇计算机视觉（Computer Vision）论文，涵盖 **多模态大模型在低层视觉**、**3D 与点云开放词汇理解**、**数据集/标注创新**、**模型鲁棒性与域适应**、**高效边缘部署**、**生成模型与高分辨率合成**、以及 **公平与可持续 AI** 等七大热点方向。以下按主题组织，每一主题先给出共性总结，再逐篇阐述核心贡献、技术要点、任务场景、实验验证以及可能的影响。

---

## 1️⃣ 多模态大模型在低层视觉任务的突破  

### 主题共性  
- 传统的大模型（如 CLIP、Stable Diffusion）多聚焦于高层语义任务，低层视觉（去噪、恢复、校准）仍缺乏系统化方法。  
- 论文普遍采用 **预训练的多模态大语言模型（MLLM）** 生成或提取“降解信息”，并将其转化为 **context embedding**，再注入到专用的恢复/校准网络中，实现 **可交互、可调节** 的低层视觉处理。  

### 代表工作  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|------|----------|----------|-----------|
| **[3] LLMRA** | *Multi‑modal Large Language Model based Restoration Assistant* | 首次将 **MLLM + Vision‑Language Model** 用于通用图像恢复，直接让模型“理解”图像的降解类型。 | - **Context Enhance Module (CEM)** 将文字描述的降解信息映射为上下文向量。<br>- **Degradation Context based Transformer (DC‑former)** 在特征层融合这些向量，实现 **可调节的恢复**。<br>- 支持 **对话式交互**：用户可在恢复过程中询问或修改降解描述。 | 在多个通用恢复基准（如 DID、RealSR）上超越同类方法，显示出更高的 PSNR/SSIM 并具备更好视觉主观质量。 |
| **[13] Missing Modality Token (MMT)** | *Exploring Missing Modality in Multimodal Egocentric Datasets* | 研究 **模态缺失** 对 egocentric 行为识别的影响，并提出 **MMT** 作为占位符，显著降低性能跌幅。 | - 在 Transformer 架构中加入 **Missing Modality Token** 用于指示缺失的感官通道。<br>- 通过 **模态自适应注意力** 动态调节其余模态对输出的贡献。 | 在 **Ego4D、Epic‑Kitchens、Epic‑Sounds** 三大数据集上，缺失一半模态时准确率从 ~30% 下降到 ~10%，接近完整模态的性能。 |
| **[17] Cross‑Modality Self‑Supervised BEV Motion** | *Self‑Supervised Bird’s Eye View Motion Prediction with Cross‑Modality Signals* | 第一次在 **自监督 BEV 运动流** 学习中引入跨模态约束，提升运动预测的真实感与一致性。 | - 设计 **Masked Chamfer Distance**、**Piecewise Rigidity**、**Temporal Consistency** 三大监督信号，分别捕获几何、刚性与时序属性。<br>- 利用 **LiDAR 与 RGB** 跨模态特征共同约束学习过程。 | 在 **nuScenes** 与 **KITTI‑BEV** 基准上，平均端点误差（ADE）比前沿自监督方法降低约 12%。 |

### 发展趋势  
1. **LLM‑驱动的视觉降解描述** 将成为图像恢复、超分辨率、去噪等任务的通用接口。  
2. **模态缺失处理** 通过 token‑level 设计实现模型鲁棒性，预示在边缘计算或隐私受限场景（仅能采集部分传感器）中的广阔应用。  
3. **跨模态自监督信号**（几何、刚性、时间）正逐步取代单一光流或深度监督，推动更真实的场景预测。

---

## 2️⃣ 3D 与点云的开放词汇、细粒度特征学习  

### 主题共性  
- 传统 3D 语义分割受限于固定类别标签，**开放词汇 (Open‑Vocabulary)** 成为突破口。  
- 关键在于 **跨模态对齐**（点云 ↔ 图像 ↔ 语言）以及 **层次化特征抽取**，实现 **细粒度语义** 与 **实例分割** 的共同提升。  

### 代表工作  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|------|----------|----------|-----------|
| **[2] UniM‑OV3D** | *Uni‑Modality Open‑Vocabulary 3D Scene Understanding with Fine‑Grained Feature Representation* | 首个 **统一多模态** 框架，支持 **点云、图像、深度、语言** 四路对齐，实现开放词汇的 **语义 & 实例分割**。 | - **层次点云特征提取模块**：从全局到局部逐层学习细粒度特征。<br>- **层次 3D Caption Pair**：利用多视角几何约束，将自然语言句子对应到 3D 场景的不同子结构。 | 在 **ScanNet、ScanNet200、S3IDS、nuScenes** 上均刷新 SOTA，mIoU 提升 3–5%。 |
| **[21] MVN‑AFM** | *Multi‑View Neural 3D Reconstruction of Micro‑/Nanostructures with Atomic Force Microscopy* | 将 **神经隐式表面** 引入 AFM 多视角重建，首次在 **纳米尺度** 实现 **无额外硬件** 的高精度 3D 重构。 | - **迭代多视图对齐 + artifact 消除**：同步校正扫描误差与探针卷积。<br>- 基于 **神经隐式体素** （NeRF‑style）表达微观形状。 | 对 **两光子印刷微结构**、**PMMA 纳米球**、**ZIF‑67 纳米晶体** 均实现 > 95% 几何保真度，显著优于传统 AFM 处理。 |

### 发展趋势  
- **跨模态语言桥接** 正从 2D 延伸至 3D，未来有望支持 **自然语言查询**（“找出所有红色座椅”）直接在点云中检索。  
- **神经隐式表面** 与 **多视角对齐** 的组合，为 **微纳米尺度** 与 **医学内镜** 等高精度 3D 重建提供了新方向。

---

## 3️⃣ 数据集、标注与真实场景的多样化  

### 主题共性  
- 现有数据集多聚焦欧美、城市道路等场景，**地域、气候、行业多样性** 仍不足。  
- 多篇论文通过 **新数据集** 或 **标注管线**，揭示特定行业/地区的独特视觉挑战。  

### 代表工作  

| 编号 | 题目 | 数据集/标注亮点 | 任务 | 实验结果 |
|------|------|----------------|------|----------|
| **[1] ANNA** | *A Deep Learning Based Dataset in Heterogeneous Traffic for Autonomous Vehicles* | **Bangladesh Traffic** 场景，包含未在 KITTI/COCO 中出现的本土车辆类型。 | 目标检测、语义分割 | 在 **IOU** 指标上，使用 ANNA 训练的模型在本地交通场景中比 KITTI/COCO 模型提升约 7%。 |
| **[19] CaBuAr** | *California Burned Areas dataset for delineation* | **Sentinel‑2 L2A** 前后火灾影像，配套 **光谱指数、SegFormer、U‑Net** 基准。 | 二值分割（烧毁区域检测） | 在 **IoU** 达到 0.78（U‑Net），显著高于基于光谱指数的 0.62。 |
| **[26] State of CV in Africa** | *The State of Computer Vision Research in Africa* | 通过 **LLM** 自动解析 63k 篇非洲 CV 论文，构建 **100+ 数据集目录** 与合作网络图。 | 研究现状审计、资源盘点 | 揭示仅 **0.06%** 的顶会论文来自非洲，提供 **资源与合作建议**。 |
| **[24] TetraLoss** | *Improving the Robustness of Face Recognition against Morphing Attacks* | 采用 **真实 morph** 数据库，兼顾 **单图无参考** 与 **差分检测**。 | 面部识别安全性提升 | 在 **MorphAttack** 基准上识别错误率下降约 35%，同时保持 > 99% 的验证准确率。 |

### 发展趋势  
- **本地化数据集**（如 ANNA、CaBuAr）正填补传统大数据集的“盲区”，推动 **地区特化** 的自动驾驶、灾害监测等应用。  
- **元研究（Meta‑research）** 如 26 号论文，为提升 **全球科研公平性**、促进跨地域协作提供依据。

---

## 4️⃣ 模型鲁棒性、域适应与长尾分布  

### 主题共性  
- 真实部署常面临 **分布漂移**（训练/测试数据来源不同）与 **类别不平衡（长尾）** 两大挑战。  
- 论文分别从 **对抗性增强、图结构聚类、Mixup、几何先验** 四个角度提出解决方案。  

### 代表工作  

| 编号 | 题目 | 核心思路 | 关键技术 | 主要实验 |
|------|------|----------|----------|----------|
| **[4] Adversarial Augmentation** | *Adversarial Augmentation Training Makes Action Recognition Models More Robust to Realistic Video Distribution Shifts* | 通过 **梯度上升** 生成 “hard” 视频增强，配合 **Curriculum Scheduling**。 | - 对抗增强 + 逐步强度提升<br>- 两种跨数据集评估方案（HMDB‑UCF → Kinetics、Class Prototype） | 在 **TSM、Video Swin Transformer、Uniformer** 上相对提升 4–7% 的 Top‑1 准确率。 |
| **[10] Geometric Prior Guided** | *Geometric Prior Guided Feature Representation Learning for Long‑Tailed Classification* | 用 **head 类几何分布** 引导 **tail 类特征不确定性** 扩充。 | - 定义几何相似度指标<br>- 四大几何现象驱动 **特征扰动**<br>- 三阶段训练流程 | 在 **CIFAR‑100‑LT、ImageNet‑LT、iNaturalist2018** 上 Top‑1 增益 2–5%，显著缩小 head‑tail 性能差距。 |
| **[11] G‑ABC** | *Adaptive Betweenness Clustering for Semi‑Supervised Domain Adaptation* | 构建 **异构图** 融合源/目标有标签与无标签样本，使用 **Betweenness Clustering** 进行跨域语义传播。 | - **Confidence‑Uncertainty Node Removal**<br>- **Prediction Dissimilarity Edge Pruning**<br>- **跨/内域 Betweenness Clustering** | 在 **DomainNet、Office‑Home、Office‑31** 上分别提升 2.3%、3.1%、1.8% 的平均准确率。 |
| **[12] IDMNE** | *Inter‑Domain Mixup for Semi‑Supervised Domain Adaptation* | **跨域 Mixup**（样本层 + 流形层）生成兼容新样本，搭配 **Neighborhood Expansion** 利用高置信伪标签。 | - **交叉域特征混合**<br>- **伪标签扩展** 增强目标域标签多样性 | 同样在 **DomainNet、Office‑Home、Office‑31** 超过前沿方法 1–3% 的准确率提升。 |

### 发展趋势  
- **对抗增广** 与 **图结构聚类** 正向 “无标签目标域” 方向靠拢，未来有望形成 **统一的分布漂移评估框架**。  
- **几何先验** 为 **长尾学习** 提供了新型 **外部知识**（head 类分布），可能与 **自监督特征** 进一步结合。

---

## 5️⃣ 高效边缘部署与实时感知  

### 主题共性  
- 边缘设备（Jetson、移动端）对 **计算、功耗、延迟** 有严苛限制，传统大型网络难直接迁移。  
- 论文通过 **轻量化卷积、模型量化、并行预/后处理** 等手段，实现 **实时** 且 **精度可接受** 的感知系统。  

### 代表工作  

| 编号 | 题目 | 轻量化策略 | 性能指标 |
|------|------|------------|----------|
|
