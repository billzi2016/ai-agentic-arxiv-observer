# 2024-05-31 · cs.CV · Part 1/1

> 论文数：60 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑05‑31 cs.CV 研究动态报告**  
（共 60 篇论文，全文基于摘要，专有名词、模型、数据集、方法均保持原文英文）

---

## 一、整体热点概览

1. **Diffusion 模型的多维进化**  
   - 从 **安全防御**（对定制化扩散模型的攻击）到 **高效采样**（一帧生成、加速蒸馏）再到 **跨模态/3D/4D 生成**（单图 → 3D 对象、全景视频、室内场景），形成了跨安全、效率、内容多样性的完整生态链。  
2. **半监督学习 + 分布适应**  
   - 为解决标注成本与标记分布不匹配问题，出现了 **特征自适应、伪标签解耦、教师多样化** 等新范式。  
3. **Skeleton / 3D 动作与 OOD 检测**  
   - 将 **视觉‑语言知识** 注入骨骼动作表征、探索 **OOD 检测**、以及 **在线实时检测** 成为动作理解的三大方向。  
4. **Vision‑Language 在医学与多模态大语言模型（MLLM）中的渗透**  
   - 从 **放射报告生成**、**解剖部位检测** 到 **多代理推理、结构对齐**，体现了跨域知识迁移的趋势。  
5. **模型压缩、剪枝与高效推理**  
   - 包括 **多头注意力自动剪枝**、**自监督蒸馏**、**特征压缩解耦**，旨在让大模型在边缘设备上可用。  
6. **评测基准与负责任 AI**  
   - 新的 **Video‑MME** 视频‑LLM基准、**CLIP 长尾鲁棒性**分析、**公平性、校准、腐蚀鲁棒性** 等评估工作，为后续方法提供统一检测平台。  

下面按照 **主题子方向** 逐一展开，并列出 **每篇论文的核心贡献与实验场景**，力求信息完整、易于非专业读者理解。

---

## 二、主题细分与代表性工作

### 2.1 Diffusion 模型：安全、效率与跨模态生成  

| 编号 | 核心贡献 | 方法亮点 | 实验任务 / 数据集 |
|------|----------|----------|-------------------|
| **1** | **DisDiff**：针对 DreamBooth 等定制化扩散模型的 **Token‑Level Attention Erasure Attack**，通过 **Cross‑Attention Erasure** 与 **Merit Sampling Scheduler**，在两个人脸基准上提升 FDFR 12.75% 与 ISM 7.25%。 | 利用 **subject‑identifier token** 重要性，显式抹除跨注意力；采样过程自适应调幅。 | 两个人脸基准（两种常用 Prompt） |
| **14** | **4Diffusion**：首个 **多视角视频 Diffusion** 用于 **4D 内容**（时间+空间）生成，提出 **Learnable Motion Module** 与 **4D‑aware Score Distillation**，兼容 **动态 NeRF**。 | 通过统一 3D‑aware Diffusion 与多视角运动建模，解决时间一致性与闪烁问题。 | 单目视频→4D 生成（定量+定性） |
| **15** | **Adv‑KD**：**Adversarial Knowledge Distillation** 将 Diffusion 与 GAN 融合，实现 **更少层次、少步采样** 的高效生成。 | 以预训练 Diffusion 作为教师，学生网络通过层级对抗学习预测多个时间点的输出。 | 与多种基准比较，采样速度显著提升，质量保持。 |
| **24** | **Diffusion Models Are Innate One‑Step Generators**：发现 **Diffusion 层在不同时间步激活不同**，通过 **冻结多数层** 与 **独占分布损失** 实现 **单步生成**（CIFAR‑10 FID 1.54 等）。 | 通过 **分布蒸馏** 避免教师‑学生局部极小点不匹配问题。 | 多个小分辨率数据集（CIFAR‑10、AFHQ‑v2、FFHQ、ImageNet‑64） |
| **46** | **Kaleido Diffusion**：在 **Conditional Diffusion** 中加入 **Autoregressive Latent Modeling**（文本、检测框、对象块、视觉 tokens）提升 **样本多样性**，在保持图像质量的同时降低 **classifier‑free guidance** 对多样性的抑制。 | 多种离散潜在表示 → 扩展条件空间。 | 标准文本‑to‑image 基准（多样性指标） |
| **47** | **Spectrum‑Aware Parameter Efficient Fine‑Tuning (SODA)**：针对大规模 Diffusion，使用 **Kronecker‑Product + Stiefel Optimizer** 同时调节 **奇异值与基向量**，在保持参数效率的同时提升表征能力。 | **光谱感知** 的适配框架，首次对 **Orthogonal 矩阵** 进行高效微调。 | 文本‑to‑image Diffusion 模型（多个任务） |
| **48** | **Unified Directly Denoising DDDM (uDDDM)**：统一 **Variance Preserving (VP)** 与 **Variance Exploding (VE)** 两种 Diffusion，提出 **自适应 Pseudo‑Huber loss** 与 **存在唯一解路径** 的理论证明，实现 **一键多步** 采样。 | 兼容 VP/VE，提供统一实现；单步 FID ≈ 2.5。 | CIFAR‑10（VP/VE） |
| **58** | **A‑SDM**：针对 **Stable Diffusion** 的 **模型装配 + 特征继承** 两大策略，分别通过 **模型重组+蒸馏** 与 **块级/层级/单元级跳过** 加速推理。 | 轻量化模型速度提升 **22.4%**，特征继承提升 **40%**。 | SDM 生成速度与视觉质量评估 |
| **53** | **Bootstrap3D**：自动生成 **1 M 条多视角图像 + 高质量描述**，使用 **2D/Video Diffusion + MV‑LLaVA 过滤** 为 3D‑aware Diffusion 供数据，提出 **Training Timestep Reschedule (TTR)** 促进视角一致性。 | 解决 **3D 数据稀缺** 问题，提升 3D 生成的 **美观度、文本对齐、视角连贯**。 | 多视角生成基准（视觉质量、对齐度） |
| **49** | **Mixed Diffusion (MiDiffusion)**：针对 **Floor‑conditioned 3D Indoor Scene Synthesis**，提出 **离散‑连续混合扩散**（类别 + 位置/尺寸/朝向），并使用 **corruption‑and‑masking** 处理部分约束。 | 同时处理 **离散语义** 与 **连续几何**，实现 **场景补全 + 家具布置**。 | 3D‑FRONT 数据集（场景合成与补全） |
| **12** | **Hybrid Fourier Score Distillation (hy‑FSD)** + **Fourier123**：在 **单图→3D 对象** 中，把 **3D 空间域** 与 **2D 频域** 目标融合，利用 **Fourier 变换** 改善细节。 | 兼顾 **几何一致性** 与 **视觉细节**，1 min 生成时间。 | 单图到 3D 对象（定量/视觉） |

**趋势解读**  
- **从“防御 → 加速 → 跨模态”** 的递进显示，研究者首先关注 Diffusion 的安全风险（Paper 1），随后聚焦 **推理效率**（15、24、47、48、58），最后探索 **跨域生成**（14、12、49、53），形成了完整的技术闭环。  
- **多模态潜在表示（Kaleido、MiDiffusion）** 与 **光谱/频域调优（SODA、hy‑FSD）** 正在成为突破生成多样性与细节的关键手段。  

---

### 2.2 半监督学习与分布适应  

| 编号 | 核心贡献 | 方法亮点 | 实验场景 |
|------|----------|----------|----------|
| **2** | **Self‑Supervised Feature Adaptation (SSFA)**：在 **标签/未标签分布不一致** 情形下，**解耦伪标签生成** 与 **自监督任务** 同步适应特征提取器。 | 将自监督任务嵌入 SSL 框架，实现 **特征迁移**，提升伪标签质量。 | 多种 SSL 基线，跨分布实验。 |
| **5** | **PrevMatch**：利用 **训练期间的历史模型** 直接生成 **先前伪标签**，并通过 **高度随机化的 Ensemble** 最大化利用时间知识。 | 简单 plug‑in，可与任何 SSL 方法结合，计算开销极低。 | 三个语义分割基准（提升显著）。 |
| **17** | **Regularized Parametric InfoMax (RPIM)**：在 **Generalized Category Discovery** 中采用 **InfoMax + 伪标签正则化**，并提出 **语义偏置变换** 替代全模型微调。 | 保持 **已知/未知类独立性**，提升未知类识别 3.5% avg。 | 6 大公开数据集。 |
| **19** | **Power of Cooperative Supervision**：构建 **多类 3D LiDAR 数据集** 与 **Multiple‑Teachers 框架**（类别‑专属教师）并配合 **PieAug** 伪标签增强。 | 通过 **教师协作** 提升 3D 检测质量，广泛实验 WOD、KITTI、内部数据集。 | 3D 半监督目标检测。 |
| **30** | **Rethinking OWSSL**：系统性指出 **分布不匹配** 与 **归纳推断** 两大假设不成立，呼吁 **训练设置、评估方式、学习策略** 全面重新审视。 | 论文更多是 **概念性批判**，为后续方法提供方向。 | 无实验，仅理论分析。 |

**趋势解读**  
- **分布漂移** 已成为 semi‑supervised 研究的核心痛点，**SSFA、PrevMatch** 通过 **自监督适配** 与 **时间知识复用** 展示了实用的解决思路。  
- **信息最大化 (InfoMax)** 与 **多教师协作** 为 **类别泛化** 与 **跨模态特征共享** 提供了新的理论与实践框架。  

---

### 2.3 骨骼动作表示、在线检测与 OOD  

| 编号 | 核心贡献 | 方法亮点 | 实验数据 |
|------|----------|----------|----------|
| **3** | **C²VL**：跨模态对比学习，用 **Vision‑Language 知识 Prompt** 对 **Skeleton** 动作进行 **渐进蒸馏**，仅在推理阶段使用骨骼。 | **跨模态软目标**（自相似 + 跨模一致性）帮助学习 **任务无关** 表征。 | NTU‑RGB+D 60、120、PKU‑MMD（SOTA） |
| **7** | **Skeleton‑OOD**：端到端骨骼模型 **同时识别 ID 动作 & 检测 OOD**，首次将 **经典 OOD 检测技术** 迁移到 **Skeleton** 域。 | 统一框架，显著优于后置 OOD 方法。 | NTU‑RGB+D 60、120、Kinetics‑400 |
| **38** | **MALT**：**Multi‑scale Action Learning Transformer** 用 **层级编码 + 稀疏注意力帧评分** 实现 **在线动作检测**（实时、无未来帧）。 | **递归解码器** 参数更少，跨尺度特征融合。 | THUMOS’14、TVSeries（SOTA） |
| **23** | **Trajectory Forecasting via Low‑Rank Adaptation of Discrete Latent Codes**：利用 **VQ‑VAE 实例化码本** + **低秩更新** 为每条轨迹提供专属离散表示，随后 **Diffusion 预测**。 | 解决 **后验崩溃** 与 **多样性‑保真度平衡**。 | 3 大轨迹预测基准（SOTA） |
| **56** | **RGTR**：针对 **Temporal Sentence Grounding**，以 **Region‑Guided Anchor Pair** 替代学习 Query，确保 **查询多样性** 与 **IoU‑aware 打分**。 | 明确区域指导，避免重复提议。 | QVHighlights、Charades‑STA、TACoS（SOTA） |

**趋势解读**  
- **跨模
