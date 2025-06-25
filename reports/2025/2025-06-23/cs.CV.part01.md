# 2025-06-23 · cs.CV · Part 1/1

> 论文数：99 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑06‑23 cs.CV 研究动态报告  

**概览**  
当日共收录 99 篇 cs.CV 预印本文献，涵盖 **多模态视觉‑语言（VLM/MLLM）**、**三维感知与重建**、**医学/生物影像**、**低光/图像增强**、**高效模型与知识蒸馏**、**生成式模型（Diffusion、GAN、Transformer）**、**时序/视频理解**、**遥感与卫星时序**、**异常检测、跟踪与 SLAM**、以及 **新基准/数据集** 等多个热点方向。下面按主题逐一梳理核心贡献、技术要点、实验设置与重要趋势，力求让非专业读者也能把握最新进展。

---

## 1. 多模态视觉‑语言（VLM / MLLM）与大模型通用化  

### 1.1 关键趋势  
- **从感知走向推理与规划**：Drive‑R1、Drive‑R1、AViLA 等工作把 **Chain‑of‑Thought（COT）推理** 与 **运动规划** 结合，展示大模型在自动驾驶情境中从“看到”到“决定”再到“执行”的完整闭环。  
- **跨模态检索与实例定位**：REIR、CLARE、CLIA 通过 **dual‑stream** 对齐文本与图像实例，实现 **Referring Expression Instance Retrieval (REIR)**，打通了检索、定位与跨图检索的统一框架。  
- **少样本/跨域适应**：InternSpatial、OpenEvents V1、OpenEvents V1、OpenEvents V1、OpenEvents V1 通过 **超大规模合成指令数据** 与 **多视角空间推理**，提升模型对稀疏空间关系的理解。  
- **安全与偏差审查**：SpuriVerse、GLIMPSE、C​aughtCheating、Reading Smiles 等工作系统性评估 **大模型在视觉偏差、伪影与情感识别中的错误模式**，并提供 **纠正/解释** 方法。  
- **可控生成与编辑**：CPAM、ShowFlow、OmniGen2、FilMaster、Audit & Repair、Real‑Data 等提出 **零-shot或少量对齐的图像编辑、文本‑图像多概念生成、跨域电影镜头编辑**，并通过 **自适应注意力、mask‑guided、局部提取** 等技术降低 hallucination 与身份漂移。  

### 1.2 代表性工作  

| 编号 | 题目 | 主要贡献 | 方法亮点 | 实验/数据 |
|------|------|----------|----------|-----------|
| **4** | **Drive‑R1** | 首次在 VLM 中同步 **推理(COT) 与运动规划**，并通过 **RL** 进一步强化规划一致性。 | 小规模领域特化 VLM + COT 超长／短示例监督 + RL‑based 奖励（轨迹、元动作） | 在 **nuScenes / DriveLM‑nuScenes** 上显著超越基线 VLM |
| **5** | **Referring Expression Instance Retrieval (REIR) & CLARE** | 提出 **REIR** 新任务 + **REIRCOCO** 基准；CLARE 端到端双流对齐方案，实现图像级检索 + 实例定位。 | 双流结构 + 先用检测网络抽取候选 + **Contrastive Language‑Instance Alignment (CLIA)** | 在 **MSCOCO/RefCOCO** 上创建 1M+ 讲解文本；实验显示检索+定位联合提升 23% |
| **15** | **Escaping the SpuriVerse** | 构建 **SpuriVerse** 基准（124 类 spurious 关联，1364 Q/A），系统性评估 15 大 LVLM 在 VQA 中的 **shortcut** 学习。 | 采用 **GPT‑4o** 标注错误、合成对抗样本、细粒度指标 | 最高 37.1% 准确率；在合成微调后提升至 78.4% |
| **21** | **RePIC** | 首个基于 **RL** 的 MLLM **个性化后训练** 框架，解决多概念图像标题中 **个人化** 生成不足。 | RL‑based 奖励强化视觉识别 + 语言生成协同 | 在公开多模态标题基准上超越传统 SFT，尤其在 **多概念** 场景提升 12% |
| **22** | **OpenEvents V1** | 大规模 **事件‑级多模态** 基准，覆盖 200k+ 新闻 + 400k 图像，提供 **事件描述、新闻检索、图像检索** 三任务。 | 多任务统一评估协议 + 丰富跨模态对齐标签 | 基线模型（CLIP、ViLT）在 3 项任务均有 10‑15%提升空间 |
| **23** | **InternSpatial** | 规模最大、指令多样的 **空间推理** 数据集（12M QA），并推出 **InternSpatial‑Bench** 评估单/多视图空间理解。 | 19 种指令格式 + 统一多视图、单视图评测 | 在 **VSI‑Bench** 上 +12.1%；保持通用任务性能 |
| **34** | **Generalizing VLMs to Novel Domains: Survey** | 系统化 **VLM 跨域迁移** 方法，划分 **Prompt‑based / Parameter‑based / Feature‑based** 三大类，提供全景基准与评测。 | 综述 150+ 文献，提出迁移学习新视角 | 为后续跨域 VLM 研究提供路线图 |
| **82** | **GLIMPSE** | 轻量、模型无关的 **梯度‑层重要性映射**，实现对 **LVLM** 的**跨模态** 可解释性（视觉+文本）热图。 | 融合 **gradient‑weighted attention + adaptive layer propagation** | 在 VQA‑Eval 上对齐人类关注度提升 8% |
| **77** | **Audit & Repair** | 多代理框架 **自动检测并纠正** 故事可视化中的 **一致性错误**，兼容 **Flux / Stable Diffusion** 等扩散模型。 | 迭代纠错循环 + 专用一致性得分 | 在 **StoryBench** 上一致性提升 15% |
| **67** | **RAG‑6DPose** | 将 **CAD** 3D 模型库作为 **检索增强知识库** 用于 **6D 位姿估计**，提升遮挡与新视角鲁棒性。 | 多模态 CAD 特征检索 + **Retrieval‑augmented decoding** | 在 **YCB‑Video** 与真实机器人抓取任务中误差降低 30% |
| **68** | **TAMMs** | 首个统一 **Temporal‑Aware Multimodal Model (MLLM‑diffusion)** 同时完成 **时间变化描述 (TCD)** 与 **未来影像预测 (FSIF)**。 | **Temporal Adaptation Modules** + **Semantic‑Fused Control Injection** | 对比 SOTA TCD/FSIF 方法提升 10‑20% |
| **73** | **UniTime** | 将 **生成式 MLLM** 用于 **通用视频时序定位**（Temporal Grounding），加入 **时间戳 token** 与 **自适应帧尺度**。 | 跨长短视频统一建模 + 时间 token 注入 | 在 5 大基准 (e.g., Charades‑STA) 上零样本 与 微调均领先 5% |
| **75** | **Vision as a Dialect** | 通过 **Text‑Aligned Tokenizer (TA‑Tok)** 把图像离散化映射到 **LLM 词表**，实现 **视觉理解 ↔ 生成** 的统一接口。 | 离散化 + 共享 token 空间 + 两套解码器（AR + Diffusion） | 在 VQA、图像编辑、文本‑图生成上匹配或超越专用模型 |
| **84** | **Orthogonal Projection Subspace (OoPk)** | 面向 **CTTA**（Continual Test‑Time Adaptation）的 **线性正交子空间** 与 **在线先验聚合** 方案，兼顾 **迁移学习** 与 **灾难性遗忘**。 | 正交子空间投影 + 目标感知的 mask‑driven 先验 | 在 **Cityscapes‑CTTA** 语义分割中 mIoU 提升 4.2% |
| **85** | **LEGATO** | 首个 **大规模预训练 OMR**（Optical Music Recognition）模型，直接输出 **ABC** 记谱，支持 **整页/多页** 乐谱。 | 视觉编码 + **ABC 解码** + 214k+ 训练样本 | 在 **MuseScore** 基准上错误率降低 68%/47% |
| **86** | **HAWAII** | 多教师 **LoRA‑router** 进行 **视觉专家蒸馏**，在保持**轻量**的同时汇聚多模型特长。 | **Fine‑grained token importance** + **Coarse‑grained LoRA 集合** | 在 **VQAv2、COCO‑Captions** 等任务上领先 2‑3% |
| **87** | **Reading Smiles** | 揭示 **VLM** 在面部情绪识别中对 **牙齿、眉毛** 的 **proxy bias**，并提供 **GPT‑4o** 的内部一致性分析。 | 大规模 **AffectNet‑Teeth** 子集评估 | 发现显著的 **shortcut** 学习，提示公平性风险 |
| **97** | **CaughtCheating** | 用“**社交媒体侦探**”场景测评 MLLM 对 **细微线索** 的感知与推理能力，标出模型几乎 **零成功率** 的盲点。 | 大规模 “疑似作弊” 图像‑文本对 | 为 MLLM 设计更具挑战的 **视觉‑推理** 基准提供方向 |

### 1.3 趋势洞察  
1. **从“看”到“想”再到“做”**——VLM 正在被逐步扩展到**推理+规划**（Drive‑R1、AViLA）以及**实时交互**（AViLA、Matrix‑Game）。  
2. **跨域/跨模态公平性审查**变得必要：SpuriVerse、GLIMPSE、Reading Smiles 等聚焦**偏差检测、解释与纠正**。  
3. **大模型与小模型的协同**——通过 **LoRA/Adapter / Knowledge Distillation**（HAWAII、Distilled Balanced Knowledge, LTKD）在资源受限设备（Jetson Nano、Edge ViT）上实现 **高效部署**。  
4. **数据驱动的“指令/任务”扩展**——InternSpatial、OpenEvents、OpenEvents V1、SpuriVerse 等提供 **大规模指令/场景数据**，为模型的 **多任务通用** 打下基石。  
5. **可控编辑与零-shot 生成**——CPAM、ShowFlow、OmniGen2、FilMaster 等在 **保留对象身份** 与 **多概念协同** 方面取得实质突破，预示生成式模型将更贴合实际生产需求。

---

## 2. 三维感知、重建与空间推理  

| 编号 | 题目 | 目的/任务 | 方法核心 | 数据/实验 |
|------|------|-----------|----------|-----------|
| **1** | **Shape from Polarization of Thermal Emission and Reflection** | **LWIR** 环境下 **形状恢复**（透明物体） | 新的 **发射+反射极化模型** + 直接模型 + 神经网络学习 + **ThermoPol** 基准 | 在多材质、可见光透明物体上误差下降 30% |
| **8** | **YouTube‑Occ** | **室内 3D 语义占用** 预测，使用 **YouTube** 视频（无相机标定） | **2D 视觉基金模型** → 超像素 → **占用网络蒸馏** | 在 **NYUv2 / OccScanNet** 零样本状态下 SOTA |
| **9** | **ThermalLoc** | **热像相机位姿回归**（大尺度） | **EfficientNet + Transformer** 超特征提取 +  双MLP **绝对姿态回归** | 超越 **AtLoc / MapNet / PoseNet / RobustLoc** |
| **13** | **三维重建作物冠层（Rapeseed）** | 动态 **作物冠层点云补全** | **CP‑PCN**：多分辨率图卷积编码 + 点金字塔解码 + **DGCFE** 模块 | Chamfer 距离 3.35‑4.51 cm，产量预测精度提升 11.2% |
| **14** | **Attention‑Based Ensemble for Crop Classification** | **作物分类**（Landsat‑8/9 融合） | 多特征 **Attention‑Ensemble** + 传统/集成/ANN 分类 | 50 k+ 样本，准确率提升 3‑5% |
| **24** | **Distributed Poisson multi‑Bernoulli filtering** | **分布式多目标滤波** | **GCI** 融合 + **PMB → PMBM** 近似 | 与其他分布式滤波器比较，误差更低 |
| **44** | **2D Triangle Splatting** | 用 **2D 三角形** 替代 **3D Gaussian** 进行 **可微渲染** | **紧凑性参数 annealing**，保持可微性 + 直接产生 Opaque Mesh | 视觉质量与 Gaussian‑splat 相当，且更易转至传统渲染管线 |
| **51** | **Reconstructing Tornadoes in 3D with Gaussian Splatting** | 采集 **实验室小型龙卷风** 多视角数据，用 **3DGS** 重建 | 数据采集 + 3DGS 重建 pipeline | 首个公开 **龙卷风 3D** 数据集，展示可视化细节 |
| **52** | **MCN‑SLAM** | **多智能体协同神经 SLAM**（Hybrid 隐式场景表示） | **Triplane‑Grid 组合表示** + **Intra‑to‑Inter Loop Closure** + **在线蒸馏** | 在 **DES** 实际数据集（单/多 Agent）上显著提升定位/建图 |
| **54** | **Multi‑Scale Spectral Attention for HSI Segmentation** | **高光谱语义分割**（自动驾驶） | **MSAM**：三路 1D 卷积 + 自适应聚合 → UNet skip | 在多 HSI 数据集上 mIoU 提升 2.3% |
| **57** | **Including Semantic Information via Word Embeddings for Skeleton‑based Action Recognition** | 将 **词向量** 注入 **骨骼动作识别**，提升关节语义关联 | 用 **word embedding** 替代 one‑hot，形成 **semantic volume** | 在多装配线数据集上准确率提升 4‑6% |
| **61** | **3D Arena** | **生成式 3D** 模型评估平台（人类偏好） | **ELO 排名** + **iso3d** 评测 Prompt | 收集 123 k 投票，提供行业基准 |
| **63** | **ViDAR** | **4D 重建**（动态新视图合成） | **Diffusion‑aware 伪多视监督** + **相机姿态优化** | 在 **DyCheck** 上视觉质量、几何一致性均领先 |
| **64** | **OC‑SOP** | **相机感知 3D 语义占用**（对象感知增强） | 将 **检测分支** 生成的 **对象中心** 融入 **SOP** 主干 |
