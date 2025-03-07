# 2025-03-05 · cs.CV · Part 1/1

> 论文数：88 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2025‑03‑05 cs.CV 每日研究动态报告  
**共 88 篇论文**（第 1 / 1 部分）  

---  

### Ⅰ 报告框架  

| 章节 | 内容要点（本报告） |
|------|-------------------|
| **1. 热点方向概览** | 总结本日出现的 7 大研究热点：① 轻量化与硬件友好化、② 多模态/跨模态学习、③ Diffusion 与生成模型的渗透、④ 4D / 时空几何表示、⑤ 事件相机 & 高速视觉、⑥ 安全、鲁棒与公平性、⑦ 数据/标注‑驱动的范式转变。 |
| **2. 代表性工作** | 每个热点挑选 2–3 篇最具代表性的论文，详细阐述其核心贡献、技术细节、实验设置与结果。 |
| **3. 同向多篇对比** | 对同一方向的多篇论文（如量化、视觉‑语言对齐、深度学习安全）先概括共性，再逐篇指出创新点与优势。 |
| **4. 新颖方法解析** | 对出现的 **新方法/新框架**（如 AHCQ‑SAM、RVAFM、NTR‑Gaussian、D‑SNS、BAT、PATNet、DSPNet、L2RDaS、GEN3C、GuardDoor 等）进行技术细节拆解，帮助非专业读者“看得懂”。 |
| **5. 趋势与展望** | 基于所有论文的技术走向，归纳未来 1‑2 年内可能出现的研究热点与潜在突破口。 |

---  

## 2 热点方向概览  

| 热点 | 出现篇数（占比） | 代表性关键词 |
|------|----------------|--------------|
| **① 轻量化 / 硬件友好化** | 13 | Post‑Training Quantization、FPGA、Mobile‑Stereo、Re‑parameterization、Vertical‑Attention、Hybrid Quantizer、Fast‑Inference、Edge‑Device |
| **② 多模态 / Vision‑Language 对齐** | 12 | Vision‑Language Model、Contrastive Loss Scheduling、Knowledge Descriptions、Universal Block Parsing、Multimodal Fusion、Cross‑Attention、Prompt‑based Grounding |
| **③ Diffusion 与生成模型渗透** | 11 | Shortest‑Path Diffusion、Video‑Diffusion、Conditional Diffusion Tokenizer、Dual‑Diffusion、Diffusion‑Based 3D Reconstruction、GuardDoor、E²AT、ShortDF |
| **④ 4D / 时空几何表示** | 9 | 4D‑Gaussian‑Splatting、Dynamic Spherical Neural Surfaces、Spatiotemporal Registration、Trajectory Prediction、Event‑Based Optical Flow、Full‑DoF Egomotion、4D Trajectory Prediction、Dynamic Neural Surfaces |
| **⑤ 事件相机 & 高速视觉** | 5 | Event‑Based Optical Flow (BAT)、Full‑DoF Egomotion for Event Cameras、Event‑Based Optical Flow (BAT)、Temporal Correlation、Temporal Sampling、Event‑Based Optical Flow (BAT) |
| **⑥ 安全、鲁棒、可解释与公平** | 8 | Adversarial Attack on SNN、Deepfake Detection (SDR)、Frequency Shortcut Analysis、Bias in FER、Test‑time Counter‑Attack on CLIP、Visual Attention Sink、Adversarial Backdoor (GuardDoor) |
| **⑦ 数据/标注‑驱动的范式** | 10 | PTQ Benchmark for SAM2、Dynamic Dataset for Nighttime Thermal、TopoMortar dataset、PAN‑Optical Flow, etc.、Low‑Data Contrastive Alignment、Active Learning for CFD、Source‑Free Few‑Shot Domain Adaptation (MIAdapt)、Multi‑View Lifting (Mocap‑2‑to‑3) |

> **整体观察**：  
> 1) **效率**仍然是驱动 CV 发展的第一要务——从大模型（SAM、ViT）向 **边缘部署** 迁移的技术（量化、结构重参数化、低功耗 FPGA）快速增多。  
> 2) **多模态**的需求从“图像‑文字检索”扩展到 **医学、工业、交互** 场景，出现了大量 **知识注入**、**对齐损失调度** 与 **大模型微调** 的方案。  
> 3) **Diffusion** 已从图像生成转向 **视频、3D、几何、编辑安全** 多维度渗透，出现了 **最短路径、条件解码、跨模态安全防护** 等新思路。  
> 4) **时空几何（4D）** 与 **事件相机** 成为捕捉高速、连续变化信号的核心，出现 **动态神经表面、时空注意力、全自由度运动估计** 等新表示。  
> 5) **安全与公平** 仍是不可回避的话题，尤其在 **SNN、深度伪造、攻击防御、数据偏差** 方面形成了系统化的分析框架。  
> 6) **数据中心**的工作（Benchmark、Dataset、主动学习、合成数据）继续为 **低标注/跨域** 场景提供支撑。  

---  

## 3  代表性工作（分热点）  

### 3.1 轻量化与硬件友好化  

| 论文 | 任务场景 | 关键技术 | 实验/结果亮点 |
|------|----------|----------|----------------|
| **[1] AHCQ‑SAM** | SAM 系列的 **图像/视频分割**（Zero‑shot） | 四大 PTQ 组件：<br>• **ACNR** (权重条件数正则化)<br>• **HLUQ** (偏斜激活的混合对数‑均匀量化)<br>• **CAG** (通道聚类)<br>• **LNQ** (对数非线性量化注意力) | 4‑bit SAM‑B 在 COCO 上 **mAP 提升 15.2 %**；SAM2‑Tiny 在 SA‑V 测试集 **J&F 提升 14.01 %**；FPGA 实现 **7.12× 加速、6.62× 节能** |
| **[2] RVAFM** | 手写段落文字识别 (HPTR) | 结构重参数化‑Vertical Attention Fusion，训练时多分支、推理时单分支，**RF** 融合保持信息完整 | IAM 段落测试 **CER 4.44 %、WER 14.37 %**，推理略快于原 VAN |
| **[7] PATNet** | ImageNet‑1K 分类、COCO 检测/分割 | **Partial Convolution + Visual Attention**：三种块 (PAT_ch, PAT_sp, PAT_sf) 通过 **高斯通道注意力**、**空间注意力** 替代全注意力；兼顾 **参数/ FLOPs** 与 **准确率** | PATNet‑T2 比 FasterNet‑T2 **+1.3 % Top‑1**，GPU 吞吐 **+25 %**，CPU 延迟 **‑24 %** |
| **[14] PAM** | 图像抠图（Matting） | **路径自适应**：双层优化 + **路径选择层/可学习连接层**，实现单网络在不同 FLOP 限制下自动切换 | 在 5 大 matting 数据集上 **在所有 FLOP 预算下均保持竞争性能** |
| **[31] GCNet** | 实时语义分割（Cityscapes、CamVid） | **垂直多卷 + 水平多路** 结构，训练时大网络，推理时 **单卷** 通过 **结构重参数化** 完成“自教师”。 | 在 Cityscapes 上 **mIoU 80.2 %**，FPS > 100，显著跑出 SOTA 同类模型 |
| **[18] BANet** | 移动端立体匹配 (KITTI‑2015) | **双向聚合**：通道注意力分离 “细节‑体积” 与 “光滑‑体积”，全部采用 **2D 卷积**；**空间注意力** 引导分支合并 | 精度 **+35.3 %** 相比 MobileStereoNet‑2D，运行时 **更快** |
| **[41] JamMa** | 特征匹配 (稀疏/半稠密) | 将 **Mamba（线性复杂度 O(N)）** 与 **Joint Scan‑Merge (JEGO)** 融合，提供 **全局感受野 + 方向交互**，参数/ FLOPs **<50 %** 传统 transformer | 与最先进 transformer matcher **保持或超越** 准确率，同时 **显著降低延迟** |
| **[42] Biased Heritage** | 面部表情识别公平性 | 构建 **多维偏差度量**，比较 **刻板偏差 vs 表征偏差** 对模型准确率的影响 | 发现 **刻板偏差更易迁移**，提示 **数据层面去偏** 更关键 |
| **[45] Feature Point Extraction for Extra‑Affine Images** | 大角度仿射变换下的特征点检测 | **最优参数集仿射模拟 + Lanczos 插值 + ORB** 组合；兼顾 **速度** 与 **极限倾斜稳定性** | 在 90° 视角下仍保持 **最高匹配率**，显著优于 ASIFT |
| **[31] Golden Cudgel Network (GCNet)** | 实时语义分割 | **垂直多卷+水平多路径** → **单卷** 通过 **结构重参数化** 形成 “自老师” | Cityscapes、CamVid、Pascal VOC‑2012 上 **领先 SOTA** 同时 **保持实时** |

> **技术趋势**：**结构重参数化**（RVAFM、GCNet、PATNet）与 **通道/空间分组**（CAG、Partial Attention）成为降低硬件资源开销的主流手段；**混合量化**（HLUQ、LNQ）则在大模型的 PTQ 场景中提供了前所未有的精度保留。

---

### 3.2 多模态 / Vision‑Language 对齐  

| 论文 | 任务 | 关键方法 | 数据/评估 |
|------|------|----------|----------|
| **[11] Variance‑Aware Loss Scheduling** | 图文检索 (低数据) | **动态对比损失权重** 根据对齐预测的 **方差** 调整；对比 **Entropy、Cosine‑Spread** 的自适应基准 | Flickr8k 子集上 **Recall@1 提升 2.6 %**，噪声实验中 **鲁棒性提升** |
| **[22] Knowledge‑Description for Medical VLMs** | 医学异常定位 | 将 **医学概念拆解为属性+视觉模式**，在 **Florence‑2‑base (0.23B)** 上进行微调；对 **7×更少数据** 仍能匹配 **7B LLaVA** 的性能 | 在公开医学异常图库上 **定位+识别准确率持平** |
| **[30] Visual Attention Redistribution (VAR)** | 大型多模态模型 (LMM) | **检测并抹除视觉 Attention Sink**（无关 token 高权重），在 **图像‑中心 Head** 中重新分配注意力，无需再训练 | 在 **7 项视觉‑语言基准** 上 **提升 0.8‑2.5 %**，对 hallucination 与视觉‑中心任务皆有效 |
| **[23] BEVMOSNet** | BEV 动态目标分割（自动驾驶） | **三模态（相机、LiDAR、雷达）** 融合，**Deformable Cross‑Attention**；分析 **最优融合策略** | nuScenes 上 **IoU 提升 36.6 %** 对比单模态 |
| **[24] Gaussian highpass GIF** | 引导图像滤波 | **单参数高通/低通模型** (PM‑GF) 替代传统 LAM；在 **边缘保持** 与 **噪声抑制** 上均优于原 GIF 族 | 在 4 大图像处理任务上 **PSNR/SSIM 均显著提升** |
| **[25] Vietnamese VQA** | 越南语 VQA | **文本增强 (Paraphrase) + 动态课程学习**：易样本 → 难样本递进 | 在 OpenViVQA 上 **整体提升 4.2 %**, ViVQA 上表现 **不一** (提示任务仍具挑战) |
| **[26] Visual Forced Alignment** | 口型‑文字对齐 (无声) | **局部上下文感知特征提取 + 多任务学习** (词/音素) + **改进 Viterbi** | LRS2 上 **词级准确率 +6 %**、**音素级 +27 %** |
| **[27] Sign‑to‑Subtitle Alignment** | 手语‑字幕对齐 | **语法预处理 + 选择性对齐损失 + 自训练伪标签** | 在 BSL 手语数据上 **F1、帧级准确率均显著领先** |
| **[29] Full‑DoF Event‑Camera Egomotion** | 事件相机位姿估计 | **基于线段的事件流体模型**，提出 **Incidence Relation** 与 **Coplanarity Relation**，完整 6‑DoF 求解 | 合成/真实实验中 **姿态误差 < 0.5°**，首次无需 IMU |
| **[31] AdaSin** | 人脸识别 | **基于角度正弦的难样本度量** + **双自适应惩罚** (正/负 cosine) + **课程学习** | 8 大基准上 **对比 SOTA 提升 0.3‑0.9 %**，对 hard sample 效果明显 |

> **核心趋势**：  
> - **自适应损失/权重调度**（Variance‑Aware, AdaSin）帮助模型在 **数据稀缺** 或 **难样本** 场景保持稳健。  
> - **知识注入**（医学属性拆解、对齐方差）正成为 **跨域对齐** 的有效手段。  
> - **注意力重分配**（VAR）证明大模型内部的 “注意力泄漏”(sink) 仍是提升视觉聚焦的关键瓶颈。  

---

### 3.3 Diffusion 与生成模型的裂变  

| 论文 | 目标
