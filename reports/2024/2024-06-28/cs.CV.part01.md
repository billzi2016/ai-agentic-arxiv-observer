# 2024-06-28 · cs.CV · Part 1/1

> 论文数：53 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑06‑28 **cs.CV** 研究动态报告  

> 本报告基于当日 arXiv（cs.CV）53 篇论文的标题与摘要，严格按照原文信息进行归纳、解读与梳理。旨在为科研工作者、行业从业者以及对计算机视觉感兴趣的非专业读者提供“一站式”全景概览。报告遵循 **热点方向 → 代表性工作 → 新颖方法亮点 → 值得关注的趋势** 的结构，力求信息密度高、概念易懂、细节完整。

---

## 1. 当日热点研究方向概览  

| 大类 | 关键技术/概念 | 代表性论文（编号） |
|------|---------------|-------------------|
| **无监督 / 自监督学习** | 深度聚类先验、单目深度估计、事件流超分辨率、视觉‑语言自监督预训练 | 1、5、11、17、22 |
| **轻量化与边缘部署** | 参数/计算压缩、8‑bit 量化、模型蒸馏、视觉上下文压缩、AR 端部署 | 13、21、38、47、52 |
| **多模态大模型 & 指令微调** | MM‑Instruct 数据构建、视觉‑语言早期融合、Prompt Refinement、Web2Code、Visual Context Compressor | 16、33、48、39、38 |
| **生成模型安全、公平与可解释** | PopAlign 人口层面对齐、GM‑DF 多场景 DeepFake、GRACE 图卷积、UnSAM 无监督 SAM、Explainable Captioning | 9、35、28、36、53 |
| **三维重建与动态场景感知** | 3D Gaussian Splatting、EgoGaussian、SpotlessSplats、ASSR‑NeRF、HouseCrafter、StreamMOTP | 18、31、32、34、22 |
| **特定领域视觉应用** | UAV 多视角分割、医学影像轻量诊断、心脏超声引导、病理图文对、癌症生存预测、低光增强、骨骼动作对抗 | 3、13、17、43、44、52、20 |
| **目标检测 / 跟踪 / 预测** | 复杂遮挡 MOT、篮球‑SORT、eMoE‑Tracker、FootBots、Multi‑Species Drone Detection | 6、30、23、41 |
| **数据与评测基准** | Deep Clustering prior 基准、InfiniBench 长视频基准、Multi‑Dataset DeepFake 基准、PHH3 计数基准 | 1、24、35、25 |

> **核心趋势**：  
> 1. **先验知识驱动的无监督学习**（如深度聚类的 prior 视角）正从“挖掘先验”转向“构造先验”。  
> 2. **大模型的指令/对齐数据生成**（MM‑Instruct、Prompt‑Pivot）正通过 LLM/扩散模型自动化扩充，降低人工标注成本。  
> 3. **轻量化与自监督** 在医学、边缘 AI 场景中成为部署关键，涉及蒸馏、量化、视觉 token 压缩等多层次技术。  
> 4. **生成模型的公平与鲁棒** 逐步从单样本偏好（RLHF/DPO）向 **人口层面**（PopAlign）以及跨域通用性（GM‑DF）演进。  
> 5. **3D 重建+动态场景** 结合 **Gaussian Splatting** 与 **NeRF** 的新型超分辨率、去噪与多视角一致性方法快速增长。  

---

## 2. 代表性工作细分

### 2.1 无监督 / 自监督学习  

| 编号 | 题目 | 核心贡献 | 方法要点 | 任务/数据 | 亮点 |
|------|------|----------|----------|-----------|------|
| **1** | *A Survey on Deep Clustering: From the Prior Perspective* | 首次从 **先验知识**（六大类）统一视角审视深度聚类，提出 **从挖掘→构造、从内部→外部** 两大创新趋势，并提供五大公开数据集基准。 | 归纳、分类、基准实验 | 各类高维聚类任务 | 为后续聚类模型提供系统化先验设计指南。 |
| **5** | *Efficient Event Stream Super-Resolution with Recursive Multi-Branch Fusion* | 通过 **正/负事件分支** 与 **Feature Fusion / Exchange** 模块显式利用事件流内部互补，实现 17%（合成）‑31%（真实）SR 提升并加速 2.3×。 | 递归多支信息融合网络 (RMFNet) | 合成 & 实际事件流数据 + 下游任务（目标识别、视频重建） | 强调 **正负事件互补**，对事件相机发展具有示范意义。 |
| **11** | *Deep Learning-based Depth Estimation Methods from Monocular Image and Videos: A Comprehensive Survey* | 500+ 论文的系统性综述，提供 **输入/输出、网络结构、监督方式** 三维度分类，并详细列出里程碑、数据集与评估指标。 | 综述 | 单目深度估计常用数据集 (KITTI、NYU‑Depth) | 为研究者快速定位技术空白提供“一站式”参考。 |
| **17** | *Structure-aware World Model for Probe Guidance via Large-scale Self-supervised Pre-train* | 大规模（1.36M）超声图像 + 3D 位姿自监督任务（**掩码结构预测 + 平面想象**），显著降低心脏超声引导误差。 | 大规模自监督预训练 → downstream 探针引导 | 10 标准视图 + 0.29M 测试样本 | 展示 **结构感知预训练** 在医疗现场的实际收益。 |
| **22** | *StreamMOTP: Streaming and Unified Framework for Joint 3D Multi-Object Tracking and Trajectory Prediction* | **流式记忆库** + **相对时空位置编码** 统一 3D MOT 与轨迹预测，显著提升 nuScenes 上两任务表现。 | 端到端多任务流式网络 | 自动驾驶 3D 检测/追踪数据 | 解决 **单帧训练** 与 **坐标不一致** 两大痛点。 |
| **24** | *InfiniBench: A Benchmark for Large Multi-Modal Models in Long-Form Movies and TV Shows* | 首个 **长视频（53 min 平均）** 多模态基准，提供 87.7 k QA，覆盖 **8 大认知技能**，揭示即便是 GPT‑4o 也仅 47% 正确率。 | 数据集构建、技能划分、模型评估 | 1000+ 小时电影/剧集 | 为 LMM 的 **长时序理解** 提供标准化测评。 |

### 2.2 轻量化、模型蒸馏与边缘部署  

| 编号 | 题目 | 核心贡献 | 方法要点 | 任务/数据 | 亮点 |
|------|------|----------|----------|-----------|------|
| **13** | *Deep Fusion Model for Brain Tumor Classification Using Fine-Grained Gradient Preservation* | **ResNet152V2 + VGG16** 融合、梯度保留微调 + 8‑bit 量化，仅 2.8 M 参数、73 MB 模型实现 98%+ 分类准确率。 | 双网络特征融合、梯度保留、量化 | Figshare、Kaggle 脑肿瘤 MRI | 为资源受限地区提供 **极致轻量+高精度** 方案。 |
| **21** | *LightStereo: Channel Boost Is All You Need for Efficient 2D Cost Aggregation* | 只对 **3D cost volume 的通道维度** 做放大（Channel Boost），实现 22 GFLOPs、17 ms 推理，EPE 仍保持 SOTA 水平。 | 3D cost 轻量化、通道增强策略 | SceneFlow、KITTI 2015 | 展示 **2D 成本聚合** 可替代传统 4D 成本，极大降低计算。 |
| **38** | *Efficient Large Multi-modal Models via Visual Context Compression* | 通过 **Visual Context Compressor** 在训练/推理阶段压缩视觉 token（最高压至 30%），配合 **LLaVolta** staged‑compression 训练，几乎不损失 GQA、VQA 性能。 | Token‑level冗余分析、分阶段压缩、轻量 LLM** | GQA、VQA、视频‑语言任务 | 为 **大规模多模态 LLM** 的 **训练成本** 提供新范式。 |
| **47** | *Methodology to Deploy CNN-Based Computer Vision Models on Immersive Wearable Devices* | 将 LeNet‑5 在 PC 上训练后 **一维化权重/特征** 移植至 HoloLens，保持 98% 准确率。 | 权重/特征一维映射、AR SDK 集成 | MNIST 手写数字 | 为 **AR/VR 边缘 AI** 的实用落地提供可复制流程。 |
| **52** | *DPEC: Dual-Path Error Compensation Method for Enhanced Low-Light Image Clarity* | 引入 **双路误差补偿**（像素级误差估计 + 独立去噪）并使用 **HIS‑Retinex loss**，在低光增强中兼顾噪声抑制与全局亮度恢复，显著领先 SOTA。 | VMamba 主干 +
