# 2024-04-16 · cs.CV · Part 1/1

> 论文数：87 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑04‑16 cs.CV （计算机视觉）每日研究动态报告  

**概览**  
本日共收录 **87 篇** 论文，覆盖了 **Vision‑Language / 多模态大模型的可靠性与效率、能耗友好的神经网络、1️⃣ 新数据集与基准、2️⃣ 3D 生成与渲染、3️⃣ 高效超分辨率与表征学习、4️⃣ 可靠性（不确定性、开放集合、对抗安全）以及 5️⃣ 医学/工业/遥感等跨域应用**。  

下面按 **研究热点 → 代表性工作 → 方法创新 → 趋势与展望** 的结构进行系统梳理，力求每篇论文的核心贡献、技术细节、实验场景与数据集均有呈现，帮助非专业读者快速把握前沿动向。  

---

## 一、热点方向一：Vision‑Language 与多模态大模型的可靠性、可控性与高效部署  

| 方向 | 代表性论文 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|------------|----------|----------|-----------|
| **1.1 黑盒视觉语言模型的选择性预测** | 【1】*Consistency and Uncertainty: Identifying Unreliable Responses From Black‑Box Vision‑Language Models for Selective Visual Question Answering* | 首次在 **黑盒**（仅提供 API）视觉‑语言模型（VLM）上探讨 **selective prediction**（不确定时拒答）。提出 **neighborhood consistency**：对同一视觉问题的“邻近”变体（通过小型代理模型采样）得到的答案一致性用于评估可靠性。 | ① 采用代理模型近似采样视觉空间的邻域；② 在 **adversarial** 与 **out‑of‑distribution** 场景下均可检测不可靠答案；③ 不要求被评估模型内部权重或再训练。 | 在公开的 VQA 数据集（包括 OOD 设置）上对 GPT‑4‑V、LLaVA 等黑盒模型进行评估，显著提升准确率与召回率。 |
| **1.2 大模型幻觉抑制的指令调优** | 【21】*Prescribing the Right Remedy: Mitigating Hallucinations in Large Vision‑Language Models via Targeted Instruction Tuning* | 发现不同 LVLM（Large Vision‑Language Model）**幻觉概念分布有显著差异**，统一的数据集难以覆盖。提出 **DFTG**：先诊断模型特有幻觉，再生成 **针对性指令数据** 进行微调。 | 两阶段管线——① 幻觉诊断（从模型输出与图像中抽取异常概念）；② 目标化指令生成（基于诊断结果人工或自动生成）。| 在 **hallucination benchmark**（如 LLaVA‑Bench）上相较于通用指令集提升 **10%‑15%** 的一致性分数。 |
| **1.3 视觉语言模型的对抗鲁棒性** | 【22】*Efficient Generation of Targeted and Transferable Adversarial Examples for Vision‑Language Models Via Diffusion Models* | 将 **Diffusion** 用于生成 **自然、具目标语义的对抗样本**，实现对 LVLM 的 **快速、可转移** 攻击。 | - 采用 **Adaptive Ensemble Gradient Estimation** 在 diffusion 逆过程调节 score；<br>- **GradCAM‑guided Mask** 将对抗信号散播至全图，提高转移性；<br>- 与传统迭代攻击相比 **5‑10×** 加速。 | 成功攻击包括 **GPT‑4V、LLaVA、BLIP‑2** 等多家商业或开源 VLM，实验显示目标成功率提升约 **12%**。 |
| **1.4 视觉‑语言导航的因果学习** | 【7】*Vision‑and‑Language Navigation via Causal Learning* | 通过 **因果推断** 消除 VLN（Vision‑Language Navigation）中数据偏差带来的错误关联。提出 **GOAT**（Generalized cross‑modal causal transformer）。 | - **Back‑door/Front‑door adjustment causal learning (BACL/FACL)** 用于显式消除潜在混淆变量；<br>- **Cross‑modal Feature Pooling (CFP)** + 对比学习，提升跨模态表征。 | 在 **R2R、REVERIE、RxR、SOON** 四大 VLN 基准上超越前 SOTA 并在泛化实验中显著降噪。 |
| **1.5 多模态大模型的轻量化** | 【6】*Med‑MoE: Mixture of Domain‑Specific Experts for Lightweight Medical Vision‑Language Models* | 为 **医疗多模态任务** 提供 **Mixture‑of‑Experts** 框架，只激活 **30‑50%** 参数即可完成 **VQA** 与 **图像分类**。 | - **三阶段学习**：多模态对齐 → 指令调优 + 路由器训练 → 域专属 MoE 微调；<br>- 采用 **可训练路由器** 在不同专家之间进行动态选择。 | 在 **VQA‑RAD、SLAKE、Path‑VQA** 数据集上与同等规模的专属模型持平或略优。 |

**趋势解读**  
- **可靠性评估（选择性预测、幻觉诊断）** 正在从 **后处理** 向 **训练阶段调控** 迁移。  
- **因果学习** 与 **指令微调** 成为降低跨模态偏差的关键工具。  
- **Diffusion** 逐步渗透到 **对抗安全** 与 **数据生成** 中，提供更自然的扰动。  
- **Mixture‑of‑Experts** 为 **资源受限** 环境提供了 **可激活子网络** 的思路，为未来的 **边缘部署** 打下基础。

---

## 二、热点方向二：能耗友好的神经网络（Spiking、SNN/SGNN）与轻量模型  

| 方向 | 代表性论文 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|------------|----------|----------|-----------|
| **2.1 脉冲图卷积网络用于骨骼动作识别** | 【2】*MK‑SGN: A Spiking Graph Convolutional Network with Multimodal Fusion and Knowledge Distillation for Skeleton‑based Action Recognition* | 首次把 **Spiking Neural Network (SNN)** 与 **Graph Convolutional Network (GCN)** 融合，用 **脉冲** 表征 **骨骼序列**，实现 **>98%** 能耗降低。 | - **Spiking Multimodal Fusion (SMF)** 将多模态骨骼（位置、速度等）转为脉冲特征；<br>- **Self‑Attention Spiking Graph Convolution (SA‑SGC)** 捕获空间关系；<br>- **Spiking Temporal Convolution (STC)** 捕捉时序；<br>- **两阶段知识蒸馏**（中间层+软标签）提升性能。 | 在 **NTU‑RGB+D、PKU‑MMD** 等骨骼动作基准上，能耗比传统 GCN 低 **98%**，识别精度略高于 SOTA SNN。 |
| **2.2 多模态点云与回收的步态识别** | 【4】*GaitPoint+: A Gait Recognition Network Incorporating Point Cloud Analysis and Recycling* | 将 **silhouette** 与 **3D point‑cloud**（骨骼）联合，提出 **Recycling Max‑Pooling** 重新利用在 max‑pooling 中被丢弃的关键点。 | - 将骨骼关键点视作 **3D 点云**，通过轻量点云处理提取特征；<br>- 细粒度 **点点回收**（elbow、ankle 等）通过 **Recycling Max‑Pooling** 增强特征；<br>- 与 **CNN‑silhouette** 主干低计算开销。 | 在 **CASIA‑Gait、OU‑MVR** 等步态数据集上，加入点云特征提升 **≈2%** 准确率，回收模块再增 **≈0.5%**。 |
| **2.3 大规模模型压缩与加速** | 【32】*Comprehensive Survey of Model Compression and Speed up for Vision Transformers* | 对 **ViT** 体系的 **量化、低秩近似、知识蒸馏、剪枝** 四大压缩手段进行系统梳理，并给出 **组合策略**。 | - 大量实验对比 **参数、FLOPs、精度** 权衡；<br>- 对 **边缘设备** 适配的 **Pareto 前沿** 进行可视化。 | 为后续 **MobileNetV4** 与 **ViT‑微调** 的压缩实验提供基准。 |
| **2.4 新一代移动端通用模型** | 【44】*MobileNetV4 – Universal Models for the Mobile Ecosystem* | 引入 **Universal Inverted Bottleneck (UIB)** 与 **Mobile MQA** 注意力块，兼容 **CPU、DSP、GPU、Apple Neural Engine、Edge‑TPU**。 | - **UIB** 统一 **Inverted Bottleneck、ConvNext、FFN、ExtraDW**；<br>- **Mobile MQA** 在移动加速器上实现 **39%** 加速；<br>- 自动化 **NAS** 与 **蒸馏** 提升精度至 **87%** ImageNet。 | 在 **Pixel 8 Edge‑TPU** 上 3.8 ms 推理，评价指标在多平台上均为 **Pareto‑optimal**。 |

**趋势解读**  
- **脉冲化（Spiking）** 正在与 **图结构** 深度融合，成为 **能源敏感** 端侧任务（如动作识别、步态鉴别）的新方向。  
- **特征回收**（Recycling Max‑Pooling）展示了在 **轻量化** 前提下提升 **信息利用率** 的潜力。  
- **模型压缩** 与 **跨平台统一架构**（MobileNetV4）持续渗透到实际设备，推动 **“一次训练，多端部署”**。  

---

## 三、热点方向三：新数据集与基准（热成像、医学、遥感、3D、工业等）  

| 方向 | 代表性论文 | 数据集概述 | 关键实验 |
|------|------------|------------|----------|
| **3.1 长波红外（LWIR）姿态估计** | 【3】*LWIRPOSE: A novel LWIR Thermal Image Dataset and Benchmark* | **2,400+** 高质量 **LWIR** 热图，配 **2D 人体关键点**，7 位演员执行坐、吃、走等日常动作。 | 基于 **HRNet、OpenPose** 在热图上微调，取得 **AP≈0.62**，为热成像姿态提供首个基线。 |
| **3.2 医学手部姿态（Biophysical）** | 【5】*MS‑MANO: Enabling Hand Pose Tracking with Biomechanical Constraints* | 将 **MANO** 手部参数模型与 **肌肉-肌腱动力学** 相结合，形成 **MS‑MANO**；提出 **BioPR**（simulation‑in‑the‑loop pose refinement）框架。 | 在 **MyoSuite**、**BigHand2.2M** 上比原始 MANO 提升 **≈3%** 关键点误差，生成更自然的手部运动。 |
| **3.3 医学 VLM 多专家** | 【6】(已在一节) | 见 **Med‑MoE** 章节。 |
| **3.4 城市交通场景理解** | 【9】*PreGSU‑A Generalized Traffic Scene Understanding Model for Autonomous Driving* | 使用 **Graph Attention Network** 预训练于 **Virtual Interaction Force (VIF)** 与 **Masked Road Modeling (MRM)** 两大自监督任务。 | 在 **nuScenes、Argoverse** 上分别用于 **轨迹预测** 与 **意图识别**，整体 **mAP** 与 **ADE** 与单任务基线持平或更好。 |
| **3.5 跨域少样本行人检索** | 【13】*From Data Deluge to Data Curation: A Filtering‑WoRA Paradigm for Efficient Text‑based Person Search* | 通过 **cross‑modality relevance** 过滤合成数据，保留关键样本；采用 **Weighted Low‑Rank Adaptation (WoRA)** 仅微调少量参数。 | 在 **CUHK‑PEDES** 上取得 **mAP 67.02%**，训练时间下降 **≈20%**。 |
| **3.6 表格结构与内容 OCR** | 【14】*TC‑OCR: TableCraft OCR for Efficient Detection & Recognition of Table Structure & Content* | 端到端流水线整合 **DETR, CascadeTabNet, PP‑OCR v2**；在 **ICDAR‑2019** 等数据上 **IOU 0.96**、OCR 精度 **78%**，比 Table‑Transformer 提升约 **25%**。 |
| **3.7 医学显微镜自监督** | 【8】*Masked Autoencoders for Microscopy are Scalable Learners of Cellular Biology* | 规模化 **MAE**（ViT‑Backbone）在 **RPI‑93M**、**JUMP‑CP** 等上训练，提出 **Channel‑agnostic MAE (CA‑MAE)** 兼容不同通道数。 | 相比弱监督分类提升 **11.5%**（相对）在生物关系召回上；跨数据集 **zero‑shot** 能力显著。 |
| **3.8 3D 高质量文本纹理** | 【12】*EucliDreamer: Fast and High‑Quality Texturing for 3D Models with Depth‑Conditioned Stable Diffusion* | 将 **Depth‑conditioned Stable Diffusion** 与 **Score Distillation Sampling** 相结合，显式 **隐式表面纹理** 通过深度图引导。 | 在 **Objaverse** 上用户调研表明主观满意度 **>85%**，收敛速度是 DreamFusion **2×**。 |
| **3.9 大规模 3D 城市纹理风格化** | 【59】*StyleCity: Large‑Scale 3D Urban Scenes Stylization* | 将 **vision‑and‑text** 的 2D 风格引导转为 **3D 神经纹理场**，并利用 **Diffusion** 生成 **全景天幕**。 | 在 **RexCity**, **MegaCity** 等大型城市模型上实现 **>90%** 用户喜好提升，兼容常规渲染管线。 |
| **3.10 多人姿态跟踪与注视** | 【67】*GazeHTA: End‑to‑end Gaze Target Detection with Head‑Target Association* | 端到端预测 **head‑target** 配对，使用 **预训练 diffusion 模型** 作为视觉特征；在 **GazeFollow**、**VideoAttentionTarget** 上突破 **+6%** mAP。 |
| **3.11
