# 2025-07-26 · cs.CV · Part 1/1

> 论文数：45 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑07‑26 计算机视觉（cs.CV）每日研究动态报告**  
（共 45 篇论文，涵盖视频/时序感知、三维点云、扩散模型、轻量化架构、视觉‑语言、医学影像、数据集与基准等多条前沿方向）

---

## 1. 热点概览

| 主题 | 代表性工作 | 核心亮点 |
|------|-----------|----------|
| **视频与时序视觉** | QRPCA 系列、LOMM、TransFlow、DepthFlow、ATCTrack、LAVA | 从 **目标检测 / 分割 → 追踪 → 跨模态查询** 的完整链路实现；采用 **Quaternion‑RPCA、记忆管理、扩散模型迁移、深度‑光流合成、跨模态语言查询** 等新思路。 |
| **立体视觉 & 深度感知** | GRAFT‑Stereo、UniCT‑Depth | 在 **稀疏 LiDAR** 与 **事件相机** 条件下通过 **预填充** 与 **CNN‑ViT 双注意力融合** 大幅提升深度估计精度。 |
| **点云与 3D 感知** | HydraMamba、RaGS、RARE、TrackAny3D | 引入 **多头状态空间模型 (MHS6)**、**3D Gaussian Splatting**、**扩散特征零样本注册**、**Mixture‑of‑Geometry‑Experts**，实现 **长程依赖 + 高效局部学习**。 |
| **扩散模型驱动的生成与修复** | MoFRR、SeeDiff、LLM‑Control、SCALAR、KB‑DMGen | 将 **专家‑Mixture、跨注意力、层次控制、知识库引导** 等策略迁移到 **人脸修复、语义掩码、文本‑图像对齐、尺度可控合成**，推动生成质量与可控性同步提升。 |
| **轻量化与自监督** | Smaller‑Faster‑Cheaper、Self‑Guided MAE、DS‑Det、Efficient Neuro‑Analytic Servoing | 通过 **Riemannian 流形、内部聚类掩码、单查询解耦注意力、知识蒸馏** 等手段，在 **保持或提升精度的前提下显著降低 FLOPs 与内存**。 |
| **视觉‑语言、开放世界与零样本** | OW‑CLIP、RCA、LAVA、TAPS、RICE、KR‑NFT、AF‑CLIP | 融合 **多模态提示调优、逆对比注意力、主动查询、区域聚类判别、知识正则化的负特征调优**，实现 **对未知类的检测、语言驱动检索与实时适应**。 |
| **医学影像** | MambaVesselNet++、FaRMamba、VAMPIRE、DiffCode、All‑in‑One MedIR | 将 **Mamba 状态空间模型、频谱重建、任务自适应码本、潜在扩散增强** 引入 **血管分割、OCTA‑CVD 预测、MRI/CT 超分/去噪**，突破 **跨任务、跨模态** 的统一建模。 |
| **新数据集与基准** | DriveIndia、FineMotion、HumanSAM、ReplicaSSG、HFV、FineMotion、HumanArt (KB‑DMGen) | 提供 **跨区域交通、细粒度动作、伪造视频、多模态 3D 场景、人体图像生成** 等真实世界挑战，助力模型评估与迁移学习。 |
| **专用任务** | AutoSign (手语)、HumanSAM (伪造视频分类)、Predicting Brain Responses (多模态 LLM)、Pic2Diagnosis (ECG 图像诊断) | 把 **姿态‑文本直接译码、视频伪造多模态特征、跨模态脑响应预测、图像‑表格诊断** 等创新方法落地实际应用。 |

> **总体趋势**：  
> 1. **扩散模型从生成走向感知**——用于合成高质量光流、掩码、细粒度动作数据，进而提升监督稀缺任务。  
> 2. **状态空间模型（Mamba / S6）在点云、医学、视频全线渗透**，提供 **线性复杂度的长程依赖**，成为替代自注意力的主流选择。  
> 3. **轻量化自监督与知识蒸馏** 成为部署关键，尤其在 **实时航拍、远程监控、边缘计算** 场景。  
> 4. **多模态融合**（LiDAR + 图像、雷达 + 单目、事件 + 图像、语言 + 视觉）在提升鲁棒性方面表现突出。  
> 5. **开放世界与零样本学习** 向 **少数据、可解释、交互式查询** 方向演进，配套工具（OW‑CLIP、TAPS）逐步成熟。  

下面对每篇论文进行细分阐述，按主题组织，力求覆盖核心贡献、方法特点、实验场景与数据集。

---

## 2. 视频与时序视觉

### 2.1 移动目标检测与背景恢复  
**[1] Quaternion‑Based Robust PCA (uQRPCA / uQRPCA+)**  
- **任务**：在 **单摄像头彩色视频** 中同步完成 **移动目标分割** 与 **背景重建**，为后续数据增强提供合成标注。  
- **技术**：利用 **四元数 RPCA**，在 **Riemannian 流形** 上将 **Quaternion SVD** 的计算量降至 **O(1)**；提出 **Color Rank‑1 Batch (CR1B)** 进一步约束颜色通道低秩性。  
- **实验**：在公开移动目标检测基准（如 CDnet、DAVIS）上超越所有开源方法，GitHub 代码已公开。  

### 2.2 视频实例分割（VIS）  
**[3] Latest Object Memory Management (LOMM)**  
- **任务**：提升 **长时序实例追踪** 的一致性，尤其在 **YouTube‑VIS 2022** 等长视频上。  
- **创新**：构建 **Latest Object Memory (LOM)** 对每帧对象状态进行显式更新；引入 **Decoupled Object Association (DOA)** 将新出现对象与已有对象的关联分离，显著降低 ID 交换错误。  
- **结果**：AP = 54.0，刷新该数据集的 SOTA。  

### 2.3 视频显著目标检测（Salient Object Detection）  
**[8] TransFlow**  
- **任务**：在 **视频 SOD** 中缺乏大规模标注的情况下提升模型表现。  
- **方法**：从 **预训练视频扩散模型** 中抽取 **语义运动先验**，生成 **自然光流**（保留物体真实运动模式），并将其与原始图像配对用于 **数据增强**。  
- **效果**：在多个视频 SOD 基准（DAVSOD, FBMS）上均取得显著提升，验证 **运动知识迁移** 的有效性。  

### 2.4 无监督视频目标分割（VOS）  
**[9] DepthFlow**  
- **核心思路**：利用 **深度↔光流结构相关性**，把 **单张图像的深度图** 转换为 **结构保留的合成光流**，从而把大规模 **图像‑掩码** 数据转换为 **图像‑光流‑掩码** 三元组。  
- **贡献**：证明 **光流结构信息**（而非几何精度）对 VOS 更关键；基于此生成的合成流显著扩大训练集，使得 **简易 Encoder‑Decoder** 达到所有公开 VOS 基准的最新 SOTA。  

### 2.5 视觉‑语言目标追踪  
**[23] ATCTrack**  
- **任务**：在 **长时段、多目标、语言描述** 场景下实现稳健追踪。  
- **技术**：① **视觉端**：时间视觉目标‑上下文建模，动态提供目标视觉提示；② **文本端**：通过 **目标词识别** + **上下文词校准** 自动提取关键描述；③ **统一的对齐机制** 使得 **视觉‑语言特征随目标状态实时更新**。  
- **成果**：在 **LASOT、TNL2K** 等长时序 VLT 基准上刷新 SOTA。  

### 2.6 语言驱动大规模视频分析  
**[15] LAVA**  
- **系统**：接受 **自然语言查询**，在 **大规模路况视频** 中检索目标并输出 **完整轨迹**。关键模块包括 **多臂强盗算法**（高效段落抽样）、**开放世界检测**（无类别限制）以及 **长期轨迹关联**。  
- **评测**：在自建的自然语言‑视频基准上实现 **F1 提升 14%**、**MPAE 降 0.39**，并以 **9.6×** 加速超过最准确的基准。  

---

## 3. 立体视觉与深度感知

### 3.1 稀疏 LiDAR 辅助的立体匹配  
**[2] Guided RAFT‑Stereo (GRAFT‑Stereo)**  
- **问题**：稀疏 LiDAR（数百点/帧）在 **RAFT‑Stereo** 中的指导效果急剧下降。  
- **解释**：从 **信号处理** 视角分析稀疏深度信号的频谱特性，指出 **空间不连续** 导致误导。  
- **解决方案**：① **预填充**：对稀疏深度进行插值填充后再注入；② **早期特征融合**：在特征层面同样采用预填充但方式不同。二者结合后显著提升稀疏 LiDAR 条件下的 **3‑D 误差** 与 **召回率**。  

### 3.2 事件‑图像融合的单目深度估计  
**[34] UniCT‑Depth**  
- **创新**：提出 **Convolution‑Compensated ViT Dual SA (CcViT‑DA)**，在 **CNN** 与 **ViT** 之间实现 **局部‑全局双注意力**（CMSA 与 MFSA），并使用 **Detail Compensation Convolution (DCC)** 增强纹理恢复。  
- **实验**：在 **MVSEC、DSEC** 等事件数据集上获得 **MAE/RMSE** 最佳成绩，验证跨模态融合的优势。  

---

## 4. 点云与 3D 场景感知

### 4.1 基于 Mamba 的全局点云学习  
**[6] HydraMamba**  
- **核心**：将 **Selective State‑Space Model (S6)** 引入点云，以 **线性** 复杂度捕获 **全局依赖**；通过 **shuffle serialization** 解决点云序列化的因果冲突；设计 **ConvBiS6** 层兼顾局部几何与全局上下文；扩展为 **MHS6**（多头 S6）提升建模能力。  
- **表现**：在 **ModelNet40、ScanObjectNN、S3DIS** 等对象/场景基准上均刷新 SOTA。  

### 4.2 4D Radar + 单目图像的 3D 对象检测  
**[20] RaGS**  
- **方法**：使用 **3‑D Gaussian Splatting (GS)** 将 **4D Radar** 与 **单目图像** 融合为连续高斯场。三步管线：① **Frustum‑Localization Initiation**（粗定位），② **Iterative Multimodal Aggregation**（细化），③ **Multi‑level Gaussian Fusion**（生成 BEV 特征）。  
- **优势**：高斯体实现 **稀疏前景聚焦**，显著提升对 **动态目标**（受雷达速度信息） 的检测精度。  
- **结果**：在 **View‑of‑Delft、TJ4DRadSet、OmniHD‑Scenes** 上均达到或超越 SOTA。  

### 4.3 零样本点云配准提升  
**[36] RARE**  
- **思路**：将 **预训练扩散模型** 产生的 **深度扩散特征**（从多视角深度图中提取） 与传统几何特征融合，形成更鲁棒的对应关系。  
- **特点**：**零学习**（无需针对配准任务的标注数据），且对 **不同数据分布** 具备良好迁移性。  
- **实验**：显著提升 **ICP、Go-ICP** 等基准的配准误差，且在 **ModelNet40、3DMatch** 上表现稳健。  

### 4.4 类别统一的 3D 目标追踪  
**[27] TrackAny3D**  
- **框架**：在大规模 **预训练 3D 网络**（如 Point‑BERT）之上加入 **参数高效适配器**，再使用 **Mixture‑of‑Geometry‑Experts (MoGE)** 根据几何特征动态激活子网络；加入 **Temporal Context Tokens** 与 **动态掩码加权** 抑制漂移。  
- **成果**：在 **KITTI‑Tracking、NuScenes‑Tracking、Waymo Open Dataset** 上实现 **类别无关** 的 **SOTA** 性能，证明单一模型可覆盖多类目标。  

---

## 5. 扩散模型驱动的生成与修复

| 编号 | 任务 | 关键方法 | 数据/实验 |
|------|------|----------|-----------|
| **[4] MoFRR** | **Face Retouching Restoration (FRR)** | **Mixture of Diffusion Models** + **DDIM 低频分支 + IDEM** + **Cross‑Attention 高频
