# 2021-07-27 · cs.CV · Part 1/1

> 论文数：49 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑07‑27 cs.CV 每日研究动态报告  
（共 49 篇论文，包含标题与摘要）  

---

## 一、全局热点概览  

| 热点方向 | 代表性论文（序号） | 核心趋势 |
|----------|-------------------|----------|
| **深度感知 & 3D 结构重建** | 1（BridgeNet）·2（DISP6D）·14（SFA）·19（MKConv）·25（DV‑Det）·44（DCL）·47（PlaneTR） | 多模态信息（RGB‑D、RGB‑2D）联动；**任务联合学习**（深度超分 + 单目估计）；**显式几何约束**（姿态/平面/点云）；**轻量化卷积/Transformer** 替代传统 voxel‑based 方法。 |
| **视频时序理解 & 动作定位** | 4（MAMP）·8（CO₂‑Net）·12（TCANet）·22（Vision‑Guided Forecasting）·27（嵌入式动作/意图识别）·30（mLTSF‑Net）·38（Take‑over Time）·39（ContextLoc）·41（True Zero‑Shot Split） | **自监督** 与 **弱监督** 成为主流；利用 **记忆库**、**跨模态注意**、**局部‑全局上下文** 对快运动和长时依赖进行建模；对 **跨类别/跨域** 的零/少样本动作定位提出更严苛评估。 |
| **异常 / 离群检测** | 5（CFLOW‑AD）·15（MCOD）·29（Discriminative‑Generative）·31（GainTuning） | **条件正则化流**、**记忆‑对比学习**、**生成‑判别混合** 皆在提升 **特征判别性** 与 **实时性**；自适应增益调节让已训练好的噪声模型在新场景下快速恢复。 |
| **域自适应 & 源数据缺失** | 7（Nearest‑Neighbour Deep Clustering）·14（SFA）·35（Coarse‑to‑Fine ASNet）·41（TruZe Split） | 当 **源数据不可见** 时，**几何/邻域约束** 与 **层次式对抗学习** 成为关键；同時对 **零‑样本评估协议** 进行纠偏，提升结果可信度。 |
| **轻量化 / 实时部署** | 20（Adaptive Boundary Proposal）·24（Dynamic/Static Fusion）·25（DV‑Det）·34（UGV‑KPNet）·42（MixFaceNets）·48（YOLOX streaming）·49（AASeg） | 通过 **动态体素化、图卷积‑RNN、混合深度卷积** 等设计，模型 FLOPs < 1 G 且 **FPS ≥ 30**，已在 **自动驾驶、机器人、嵌入式平台** 中落地。 |
| **多模态融合 & 隐私保护** | 21（SSAN）·22（Vision‑Guided Forecasting）·23（Homomorphic‑Encryption Indexing）·40（Physiologically‑Adapted Arousal）·43（Detection‑Free HOI） | **文本‑图像、视觉‑传感、音频‑视频‑文本** 跨域特征通过 **注意力、对齐、加密** 统一表示，实现 **跨任务迁移** 与 **数据安全**。 |
| **记忆 / 对比 / 增强学习新范式** | 6（MIM‑Net）·18（COIL）·17（Greedy Gradient Ensemble）·31（GainTuning）·46（Two‑Tail Uncertainty） | **显式记忆库、跨任务记忆、对比学习、增广‑干预** 正在取代传统大规模标注，提升 **鲁棒性** 与 **可解释性**。 |

> **整体趋势**：  
> 1. **多任务共同学习**（如深度图超分 + 单目深度）正被用来克服模态差异。  
> 2. **自监督/弱监督** 方案凭借 **帧重建、运动感知** 等任务实现 **标注成本零**，并在公开数据集上逼近监督上限。  
> 3. **轻量化 + 实时** 成为工业落地的硬性需求，驱动 **动态体素化、混合卷积、稀疏注意** 等创新。  
> 4. **隐私保护与跨模态对齐**（同态加密、CLIP‑HOI）为 AI 在医疗、安防等高敏感场景打开新路径。  

---

## 二、代表性工作细分与核心贡献  

### 2.1 深度感知与 3D 结构重建  

| 论文 | 任务 | 关键创新 | 实验亮点 |
|------|------|----------|----------|
| **[1] BridgeNet** | 深度图超分辨率 + 单目深度估计 | *双桥接*（High‑Frequency Attention Bridge、Content Guidance Bridge）实现 **任务交叉引导**，无额外监督标签 | 在 NYU、KITTI 等基准上取得 **竞争性能**，代码已公开 |
| **[2] DISP6D** | RGB‑图像 6D 姿态估计（可扩展） | **形状‑姿态解耦** 的隐式潜空间；形状子空间通过 **对比度量学习**，姿态子空间通过 **canonical rotation 检索**；针对对称性生成 **shape‑dependent pose codebooks** | 两大基准（纹理‑少 CAD 与日常类）均刷新 **SOTA**，展示跨类可扩展性 |
| **[14] SFA** | 检测 Transformer 的跨域适应 | **序列特征对齐**：Domain Query‑Based Feature Alignment (DQFA) 与 Token‑wise Alignment (TDA) + **二部匹配一致性 loss** | 在 **Cityscapes→FoggyCityscapes**、**Sim10k→Cityscapes** 等三套基准上超越现有 **DA‑DETR** 方法 |
| **[19] MKConv** | 点云卷积 | 将点特征 **从 1D 向量映射到多维矩阵**，先激活空间维度再做离散卷积；加入 **Multidimensional Local Attention (MLA)** | 在 **ModelNet40、ShapeNetPart、S3DIS** 上取得 **显著提升**，且无需体素化导致的信息损失 |
| **[25] DV‑Det** | 3D 点云目标检测（效率） | **动态体素化**：在局部尺度上即时 voxel，保持几何细节；配合 **网格化下采样** 与 **CUDA 优化** | KITTI 实时 75 FPS，Waymo 25 FPS，精度保持在 SOTA 之上 |
| **[44] DCL** | 未配对深度合成 | **差分对比学习** 强化几何一致性，使合成深度在 **几何推理任务**（如点云配准、姿态估计）上直接提升 | 在 **ScanNet、NYUv2** 等多任务上，使用合成深度训练的模型可超越 **全真实深度** 的基准 |
| **[47] PlaneTR** | 单张图像平面检测与恢复 | 将 **线段结构** 编码为序列，使用 **结构引导 Transformer 解码器** 同时预测平面实例；像素级嵌入实现 **实例分割** | 在 **ScanNet、NYUv2** 上取得 **SOTA**，展示了 Transformer 在几何结构推理的潜力 |

### 2.2 视频时序理解与动作定位  

| 论文 | 任务 | 创新点 | 结果 |
|------|------|--------|------|
| **[4] MAMP** | 自监督视频对象分割 | **Motion‑Aware Mask Propagation**：帧重建训练 → 高分辨率特征记忆库 → **运动感知匹配** 处理快动与长时匹配 | 在 **DAVIS‑2017** 提升 **+4.2 % mJ&F**，在 **YouTube‑VOS unseen** +4.85 %，与多数监督方法持平 |
| **[8] CO₂‑Net** | 弱监督时序动作定位 | **跨模态共识模块 (CCM)**：跨模态注意过滤冗余信息 + **相互学习** 让两个 CCM 互为伪标签 | 在 **THUMOS14、ActivityNet1.2** 达到 **SOTA** |
| **[12] TCANet（HACS Challenge）** | 有监督 & 弱监督时序动作定位 | **Temporal Context Aggregation Network** 聚合局部‑全局上下文；**外‑内对比 (OIC) 损失** 进行边界回归；从 **trimmed → untrimmed** 迁移知识 | 在挑战赛 **Supervised mAP 39.91%**、**Weak 29.78%** 位列前列 |
| **[22] Vision‑Guided Forecasting** | 多视角车辆状态多步预测 | **3D Conv + 1D Conv** 融合前视视频与 **速度/转向轨迹**；3 种端到端架构 | 在 **Comma2k19**、**Udacity** 上错误率分别降至 **56.6%**、**66.9%**（相对传统） |
| **[27] Real‑Time Activity & Intention Recognition** | 嵌入式人类意图识别 | 仅使用 **AlexNet** 单流网络 + **时空特征融合**；在 **ZCU102** FPGA 上 **120 fps**、精度 **98.78%** | 迁移至 **HMDB‑51、KTH、Weizmann** 仍保持高性能 |
| **[30] mLTSF‑Net** | 连续手语识别 | **多尺度局部‑时序相似度** 选邻帧 → **位置感知卷积** → **内容依赖聚合** | 在 **RWTH‑PHOENIX‑Weather 2014** 达到 **竞争 SOTA** |
| **[38] Take‑over Time Prediction** | 驾驶员接管时机建模 | **数据增强+多模态特征**（面部、手部、脚部、上身）+ **序列模型**；对比 **特征组** 与 **网络结构** 的消融 | 在真实数据上实现 **无延迟** 连续预测，显著优于原始数据训练 |
| **[39] ContextLoc** | 时序动作定位（两阶段） | **L‑Net**（局部检索）+ **G‑Net**（全局高层）+ **P‑Net**（提案间关系）＋ **上下文适配模块** | 在 **THUMOS14**、**ActivityNet v1.3** 分别获 **54.3%**、**56.01%**（tIoU@0.5），超越前沿 |
| **[41] True Zero‑Shot Action Split** | 零样本动作识别评估 | **全新划分 (TruZe)** 确保 **未出现** 的类不在预训练数据中；提供 **Zero‑Shot / Generalized Zero‑
