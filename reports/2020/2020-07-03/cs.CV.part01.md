# 2020-07-03 · cs.CV · Part 1/1

> 论文数：44 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2020‑07‑03 计算机视觉（cs.CV）每日研究动态报告**  
**共 44 篇论文**  

---  

## Ⅰ. 本日热点方向概览  

| 序号 | 主题 | 涉及论文 (序号) |
|------|------|----------------|
| 1 | **医学影像‑对称性建模** | 1 |
| 2 | **时序一致的面部/视频编辑** | 2 |
| 3 | **全景/3D 感知与深度扩展** | 3、10、24、39、40 |
| 4 | **知识蒸馏‑交互/对比学习** | 4、12、42 |
| 5 | **轻量化连续学习 / 网络剪枝 / 架构搜索** | 5、6、16 |
| 6 | **少样本/弱监督分割、计数、定位** | 7、13、15、17、19、35、38、41 |
| 7 | **跨模态/跨域检索与自适应** | 9、11、14、18、20、31、34、36 |
| 8 **多任务/多模态学习与视觉问答** | 8、30、31、44 |
| 9 | **目标跟踪、MOTS 与检测** | 14、15、36、37 |
|10 | **生成式/解释性模型（StyleGAN、FCDD、非盲去模糊）** | 27、28、29 |
|11 | **噪声去除、图像去除遮挡、视频预测** | 18、24、25 |
|12 | **不确定性评估 & 可靠性** | 32 |
|13 | **大规模数据不平衡 & 元学习** | 20、22 |
|14 | **系统性综述 & 传统几何优化** | 33、40 |

下面对每个热点方向进行**深入展开**，先概括共性技术趋势，再逐篇阐述核心贡献、方法细节、实验设置和创新亮点。

---

## Ⅱ. 详细方向与代表性工作  

### 1️⃣ 医学影像‑对称性建模  

**主题共性**：在放射学诊断中，**左右对称解剖结构**被视为“正常”。本方向尝试在计算机辅助诊断（CAD）中显式建模**语义对称/不对称**，以提升对细微骨折等异常的检测灵敏度。  

| 论文 | 核心贡献 | 方法亮点 | 数据与实验 |
|------|----------|----------|-------------|
| **[1] Anatomy‑Aware Siamese Network** | 首次在 **前盆骨骨折（anterior pelvic fracture）** 检测任务中，引入**对称性分析**与**语义不对称**的联合学习。 | - Siamese 网络 + **Spatial Transformer Layer** 将左右影像对齐至统一坐标系。<br>- **Contrastive Feature Learning** 强化能区分“病理不对称”(骨折) 与 “姿态不对称”(正常) 的特征。 | 使用 **2,359 例唯一患者的全身正位X光（PXRs）**，是目前公开数据集中规模最大的骨折检测数据集。AUC = **0.9771**，显著领先所有已有方法。|

**趋势解读**：  
- 将医学经验（对称性）形式化为 **空间变换 + 对比学习**，是提升细粒度异常检测的有效路径。  
- 大规模真实临床数据的出现，为更充分的评估提供了可能，未来可能向**多模态（CT+X光）**扩展。

### 2️⃣ 时序一致的面部/视频编辑  

| 论文 | 核心贡献 | 方法亮点 | 实验结果 |
|------|----------|----------|-----------|
| **[2] Task‑agnostic Temporally Consistent Facial Video Editing** | **任务无关**、**时序一致**的面部视频编辑框架。 | - 基于 **3D 重建模型** 统一处理多种编辑任务（表情、光照、姿态等）。<br>- **动态训练样本选择机制** + **3D Temporal Loss** 同时利用图像库与视频库，强制相邻帧特征平滑。 | 与最先进的面部图像编辑方法比较，在 **视觉真实感** 与 **时间平滑度** 两项指标上均取得显著提升，主观评价中几乎无闪烁。|

**趋势解读**：从“帧独立”到“跨帧一致”的转变是视频编辑的关键升级；**3D 结构约束** 与 **任务统一的解耦设计** 为后续多任务视频操作提供了模块化思路。

### 3️⃣ 全景/3D 感知与深度扩展  

本方向聚焦 **360° 全景相机** 与 **机器人 3D 感知**，解决 **深度传感器成本高**、**视野局限** 的问题。

| 论文 | 关键技术 | 贡献要点 |
|------|----------|----------|
| **[3] ODE‑CNN: Omnidirectional Depth Extension Networks** | - **Spherical Feature Transform Layer (SFTL)** 将球面坐标映射到投影坐标，降低特征学习难度。<br>- **Deformable Convolutional Spatial Propagation Network (D‑CSPN)** 自动寻找上下文，提升深度边缘对齐。 | 在 **360D** 数据集上误差降低 **33%**，显著优于现有方法。|
| **[10] Three‑dimensional Human Tracking of a Mobile Robot by Fusion of Tracking Results of Two Cameras** | 融合两路 **OpenPose** 检测结果，算出目标的 **3D 位姿**。提出新型 **双目视觉框架**，规避传统立体匹配的误匹配与高计算代价。 | 实验表明在移动机器人跟踪任务中，定位误差明显下降，实时性满足实际机器人需求。|
| **[24] Deep Fence Estimation using Stereo Guidance and Adversarial Learning** | 利用 **Stereo 对** 生成 **Fence Guidance Mask (FM)**，给深度学习模型提供确定性的网格信息；引入 **Directional Connectivity Loss (DCL)** + **Adversarial Loss** 强化细线检测。 | 在真实场景中对细线栅栏的分割精度显著高于现有方法，尤其在稀疏、细长结构上表现突出。|
| **[39] Graph2Kernel Grid‑LSTM: A Multi‑Cued Model for Pedestrian Trajectory Prediction** | 将 **Grid‑LSTM** 用作 **自适应邻域编码器**，学习每个行人潜在的“未来邻域”。 | 在多个公共监控数据集上超过目前最先进的社交力模型，展示了 **跨场景通用性**。|
| **[40] Multigrid for Bundle Adjustment** | 为大规模 **Bundle Adjustment** 提出 **Unsmoothed Aggregation Multigrid Preconditioner**，精准捕捉全局模式。 | 在上千张图像的 SfM 场景中，求解速度提升 **13×**，突破传统线性求解器的超线性增长瓶颈。|

**整体趋势**：  
- **球面/全景几何** 与 **深度/姿态推断** 的耦合日益紧密，**坐标系转换层（SFTL）** 成为桥接投影与全景的关键模块。  
- **双目/多相机融合** 正在取代单目立体匹配，强调 **几何先验 + 学习后处理** 的混合范式。  
- **自适应邻域学习**（Grid‑LSTM）与 **多尺度多模态** 的结合，为复杂动态场景（行人、机器人）提供更鲁棒的预测。

### 4️⃣ 知识蒸馏‑交互/对比学习  

| 论文 | 方法 | 创新点 |
|------|------|--------|
| **[4] Interactive Knowledge Distillation (IAKD)** | 在教师‑学生蒸馏过程中 **随机交换** 学生层块为对应教师块（**swap‑in**），实现 **交互式教学**。 | 直接把教师的 **特征变换能力** 注入学生网络，显著提升在 ImageNet 等分类基准上的准确率。|
| **[12] Multiple Expert Brainstorming Net (MEB‑Net)** | 多专家模型（不同结构）在 **源域** 预训练后，利用 **mutual learning**（头脑风暴）进行 **无监督域适应**。加入 **专家权威正则化** 以平衡异构特征。 | 在 **Market‑1501 / DukeMTMC‑reID** 上刷新 SOTA，验证了 **集成‑互学习** 在无标签目标域的有效性。|
| **[42] Improving Weakly Supervised Visual Grounding by Contrastive Knowledge Distillation** | 利用 **通用目标检测器** 产生软匹配分数，进行 **对比蒸馏** 学习 **region‑phrase** 评分函数；再构建 **image‑sentence** 评分函数。 | 在不需要检测器的测试阶段即可达到 SOTA，显著降低推理成本。|

**趋势解读**：传统的 **教师→学生单向压缩** 正在向 **双向交互**、**多模型互学习**、**对比蒸馏** 迁移，重点在于 **利用教师的局部特征块或多专家的互补信息** 来提升学生/目标域模型的表现。

### 5️⃣ 轻量化连续学习、网络剪枝与架构搜索  

| 论文 | 任务定位 | 关键技术 |
|------|-----------|----------|
| **[5] RSAC: Regularized Subspace Approximation Classifier** | **连续学习**（online incremental） | - **特征降维 + 正则化分类器**，极低内存/计算需求。<br>- 与 Replay、EWC 等方法相比，训练时间大幅缩减。 |
| **[6] Learning to Prune via Dynamic Channel Propagation** | **训练期间同步剪枝** | - **动态通道选择** 根据 **channel utility**（随反向传播实时更新）进行前向传播。<br>- 训练结束后直接保留高效通道，兼顾 **稀疏性** 与 **性能**。 |
| **[16] Surrogate‑assisted Particle Swarm Optimisation for Evolving Variable‑length Transferable Blocks** | **神经架构搜索（NAS）** | - **Surrogate模型 + 代理数据集** 大幅降低对每个候选网络的训练成本。<br>- 只用 **3 GPU‑days** 在 CIFAR‑10 上得到 3.49% 错误率；学习到的块可 **直接迁移** 到 CIFAR‑100、SVHN。 |

**趋势解读**：  
- **端到端的轻量化学习**（RSAC、Dynamic Channel Propagation）愈发强调 **训练即剪枝/增量**，满足 **边缘/实时** 场景。  
- **代理‑加速 NAS** 的思路展示了 **搜索空间压缩 + 低成本评估** 的可行性，推动了 **可转移** 网络块的出现。

### 6️⃣ 少样本 / 弱监督分割、计数与定位  

此方向包含 **few‑shot segmentation、弱监督视频异常检测、弱标注语义分割、计数监督定位** 等子任务，核心目标是 **最大化利用极少/弱标注信息**。

| 论文 | 任务 | 方法核心 | 亮点 |
|------|------|----------|------|
| **[7] PAIA** | Few‑shot 语义分割 + **图像级标注** | - 通过 **图像级标签** 生成更丰富的 **类原型**（prototype）<br>- 引入 **Distilled Soft Masked Average Pooling** 处理伪掩码不确定性 | 在 PASCAL‑5i 等数据集上超过纯像素标注的 few‑shot 基线。|
| **[13] Multiple‑Instance Video Anomaly Detection** | 弱监督异常检测 | - **多实例学习** 将视频视为 bag，片段为 instance<br>- **深度时序编码‑解码网络** 捕获片段之间的时间关系<br>- 新的 **平滑 loss** 加速收敛 | 在 UCSD、ShanghaiTech 等基准上达到或超越 SOTA。 |
| **[15] Segment as Points (PointTrack)** | MOTS（多目标跟踪+分割） | - 将图像特征 **转化为 2D 点云**，在点上学习实例嵌入<br>- 多模态点特征（颜色、坐标等）增强区分度 | 5.4% MOTSA 提升，速度 **22 FPS**（实时），并推出更密集的 **APOLLO MOTS** 数据集。 |
| **[17] Asymmetric Tri‑way Faster‑RCNN (ATF)** | 域自适应目标检测 | - **主干网络** + **独立 ancillary net**（仅受源标签监督）<br>- 通过 **三路结构** 防止源域“坍塌”。 | 在 Cityscapes→Foggy‑Cityscapes、Sim10k→Cityscapes 等跨域检测上刷新 SOTA。 |
| **[19] Weakly Supervised Temporal Action Localization** | 视频动作定位（segment‑level监督） | - **Partial Segment Loss** + **Propagation Loss**（基于相似度矩阵的正则）<br>- 使用 **Sphere Loss** 获得判别特征 | 与仅 video‑level 监督相比提升明显，同时标注成本几乎不增。 |
| **[35] LOOC** | 仅计数监督的 **重叠目标定位** | - **交替训练**：先生成伪点级标签，再用 **全监督定位** 强化标签质量<br>- 在计数数据集上实现 **定位+计数双胜** | 计数准确率超越仅计数方法，定位表现成为新基准。 |
| **[38] Few‑Shot Sequential Object Counting** | Few‑shot 多类计数 | - **类无关注意力** 逐个对象序列化关注<br>- **改进的原型网络** + **分离类‑无关/类‑依赖损失** | 在 FSOD、COCO 上展示跨类、跨分布的鲁棒性；同时公开 **新弱监督计数数据集**。 |
| **[41] Mining Cross‑Image Semantics for Weakly Supervised Semantic Segmentation** | 仅图像级标签的语义分割 | - 双 **co‑attention**（共同‑对比）捕获跨图像共同语义与差异<br>- 兼容 **精准图像级、单标签、噪声网页数据** 三种设置 | 在 WSSS 竞赛中夺冠，且在三类设置均刷新 SOTA。 |

**整体趋势**：  
- **跨图像/跨实例的关系建模**（co‑attention、相似度图、时序编码）成为提升弱标注效果的关键。  
- **伪标签/自监督循环**
