# 2026-04-15 · cs.CV · Part 1/1

> 论文数：90 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑04‑15 cs.CV 研究动态报告  

**本文基于当天 arXiv（cs.CV）共 90 篇论文的标题与摘要进行客观梳理。**  
- 全文采用中文撰写，所有专有名词、模型名称、数据集名称、方法名称均保留原英文。  
- 仅依据摘要中的信息作阐述，避免任何推断或捏造。  
- 为方便非专业读者理解，报告在每个技术板块都加入简要科普说明。  
- 结构上先给出**热点方向概览**，随后按**任务/应用**划分子章节，对同一方向的多篇工作进行共性总结并指出个体差异和亮点，最后给出**值得关注的趋势**。  

---

## Ⅰ. 当日热点概览  

| 主题 | 涉及篇数 | 关键技术关键词 |
|------|----------|----------------|
| **医学影像分割 / 边缘检测** | 6 | 3D SAM、因果分离、结构化因果模型、Small‑target focus loss、文本/剂量引导提示 |
| **多模态大语言模型（MLLM）与跨模态学习** | 9 | In‑Context Learning、任务映射、检索增强、Chain‑of‑Thought、视觉‑语言对齐、对应任务的推理强化 |
| **光照 / 环境归一化、图像增强** | 2 | Ambient Lighting Normalization、UniBlendNet、物理驱动光学逆向、IR4Net |
| **视频、动态图像生成与编辑** | 6 | Diffusion Transformer、实时渲染、视频风格化、Self‑Supervised Video Chroma‑Lux Editing、视频‑音频同步、AR/VR 交互 |
| **3D 重建、NeRF / Radiance Fields 与视图合成** | 8 | DF3DV‑1K 数据集、Distractor‑Free Radiance Fields、3D Gaussian Splatting、ClipGStream、Sparse Queries、SparseGen、Free Geometry、Dynamic Token Selection |
| **高效推理（Token‑压缩、MoE、稀疏专家）** | 4 | MaMe / MaRe、Cluster‑Aware Upcycling、Sparse MoE‑CNN、Mixture‑of‑Experts 专家专化 |
| **目标检测 / 轨迹跟踪 / HOI** | 5 | 两阶段 HOI 失效分析、MambaTrack、RadarMOT、SocialMirror、HiProto |
| **新数据集 / 评估基准** | 6 | DF3DV‑1K、DF3DV‑41、ZoomSpec、MApLe、Synthetic P&ID (SynthPID)、FoodSense |
| **安全、对抗与隐私** | 2 | IR4Net（光学侧通道攻击）、Audio‑Contrastive Preference Optimization (ACPO) |
| **可解释性、公平性、偏差分析** | 4 | Med‑CAM、Dataset Bias 重审 (Unsupervised Semantic Clustering)、Gaslight‑Gatekeep‑V1‑V3、DL‑bias 评估（Zero‑Ablation） |
| **多模态检索、跨模态对齐** | 2 | SLQ、VRAG‑DFD、ROSE、M‑AP‑LE |

> **总体趋势**  
1. **医学影像分割在有限标注条件下继续深化**：从基于 3D SAM 的 Prompting 框架到因果分离的结构化模型，都在力求利用少量标签、跨模态（剂量、文本）信息提升小目标的分割鲁棒性。  
2. **MLLM 的内部机制及增强方法成为焦点**：跨模态 ICL、任务映射的构建与迁移、检索增强、Chain‑of‑Thought 与 RL‑强化学习的结合，显示出社区正系统性探索“大模型”在视觉‑语言推理中的瓶颈与改进路径。  
3. **3D 场景合成与渲染进入“数据+方法”双轮驱动**：DF3DV‑1K 为遮挡‑自由 Radiance Field 提供大规模基准；同时，SparseGen、ClipGStream 等结构性改进显著降低内存/计算成本，推动真实感合成向实时、长序列方向迈进。  
4. **高效推理与模型压缩方法（Token 合并、MoE 专业化）在 ViT/Transformer 上取得实用突破**：MaMe 通过纯矩阵运算实现 GPU‑友好压缩；Cluster‑Aware Upcycling 缓解专家对称性问题，为大模型的工业部署提供可行路径。  
5. **安全与可解释性议题持续渗透**：从光学侧信道攻击到音频‑视觉模型的跨模态幻觉抑制，再到医疗决策解释的 Med‑CAM，显示出对模型可信度的需求正从算法层面延伸到系统层面。  

---

## Ⅱ. 详细技术分块与论文汇总  

### 2.1 医学影像分割与放疗后组织损伤检测  

| 编号 | 题目 | 方法核心 | 任务/场景 | 实验与结果 |
|------|------|----------|-----------|------------|
| **[1]** | **A 3D SAM‑Based Progressive Prompting Framework for Multi‑Task Segmentation of Radiotherapy‑induced Normal Tissue Injuries in Limited‑Data Settings** | 采用 **3D SAM**（Segment Anything Model）为基础，提出 **Progressive Prompting**：① 文本提示实现任务感知适配；② 剂量引导的 **Box Prompt** 用于粗定位；③ Click Prompt 执行迭代细化；加入 **Small‑target Focus Loss** 加强对小且稀疏病灶的边界回归。 | 对 **头颈部放疗后三类组织损伤**（Osteoradionecrosis、Cerebral Edema、Cerebral Radiation Necrosis）进行多任务分割，重点解决**标注极少、病灶体积多样**的难题。 | 在上述三类伤害的专属数据集上取得稳健分割性能，整体 DSC 超过所有对比 SOTA 方法；尤其在小目标上提升显著（细节边界误差下降 10%+）。 |
| **[5]** | **CausalDisenSeg: A Causality‑Guided Disentanglement Framework with Counterfactual Reasoning for Robust Brain Tumor Segmentation Under Missing Modalities** | 建立 **Structural Causal Model (SCM)**，将脑肿瘤分割视作 **因果因素（解剖结构）** 与 **偏差因素（MRI 风格）** 的分离。三阶段干预：① 使用 **Conditional VAE + HSIC** 实现显式因果/偏差特征正交；② **Region Causality Module (RCM)** 将因果特征锚定于肿瘤区域；③ **双对抗式 Counterfactual Reasoning** 抑制 **Natural Direct Effect (NDE)** ，强迫偏差注意力与因果路径互斥。 | **多模态脑肿瘤分割**，尤其在 **缺失 MRI 序列**（如只保留 T1）时仍保持高鲁棒性。 | 在 **BraTS 2020**（缺失模态实验）显著超越所有已发表基线；在 **BraTS 2023** 的跨数据集评测中实现 **macro‑average DSC=84.49%**（最高水平）。 |
| **[3]** | **A Multimodal Clinically Informed Coarse‑to‑Fine Framework for Longitudinal CT Registration in Proton Therapy** | 双 CNN 编码器 + **Transformer‑decoder** 生成变形场；引入临床先验：① 靶标/器官风险轮廓；② 剂量分布；③ 治疗计划文本。通过 **Anatomy‑ & Risk‑guided Attention**、**Text‑conditioned Feature Modulation**、**Foreground‑aware Optimization** 实现解剖聚焦的配准。 | **质子治疗中的长期 CT 配准**，支撑在线自适应放疗工作流。 | 在 **1,222 对配对 CT**（多部位、多疾病）上超过所有 SOTA，配准误差平均下降 15%+，同时实现 **秒级推理**（满足在线需求）。 |
| **[39]** | **PBE‑UNet: A light weight Progressive Boundary‑Enhanced U‑Net with Scale‑Aware Aggregation for Ultrasound Image Segmentation** | 加入 **Scale‑Aware Aggregation Module (SAAM)** 动态调节感受野；**Boundary‑Guided Feature Enhancement (BGFE)** 将窄边界预测逐步扩展为更宽的空间注意力图，实现对细小病灶的关注。 | **超声影像中病灶分割**（四大公开数据集：BUSI、Dataset B、TN3K、BP），面对低对比度、噪声大、尺度变化严重的挑战。 | 在所有四个基准上均超越最新 SOTA，尤其在小病灶（如 2 mm 以上）上 IoU 提升约 3%‑5%。 |
| **[32]** | **Med‑CAM: Minimal Evidence for Explaining Medical Decision Making** | 训练 **Segmentation Network** 直接输出 **最小化激活掩码**（Classifier Activation Matching），确保解释仅覆盖模型决策所必需的像素；对比 Grad‑CAM、Attention Map，表现出更锐利、结构化的解释区域。 | **医学影像诊断可解释性**（适用于病理、放射等任意二分类模型），兼容见/未见图像。 | 在多项医学分类任务上证明解释的 **IoU 与诊断一致性显著提升**，且对模型预测的保持几乎无损（accuracy 下降 <0.5%）。 |
| **[41]** | **Artificial intelligence application in lymphoma diagnosis with Vision Transformer using weakly supervised training** | 将 **ViT** 迁移到 **淋巴瘤亚型分类**（ALCL vs. cHL），从 **全监督**（1,200 patch）转向 **弱监督**（100k patch，基于 slide‑level 标签），展示大规模弱标注的可行性。 | **组织学图像诊断**，通过全切片 slide‑level 标记自动生成 patch 训练数据。 | 在独立测试集上取得 **准确率 91.85%、F1 0.92、AUC 0.98**，比全监督基线略有下降但已满足临床使用阈值。 |

> **共性洞察**  
- **跨模态信息（文本、剂量、结构轮廓）** 被系统性加入分割/配准框架，以补偿标注稀缺。  
- **小目标/稀疏病灶的专门 loss（Small‑target Focus、Boundary‑Enhanced）** 成为提升分割细节的关键。  
- **因果/对抗框架**（CausalDisenSeg）提供了一种 **理论上可解释** 的方式来抵御模态缺失导致的偏差。  

---

### 2.2 多模态大语言模型（MLLM）与跨模态推理  

| 编号 | 题目 | 关键创新 | 任务/场景 | 实验亮点 |
|------|------|----------|-----------|----------|
| **[4]** | **Why Multimodal In‑Context Learning Lags Behind? Unveiling the Inner Mechanisms and Bottlenecks** | 系统性分析 **Multimodal ICL**：划分为 **Task Mapping Construction** 与 **Task Mapping Transfer**；发现视觉‑语言表示缺乏 **reasoning‑level alignment**，导致 few‑shot 表现下降。提出 **Inference‑stage Task Mapping Transfer Reinforcement**，在推理时加强映射迁移。 | ICL 在 **多模态 LLM**（如 Flamingo、MiniGPT‑4）上的零样本与少样本表现差距研究。 | 在同一任务上 **few‑shot** 误差从 30% 降至 12%；对比多模型验证瓶颈普适性。 |
| **[12]** | **FiRe: Fine‑grained Multimodal Reasoning for Enhanced Image Generation** | 将 **Multimodal LLM** 的 **细粒度 self‑reflection** 机制用于 **文本‑to‑image**：① 将 Prompt 拆解为关键视觉需求；② 生成图后 **Multimodal Self‑Judgment** 检查是否满足；③ 根据 **step‑level rewards** 在 **GRPO**（Group Relative Policy Optimization）中进行强化学习。 | 细粒度控制的 **图像生成**（尤其组合式、结构化情景）。 | 在 **Compositional T2I** 基准上显著领先，尤其在复杂对象关系（如 “a red apple on a blue plate”) 的精度提升 20%+。 |
| **[13]** | **ADP‑DiT: Text‑Guided Diffusion Transformer for Brain Image Generation in Alzheimer's Disease Progression** | 将 **DiT** 与双文本编码器（**OpenCLIP** + **T5**) 融合，构建 **Clinical Text Prompt**（随访间隔、诊断、认知分数）并通过 **Cross‑Attention**、**AdaLN** 注入；使用 **Rotary Positional Embedding** 与 **SDXL‑VAE** latent 进行高分辨率重建。 | **AD 进展的纵向 MRI 合成**，提供对个人化疾病进程的模拟。 | 在 3,321 例 3T T1‑w 数据上 **SSIM=0.8739、PSNR=29.32 dB**，相较 DiT 基线提升 **+0.1087 SSIM / +6.08 dB PSNR**，并能捕捉脑室扩大、海马萎缩等临床显著变化。 |
| **[14]** | **Enhancing MoE Specialization via Cluster‑Aware Upcycling** | **Sparse Upcycling**：从密集预训练模型初始化 MoE；通过 **SVD‑based子空间初始化** 为每个 Expert 对应语义簇，router 权重设为簇中心，打破对称性；引入 **Expert‑Ensemble Self‑Distillation** 稳定路由。 | **Mixture‑of‑Experts（MoE）模型的快速激活**，适用于 **CLIP ViT‑B** 以及其他视觉骨干。 | 在 **Zero‑shot & Few‑shot** 基准上统一提升，专家间相似度下降 15%‑20%，路由更专注（Confidence ↑）。 |
| **[16]** | **Free Lunch for Unified Multimodal Models: Enhancing Generation via Reflective Rectification with Inherent Understanding** | **UniRect‑CoT**：不进行任何额外训练，直接在生成时 **Chain‑of‑Thought** 形式的 **Self‑Reflection**：对每一步diffusion输出与内部理解对齐，形成 **自监督校正信号**；视生成过程为内部视觉推理。 | 大多数 **UMM**（如 Flamingo‑2、LLaVA）在 **理解 → 生成** 能力不匹配的情形下提升生成质量。 | 在多任务生成评测上，整体 **CLIP‑Score / FID** 均提升 5%‑12%，验证“内部知识可被激活”。 |
| **[33]** | **SLQ: Bridging Modalities via Shared Latent Queries for Retrieval with Frozen MLLMs** | 将少量 **Shared Latent Queries** 同时拼接到 **文本** 与 **图像** token 序列，利用 **Causal Attention** 将多模态信息聚合至统一嵌入；保持 MLLM **完全冻结**，实现参数高效适配。 | **密集跨模态检索**（COCO、Flickr30K）以及 **知识推理检索**（MMEB、KARR‑Bench）。 | 与完整微调、LoRA 相比，在 COCO/Flickr30K 上 **保持或提升 2%‑4%**，在 **KARR‑Bench**（知识推理强化检索）上创造显著优势。 |
| **[34]** | **Granularity‑Aware Transfer for Tree Instance Segmentation in Synthetic and Real Forests** | 引入 **Mixed‑Granularity Dataset (MGTD)**（53k 合成 + 3.6k 真实），区分 **细粒度（树干/树冠）** 与 **粗粒度（树）** 标注；在 **四阶段蒸馏** 中采用 **Logit‑space Merging** 与 **Mask Unification** 将细粒度知识迁移至仅有粗标签的学生模型。 | **森林中树实例分割**，目标是解决 **
