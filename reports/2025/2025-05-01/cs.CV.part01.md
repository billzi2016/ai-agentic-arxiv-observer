# 2025-05-01 · cs.CV · Part 1/1

> 论文数：48 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑05‑01 cs.CV 每日研究动态报告  

**概览**  
本日共收录 48 篇 cs.CV（计算机视觉）论文，涉及 **视频理解 / Vision‑Language、模型压缩、3D 感知、医学影像、多模态对齐、对抗与鲁棒性、主动学习与数据高效利用、以及新兴评估基准** 等多个热点方向。报告按主题组织，先概述整体趋势，再对每一热点做细致梳理，最后列出值得关注的前沿工作与未来可能的研究路线。所有描述均严格依据摘要，未出现的内容不作推测。

---

## 一、热点主题及整体趋势

| 热点 | 主要研究问题 | 代表性技术路线 | 本日新贡献 |
|------|--------------|----------------|------------|
| **1️⃣ Vision‑Language Models (VLM) 在视频/医疗中的开放式分析** | 长时视频理解、开放式查询、医疗视频问答 | 基于大规模 VLM、事件知识图 (EKG)、预对齐潜在空间 | AVA（Agentic Video Analytics）<br>AdCare‑VLM（医药依从性 VLM） |
| **2️⃣ 低位宽/后训练量化 (PTQ) 与跨块依赖** | 在保持精度的前提下极端压缩模型 | Hessian‑引导的 pack‑wise 重建、混合精度分配 | Pack‑PTQ |
| **3️⃣ 3D 表示、NeRF 与点云融合** | 高效视频/场景重建、跨视角一致的实例分割 | 隐式神经表示、NeRF‑only、点云辅助、张量调制 | Cues3D、NVTM、RayZer、JointDiT |
| **4️⃣ 医学影像的多模态预训练与自适应** | 缺失模态、少标注、跨任务迁移 | 掩码自编码、跨模态适配器、超图动态卷积 | BM‑MAE、SAM‑Brain3D、Multimodal MAE for MRI |
| **5️⃣ 数据高效学习 – 主动学习、合成数据、噪声建模** | 减少人工标注成本、提升鲁棒性 | 启发式不确定度、跨模态噪声合成、混合抽样 | HeAL、Inconsistency‑based AL、Synthesizing Camera‑Radar Noise |
| **6️⃣ 对抗/安全与可信度评估** | Deepfake、跨光谱人脸、夜间 UAV、GUI 代理 | 多层次 ensemble、spike‑camera 去噪、区域放大 | AWARE‑NET、Spike‑Camera Saliency (SOTA)、KeySync、RegionFocus |
| **7️⃣ 新评估基准与自动化评价** | 缺少统一客观指标、人工标注负担 | 大规模 QA、自动化 pipeline、Zero‑shot 评估 | AVA‑100、HATIE、MT2IE、ClearLines、LLM‑Based T2I 评估 |
| **8️⃣ 生成模型的推理与控制** | 让大模型执行更有结构的推理、细粒度属性编辑 | 级联 CoT、RL‑奖励、注意力调控、指令微调 | T2I‑R1、InstructAttribute、Zero‑Shot Part Assembly、SpatialLLM |

从宏观角度看，**“大模型+多模态+自监督”** 已成为主流驱动力，且**针对特定行业（医疗、自动驾驶、遥感）**的 **任务定制化** 正在快速落地。与此同时，**模型压缩、主动学习与合成噪声** 等 **效率/成本** 方向的研究数量激增，表明学术界正积极回应实际部署的算力与标注瓶颈。

---

## 二、主题详解与代表性工作

### 1️⃣ 开放式视频分析与医疗 VLM  
| 论文 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|----------|----------|-----------|
| **AVA: Towards Agentic Video Analytics with Vision Language Models** | 将 VLM 扩展到 **超长、开放式** 视频分析；提出 **事件知识图 (EKG)** 用于实时索引；实现 **agentic retrieval‑generation** 能力。 | 1️⃣ 近实时构建 EKG，压缩长视频的时间轴。<br>2️⃣ 通过 EKG 引导检索‑生成，解决 VLM 上下文窗口受限。 | 在公开 LVBench、VideoMME‑Long 上分别取得 **62.3% / 64.1%**；在新建 **AVA‑100**（8×10 h 视频）上达 **75.8%**。 |
| **AdCare‑VLM: Towards a Unified and Pre‑aligned Latent Representation for Healthcare Video Understanding** | 首个针对 **药物依从性** 视频的 **LLaVA‑based LVLM**，引入 **统一视觉潜空间预对齐**，提升 VQA 表现。 | 采用 **806 条 TB 药物监控视频** 进行私有微调；构建 **LLM‑TB‑VQA** 数据集，覆盖正、负、模糊三类。 | 在 **LLaVA‑V1.5、Chat‑UniVi** 基线上提升 **3.1%‑3.54%**（不同 LoRA 配置），并提供注意力图可解释性。 |

**共性**：两篇均围绕 **“大语言模型 + 视觉”** 的跨模态协同展开，强调 **任务开放性**（多问题、跨场景）与 **行业定制**（医疗视频、长期监控）。  
**差异**：AVA 更注重 **结构化时间索引（EKG）** 与 **检索‑生成** 框架，面向平台级分析；AdCare‑VLM 则聚焦 **视觉潜空间的预对齐** 与 **医学问答数据**，突出 **解释性与细粒度诊断**。

---

### 2️⃣ 后训练量化（PTQ）与跨块依赖  
| 论文 | 核心贡献 | 方法亮点 | 实验 |
|------|----------|----------|------|
| **Pack‑PTQ: Advancing Post‑training Quantization of Neural Networks by Pack‑wise Reconstruction** | 引入 **Pack‑wise**（而非 Block‑wise）重建，保留跨块耦合；提供 **自适应 Hessian‑引导 packing** 与 **混合精度** 分配。 | 1️⃣ 将相邻块合并为 **非重叠 packs**，在低比特（2‑4 bit）下仍保持精度。<br>2️⃣ 根据每个 pack 的敏感度分配不同位宽。 | 在 **2D 图像** 与 **3D 点云** 分类任务上超越所有现有 PTQ 方法（定量数据未列出，但“显著优于”）。 |

**趋势**：从块级独立量化向 **全局依赖感知** 转变，Hessian 信息成为关键参考。

---

### 3️⃣ 3D 表示、NeRF 与点云融合  

#### 3.1 仅依赖 NeRF 的 3D 全景分割  
| 论文 | 核心贡献 | 方法亮点 | 数据 |
|------|----------|----------|------|
| **Cues3D: Unleashing the Power of Sole NeRF for Consistent and Unique Instances in Open‑Vocabulary 3D Panoptic Segmentation** | 完全基于 **NeRF** 实现 **全局一致、唯一的实例 ID**，无需 2D‑3D 跨视图预处理。 | 三阶段训练 (**init‑disambiguation‑refinement**) 使实例 ID 在隐式 3D 场中自我纠正；提出 **instance disambiguation** 匹配渲染 3D mask 与全局 ID。 | 在 **ScanNet v2/200/++、Replica** 上实现 **instance / panoptic / semantic** 分割，性能领先 2D‑3D 融合方法。 |
| **Efficient Neural Video Representation with Temporally Coherent Modulation (NVTM)** | 为 **视频 INR** 设计 **时序一致调制**：将 3D 视频分解为 2D 网格 + 光流；一次性处理同时间像素，实现 **3× 编码速度**。 | 参数利用率提升（比 NeRV‑style 高），在 **UVG (Dynamic)** 与 **MCL‑JCV** 上分别提升 **+1.54 dB / +0.019 LPIPS** 与 **+1.84 dB / +0.013 LPIPS**。 | 兼容 **视频压缩、超分、插帧、inpainting** 多任务。 |
| **RayZer: A Self‑supervised Large View Synthesis Model** | 无任何相机姿态或几何标注的 **自监督** 多视图合成；通过 **自预测姿态** 与 **ray‑结构 Transformer** 学习 3D 感知。 | 同时解耦 **相机** 与 **场景** 表征，仅靠 2D 图像监督即可实现 **novel view synthesis**，性能可匹配或超越使用真实姿态的基线。 | 在公开合成/实际数据集上验证。 |
| **JointDiT: Enhancing RGB‑Depth Joint Modeling with Diffusion Transformers** | 第一次将 **Diffusion Transformer** 用于 **RGB‑Depth 联合分布** 学习；提供 **自适应调度权重** 与 **不平衡时间步采样**。 | 同时在 **噪声水平** 上对两模态进行权重调节，实现 **joint generation、depth estimation、depth‑conditioned image generation**。 | 在多个数据集上保持 **深度估计** 与 **生成质量** 与最新方法持平。 |

**共性**：均利用 **隐式 3D 场**（NeRF、INR、Diffusion）捕获跨视角一致性；通过 **时序/调度机制** 或 **自监督姿态** 降低对外部标注依赖。  
**差异**：Cues3D 聚焦 **实例分割**，强调 **实例唯一性**；NVTM 侧重 **视频压缩/编码效率**；RayZer 与 JointDiT 分别在 **view synthesis** 与 **跨模态生成** 上提供新范式。

#### 3.2 零样本 3D 部件装配  
| 论文 | 核心贡献 | 方法亮点 | 结果 |
|------|----------|----------|------|
| **Leveraging Pretrained Diffusion Models for Zero‑Shot Part Assembly** | 利用 **预训练点云 Diffusion 判别器** 进行 **零样本 3D 部件组装**，理论上等价于 **ICP**。 | 引入 **pushing‑away** 策略避免部件相交；不需任何标注数据。 | 在多个基准上 **超越监督学习** 方法。 |

此工作展示 **扩散模型** 作为 **几何判别** 的新用途，预示以后 **零标注 3D 任务** 可能快速发展。

---

### 4️⃣ 医学影像的多模态预训练与适配  

| 论文 | 核心贡献 | 方法亮点 | 实验 |
|------|----------|----------|------|
| **Multimodal Masked Autoencoder Pre‑training for 3D MRI‑Based Brain Tumor Analysis with Missing Modalities (BM‑MAE)** | **统一的掩码自编码器** 能适配 **任意子集** MRI 模态，无需为每种组合单独训练。 | 同一次预训练捕获 **模态间和模态内** 关联；下游可 **快速重建缺失模态**。 | 与针对每种模态组合单独预训练的基线对比，BM‑MAE **保持或超越** 结果，显著降低资源消耗。 |
| **SAM‑Brain3D + Hypergraph Dynamic Adapter (HyDA)** | 构建 **66 k** 脑影像‑标签对的 **脑专用 foundation model**（SAM‑Brain3D），并在下游通过 **超图‑动态卷积核** 进行 **患者级适配**。 | 1️⃣ 超图融合多模态（14 种 MRI 子模态）。<br>2️⃣ 动态生成卷积核，实现 **跨尺度、跨模态、个性化** 迁移。 | 在 **分割 & 分类** 多任务上统一领先 SOTA，展示 **通用医学 foundation model** 的可行性。 |
| **AI‑Assisted Decision‑Making for Clinical Assessment of Auto‑Segmented Contour Quality** | 利用 **贝叶斯序数分类 (BOC)** 与 **不确定度阈值校准** 对放疗自动轮廓质量进行 **无或少标注** 评估。 | 1️⃣ 在 **无标签**、**少标签**、**多标签** 三种情形下均能 >90% 准确率。<br>2️⃣ 通过不确定度阈值实现 **93%+** 自动判定，显著降低人工审查。 | 在前列腺癌直肠轮廓上验证。 |
| **Automated segmentation of pediatric neuroblastoma on multi‑modal MRI (SPPIN challenge)** | 首个 **儿科神经母细胞瘤** 多模态 MRI 自动分割挑战，提供 **78 组训练、18 组测试** 数据。 | 最高队伍使用 **STU‑Net**（大规模预训练）取得 **Dice 0.82、HD95 7.69 mm、VS 0.91**。<br>显示 **诊疗后影像** 与 **诊前影像** 分割差异显著（Dice 0.89 vs 0.59）。 | 结果表明 **小肿瘤** 与 **术后改变** 仍是瓶颈，需要更鲁棒的分割方法。 |

**共性**：**多模态缺失处理** 与 **低标注学习** 成为主流；通过 **Mask‑MAE/HyDA/BOC** 等机制提升 **可迁移性** 与 **可靠性**。  
**趋势**：后续可能向 **跨机构、跨模态、跨任务** 的 **统一医学 foundation model** 进一步拓展。

---

### 5️⃣ 数据高效学习：主动学习、合成噪声、少标注  

| 论文 | 主旨 | 技术要点 | 关键实验 |
|------|------|----------|----------|
| **HeAL3D: Heuristical‑enhanced Active Learning for 3D Object Detection** | 将 **启发式特征（距离、点数量）** 与 **定位/分类不确定度** 融合，挑选最有价值的 LiDAR 样本。 | 与纯理论方法相比，加入 **经验特征** 大幅提升采样效率。 | 在 KITTI 上使用 **24%** 样本即可达到全监督 **mAP**。 |
| **Inconsistency‑based Active Learning for LiDAR Object
