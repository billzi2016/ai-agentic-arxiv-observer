# 2025-11-04 · cs.CV · Part 1/1

> 论文数：78 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑11‑04 cs.CV 每日研究动态报告**  
（共 78 篇论文，已按研究主题归类并逐篇概括核心贡献、方法要点、实验对象及创新亮点，力求信息完整、易于非专业读者理解）

---

## Ⅰ 热点方向概览
| 序号 | 主题 | 关键趋势 |
|------|------|----------|
| 1 | **三维重建 / 形态学分析** | 从微观（浮游有孔虫、草莓植株）到宏观（脑部 MRI、头部模型）均采用 **实例分割、NeRF/3D‑Gaussian Splatting、Normalizing Flow** 等前沿渲染或概率模型，实现 **全自动、端到端、可解释** 的几何恢复。 |
| 2 | **医学影像诊断助理** | 融合 **多模态（MRI+PET+血液生物标记）**、**大语言模型（LLM）驱动的生成**、**自监督运动估计**，提高诊断一致性、降低标注成本。 |
| 3 | **多模态大语言模型（MLLM）与视觉推理** | 引入 **Prompt‑Engineered 结构化对齐、因果干预、思考奖励**，以及 **Latent‑Refocusing、Visual‑CoT** 等新范式，显著提升跨模态问答、视频推理和零样本能力。 |
| 4 | **稀疏感知与基础模型在移动端的落地** | 将 **Foundation Models** 融入 **移动 AR、事件摄像机、雷达点云、稀疏传感**，实现 **高效几何重建、噪声鲁棒**，并探讨 **模型压缩 / Token‑Pruning** 的实用评估基准。 |
| 5 | **大规模真实数据集发布** | 包括 **OLATverse（真实物体灯光控制）**、**DetectiumFire（多模态火灾）**、**M3PD（双视角 PPG）**、**ChartM³（复杂图表推理）**、**UVH‑26（印度交通）** 等，填补**真实场景 / 多模态标注**的空白，为下游任务提供强有力支撑。 |
| 6 | **高效网络架构 / 训练策略** | **Morph‑Mamba‑UNet、Hybrid CNN‑ViT NAS、LiteVoxel、Cycle‑Sync、M2S2L** 等在保持精度的前提下降低显存、计算或标注需求，推动 **TinyML**、**实时SLAM** 等实际应用。 |
| 7 | **可解释性与安全** | **LLEXICORP** 将概念可视化与大型语言模型结合；**SAIL‑RL** 用双奖励提升 MLLM 推理可靠性；**AI‑Generated Image Detection** 建立统一评估基准；**Robust Face Liveness Detection** 提供轻量防伪方案。 |

---

## Ⅱ 三维重建与形态学分析

| # | 题目 | 研究任务 | 方法创新 | 实验/数据 | 主要贡献 |
|---|------|----------|----------|-----------|----------|
| 1 | **From Instance Segmentation to 3D Growth Trajectory Reconstruction in Planktonic Foraminifera** | 自动重建浮游有孔虫壳体的三维生长轨迹 | 将 **实例分割** 与专用 **腔室排序算法** 串联，实现从 CT 切片到完整腔室发展序列的端到端流水线 | 专家标注的高分辨率 CT 数据集；对比多种实例分割模型的分割与排序准确率 | 首个全自动、可复现的有孔虫形态学分析工具，显著降低手工分割工作量 |
| 7 | **Object‑Centric 3D Gaussian Splatting for Strawberry Plant Reconstruction and Phenotyping** | 非破坏性重建草莓植株，提取形态性状（植株高度、冠宽） | **3D Gaussian Splatting** 与 **SAM‑2** 前置分割、alpha‑mask 去背景的对象中心化流程 | 多视角拍摄的草莓植株数据；与传统全场景 3DGS 对比 | 通过对象级别去背景，显著提升几何精度并降低计算成本，直接支持后续表型特征自动测量 |
| 38 | **Forecasting Future Anatomies: Longitudinal Brain Mri‑to‑Mri Prediction** | 预测未来脑部 MRI（跨几年） | 5 种 **深度影像‑到‑影像网络**（UNet、U2‑Net、UNETR、Time‑Embedding UNet、ODE‑UNet）并加入时间嵌入 / ODE 机制 | ADNI、AIBL 两大纵向老年痴呆数据集；跨数据集泛化测试 | 首批实现 **像素级未来脑结构预测**，为个体化疾病进程建模提供可视化依据 |
| 52 | **PercHead: Perceptual Head Model for Single‑Image 3D Head Reconstruction & Editing** | 单张图像恢复完整 3D 人脸/头部并支持编辑 | 使用 **ViT‑based 编码器** 与 **DINOv2 / SAM‑2.1** 生成的 **感知损失**（代替传统 L1/LPIPS），并在多视角数据上做视图一致性训练 | 多视角真实头部图像 + 野外单张图像 | 在新视角渲染与极端视角鲁棒性上刷新 SOTA，同时提供交互式编辑接口 |
| 69 | **M2S2L: Mamba‑based Multi‑Scale Spatial‑temporal Learning for Video Anomaly Detection** | 视频异常检测（实时监控） | **Mamba**（状态空间模型）做多尺度空间特征提取，层次化时间编码；特征分解用于外观/运动重建 | UCSD Ped2、CUHK Avenue、ShanghaiTech 三大基准 | 在保持 45 FPS 实时性的前提下取得 **98.5% / 92.1% / 77.9%** 的帧级 AUC，展示 Mamba 在时空建模中的高效性 |
| 58 | **Cropland Mapping using Geospatial Embeddings** | 用预训练 **geospatial embedding**（Presto、AlphaEarth）进行作物地图绘制 | 将大尺度嵌入直接作为分类特征，省去传统遥感特征工程 | 多哥境内遥感影像 | 证实嵌入可在 **低标注成本** 条件下实现高精度作物分类，为气候监测提供新工具 |

**共性与趋势**  
- **端到端** 与 **跨模态融合**（实例分割+排序、图像+光照/血液标记、视觉感知损失）已成为三维形态学分析的主流。  
- **状态空间模型（Mamba）** 与 **3D Gaussian Splatting** 在 **高保真渲染** 与 **时空异常检测** 中展现出显著的 **计算效率‑精度** 兼顾能力。  
- **跨时间预测**（脑 MRI）与 **结构编辑**（头部）表明，**生成式 3D 重建** 正从“复制当前姿态”向“推演未来形态/编辑”迈进。

---

## Ⅲ 医学影像诊断助理（多模态融合 & 生成式模型）

| # | 题目 | 任务 | 方法要点 | 数据/实验 | 关键结论 |
|---|------|------|----------|-----------|----------|
| 3 | **Autobiasing Event Cameras for Flickering Mitigation** | 通过自动调节事件摄像机 bias 消除光闪烁 | 小型 **CNN** 检测 flicker → 动态调节 bias 参数 | 人脸检测（YOLO）在光照变化下的实验，梯度下降 38.2%（亮光）/53.6%（暗光） | 仅靠硬件 bias 调整即可显著提升事件相机在低光、灯光频闪场景的检测性能 |
| 5 | **MM‑UNet: Morph Mamba U‑shaped ConvNets for Retinal Vessel Segmentation** | 视网膜血管分割（极细、分支结构） | **Morph Mamba** 卷积取代 pointwise；**Reverse Selective State Guidance** 引入状态空间的几何感知 | DRIVE、STARE 两公开数据集，F1 提升 1.64% / 1.25% | 在细血管捕捉和全局拓扑感知方面实现新突破 |
| 6 | **Language‑Enhanced Generative Modeling for Amyloid PET Synthesis from MRI and Blood Biomarkers** | 用 MRI + 血液标记合成 Aβ‑PET，以降低 PET 成本 | **LLM‑驱动的多模态融合生成器**（Prompt‑engineering + 融合层） | 566 受试者；SSIM 0.92、Pearson r 0.955；诊断 AUC 0.78（合成 PET） > MRI‑only 0.68 | 证明 LLM 可为医学影像合成提供 **结构化先验**，提升 AD 诊断的可及性 |
| 8 | **Estimation of Segmental Longitudinal Strain in Transesophageal Echocardiography by Deep Learning** | 自动化左心室段状纵向应变（SLS）评估 | 两种 **光流/点轨迹模型**（TeeFlow‑RAFT、TeeTracker‑CoTracker）在 **SIMUS** 合成 TEE 数据上预训练 | 在 16 例真实患者上验证，平均差 1.09%（95% LA） | 通过 **仿真数据 + 动态缺血模拟** 有效提升临床 SLS 测量的准确性 |
| 10 | **Collaborative Attention and Consistent‑Guided Fusion of MRI and PET for Alzheimer’s Disease Diagnosis** | MRI‑PET 融合诊断 AD | **Learnable Parameter Representation (LPR)** 补全缺失模态；**共享 + 模态独立编码器**；**一致性引导** 对齐潜在分布 | ADNI 数据集，显著提升分类准确率 | 对比传统交叉模态注意力，突显 **模态特异特征** 与 **全局一致性** 双重重要性 |
| 11 | **Monocular Absolute Depth Estimation from Endoscopy via Domain‑Invariant Feature Learning and Latent Consistency** | 从单目内镜图像估计绝对深度 | **对抗性特征对齐** + **方向特征一致性**，与图像风格迁移解耦 | 中央气道仿真模型 + 实际气道模型，显著超越 SOTA | 证明 **特征层面的域不变学习** 能在医学内镜深度估计中取得实用精度 |
| 12 | **Medical Report Generation: A Hierarchical Task Structure‑Based Cross‑Modal Causal Intervention Framework** | 自动生成放射学报告 | **层次任务分解**：低层对齐实体‑空间、mid层 Prefix LM / Masked Image Modeling 互导、上层因果干预（Front‑door）降低跨模态偏差 | 多数据集实验，显著超越 SOTA | 通过 **因果干预** 与 **任务层级** 双管齐下，有效缓解 “幻觉” 与 “实体对应错误” |
| 18 | **M3PD Dataset: Dual‑view Photoplethysmography (PPG) Using Front‑and‑rear Cameras of Smartphones** | 双视角手机 PPG（心率） | **F3Mamba** 用 **Mamba‑based 时间建模** 融合面部+指尖视角 | 60 受试者（47 心血管患者），心率误差降低 21.9‑30.2% | 首个公开的双视角、临床‑级 PPG 数据集，为移动远程健康监测提供基准 |
| 20 | **RxnCaption: Reformulating Reaction Diagram Parsing as Visual Prompt Guided Captioning** | 将化学反应图解析为 **视觉‑语言** 图像说明 | **MolYOLO** 检测分子框 + **BBox & Index Visual Prompt (BIVP)** → 让 **LVLM** 直接生成自然语言结构式 | 自建 **RxnCaption‑15k** 数据集（10× 规模） | 将图像解析转为 **captioning**，大幅提升结构提取质量并简化模型设计 |
| 33 | **Adapting General‑Purpose Foundation Models for X‑ray Ptychography in Low‑Data Regimes** | 评估 **SFT vs ICL** 在 **X‑ray Ptychography** 中的适配性 | 多任务基准 **PtychoBench**：视觉检测（VLM）+ 参数推荐（LLM） | 与 GPT‑4o、DINOv3‑classifier 对比 | 发现 **任务‑依赖的最佳适配路径**：视觉任务依赖 **SFT+ICL 互补**，文本任务更适合 **ICL** |
| 41 | **A Cognitive Process‑Inspired Architecture for Subject‑Agnostic Brain Visual Decoding** | 从 fMRI 重建视觉视频（跨受试者） | **VCFlow**：层级解耦早/中/后视觉皮层特征；**特征级对比学习** 强化跨受试者不变表征 | 7% 精度下降但推断仅 10 s/样本 | 在保持速度的同时实现 **无受试者微调**，为临床神经解码提供可扩展方案 |
| 65 | **A Foundation Model for Brain MRI with Dynamic Modality Integration** | 多序列 MRI 统一特征提取（可缺失序列） | **单 encoder + 可学习模态嵌入 + 条件层归一化 + 掩码自编码**；协方差正则化提升特征多样性 | 约 60k 多中心 MRIs；预训练后在脑肿瘤、MS 分割上展示灵活性 | 通过 **模态嵌入** 实现“一模型多序列”方案，显著降低部署复杂度 |

**共性与趋势**  
- **多模态融合** 仍是提升医学图像诊断的核心手段（MRI↔PET、MRI↔血液标记、MRI↔CT、图像↔文本），且 **LLM/Prompt** 已被用于 **生成式医学影像** 与 **因果干预**。  
- **自监督/仿真数据**（SIMUS 合成 TEE、synthetic TEE、synthetic PPG、合成化学图）被大量用于 **标注成本高** 的医学场景，实现零标注或少量标注的 **高效学习**。  
- **状态空间模型（Mamba）** 与 **结构感知的注意力**（Morph Mamba、Collaborative Attention）在医学细血管、脑室结构等细粒度任务中显示出对 **细微解剖特征** 的强感知能力。  

---

## Ⅳ 多模态大语言模型（MLLM）与视觉推理

| # | 题目 | 任务 | 方法亮点 | 数据/评测 | 成果 |
|---|------|------|----------|-----------|------|
| 4 | **Pinpointing Trigger Moment for Grounded Video QA** | GVQA（视频问答 + 时空定位） | 三阶段管线 + **CORTEX Prompt** 生成 “trigger moment” 锚帧 | ICC
