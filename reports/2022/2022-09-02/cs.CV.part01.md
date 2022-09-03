# 2022-09-02 · cs.CV · Part 1/1

> 论文数：30 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑09‑02 cs.CV 每日研究动态报告  

**报告说明**  
- 本报告全部基于 30 篇论文的标题与摘要，未进行任何推断或编造。  
- 为方便非专业读者理解，文中对技术要点作了通俗解释。  
- 所有模型、数据集、方法名称均保留原英文形式。  
- 报告结构化为 **热点方向 → 代表性工作 → 新颖方法 → 值得关注的趋势**，并在每一方向下分别概述涉及的论文，指出共性与差异。  

---

## 1. 视频、时序与自监督表征学习  

### 1.1 热点方向  
在视频理解与医学影像序列分析中，**对比学习（contrastive learning）** 与 **自监督学习（self‑supervised learning）** 越来越多地被用于挖掘时间信息、提升跨帧特征一致性。当前趋势是 **动态负样本采样**（curriculum）或 **长短期依赖建模**，使得模型在训练早期能够快速收敛，在后期通过更难的正样本提升表征的区分度。

### 1.2 代表性工作  

| 编号 | 论文 | 核心贡献 | 关键实验/数据集 |
|------|------|----------|----------------|
| **[1]** | *Temporal Contrastive Learning with Curriculum*（ConCur） | 将**Curriculum Learning** 融入对比学习：训练初期使用“容易”正样本（相邻且语义相近的片段），后期逐步增加时间跨度，采样更难的正样本；另外加入**预测时间距离**的辅助任务提升上下文感知。 | 在 **UCF101、HMDB51** 上实现 SOTA，在**视频动作识别**与**视频检索**两项基准均获最高分；同时考察了 **R(2+1)D** 与 **C3D** 两种编码器以及 **Kinetics‑400/200** 预训练的影响。 |
| **[10]** | *Detection of diabetic retinopathy using longitudinal self‑supervised learning* | 利用**长程自监督学习（Longitudinal SSL）** 把连续两次眼底彩照视为前后关系的预训练任务，使特征能够捕捉病变进展；在 DR 早期筛查数据上把 **AUC** 从 0.875（从零开始训练）提升至 **0.96**。 | 采用 **ResNet‑like** 编码器，冻结 SSL 权重后进行早期融合，显著提升对 DR 轻度变化的检测能力。 |
| **[8]** | *Mapping the ocular surface from monocular videos with an application to dry eye disease grading* | 用**无监督图像‑到‑深度学习**对单目视频进行3‑D 眼表追踪并在此基础上进行**干眼（DED）**严重度分类；借助 **语义分割 + 球面拟合** 约束，提高姿态估计精度，追踪误差仅为图像宽度的 **0.48%**，分类 AUC 提升 **0.20**。 | 采用联合 CNN 多损失结构，首次利用单目视频对 DED 进行量化评估。 |

### 1.3 新颖方法  

- **Curriculum 采样**（ConCur）实现了对比学习的“由易到难”，对应于人类学习的渐进式难度提升。  
- **时序距离预测**（ConCur）是一个 **auxiliary regression** 任务，帮助模型学习时间尺度信息。  
- **Longitudinal SSL**（[10]）把“时间”直接嵌入预训练目标，使模型在无标签的情况下仍能感知疾病的渐进趋势。  
- **Joint CNN + 结构先验**（[8]）结合了 **语义分割**（眼部结构）与 **球面几何约束**，在单目视频中实现了高精度的 3‑D 对齐。

### 1.4 值得关注的趋势  

1. **从帧级对比向序列级对比迁移**——正样本的时间跨度和语义差异将成为对比学习的核心调节手段。  
2. **自监督任务的医学定制化**——如长期随访的图像配对、眼表运动捕捉等，更贴合临床需求。  
3. **辅助任务（距离预测、结构约束）** 的加入显著提升表征的可解释性和鲁棒性，预计将在更多时序医学影像任务中推广。

---

## 2. 医学影像特征学习与诊断  

### 2.1 热点方向  
**眼科影像**（视网膜、眼表）与 **指纹/药品识别** 等场景对 **噪声、伪影、跨域差异** 的容忍度极低。当前研究聚焦在 **无监督/自监督特征提取**、**对抗伪影的鲁棒学习** 与 **跨模态匹配**。

### 2.2 代表性工作  

| 编号 | 论文 | 核心技术 | 评估任务 |
|------|------|----------|----------|
| **[2]** | *Artifact‑Tolerant Clustering‑Guided Contrastive Embedding Learning for Ophthalmic Images*（EyeLearn） | **Artifact correction module** + **Clustering‑guided contrastive learning**：在训练中自动纠正伪影并依据动态聚类产生正/负样本。 | 在真实 **青光眼患者** 数据集上用于 **视野预测** 与 **青光眼检测**，显著优于 SOTA。 |
| **[9]** | *Instance‑Dependent Noisy Label Learning via Graphical Modelling*（InstanceGM） | **连续 Bernoulli** 生成模型 + **最先进的噪声标签判别器**，专门针对**实例相关噪声（IDN）**。 | 在合成和真实 IDN 数据集上取得更高准确率，证明对医学图像标注噪声的有效缓解。 |
| **[15]** | *Distilling Facial Knowledge With Teacher‑Tasks*（Seg‑Distilled‑ID） | 将 **语义分割特征** 作为 **教师任务** 蒸馏给人脸识别网络（MobileNet 编码器），提升姿态不变性。 | 在含大幅头部姿态变化的数据集上实现 **99.9%** 测试准确率，仅用 **1/10** 参数量相较于 ResNet‑101。 |
| **[19]** | *A Novel Approach for Pill‑Prescription Matching with GNN Assistance and Contrastive Learning*（PIMA） | 使用 **Graph Neural Network** 捕捉处方文本框之间的空间关联；配合 **对比学习** 学习药片图像与文字的跨模态相似度。 | 在自建真实世界数据集上把匹配准确率从 **19.09%** 提升至 **46.95%**。 |

### 2.3 新颖方法比较  

- **EyeLearn**（[2]）通过 **artifact correction** 强化了对图像瑕疵的容忍，其聚类驱动的对比学习使得同类/异类图像的特征距离更具语义意义。  
- **InstanceGM**（[9]）则从 **统计图模型** 的角度出发，用 **continuous Bernoulli** 直接对噪声标签做生成式建模，针对 **实例依赖噪声**（即标注错误与图像内容相关）提供了解决方案。  
- **Seg‑Distilled‑ID**（[15]）展示了 **跨任务蒸馏** 的潜力：把语义分割的空间理解迁移到人脸识别，使得模型在极端姿态下仍保持高精度。  
- **PIMA** 把 **GNN** 用于文本框之间的空间关系建模，再结合 **跨模态对比学习**，实现了药片‑处方匹配的显著提升。

### 2.4 值得关注的趋势  

1. **从单一视觉特征向跨模态、跨任务融合转变**（如 GNN + 对比学习、分割蒸馏）。  
2. **对噪声/伪影的主动建模**：无论是 artifact‑tolerant 学习还是实例依赖噪声建模，都在提升医学 AI 的实用性。  
3. **轻量化蒸馏**（MobileNet + Seg‑Distilled）显示了在资源受限环境（如移动端、边缘设备）部署医学 AI 的可行路径。  

---

## 3. 三维点云与网格几何处理  

### 3.1 热点方向  
点云与网格的 **去噪、重建、追踪** 仍是计算几何的核心难题。当前研究倾向于 **多任务联合学习**（点云 + 法线）、**Transformer‑增强的注意力机制**、以及 **图结构自适应构建**。

### 3.2 代表性工作  

| 编号 | 论文 | 关键创新 | 评价基准 |
|------|------|----------|----------|
| **[3]** | *PCDNF: Revisiting Learning‑based Point Cloud Denoising via Joint Normal Filtering* | **点云去噪 + 法线过滤** 联合网络，提出 **shape‑aware selector** 构建潜在切空间；**feature refinement** 融合点特征与法线特征。 | 在多个点云去噪、法线过滤基准上超过 SOTA。 |
| **[4]** | *Geometric and Learning‑based Mesh Denoising: A Comprehensive Survey* | **综述**：系统梳理传统几何、优化、滤波、以及数据驱动方法；提供 **Mesh Denoising Benchmark**。 | 为后续研究提供统一评价平台。 |
| **[7]** | *Real‑time 3D Single Object Tracking with Transformer*（PTT‑Net） | 引入 **Point‑Track‑Transformer (PTT)**，在 **投票阶段** 与 **proposal 生成阶段** 融入自注意力，提高稀疏点云下的跟踪鲁棒性；实时 **40 FPS**。 | 在 **KITTI、NuScenes** 的 Car 类别上提升约 **10%**。 |
| **[11]** | *Learning task‑specific features for 3D pointcloud graph creation* | 用 **MLP** 学习点云的变换空间，再在此空间进行 **k‑NN** 构图；加入 **stress‑minimization 正则化** 控制图结构偏差。 | 在 **ModelNet40** 上提升 **0.3%** 分类精度。 |
| **[20]** | *Reconstructing editable prismatic CAD from rounded voxel models* | 将 **体素模型** 分解为 **2D 轮廓 + 1D 包络**，在 **可微分** 方式下重建 **可编辑的棱柱 CAD**；推断时搜索约束草图库得到参数化模型。 | 在形状重建精度与可编辑性上优于其他方法。 |
| **[21]** | *First Hitting Diffusion Models for Generating Manifold, Graph and Categorical Data* | 将 **扩散模型** 的终止时间设为 **随机首次触发**，实现对 **连续、离散、图结构** 数据的统一生成；加速采样并提升质量。 | 在点云、球面气候数据、无向图、分割图等多域实验中均优于 SOTA。 |

### 3.3 方法对比与亮点  

- **多任务联合（PCDNF）**：通过显式的法线过滤任务帮助点云去噪，摆脱了仅靠点位回归的局限，尤其在保留细节（尖锐边缘）方面表现突出。  
- **Transformer 在点云追踪（PTT‑Net）**：将 **自注意力** 引入点云特征聚合与提案生成，两阶段的注意力分别捕获局部点块交互与目标‑背景关系，在稀疏远距目标上表现尤佳。  
- **可学习图构建（[11]）**：传统的 **k‑NN** 直接在 xyz 空间构图往往导致噪声或结构不匹配，本文通过 **learned feature space** 加上 **stress 正则**，让图结构更符合下游任务需求。  
- **可编辑 CAD 重建（[20]）**：从体素到参数化 CAD 的逆向流程，实现了 **可编辑** 的输出（约束草图、布尔操作），为逆向工程提供了实用的设计闭环。  
- **First Hitting Diffusion（[21]）**：创新的 **随机终止时间** 让扩散模型能够自然适配离散结构（图、分类图），并通过 **Doob h‑transform** 替代传统逆向时间采样，提高采样效率。

### 3.4 趋势展望  

1. **多任务协同**（点位 + 法线、点云 + 语义）将成为去噪与重建的主流思路。  
2. **Transformer 与注意力机制** 正在向 **稀疏点云追踪**、**全局图构建** 渗透，提升对稀疏、遮挡严重场景的鲁棒性。  
3. **可编辑、参数化输出**（CAD 重建）与 **统一生成框架**（First Hitting Diffusion）展示了几何深度学习从“黑盒”向“可操作”转变的方向。  

---

## 4. Transformer 与自注意力结构的跨任务渗透  

### 4.1 热点方向  
自 2021 年以来，**Vision Transformer（ViT）** 与 **自注意力** 机制已经从 **自然语言** 跨界到 **计算机视觉** 的各个细分任务：从 **布局生成**、**文本识别**、**手术相位识别**、**姿态估计**、**远程感知** 到 **占用网格 + NeRF** 融合等。共性是 **跨模态信息融合** 和 **长程依赖捕获**。

### 4.2 代表性工作  

| 编号 | 论文 | 任务 | Transformer 关键设计 |
|------|------|------|-----------------------|
| **[5]** | *Geometry Aligned Variational Transformer for Image‑conditioned Layout Generation*（ICVT） | **图像驱动布局生成**（广告海报） | **自注意力** 捕获布局内部关系 + **跨注意力** 融合图像特征；配合 **CVAE** 与 **Geometry Alignment** 模块对齐几何信息。 |
| **[6]** | *Vision‑Language Adaptive Mutual Decoder for OOV‑STR*（VLAMD） | **场景文字识别（OOV）** | 双分支 **LSTM‑attention** + **视觉‑语言平衡** 主干；辅以 **自回归 Transformer** 解码头；双向训练强化语言建模。 |
| **[7]** | *Real‑time 3D Single Object Tracking with Transformer*（PTT‑Net） | **点云目标跟踪** | **Point‑Track‑Transformer** 在投票与提案阶段注入注意力，捕获点块交互与目标‑背景上下文。 |
| **[18]** | *ARST: Auto‑Regressive Surgical Transformer* | **手术阶段识别**（腹腔镜） | **自回归 Transformer** 通过 **条件概率** 建模阶段间依赖；加入 **一致性约束** 提升在线推断的相干性，达到 **66 fps**。 |
| **[22]** | *CLONeR: Camera‑Lidar Fusion for Occupancy Grid‑aided Neural
