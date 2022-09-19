# 2022-09-18 · cs.CV · Part 1/1

> 论文数：25 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022‑09‑18 cs.CV 每日研究动态报告**  
（共 25 篇论文，全文基于摘要原文，未作任何捏造或额外推断）

---

## 一、今日热点方向概览

| 热点方向 | 涉及论文（编号） | 核心关注点 |
|---|---|---|
| **大规模真实数据集构建与跨域评测** | ①、②、⑫ | 近似重复图像检索、动态表情标注、道路损伤检测，均提供了 **十万级以上** 的标注数据并公开发布，旨在推动真实场景下的模型评估与迁移学习。 |
| **Transformer 与自注意力在视觉感知中的突破** | ④、⑧、⑗、⑟、⑯、⑰ | 通过 **Transformer / 多粒度注意力** 处理透明物体深度、NeRF 全球定位、超分辨率、文档理解等任务，展示了全局上下文建模的优势。 |
| **多模态融合提升感知与分类** | ⑩、⑭、⑮、⑲、⑳ | 将 **视觉 + 触觉、文本 + 图像、不同光照/雾霾** 等多源信息通过注意力或特征融合进行 **表面粗糙度、超分辨率、车辆再识别、手术动作等** 的判别。 |
| **视觉定位、SLAM 与运动估计的进展** | ⑦、⑧、⑨、⑪、⑭ | 从 **外部记忆注意力的 VIO**、**城市尺度 NeRF 定位**、**滚动快门 BA**、**场景流 SE(3) 聚类**等角度，提升在 **动态、低光、透明** 等极端环境下的定位鲁棒性。 |
| **感知‑失真权衡与生成超分辨率** | ⑭、⑮、⑯ | 通过 **Flow‑based SR、类‑专属 SR 模型**、**多模态 Transformer**，在 **视觉真实感** 与 **像素保真度** 之间提供可控的迁移路径。 |
| **低资源/可持续视觉系统** | ③、⑬、⑱、⑲、⑳、⑳① | **Meta‑learning 加速 Deep Image Prior**、**ActiveNeRF 主动采样**、**事件相机自适应包装**、**无需标签的车灯调控、半监督雾霾 ReID**，均围绕 **算力、标注、采样成本** 进行优化。 |

---

## 二、代表性工作详解

### 1. 大规模真实数据集与跨域评测

| 编号 | 题目 | 数据规模 / 特色 | 任务定位 | 关键实验结论 |
|---|---|---|---|---|
| **①** | *Evolution of a Web‑Scale Near Duplicate Image Detection System* | 8 B（80 亿）图片；额外提供 **≈53 k** 对人工标注的近似重复对 | **近似重复图像检索**（candidate generation → selection → clustering） | 系统在真实业务（推荐、搜索）中显著提升质量；论文还分享了 6 年系统演进经验。 |
| **②** | *SDFE‑LV: A Large‑Scale, Multi‑Source, and Unconstrained Database for Spotting Dynamic Facial Expressions in Long Videos* | 1 191 条长视频，**多媒体来源**（访谈、纪录片、电影、短视频），每条视频含多个完整表情；5×标注、10 位标注员 | **动态表情定位（DFES）**：检测表情起止帧 | 提供了多种 **深度 spotting 方法** 的基准，指出 **姿态、遮挡、光照** 是主要难点，并提出未来方向。 |
| **⑫** | *RDD2022: A multi‑national image dataset for automatic Road Damage Detection* | 47 420 张道路图片，覆盖 **日本、印度、捷克、挪威、美国、中国**，标注 **55 k+** 损伤实例，四类损伤 | **道路损伤检测与分类**（基于目标检测/分割） | 随 **CRDDC2022** 挑战一起发布，面向 **城市管理** 与 **跨国基准**，提供了真实道路条件的多样性。 |

> **共性**：均在 **真实大规模、跨地域/多源** 场景下采集和标注，旨在弥补现有数据集的规模与多样性不足，为 **跨域鲁棒性** 与 **工业落地** 提供基准。  
> **差异**：① 关注 **检索系统** 与 **系统演进经验**；② 关注 **时间序列标注** 与 **表情定位**；⑫ 关注 **道路监测** 与 **政府/企业落地**。

---

### 2. Transformer / 自注意力 体系的创新

| 编号 | 题目 | 方法亮点 | 所属任务 | 关键实验提升 |
|---|---|---|---|---|
| **④** | *TODE‑Trans: Transparent Object Depth Estimation with Transformer* | 采用 **Transformer** 捕获全局上下文；设计 **Feature Fusion Module (FFM)** 强化细粒度特征 | **透明物体深度估计**（单张 RGB‑D） | 在 **ClearGrasp** 数据集上 **RMSE 降低 25%**、**REL 降低 21%**，超过所有卷积基线。 |
| **⑧** | *LATITUDE: Robotic Global Localization with Truncated Dynamic Low‑pass Filter in City‑scale NeRF* | 两阶段：① **NeRF 生成图像 → 回归器** 提供初始位姿；② **TDLF** 实现 **粗‑细粒度** 优化 | **城市尺度 NeRF 全局定位** | 在合成与真实数据上均展示 **高精度** 定位，代码即将开源。 |
| **⑭** | *Perception‑Distortion Trade‑off in the SR Space Spanned by Flow Models* | 利用 **Flow‑based SR** 的多样性，通过 **图像融合/Ensembling** 迁移到更佳的感知‑失真点 | **超分辨率后处理** | 在多种融合策略下实现 **感知质量不降**、**失真显著降低**，优于直接采样或 GAN‑SR。 |
| **⑮** | *MMSR: Multiple‑Model Learned Image Super‑Resolution Benefiting From Class‑Specific Image Priors* | **多模型**（针对文本、纹理等类）+ **后处理融合网络**；利用类‑专属先验 | **通用 SR**（未知降解） | 在多数据集上 **显著超越** 单一最强 SR 模型，甚至优于专门针对同类图像训练的模型。 |
| **⑯** | *ERNIE‑mmLayout: Multi‑grained MultiModal Transformer for Document Understanding* | **文档图** 组织 **粗‑细粒度** 多模态元素；在 **fine‑to‑coarse → coarse‑to‑fine** 流程中交叉融合；加入 **常识增强** | **视觉富文档理解**（信息抽取、文档 QA） | 在四项任务上提升 **性能** 且 **参数更少**，显示粗粒度信息的重要性。 |
| **⑰** | *SegNeXt: Rethinking Convolutional Attention Design for Semantic Segmentation* | 重新审视 **卷积注意力**，使用 **轻量卷积** 代替 Self‑Attention；无额外技巧 | **语义分割** | 在 **ADE20K/Cityscapes/COCO‑Stuff** 等多套基准上 **平均提升 ~2% mIoU**，且参数仅为 EfficientNet‑L2‑NAS‑FPN 的 **1/10**。 |
| **⑱** | *ASAP: Adaptive Scheme for Asynchronous Processing of Event‑based Vision Algorithms* | **可变大小事件包** 自适应调节，兼顾 **溢出防护** 与 **响应性** | **事件相机流处理**（聚类） | 实验证明在高/低事件率情况下均能维持 **实时性** 与 **资源利用率**。 |

> **共性**：这些工作均利用 **全局建模能力**（Transformer、卷积注意力、NeRF 生成）来突破传统卷积网络在 **局部视野**、**跨尺度**、**透明/雾霾** 等特定挑战上的瓶颈。  
> **创新点对比**：  
> - ④ 与 ⑰ 均采用注意力，但 ④ 强调 **跨模态特征融合**（RGB+Depth），⑰ 侧重 **纯卷积实现的高效注意力**。  
> - ⑧ 引入 **截断动态低通滤波** 进行 **粗细迭代优化**，这是在 NeRF 中首次结合 **全局位姿回归** 与 **局部优化**。  
> - ⑭、⑮ 通过 **多样性（Flow）/多模型** 方式改善 **感知‑失真权衡**，体现了对 **生成空间** 的深度利用。  
> - ⑯ 把 **文档图** 与 **多粒度 Transformer** 结合，展示了 **结构化多模态** 在文档理解中的潜力。  

---

### 3. 多模态融合与跨域适应

| 编号 | 题目 | 融合方式 | 任务 | 关键表现 |
|---|---|---|---|---|
| **⑩** | *VisTaNet: Attention Guided Deep Fusion for Surface Roughness Classification* | 四种融合（**求和、拼接、最大池化、注意力**）将 **视觉** 与 **触觉** 信息融合 | **表面粗糙度分类** | 多模态 **注意力** 融合后准确率 **97.22%**，显著超过单模（视觉 85.01%，触觉 SVM 92.60%）。 |
| **⑬** | *ActiveNeRF: Learning where to See with Uncertainty Estimation* | 在 **NeRF** 中加入 **不确定性估计**，基于 **信息增益** 主动挑选采样视角 | **稀资源下的 3D 重建与新视点合成** | 通过主动学习显著提升 **稀少输入** 条件下的合成质量，代码即将开源。 |
| **⑲** | *Deep Adaptation of Adult‑Child Facial Expressions by Fusing Landmark Features* | **BetaMix** 通过 **贝塔分布混合** 选取关键 **landmark** 特征，进行 **跨年龄域适配** | **成人↔儿童表情分类** | 在两对数据集上 **5‑fold** 验证，显著优于迁移学习和传统域适配方法。 |
| **⑳** | *RVSL: Robust Vehicle Similarity Learning in Real Hazy Scenes Based on Semi‑supervised Learning* | 受 **CycleGAN** 启发，将 **图像去雾** 与 **ReID** 融合，采用 **半监督** 训练，无需真实雾霾标签 | **雾霾场景车辆 ReID** | 在合成与真实雾霾数据集上取得 **SOTA**，且 **不依赖标注**。 |
| **②１** | *CNN based Intelligent Streetlight Management Using Smart CCTV Camera and Semantic Segmentation* | 使用 **U‑Net+ResNet‑34** 对摄像头画面进行 **语义分割** 判断行人/车辆，结合 **光照辨识** 自动调节 LED 亮度 | **智能路灯能耗管理** | 实验表明能够 **区分昼夜**、实时 **开/关灯**，实现 **节能**。 |
| **②３** | *Through a fair looking‑glass: mitigating bias in image datasets* | **U‑net 重建 + 预训练分类器** 联合最小化 **统计独立性**（目标 vs. 受保护属性） | **图像数据集去偏**（以 CelebA 为例） | 在公平性‑准确率的组合上接近或超越最新去偏方法。 |

> **共性**：这些工作都把 **不同模态**（视觉‑触觉、RGB‑Depth、年龄特征、雾霾图像、光照信息）或 **不确定性/偏差** 融入模型内部，通过 **注意力/贝塔分布/半监督** 等机制实现 **跨域/跨模态自适应**。  
> **创新点**：  
> - ⑩ 首次在 **表面感知** 任务中系统比较四种融合策略，证实 **注意力融合** 在 **视觉弱时** 自动提升 **触觉权重**。  
> - ⑬ 将 **主动学习** 与 **NeRF** 结合，提出 **不确定性驱动的采样**；在资源受限场景下提供了 **采样预算最优** 的思路。  
> - ⑲ 引入 **BetaMix** 混合贝塔分布来 **分解并选择** 与表情、年龄相关的关键特征，首次在成人‑儿童表情对齐中使用该策略。  

---

### 4. 视觉定位、SLAM 与运动估计的进展

| 编号 | 题目 | 方法核心 | 应用场景 | 实验亮点 |
|---|---|---|---|---|
| **⑦** | *EMA‑VIO: Deep Visual‑Inertial Odometry with External Memory Attention* | **External Memory Attention** 将视觉特征与惯性特征在记忆库中高效关联 | **移动机器人/AR 位置估计**（含阴天、积水等困难） | 在多种场景下 **超越传统 VIO** 与 **现有学习型 VIO**。 |
| **⑧** | *LATITUDE* | **两阶段**：NeRF‑回归初始位姿 + **TDLF** 粗‑细优化 | **城市尺度全局定位**（NeRF 场景） | 在合成/真实城市数据上展示 **高精度**，代码即将公开。 |
| **⑨** | *Revisiting Rolling Shutter Bundle Adjustment* | **Normalization + Covariance Standardization** 组合形成 **NW‑RSBA**，并利用 **Jacobian 稀疏性 + Schur** 加速 | **滚动快门相机** 6‑DoF 位姿与场景重建 | 在合成/真实数据上 **提高精度**、**加速**，且可即插入 GSSfM / GSSLAM 系统。 |
| **
