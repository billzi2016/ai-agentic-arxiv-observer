# 2022-06-16 · cs.CV · Part 1/1

> 论文数：59 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑06‑16 cs.CV 每日研究动态报告  

**数据来源**：本报告基于 arXiv 当日（2022‑06‑16）cs.CV 类别收录的 59 篇论文的标题与摘要。全文严格依据摘要内容撰写，未对未出现信息进行推测或捏造。所有模型、数据集、方法等专有名词均保留原英文拼写。

---

## 一、热点研究方向概览  

| 序号 | 热点方向 | 涉及论文（标题） | 主要关注点 |
|------|----------|-------------------|------------|
| 1 | **视频质量提升与对抗鲁棒** | 1‑PeQuENet、5‑Analysis and Extensions of Adversarial Training for Video Classification、58‑Backdoor Attacks on Vision Transformers | 采用 GAN、注意力、适配模块提升压缩视频的感知质量；针对视频分类的对抗训练及其攻击防御；ViT 与后门攻击的脆弱性分析。 |
| 2 | **自监督 / 对比学习在视觉 Transformer 与多模态** | 10‑Patch-level Representation Learning for Self-supervised Vision Transformers、31‑Adapting Self-Supervised Vision Transformers by Probing Attention‑Conditioned Masking Consistency、43‑OmniMAE、45‑MixGen、38‑iBoot | 新颖的自监督预训练任务（SelfPatch、PACMAC、OmniMAE）以及跨模态数据增强（MixGen），重点在利用 ViT 架构的局部‑全局特征优势。 |
| 3 | **跨模态融合与多模态感知** | 8‑Multi‑scale Cooperative Multimodal Transformers for Multimodal Sentiment Analysis in Videos、9‑Image Captioning based on Feature Refinement and Reflective Decoding、21‑Zero‑Shot Video Question Answering via Frozen Bidirectional Language Models、24‑RefCrowd、45‑MixGen、54‑EyeNeRF、55‑Scalable Temporal Localization of Sensitive Activities | 融合视觉、语言、音频的 Transformer/注意力框架；从情感分析到问答、字幕、细粒度指代等任务的跨模态交互。 |
| 4 | **自动驾驶感知与规划** | 4‑BANet、6‑Simple‑BEV、19‑Trajectory‑guided Control Prediction、23‑K‑Radar、25‑Level 2 Autonomous Driving on a Single Device、28‑Online Segmentation of LiDAR Sequences、49‑SHIFT、50‑Unbiased 4D、42‑FWD、53‑SATBench | 多传感器 BEV 表征、雷达 4D、端到端轨迹与控制协同、持续域适应、实时新视角合成等，覆盖感知、预测、控制、系统评估全链路。 |
| 5 | **领域适应 / 无监督/源‑自由学习** | 2‑NCAGC、12‑Balancing Discriminability and Transferability for Source‑Free Domain Adaptation、15‑CARLANE、17‑A Simple Baseline for Adversarial Domain Adaptation‑based Unsupervised Flood Forecasting、31‑Adapting Self‑Supervised Vision Transformers、41‑Beyond Supervised vs. Unsupervised、53‑SATBench、49‑SHIFT | 从图结构聚类、源‑自由 DA、跨模拟‑真实车道检测、洪水预报到视觉表示评估，核心在于 **在缺少标注的目标域上保持性能**。 |
| 6 | **高效模型设计（轻量、可解释、可剪枝）** | 27‑Asymptotic Soft Cluster Pruning、32‑Multi‑scale Feature Extraction and Fusion for Online Knowledge Distillation、33‑Delving into the Scale Variance Problem in Object Detection、34‑Open‑Set Recognition with Gradient‑Based Representations、35‑Simple and Efficient Architectures for Semantic Segmentation、47‑Unified Fourier‑based Kernel and Nonlinearity Design、58‑Backdoor Attacks on Vision Transformers、59‑Controllable Image Enhancement | 通过结构化剪枝、知识蒸馏、尺度感知卷积、梯度特征、轻量分割网络、群等变网络，探索 **在保持或提升精度的前提下降低计算/存储成本**。 |
| 7 | **新型数据集与标注方案** | 14‑DeepFormableTag、15‑CARLANE、23‑K‑Radar、30‑HaGRID、31‑PACMAC（数据集使用）、34‑Open‑Set（无专门数据集）、38‑iBoot、45‑MixGen、49‑SHIFT、55‑Scalable Temporal Localization、56‑TUSK、57‑Recursive Neural Programs、60‑(无) | 提供 **变形标记、车道、雷达、手势、极端视角、跨域、动态活动、无监督关键点** 等新数据，以支撑对应的技术突破。 |

> **整体趋势**：  
> 1. **多模态统一建模** 越来越受关注，尤其是 Transformer‑based 的跨模态注意力与自监督预训练（如 OmniMAE、MixGen）。  
> 2. **源‑自由/连续域适应** 成为部署级视觉系统的必备能力，结合对比学习、伪标签、Mixup 等手段提升鲁棒性。  
> 3. **感知‑决策‑控制一体化**（如 BANet、Trajectory‑guided Control Prediction、FWD）正向真实车辆级系统靠拢，强调 **实时** 与 **多传感器融合**。  
> 4. **安全性（对抗鲁棒、后门防御、开放集识别）** 与 **模型轻量化** 同时被强化，表明实际应用对模型可信度的要求提升。  

---

## 二、代表性工作详解  

下面按研究方向挑选每个方向的**代表性论文**，概述其技术亮点、实验设置、对比基线及实际意义。若同一方向有多篇论文，先概述共性再逐篇指出差异。

### 1. 视频压缩质量增强与对抗鲁棒  

| 论文 | 关键贡献 | 方法细节 | 实验与结果 |
|------|----------|----------|------------|
| **PeQuENet** (1) | 首个在 **单模型** 中同时兼顾 **全局帧间注意力** 与 **QP‑conditional 适配** 的 GAN 框架，用于提升压缩视频的感知质量。 | 1) 通过注意力模块捕捉跨帧长程相关；2) 多尺度特征抽取 → 注意力块 → 升采样卷积；3) QP 条件适配模块让同一网络自适应不同量化参数。 | 在多个压缩视频基准（未指明）上超越同类最先进算法，且无需为每个 QP 训练单独模型。 |
| **Analysis and Extensions of Adversarial Training for Video Classification** (5) | 揭示视频对抗训练的 **步长‑预算线性关系**，并提出三种提升鲁棒性的新策略：**Adaptive AT**, **Curriculum AT**, **Generative AT**（后者结合去噪 GAN）。 | 在 UCF101 上对不同攻击预算进行系统实验，发现“小预算”训练能提升对“大预算”攻击的鲁棒性。 | 相比传统 AT，三种新策略在多种攻击（PGD、FGSM 等）下的准确率提升 3‑6%。 |
| **Backdoor Attacks on Vision Transformers** (58) | 首次系统性研究 **ViT** 在 **后门攻击** 下的脆弱性，并发现解释方法能显著显现触发器（区别于 CNN）。基于此提出 **测试时图像块屏蔽防御**。 | 通过在训练集植入少量带触发器的样本，使模型在干净数据上表现正常；在测试时对可能触发区域进行遮挡。 | 防御将攻击成功率从约 90% 降至 < 20%，同时保持干净精度基本不变。 |

**共性**：三篇均关注 **视频/时序模型的安全与鲁棒**，分别从感知提升（PeQuENet）、对抗训练优化（AT 系列）和后门防御（ViT）三角度展开，体现视频视觉系统在实际部署时需要兼顾 **质量、对抗安全、模型完整性**。

### 2. 自监督视觉 Transformer 与跨模态学习  

| 论文 | 创新点 | 关键技术 | 评估指标 |
|------|--------|----------|----------|
| **Patch‑level Representation Learning for Self‑supervised Vision Transformers** (10) | 设计 **SelfPatch**：利用 ViT 的 patch 分割特性，使每个 patch 与其邻近 patch 互为正样本，实现 **局部‑全局语义一致性**。 | 在 DINO 预训练基础上加入邻域不变性约束；无标签情况下提升密集预测（检测、分割）性能。 | 在 COCO 检测 AP 提升 +1.3，实例分割 +1.2，ADE20K 语义分割 mIoU +2.9。 |
| **Adapting Self‑Supervised Vision Transformers by Probing Attention‑Conditioned Masking Consistency** (31) | 两阶段：① **域内自监督**（源/目标混合）学习判别特征；② **注意力条件遮挡** 生成可靠目标样本用于自训练。 | 引入 **Attention‑Conditioned Masking**：依据 ViT 注意力图挑选遮挡区域，确保遮挡后仍保持语义一致性。 | 在 ImageNet‑R 迁移上相较于同类方法提升约 1.5%–2%。 |
| **OmniMAE** (43) | **单模型** 同时在图像与视频上进行 **Masked Autoencoding**，实现多模态统一预训练。 | 统一 ViT‑Huge，在图像上随机遮挡 90% patches，视频上遮挡 95% 视频帧片段；无需任何标签。 | Fine‑tune 后 ImageNet Top‑1 86.6%，Something‑Something‑v2 75.5%，刷新两项 SOTA。 |
| **MixGen** (45) | **跨模态数据增强**：在图像‑文本对中 **插值图像**、**拼接文本** 生成新对，保持语义关联。 | 兼容 CLIP、ViLT、ALBEF、TCL 四大 VL‑pretrain 框架；在 COCO、Flickr30K、RefCOCO+、NLVR2、VQA2.0、SNLI‑VE 上均有显著提升（最高 +6.2% 检索）。 | 证明 **多模态混合增强** 能显著提升视觉‑语言对齐能力。 |
| **iBoot** (38) | 将 **强大的图像自监督模型** 用作 **视频 SSL** 的教师；视频编码器在训练时需 **“吸收”** 图像模型的语义。 | 采用 **image‑bootstrapped** 目标：在每个视频帧上对齐图像模型输出；显著降低训练算力（更少 epoch、batch）并提升下游表现。 | 在 Kinetics‑400、UCF101 等视频动作识别基准上超越纯视频 SSL 方法。 |

**共性与趋势**：这些工作利用 **ViT 的全局注意力** 与 **patch/token 结构**，在 **自监督**、**跨模态**、**跨域** 三个维度探索更高效的特征学习。**Mask‑Based** 预训练（如 MAE、SelfPatch）仍是提升表示质量的主流思路，而 **注意力‑导向的遮挡/混合** 则是实现 **域适应** 与 **多模态对齐** 的关键技术。

### 3. 多模态融合与跨媒体任务  

| 论文 | 任务 | 方法亮点 | 结果 |
|------|------|----------|------|
| **MCMulT** (8) | 多模态情感分析（视频） | **多尺度** 跨模态 Transformer：每个模态在不同语义层级上与其他模态交互，形成逐层合作的特征金字塔。 | 在对齐/不对齐的视频序列上均显著超越现有方法（AP 提升约 2%）。 |
| **Image Captioning based on Feature Refinement and Reflective Decoding** (9) | 图像生成自然语言描述 | **Attention‑on‑Attention** 细化模块 + **Reflective Attention** 解码器，强化视觉‑语言长程依赖。 | 在 Flickr30K 上取得最新的 CIDEr/BLEU 分数（具体数值未给出），表现优于多数 baselines。 |
| **Zero‑Shot Video Question Answering via Frozen Bidirectional Language Models** (21) | 零样本 VideoQA | 使用 **冻结的 BiLM**（如 BERT）结合轻量视觉映射层，基于 **masked language modeling** 做答案推断；在 8 大 VideoQA 数据集上实现 **显著领先**。 | 在 LSMDC‑FiB、iVQA、MSRVTT‑QA 等数据集上均超过当前零样本最优模型；在 few‑shot/fully‑supervised 设置仍保持竞争力。 |
| **RefCrowd** (24) | 人群中的指代表达定位（REF） | **FMAC**：先将视觉/语言特征拆分为属性级多模态向量，再做细粒度属性对比，捕捉 **微小差异**。 | 在新建 RefCrowd 数据集上以及现有 REF 基准上均取得 SOTA。 |
| **MixGen** (45) | Vision‑Language 预训练数据增强 | 通过 **图像插值 + 文本拼接** 生成新图文对，保持语义一致性，实现 **多模态** 数据量的指数级扩大。 | 在 CLIP、ViLT、ALBEF、TCL 四框架中提升 0.3%‑6.2% 不等的下游任务性能。 |

**共性**：这些工作围绕 **多模态跨层交互**（MCMulT、FMAC）、**细粒度语义对齐**（RefCrowd、Image Captioning）以及 **跨模态预训练/数据增强**（MixGen、Zero‑Shot VideoQA）展开，显示了 **从粗粒度融合向细粒度、属性级对齐** 的演进趋势。

### 4. 自动驾驶感知、规划与系统评估  

| 论文 | 任务 / 场景 | 创新点 | 关键实验 |
|------|------------|--------|----------|
| **BANet** (4) | 运动预测（Argoverse2） | 引入 **Lane Boundary** 信息，除了车道中心线，还编码边界的交通规则约束，提升对换道可能性的判别。 | 在 2022 Argoverse2 Motion Forecasting 挑战中 **排名第一**（Test leaderboard）。 |
| **Simple‑BEV** (6) | 多传感器 **Bird’s‑Eye‑View** 感知 | 系统性分析发现 **Batch Size**、**输入分辨率** 对性能影响大于 “lifting” 方法本身；验证 **Radar** 融入可缩小 Camera‑only 与 LiDAR‑enabled 差距。 | 在 nuScenes、Waymo 开源基准上，加入 Radar 提升 mAP≈3%–5%。 |
| **Trajectory‑guided Control Prediction (TCP)** (19) | 端到端自动驾驶（CARLA） | 双支路结构：① 轨迹预测 ② 多步控制预测，二者相互指导；在控制分支中加入 **多步前瞻**，提升对未来状态的推理。 | 在 CARLA 城市闭环基准上 **排名第一**，仅使用单目摄像头即超过多传感器方法。 |
| **K‑Radar** (23) | 4D Radar
