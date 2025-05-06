# 2025-05-04 · cs.CV · Part 1/1

> 论文数：41 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑05‑04 计算机视觉（cs.CV）每日研究动态报告  

**数据来源**：本日 arXiv cs.CV 类别共收录 41 篇论文（标题 + 摘要）。报告严格依据摘要原文撰写，所有模型、数据集、方法名称均保留英文原词，未进行任何推断或捏造。  

---

## 一、热点方向概览  

| 热点方向 | 主要研究动机 | 代表性技术趋势 |
|----------|--------------|----------------|
| **多模态大模型（LVLM / MLLM）在视觉感知与推理中的应用** | 语言模型的强大推理能力已经渗透到视觉任务（分割、伪造检测、视频理解），但仍面临跨模态信息不匹配、对象幻觉、标签不平衡等挑战。 | ① 语言‑辅助蒸馏（SARTM）<br>② 视觉对象幻觉系统性分析与缓解（LVLM‑Hallucination）<br>③ 视觉‑语言融合的伪造检测框架（VLF‑FFD）<br>④ 跨模态不平衡伪标签对齐（CAP‑C642）<br>⑤ 面向连续视频的实时多模态基准（RTV‑Bench） |
| **大规模 3D 重建与渲染（NeRF / Gaussian Splatting）** | 真实感渲染、数字孪生与交互式 AR/VR 需要在大型、稀疏或未标定的多视角条件下快速、精准地恢复三维结构。 | ① 可学习的场景划分与异构 Hash 专家（Switch‑NeRF++）<br>② 基于占用网络的手部渲染（HandOcc）<br>③ 高保真手语渲染（SignSplat）<br>④ 点云引导的高质量服装重建（GarmentGS）<br>⑤ 2D‑Gaussian Splatting 的通用稀疏视图管线（SparSplat）<br>⑥ 稀疏无姿势重建的高效实现（Sparfels） |
| **医学影像 AI 与终身学习** | 影像数据体量日益庞大（如 Whole‑Slide Image、MRI、低光影像），需要在保持诊断精度的同时降低计算/存储成本，并提供不确定性量化。 | ① 在线视觉‑语言适配与梯度蒸馏的终身 WSI 学习框架（ADaFGrad）<br>② 基于 Jacobian Sketch 的 MRI 噪声方差快速估计（Deep‑MRI‑Noise）<br>③ UNet‑驱动的火星光谱预处理（CRISM‑UNet）<br>④ 人机交互式低光图像增强（HiLLIE）<br>⑤ 连续正则化流用于姿态估计的不确定性建模（CFRE） |
| **异常检测与质量控制** | 生产制造、自动驾驶、视频监控等场景对异常分割的实时性与跨模态鲁棒性提出了更高要求。 | ① 统一几何感知的多类别 3D 异常检测（MC3D‑AD）<br>② 弱监督视频异常检测的原型‑交互层与极端实例对比学习（ProDisc‑VAD）<br>③ 面向道路的 3D LiDAR 异常分割数据集（STU）<br>④ 指纹活体攻击的显著性引导训练（Fingerprint‑SAL） |
| **基准建设与评测** | 随着模型规模膨胀，单一任务基准已不足以衡量跨模态、多任务、长时序推理能力。 | ① 研究生水平多学科推理基准（R‑Bench）<br>② 实时视频多维感知‑推理基准（RTV‑Bench）<br>③ 交互式分割视角的特征上采样基准（iSegProbe） |
| **可解释性与人机交互** | AI 判断需要被临床医生、法务执法或普通用户信任，解释性方法成为必备。 | ① 点云‑驱动的帕金森病诊断解释器（PointExplainer）<br>② 基于 CAM 的细粒度人脸识别解释（SDD‑CAM）<br>③ 通过概念对齐与混淆感知校准提升 VLM 伪标签质量（CAP‑C642） |
| **高效轻量化技术** | 计算资源受限（边缘设备、空间卫星、无线传感器）驱动了“低功耗‑高质量”方案的研发。 | ① 采样感知量化保持高阶采样轨迹（Sampling‑Aware‑Quantization）<br>② 自供电光功率传感器（Cricket）<br>③ 仅 0.4 M 参数的异常检测网络（ProDisc‑VAD）<br>④ 基于蒸馏模型的低成本人像生成（Distilled‑Diffusion‑Enhancer） |

---

## 二、代表性工作细分与核心贡献  

### 1. 多模态大模型与语言引导  
| 论文 | 核心贡献 | 方法亮点 | 评测/数据集 |
|------|----------|----------|--------------|
| **SARTM：Segment Any RGB‑Thermal Model with Language‑aided Distillation** | 将 **Segment Anything Model (SAM)** 通过 LoRA 微调、跨模态知识蒸馏（CMKD）与语言提示，实现对 **RGB‑Thermal (RGB‑T)** 场景的语义分割。 | - LoRA 层保持 SAM 的通用性；<br>- 引入语言作为全局语义约束；<br>- 额外的多尺度语义分割头提升细粒度融合。 | 在 **MFNET、PST900、FMB** 三大 RGB‑T 语义分割基准上显著超越 SOTA。 |
| **A Comprehensive Analysis for Visual Object Hallucination in Large Vision‑Language Models** | 首次从 **LLM、视觉骨干、投影层** 三个子模块系统性剖析 LVLM（如 LLaVA）产生对象幻觉的根因，并提出针对性缓解措施。 | - 构建 **QA‑VisualGenome**（属性/关系幻觉）与 **QA‑FB15k**（认知幻觉）两套评估基准；<br>- 针对每个子模块提出消除幻觉的补偿或正则化方法。 | 实验证明所提方法在两套基准上显著降低 hallucination 率（具体数值未给出）。 |
| **VLF‑FFD：MLLM‑Enhanced Face Forgery Detection** | 通过 **Vision‑Language Fusion Network (VLF‑Net)** 与 **Explainability‑driven FaceForensics++ (EFF++)** 数据集，提升深度伪造检测的跨数据集鲁棒性。 | - EFF++ 在每帧提供文字注释，增强 MLLM 的视觉‑语言对齐；<br>- 三阶段训练实现视觉与文本特征的双向交互。 | 在跨数据集和同数据集评测中均取得 SOTA（具体指标未披露）。 |
| **Handling Imbalanced Pseudolabels for Vision‑Language Models with Concept Alignment and Confusion‑Aware Calibrated Margin** | 探索概念不匹配与概念混淆导致的伪标签类别不平衡，并提出 **概念对齐 + 混淆感知校准边距** 两大机制。 | - 对弱类别进行 margin 放大；<br>- 通过对齐模块降低概念错配；<br>- 在 6 个基准上相对 SOTA 提升 **6.29 %**。 | 代码已开源，适用于多种 VLM 细调场景。 |
| **RTV‑Bench: Benchmarking MLLM Continuous Perception, Understanding and Reasoning through Real‑Time Video** | 设计 **552 条视频 + 4 608 条 QA**，覆盖感知、理解、推理三个层级，评估 MLLM 在 **连续视频流** 中的表现。 | - 多时间戳提问与层级结构；<br>- 同时评测离线模型、实时模型与开源模型；<br>- 发现仅提升帧采样密度并不能保证性能提升。 | 结果显示当前实时模型虽优于离线模型，但仍远低于最强专有系统（Top‑1 仅 53.2 % 在多模态子集）。 |
| **R‑Bench: Graduate‑level Multi‑disciplinary Benchmarks for LLM & MLLM Complex Reasoning Evaluation** | 规模化的 **108 门学科、1 094 题（语言）** 与 **83 门学科、665 题（多模态）**，实现 **中英双语** 高难度推理测评。 | - 严格难度校准；<br>- 跨语言对齐；<br>- 对 GPT‑4o、DeepSeek‑R1、OpenAI o1 等模型进行全面评估。 | 最高的多模态模型（OpenAI o1）仅 **53.2 %** 正确率，暴露出跨模态复杂推理仍是瓶颈。 |

### 2. 大规模 3D 重建与渲染  
| 论文 | 核心贡献 | 方法亮点 | 评测/数据集 |
|------|----------|----------|--------------|
| **Switch‑NeRF++: Learning Heterogeneous Mixture of Scene Experts for Large‑scale Neural Radiance Fields** | 引入 **Heterogeneous Mixture of Hash Experts (HMoHE)**，在同一框架内实现 **可学习的场景划分** 与 **多分辨率 Hash 专家**，显著提升大规模（>6.5 km²）NeRF 的训练/渲染效率。 | - 基于 **Hash‑gating** 的稀疏门控网络；<br>- 每个专家拥有不同分辨率的 Hash 网格；<br>- 端到端联合优化的 Sparsely Gated MoE‑NeRF。 | 与 Switch‑NeRF 相比，训练加速 **8×**，渲染加速 **16×**，在 UrbanBIS 等大场景基准上实现 SOTA。 |
| **HandOcc: NeRF‑based Hand Rendering with Occupancy Networks** | 将 **Occupancy Network** 与 NeRF 结合，仅用 **3D 骨架** 即可生成高质量手部外观，突破传统依赖高精度网格的限制。 | - 通过占用体素解决手部交叉遮挡；<br>- 只需骨架输入，降低建模门槛；<br>- 在 **InterHand2.6M** 上实现 SOTA。 |
| **SignSplat: Rendering Sign Language via Gaussian Splatting** | 针对手语的细微、连续动作，改进 **Gaussian Splating** 的 **时序稠密化 + 正则化**，在 **少视角** 条件下仍能保持高保真度。 | - 采用 **自适应密度控制** 与 **剔除技术**；<br>- 强化 temporal consistency，防止出现“闪烁”。 |
| **GarmentGS: Point‑Cloud Guided Gaussian Splatting for High‑Fidelity Non‑Watertight 3D Garment Reconstruction** | 通过 **密集点云** 引导 **2D Gaussian** 的位移、展平、旋转，实现 **非浸水（non‑watertight）** 服装的快速高保真重建。 | - 10 分钟完成点云到 Gaussian 的全流程（相较传统数小时）；<br>- 生成单层网格，兼顾渲染与几何精度。 |
| **SparSplat: Fast Multi‑View Reconstruction with Generalizable 2D Gaussian Splatting** | 在稀疏视角下，利用 **MVS‑based 2DGS** 回归表面元参数，实现 **前馈** 3D 重建与新视角合成。 | - 结合预训练的视觉特征（foundation model）；<br>- 在 DTU、BlendedMVS、Tanks & Temples 上取得 Chamfer 距离最优。 |
| **Sparfels: Fast Reconstruction from Sparse Unposed Imagery** | 将 **3D Foundation Model** 的 **点云、相机初始化** 与 **2DGS** 融合，创新 **splatted color variance** 计算，使稀疏无姿态重建更稳健。 | - 只需 3 分钟完成稀疏、未配准图像的几何恢复；<br>- 在公开多视图数据集上实现 SOTA。 |
| **Point2Primitive: CAD Reconstruction from
