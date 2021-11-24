# 2021-11-23 · cs.CV · Part 1/1

> 论文数：54 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑11‑23 计算机视觉（cs.CV）研究动态报告  
**数据来源**：本日 arXiv cs.CV 类别共 54 篇论文（标题 + 摘要）  

---

## Ⅰ. 热点方向概览  

| 方向 | 主流议题 | 代表性工作（摘要关键词） |
|------|----------|------------------------|
| **高效视频与时序建模** | Transformer 计算成本、时空特征选择、概念感受野自适应、长程预测 | STTS（空间‑时间 token 选择），TDCMN（Temporal Dynamic Concept Modeling Network），Self‑Regulated Learning（SRL） |
| **小样本 / 少标签学习** | Few‑shot 检测、Few‑shot 生成、Mixup 正则化、标签层次/多标签迭代学习 | FADI（Few‑shot detection via Association & Discrimination），Few‑Shot Image Generation with Mixup‑based Distance Learning，MILe（Multi‑label Iterated Learning），ResNet + mixup |
| **三维点云与几何感知** | 点云裂纹检测、点云重建、点云注册、视觉‑LiDAR 融合、稀疏多模态 Transformer | PointCrack3D，Deep Point Cloud Reconstruction，GenReg，AdaFusion，Sparse Fusion Transformers (SFT) |
| **医学影像 & 生物图像** | 半监督/不平衡学习、层次标签、血流动力学、青光眼分级、跨域配准 | Semi‑Supervised Learning with Taxonomic Labels，Uncertainty‑aware Deep Co‑training，非侵入性血流动力学（CFD+DL），Glaucoma grading in OCT B‑scans，MICS（多步、逆一致、对称配准） |
| **人脸/姿态/生物特征** | 同时检测‑姿态、姿态注意模块、表情/年龄不均衡、攻击检测公平性 | Multitask‑Net（人脸 + 360° 头姿），Pose Attention Module (PAM)，Presentation Attack Detection 综述，Algorithmic Fairness in Face Morphing Attack Detection |
| **遥感 / UAV 监测** | 太阳能板缺陷、云检测、车辆实例分割、全景分割、多摄像头多目标追踪 | YOLOv3‑PV defect detection，Fixed‑Point GAN for Cloud Detection，Bounding‑Box‑Free Vehicle Segmentation，Panoptic Segmentation for Remote Sensing，LMGP（Lifted Multicut + Geometry） |
| **新颖方法论与通用提升** | 网络剪枝/自注意力稀疏化、知识蒸馏、频域去模糊、跨任务统一输出、Transformer 预训练 | SPViT（Pruning Self‑attention into Conv），FGD（Focal & Global Distillation），Res FFT‑ReLU Block，UniTAB（统一文本‑框输出），Self‑Supervised Pre‑training for Transformer‑based ReID |
| **跨模态/多任务** | 视觉‑LiDAR 融合、稀疏多模态 Transformer、跨域3D姿态、NeRF 360、远程生理测量 | AdaFusion，Sparse Fusion Transformers，mip‑NeRF 360，PhysFormer，KTNet（知识迁移 3D Shape Completion） |

---

## Ⅱ. 代表性工作详析  

### 1. 高效视频与时序概念建模  

1. **Efficient Video Transformers with Spatial‑Temporal Token Selection (STTS)**  
   - **核心贡献**：提出 **STTS** 框架，在时空维度上对 Transformer 输入的 token 进行动态排名并保留最高分的 token；使用 **perturbed‑maximum Top‑K** 实现可微分选择。  
   - **技术要点**：轻量 scorer 网络估计重要性；Temporal 维度保留对动作类别最相关的帧，Spatial 维度保留最具判别力的特征图区域；兼容 MViT、Swin 等多种视频 Transformer。  
   - **实验**：Kinetics‑400 上计算量下降约 **20%**，性能基本保持；跨数据集、跨架构均验证通用性。  

2. **Modeling Temporal Concept Receptive Field Dynamically for Untrimmed Video Analysis**  
   - **核心贡献**：提出 **Temporal Dynamic Convolution (TDC)**，通过学习多尺度卷积系数，实现对不同视频的 **概念感受野** 动态调节。  
   - **系统**：基于 TDC 的 **TDCMN** 能在 FCVID、ActivityNet 上显著提升概念‑基事件识别，尤其在长视频中对关键概念的捕捉更精确。  

3. **Self‑Regulated Learning for Egocentric Video Activity Anticipation (SRL)**  
   - **核心贡献**：在递归序列预测中加入 **对比损失**（强化当前帧新信息）与 **动态重加权机制**（依据帧间相似性关注有价值的历史帧）。  
   - **多任务**：同时学习活动标签、自动检测的动作/对象 token，提升对未来活动的预测准确性。  
   - **实验**：在 EPIC‑KITCHENS、EGTEA、Charades‑Ego 等四个数据集上 **显著超越** 现有 SOTA。  

**趋势**：**动态、任务感知的 token / 感受野选择** 正在成为降低 Transformer 计算成本的主流思路；同时 **对比式自监督** 与 **多任务共学习** 被用于提升时序预测的鲁棒性。  

---

### 2. 小样本 / 少标签学习  

| 论文 | 任务 | 创新点 | 关键实验 |
|------|------|--------|----------|
| **Few‑Shot Object Detection via Association and DIscrimination (FADI)** | Few‑shot 检测 | 两阶段细化：① **关联** 将每个新类与语义最相近的基类显式映射，实现特征空间模仿；② **判别** 为基类/新类设立独立分类枝并使用 **set‑specialized margin loss** 提升类间可分离性。 | 在 Pascal VOC & MS‑COCO 上 **+18.7%**（极少样本）提升，尤其 1‑shot 情况表现突出。 |
| **Few‑Shot Image Generation with Mixup‑based Distance Learning** | Few‑shot GAN 训练 | 在生成器/判别器特征空间加入 **mixup‑based 距离正则化**，鼓励模型学习稀疏数据点间的相对距离，而非仅靠点本身。 | 在多数据集上提升 **多样性 + 保真度**，对抗模式崩溃。 |
| **Using mixup as regularization and tuning hyper‑parameters for ResNets** | ResNet‑50 训练改进 | 将 **mixup 数据增强** 作为正则化手段，并细致调参，验证在资源受限情况下的提升。 | 实验表明在 ImageNet 子集上 **精度提升**，展示 mixup 在经典架构中的有效性。 |
| **Multi‑label Iterated Learning (MILe)** | 单标签 ImageNet 训练 → 多标签预测 | 采用 **迭代学习（teacher‑student 循环）+学习瓶颈**，在每代生成更丰富的二元标签集合，减轻单标签歧义。 | 在 ImageNet、WebVision、IIRC 增量学习上 **提升 Top‑1/Recall**，说明对标签歧义的缓解效果。 |

**趋势**：从 **显式层次关联**（FADI）到 **特征空间距离正则**（Mixup‑GAN）再到 **迭代学习生成多标签**（MILe），小样本学习的关键在于 **利用已有结构信息**（语义、距离、层次）来 **拓展样本的表达空间**。  

---

### 3. 三维点云与几何感知  

| 论文 | 任务 | 方法亮点 | 数据 / 结果 |
|------|------|----------|-------------|
| **PointCrack3D** | 结构裂纹检测（非结构化 3D 环境） | **自适应下采样** 保留裂纹点密度 → DNN 点级分类 → 后处理聚类得到裂纹实例。 | 在 900 m²、412 条裂纹的天然岩石 LIDAR 数据上 **检测率 97%**，宽度 >3 cm 完全检测；跨场景验证 100% 检出。 |
| **Deep Point Cloud Reconstruction** | 点云稠密化 / 去噪 / 完成 | 两阶段：① 稀疏堆叠 hourglass 网络进行初步稠密化/去噪；② **Transformer + Amplified Positional Encoding** 将离散体素转换为精细点。 | 在 ScanNet、ICL‑NUIM、ShapeNetPart 上 **SOTA**；对真实/未见场景具备良好泛化。 |
| **GenReg: Deep Generative Method for Fast Point Cloud Registration** | 点云配准（对应点搜索困难） | GAN 框架直接 **生成对齐点云**；核心模块：PointMixer（多感知 MLP Mixer） + Feature Interaction + 并行 Differentiable Sample Consensus。 | 在 ModelNet40 与 7‑Scene 上 **误差降低 2×**，运行时间 **12×** 加速。 |
| **KTNet: Knowledge Transfer for Unpaired 3D Shape Completion** | 未配对点云补全 | **Teacher‑Assistant‑Student** 三阶段知识迁移：教师学习完整形状；助理实现教师‑学生知识桥接并评估学生效果。 | 在多个数据集上 **显著超越** 现有无配对补全方法。 |
| **AdaFusion** | Visual‑LiDAR 融合用于地点识别 | **自适应权重** 通过注意力分支学习图像 & 点云特征的贡献比例；两阶段 2D‑3D 注意力融合。 | 在公开数据集上提升识别精度，增强跨环境鲁棒性。 |
| **Sparse Fusion Transformers (SFT)** | 多模态 Transformer 融合 | **稀疏池化块** 在跨模态注意力前大幅削减每模态 token 数量，保持信息完整度。 | 在多模态分类基准上 **6 倍** 计算/内存降低且仍保持 SOTA 表现。 |

**趋势**：**从点级特征到全局几何生成** 的思路日益成熟；**自监督/生成式框架**（GAN、Transformer）被用于 **直接生成对齐/稠密结果**，使得传统的对应点搜索成为可被**学习替代**的环节。  

---

### 4. 医学影像与生物图像  

| 论文 | 应用场景 | 方法要点 | 关键成果 |
|------|----------|----------|----------|
| **Semi‑Supervised Learning with Taxonomic Labels** | 细粒度自然界物种分类 | 将 **粗层级标签 (Phylum/Kingdom/…)** 融入 **FixMatch** 框架；同时提出 **层级引导的 unlabeled 数据筛选** 提升对 OOD 类的鲁棒性。 | 在 Semi‑iNat 上 **Species** 精度提升 **6%**（迁移）+1.3%（FixMatch），层级越细提升越大。 |
| **Uncertainty‑Aware Deep Co‑training for Semi‑supervised Medical Image Segmentation** | 器官/病灶像素级分割 | 通过 **Monte Carlo Sampling** 生成不确定性图，作为 **加权损失**；同时把 **监督 + 无监督损失** 统一反向传播，增强梯度流。 | 在三大医学数据集上 **超越** 现有 SOTA。 |
| **Non‑invasive Hemodynamic Analysis for Aortic Regurgitation using CFD and Deep Learning** | 4D flow MRI 超分辨率 | 用 CFD 合成高分辨率 4D‑flow 数据训练 **多种网络**（上采样 4×），实现 **速度误差下降、结构相似度提升**；在真实 4D‑MRI 上实现去噪。 | **显著提升** 速度估计质量，为非侵入式血流动力学分析奠基。 |
| **A self‑training framework for glaucoma grading in OCT B‑scans** | 青光眼分级（跨域） | 两步自训练：① 用源域伪标签增量目标域数据；② **残差+注意力** 骨干网络提升特征表达。 | 在目标域上 **提升 1‑3%**，且 **不需额外标注** 达到接近目标域全标注水平。 |
| **MICS: Multi‑steps, Inverse Consistency and Symmetric deep learning registration network** | 医学图像配准（腹部 CT） | 引入 **逆一致性、对称性、方向保留** 约束；采用 **多步迭代** 精细化位移场。 | 在 Learn2Reg 挑战数据上与 SOTA 方法相当或更优。 |
| **CytoImageNet** | 生物显微图像预训练 | 精选 890K 开源、弱标记显微图像（894 类）构建大规模 **微生物 ImageNet**；在下游显微图像分类任务上 **与 ImageNet 特征竞争**，并捕获独有的生物信息。 | 公开数据集（Kaggle）供社区使用。 |

**趋势**：**层级标签**、**不确定性加权**、**自训练** 成为 **半监督/少标注医学图像学习** 的常规手段；**CFD + DL 超分辨** 示范了 **物理模拟 + 数据驱动** 的深度融合路径。  

---

### 5. 人脸、姿态与生物特征  

| 论文 | 目标 | 方法 | 结果 |
|------|------|------|------|
| **Simultaneous face detection and 360‑degree headpose estimation** | 端到端人脸 + 头姿 | **Multitask‑Net** 共享人脸检测特征给头姿分支；使用 **旋转矩阵向量**
