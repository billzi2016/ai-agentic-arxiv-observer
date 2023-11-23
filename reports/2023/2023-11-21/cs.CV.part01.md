# 2023-11-21 · cs.CV · Part 1/1

> 论文数：75 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑11‑21 cs.CV 论文日常研究动态报告**  
（共 75 篇论文，依据标题与摘要全文撰写，未进行任何捏造或推断）

---

## 一、热点方向概览

| 热点方向 | 论文数量（≈） | 核心技术趋势 |
|----------|--------------|--------------|
| **1. 多模态感知与零‑shot/跨模态学习** | 12 | 大语言模型（LLM）生成语义描述、跨模态对齐、知识增强、统一的视觉‑语言解释框架 |
| **2. 扩散模型在生成、增强与对齐中的深化应用** | 13 | 训练‑free 布局控制、深度‑可控扩散、基于人类偏好对齐、利用扩散模型合成自然对抗样本 |
| **3. 3D 场景理解与几何重建** | 11 | 端到端 3D 语义分割、NeRF 高效编码、隐式神经表示（SDF/UDF）与可调核回归、体素/点云分类与姿态估计 |
| **4. 医学影像 AI（分割、域适应、诊断标记）** | 10 | 低标注半监督、跨机构跨模态无监督域适应、量化硬件实现、基于稀疏标签的自监督对比学习 |
| **5. 行为/动作识别（包括婴儿、手术、透明物体）** | 8 | 专用婴儿动作数据集、融合多模态信息的 M‑Mixer、基于折射流的透明物体法向估计、时序因果抽象增强 |
| **6. 可靠性、鲁棒性与安全（检测伪造、对抗、量化）** | 9 | 纹理块特征检测 AI 生成图像、基于 von Mises 的角度连续损失（ABFL）、量化 minifloat 在 FPGA、权重扰动提升虹膜 PAD、自然对抗样本合成（SD‑NAE） |
| **7. 视觉‑语言交互与推理** | 7 | 循环解释 ReVisE、视觉‑语言大模型 ViLaM、知识‑增强 VQA (KNVQA)、大模型字幕提升 (ShareGPT4V)、视觉程序自动回馈 (De‑fine) |
| **8. 其它创新** | 5 | 量子退火图割 (Q‑Seg)、多视角运动捕捉 (BundleMoCap)、基于时间顺序学习的 UVDA (GLAD)、无线 AR 船只检测、文本驱动 3D 纹理 (Text‑Guided Texturing) |

> **整体趋势**：2023 年底，**跨模态知识融合**（LLM、视觉‑语言对齐）与 **扩散模型的实用化**（从单纯图像合成到训练‑free 控制、从大模型对齐到自然对抗样本），是本日主要推动力；在 3D 场景和医学影像上，**轻量化与硬件友好**（FPGA 小数、量化、单帧自监督）以及 **跨域自监督**（自监督对比、深度一致性）不断增强模型的可部署性。

---

## 二、代表性工作与技术要点

### 1. 多模态感知与零‑shot学习

| 编号 | 题目 | 关键贡献 | 方法亮点 | 实验与数据 |
|------|------|----------|----------|------------|
| **[2]** | *Boosting Audio‑visual Zero‑shot Learning with Large Language Models* | **KDA** 框架，利用 **LLM 生成描述句** 为每个未见类别提供丰富的音‑视特征；提出 **knowledge‑aware adaptive margin loss** 以区分相似事件。 | 直接把 LLM 生成的大量文本转化为多模态特征，避免复杂网络结构。 | 在三个主流音视零‑shot数据集上超越 SOTA。 |
| **[8]** | *Enhancing Visual Grounding and Generalization: A Multi‑Task Cycle Training Approach for Vision‑Language Models* | **ViLaM** 大模型，循环训练 **REG ↔ REC**（生成 ↔ 理解）提升定位与语言一致性；支持 **region‑level、pixel‑level** 多任务；利用 LLM 丰富指令集提升 **open‑set / few‑shot** 泛化。 | 循环训练实现 “生成‑理解” 双向约束，显著提升多任务 VG 表现。 | 在公开 VG 数据集以及医学场景中均表现领先；提供公开数据与代码。 |
| **[44]** | *KNVQA: A Benchmark for evaluation knowledge‑based VQA* | 提出 **KNVQA‑Eval** 用 **人类判断** 评估 LVLM 的事实性；构建 **KNVQA** 数据集，关注 **object hallucination** 与 **factual accuracy**。 | 将知识‑驱动的 VQA 与大模型评估关联，提供细粒度的 **逻辑一致性** 指标。 | 代码与数据即将公开，已用于多模型基准测试。 |
| **[56]** | *ShareGPT4V: Improving Large Multi‑Modal Models with Better Captions* | 收集 **1.2 M** 高质量描述（源自 **GPT‑4‑Vision**），形成 **ShareGPT4V** 数据集；在 **SFT** 与 **预训练** 两阶段提升 **LLaVA‑7B、LLaVA‑1.5‑13B、Qwen‑VL‑Chat‑7B** 的 MME/​MMBench 分数。 | 高质量文本显著提升 LMM 的对齐与推理能力，证明 **数据层面** 的瓶颈。 | 公开数据集与 **ShareGPT4V‑7B** 模型，已在多数多模态基准上占优。 |
| **[15]** | *From Wrong To Right: A Recursive Approach Towards Vision‑Language Explanation* | **ReVisE** 递归生成答案与解释；利用 **循环特征‑条件化** 直至答案收敛；在 **VCR、VQA‑X** 上以 **5 %** 人工解释实现 **BLEU‑1** 上最高提升。 | 通过多步自纠正，有效提升解释质量并提供 **few‑shot 自训练** 超参数。 | 代码未公布，但实验结果已经公开。 |
| **[66]** | *SPOT! Revisiting Video‑Language Models for Event Understanding* | **SPOT Prober** 将视频抽取为 **<S,P,O,Attr,TS>** 事件三元组；系统性制造 **负事件** 进行硬负样本训练；证明多数现有模型难以辨别细粒度事件差异。 | 通过 **事件级别** 对齐检验视频‑语言模型的细粒度理解。 | 实验显示加入负样本后模型显著提升事件辨别能力。 |
| **[31]** | *Convolutional Neural Networks for Neuroimaging in Parkinson's Disease: Is Preprocessing Needed?* | 对比 **有/无空间‑强度归一化** 的 CNN 在 **PET‑FDG / FP‑CIT SPECT** 上的表现，发现 **3D‑AlexNet** 能自行学习空间差异，**强度归一化** 仍然关键。 | 对传统医学图像前处理的必要性提出新证据，暗示 **CNN 位置不变性** 已足够。 | 在 94.1 % 准确率、AUC 0.984 的实验中验证。 |

> **共性**：所有工作都在 **“从语言/知识生成/约束多模态特征”** 方向发力，强调 **数据层面的高质量语义信息**（LLM 生成描述、长文本指令、事件三元组）对提升 **zero‑shot / few‑shot** 能力的重要性。

### 2. 扩散模型的生成、增强与对齐

| 编号 | 题目 | 关键贡献 | 方法细节 | 实验与效果 |
|------|------|----------|----------|-----------|
| **[7]** | *Generating Progressive Images from Pathological Transitions via Diffusion Model* | 提出 **ADD（Adaptive Depth‑controlled Diffusion）** 在仅 <500 张真实样本的情况下，生成 **病理进阶图** 并配以 **软标签**；采用 **双向扩散 + 混合注意** 维持局部‑全局特征平衡。 | 对小数据集的 **跨域迁移** 采用深度控制，提升生成多样性与下游分类。 | 在两病理数据集上显著提升生成多样性和分类性能。 |
| **[9]** | *LoCo: Locally Constrained Training‑Free Layout‑to‑Image Synthesis* | **LAC（Localized Attention Constraint）** 通过自注意力像素相似度实现精确 **对象位置**；**PTC（Padding Token Constraint）** 利用被忽视的 padding token 纠正外观‑布局不一致。 | 完全 **training‑free**，兼容现有文本‑图像/布局‑图像模型。 | 在多个基准上超越已有 **training‑free** 方法（定量+定性）。 |
| **[11]** | *Stable Diffusion For Aerial Object Detection* | 结合 **稀疏‑密集 ROI 提取**、**LoRA 微调**、**Copy‑Paste** 合成稀疏‑密集空中目标；解决 **SD** 与 **稀疏空中目标** 的语义差距。 | 低成本微调 + 合成数据提升航拍检测 mAP。 | 实验显示对 DOTA/​HRSC2016 目标检测显著提升。 |
| **[43]** | *GPT4Motion: Scripting Physical Motions in Text‑to‑Video Generation via Blender‑Oriented GPT Planning* | GPT‑4 自动生成 **Blender 脚本**，使用物理引擎生成统一运动轨迹，再交给 **Stable Diffusion** 生成视频；实现 **刚体掉落、布料摆动、液体流动** 的物理一致性。 | **训练‑free**，通过 **LLM + 3D 仿真 + Diffusion** 三段管线。 | 在三类物理场景上实现高质量、运动连贯的视频。 |
| **[63]** | *Diffusion Model Alignment Using Direct Preference Optimization* | 将 **DPO（Direct Preference Optimization）** 直接移植至 **Stable Diffusion XL‑1.0**；利用 **Pick‑a‑Pic** (851 K 人类对比) 进行 **人类偏好对齐**，并推出 **AI‑feedback 变体**。 | 通过 **ELBO** 重新表述 DPO，使其适用于扩散模型的 **对数似然**。 | 对齐后模型在 **视觉吸引力** 与 **文本‑一致性** 上均超越原版 SDXL‑1.0 与其 refinement 版。 |
| **[69]** | *SD‑NAE: Generating Natural Adversarial Examples with Stable Diffusion* | 将 **Stable Diffusion** 作为 **可微生成器**，在 **类标签 token** 上做梯度扰动，以 **目标分类器梯度** 为导向生成 **自然对抗样本**（保留类属性但误导分类器）。 | 通过 **ELBO‑导向的 token 优化** 实现 **可控对抗生成**。 | 在 ImageNet/​CIFAR‑10 等上产生高效 NAEs，验证了对抗测试的新路径。 |
| **[55]** | *Intrinsic Image Decomposition via Ordinal Shading* | 两阶段 **Ordinal Shading** + **高分辨率融合**，使用 **shift‑ &‑scale‑invariant loss** 产生顺序阴影；并通过 **伪标签** 生成密集训练数据。 | 强调 **顺序** 而非绝对数值，兼顾全局一致性与局部细节。 | 与 SOTA 比在真实摄影图像上实现更好的显著性（颜色 / 重光）分离。 |
| **[62]** | *Text‑Guided Texturing by Synchronized Multi‑View Diffusion* | 将 **多视角扩散** 过程同步（每一步窗口共享去噪内容），避免传统 **投影‑inpaint** 的纹理不一致。 | 通过 **latent blending** 实现视角间的 **早期共识**。 | 在纹理一致性上显著优于现有方法，尤其在高细节对象上。 |
| **[64]** | *Q‑Seg: Quantum Annealing‑Based Unsupervised Image Segmentation* | 将 **像素图割** 映射到 **D‑Wave Advantage** 量子比特拓扑，利用 **量子退火** 进行全局最优分割。 | 首个针对 **商用量子硬件** 的图像分割实现。 | 在合成与地球观测数据上跑出比 Gurobi 更快的运行时。 |
| **[57]** | *Physics‑guided Shape‑from‑Template: Monocular Video Perception through Neural Surrogate Models* | 使用 **预训练神经代理模型**（可微分渲染）加 **物理仿真约束**，在 **400‑500×** 加速下完成 **布料 SfT**；同时能够逆向估计 **弹性参数**。 | 将 **物理模拟** 与 **神经渲染** 融合，实现更稳健、快速的单目动网格重建。 | 实验在真实手机视频上展示高质量、快速的重建。 |

> **共性趋势**：从 **“扩散模型仅生成图片”** 到 **“跨模态控制、物理一致、数据增强、对齐偏好”** 的全链路拓展；同时出现 **训练‑free** 或 **低成本微调** 方案，以降低大模型部署门槛。

### 3. 3D 场景感知、几何重建与隐式表达

| 编号 | 题目 | 关键贡献 | 方法要点 | 实验结果 |
|------|------|----------|----------|----------|
| **[4]** | *Instance‑aware 3D Semantic Segmentation powered by Shape Generators and Classifiers* | 引入 **形状生成器 + 分类器** 进行 **实例级重建** 与 **分类**；在 Waymo、SemanticKITTI、ScanNetV2 上显著提升分割 mIoU。 | 多任务（重建+分类）约束特征，使其兼具 **结构信息** 与 **局部细节**。 | 在 3 大公开基准中均优于现有方法。 |
| **[20]** | *Two Views Are Better than One: Monocular 3D Pose Estimation with Multiview Consistency* | **一致性损失** 只在训练阶段使用 **同步
