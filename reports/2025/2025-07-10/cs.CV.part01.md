# 2025-07-10 · cs.CV · Part 1/1

> 论文数：84 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑07‑10 **cs.CV** 研究动态报告  

> 本报告基于 84 篇当日提交的论文标题/摘要，全面归纳当前计算机视觉（Computer Vision）领域的热点方向、代表性工作、创新方法以及值得关注的趋势。报告全部采用中文撰写，专有名词、模型、数据集等保持原始英文形式，严格遵循摘要内容，不进行任何推断或捏造。  

---

## 目录
1. 3D 感知与深度/稠密几何  
2. 医学影像分割与诊断  
3. 多模态大模型、提示与链式思考（CoT）  
4. 视频与时序建模（事件定位、人物再识别、视频编码）  
5. 动作 / 姿态预测与生成（动物/人类）  
6. 隐私保护与安全‑对抗  
7. 新数据集与基准（跨域、跨模态、空间推理）  
8. 生成模型对齐、偏好优化与噪声鲁棒性  
9. 其他创新（时空稀疏、可微几何、量化等）  
10. 综合趋势与未来展望  

---

## 1. 3D 感知与深度/稠密几何  

| 编号 | 论文标题 | 核心贡献 | 任务/场景 | 关键技术/数据 |
|------|----------|----------|-----------|----------------|
| **[1]** | **PacGDC: Label‑Efficient Generalizable Depth Completion with Projection Ambiguity and Consistency** | 提出 **Projection‑Ambiguity‑Consistent (Pac)** 数据合成管线，通过多尺度深度基础模型生成 **伪深度标签**，并利用 **插值/迁移** 扩展几何多样性，实现 **零/少样本** 泛化。 | 深度补全（未见环境的稠密深度图） | 多尺度深度基金模型、投影一致性约束、零/少样本评估 |
| **[37]** | **Tree‑Mamba: A Tree‑Aware Mamba for Underwater Monocular Depth Estimation** | 设计 **最小生成树（MST）** 扫描策略，将特征相似性转化为自适应的拓扑结构，实现对 **水下光吸收/散射** 的鲁棒深度估计。 | 水下单目深度估计 | Tree‑aware scanning、双向遍历、BlueDepth 数据集（38 k 对） |
| **[10]** | **Towards High‑Resolution 3D Anomaly Detection: A Scalable Dataset and Real‑Time Framework for Subtle Industrial Defects** | 构建 **MiniShift**（500 k 点/点云，异常占比 <1%）高分辨率异常检测基准，提出 **Simple3D**（MSND + LFSA）实现 **>20 fps** 实时推理并显著提升精度。 | 工业点云异常检测 | Multi‑scale Neighborhood Descriptors, Local Feature Spatial Aggregation |
| **[28]** | **LOSC: LiDAR Open‑voc Segmentation Consolidator** | 将 **Vision‑Language Model (VLM)** 生成的图像语义标签回投至点云，使用 **时空一致性** 与 **图像增强** 进行噪声抑制，再训练 3D 网络，显著超过 SOTA 零样本分割。 | Lidar 开放词汇语义/全景分割 | VLM ↔ 3D 投影、Spatio‑temporal label consolidation |
| **[25]** | **HOTA: Hierarchical Overlap‑Tiling Aggregation for Large‑Area 3D Flood Mapping** | 在 **SegFormer + 双约束深度估计** 基础上，引入 **多尺度重叠切片** 推理策略，实现 Sentinel‑2 大面积 3D 洪水地图，边界误差 <0.5 m。 | 大范围遥感洪水 3D 映射 | Hierarchical Overlap‑Tiling、DEM 差分深度约束 |
| **[21]** | **MAPEX: Modality‑Aware Pruning of Experts for Remote Sensing Foundation Models** | 采用 **Mixture‑of‑Modality Experts** 与 **Modality‑Conditioned Token Routing** 预训练多模遥感数据；推理阶段通过 **模态感知剪枝** 只保留相关专家，实现轻量化且高效的遥感任务。 | 遥感（光学、雷达、多光谱） | 专家网络、模态路由、专家剪枝 |
| **[81]** | **Occlusion‑Aware Temporally Consistent Amodal Completion for 3D Human‑Object Interaction Reconstruction** | 在 **3D Gaussian Splatting** 基础上加入 **amodal 完成** 与 **跨帧一致性约束**，实现对相互遮挡的动态人‑物交互的完整 3D 重建。 | 单目视频的人物‑物体交互重建 | Amodal Completion、时序一致性、3DGS |
| **[80]** | **RegGS: Unposed Sparse Views Gaussian Splatting with 3DGS Registration** | 通过 **MW₂ (Mixture 2‑Wasserstein) 距离** 与 **Sinkhorn 正则化** 对局部 3D Gaussians 进行 **Sim(3) 对齐**，实现 **稀疏视角** 下的高质量 3DGS 重建。 | 稀疏视角 3D 场景重建 | Entropy‑regularized Sinkhorn、MW₂ 对齐、Coarse‑to‑Fine 注册 |
| **[46]** | **Deep Learning based 3D Volume Correlation for Additive Manufacturing Using High‑Resolution Industrial X‑ray CT** | 提出 **Patch‑based 动态处理** 与 **Binary Difference Map (BDM)** 评价指标，实现 CAD 与 XCT 高分辨率体积配准，速度从天级降至分钟，精度提升近 10%。 | 高精度增材制造缺陷对位 | 动态 patch、深度体积相关、BDM 评估 |

**共性与趋势**  
- **高分辨率与大规模点云** 成为新基准（MiniShift、BlueDepth、RegGS），推动 **实时/低延迟** 方案（Simple3D、Simple3D、Simple3D）。  
- **投影一致性、几何约束和跨模态标签** 被广泛用于提升 **跨域/跨视角** 泛化（PacGDC、LOSC、MAPEX）。  
- **稀疏视角 + 高效注册**（RegGS）与 **树结构/图结构扫描**（Tree‑Mamba）表现出在 **噪声/光照挑战** 下更强的鲁棒性。  

---

## 2. 医学影像分割与诊断  

| 编号 | 论文标题 | 核心贡献 | 任务/场景 | 关键技术/数据 |
|------|----------|----------|-----------|----------------|
| **[11]** | **Dual Semantic‑Aware Network for Noise Suppressed Ultrasound Video Segmentation** | 引入 **AFSA**（相邻帧语义相似度矩阵）与 **LGSA**（局部‑全局语义融合），实现对**噪声强、无像素级关联** 的超声视频分割，FPS 领先。 | 超声视频分割 | 语义自适应通道相似、局部‑全局特征融合 |
| **[12]** | **Bluish Veil Detection and Lesion Classification using Custom Deep Learnable Layers with XAI** | 使用 **自定义激活层** 替代标准激活，在 PH2、ISIC、Derm7pt 上取得 **85‑95%** 检测准确率；结合 **XAI** 可视化决策过程。 | 皮肤病变蓝白幕检测 | 颜色阈值标记、定制网络层、XAI 解释 |
| **[13]** | **Objectomaly: Objectness‑Aware Refinement for OoD Segmentation** | 三阶段框架：Coarse Anomaly Scoring → Objectness‑Aware Score Calibration (SAM‑Mask) → Boundary Precision (Laplacian+Gaussian)。提升 **AuPRC、FPR95、F1** 等指标。 | 异常/Out‑of‑Distribution 分割（自动驾驶） | 对象先验、SAM 实例掩码、Boundary refinement |
| **[30]** | **ViLU: Learning Vision‑Language Uncertainties for Failure Prediction** | 将 **视觉嵌入、预测文本嵌入、图像条件文本嵌入** 融合后用 **二元分类** 预测模型失误，跨 ImageNet、CC12M、LAION‑400M 皆优于现有方法。 | VLM 不确定性估计、失效预测 | 多模态交叉注意、加权二元交叉熵 |
| **[41]** | **RAPS‑3D: Efficient interactive segmentation for 3D radiological imaging** | 基于 **SegVol** 思路的 3D Prompt‑able 分割，去除滑窗和切片递归，显著降低推理时间并保持 SOTA 结果。 | CT/MRI 3D 分割交互 | 3D Prompt、轻量化推理 |
| **[50]** | **Robust and Generalizable Heart Rate Estimation via Deep Learning for Remote Photoplethysmography** | 采用 **3D CNN + 差分帧融合 + TSM‑Self‑Attention**，并引入 **动态混合损失**，在 PURE、UBFC、MMPD 上实现 **MAE 7.58** 的跨数据集心率预测。 | 远程光体积脉搏（rPPG） | 差分帧、Temporal Shift Module、混合损失 |
| **[84]** | **HNOSeg‑XS: Extremely Small Hartley Neural Operator for Efficient and Resolution‑Robust 3D Image Segmentation** | 将 **Fourier Neural Operator** 替换为 **Hartley**，实现 **<35 k 参数**、**<0.24 s** 推理，且在 BraTS’23、KiTS’23、MVSeg’23 上保持分割精度。 | 3D 医学图像分割 | Hartley Neural Operator、零‑shot超分辨率属性 |
| **[62]** | **Towards Continuous Home Cage Monitoring…** | 通过 **MouseTracks**（多目标追踪）＋ **Mouseformer**（Transformer ID 分类）＋ **MouseMap**（线性规划关联）实现 **30 FPS**、24 h 持续小鼠个体识别。 | 实验室小鼠行为追踪 | 多目标追踪、Transformer、线性规划 |
| **[58]** | **Single‑Step Latent Diffusion for Underwater Image Restoration** | 引入 **SLURPP**（Latent diffusion + 显式场景分解），通过 **physics‑based 合成流水线** 生成海量带深度标注的训练集，推理 **200×** 加速、PSNR 提升约 **3 dB**。 | 水下图像恢复 | Latent Diffusion、光衰减/回散建模、物理合成流水线 |

**共性与趋势**  
- **噪声/遮挡鲁棒的语义融合**（DSANet、ViLU、Objectomaly）正向 **轻量化、高帧率** 方向演进。  
- **可解释性（XAI）** 正在进入医学诊断的核心，尤其是**蓝白幕检测**等关键特征。  
- **交互式 3D Prompt**（RAPS‑3D）和 **Hartley Neural Operator** 展示出在 **高分辨率体积数据** 上保持 **极低参数** 与 **实时** 的潜力。  
- **跨模态（VLM‑to‑3D）** 与 **深度实现**（LOSC、MAPEX）是提升 **开放词汇分割** 与 **跨域遥感** 的关键手段。  

---

## 3. 多模态大模型、提示与链式思考（CoT）  

| 编号 | 论文标题 | 核心贡献 | 任务/场景 | 关键技术/数据 |
|------|----------|----------|-----------|----------------|
| **[8]** | **EPIC: Efficient Prompt Interaction for Text‑Image Classification** | 在 LLM 基础的多模态模型中加入 **Temporal Prompt**（中层）与 **Similarity‑based Prompt Interaction**，只训练 **≈1%** 参数即可在 UPMC‑Food101、SNLI‑VE 达到 SOTA。 | 文本‑图像分类 | 中层时间提示、跨模态相似度交互、参数高效 |
| **[9]** | **Corvid: Improving Multimodal Large Language Models Towards Chain‑of‑Thought Reasoning** | 引入 **GateMixer** 跨模态对齐器，并构建 **MCoT‑Instruct‑287K** 多模态 CoT 语料，双阶段 CoT 微调 + **推理时自检**，在数学/科学任务上超越 o1‑like 模型。 | 多模态 CoT 推理 | Hybrid Vision Encoder、GateMixer、CoT‑formatted fine‑tuning |
| **[22]** | **Beyond the Linear Separability Ceiling: Aligning Representations in VLMs** | 通过 **Contrastive‑augmented next‑token loss** 强化视觉嵌入的 **线性可分性**，显著提升抽象二分类（Bongard）性能。 | VLM 表征对齐 | 线性可分性天花板 (LSC) 框架、对比损失 |
| **[36]** | **Rationale‑Enhanced Decoding for Multi‑modal Chain‑of‑Thought** | 采用 **RED**：在解码时 **乘积** 图像‑条件与 rationale‑条件分布，实现 **Rationale‑conditioned** 采样，显著提升 CoT 任务准确率。 | 多模态 CoT 推理 | 交叉注意、Rationale‑conditional next‑token |
| **[42]** | **Energy‑Guided Decoding for Object Hallucination Mitigation** | 使用 **能量最小层** 动态选取隐藏状态，降低 VLM “Yes” 偏置，提升 VQA（POPE、MME、MMVP）准确率 4.8%。 | VLM 幻象抑制 | 能量评分、动态层选择 |
| **[48]** | **Where are we with calibration under dataset shift in image classification?** | 大规模实验发现 **Entropy Regularization + Label Smoothing** 为最稳的校准手段；**后置校准在少量 OOD 暴露** 极其有效；**先校准后集成** 优于后置集成。 | 分类模型校准 | 多任务标注、后置/前置校准比较、Ensembling 研究 |
| **[75]** | **Impact of Pretraining Word Co
