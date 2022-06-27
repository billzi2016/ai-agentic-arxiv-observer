# 2022-06-25 · cs.CV · Part 1/1

> 论文数：27 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑06‑25 cs.CV 每日研究动态报告  

**总体概览**  
本日共收录 27 篇 cs.CV 方向的预印本，涉及 **视觉推理与多模态理解、视频动作与自监督学习、医学影像与健康监测、对抗鲁棒性、跨域检索与大尺度图像、三维/点云建模** 四大热点板块。大多数工作围绕 **“解释性/可解释性”“轻量化”“跨模态协同”“对抗安全”** 等核心需求展开，显示出 CV 社区正从“一味追求精度”向 “效率、可解释、可迁移、可安全” 转型的趋势。

---

## 1. 视觉推理与多模态理解  

| 论文 | 任务/场景 | 关键技术 | 数据集/实验 | 主要贡献 |
|------|-----------|----------|------------|----------|
| **[1] From Shallow to Deep: Compositional Reasoning over Graphs for Visual Question Answering** | VQA，需要跨视觉、语义、常识三模态的组合推理 | **Hierarchical Graph Neural Module Network (HGNMN)**：多层图（视觉、语义、常识）+ 专用神经模块实现跨图多步推理；模块权重与图注意力可视化解释推理过程 | CRIC 数据集 | 首次将 VQA 从单图扩展到多图，显式可解释的层级推理流程并刷新 SOTA。 |
| **[8] Learn to Predict How Humans Manipulate Large‑sized Objects from Interactive Motions** | 大尺寸日常物体的人体交互预测（未来姿态 & 物体运动） | **HO‑GCN**（图神经网络）融合 **Object Dynamic Descriptors**（物理属性）与运动轨迹 | 自建大规模全身交互数据集（千级交互） | 引入物体内在属性作为新模态，显著提升对未见物体的泛化；为人机协作提供预测基准。 |
| **[12] SC‑Transformer++: Structured Context Transformer for Generic Event Boundary Detection** | 视频中事件边界检测（GEBD） | 在 **SC‑Transformer** 基础上加入 **Transformer Decoder**、二分支分类器（二类+多类）以及 **光流** 作为额外模态；模型集成提升 | Kinetics‑GEBD 测试集 | F1 提升至 **86.49%**（+2.86%），验证了结构化上下文+多模态对细粒度时间分割的价值。 |
| **[10] SAT: Self‑adaptive training for fashion compatibility prediction** | 时尚套装兼容性（判断两件衣服是否匹配） | **自适应三元组损失 (SATL)**，依据 **Difficulty Score (DS)** 对硬样本加权；配合 **Conditional Similarity Network** | Polyvore Outfits / Polyvore Outfits‑D | 通过硬样本自适应学习显著提升在颜色/纹理相近但不兼容的案例上的准确率，可直接迁移到其他相似网络。 |
| **[9] BokehMe: When Neural Rendering Meets Classical Rendering** | 单张图像的散焦（bokeh）效果合成 | **Hybrid 框架**：基于散射模型的 **Classical Renderer** + 两阶段 **Neural Renderer**（多尺度、误差图校正），支持不完美 disparity 输入 | 合成数据 + 真实预测 disparity | 实现高分辨率、可调节焦平面/光圈形状的逼真散焦；在用户研究中优于纯神经或纯物理渲染方案。 |

**共性与趋势**  
- **多模态图结构**：HGNMN、HO‑GCN、SC‑Transformer++ 均采用图或 Transformer 结构将视觉、语义、运动、光流等信息统一建模，体现出 **“图‑Transformer+多模态融合”** 正成为细粒度推理的主流方法。  
- **可解释性**：HGNMN 通过模块权重和图注意力实现可视化推理路径；BokehMe 用误差图定位物理渲染缺陷，体现**解释性仍是重要需求**。  
- **硬样本自适应**：SAT 引入难度评分并在损失函数中动态加权，为时尚兼容等主观审美任务提供了更细致的学习策略。  

---

## 2. 视频动作与自监督学习  

| 论文 | 任务 | 方法亮点 | 数据集 | 贡献 |
|------|------|----------|--------|------|
| **[2] SLIC: Self‑Supervised Learning with Iterative Clustering for Human Action Videos** | 视频表示学习（对比学习） | **Iterative Clustering** 为相似视频生成伪标签，突破传统仅使用 **时间邻近** 的正样本限制；硬正负样本采样更丰富 | UCF‑101、HMDB‑51、Kinetics‑400 | 检索 Top‑1 提升 **+15.4%**（UCF‑101），迁移到分类后 Top‑1 提升 **+0.8%**（UCF‑101），“跨视频聚类”成为提升动作自监督的关键。 |
| **[17] Enhanced Deep Animation Video Interpolation** | 卡通/动画帧插值 | **AutoFI**：自动渲染合成训练数据（线性运动假设）+ **SktFI**：基于用户草图的后处理模块 | 合成动画数据 + DAIN、ANIN 作为基线 | 解决动画帧非线性运动导致的插值失效；在合成数据上显著提升 DAIN/ANIN 的表现，并提供交互式修正手段。 |
| **[25] Self‑Supervised 3D Monocular Object Detection by Recycling Bounding Boxes** | 单目 3D 检测的自监督预训练 | **Bounding‑Box Recycling**：随机窗口标记为预文本任务，分类头学习前景‑背景比例；加入 **ICFW mAP** 对长尾类别评估 | KITTI 验证集 | SSL 提升 3D mAP **2‑3%**，对低频类别的 ICFW mAP 提升 **4‑5%**，展示自监督在稀疏 3D 检测中的潜力。 |

**共性与趋势**  
- **聚类驱动的正样本挖掘**（SLIC）与 **合成数据自动化**（AutoFI）显示 **“数据增强/生成+自监督”** 已成为提升视频模型的主流思路。  
- **轻量化、交互性**：AutoFI 通过渲染管线生成无标签训练数据，SktFI 通过手绘草图直观修正，凸显 **“可交互的视觉学习”** 趋势。  

---

## 3. 医学影像与健康监测  

| 论文 | 应用领域 | 方法核心 | 关键实验 |
|------|----------|----------|----------|
| **[3] FastBVP‑Net: a lightweight pulse extraction network for measuring heart rhythm via facial videos** | 基于面部视频的远程光电容积描记 (rPPG) | **MMSF**（多频模态信号融合）+ **Oversampling 训练** 防止过拟合；网络轻量化 | 多个 rPPG 基准数据集；30 s 与 15 s 视频均优于现有方法 | 实现 **更短视频**（15 s）下的 HR/HRV 估计，计算量显著下降，适用于移动端实时监测。 |
| **[7] Non‑iterative Coarse‑to‑fine Registration based on Single‑pass Deep Cumulative Learning** | 医学图像配准（3D 脑 MRI） | **NICE‑Net**：单次前向的 **SDCL Decoder**（累计学习）+ **SFL Encoder**（特征共用、选择性传播） | 6 公开 3D 脑 MRI 数据集 | 在保持非迭代速度的前提下，超越所有迭代深度配准 SOTA，解决“大变形”配准瓶颈。 |
| **[22] Anatomy‑Guided Weakly‑Supervised Abnormality Localization in Chest X‑rays** | 胸片异常定位（弱标签） | 两级网络：**Anatomy Net**→产生解剖关注图 → **Observation Net**；**Anatomy‑guided attention**+ **PU Learning** 处理报告噪声 | MIMIC‑CXR（定位）+ NIH ChestX‑ray（分类） | 在弱标签条件下实现 **病灶定位** 与 **解剖定位** 双任务，显著提升 AP 与可解释性。 |
| **[26] Multi Visual Modality Fall Detection Dataset** | 老年跌倒检测（多模态） | 使用 **Infra‑red、Depth、RGB、Thermal** 四模态；将跌倒视为 **异常检测**，训练 only‑ADL 的时空卷积自编码器 | MUVIM 数据集（四模态） | 红外模态 AUC‑ROC **0.94**，展示多模态在隐私保护下的优势；提供首个同步四模态跌倒基准。 |
| **[21] RandStainNA: Learning Stain‑Agnostic Features from Histology Slides** | 病理切片颜色归一化/增强 | **RandStainNA**：在 HED、HSV、LAB 颜色空间中随机选择并约束染色风格范围，实现 **Stain‑agnostic** 学习；兼容 **Stain Normalization** 与 **Stain Augmentation** | 组织子类型分类 & 细胞核分割 | 在多种网络 backbone 上均优于单独 SA 或 SN，提升跨中心模型泛化。 |
| **[14] Machine Learning‑based Biological Ageing Estimation Technologies: A Survey** | 生物年龄预测综述 | 梳理 **血液生物标记、面部图像、结构性神经影像** 三类 ML 方法的进展与局限 | 综述性，无实验 | 为后续跨模态生物年龄模型提供全景参考。 |
| **[15] Review on Social Behavior Analysis of Laboratory Animals** | 动物行为自动化分析 | 调研传统、统计、深度学习三大类方法，讨论标注成本与模型迁移问题 | 综述性，无实验 | 为生物学实验室提供 CV 技术选型指南。 |
| **[16] Diagnostic Communication and Visual System based on Vehicle UDS Protocol** | 汽车诊断协议可视化 | 介绍 **UDS**（ISO 14229‑1）在 ECU 诊断中的数据流与可视化需求 | 综述性 | 为车载诊断系统的图形化界面提供技术背景。 |

**共性与趋势**  
- **轻量化与实时性**：FastBVP‑Net 与 NICE‑Net 均通过模型结构精简或单次前向学习，实现 **实时/边缘** 部署的可能。  
- **多模态融合提升鲁棒性**：跌倒检测、病理染色、胸片定位均通过**多源信息**（红外/深度/光流/解剖）显著提升准确性并缓解单模态噪声。  
- **弱监督/自监督**：AGXNet、AGXNet 中的 PU 学习、RandStainNA 中的随机染色、FastBVP‑Net 中的过采样方案，都展示**标签稀缺情况下的创新学习策略**。  

---

## 4. 对抗攻击与鲁棒性  

| 论文 | 目标 | 核心思路 | 评估平台/数据 |
|------|------|----------|----------------|
| **[5] RSTAM: An Effective Black‑Box Impersonation Attack on Face Recognition using a Mobile and Compact Printer** | 黑盒人脸冒充 | **Random Similarity Transformation** 提升 mask 可迁移性 + **Random Meta‑Optimization** 对多模型 ensemble 生成通用 mask | CelebA‑HQ、LFW、MT、CASIA‑FaceV5；商业系统 Face++、Baidu、Aliyun、Tencent、Microsoft | 使用普通打印机即可生成高成功率的 **物理对抗口罩**。 |
| **[23] Defending Multimodal Fusion Models against Single‑Source Adversaries** | 多模态模型单源对抗鲁棒性 | 训练阶段 **对比信息一致性**，检测被扰动模态并仅让干净模态信息通过；实现 **信息对齐 + 冗余利用** | 动作识别、目标检测、情感分析等多任务 | 在保持原始精度的前提下，单源鲁棒提升 **7.8‑25.2%**（动作）、**19.7‑48.2%**（检测）。 |
| **[24] Empirical Evaluation of Physical Adversarial Patch Attacks Against Overhead Object Detection Models** | 空中/卫星图像的物理贴纸攻击 | 实体化对抗贴纸放置于沙漠场景，评估对**Overhead 检测模型**的影响 | 现场拍摄的物理场景 + 目标检测模型 | 结果表明 **物理贴纸在高空/远距离下难以成功**，提示现有对抗威胁在特定场景可能被减弱。 |
| **[20] Defense against adversarial attacks on deep convolutional neural networks through nonlocal denoising** | 对抗鲁棒性（数据层面） | **非局部去噪** 与 **不同亮度变换** 结合，生成更稳健的训练样本 | MNIST、CIFAR‑10 | 在对抗样本上提升 **9.3%（MNIST）**、**13%（CIFAR‑10）** 的准确率；提供一种**“数据中心化防御”**的思路。 |
| **[19] UltraMNIST Classification: A Benchmark to Train CNNs for Very Large Images** | 大尺寸图像训练基准（间接关注资源瓶颈） | 构造 **UltraMNIST**（高分辨率 MNIST 变体），提供 **standard** 与 **budget‑aware** 两种任务 | UltraMNIST 数据集 | 为 **GPU 受限** 环境下的大图像 CNN 训练提供实验平台，推动更高效的模型架构研究。 |

**共性与趋势**  
- **从“白盒 → 黑盒 → 物理”** 的攻击链条逐
