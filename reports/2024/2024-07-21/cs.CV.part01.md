# 2024-07-21 · cs.CV · Part 1/1

> 论文数：38 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑07‑21 cs.CV 研究动态报告  
（共 38 篇论文，全文基于摘要原文撰写，未进行任何臆造）

---

## 一、热点方向概览  

| 序号 | 研究主题（关键词） | 涉及论文 |
|------|-------------------|----------|
| 1 | **室内/三维布局估计与可控生成** | 1、6、7、27 |
| 2 | **Medical Image Segmentation 与少样本学习** | 2、16、34 |
| 3 | **多模态大语言模型（LLM / MLLM）在视频/视听任务中的应用** | 3、4、5、10、15、20、32 |
| 4 | **视觉‑语言模型的压缩、蒸馏与泛化** | 9、15、19、20、28、29 |
| 5 | **3D/数字人/人像重建与渲染** | 8、14、21、24、26 |
| 6 | **虚拟试衣 & 服装相关生成** | 11、38 |
| 7 | **Domain Generalization / Adaptation 及自监督** | 9、13、18、31、33 |
| 8 | **高效/轻量化视觉Transformer 与算子** | 25、33 |
| 9 **其他** | 人体姿态/导航指令、EEG 生物标记、应力检测、偏见评估等 | 10、17、30、22、23、35、36、37、41‑38 等 |

> **总体趋势**  
> 1. **自监督 / 伪标记** 成为跨域、少标注场景的主流手段（如 Ray‑casting 自监督布局、PipeSPO 的视觉里程计、LLM‑Encoder 伪事件）。  
> 2. **大模型（SAM、CLIP、LLM、Diffusion）** 正向“轻量化+任务适配”方向倾斜，出现大量 **Parameter‑Efficient Fine‑Tuning (PEFT)**、**Low‑Rank**、**Prompt‑Diversification** 方案。  
> 3. **多模态交互** 逐步从“视觉‑语言”扩展到 **视听‑语言**、**多图‑语言**，并伴随专门的评测基准（Audio‑aware QA、MIBench）。  
> 4. **可控/结构化生成**（布局‑到‑图像、3D‑Gaussian、逆向扩散）在版权、交互与真实感方面取得显著进展。  
> 5. **行业落地**（医学报告、EEG、应激监测、交通安全、胃肠 3D 重建）显示了 CV 技术向 **高可靠性** 与 **资源受限** 场景迁移的迫切需求。

---

## 二、主题细分及代表性工作

### 1. 室内/三维布局估计与可控生成  

#### 共同挑战  
- **几何约束不足**：传统 Manhattan‑World 假设无法覆盖复杂房间或遮挡。  
- **标注成本高**：布局需要像素级标注，难以获取大规模真实数据。  
- **生成质量与几何一致性**：布局‑到‑图像需要在保持全局结构的前提下生成细节。

#### 论文概览  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验与数据 |
|------|------|----------|-----------|------------|
| 1 | **Self‑training Room Layout Estimation via Geometry‑aware Ray‑casting** | 首次将 **Ray‑casting** 用作多视角几何一致性约束，生成 **geometry‑aware pseudo‑labels**，实现无标注自监督学习。 | - 将不同相机视角的布局预测投射到同一光线，实现全方向一致性。<br>- 通过距离相机的优先级提升近视角几何推断。 | 在 **SunCG、Matterport3D、PanoContext** 等合成及真实数据集上，显著提升 SOTA 布局模型（不使用任何人工标注）。 |
| 6 | **LSReGen: Large‑Scale Regional Generator via Backward Guidance Framework** | 提出 **通用的逆向 Guidance** 解释框架，摆脱特定模型假设，实现 **large‑scale layout‑to‑image** 生成。 | - 通过 **Backward Guidance** 在潜在空间施加布局约束，无需专属前向网络。<br>- 兼容多种扩散模型。 | 在公开的大规模布局‑to‑image 基准上，生成图像质量与几何吻合度均超出已有方法。 |
| 7 | **VoxDepth: Rectification of Depth Images on Edge Devices** | 将 **3D 点云融合 + 模板校正** 用于边缘设备的深度图去噪，兼顾 **实时（27 FPS）** 与 **高精度（+31%）**。 | - 先构建稠密点云，再融合生成统一模板，用以纠正噪声、遮挡、运动引发的错误。<br>- 完全基于传统几何计算，无深度学习推理，极适合资源受限平台。 | 在 **Synthetic NYU‑Depth v2** 与 **Real‑World Intel RealSense** 数据集上表现领先。 |
| 27 | **LayoutDiT: Exploring Content‑Graphic Balance in Layout Generation with Diffusion Transformer** | 首次将 **Diffusion Transformer (DiT)** 与 **内容‑图形平衡因子** 结合，解决布局生成中的 “阻塞、重叠、尺寸过小”等常见问题。 | - 自适应因子调节 **content‑aware** 与 **graphic‑aware** 两类特征的权重。<br>- 引入 **saliency bounding box** 作为图形条件，跨模态对齐图像与几何空间。 | 在 **RICO、PublayNet** 两套布局数据集上，显著提升 **IoU** 与 **布局美学评分**，超越现有 Diffusion/Transformer 方法。 |

**综合点评**  
- **几何感知** 正成为自监督布局的核心：从光线投射（1）到逆向扩散约束（6），再到 Transformer‑层面的几何‑图形平衡（27）。  
- **边缘计算** 需求推动了 **非学习** 方法的再度流行（7），显示在资源受限场景下几何算法仍具竞争力。  
- 未来可能出现 **端到端的几何‑生成闭环**：即在布局估计的同时即刻生成符合几何约束的图像，进一步缩短从感知到内容创作的链路。

---

### 2. 医学影像分割、报告生成与主动学习  

#### 共同挑战  
- **标注成本**：医学图像需要专业医生标注，数据稀缺。  
- **计算资源**：大型通用模型（如 SAM）对显存要求高，不适合医院边缘服务器。  
- **时间序列信息**：如 OCTA、放射报告需要考虑 **纵向**（多时点）信息。

#### 论文概览  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验与数据 |
|------|------|----------|-----------|------------|
| 2 | **MedSAGa: Few‑shot Memory Efficient Medical Image Segmentation using Gradient Low‑Rank Projection in SAM** | 给出 **SAM**（Segment‑Anything Model）在医学少样本场景下的 **显存‑效率** 方案。 | - 对 **Image Encoder** 使用 **GaLore (Gradient Low‑Rank Projection)**，仅保留低秩梯度更新。<br>- **Prompt Encoder** 与 **Mask Decoder** 完全微调，兼顾灵活性。<br>- 与 **LoRA‑SAM (SAMed)**、**DAE‑Former** 对比，显存下降 **≈66%**，性能保持 SOTA 水平。 | 在 **Synapse, ACDC, KiTS** 等四大医学分割数据集上，使用 **1‑5 shot** 进行微调，取得与全参数微调相近的 Dice 分数。 |
| 16 | **HERGen: Elevating Radiology Report Generation with Longitudinal Data** | 首次在放射报告生成中引入 **多时点（Longitudinal）** 信息。 | - 使用 **Group Causal Transformer** 捕获跨时间点的因果关联。<br>- 辅助 **Contrastive Objective** 对齐图像序列与报告文本。<br>- **Curriculum Learning** 解决长序列训练的梯度不稳问题。 | 在 **MIMIC‑CXR**, **OpenI**, **ChestX‑Ray** 三套数据集上，BLEU、ROUGE、CIDEr 均显著提升（平均提升约 7%）。 |
| 34 | **Enhancing Retinal Disease Classification from OCTA Images via Active Learning Techniques** | 将 **Active Learning** 引入 OCTA 病灶分类，以降低标注需求。 | - 通过 **不确定性采样** 与 **信息增益** 选取最具价值的未标记样本进行标注。<br>- 与 **随机抽样、类别权重、过采样** 方法对比，F1 提升最高 **49%**。 | 使用 **Duke OCTA** 与 **ZJU‑OCTA** 两套公开数据集（共 4,200 张），在 **10%** 标注比例下取得接近全标注的效果。 |

**综合点评**  
- **低秩投影** 与 **PEFT** 成为医学大模型的主流降算力手段（2）。  
- **时序建模**（16）逐步突破单帧报告的局限，未来有望与 **电子健康记录（EHR）** 深度融合。  
- **主动学习**（34）展示了在高价值医学影像（OCTA）中通过少量标注即可获得可用模型，这一思路可推广至 **病理切片**、**MRI** 等其他模态。

---

### 3. 多模态大语言模型（LLM / MLLM）在视频/视听任务的进展  

#### 共同挑战  
- **音频信号利用不足**：多数视频‑LLM 只关注视觉信息，忽略音频的语义贡献。  
- **长视频帧选择**：全帧处理计算成本高，且信息冗余。  
- **文本/视频时间对齐**：视频瞬时帧与语言描述的对齐难以通过简单 pooling 完成。  

#### 论文概览  

| 编号 | 题目 | 核心贡献 | 方法亮点 |
|------|------|----------|-----------|
| 3 | **Audio‑visual training for improved grounding in video‑text LLMs** | 为 **video‑text LLM** 引入 **显式音频训练**，并提供 **音频感知 QA 基准**。 | - 架构接收 **音频+视觉** 双流输入。<br>- 在 **视频指令调优** 数据集上进行双模态微调。<br>- 发布 **human‑annotated** “audio‑aware QA” 数据集，供后续评测。 |
| 4 | **End‑to‑End Video Question Answering with Frame Scoring Mechanisms and Adaptive Sampling (VidF4)** | 设计 **三种帧评分机制**（question relevance、inter‑frame similarity、重要性）并通过 **可微分自适应采样** 实现端到端训练。 | - Frame‑selector 与 **Answer Generator** 同时优化。<br>- 在 **NExT‑QA、STAR、TVQA** 三大基准上分别提升 **+0.3% / +0.9% / +1.0%**，创 SOTA。 |
| 5 | **Prior Knowledge Integration via LLM Encoding and Pseudo Event Regulation for Video Moment Retrieval** | 将 **LLM 编码器** 用作 **跨模态融合**（而非生成），引入 **pseudo‑events** 作为时间分布先验。 | - 通过 **inter‑concept similarity** 对 CLIP / BLIP / T5 嵌入进行细化。<br>- 只需在 **Fusion Module** 中插入 LLM 编码层，即可迁移到任意 VMR 架构。<br>- 在 **Charades‑STA、ActivityNet‑Caption** 等数据集上实现 SOTA。 |
| 10 | **Navigation Instruction Generation with BEV Perception and Large Language Models** | 将 **Bird’s‑Eye‑View (BEV)** 特征与 **Multimodal LLM** 融合，用于机器人路径描述。 | - **Perspective‑BEV Visual Encoder** 将 3D 环境几何、语义统一成视觉提示。<br>- **Prompt‑tuning** 仅更新少量参数，实现高效适配。<br>- 在 **R2R、REVERIE、UrbanWalk** 上显著提升指令质量。 |
| 15 | **Distilling Vision‑Language Foundation Models: A Data‑Free Approach via Prompt Diversification** | 首次在 **Data‑Free Knowledge Distillation** 场景下使用 **Prompt Diversification**（Mix‑Prompt、Random‑Prompt、Contrastive‑Prompt）驱动 CLIP‑类模型的学生网络。 | - 通过多样化文本提示合成 **style‑diverse** 合成图像，提升学生模型在 **OOD** 场景的泛化。 |
| 20 | **Rethinking Domain Adaptation and Generalization in the Era of CLIP** | 通过 **domain prior**（如 domain‑specific prompt）提升 CLIP 零样本适配；提出 **zero‑shot adaptation & pseudo‑label self‑training** 基准。 | - 强调 CLIP 在 **少量或无源域** 情况下已具备强迁移能力，建议重新评估传统 DA/ DG 测评。 |
| 32 | **MIBench: Evaluating Multimodal Large Language Models over Multiple Images** | 建立 **多图输入** 评测框架，划分 **多图指令 (MII)、多模知识检索 (MKS)、多图上下文学习 (MIC)** 三大场景，提供 **13 K** 样本。 | - 系统性发现当前 MLLM 在 **细粒度感知、跨图推理、in‑context 学习** 上仍有较大差距。 |

**综合点评**  
- **音频加入**（3）与 **帧选择**（4）表明多模态 LLM 正从 “视觉‑语言” 向 “视听‑语言” 迁移。  
- **LLM 编码器**（5）提供了 **离散文本 → 连续时序分数** 的新思路，开启 LLM 在 **时间感知** 中的可能性。  
- **Prompt‑Driven 蒸馏**（15）与 **CLIP‑Era DA/ DG**（20）共同体现：**大模型
