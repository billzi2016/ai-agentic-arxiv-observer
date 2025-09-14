# 2025-09-12 · cs.CV · Part 1/1

> 论文数：56 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑09‑12 cs.CV 每日研究动态报告**  
（共 56 篇论文，基于题目与摘要信息，全部保留专有名词、模型、数据集名称）

---

## 1. 本日热点概览

| 热点方向 | 关键趋势 | 代表性工作 |
|----------|----------|------------|
| **可解释性与透明化** | 通过自监督、生成式可视化及多模态诊断手段解释“黑箱”模型的决策过程。 | ① 《An Autoencoder and Vision Transformer‑based Interpretability Analysis…》 |
| **自监督/源‑自由域适应** | 彻底摆脱源域数据，利用几何流形对齐、梯度引导、EMA 更新等技巧在目标域取得更好性能。 | ② SCoDA、②³ Grad‑CL、②⁶ SCoDA/Grad‑CL 组合 |
| **零样本/大模型驱动的通用视觉任务** | 使用大规模基础模型（SAM、Vision Transformer、VLM）做零样本跟踪、分割、REC、RGB‑Event 融合等，摆脱标注成本。 | ③ Segment Anything for Cell Tracking、⑤ Zero‑Shot Referring Expression Comprehension、⑨ ISTASTrack、⑧ Event Camera Guided Visual Media Restoration & 3D Reconstruction（综述） |
| **多模态（RGB‑Thermal、RGB‑Event、RGB‑Depth）融合** | 采用统一编码、跨模态注意力或沉浸式几何约束提升鲁棒感知，尤其在夜视、低光、密集场景下。 | ⑪ TUNI、⑨ ISTASTrack、⑧ Survey、⑭ Hierarchical MLANet（单模态但跨视角）、⑦ HMM‑based long‑term MOT（使用稀疏身份） |
| **轻量化、边缘部署** | 整合量化、整数算子、硬件感知的特征跟踪以及低功耗 SoC，实现毫秒级推断。 | ⑬ Efficient and Accurate Down‑facing VIO、⑲ I‑Segmenter、⑲⁴ LayerLock、⑲⁶ Cluster‑Driven Feature Caching |
| **医疗/生物图像专用模型** | 针对牙齿、胎儿 MRI、OCT、脑 MRI、手语等推进特化的高精度分割/预测与自监督预训练。 | ①、⑧、⑧⁶ Robustness & Diagnostic Performance of Super‑Resolution Fetal Brain MRI、⑧⁸ GARD、⑧⁹ SSL‑AD、⑧¹⁰ SimCLR 3D‑Neuro、⑧⁰ VARCO‑VISION‑2.0 |
| **生成式扩散模型加速与质量控制** | 通过一次性去噪、特征缓存、分辨率‑无关解码器等，使 4K‑plus 生成在秒级完成，并提供 realism‑control。 | ⑭ Realism Controlled One‑step Diffusion、⑯ Color Me Correctly、⑯⁶ InfGen、⑯⁹ Cluster‑Driven Feature Caching |
| **安全‑检测、伪造辨识、异常检测** | 引入多任务、跨模态对齐、对抗扰动以及大规模细粒度评测，提升对 AI‑generated 内容和工业缺陷的鲁棒检测。 | ⑭⁰ GAMMA、⑭¹ MagicMirror、⑭³ MCL‑AD、⑭⁸ Detecting Text Manipulation in Images、⑭⁹ Robustness and Diagnostic Performance of Super‑Resolution Fetal Brain MRI（间接安全） |
| **新颖的学习范式与理论** | 通过 ISTA‑adapter、Lipschitz‑Guided Stochastic Depth、Progressive Freezing、深度展开等，为模型收敛、稳态以及鲁棒性提供理论支撑。 | ⑨ ISTASTrack、⑳ Adversarial Robustness through Lipschitz‑Guided Stochastic Depth、⑳¹ LayerLock、⑳⁴ VQBridge/FVQ、⑳⁶ Collaborative Modulation Mechanism（MCL‑AD） |

---

## 2. 关键技术与代表性工作（按主题细分）

### 2.1 可解释性与透明化  
| # | 论文 | 任务 | 方法亮点 | 实验/数据 |
|---|------|------|----------|-----------|
| 1 | **An Autoencoder and Vision Transformer‑based Interpretability Analysis of the Differences in Automated Staging of Second and Third Molars** | 法医牙齿年龄估计（牙牙分期） | 将卷积 **Autoencoder (AE)** 与 **Vision Transformer (ViT)** 结合；通过 AE 的潜在空间度量、重建图像诊断模型不确定性；指出性能差异来源于 **牙齿 38 数据集的类内形态变异**；强调仅靠注意力图无法发现数据问题。 | 在牙齿 37 与 38 的数据集上分别把 ViT 准确率从 0.712→0.815、0.462→0.543 提升。 |

### 2.2 自监督 / 源‑自由域适应（SFDA）  
| # | 论文 | 任务 | 方法亮点 | 实验/数据 |
|---|------|------|----------|-----------|
| 2 | **SCoDA: Self‑supervised Continual Domain Adaptation** | 源‑自由目标域适配 | (1) 完全 **自监督预训练** 的 teacher；(2) **几何流形对齐**（Space Similarity Loss），保留 L2‑归一特征的几何信息；(3) **EMA** 更新 teacher，防止灾难性遗忘。 | 在多个标准域适应基准上显著超越最先进的 SFDA 方法。 |
| 23 | **Grad‑CL: Source Free Domain Adaptation with Gradient Guided Feature Disalignment** | 眼底视网膜盘杯分割（跨机构 fundus） | ① **梯度‑导向伪标签细化**，增强不确定性估计；② **余弦相似度对比学习** 强化类间可分离；③ 两阶段训练提升边缘精度。 | 在跨域 fundus 数据集上超越 SOTA 无监督/源‑自由适配方法。 |
| 24 | **Scalable Training for Vector‑Quantized Networks with 100% Codebook Utilization** | VQ‑tokenizer 训练 | 提出 **VQBridge**（压缩‑处理‑恢复管线）+ **Learning Annealing**，实现 **100% 代码本使用率**（即使 262k 规模）；提升离散表示质量，进而提升 **LlamaGen** 等自回归图像生成器的 rFID。 | 在重建和生成任务上均创下新纪录。 |
| 25 | **LayerLock: Non‑collapsing Representation Learning with Progressive Freezing** | 自监督视觉表示（MAE） | 观察 ViT 各层收敛顺序，提出 **层级冻结 schedule**：训练早期冻结浅层，加速收敛；后期转为 **潜在预测**，防止表示坍塌。对 4 B 参数模型在 4DS 感知套件上取得新 SOTA。 | - |

### 2.3 零样本/大模型驱动的通用视觉任务  
| # | 论文 | 任务 | 方法亮点 | 备注 |
|---|------|------|----------|------|
| 3 | **Segment Anything for Cell Tracking** | 细胞追踪（2D/3D 时序显微镜） | 完全 **零样本**：把 **Segment Anything 2 (SAM2)** 融入追踪管线；不依赖任何标注数据；在多种显微镜数据上竞技级准确率。 | 体现 **foundation model** 在生物医学时序视野的泛化。 |
| 5 | **Zero‑Shot Referring Expression Comprehension via Vision‑Language True/False Verification** | 语言指代表达定位（REC） | 将 **通用检测器 (YOLO‑World)** 与 **通用 VLM** 组合，用 **True/False 验证** 代替传统的选择式提示；支持 **不匹配、可放弃、多匹配**，无需微调。 | 超越专门为 REC 训练的 **GroundingDINO** 及其增强版。 |
| 9 | **ISTASTrack: Bridging ANN and SNN via ISTA Adapter for RGB‑Event Tracking** | RGB‑Event 目标跟踪 | **双支路 Transformer**：ViT 处理 RGB，**Spiking Transformer** 捕获事件流；引入 **ISTA‑Adapter**（基于稀疏表示的迭代阈值算法展开）实现 ANN‑SNN 双向特征交互；加入 **Temporal Down‑sampling Attention** 对齐时间尺度。 | 在 FE240hz、VisEvent、COESOT、FELT 上创下 SOTA，且能耗低。 |
| 8 | **Event Camera Guided Visual Media Restoration & 3D Reconstruction: A Survey** | 综述：事件相机 + 传统帧 | 系统梳理 **时序增强**（插帧、去模糊）与 **空间增强**（超分、HDR、去伪影）以及 **3D 重建** 的最新深度学习方法；提供公开数据集清单。 | 为后续工作提供研究路线图。 |
| 18 | **BEVTraj: Map‑Free End‑to‑End Trajectory Prediction in Bird’s‑Eye View** | 自动驾驶轨迹预测（无 HD 地图） | **Deformable Attention** 从稠密 BEV 中自适应抽取关键上下文；**Sparse Goal Candidate Proposal (SGCP)** 只预测少量合理目标，消除后处理。 | 与基于 HD 地图的 SOTA 相当，且更具鲁棒性。 |

### 2.4 多模态融合（RGB‑Thermal、RGB‑Depth、RGB‑Event、RGB‑D）  
| # | 论文 | 任务 | 创新点 |
|---|------|------|--------|
| 4 | **Online 3D Multi‑Camera Perception through Robust 2D Tracking and Depth‑based Late Aggregation** | 多摄像头 3D MTMC | 用深度 **点云重建 + 聚类 + 偏航校正** 将任意 2D MTMC 系统迁移到 3D；引入 **局部 ID 一致性** 的在线关联，实现 AI City Challenge 2025 第 3 名。 |
| 7 | **An HMM‑based framework for identity‑aware long‑term multi‑object tracking… (livestock)** | 长时 MOT（动物） | 将 **稀疏、噪声身份** 信息（喂食站）引入 **隐马尔可夫模型**，提升 ByteTrack 在 10 min 猪群追踪上的 F1；对不确定身份具有鲁棒性。 |
| 11 | **TUNI: Real‑time RGB‑T Semantic Segmentation with Unified Multi‑Modal Feature Extraction and Cross‑Modal Feature Fusion** | RGB‑Thermal 分割 | **统一块堆叠** 同时完成特征抽取与跨模态融合；使用 **large‑scale 预训练 + 伪热数据**；引入 **自适应余弦相似度** 的局部融合模块；27 FPS（Jetson Orin NX）实现实时。 |
| 14 | **Hierarchical MLANet: Multi‑level Attention for 3D Face Reconstruction From Single Images** | 单图像 3D 脸部重建 | 使用 **层次注意力** 与 **半监督 3DMM + 可微渲染**；在 AFLW2000‑3D、MICC Florence 上取得定量/定性优势。 |
| 19 | **Leveraging Multi‑View Weak Supervision for Occlusion‑Aware Multi‑Human Parsing** | 多人分割（遮挡） | **多视角弱监督 + 视图一致性损失**；自行构建 **多视角 RGB+D + 3D 骨架** 标注管线；在遮挡场景提升 4.2% 相对 mIoU。 |
| 39 | **GLAM: Geometry‑Guided Local Alignment for Multi‑View VLP in Mammography** | 医学 VLM（乳腺 X‑光双视图） | 引入 **几何引导的全局/局部对齐**，使用 **视觉‑视觉、视觉‑语言对比学习**；在 EMBED 大规模乳腺数据上优于基线。 |
| 45 | **Multimodal SAM‑adapter for Semantic Segmentation** | 多模态（RGB + LiDAR / 红外）分割 | **Adapter** 将 **多模态特征** 注入 **Segment Anything Model (SAM)**；在 DeLiVER、FMB、MUSES 等基准上获得 SOTA，尤其在 **RGB‑hard** 场景显著提升。 |

### 2.5 医学影像专用模型  

| # | 论文 | 应用场景 | 方法要点 | 数据/评估 |
|---|------|----------|----------|-----------|
| 1 | 牙齿年龄估计（见 2.1） | 法医年龄估计 | AE+ViT 可解释框架 | 牙齿 37/38 数据集 |
| 11 | RGB‑T 分割（TUNI） | 自动驾驶/机器人在低光 | 统一特征块 + 本地余弦融合 |
