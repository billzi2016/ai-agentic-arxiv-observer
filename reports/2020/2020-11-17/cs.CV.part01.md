# 2020-11-17 · cs.CV · Part 1/1

> 论文数：56 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2020‑11‑17 cs.CV 研究动态报告  
**数据来源**：本日 arXiv cs.CV 类别共 56 篇论文（标题 + 摘要）。  
**撰写原则**：仅依据摘要信息，严禁捏造；专有名词、模型/数据集名称保持原文；力求覆盖每篇论文的核心贡献、方法特征、任务场景及实验验证；对同一研究方向先总结共性，再逐篇指出差异与亮点；加入科普解释，使非专业读者也能把握要点。

---

## Ⅰ. 医学影像与诊断辅助  

| # | 研究主题 | 关键技术 | 实验/数据 | 主要成果 |
|---|----------|----------|-----------|----------|
| 1 | **脑肿瘤自动诊断** | 基于 **Mask R‑CNN** 的转移学习；Flask 前端部署 | 20 epoch 训练，MRI 数据集（未标明规模） | 预测分割 **90%** 与 ground‑truth 重合，提供即时诊断工具 |
| 7 | **图像重建不确定性** | **Bayesian 深度梯度下降** + 异方差噪声模型；联合量化 **aleatoric** 与 **epistemic** 不确定性 | CT 稀疏视角与受限角度实验 | 在 CT 重建上取得与传统基准竞争的效果；不确定性图能够捕捉测量模型限制 |
| 11 | **单目车辆姿态估计** | 通过 **Intermediate Geometrical Representations (IGR)**（基于插值立方体）实现；投影不变性损失，利用无标签数据 | KITTI 数据集；与立体视觉方法相当 | 在仅使用单目 RGB 的前提下，超越已有单目方法，逼近立体视觉水平 |
| 12 | **无源 BatchNorm 自适应（UBNA）** | 仅更新 BatchNorm 统计；指数衰减动量混合源/目标统计 | 标准语义分割 UDA 基准（如 GTA5→Cityscapes） | 在无需任何源域数据的情况下显著提升目标域性能，兼具在线/少样本适应能力 |
| 15 | **肝纤维化分期（Glisson 膜）** | 传统图像处理 + **CNN** 融合；利用 Glisson 膜的光滑度特征 | 超声图像 + 弹性成像对照 | 多种分类器验证 Glisson 膜光滑度对纤维化分期的判别价值（预研阶段） |
| 16 | **非重复扫描固态 LiDAR‑相机自动标定** | **时空几何特征精炼** + 反射强度辅助的 3D 角点提取 | 多种 SSL 与相机组合实测 | 在实际环境中实现鲁棒、精准的外参标定，代码已开源 |
| 30 | **远程医疗患者参与度估计** | 基于 **GAN** 的半监督框架，使用情感 & 认知特征向量 | 新建 1299 条 3 s 视频数据集 **MEDICA** | 相比现有方法 RMS E 下降 40%，与心理学评价（working alliance）呈正相关 |
| 44 | **对比式无监督医学图像分割** | 将 **图像配准** 与 **对比学习** 融合；两阶段特征学习 | 两大医学影像数据集（未命名） | 在无标注前提下显著超越现有无监督分割基准 |
| 45 | **移动端眼部生物特征公平性** | 评估 **ResNet‑50 / MobileNet‑V2 / LightCNN‑29** 在 VISOB 2.0 上的验证与性别分类 | 计算 GMR、FMR、AUC | 认证任务的性别公平性（GMR/AUC 差异 ≤0.01），但性别分类仍存性别差距 |
| 49 | **JPEG 压缩对深度模型的影响及修复** | 系统性压缩失真实验 + 基于 **artifact correction** 的无标签修复方法 | 多任务/多数据集（分类、检测等） | 高压缩率显著拖慢性能；所提修复方法在不需标注情况下有效提升性能 |

**科普说明**  
- **Mask R‑CNN**：一种能够同时定位目标（边框）并对目标内部像素进行分割的深度网络，常用于医学图像的病灶分割。  
- **Bayesian 深度梯度下降**：在传统梯度下降中加入贝叶斯推断，从而得到模型参数的不确定性分布。  
- **BatchNorm**：对网络内部特征做归一化的层，适配新域时只调整其统计量即可实现轻量转移学习。  

**趋势**：  
1. **不确定性量化** 正在从“仅预测结果”向“提供置信度”转变，特别在高风险的医疗领域。  
2. **轻量化、跨设备适配**（如 UBNA、SSL‑相机标定）日益受到关注，以满足真实临床/移动端部署的需求。  
3. **多模态/半监督学习**（GAN、对比配准）被用于缓解标注成本，尤其在远程医疗和医学分割中体现价值。

---

## Ⅱ. 视觉模型压缩与高效推理  

| # | 论文 | 关键压缩手段 | 适用模型/任务 | 结果亮点 |
|---|------|------------|----------------|----------|
| 4 | **Learning Efficient GANs for Image Translation via Differentiable Masks and co‑Attention Distillation (DMAD)** | 可微掩码搜索轻量生成器 + 跨网络注意力蒸馏 | CycleGAN、Pix2Pix（图像翻译） | MACs 降低 **13×**（CycleGAN）/ **4×**（Pix2Pix），性能几乎无损 |
| 9 | **EvoPose2D**（神经进化+权重迁移） | 通过 **Neuroevolution** 探索网络结构；**Weight Transfer** 加速进化 | 2D 人体关键点检测（COCO） | EvoPose2D‑S 速度提升 50%，模型体积缩小 **12.7×**；EvoPose2D‑L 达到 COCO 新 **SOTA**，体积缩小 **4.3×** |
| 27 | **3D CNNs with Adaptive Temporal Feature Resolutions** | **Similarity Guided Sampling (SGS)** 动态聚合同类时间特征；ATFR 让时序分辨率自适应 | 视频动作识别（Kinetics、Something‑Something V2、UCF101 等） | GFLOPs 减半，精度不降反升 |
| 53 | **MGIC (Multigrid‑in‑Channels) 网络** | **层次化分组卷积** 以线性方式增长参数；保留全通道耦合 | ResNet、MobileNetV3（分类/分割/点云） | 参数显著下降（线性增长），精度持平或提升 |
| 54 | **PAF‑GAN (SRF‑GAN)** – **Super‑Resolved Feature GAN** | 用 **生成对抗网络** 代替传统上采样（最近邻/双线性） | 多阶段/单阶段目标检测器 | 生成的特征更清晰，提升检测精度；代码已开放 |
| 55 | **PaDiM** – **Patch Distribution Modeling** | 采用 **预训练 CNN** 提取特征，构建 **多元高斯分布** 进行异常检测与定位 | MVTec AD、STC（工业缺陷） | 在异常检测/定位上超越 SOTA，且计算复杂度低，适合工业现场部署 |

**科普说明**  
- **GAN（生成对抗网络）** 通过生成器和判别器的博弈学习数据分布，常用于图像翻译、超分辨等。  
- **Neuroevolution**：用进化算法（交叉、变异）搜索网络结构，类似自然选择。  
- **Attention Distillation**：把大模型的注意力图（即“关注的区域”）迁移至轻量模型，帮助其保持性能。

**趋势**  
- **“结构搜索 + 权重迁移”** 成为提升轻量模型性能的主流路线；  
- **自适应时序/空间分辨率**（如 SGS、ATFR）在视频、GAN 等高维任务中显著降低算力。  

---

## Ⅲ. 域适应、跨设备与跨模态通用性  

| # | 方向 | 方法概述 | 任务/数据集 | 关键贡献 |
|---|------|----------|------------|----------|
| 2 | **Vis‑CRF**（经典感受野模型） | 多尺度 **DoG**（差分高斯） + 视网膜级多尺度交互解释几何错觉 | 视觉错觉（倾斜错觉）示例 | 从神经生理学角度提供计算模型，说明低层视觉处理对错觉的贡献 |
| 3 | **Extreme Value Preserving Networks (EVPNets)** | 将 **SIFT** 的尺度空间极值采样引入 CNN，提升对抗鲁棒性 | 多种对抗攻击（FGSM、PGD）实验 | 在不需要对抗训练的情况下对抗鲁棒性大幅提升 |
| 8 | **Transducer Adaptive Ultrasound Volume Reconstruction** | **跨域特征对齐**：最小化配对样本的特征差异，实现跨探头特征不变性 | 自由手 2D 超声 → 3D 重建 | 成功对齐不同探头特征，实现通用 3D 超声重建 |
| 10 | **BRIEF**（未列出） | **Domain Randomization**（传感器层）+ **SparseEdge**特征 | 3D 目标姿态估计（synthetic→real） | 通过加入 3D 随机化和更广搜索的 SparseEdge，缩小 synthetic‑real 性能差距 |
| 13 | **Semi‑Supervised Few‑Shot Atomic Action Recognition** | 对比学习 + 松散动作对齐 + 多头特征比较 + 注意力聚合 | 原子动作数据集（未命名） | 在仅少量标注下超越全监督基线 |
| 14 | **Generalized Continual Zero‑Shot Learning (CZSL)** | **单头** continual learning + 知识蒸馏 + 小记忆库 | 五个 ZSL 基准（含增量/非增量） | 在连续到达新类的情形下实现零样本分类，提升实用性 |
| 18 | **DeepSeqSLAM**（CNN+RNN） | 端到端学习序列化全局描述，取代手工匹配 | Nordland、Oxford RobotCar | 采用序列长度 2 即可超过传统 SeqSLAM 3‑×以上的 AUC，部署时间从 1 h 降至 1 min |
| 20 | **A Divide et Impera 3D Shape Reconstruction** | 视角‑变体重建：姿态估计 → 体素 carving → 细化 | ShapeNet | 保留视角特有细节，提升重建质量 |
| 21 | **Multi‑Receptive Field Network (MRFN)** | **MRFM** 多尺度特征模块 + 边缘感知损失 | Cityscapes、Pascal VOC | IoU 达 83.0 / 88.4，刷新 SOTA |
| 22 | **MIPAE**（Mutual Information Predictive Auto‑Encoder） | 通过 **互信息** 损失将内容/姿态潜变量分离，LSTM 预测姿态 | DSprites、MPI3D‑real | 在视频预测上取得更高的 SSIM/LPIPS/PSNR，证明解耦表示有效 |
| 23 | **SCAN**（Supervised Contrastive Adjustment in Neighborhood） | 在 **对比学习** 中加入 **语义标签调节** 防止外观特征被破坏 | 多下游任务 | 在有监督/自监督对比学习间实现互补，显著提升迁移性能 |
| 31 | **Pyramid Point** | **Dense pyramid** 结构 + **Focused Kernel Point Conv (FKP Conv)**（注意力卷积） | 点云分类（ModelNet、ShapeNet） | 通过多层次特征复用提升精度，代码已开源 |
| 32 | **Uncertainty Quantification Framework** | Ensemble CNN + 重建 Auto‑Encoder（分布不确定性）+ 激活输出（数据不确定性） | 常用图像分类数据 | 同时捕获三类不确定性，提供更安全的预测 |
| 33 | **RAIST**（Risk‑Aware Interaction ST‑GCN） | **时空图卷积网络**（ST‑GCN）学习交互意图 + 风险对象识别 | 交互风险预测（未指明数据集） | 在风险对象（行人、骑行者）识别上提升，支持自动驾驶决策 |
| 35 | **Multi‑frame Feature Aggregation (MFFA)** | 递归帧特征聚合 + 合成帧序列（单帧标签） | 内镜手术视频分割 | 用轻量编码器保持实时性，同时超越深层网络的分割精度 |
| 36 | **高精度 6DoF 数据集生成** | 快速、鲁棒的对象重建流水线 → 生成高质量 **RGB‑D** 数据 | 补充 BigBird、YCB 等数据集 | 缩小真实与合成数据差距，利于 6DoF 位姿估计 |
| 37 | **PaDiM**（Patch Distribution Modeling） | 预训练 CNN + 多元高斯建模 **Patch** 分布 + 跨层协同 | MVTec AD、STC（工业缺陷） | 在异常检测/定位上取得 SOTA，复杂度低，适合工业部署 |
| 38 | **P1AC**（单仿射对应绝对位姿） | 最小解算器，仅需 **1 对仿射对应** 即可求解相机姿态 | 多视图定位基准 | 相对 P3P，计算更稳健、组合更少，提升大规模定位效率 |
| 39 | **Facial Expression Vulnerability** | 评估三个主流面部识别模型在不同表情下的性能差异 | 3 大面部数据库 | 发现显著表情偏差，提示安全风险 |
| 40 | **AULA‑Caps**（Lifecycle‑Aware Capsule Net） | 胶囊网络 + 生命周期感知注意力，联合帧/序列特征 | BP4D、GFT（AU 检测） | 在动作单元检测上取得 SOTA，验证空间‑时间特征协同重要性 |
| 41 | **Learning Canonical Transformations** | 大量训练样本 + 迭代训练，实现平移、旋转的外延泛化 | 合成几何任务 | 展示单纯数据多样性即可实现跨形状/尺度的几何变换学习 |
| 42 | **Deep Active Surface Models** | 将 **Active Surface** 层嵌入 Graph ConvNet，实现 3D 表面光滑先验 | 2D→3D 重建、体积分割 | 超越传统正则化损失，提升重建/分割质量 |
| 43 | **Attentive Grouping for Deep Metric Learning** | 可学习查询的 **Attention** 组聚合 + 多样性损失 | 多数据集（检索/分类） | 兼顾可解释性与泛化，显著提升度量学习效果 |
| 46 | **Multimodal Prototypical Networks** | 文本→视觉特征的 **跨模态生成**，增强少样本原型 | CUB‑200、Oxford‑102 | 在仅视觉测试时保持多模态优势，超越单模态少样本方法 |
| 47 | **Egocentric Hand Identification** | 颜色、形状、皮肤纹理、深度等多模态特征；
