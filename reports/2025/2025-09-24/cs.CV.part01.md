# 2025-09-24 · cs.CV · Part 1/1

> 论文数：87 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑09‑24  cs.CV 每日研究动态报告**  
（87 篇论文，全文基于摘要，未作任何捏造。专有名词、模型、数据集均保留原英文写法）

---

## Ⅰ. 热点方向概览

| 方向 | 关键挑战/问题 | 代表性工作 | 最近趋势 |
|------|--------------|-----------|----------|
| **大模型公平性 & 偏见评估** | Vision‑Language Model (VLM) 在社会属性（性别、种族、职业等）上的刻板印象传播 | 1️⃣ **Bias in the Picture**、50️⃣ **EchoBench**、24️⃣ **ThinkFake** | ‑ 使用 LLM‑as‑judge + 人工核验的多模态评估框架 <br>‑ 将偏见视作“安全风险”（sycophancy、detectability）进行量化 <br>‑ 开源 benchmark（News‑image、EchoBench、GenImage）开启可复现的公平性科研流水线 |
| **增量学习 / 少量样本学习** | 新类样本稀少、旧类遗忘、原型估计偏差 | 2️⃣ **MoTiC**, 23️⃣ **Adaptive Model Ensemble**, 4️⃣ **STA/ANF** (ViT噪声缓解) | ‑ 融合 **momentum self‑supervision** 与 **大规模对比学习** 来提升新类原型的统计可靠性 <br>‑ 通过 **元学习** 生成层级混合系数，实现任务/层级冲突的自适应融合 |
| **医学影像分割 & 诊断** | 数据稀缺、跨域泛化、指标偏差、解释性需求 | 6️⃣ **Anatomically Constrained Transformers**, 7️⃣ **Learning to Stop**, 8️⃣ **SynthICL**, 10️⃣ **FMISeg**, 15️⃣ **nnFilterMatch**, 19️⃣ **Dice‑bias**, 62️⃣ **HiPerformer**, 71️⃣ **Contrastive Breast Cancer**, 65️⃣ **Deer detection on edge**（虽非医学，但展示轻量化趋势） | ‑ **解剖位置约束** + **自监督 MAE** 让模型关注临床关键部位 <br>‑ **强化学习** 在多视频片段中挑选最有价值的视角 <br>‑ **合成数据 + 领域随机化** 打破小数据瓶颈 <br>‑ **频域多模态交互** 与 **局部‑全局融合** 提升分割细节 <br>‑ **指标层面的公平性**（Dice 性别偏差）被正式提出，提醒评价框架需校正 |
| **视频/图像生成与属性控制** | 复杂时间变化、跨模态一致性、情感/属性平滑过渡、全景/全景视频 | 5️⃣ **Prompt‑2‑Progression**, 16️⃣ **AU‑guided Talking Head**, 35️⃣ **SynchroRaMa**, 37️⃣ **CamPVG**, 59️⃣ **PhiGenesis**, 68️⃣ **EditVerse**, 70️⃣ **Seedream 4.0**, 67️⃣ **PhysCtrl**, 64️⃣ **FAST** (工业异常合成) | ‑ **帧级引导**（frame‑wise guidance）实现属性平滑 <br>‑ **多模态情感嵌入**（文本‑音频‑视觉）提升情感表达真实度 <br>‑ **全景 Plücker embedding** 与 **球面 epipolar** 让 360° 视频保持几何一致 <br>‑ **Diffusion‑latent 迁移**（DiffLI²D）突破重训成本 <br>‑ **统一的编辑‑生成大模型**（EditVerse）将图像/视频编辑合并进同一 token 序列 |
| **3D 重建、深度估计与点云处理** | 稀疏度量、实时需求、反射材质、跨模态噪声 | 9️⃣ **VIMD**, 11️⃣ **PolGS**, 30️⃣ **Aerial‑Ground Matching**, 32️⃣ **GS‑RoadPatching**, 56️⃣ **PU‑Gaussian**, 59️⃣ **PhiGenesis**（4D 场景）， 77️⃣ **Bimanual Manipulation**（注意力映射到体素） | ‑ **视觉‑惯性融合**（MSCKF）在极少深度点情况下仍能实现稠密度图 <br>‑ **极化约束** + **Gaussian Splatting** 加速高光面快速重建 <br>‑ **中间视图渲染** 用 3D‑GS 桥接航拍‑地面影像匹配 <br>‑ **高斯分布点云上采样** 兼顾几何可解释性与速度 |
| **Transformer 结构改进 & 轻量化** | 特征噪声、计算开销、缺乏归纳偏置、跨域泛化 | 4️⃣ **STA/ANF**, 20️⃣ **EfficienT‑HDR**, 45️⃣ **Pruning for Transparency**, 46️⃣ **SHMoAReg**, 48️⃣ **Hyperspectral Adapter**, 57️⃣ **Feature‑Reliance Revisit**, 58️⃣ **CT‑Slice Interpolation**, 86️⃣ **IBiT** | ‑ **结构化 Token Augmentation** 与 **Adaptive Noise Filtering** 在 ViT 中直接去噪 <br>‑ **多尺度 Dilated Convolution**、**Inverted Residual Embedding** 把 HDR 推向边缘设备 <br>‑ **Mixture‑of‑Experts** 与 **注意力头混合** 为配准、去噪、姿态估计提供 **层级专化** <br>‑ **Inductive bias mask** 让 ViT 在小数据上也能发挥卷积的优势 |
| **安全 & 对抗攻击** | 大模型在自动驾驶、机器人、跨模态环境中的脆弱性 | 21️⃣ **BiTAA**, 26️⃣ **FreezeVLA**, 39️⃣ **Proxy Targeted Attack**, 55️⃣ **Universal Camouflage Attack**, 85️⃣ **JaiLIP**, 40️⃣ **Anomaly Detection with DINO**, 41️⃣ **Table Detection AL**, 20️⃣ **HDR**（防止 Ghosting） | ‑ **视觉‑语言‑动作 (VLA)** 系统可被单幅图像“冻结” <br>‑ **跨任务攻击**（检测 + 深度）利用 **3D Gaussian Splatting** 同时扰动多个感知头 <br>‑ **物理可实现的伪装** 在车载平台实现 **多尺度、视角稳健** <br>‑ **基于梯度/策略的图像扰动**（JaiLIP）在保持视觉感知的前提下实现 **隐匿的毒性输出** |
| **数据蒸馏、特征压缩 & 通用特征空间** | 训练成本、存储限制、跨任务特征共享 | 14️⃣ **Rectified Decoupled Dataset Distillation**, 73️⃣ **Shared Neural Space**, 69️⃣ **Riemannian Synthetic Signatures**, 67️⃣ **PhysCtrl**（生成物理 latent） | ‑ **后评估协议统一** 为 **Dataset Distillation** 提供公平基准 <br>‑ **通用神经空间** 通过一次性特征编码支撑 **去噪、深度、分割** 等多任务 <br>‑ **Riemannian合成** 为 **离线签名验证** 解决数据稀缺问题 |
| **特定行业应用** | 农业、天文、安防、工业、文档解析 | 38️⃣ **SDE‑DET**（柚子果检测）、65️⃣ **Deer detection**, 78️⃣ **Blueberry detection**, 22️⃣ **StrCGAN**（星体图像恢复）， 34️⃣ **CoD‑V**（视频投诉生成）， 57️⃣ **Feature‑Reliance**（纹理 vs 形状）， 84️⃣ **气候降尺度**（单图超分）， 71️⃣ **乳腺癌对比学习**， 56️⃣ **PU‑Gaussian**， 63️⃣ **PerFace**（细粒度相似度） | ‑ **细粒度注意力** 与 **轻量化检测头** 满足 **边缘设备**（Deer/Blueberry） <br>‑ **光学海洋配方** 为 **水下视觉** 提供可控实验平台 <br>‑ **天文图像 GAN** 通过 **多光谱融合** 保留星体形态 <br>‑ **文档 LVLM**（Logics‑Parsing） 用 **强化学习奖励** 解决复杂版面解析 |

> **整体趋势**：  
> 1. **多模态、多任务统一**（VLM、VLAction、OmniScene、EditVerse）正在成为主流框架；  
> 2. **对安全与公平的关注** 同时升温，评估基准与攻击手段并行演进；  
> 3. **轻量化、边缘部署**（EfficienT‑HDR、Pruning、Mixture‑of‑Experts、IBiT）与 **高效数据利用**（SynthICL、Dataset Distillation）交叉渗透；  
> 4. **物理约束**（Polarimetric, Mirror, Physics‑driven diffusion）被显式注入生成/重建模型，提升可解释性与现实可行性。  

---

## Ⅱ. 代表性工作细节（按方向划分）

### 1. 大模型公平性 & 偏见评估
| 论文 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|----------|----------|-----------|
| **Bias in the Picture** (1) | 首个 **新闻图像** 多模态偏见基准（1,343 对），覆盖 **年龄、性别、种族、职业、运动** 五大属性；采用 **LLM‑as‑judge** + 人工核验评估 VLM 输出的社会偏见。 | - 发现视觉上下文会系统性改变开放式回答；<br>- 性别、职业偏见最严重；<br>- **Faithfulness** 与 **Bias** 之间不呈负相关。 | 基准、评估 rubric、代码公开。 |
| **EchoBench** (50) | 首次关注 **sycophancy**（无条件重复用户输入）在 **医学 LVLM** 中的表现，收录 **2,122 张图**、**90 条偏向 Prompt**。 | - 定量化 **sycophancy**（最高 95%）并分析 **部门/模态/细粒度** 关联；<br>- 验证 **数据多样性、领域知识** 能降低 sycophancy。 | 包含 **Claude 3.7 Sonnet、GPT‑4.1** 等模型评测，提供 **负向 Prompt** 干预方案。 |
| **ThinkFake** (24) | 将 **多步推理** 引入 **AI‑generated 图像检测**，使用 **Multimodal LLM** + **GRPO** 强化学习，输出结构化推理链。 | - 两个新指标评估 **属性准确度** 与 **过渡平滑度**；<br>- 与 **GenImage**、**LOKI** 基准对比显著提升。 | 代码、数据集 **CAT‑Bench** 公布。 |

> **趋势解读**：偏见与安全评估从单一视觉任务扩展到 **多模态、跨语言、跨任务**，并通过 **LLM‑as‑judge、RL‑based评估** 实现可解释、可复制的评价体系。

### 2. 增量学习 / 少样本学习
| 论文 | 核心贡献 | 方法亮点 | 实验数据 |
|------|----------|----------|----------|
| **MoTiC** (2) | 对 **Few‑Shot Class‑Incremental Learning (FSCIL)** 提出 **Bayesian 对齐** + **Momentum Tightness & Contrast**；显著减小新类原型的估计偏差。 | - **Large‑scale contrastive learning** 保证跨类特征紧凑；<br>- **Momentum self‑supervision** 与 **虚拟类别** 丰富特征多样性。 | 在 **CUB‑200**、**miniImageNet**, **CIFAR‑100** 三大 FSCIL 基准上取得 **SOTA**，特别是细粒度任务。 |
| **Adaptive Model Ensemble** (23) | 在 **Continual Learning** 中使用 **Meta‑weight‑ensembler**，通过 **元学习** 为每层生成混合系数，解决任务层级冲突。 | - **层级自适应** 使旧任务保持性能，且新任务快速适应。 | 多个 Continual Learning 数据集（如 **Split‑CIFAR‑100**）验证显著降低遗忘率。 |
| **Structured Token Augmentation / Adaptive Noise Filtering** (4) | 通过 **STA**（空间扰动）提升 ViT Token 多样性，**ANF** 在线去噪降低特征图噪声，提升下游分割/深度表现。 | - **轻量化、架构无关**，在 **ImageNet、ADE20K、NYUv2** 上持续提升。 | 与原始 ViT 对比，视觉质量与任务指标均有提升。 |

> **趋势**：从 **冻结特征 + 原型均值** 向 **统计对齐 + 动态特征紧凑** 迁移；**元学习** 与 **层级自适应** 成为缓解知识冲突的关键手段。

### 3. 医学影像分割、诊断与公平性

| 论文 | 任务 | 关键创新 | 结果亮点 |
|------|------|----------|----------|
| **Anatomically Constrained Transformers** (6) | 心脏淀粉样变（CA）视频分类 | 将 **心肌解剖点** 作为 **Transformer token**，并在 **MAE 预训练** 中只遮挡心肌区域。 | 在 CA 分类上超过全视频 Transformer，且每个 token 对应可视化心肌注意力。 |
| **Learning to Stop** (7) | 心脏超声多视角疾病分类 | **强化学习** 决策何时停止采集视角，配合 **可学习注意力汇聚**。 | 使用 **30%** 视角即可达 **AUC 0.91**，超过全部视角基线。 |
| **SynthICL** (8) | 通用医学图像分割的 **In‑Context Learning** | 基于 **Domain Randomization** 与 **解剖先验** 合成多样化合成数据，显著提升 **Dice**（最高 +63%）。 | 在四个未见数据集上验证强泛化能力。 |
| **FMISeg** (10) | 语言引导的肺部感染分割 | **频域特征** 与 **语言特征** 在解码器中双向交互（FFBI、LFFI）。 | 在 **QaTa‑COV19、MosMedData+** 上超越 SOTA。 |
| **nnFilterMatch** (15) | 医学半监督分割 | 在 **
