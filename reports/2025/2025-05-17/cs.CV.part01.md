# 2025-05-17 · cs.CV · Part 1/1

> 论文数：55 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑05‑17 计算机视觉（cs.CV）当日研究动态报告**  
（共 55 篇论文，全部基于作者提供的摘要撰写，未进行任何推断或杜撰）

---

## 1. 今日热点概览  

| 热点方向 | 关键技术或概念 | 代表性论文（篇号） | 关注点 |
|----------|----------------|-------------------|--------|
| **Diffusion 模型的训练、加速与跨域生成** | 数据‑免费/部分数据训练、残差引导、时间‑空间采样、低分辨率稀疏注意、帧率可变 token 化、视频/遥感合成 | 2, 5, 12, 42, 43, 44, 50, 54, 55 | ① **降低数据需求**（Self‑NPO、Bootstrapping Diffusion、EarthSynth）；② **提升生成效率**（TSS、DraftAttention、FastCar、VFRTok、LLaVA‑Meteor）；③ **跨模态/跨任务生成**（ARGS‑Diff、SpatialCrafter、SafeVid） |
| **跨域/持续学习（Continual Learning, CL）** | 生成对抗网络、胶囊/生物启发记忆、样本回放、梯度子空间、任务正交化 | 3, 4, 10, 27 | ① **防止灾难性遗忘**（CL‑CaGAN、CL‑BioGAN、CoSO、DC‑Seg）；② **保持跨域检测/分割性能** |
| **大规模多模态模型（Vision‑Language / Multi‑Modal Foundations）** | 可靠性/不确定性、负偏好优化、模态补全、对抗鲁棒性、安全对齐、视觉推理基准 | 6, 7, 8, 9, 11, 13, 14, 15, 17, 18, 19, 20, 21, 23, 26, 28, 31, 34, 35, 36, 38, 40, 47, 48, 49, 52, 53 | ① **鲁棒性/安全**（Self‑NPO、SafeVid、Adversarial Calibration、FIGhost、Video‑SafetyBench、VLM‑Uncertainty 研究） ② **模态完整性**（UniMoCo、Cross‑Modal Task Vectors） ③ **推理与评估基准**（RVTBench、IQBench、Video‑SafetyBench、MedSG‑Bench） |
| **高效推理 / Token / 参数压缩** | 顶层压缩、局部‑全局注意、可变帧率、正交残差更新、稀疏注意缓存、低秩适配 | 20, 30, 43, 54, 55 | ① **结构性压缩**（Orthogonal Residual Updates、LLaVA‑Meteor） ② **帧率感知 token 化**（VFRTok） ③ **稀疏注意加速**（DraftAttention、FastCar） |
| **特定领域与实际应用突破** | 越野场景分割、无人机‑卫星配准、3D移动分析、医学解剖分割、遥感作物产量预测、城市可视化、姿态‑分割统一、音频‑视觉协同等 | 1, 11, 16, 22, 24, 25, 31, 32, 33, 35, 37, 41, 45, 46, 51, 57? (actually 52) | ① **工业/城市规划**（GOOSE 2D、城市地标可视性、P&ID 线段融合） ② **健康安全**（ElderFallGuard、医学报告、面部识别） ③ **三维重建与运动捕获**（MonoMobility、CHRIS、GTR） |

> **总体趋势**：  
> 1. **从“模型规模‑数据规模”向“模型效率‑数据经济”转移**——大量工作通过 **数据‑免费/部分数据** 训练、**梯度子空间**、**残差引导**、**稀疏注意** 等手段显著削减计算/标注成本。  
> 2. **安全/可信赖性成为核心范式**——负偏好优化（Self‑NPO）、安全对齐数据集（SafeVid‑350K）、对抗校准等方法表明，社区已把 **对齐、抗攻击、可靠推断** 放在与性能同等重要的位置。  
> 3. **跨模态一致性与完整性**（UniMoCo、跨任务向量转移）以及 **持续学习**（CL‑CaGAN、CoSO）被视为提升 **长期部署** 能力的关键。  
> 4. **基准与评估体系快速丰富**——从 **视觉推理**（RVTBench、IQBench）到 **医学序列**（MedSG‑Bench）再到 **视频安全**（Video‑SafetyBench），“评测先行”已形成共识。  

---

## 2. 关键方向深度剖析  

### 2.1 Diffusion 模型：训练、数据利用与生成加速  

| 论文 | 方法核心 | 任务/场景 | 主要贡献 |
|------|----------|-----------|-----------|
| **[2] Self‑NPO** | **Truncated diffusion fine‑tuning**（仅 1% 训练成本）实现 **负偏好优化**（Negative Preference Optimization），无需人工标注或奖励模型。 | 通用视觉/视频/3D 内容生成（SD1.5、SDXL、CogVideoX） | 1）提出完全 **data‑free** 的负偏好学习框架；2）在 CFG 中抑制不受偏好的生成；3）代码开源。 |
| **[5] ARGS‑Diff** | 两个 **轻量级光谱/空间扩散模型** 分别学习 LR‑HSI 与 HR‑MSI 的光谱/空间分布；**自适应残差引导模块**在逆扩散过程中细化光谱基和系数。 | HSI‑MSI 融合（生成高分辨率 HSI） | 首次实现 **纯观察图像**（无外部标注）下的扩散式融合，兼具 **性能** 与 **计算效率**。 |
| **[12] Bootstrapping Diffusion** | 将 **部分/损坏数据视作多视图**，分别训练 **多个单视图扩散模型**，再学习 **残差得分函数** 进行融合。提供 **理论误差界**。 | 低分辨率图像、短视频、带字幕/水印等 **不完整数据** | 证明在适当正则化下，**部分视图**也能训练出接近完整数据质量的扩散模型，实现 **近一阶数据效率**。 |
| **[42] TSS (Time‑Spatial‑aware Sampling)** | 依据 **频域/空间特性** 将扩散迭代分为 **Time‑Dynamic Sampling**（早/晚迭代重点关注纹理） 与 **Spatial‑Dynamic Sampling**（依据局部纹理自适应迭代步数）。 | 超分辨率（SR） | 在 **不增加训练成本** 的情况下，以 **一半迭代步数** 达到 SOTA MUSIQ 增益，显著加速扩散 SR。 |
| **[43] VFRTok** | **Duration‑Proportional Information Assumption** ⇒ 信息容量随 **视频时长** 而非帧数增长；采用 **Transformer‑based 可变帧率 Tokenizer** 与 **Partial RoPE** 位置编码，实现 **1/8 Token** 率的高保真生成。 | 视频生成（Latent Diffusion） | 首创帧率感知 token 化，兼顾 **压缩率** 与 **生成质量**，代码公开。 |
| **[50] EarthSynth** | 基于 **Counterfactual Composition** 与 **3‑D batch‑sample selection** 的 **多任务生成**（场景分类、目标检测、分割）专用于遥感；加入 **R‑Filter** 过滤高信息合成样本。 | 生成遥感影像用于 **下游任务**（分类、检测、分割） | 通过合成数据显著提升 **开放词汇** 场景理解，首次提供 **多模态遥感生成基线**。 |
| **[54] DraftAttention** | **低分辨率草稿注意力** → 重排 Q/K/V，构造 **结构化稀疏注意**；在 GPU 上实现 **动态稀疏注意** 加速 DiT 视频生成。 | 视频生成（720p，8 s） | 保证 **注意力近似误差** 理论上界，实际可达 **1.75×** 端到端加速。 |
| **[55] FastCar** | **Temporal Attention Score (TAS)** 判定相邻帧 MLP 输出是否可 **缓存重用**；在 FPGA 上实现 **Dynamic Resource Scheduling**，针对边缘硬件高效加速。 | 自回归（AR）视频生成 | 在保持质量的前提下实现 **>2.1×** 解码加速和更佳能耗比。 |
| **[34] SpatialCrafter** | 通过 **视频扩散模型** 生成 **额外视角**，配合 **相机编码器 + epipolar attention** 强化几何一致性；结合 **单目深度 + 语义特征** 直接回归 3D Gaussian 原语。 | 稀疏视图 **新视点合成** 与 **3D 场景重建** | 用 **扩散知识** 缓解稀疏视角的 NVS 歧义，提升稀疏视图下的重建真实性。 |
| **[30] LLaVA‑Meteor** | **Top‑Down Compression**：Flash Global Fusion + 可选 **Visual‑Native Selection** 双专家评估，压缩 **75‑95%** 视觉 token，保持或提升 12 项基准。 | 大模型视觉指令调优 | 通过结构化 token 压缩实现 **高效视觉‑语言投射**，显著降低推理成本。 |

**趋势解读**  
- **“数据‑轻”**：Self‑NPO、Bootstrapping Diffusion、EarthSynth 明确展示 **无需大规模高质量标注** 亦可训练高性能扩散模型。  
- **“迭代‑智能调度”**：TSS、DraftAttention、FastCar 通过 **时间/空间/帧率感知** 动态分配计算资源，实现 **数倍速率提升**。  
- **“跨模态合成”**：ARGS‑Diff、SpatialCrafter、VFRTok 将 **视频/光谱/遥感** 的跨域信息整合进同一生成框架，指导以后 **统一多模态生成** 的研究方向。  

---

### 2.2 持续学习（Continual Learning, CL）与跨域异常检测  

| 论文 | 方法核心 | 任务 | 关键实验/结果 |
|------|----------|------|---------------|
| **[3] CL‑CaGAN** | **Capsule‑GAN + 样本回放 + 自蒸馏**；使用 **聚类回放** 抑制灾难性遗忘；**差分增强** 稳定生成。 | 跨域 **高光谱异常检测 (HAD)** | 在多个真实 HSI 上实现 **更高检测率** 与 **持续学习能力**（对比传统单域模型）。 |
| **[4] CL‑BioGAN** | **生物启发的遗忘（Active Forgetting Loss）+ 自注意 GAN**；从 **贝叶斯视角** 设计 **CL‑Bio Loss**；轻量化参数/计算。 | 跨域 HAD | 在 **开放场景 HAD (OHAD)** 中达成 **更稳健、参数更少** 的精度提升。 |
| **[10] CoSO** | **连续子空间优化**：通过 **梯度 SVD** 动态生成一系列子空间；每任务子空间 **正交约束**；保留 **task‑specific 更新方向**。 | 通用 **连续学习**（多任务） | 在多数据集上显著超越 SOTA，尤其在 **长序列任务** 表现突出。 |
| **[27] DC‑Seg** | **解耦对比学习**：分别学习 **模态不变解剖特征** 与 **模态特定特征**；加入 **分割正则化** 提升缺失模态鲁棒性。 | 脑肿瘤分割（BraTS2020） & WMH | 在 **缺失模态** 条件下保持 **最先进** 性能，并能在 WMH 数据上迁移。 |

**趋势解读**  
- **记忆‑灵活双驱动**：从 **胶囊结构**（CL‑CaGAN）到 **生物学主动遗忘**（CL‑BioGAN），研究者正尝试 **显式遗忘** 与 **
