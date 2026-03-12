# 2026-03-11 · cs.CV · Part 1/1

> 论文数：111 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑03‑11 计算机视觉（cs.CV）日度研究动态报告  
**共计 111 篇论文**（第 1/1 部分）  

> **报告撰写原则**  
> - 只依据摘要原文描述，严格不捏造信息。  
> - 保留所有专有名词、模型、数据集、方法的英文原文。  
> - 逐篇覆盖核心贡献、创新点、实验对象与任务场景。  
> - 同一研究方向的论文先归纳共性，再逐篇指出差异与亮点。  
> - 结构化呈现：热点方向 → 代表性工作 → 新颖方法 → 值得关注的趋势 → 细分子方向的逐篇要点。  
> - 在每个小节中适当加入科普性解释，使非专业读者能够把握技术要旨。  

---

## 1. 本日热点方向概览  

| 序号 | 方向 | 涉及篇数（≈） | 关键技术关键词 |
|------|------|----------------|----------------|
| **A** | **多模态视觉语言模型（VLM / MLLM）与推理** | 30+ | Vision‑Language‑Action (VLA)、Chain‑of‑Thought (CoT)、intrinsic reasoning、reasoning‑aware RL、geometry‑aware perception、hallucination抑制、计数/属性推理、可解释性 |
| **B** | **Diffusion 与生成模型的效率/控制/真实性提升** | 25+ | 训练‑free、条件退化 Guidance、单步/少步采样、噪声调制、嵌入压缩、图像风格迁移、反事实干扰、Watermark/Attribution、Fast‑diffusion、Flow‑Matching 结构改进 |
| **C** | **3D 重建 & Gaussian Splatting** | 13+ | P‑GSVC、PolGS++、Splat2Real、InstantHDR、LiTo、S2D、GGPT、P‑GSVC、极化 Gaussian Splatting、点云‑到‑稠密提升 |
| **D** | **视频生成、时空推理与去噪** | 9+ | Motion Forcing、Frames2Residual、DeepIntuit、Video‑Quality‑aware CoT 长度预测、Video‑Action 可靠性提升 |
| **E** | **医学影像、跨模态诊断与生成** | 12+ | 医学图像合成、视觉‑引导文本解耦、跨模态大模型在药物、超声、CT、MRI 上的任务适配 |
| **F** | **数据集、基准与评估框架** | 11+ | StructDamage、IMTBench、WanderBench、PET‑F2I、CTG 2.0、Traffic‑VQA、eLasmobranc、VisualLeakBench、IMTBench 等 |
| **G** | **鲁棒性、对抗与安全** | 9+ | ROVA、Fuel Gauge、CIPHER、Backdoor‑方向、Visual‑Fading、Counterfactual Perturbations、Hallucination Suppression、Random Watermarking |
| **H** | **高效推理、Token/层压缩、轻量化** | 12+ | One Token Two Fates、UniCompress、TPRL、FMVR、Just‑in‑Time、Bilevel Layer‑Positioning LoRA、Sparse Task Vector Mixup、SLiM、Decoder‑Free Masked Modeling |
| **I** | **知识迁移、全局/多任务学习** | 7+ | UniPINN（多流 Navier‑Stokes）、STEPH（跨癌种 WSIs 知识迁移）、TractoRC（Tractography 注册+聚类）、UniStitch（语义+几何对齐的图像拼接） |
| **J** | **细粒度视觉推理（姿态、动作、计数、属性）** | 8+ | Multi‑Person Pose OCpose、Concept‑Gated Visual Distillation、GroundCount、Counting‑Hallucination 抑制、Super Neurons、Hierarchical Multi‑Agent在超声、Action‑Centric VLA、SignSparK 等 |

> **总体趋势**：跨模态模型（VLM/MLLM）正从“模仿学习”转向“内在推理（intrinsic reasoning）”、**可执行计划（action‑of‑thought）**以及**主动几何感知**；Diffusion 生成模型正聚焦 **推理可控、效率提升与防伪**；**3D Gaussian Splatting** 及其几何/极化扩展成为高质量稀疏视图下的主流 3D 重建手段； **轻量化/Token‑压缩** 通过 RL、随机水印或层次化 LoRA 等手段实现了大模型在资源受限环境下的部署可能。

---

## 2. 多模态视觉语言模型（VLM / MLLM）与推理  

### 2.1 共性技术脉络  

| 共性点 | 说明 |
|-------|------|
| **从模仿到推理** | 多篇论文强调摆脱单纯的特征模仿，加入 *intrinsic reasoning*（DeepIntuit）或 *action‑of‑thought*（GeoAoT）等内在推理模块，使模型在开放实例或复杂任务中表现更稳健。 |
| **强化学习或策略优化** | DeepIntuit 采用 *Group Relative Policy Optimization (GRPO)* 对 VLM 进行强化学习微调；World2Act 使用 *contrastive matching* 优化 latent action 对齐；DynVLA 通过 *Dynamics Tokenizer* 进行前置动力学推理。 |
| **几何/空间感知的显式引入** | GeoSense、GeoAoT、GeoSense、GeoAoT、GeoSense 引入独立的 *geometry* 通道或 *geometric necessity perception*；GeoSense 通过自监督的空间‑aware fine‑tuning 数据集激活模型主动使用几何信息。 |
| **推理可解释性 / 信息校准** | One Token Two Fates 通过 *Synergistic Visual Calibration* 与 *Causal Representation Calibration* 两种 token 操作提升视觉-语言平衡；CIPHER 通过 *counterfactual image perturbations* 定义视觉‑hallucination 子空间并在推理时投影消除；GroundCount 引入 *object detection* 的显式计数 grounding。 |
| **链式思考长度预测** | Fuel Gauge 通过 *hidden “fuel”* 参数预测 CoT 长度，以提前分配 KV‑cache；该思路为 LMM 服务端资源管理提供了新视角。 |
| **训练‑free / 推理‑time 调整** | 多篇工作（One Token Two Fates、CIPHER、Fuel Gauge、FMVR、UniCompress）在 **不再需要重新训练** 的前提下完成模型校正或压缩，凸显大模型部署的“后处理”方向。 |
| **任务场景** | - **视频分类/动作**（DeepIntuit、Motion Forcing、Frames2Residual）<br>- **机器人操控与抓取**（Concept‑Gated Visual Distillation、World2Act、RC‑NF）<br>- **导航与定位**（WanderBench、WalkGPT）<br>- **细粒度计数/属性推理**（GroundCount、Super Neurons）<br>- **图像/视频翻译/字幕**（IMTBench、IMTBench）<br>- **结构化评估（CG）**（R4‑CGQA） |

### 2.2 代表性工作详解  

| 编号 | 论文标题 | 关键创新 | 任务/实验 | 主要实验发现 |
|------|----------|----------|-----------|--------------|
| **[1]** | *From Imitation to Intuition: Intrinsic Reasoning for Open‑Instance Video Classification* | **DeepIntuit**：先冷启动监督对齐 → GRPO 强化学习提升推理一致性 → “Intuitive Calibration” 用 VLM 生成的推理轨迹训练分类器 | 开放实例视频分类（跨类内差异极大） | 与传统特征模仿模型相比，显著提升分类准确率，证实“直觉推理”优于单纯模仿 |
| **[2]** | *Fuel Gauge: Estimating Chain‑of‑Thought Length Ahead of Time in Large Multimodal Models* | 通过隐藏 “fuel” 参数 **预测 CoT 长度**，实现 KV‑cache 预分配和 CoT 长度调节 | 文本、图文、视频问答基准（GPQA‑Diamond 等） | 预测误差比基线下降 > 50%，内存分配频率降低 13.37× |
| **[3]** | *Overcoming Visual Clutter in Vision Language Action Models via Concept‑Gated Visual Distillation* | **CGVD**：指令分解为 safe / distractor，双层目标细化 + Fourier‑based inpainting 实现视觉噪声抑制 | 高度杂乱的机器人抓取操作 | 成功将成功率从 43% 提升至 77.5%，有效防止特征稀释 |
| **[6]** | *One Token, Two Fates: A Unified Framework via Vision Token Manipulation Against MLLMs Hallucination* | **SVC**（Augmented token 融合）+ **CRC**（pruned token 负样本）双路 token 处理 | LLaVA‑1.5 多任务基准 | POPE 准确率提升约 2%（几乎无感的 1.06× 推理时延） |
| **[8]** | *GeoSense: Internalizing Geometric Necessity Perception for Multimodal Reasoning* | 单独 **geometry** 通道 + *空间感知自监督微调*，让模型自行判断何时使用几何信息 | 多空间推理基准（3D 关系、2D‑3D 融合） | 大幅提升几何推理准确率，且不牺牲 2D 视觉任务 |
| **[14]** | *SignSparK: Efficient Multilingual Sign Language Production via Sparse Keyframe Learning* | 稀疏关键帧 + **Conditional Flow Matching (CFM)**，实现 3D sign avatar 生成 | 四语种 SLP（SMPL‑X、MANO） | 采样步数 < 10，达到最佳多语言基准；支持关键帧‑到‑姿势编辑 |
| **[16]** | *Learning to Wander: Improving the Global Image Geolocation Ability of LMMs via Actionable Reasoning* | **WanderBench**（32 K 全景、可交互图）+ **GeoAoT**（生成行动计划） | 全球定位（可旋转、移动） | 19 大模型实验显示 GeoAoT 在动态环境中定位精度显著提升 |
| **[30]** | *UniStitch: Unifying Semantic and Geometric Features for Image Stitching* | **Neural Point Transformer (NPT)** 将稀疏关键点映射为稠密语义特征 + **AMoE** 自适应混合专家 | 多视角拼接基准 | 在保持或超越 SOTA 的前提下，实现统一语义‑几何特征融合 |
| **[38]** | *Are Video Reasoning Models Ready to Go Outside?* | **ROVA**：基于 spatio‑temporal corruption 的 **Robustness‑aware Consistency Reward**，难度感知在线自适应训练 | PVRBench、UrbanVideo、VisBench（真实扰动） | 在 35%/28% 的准确率下降场景中，ROVA 将相对提升 24%（准确率）+9%（推理） |
| **[44]** | *WalkGPT: Grounded Vision‑Language Conversation with Depth‑Aware Segmentation for Pedestrian Navigation* | **MSQP** 多尺度查询投影 + **CTP** 区域对齐损失，为导航提供像素级分割+深度 | Pedestrian‑view 图像问答（PAVE 基准） | 在保持自然语言交互的同时，实现 0 % 流程失败的安全感知 |
| **[71]** | *GroundCount: Grounding Vision‑Language Models with Object Detection for Mitigating Counting Hallucinations* | **Prompt‑based augment**：先用检测模型计数，再以结构化 prompt 融入 VLM | 多模型计数基准（Ovis2.5‑2B 等） | 计数准确率最高提升至 81.3%（+6.6 pp），并实现 22% 推理加速 |
| **[84]** | *Frequency‑Modulated Visual Restoration for Matryoshka Large Multimodal Models* | **FMVR**：对少量 visual token 进行 **AvgPool / MaxPool** 分频、轻量调制后再送入 *Matryoshka* 视觉‑token 生成器 | LLaVA‑1.5‑7B 等多模态基准 | 以 89% FLOPs 压缩仍保持近 100% 准确率 |
| **[96]** | *Taming Vision Priors for Data Efficient mmWave Channel Modeling* | 融合 **VLM** 语义嵌入 → 初始材料电磁属性 → **Sionna** 可微射线追踪微调 | 室内/户外 mmWave 场景 | 渠道测量需求降低 10×，时延展开误差下降 59% |
| **[97]** | *VisualLeakBench: Auditing the Fragility of Large Vision‑Language Models against PII Leakage and Social Engineering* | 1 k 合成图像 + 50 实际截图 → 评估 OCR 注入、PII 泄露 | 四大前沿 LLM（GPT‑5.2、Claude 4、Gemini‑3 Flash、Grok‑4） | Claude 4 在 PII 泄露上表现最差（74.4% ASR），防护 Prompt 能显著削减泄露，提示安全性仍是瓶颈 |
| **[104]** | *Language‑Guided Token Compression with Reinforcement Learning in Large Vision‑Language Models* | **TPRL**：将 token 剪枝建模为序
