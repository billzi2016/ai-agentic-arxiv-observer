# 2021-09-04 · cs.CV · Part 1/1

> 论文数：24 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑09‑04 cs.CV 论文动态报告**  

**一、整体概览**  
当日共收录 24 篇计算机视觉（Computer Vision）方向的预印本，研究主题覆盖 **图像篡改检测与防伪、弱监督视觉学习、视频与多模态内容理解、特殊传感器与小目标检测、可解释与可编辑渲染、跨域与鲁棒性提升、以及大模型微调与持续学习** 等多个热点。多数工作在已有框架上加入了 **任务‑特定的结构改进、数据增强、跨模态交互或自监督校准**，并在公开基准上实现了 **显著的性能提升**（相对提升 5%~30% 不等），同时强调 **实际部署的效率（实时性、轻量化）**。

下面按照研究方向进行归类，先给出该方向的总体趋势概述，再逐篇阐述核心贡献、技术细节、实验设置与取得的关键结果。

---

## 二、热点方向与代表性工作

### 1️⃣ 图像篡改与异常检测（防伪、DeepFake、异常去除）  
**趋势**：从仅关注单帧的伪造特征向 **时空不一致**、**全局局部协同** 的多模态检测演进；同时出现 **轻量化前置处理**（如雨滴去除）以保障后端视觉任务的鲁棒性。  

| 编号 | 代表性工作 | 核心贡献 |
|------|-----------|----------|
| **[1]** | *Seam Carving Detection and Localization using Two‑Stage Deep Neural Networks* | 提出两阶段检测框架：① 用小块分类器捕获被 **seam‑carved** 的局部痕迹；② 基于第一阶段的热图再训练全图判别网络，实现 **局部定位 + 全图辨别**。实验表明在检测隐蔽的内容裁剪时保持高召回率。 |
| **[11]** | *Spatiotemporal Inconsistency Learning for DeepFake Video Detection* | 设计 **STIL Block**：包含 **Spatial Inconsistency Module (SIM)**、**Temporal Inconsistency Module (TIM)** 与 **Information Supplement Module (ISM)**。TIM 引入相邻帧的水平/垂直时间差分，捕获伪造视频的细粒度时序失真；模块可插入任意 2D CNN，实现 **跨模型的即插即用**。|
| **[14]** | *Fast Image‑Anomaly Mitigation for Autonomous Mobile Robots* | 提出 **轻量生成式修复网络**（浅层生成器 + 聚合层 + 高频增强器），在 **40×** 推理加速的同时，利用 **合成雨滴** 实现对真实雨、雾等相机异常的实时去噪，显著提升机器人定位与分割鲁棒性。|
| **[20]** | *Utilizing Adversarial Targeted Attacks to Boost Adversarial Robustness* | 将 **Predictive Normalized Maximum Likelihood** 与 **有目标攻击** 结合：针对假设标签生成定向攻击，然后通过比较假设概率进行预测，实现对 **ResNet‑50、WideResNet‑28、2‑layer ConvNet** 在 **ImageNet / CIFAR‑10 / MNIST** 上的对抗鲁棒提升（最高 +5.7%）。|

**关键亮点**：  
- **空间‑时间协同建模**（[11]）提升对细微篡改的感知能力。  
- **两阶段局部‑全局检测**（[1]）兼顾定位精度和整体判定。  
- **实时前置异常修复**（[14]）在计算受限平台上实现图像质量恢复，为下游任务提供干净输入。  
- **利用对抗攻击本身进行防御**（[20]）提供一种新颖的“攻击即防御”思路。

---

### 2️⃣ 弱监督与自监督视觉学习（显著目标、视觉问答、情感分析）  
**趋势**：通过 **伪标签自校准**、**多模态辅助**、**心理学启发的结构** 等方式，降低对像素级标注的依赖，同时提升模型的 **泛化** 与 **跨任务迁移** 能力。  

| 编号 | 代表性工作 | 核心贡献 |
|------|-----------|----------|
| **[2]** | *To be Critical: Self‑Calibrated Weakly Supervised Learning for Salient Object Detection* | 引入 **自校准训练策略**：在伪标签与网络预测之间构建 **相互校准循环**，防止错误伪标签的累积传播；并展示仅使用 **1.8%** ImageNet（含精确图像‑标签对应）的子集即可训练出 **94.7%** 的全监督性能。|
| **[19]** | *Weakly Supervised Relative Spatial Reasoning for Visual Question Answering* | 将 **相对空间推理**（对象中心、相对位置）作为弱监督目标，引入 **深度估计器生成的伪深度**；两项代理任务（object‑centroid、relative‑position）显著提升 **GQA** 基准的准确率（全监督、few‑shot、OOD 场景均受益）。|
| **[6]** | *Stimuli‑Aware Visual Emotion Analysis* | 受 **S‑O‑R**（Stimuli‑Organism‑Response）心理模型启发，首次在 VEA 中加入 **刺激选择**（颜色、物体、表情）并采用 **Global‑Net / Semantic‑Net / Expression‑Net** 三支流并行提取；配合 **层级交叉熵 loss** 区分难易样本，持续在四大情感数据集上刷新 SOTA。|

**关键亮点**：  
- **自校准闭环**（[2]）解决弱监督中伪标签噪声的根本问题，实现几乎全监督水平的表现。  
- **空间推理弱监督**（[19]）通过外部深度估计引入显式几何信息，提升 VQA 对空间概念的理解。  
- **心理学驱动的多支路特征提取**（[6]）使情感分析更具解释性，首次在情感任务中使用 **刺激层级分离**。

---

### 3️⃣ 视频内容理解与个性化（高亮检测、运动预测、多模态广告结构）  
**趋势**：**个性化偏好建模** 与 **图结构预测** 成为核心手段，结合 **对比学习** 与 **多模态交互**，大幅提升在长视频或广告等复杂场景下的定位与预测精度。  

| 编号 | 代表性工作 | 核心贡献 |
|------|-----------|----------|
| **[3]** | *PR‑Net: Preference Reasoning for Personalized Video Highlight Detection* | 通过 **查询帧‑历史高亮相似度加权** 生成 **用户‑特定偏好向量**，再融合 **可学习的通用偏好** 形成 **全面偏好**；引入 **双向对比损失** 缓解标注不完整带来的模糊性，实现 **12%** 的平均精度提升。|
| **[8]** | *GOHOME: Graph‑Oriented Heatmap Output for future Motion Estimation* | 将 **高精度地图 (HD‑Map) 的图结构** 与 **稀疏投影** 融合，输出 **2D 热图** 表示未来位置概率；跳过卷积在全图上的高成本计算，仅聚焦 **潜在车道**；在 **Argoverse**、**nuScenes**、**Interaction** 三大基准上夺冠或逼近 SOTA，并实现 **显著的速度/内存优势**。|
| **[24]** | *Multi‑modal Representation Learning for Video Advertisement Content Structuring* | 设计 **视频‑音频‑文本交互的多模态编码器**，并在 **Boundary‑Matching Network** 基础上加入 **场景引导对齐 + 重排序**，实现广告视频段落的多维度标注；在 **ACM Multimedia 2021 Grand Challenge** 中获得 **Rank 1**。|

**关键亮点**：  
- **偏好推理框架**（[3]）在帧级别显式建模用户多兴趣，克服传统整体历史向量的单调性。  
- **图结构热图预测**（[8]）以 **离散车道图** 替代密集图像，兼顾 **多模态不确定性** 与 **实时性**。  
- **多模态广告结构**（[24]）首次将 **字幕、语音** 与 **视觉内容** 融合，提升广告视频的自动分段与标签质量。

---

### 4️⃣ 小目标检测与特殊传感器（UAV、事件相机、移动目标）  
**趋势**：利用 **模拟数据生成 + 迁移学习**、**双流特征融合**、**传统聚类** 等手段，弥补真实数据稀缺问题，提高 **小尺度物体** 与 **稀疏事件流** 的检测鲁棒性。  

| 编号 | 代表性工作 | 核心贡献 |
|------|-----------|----------|
| **[4]** | *A Comprehensive Approach for UAV Small Object Detection with Simulation‑based Transfer Learning and Adaptive Fusion* | 使用 **AirSim** 大规模仿真生成逼真 UAV 数据，预训练 **YOLOv5** 再微调真实数据；提出 **自适应融合** 机制提升小目标检测，整体提升 **7.1%**（相较原 YOLOv5）。|
| **[5]** | *Dual Transfer Learning for Event‑based End‑task Prediction via Pluggable Event to Image Translation* | 构建 **双流框架**：① 事件‑任务分支 (EEL) 进行语义分割/深度估计；② 事件‑图像翻译分支 (EIT) 生成伪图像；③ **Transfer Learning (TL) 模块** 同时利用 **特征层亲和** 与 **像素层知识** 进行跨流传递，实现 **无额外推理成本** 的显著性能提升。|
| **[13]** | *Moving Object Detection for Event‑based Vision using k‑means Clustering* | 将 **k‑means 聚类** 应用于稀疏事件流，直接从事件的空间‑时间分布中分离出运动对象，探索传统聚类在 **噪声敏感、低分辨率** 事件相机上的可行性。|

**关键亮点**：  
- **仿真‑迁移 + 自适应融合**（[4]）验证了 **模拟数据** 在真实小目标检测中的价值，提升约 **2.7%+5.4%**（累计 7.1%）。  
- **双流特征迁移**（[5]）实现 **事件数据** 与 **像素级语义** 的互补，进而提升 **语义分割** 与 **深度估计** 的准确度。  
- **聚类式移动检测**（[13]）提供了一个 **轻量、无监督** 的基线，为后续事件相机的运动分析奠定方向。

---

### 5️⃣ 可编辑渲染与三维视觉（NeRF、对象分割、光谱）  
**趋势**：从 **全场景隐式表示** 向 **对象层次化、可编辑** 的方向转变；同时注重 **遮挡处理** 与 **稀疏/噪声数据** 的鲁棒训练。  

| 编号 | 代表性工作 | 核心贡献 |
|------|-----------|----------|
| **[10]** | *Learning Object‑Compositional Neural Radiance Field for Editable Scene Rendering* | 提出 **双通路结构**：场景分支捕获全局几何/外观，对象分支根据 **learnable activation code** 编码每个独立物体；采用 **场景引导训练** 解决遮挡区域的 3D 歧义，实现 **对象级编辑**（移动、增删）且在新场景下保持 **竞争性的 Novel‑View 合成** 质量。|
| **[7]** | *RiWNet: A moving object instance segmentation Network being Robust in adverse Weather conditions* | 引入 **RiWFPN**（Progressive Top‑Down Interaction + Attention Refinement）替代传统 FPN，提升在雨、雾、低光等恶劣天气下的 **实例分割鲁棒性**；在 **VKTTI‑moving** 数据集上验证效果，并将 **SOLOv2** 扩展为时域版本捕获运动信息。|
| **[16]** | *Sparse Spatial Attention Network for Semantic Segmentation* | 设计 **Sparse Non‑Local (SNL) Block**：对每个查询仅采样子集的 Key/Value，构造 **稀疏亲和矩阵**，在 **Cityscapes、PASCAL Context、ADE20K** 上实现 **SOTA** 精度的同时大幅降低计算量。|

**关键亮点**：  
- **对象‑可组合 NeRF**（[10]）实现了 **场景‑对象** 两层级的隐式表示，为后续 **交互式 AR/VR** 提供基础。  
- **结构性天气鲁棒 FPN**（[7]）展示了 **网络结构改进** 能在无需额外传感器的情况下提升恶劣环境下的分割性能。  
- **稀疏注意力**（[16]）通过 **子采样** 保留长程依赖的表达力，同时显著降低显存与 FLOPs，贴合 **高分辨率语义分割** 的实际需求。

---

### 6️⃣ 大模型微调、跨域与持续学习  
**趋势**：在 **Zero‑Shot 大模型**（CLIP、ALIGN）上进行 **权重融合**、**硬件感知 NAS** 与 **生成式表征** 的持续学习，以兼顾 **准确性、鲁棒性、推理效率**。  

| 编号 | 代表性工作 | 核心贡献 |
|------|-----------|----------|
| **[15]** | *Robust fine‑tuning of zero‑shot models* | 提出 **WiSE‑FT**：在微调阶段将 **零样本模型权重** 与 **微调后模型权重** 线性融合；在 **ImageNet** 与多达 **11** 种分布漂移基准上实现 **4~6 pp** 的鲁棒提升，并且在目标分布上仍提升 **1.6 pp**。|
| **[18]** | *ISyNet: Convolutional Neural Networks design for AI accelerator* | 引入 **Matrix Efficiency Measure (MEM)** 评价搜索空间对 **NPU** 的硬件友好度；构建 **硬件感知搜索空间**、**延迟感知尺度**，产生 **ISyNet** 系列在 **ImageNet** 与下游检测/分割任务上兼具 **高准确率 + 低延迟** 的模型。|
| **[21]** | *On the Out‑of‑distribution Generalization of Probabilistic Image Modelling* | 通过理论分析发现 **局部特征** 主导概率模型的 OOD 泛化，提出 **Local Autoregressive (LAR) 模型** 仅建模局部统计；在 **OOD 检测** 与 **无损压缩** 上分别实现 **SOTA**，并推出 **NeLLoC**（Neural Local Lossless Compressor）实现更高压缩率与更小模型体积。|
| **[9]** | *On robustness of generative representations against catastrophic forgetting* | 系统对比 **判别模型** 与 **生成模型** 在持续学习中的表征鲁棒性，实验表明 **生成式表征** 更不易忘记旧任务，为 **生成模型** 在 **Continual Learning** 中提供新方向（超越单纯 replay）。|

**关键亮点**：  
- **权重融合微调**（[15]）通过简单线性组合即兼顾 **目标任务适配** 与 **跨分布稳健性**，无需额外计算开销。  
- **硬件感知 NAS**（[18]）展示了 **搜索空间设计** 与 **硬件特性挂钩** 的重要性，为 AI 加速器上部署提供了 **端到端优化**。  
- **局部自回归模型**（[21]
