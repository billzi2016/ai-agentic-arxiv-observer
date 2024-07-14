# 2024-07-12 · cs.CV · Part 1/1

> 论文数：66 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑07‑12 cs.CV 每日研究动态报告  
（共 66 篇论文）

> **撰写原则**  
> - 依据摘要逐条归纳，绝不捏造信息。  
> - 专有名词、模型、数据集、方法名称全部保留英文原文。  
> - 结构化呈现：热点方向 → 代表性工作 → 细分方向深度分析 → 值得关注的新趋势 → 结论与展望。  
> - 兼顾科研深度与科普可读性，使非专业读者也能把握核心贡献。

---

## 一、热点方向概览

| 序号 | 方向 | 代表性论文（标题） |
|------|------|-------------------|
| 1 | **扩散模型 / 生成式视觉** | *AirSketch: Generative Motion to Sketch*、*LightenDiffusion*、*Bora: Biomedical Generalist Video Generation Model*、*TCAN*、*StyleSplat*、*PID*、*Salt & Pepper Heatmaps* |
| 2 | **视觉‑语言大模型（VLM）+ 大语言模型（LLM）在开放词汇/跨模态任务的应用** | *Global‑Local Collaborative Inference with LLM for Lidar‑Based Open‑Vocabulary Detection*、*LAPT: Label‑driven Automated Prompt Tuning*、*Open Vocabulary Multi‑Label Video Classification*、*Textual Query‑Driven Mask Transformer* |
| 3 | **3D 感知与点云/姿态估计** | *KGpose*、*Global Attention‑Guided Dual‑Domain Point Cloud Feature Learning*、*Hamba*、*iNeMo*、*HUP‑3D*、*HPC: Hierarchical Progressive Coding Framework for Volumetric Video* |
| 4 | **医学图像/视频生成与分析** | *Bora*、*Surgical Imagen*（Surgical Text‑to‑Image Generation）、*Salt & Pepper Heatmaps*、*Weakly‑supervised Autism Severity Assessment* |
| 5 | **高效分割与轻量化模型** | *Lite‑SAM*、*VaDA*、*SlideGCD*、*Cs2K*、*FANet*、*GAD* |
| 6 | **模型鲁棒性与对抗/噪声分析** | *Revealing the Dark Secrets of Extremely Large Kernel ConvNets on Robustness*、*Evaluating the Adversarial Robustness of Semantic Segmentation* |
| 7 | **持续学习、测试时自适应（CTTA）** | *Reshaping the Online Data Buffering and Organizing Mechanism for Continual Test‑Time Adaptation*、*SlideGCD*（知识蒸馏） |
| 8 | **视频理解·弱监督时空定位** | *Full‑Stage Pseudo Label Quality Enhancement for Weakly‑supervised Temporal Action Localization*、*Rethinking temporal self‑similarity for repetitive action counting* |
| 9 | **多模态平衡学习** | *Diagnosing and Re‑learning for Balanced Multimodal Learning*、*CLOVER*（对象再识别） |
| 10| **新数据集/基准及应用** | *Open‑Canopy*、*WSESeg*、*SPIN*、*MetaFood Challenge*、*OASIs*（Maritime） |
| 11| **新激活函数 & 网络结构** | *Don’t Fear Peculiar Activation Functions: EUAF and Beyond* |
| 12| **物理约束生成/重建** | *PID*、*Physics‑Informed Learning of Characteristic Trajectories for Smoke Reconstruction*、*Imaging Interiors*（电磁逆散射） |
| 13| **数字孪生与摄影测量** | *Photogrammetry for Digital Twinning Industry 4.0* |
| 14| **交互式/实时系统** | *One‑Shot Pose‑Driving Face Animation Platform*、*Real Face Video Animation Platform*、*DroneMOT*、*DART*（全自动检测流水线） |

> **总体趋势**：  
> - **扩散模型**不再局限于 2D 图像，正向**视频、医学、3D 场景**跨域迁移；  
> - **VLM+LLM**的“文本‑视觉‑语言”三模态协同成为开放词汇检测、分割和动作识别的核心驱动；  
> - **轻量化 + 可解释**（Lite‑SAM、PEUAF）兼顾边缘设备部署需求；  
> - **跨域/持续学习**（CTTA、SlideGCD）逐步从单一数据集转向线上、无标签、动态环境。  

---

## 二、代表性工作与创新方法

### 1. 扩散模型系列（10 篇）

| 论文 | 创新点 | 任务/场景 | 关键实验/数据 |
|------|--------|-----------|----------------|
| **AirSketch: Generative Motion to Sketch** | 将 **可控图像 Diffusion** 用于 **手势 → 草图** 的噪声→清晰转换；自监督增广训练，无需 Head‑Set/Marker。 | AR/VR 空中绘制（air drawing） | 提出两套 **air drawing 数据集**，实验表明在噪声手势上生成视觉一致的草图。 |
| **LightenDiffusion** | 将 **Retinex** 理论搬到 **潜空间**，结合 **扩散模型** 实现 **无监督低光图像增强**；提出 **自约束一致性 loss** 防止正常光内容泄漏。 | 低光图像增强 | 在多个真实低光基准上领先无监督方法，接近监督基准。 |
| **Bora** | 首个 **时空扩散概率模型** 用于 **医学视频**（内镜、超声、MRI、细胞追踪）生成；采用 **Transformer** 预训练再对 **医学视频语料** 进行 **模型对齐+指令微调**。 | 医学教育、手术规划、数据增强 | 在四大医学域上超越 SOTA，生成的影片符合医学专家标准。 |
| **TCAN** | 基于 **ControlNet** 冻结+ **LoRA** 调整，实现 **姿态驱动的人体动画** 的 **时序一致性** 与 **姿态检测鲁棒性**；加入 **时间层** 与 **温度图** 提升背景稳定性。 | 人像视频合成 | 在多姿态（包括 chibi）实验中显示出更少抖动、更高视觉质量。 |
| **StyleSplat** | 在 **3D Gaussian Splatting** 上实现 **局部风格迁移**；利用 **最近邻特征匹配 loss** 对球面调和系数进行对齐，实现 **多对象、不同风格的局部化**。 | 3D 场景风格迁移 | 在多种 3D 场景和风格上演示快速、可控的风格化效果。 |
| **PID** | 将 **红外成像物理规律** 注入 **扩散模型**（Physics‑Informed Diffusion），在训练时强约束红外光谱物理先验；不增加额外参数。 | RGB→红外图像翻译 | 在 FID 与 CLIP 评价上显著优于现有 SOTA。 |
| **Salt & Pepper Heatmaps** | 将 **扩散模型的随机性** 用于 **医学解剖标记点** 生成，对热图进行 **few‑hot 像素** 表示；在 MRE 与 SDR 上达成 SOTA。 | 解剖标记点检测 | 在多个医学数据集上实现更精准的定位。 |
| **Radiance Fields from Photons**（虽不是扩散，却是基于 **光子级** 训练的 NeRF） | 使用 **单光子相机（SPC）** 捕获二进制帧序列，提升极端低光、高速运动场景下的 **Radiance Field** 重建。 | 高速低光场景 3D 重建 | 通过模拟与硬件原型证明在运动模糊、低光、HDR 场景的鲁棒性。 |
| **Mixed‑View Panorama Synthesis** | 引入 **卫星影像 + 少量全景** 的 **混合视角** 合成任务；采用 **扩散 + 注意力融合** 处理不均匀视角分布。 | 全景合成 | 在稀疏全景条件下仍能生成视角连贯的全景图。 |

> **核心共性**：利用 **扩散模型的强生成能力 + 领域先验（Retinex、物理约束、文本‑图像对齐）**，实现从 **低资源/噪声** 到 **高质量、任务特化** 输出。

### 2. VLM/LLM 跨模态与开放词汇（8 篇）

| 论文 | 创新点 | 任务/场景 | 关键实验 |
|------|--------|-----------|----------|
| **Global‑Local Collaborative Inference with LLM for Lidar‑Based Open‑Vocabulary Detection (GLIS)** | 将 **全局场景特征** 与 **局部目标特征** 融合，随后使用 **LLM** 进行 **链式推理**；提出 **RPLG** 生成高质量伪标签与 **BAOL** 精准目标提议。 | 3D 点云 OVD | 在 ScanNetV2、SUN RGB‑D 上显著提升；代码已公开。 |
| **LAPT** | **自动化 Prompt Tuning**：通过 **分布感知 prompts**（正负标签自动挖掘）和 **图像合成/检索** 自动生成训练样本，仅需类名，无手工 prompt。 | OOD 检测（基于 CLIP） | 在多数据集上 consistently 超越手工提示；提升 ID 分类与 OOD 区分。 |
| **Open Vocabulary Multi‑Label Video Classification** | 将 **LLM** 用于生成 **软属性** 供 CLIP 文本编码器，配合 **时空建模模块**，实现 **多标签视频** 的开放词汇分类。 | 视频行为/对象多标签 | 在多基准上取得新 SOTA，证明 LLM‑CLIP 融合的有效性。 |
| **Textual Query‑Driven Mask Transformer (tqdm)** | 将 **文本嵌入**（来自 VLM）作为 **domain‑invariant object queries**，并在 **Transformer‑mask** 框架中加入三种正则化对齐视觉‑文本特征。 | 域通用语义分割 | 在 GTA5→Cityscapes 等域迁移上提升 2.5 mIoU，突破极端风格（sketch）场景。 |
| **CHAIR**（概念瓶颈模型用于图像检索）| 引入 **Concept Bottleneck Model** 使人类可以 **纠正中间概念**，从而直接改善检索嵌入；支持不同层级的人工介入。 | 细粒度图像检索（野生动物、医学） | 在无外部干预下即优于同类模型，加入人工纠正后进一步提升。 |
| **KGpose**（虽然是 6D 姿态估计，但使用 **keypoint‑graph** 与 **可控 Diffusion** 的概念相似）| 将 **关键点图结构** 与 **点级姿态投票** 融合，实现多对象 **端到端 6D Pose** 估计。 | 机器人视觉 | 在标准 6D Pose 基准上达到竞争性能，无需额外定位步骤。 |
| **SlideGCD**（图结构协同训练）| 将 **Slide‑Level Graph** 与 **MIL** 结合，使用 **知识蒸馏** 把图学习的信息压入 GNN；提升 WSI 分类。 | 病理 Whole‑Slide Image 分类 | 在 TCGA 基准上提升四个 SOTA MIL 方法的表现。 |
| **Cs2K**（增量分割）| **类特有 prototype‑guided pseudo‑label** 与 **类共享 weight‑guided selective consolidation**，兼顾新旧类记忆。 | 增量语义分割 | 在公开数据集上显著提升，同时方法可即插即用。 |

> **共性**：**大语言模型 (LLM)** 充当 **语义桥梁**，为 **视觉模型** 提供 **任务‑无关的概念/属性**；**自动化 Prompt** 与 **概念校正** 替代传统人工调参，提升开放词汇、跨域与增量学习的可操作性。

### 3. 3D 感知、点云、姿态与体积压缩（9 篇）

| 论文 | 创新点 | 任务/场景 | 关键实验 |
|------|--------|-----------|----------|
| **KGpose** | **Keypoint‑Graph** + **点级姿态投票**；直接从 **RGB+点云** 多模态特征估计 3D 关键点并回归 6D Pose。 | 多对象 6D 姿态估计 | 在公开基准上兼具精度与实时性，无需额外定位。 |
| **Global Attention‑Guided Dual‑Domain Feature Learning (GAD)** | **CPT**（Contextual Position‑enhanced Transformer）生成 **全局感知输入嵌入**；**DKFF** 融合 **局部几何** 与 **长程语义** 的双域 K‑NN 特征。 | 点云分类、部件分割、场景
