# 2023-09-19 · cs.CV · Part 1/1

> 论文数：66 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑09‑19 计算机视觉（cs.CV）每日研究动态报告  
**共收录 66 篇论文（第 1/1 部分），涵盖语义分割、三维感知、生成模型、对抗安全、跨模态学习、少样本/无标签学习等多个热点方向。**  

下面按研究主题对这些工作进行系统梳理，既保留所有专有名词、模型、数据集名称，又力求让非专业读者能够快速把握每篇论文的核心贡献、方法特点、实验场景以及可能的产业化意义。

---

## Ⅰ. 语义分割与注意力机制：从通用到医学专用的多层次探索  

| # | 研究主题 | 关键方法 | 任务/数据集 | 主要贡献 |
|---|----------|----------|------------|----------|
| **1** | **注意力网络的工程化评估** | 系统性实验对比多种 **Attention‑based Decoders**（如 Transformer、SE、Non‑Local 等），统一 FLOPs 与显存计量方式，提出 **适用场景划分**（实时嵌入、细粒度分割、大类别不平衡等） | 多个公共语义分割基准（Cityscapes、ADE20K 等） | 首次从计算复杂度角度给出 **“何时该用注意力、何时该舍弃”** 的实践指南，为工业落地提供可靠依据。 |
| **31** | **实时分割的双路融合** | **Spatial‑Assistant Encoder‑Decoder Network (SANet)**：保留 Encoder‑Decoder 主干、在 Encoder 中部加入 **Atrous Convolution 分支**，末端增设 **Asymmetric Pooling Pyramid (APPPM)**，解码器采用 **Hybrid Attention (SAD)** 兼顾横纵方向注意力 | Cityscapes（78.4% mIoU, 65.1 FPS） & CamVid（78.8% mIoU, 147 FPS）| 在 **单卡 RTX 2080Ti** 上实现 **实时+高精度** 的平衡，适合车端部署。 |
| **33** | **边缘感知的多尺度聚合** | **EFA‑Net**：<br>• **Edge‑aware Guidance Module (EGM)** 融合低层边缘与高层语义；<br>• **Scale‑aware Convolution Module (SCM)** 使用不同膨胀率捕获尺度变化；<br>• **Cross‑level Fusion Module (CFM)** 进行局部‑全局特征融合 | 五个结肠镜公开数据集（CVC‑ClinicDB、CVC‑ColonDB 等）| 在 **细小、模糊的息肉边界** 场景取得 **SOTA**，验证了 **边缘信息在医学分割中的关键作用**。 |
| **2** | **多层特征融合 + 注意力的息肉分割** | **MLFF‑Net** 由 **Multi‑scale Attention Module (MAM)**、**High‑level Feature Enhancement Module (HFEM)**、**Global Attention Module (GAM)** 组成，实现 **浅层细节捕获 + 深层语义强化 + 全局依赖建模** | 五个公开息肉数据集（包括 Kvasir‑SEG）| 对比 SOTA（如 PraNet）在 **Dice/IoU** 上提升 2‑3% ，且在 **跨医院、跨设备** 场景表现更稳健。 |
| **5** | **源‑自由医学图像域适应** | **UPL‑SFDA**：<br>• **Target Domain Growing (TDG)** 多头扰动产生多样预测；<br>• **Uncertainty‑aware Pseudo‑Label** 依据多头一致性筛选可靠标签；<br>• **Twice Forward‑pass Supervision (TFS)** 交叉监督；<br>• **Entropy Minimization** 正则化 | 多中心心脏 MRI、胎儿脑 MRI、胎儿组织 3D 数据 | 相比基线提升 **5‑7% Dice**，首次在 **无源数据、仅目标域** 条件下实现稳健适应。 |
| **24** | **全自动 3D 人脸标记 & 分割** | 两阶段 **DiffusionNet**（基于扩散模型的点云网络） + 经典分割后处理 | 2897 张 3D 面部照片 | 平均误差 **1.69 mm**，接近人工标注的 **1.31 mm**，实现 **大规模、低成本** 的面部解剖量化。 |
| **30** | **无监督关节点发现** | **Consistency‑Guided Bottleneck (CGB)**：利用伪标签间的 **Landmark Consistency** 生成自适应热图；核心是 **不确定性调制** 与 **结构约束** | 人脸（MAFL、AFLW）、猫、鞋子等 5 大数据集 | 在 **无标注** 情况下超过所有现有 SOTA，表明 **一致性信号可替代人工标注**。 |
| **25** | **自动泊车线标记** | **LineMarkNet**：四路环视摄像头 → **BEV 融合** → **Graph Transformer** 加强层级图推理 → **中心检测 + 参数化（截距‑斜率）** | 自建大型泊车线数据集 | 在 Qualcomm 820A 上实现 **实时（>30 FPS）** 且误差 < 0.5 pixel，适配 **低算力车载平台**。 |
| **10** | **路面场景解析（含道路缺陷）** | **RoadFormer**：双流 **Transformer** 编码器（RGB + 法向图） → **异构特征协同块** → 多尺度 **Pixel Decoder** + **Transformer Decoder** | 新建 **SYN‑UDTIRI**（10k+ 图像）及 KITTI‑road、Cityscapes、ORFD | 在 KITTI‑road 基准 **排名第一**，首次在单一网络中兼顾 **可行驶空间 + 各类道路缺陷**，对自动驾驶安全感知有直接价值。 |
| **29** | **实例分割的空间不确定性估计** | 采用 **Monte‑Carlo Dropout** 与 **Deep Ensemble** 生成多样预测，后聚类计算 **空间 certainty** + **fractional certainty**；实验发现 **两者联合** 能显著提升标定度 | 医学细胞图像 + COCO‑style 实例分割 | 为 **高风险医疗与自动驾驶** 场景提供 **可信度评估**，可直接与后端决策模块对接。 |
| **4** | **图像篡改定位的可转移对抗攻击** | 基于 **优化/梯度** 的 **白盒/黑盒** 攻击：逆向梯度传播 + 适应性扰动；黑盒利用 **对抗样本可转移性** | 多种公开篡改定位算法 | 成功降低定位准确率 **>30%**，且保持 **高视觉质量**，提醒后续模型需要 **鲁棒性防御**。 |
| **40** | **针对不确定性量化的对抗攻击** | 设计 **威胁模型** 与 **四种攻击策略**（针对分类与分割的 UQ 方法），比较 **Confidence‑Based** 与 **Uncertainty‑Based** 防御的差异 | CIFAR‑10、Cityscapes 等 | 证明 **仅靠 UQ 抵御攻击不足**，需结合 **对抗训练或防御机制**。 |

### 小结  
- **注意力机制**已从 **“提升精度”** 转向 **“选择合适的注意力结构与复杂度”**（论文 [1]）。  
- 医学分割中 **多尺度/全局/不确定性** 仍是提升泛化的关键（[2]、[5]、[33]、[24]）。  
- 实时车端需求推动 **轻量化 Transformer + 确切特征融合**（[10]、[31]、[25]）。  
- 对 **模型可信度**（不确定性、伪标签）和 **安全性**（对抗攻击） 的系统评估正成为评测新标准。

---

## Ⅱ. 三维感知、点云与 LiDAR：从异常检测到大规模预训练  

| # | 方法 | 亮点 | 任务/数据集 | 结果 |
|---|------|------|------------|------|
| **3** | **LiON**（Learning Point‑wise Abstaining Penalty） | 通过 **Selective Classification** 学习点级“放弃”惩罚；创新 **多因子合成 outlier**（类别、采样模式、尺寸） | SemanticKITTI、nuScenes | 在 **LiDAR outlier detection** 上刷新 SOTA，显著提升 **Precision/Recall**。 |
| **19** | **AdaptPoint**（Sample‑adaptive Augmentation） | **Deformation Controller + Mask Controller** 根据点云结构自适应生成腐蚀/噪声；引入 **感知‑引导反馈** 控制难度；发布 **ScanObjectNN‑C**（更贴近真实） | ModelNet‑C、ShapeNet‑C、ScanObjectNN‑C | 在所有腐蚀基准上实现 **SOTA**，证实 **样本‑自适应增强** 对鲁棒性提升显著。 |
| **34** | **SPOT**（Scalable Pre‑training via Occupancy Prediction） | 首次证明 **占用预测** 能作为通用 3D 表示学习任务；提供 **Beam Re‑sampling** 与 **类别平衡** 解决不同 LiDAR 传感器差异；预训练规模呈 **线性提升** | 多个 LiDAR 公共数据集（Waymo、nuScenes、KITTI） | 迁移到下游任务（检测、分割）时 **全指标提升 2‑5%**，且可直接使用 **未标记点云**。 |
| **7** | **POP3D**（单图 360° 重建） | 结合 **单目深度/法线预测 + Space Carving + 大规模生成模型 + Neural Implicit Surface** 四大模块，实现 **任意类别的全景 3D 重建** | In‑the‑wild 单幅图片 | 在 **ShapeNet‑Views** 等基准上比同类方法 **提升 10%+**，展示 **跨类别通用性**。 |
| **9** | **LoD‑NeuS**（Level‑of‑Detail Neural Implicit Surfaces） | 多尺度 **Tri‑Plane** 表示捕获 **SDF** 与 **Radiance** 的 LoD；**误差引导采样** 优化细节提升；实现 **抗锯齿** 渲染 | 多视图重建基准（DTU、BlendedMVS） | 生成的表面在 **细节恢复** 与 **渲染质量** 上均优于原 NeuS、VolSDF。 |
| **46** | **跨模态跨域 3D 分割** | 通过 **图像‑点云特征对齐**（视觉‑几何一致性）实现 **无标签点云分割**；利用 **KITTI360**、**GTA5** 作为 2D 源 | SemanticKITTI（无 3D 标注） | 超越所有现有 **unsupervised/weakly‑supervised** 方法，说明 **2D → 3D 知识迁移** 的可行性。 |

### 小结  
- **异常检测**、**自适应增强** 与 **占用预测** 已形成三条相互补充的技术路线，分别针对 **可靠性**、**鲁棒性** 与 **数据稀缺** 三大痛点。  
- **神经隐式表示**（NeRF、NeuS）与 **传统几何方法**（Space Carving）在 **单视图全景重建** 方面实现了显著融合，预示 **“一张图生成完整 3D 世界”** 正逐步走向实用。

---

## Ⅲ. 生成模型·扩散模型：从加速到高保真恢复  

| # | 方法 | 关键技术 | 应用/数据集 | 主要成果 |
|---|------|----------|------------|----------|
| **20** | **AutoDiffusion** | **Training‑free** 进化搜索：统一搜索空间（时间步 + 网络结构） → 用 **FID** 评估快速筛选 | 多种 Diffusion 模型（DDPM、DDIM）| 仅 **4 步** 便可在 ImageNet‑64 达 **17.86 FID**（相当于 DDIM 138.66），实现 **极致加速**。 |
| **60** | **PGDiff**（Partial Guidance Diffusion） | 将 **结构**、**颜色统计** 等高质量属性作为 **软约束** 注入逆扩散过程；可组合多任务指导 | 图像恢复（去噪、超分、去雨等）| 超越所有基于 **固定降解模型** 的扩散恢复，且在 **复合任务**（如去噪+去雨）上表现一致。 |
| **53** | **RnG**（Reconstruct‑and‑Generate Diffusion） | 两阶段：① **重建网络** 提供低频基准 → ② **Diffusion** 负责高频细节；加入 **自适应步数控制** 避免噪声过度生成 | 合成 & 真实噪声去噪数据集 | 在 PSNR/LPIPS 上均优于纯监督网络和纯扩散方法，实现 **感知‑失真平衡**。 |
| **38** | **Forgedit**（Text‑Guided Image Editing） | **Vision‑Language joint optimization** + **向量投影** 让编辑强度与身份保持分离；提出 **UNet 编码器‑解码器功能分离** 与 **忘记机制** 防止过拟合 | 基于 Stable Diffusion，评测 TEdBench | 在 **CLIP 分数** 与 **LPIPS** 上超越 Imagic+Imagen，编辑速度 **30 s** 完成一次。 |
| **49** | **Locally Stylized NeRF** | 利用 **Hash‑grid** 编码实现外观/几何分离；通过 **分割+二部匹配** 建立 **局部区域对应**；仅优化外观分支 | 多场景 NeRF 数据（Synthetic、Real） | 具备 **区域可控的风格迁移**，且保留原有视角一致性。 |
| **50** | **ReShader**（View‑Dependent Highlights） | 将 **重新着色（reshading）** 与 **像素迁移** 两步解耦；训练 **reshading 网络** 生成新视角下的光照图 | 多真实场景
