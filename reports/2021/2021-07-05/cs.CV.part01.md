# 2021-07-05 · cs.CV · Part 1/1

> 论文数：43 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑07‑05 计算机视觉（cs.CV）每日研究动态报告**  
*共收录 43 篇论文，涵盖自监督、增量学习、跨模态、工业化部署、轻量模型、医学影像等多个热点。以下报告在严格遵循摘要内容的前提下，以中文展开详细说明，旨让非专业读者亦能快速把握每篇工作的核心贡献与技术亮点。*  

---

## Ⅰ 热点方向概览  

| 热点方向 | 涉及篇数（论文编号） | 主要研究问题 | 代表性技术关键词 |
|----------|----------------------|--------------|-------------------|
| **增量 / 持续学习 & 遗忘抑制** | 1、4、22、23、31 | 在数据或类别持续到来时，防止模型对已有知识的遗忘并保持对新任务的学习能力。 | rehearsal、knowledge distillation、multi‑view correlation distillation、HyMOS、One‑Cycle Pruning、NorCal |
| **自监督 / 对比学习在 3D / 点云上的扩展** | 1、8、10、12、16、34 | 利用无标签或弱标签信息获取高质量的几何特征，以支持分类、重建、跨模态检索。 | sample queue、optimal transport、hard negative sampling、Ray‑ONet、Sinkhorn divergences、TransformerFusion |
| **跨模态生成 & 对齐（文本 ↔ 3D、语音 ↔ 图像等）** | 7、8、14、25、28、42、41 | 将文字、语音或其他感知信号与视觉空间对齐，提升合成、姿态估计或检索的鲁棒性。 | SMPL、bidirectional matching、ensemble、Mask‑RCNN + SR、Transformer‑based personalization、cross‑modal attention、多模态先验 |
| **工业级大规模目标检测与部署** | 5、27、31、5 | 在真实线上系统中支撑上千类目标、极高并发以及快速模型更新。 | GenOD、noisy‑student semi‑supervised、disjoint detector training、Normalized Calibration |
| **高效轻量模型 & 新型 Transformer 变体** | 2、20、23、35、37、39、40 | 在算力受限的硬件（移动端、嵌入式）上实现接近或超过大型模型的精度。 | DQFM、MixStyle、One‑Cycle Pruning、Long‑Short Transformer、Vision Xformers、LightFuse、BraTS‑2021 Benchmark |
| **医学影像与可解释 AI** | 15、24、33、40、31 | 提升对医学数据（MRI、X‑ray、脑纤维束等）的诊断准确率并提供可解释性。 | LRP‑guided training、Medical Transformer、label‑noise robustness、MGMT‑status classification |
| **数据/流程治理 & 基准构建** | 6、11、40、43 | 从数据生产、标注到评估的全链路审视，提供公开数据集与评测平台。 | process‑oriented data‑pipeline model、OPA dataset、BraTS‑2021、GuavaNet |

> **总体趋势**：自监督与对比学习继续渗透到 3D、点云与跨域任务；增量学习与长期记忆的研究从图像分类扩展到目标检测与开放集适配；轻量化与高效 Transformer 成为工业落地的关键；医学影像深度学习逐步加入可解释性与数据质量控制。

---

## Ⅱ 代表性工作深度解析  

### 1. 增量学习与遗忘抑制  
| 论文 | 核心贡献 | 方法亮点 | 实验表现 |
|------|----------|----------|-----------|
| **[1] Continual Contrastive Learning for Image Classification** | 首次在 **contrastive self‑supervised** 框架下系统研究 **catastrophic forgetting**。提出 **rehearsal‑based框架 + 采样策略 + 自监督知识蒸馏**，并新增 **sample queue** 用于在嵌入空间区分旧／新特征。 | - 通过 **queue** 实现旧特征的显式保持。<br>- **知识蒸馏** 将旧模型的表征传递给新模型。 | CIFAR‑100 增量 10 步提升 **+1.60%**，ImageNet‑Sub **+2.86%**，ImageNet‑Full **+1.29%**。 |
| **[4] Multi‑View Correlation Distillation for Incremental Object Detection** | 针对 **两阶段检测器（Faster R‑CNN）** 的增量学习，提出 **MVCD**，在 **channel、point、instance** 三个视角对特征相关性进行蒸馏。并创新评价指标 **Stability‑Plasticity‑mAP**。 | - 三层次 **Correlation Distillation** 有效保留旧类特征。<br>- 评价指标兼顾旧类 **稳定性** 与新类 **可塑性**。 | 在 VOC2007 与 COCO 上均显著缓解忘记，mAP 与基线相比提升 4–6%。 |
| **[22] HyMOS: Distance‑based Hyperspherical Classification for Multi‑source Open‑Set Domain Adaptation** | 将 **contrastive learning** 与 **hyperspherical feature space** 结合，提出 **HyMOS**，通过 **style transfer** 实现多源域不变性，同步学习 **自适应阈值** 进行未知类拒绝。 | - 使用 **对比学习** 生成归一化向量，使得已知类聚簇、未知类散开。<br>- **自适应阈值** 在线更新，避免手工调参。 | 在三个公开数据集上均刷新 **Open‑Set DA** SOTA，未知类检测率提升约 **10%**。 |
| **[23] One‑Cycle Pruning** | 将 **稀疏化** 与 **训练** 融为同一周期，从 **训练开始即剪枝**，提出 **One‑Cycle** 计划，实现 80‑95% 权重裁剪仍保持或提升精度。 | - **单循环** 剪枝调度避免传统三阶段的重复训练。<br>- 在 CIFAR‑10/100、Caltech‑101 上均优于 **Iterative** 与 **Automated Gradual** 剪枝。 | 在 ResNet‑18 @ 90% 稀疏度时，Baseline 误差仅下降 **0.2%**，训练时间缩减 **≈40%**。 |
| **[31] NorCal** | 通过 **后处理校准**（Normalized Calibration）对 **长尾检测/分割** 的置信度进行重新加权，仅依赖每类训练样本数，无需改动模型结构。 | - **分离背景**、**类间归一化** 两个关键步骤。<br>- 与 **re‑sampling、re‑weighting** 方法互补，可直接叠加。 | 在 LVIS 上提升 **rare 类 AP** 约 **6.3%**，整体 mAP 提升 **1.9%**。 |

> **共性**：均围绕 **知识保持** 与 **新任务学习** 设计 **蒸馏/校准/剪枝** 机制，且在 **不增加显著计算负担** 的前提下实现显著性能提升。  

### 2. 自监督 / 对比学习在 3D 与点云上的深化  
| 论文 | 核心贡献 | 方法亮点 | 实验表现 |
|------|----------|----------|-----------|
| **[10] Self‑Contrastive Learning with Hard Negative Sampling for Self‑supervised Point Cloud Learning** | 首创 **同一点云内部自相似性** 作为正样本，主动采样 **hard negatives**，兼顾局部几何与全局语义。 | - **自‑对比**：在单点云中挖掘相似子块。<br>- **Hard‑negative mining** 提升判别力。 | 在 ModelNet40、ShapeNetSeg 上 **SOTA** 自监督分割/分类表现，分类 Top‑1 提升约 **3%**。 |
| **[12] Ray‑ONet** | 将 **Occupancy Network** 推进到 **Ray‑based 采样**，预测每条像素射线上的占据概率，复杂度由 $O(N^3)$ 降至 $O(N^2)$。 | - **射线采样** 更高效，保持高分辨率（$128^3$）下 **20×** 推理加速。 | 在 ShapeNet 重建上保持或超越 ONet 误差，速度提升 **>20×**。 |
| **[16] Fast and Scalable Optimal Transport for Brain Tractograms** | 在 GPU 上实现 **多尺度 Sinkhorn**，线性内存，支持 **数百万点** 的 OT 计算，用于 **纤维束配准** 与 **Wasserstein 中心经** 估计。 | - 参数 **blur / reach** 可依据解剖学直观设定。<br>- PyTorch 接口 **geomloss** 包装。 | 在两套脑纤维数据集上实现 **分钟级** 配准，显著提升标签转移精度。 |
| **[34] TransformerFusion** | 纯 **Transformer** 架构将单目 RGB 视频帧融合至 **体素特征网格**，并用 MLP 解码为 **隐式 3D 表示**。 | - **跨帧注意力** 自动挑选最相关帧；<br>- **粗到细** 融合降低存储，实时（>10fps）重建。 | 在公开多视图数据集上超越 **MVSNet、DeepVoxels、LSTM‑Fusion** 等基准，误差下降 **≈15%**。 |
| **[8] Parts2Words** | 直接对 **点云** 进行 **部件级分割**，利用 **optimal transport** 在特征空间实现 **部件 ↔ 词** 双向匹配，获得强大的 **Shape‑Text** 检索能力。 | - **点云分块** + **OT 匹配**，避免视图渲染造成的遮挡歧义。<br>- **双向匹配** 同时拉近配对、拉远非配对。 | 在 Text2Shape 检索任务上 **mAP** 提升 **≈8%**，显著领先基于 2D 渲染的方法。 |

> **共性**：通过 **自监督** 与 **对比/最优传输** 手段，在**无标签/少标签**的情况下学习到结构化、几何感知的特征，显著提升点云/3D 重建以及跨模态检索性能。

### 3. 跨模态生成与对齐  
| 论文 | 核心贡献 | 方法亮点 | 实验表现 |
|------|----------|----------|-----------|
| **[7] Towards Better Adversarial Synthesis of Human Images from Text** | 从自然语言描述生成 **多个人体 3D SMPL 网格**，并将生成的网格作为约束输入到图像合成网络，提升合成的人体外形真实度。 | - **文本 → SMPL** 双阶段生成；<br>- **网格约束** 降低姿态/比例失真。 | 在 COCO 上合成图像质量提升（FID 降至 **34.7**），多人交互姿势捕捉更准确。 |
| **[14] Gaze Estimation with an Ensemble of Four Architectures** | 训练 **四种不同网络**（iTracker‑MHSA、BoTNet、HRNet、ResNeSt），挑选最优 6 个模型并线性融合，实现 **3.11°** 平均误差，夺取 **ETH‑XGaze** 竞争赛第一。 | - 多模型 **ensemble** 兼顾不同特征抽取；<br>- **线性组合** 简单高效。 | 在 ETH‑XGaze 测试集上 **3.11°**（领先第二名 **3.27°**）。 |
| **[25] Can Super Resolution be used to improve Human Pose Estimation in Low Resolution Scenarios?** | 分析 **超分辨率（SR）** 对低分辨率姿态估计的影响，提出 **基于 Mask‑RCNN 的动态阈值 SR 触发** 方法，实现低分辨率下关键点检测的显著提升。 | - **分割面积阈值** 决定是否进行 SR，避免对大目标产生负面影响。<br>- **Mask‑RCNN** 与 SR 联合训练
