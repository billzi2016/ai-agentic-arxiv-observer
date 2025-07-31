# 2025-07-29 · cs.CV · Part 1/1

> 论文数：85 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2025‑07‑29 cs.CV 每日研究动态报告  

**数据来源**：本报告基于当日 arXiv cs.CV 类别（共 85 篇）所有论文的标题与摘要，**严格遵循原文信息**，未加入任何推断或未在摘要中出现的内容。  

---

### 一、热点方向概览  

| 序号 | 方向 | 关键技术/关键词 | 代表性论文（标题） |
|------|------|----------------|-------------------|
| 1 | **多模态大语言模型 (MLLM) 的效率、鲁棒性与任务适配** | token‑pruning、Hallucination‑reduction、GRPO、Diffusion、跨模态对齐 | ReGATE、TARS、EMIT、MapDiffusion、MAGE、MMAT‑1M |
| 2 | **自动驾驶与高精度地图构建** | vectorized HD‑map、空间关系先验、Uncertainty‑estimation、synthetic data | MapDiffusion、RelMap、Wind Turbine Feature Detection |
| 3 | **医学影像分割 / 弱标注学习** | 半监督像素‑与区域一致性、伪标签选择、结构化报告、跨架构一致性 | DuCiSC、Semantic Segmentation of iPS Cells、Distribution‑Based Masked Medical VLM、WSSS Pseudo‑label Refinement Survey |
| 4 | **视频异常检测（VAD）与理解** | 语义解释 + 时间定位、LLM‑驱动基准、联合评估指标 | VAGU & GtS、The Evolution of Video Anomaly Detection、Video Anomaly Grounding & Understanding |
| 5 | **视觉‑语言导航（VLN）与指代理解** | 递归视觉想象、语言适配、点指向推理 | Recursive Visual Imagination, Adaptive Linguistic Grounding、CAPE |
| 6 | **数据蒸馏、跨架构蒸馏与低比特量化** | Self‑Supervised Dataset Distillation、Redundancy‑Suppression、Mixup‑class Prompt | Boost Self‑Supervised Dataset Distillation、LinDeps、Cross‑Architecture Distillation Made Simple |
| 7 | **轻量化模型与部署（边缘/嵌入式）** | 低光/低资源跟踪、图神经网络、模块化剪枝、参数高效 AL | ATINet、LiteFat、SAMITE、LinDeps、Optimizing Active Learning in Vision‑Language Models |
| 8 | **3D 重建、对象检索与开放词汇语义分割** | 多视图重建、类‑感知关系、开放集合检索、全景拼接 | Multi‑View Reconstruction, DAC, Ov3R, PanoSplatt3R |
| 9 | **生成模型（扩散、离散自回归）与可控合成** | Diffusion + Uncertainty, Adaptive Path Tracing, Visual‑Centric Hallucination Mitigation, 3D World Generation | Chain‑of‑Cooking、APT、ViHallu、HunyuanWorld 1.0、X‑Omni |
| 10| **安全、对抗与防护** | Gradient Conflict Suppression, Prompt‑Based Jailbreak, Zero‑Shot Adversarial Attack, Model Staining & Locking | CS‑DFD、Anyone Can Jailbreak、ZIUM、Staining and Locking CV Models |
| 11| **主动学习与少样本/跨域学习** | 步‑感知 AL、Prompt‑Guided AL、Few‑Shot VLM 适配 | StepAL、Optimizing Active Learning in Vision‑Language Models、Few‑Shot Vision‑Language Reasoning for Satellite Imagery |
| 12| **跨领域应用** | 风力机检测、农业监测、ECG 图像分类、脑肿瘤分割、机器人地形感知等 | Wind Turbine Feature Detection, AI in Agriculture Survey, Knowledge Augmentation for ECG, Paediatric Brain Tumour Segmentation, Frontier‑Seg |

---

### 二、代表性工作深度剖析  

下面按 **技术/任务** 进一步展开，每一小节先概括共性，再对各篇论文的创新点、实验设置与主要结果进行对比说明。  

#### 1. 多模态大语言模型（MLLM）效率与鲁棒性  

| 论文 | 研究动机 | 方法核心 | 关键实验与结果 |
|------|----------|----------|----------------|
| **ReGATE** | 训练阶段 token 数随输入规模线性增长，导致 MLLM 训练成本高。 | 采用 Teacher‑Student 框架：冻结 LLM 老师提供 per‑token guidance loss，学生模型通过 EMA 估计难度并自适应剔除冗余 token。 | 在 3 种代表性 MLLM 上，使用 38 % token 达到与全 token 训练相当的 MVBench 准确率，整体加速 2×，总 token 使用下降 41 %。 |
| **TARS** | MLLM 常出现“幻觉”，即生成未被视觉证据支撑的文本。 | 将 DPO（Direct Preference Optimization）改写为 min‑max：内部扰动仅在视觉无关 token 上寻找最坏分布，外部通过 **Spectral Alignment Loss**（FFT‑层意义）对齐视觉因子。 | 仅 4.8k 公开偏好样本即可将 hallucination rate 从 26.4 % 降至 13.2 %，Cognition Score 下降 2.1（更接近人类），超越 5× LLM‑Based Data Aug.。 |
| **EMIT** | 工业异常检测需要 MLLM 跨模态推理，但缺乏行业特定适配。 | 通过 **Difficulty‑aware Group Relative Policy Optimization (GRPO)** 加入响应再抽样与优势重加权；利用 GPT 生成缺失缺陷图像的文字描述；soft‑prompt + heat‑map 引导的对比嵌入提升 Few‑Shot 能力。 | 在 MMAD 基准七任务上，InternVL3‑8B 基线提升 7.77 %（显著），尤其在极少样本的难例上表现更稳。 |
| **MapDiffusion** | 传统 HD‑map 预测仅给出单一确定点，缺乏不确定性表达。 | 将 **diffusion** 过程用于 vectorized HD‑map：随机初始化 query，迭代在 BEV latent 条件下生成多样 map，随后聚合样本得到不确定性估计。 | 在 nuScenes 上单样本指标提升 5 %（state‑of‑the‑art），多样本聚合进一步提升 ROC 曲线，且不确定性在遮挡区域显著增大。 |
| **MAGE** | 视觉编码器与 LLM 之间的语义/向量对齐缺口导致信息损失。 | 引入 **Intelligent Alignment Network (IAN)**，使用交叉 CE + MSE 多目标对齐；构建 **Multimodal Tool‑Calling** 微调数据集提升 Any‑to‑Any 生成能力。 | 在 MME、MMBench、SEED 三大评测上均显著超越同类模型，验证跨模态对齐的有效性。 |
| **MMAT‑1M** | 缺少大规模多模态 agent‑tuning 数据，阻碍 MLLM 在工具使用、CoT 推理上的提升。 | 四阶段数据流水线：① 多模态 QA 数据收集 → ② 用 GPT‑4o 生成 **Rationale + API 调用** → ③ 通过 **Reflection** 纠正逻辑 → ④ 可选压缩为单轮 RR。 | 在 8+ 公共多模态基准上 InternVL2.5‑8B‑RR 获提升 2.7 %（通用）和 8.8 %（RAG‑Dyn‑VQA），证明大规模 agent‑tuning 数据的价值。 |

**共性**：均围绕 **“在保持或提升任务性能的前提下，降低计算/数据需求、提升鲁棒性或可解释性”** 展开，常用 **教师‑学生、对抗扰动、diffusion、对齐损失** 等手段实现。  

**差异化亮点**  

- ReGATE 专注 **训练阶段的 token 剪枝**，实现 2× 加速；  
- TARS 强调 **adversarial token perturbation + 频域对齐**，显著抑制幻觉；  
- EMIT 在 **工业异常** 场景加入 **多任务、热图对比**，并通过 GRPO 处理难例；  
- MapDiffusion 将 **生成式不确定性** 引入 HD‑map，首次提供分布式地图；  
- MAGE 关注 **跨模态语义对齐** 的网络结构改进；  
- MMAT‑1M 侧重 **大规模多模态 CoT + tool usage 数据**，为后续 MLLM agent‑tuning 提供基石。  

#### 2. 自动驾驶与高精地图构建  

| 论文 | 任务 | 方法创新 | 实验平台 / 数据 |
|------|------|----------|----------------|
| **MapDiffusion**（已概述） | 在线 vectorized HD‑map 生成 + 不确定性 | Diffusion‑based 分布学习、随机 query 迭代 | nuScenes |
| **RelMap** | 在线 HD‑map 结构化预测 | **Class‑aware Spatial Relation Prior**（关系编码器）+ **Mixture‑of‑Experts Semantic Prior**（类专属特征路由） | nuScenes、Argoverse 2（均创纪录） |
| **Wind Turbine Feature Detection** | 用于无人机检查的风机特征检测 | 生成 **synthetic** 训练数据（多天气、多光照）+ YOLOv11 只用 synthetic 训练 | 真实风机图像 Pose mAP50‑95 = 0.97 |

**共性**：**“从多源感知到结构化地图/检测”**，核心是 **充分利用合成数据**（MapDiffusion 的随机 query、RelMap 的类感知先验、风机检测的全 synthetic 训练），并在 **不确定性或空间关系** 上提供额外约束，提升鲁棒性与可解释性。  

#### 3. 医学影像分割 & 弱标注学习  

| 论文 | 目标/数据 | 关键技术 | 实验结果 |
|------|----------|----------|-----------|
| **DuCiSC** | 半监督医学分割（左心房、胰腺、心脏、下颌神经） | 双层跨图像语义一致性（像素 + 区域） + 原型对齐 + 自感知置信度伪标签 | 四大数据集均显著领先 SOTA；代码开源 |
| **Semantic Segmentation of iPS Cells** | iPS 细胞聚落分割 | 采用 **DeepLabv3** 轻量配置，对比 SAM2、MedSAM2 | 在本实验环境下 DeepLabv3 超越大模型，证明 **任务‑专用轻模型** 在高对比低噪声图像上更有优势 |
| **Distribution‑Based Masked Medical VLM** | 医学 Image‑Text 预训练（Chest X‑Ray） | 使用 LLM 生成结构化报告 → 交叉模态 **不确定性建模**（inter‑ & intra‑modal） | 在多个下游医学任务上取得 SOTA；验证 **报告结构化 + 不确定性** 的有效性 |
| **WSSS 伪标签精炼综述** | 弱监督语义分割（仅图像级标签） | 综合近两年主流 **伪标签、类激活图、跨架构一致性** 方法 | 分析了 **spurious correlation** 与 **跨域迁移** 的瓶颈，给出未来方向（跨模态、领域自适应） |

**共性**：聚焦 **如何在标注稀缺、噪声或弱监督条件下提升分割质量**，典型思路为
