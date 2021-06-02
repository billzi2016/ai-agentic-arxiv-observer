# 2021-06-01 · cs.CV · Part 1/1

> 论文数：45 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑06‑01 cs.CV（计算机视觉）研究动态报告  

**总览**  
当日共收录 45 篇论文，覆盖 **无人机公共检查、半监督/少监督学习、零样本与组合零样本推理、轻量化模型、跨模态音视频定位、Transformer 在视觉中的新应用、模型鲁棒性与异常检测、点云/三维感知、遥感与环境监测、医学影像、交互式指令执行、签名与眼动追踪等** 多个前沿方向。下面按照技术热点进行归类，先给出每个热点的共性概括，再对每篇论文的核心贡献、方法细节、实验设置与主要结果进行逐一解读，最后给出值得关注的趋势与研究建议。  

---

## Ⅰ. 热点方向一：**半监督 / 伪标签提升‑可信度感知**  

| 论文 | 关键贡献 | 方法亮点 | 主要实验/数据集 | 结果（相对提升） |
|------|----------|----------|-------------------|-------------------|
| **[2] Rethinking Pseudo Labels for Semi‑Supervised Object Detection** | 首次在目标检测层面加入 **certainty‑aware** 伪标签，分别对分类与定位质量给出评分；动态阈值与类别损失权重自适应调节，缓解类不平衡。| 将定位任务转化为分类‑后‑细化流程；利用质量分数对伪标签进行筛选与再加权。| COCO、PASCAL VOC，使用 1%‑10% 标注数据的稀缺标注设置。| AP 提升 1–2%，在 1%‑10% 标注下提升最高 10%。 |
| **[8] Rethinking Re‑Sampling in Imbalanced Semi‑Supervised Learning** | 针对 **类不平衡** 的 SSL，提出 **Bi‑Sampling (BiS)**：特征提取器阶段采用均匀抽样保证特征学习，分类器阶段使用重采样平衡伪标签质量。| 将 **特征提取** 与 **分类器训练** 解耦；对两阶段分别设计抽样策略。| CIFAR‑10‑LT、ImageNet‑LT、CIFAR‑100‑LT 等不平衡数据集。| 在多数基准上取得 SOTA，尤其少数类准确率提升显著。 |
| **[30] Semi‑Supervised Domain Generalization with Stochastic StyleMatch** | 将 **FixMatch** 与 **随机风格变换** 结合，加入 **多视图一致性**，专门针对 **多源‑少标** 的域泛化场景。| 两大创新：① 随机风格建模防止过拟合；② 多视图一致性提升跨域特征稳健性。| PACS、Digits、DomainBed 系列基准。| 在 SSDG 情境下相对基线提升 5–12%。 |
| **[32] Robust Mutual Learning for Semi‑supervised Semantic Segmentation** | 改进 **Mutual Learning**：使用 **Mean Teacher** 生成互相监督，避免学生模型直接交叉学习导致同质化；加入 **自我纠正 (self‑rectification)** 进一步提升伪标签质量。| 强化网络多样性（异构结构、强随机增强）+ 伪标签自校正。| Cityscapes、PASCAL‑VOC 少标签设置。| 在 1%‑5% 标注下超越前沿方法 2–3% mIoU。 |

**共性与趋势**  
- **质量感知**（certainty / confidence）已成为半监督目标检测的必要补充，单纯使用置信度阈值已不足以处理定位误差。  
- **训练阶段解耦**（特征提取 vs 分类器）在类不平衡情形下显著降低伪标签噪声的负面影响。  
- **随机化与多视图一致性** 被验证为提升跨域泛化的有效手段，进一步说明 SSL 与 DG 可以自然融合。  

---

## Ⅱ. 热点方向二：**零样本 / 组合零样本推理**  

| 论文 | 关键贡献 | 方法亮点 | 实验数据 | 主要提升 |
|------|----------|----------|----------|----------|
| **[13] Hardness Sampling for Self‑Training Based Transductive Zero‑Shot Learning** | 通过 **hardness sampling** 挑选 “难” 与 “多样” 的未见类样本，以提升自训练过程的有效性。分为 **频率‑基** 与 **频率‑归一化（类先验）** 两种采样。| 将 **hardness 估计** 与 **自训练框架** 直接耦合，兼容任意归纳 ZSL 方法。| AWA2、CUB、SUN 三大 ZSL 基准。| 在 T‑ZSL 设定下相对 SOTA 提升 2–5% Top‑1。 |
| **[14] Independent Prototype Propagation for Zero‑Shot Compositionality** | 引入 **ProtoProp**：先学习属性‑独立和对象‑独立的原型，再在 **组合图** 中传播产生新属性‑对象组合原型；不依赖外部语义嵌入或层次结构。| “原型独立” 与 “图传播” 双层设计，可显式捕捉属性与对象之间的 **条件独立** 关系。| AO‑Clever 合成数据集、UT‑Zappos 实际鞋履数据集。| 在广义组合零样本任务上 **超过** 现有最佳 3–6%（相对指标）。 |

**共性与趋势**  
- 零样本学习正从 **单一类映射** 向 **属性‑对象解耦 + 组合图传播** 迁移，强调 **结构化知识**（原型、图）而非仅靠词向量。  
- **hardness‑aware 采样** 为 **自训练** 提供更具信息量的未标记样本，缓解 T‑ZSL 中“样本偏差”问题。  

---

## Ⅲ. 热点方向三：**少样本语义分割 / 元学习**  

| 论文 | 关键贡献 | 方法亮点 | 实验/数据集 | 结果 |
|------|----------|----------|-------------|------|
| **[6] Anti‑aliasing Semantic Reconstruction for Few‑Shot Semantic Segmentation** | 将少样本分割视为 **语义重建**：将基类特征转为 **基向量**，构造类级语义空间；使用 **对比损失** 强化基向量正交性，抑制语义别名。| 基向量集合 + 投影到支持向量，实现类间干扰抑制。| PASCAL‑VOC、MS‑COCO Few‑Shot 分割基准。| 在 1‑shot、5‑shot 设置下均超过 SOTA 1–2% mIoU。 |
| **[28] Prior‑Enhanced Few‑Shot Segmentation with Meta‑Prototypes** | 引入 **Meta‑Prototype**（多层次原型）并结合 **先验增强**（利用支持/查询伪标签引导特征提取），显著提升对噪声的鲁棒性。| 多原型捕获层次结构 + 先验引导的特征筛选。| PASCAL‑5ⁱ、COCO‑20ⁱ 5‑shot。| 平均 mIoU 提升 3.5–5.6%（相对）。 |
| **[20] Analysis of Vision‑based Abnormal Red Blood Cell Classification** | 将 **不平衡血细胞图像** 任务分为 **分类 + 语义分割** 两路；结合 **SMOTE** 与 **代价敏感学习** 处理类别不平衡；实验验证 SVM、TabNet、U‑Net 的效能。| 多模型对比 + 合成少数类样本 + 成本敏感损失。| 公开 RBC 数据集（高度不平衡）。| 对少数类召回率提升约 8%（相对），整体准确率 > 90%。 |

**共性与趋势**  
- **语义空间构建 + 对比学习** 成为防止 **别名**（semantic aliasing） 的核心手段。  
- **先验增强**（利用已知支撑信息）在少样本分割中显著提升对噪声的抵抗力。  
- 在医学细胞分类等高度不平衡任务中，**合成少数类** 与 **成本敏感** 仍是提升模型实用性的关键。  

---

## Ⅳ. 热点方向四：**轻量化 / 移动端部署**  

| 论文 | 关键贡献 | 方法亮点 | 实验/平台 | 结果 |
|------|----------|----------|-----------|------|
| **[7] Towards Light‑weight and Real‑time Line Segment Detection** | 设计 **Mobile LSD (M‑LSD)**，极度压缩 backbone，去除多模块线段预测；提出 **SoL** 数据增强、匹配与几何损失。| 端到端单网络，效率提升 130.5%（GPU），模型体积仅 2.5% TP‑LSD‑Lite。| 在 Android (Pixel 5) 与 iPhone (iPhone 12) 实时 56.8 / 48.6 FPS。| 首个实现移动端实时深度 LSD 的方案。 |
| **[9] A Voxel Graph CNN for Object Classification with Event Cameras** | 为 **事件相机** 设计稀疏 **Voxel‑Graph** 表示，搭建 **EV‑VGCNN**（0.84 M 参数），配合 **MFRL** 多尺度关系层。| 体素级图结构保留稀疏性 + 多尺度邻域关系学习。| N‑Caltech101、N‑Cifar10 等事件数据集。| 在参数极低的前提下取得 SOTA 分类准确率（提升约 2%）。 |
| **[34] You Only Look at One Sequence (YOLOS)** | 把 **Vision Transformer** 直接用于 2D 目标检测，仅使用 **ImageNet‑1k** 预训练，几乎不加入任何空间归纳偏置。| 纯序列‑to‑序列检测框架，模型规模从 B‑Base 到 L‑Large。| COCO 检测（Box AP 42.0 for YOLOS‑Base）。| 展示仅凭大型预训练即可实现竞争力检测，提示 **轻量化** 与 **大模型** 的潜力。 |

**共性与趋势**  
- **稀疏图结构**（Event Camera、Voxel Graph）在保持信息的同时显著削减参数，是 **高帧率传感器** 的重要配套。  
- **端到端轻量化**（M‑LSD）借助 **数据增强** 与 **几何约束** 能在移动端实现实时。  
- **Transformer‑only** 模型（YOLOS）表明，**预训练规模** 与 **轻量化网络设计** 可以在没有显式空间 inductive bias 的情况下仍实现高效检测，预示未来“**大模型 + 少调参**”的趋势。  

---

## V. 热点方向五：**跨模态音频‑视觉定位**  

| 论文 | 关键贡献 | 方法亮点 | 数据集 | 主要结果 |
|------|----------|----------|--------|----------|
| **[4] Dual Normalization Multitasking for Audio‑Visual Sounding Object Localization** | 引入 **Sounding Object** 概念，降低声源定位歧义；创建 **AVSOL‑E** 评估集；提出 **Dual Normalization Multitasking (DNM)**，联合音‑视对应 (AVC) 与事件分类任务产生统一相似度图。| 双任务、多尺度归一化共同学习音‑视对应与类别信息。| 基于 AVE 测试集手工标注的 AVSOL‑E。| 在新指标下显著超越基线（AP 提升 8–12%）。 |

**趋势**  
- 对 **声源定位** 进行 **任务级别的定义（Sounding Object）** 与 **多任务学习** 已成为提升定位精度的关键手段。  

---

## VI. 热点方向六：**点云 / 三维感知**  

| 论文 | 贡献 | 方法 | 数据集 | 关键提升 |
|------|------|------|--------|----------|
| **[9] (已列) – 事件相机点云** | 同时属于点云与稀疏图 | 见上 | 同上 | 同上 |
| **[10] VA‑GCN: A Vector Attention Graph Convolution Network for learning on Point Clouds** | 提出 **VAConv**：利用点‑间向量的仰角、方位构建注意力；双通道融合局部边缘特征与全局特征。| 多尺度并行 VAConv 构建 **VA‑GCN**。| ModelNet40、S3DIS、ShapeNet | 在 ModelNet40 上提升 2.4%（+4.2% 相对）|
| **[16] Consistent Two‑Flow Network for Tele‑Registration of Point Clouds** | 首次在 **“tele‑registration”**（几乎无重叠）场景下，用 **注册‑补全双流** 交叉学习；两流（注册‑后‑补全、补全‑后‑注册）强制一致性。| 共享形状先验网络 + 完整性约束 | 负责合成 & 实际扫描（KITTI, ModelNet 等）| 注册误差降低约 30%，补全质量提升 15% |
| **[19] DLA‑Net: Learning Dual Local Attention Features for Semantic Segmentation of Large‑Scale Building Facade Point Clouds** | 构建 **Dual Local Attention (DLA)** 模块（自注意 + attentive pooling）并加入位置编码；在新建的大规模建筑立面点云上验证。| DLA 可嵌入任意 3D 分割网络 | 自建建筑立面数据集（数万点云）| mIoU 超过 65%，高于前沿方法 4% |
| **[15] Semi‑Supervised Disparity Estimation with Deep Feature Reconstruction** | 将 **特征重建** 作为自监督信号，帮助 **DispNet** 从合成到真实域的迁移；深入分析 Photometric Loss 局限。| 双路监督：合成标注 + 未标真实特征重建 | KITTI 2015、Scene Flow
