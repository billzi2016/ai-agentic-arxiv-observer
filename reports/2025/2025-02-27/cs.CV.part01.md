# 2025-02-27 · cs.CV · Part 1/1

> 论文数：119 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑02‑27 计算机视觉（cs.CV）日度研究动态报告  
**共 119 篇论文（第 1/1 部分）**  

> 本报告严格依据每篇论文的摘要撰写，未经自行推断。所有模型、数据集、方法名称均保留原英文形式。为方便非专业读者，报告在每个技术点后提供简要的科普解释。  

---  

## 1️⃣ 当日热点方向概览  

| 热点主题 | 涉及论文数（≈） | 关键技术趋势 |
|----------|----------------|--------------|
| **Multimodal Large Language Models (MLLMs) & Vision‑Language Fusion** | 15+ | 动态视觉‑语言对齐攻击、帧选择、自动化提示、跨模态可靠性提升、任务‑级别自适应 |
| **Diffusion‑Driven Generation & Denoising** | 18+ | 零‑shot个性化（SubZero、UIFace、Txt2HSI‑LDM 等）、BEV 去噪（BEVDiffuser）、图像/视频去噪、超分（MFSR）、对抗补丁生成（SAP‑DIFF） |
| **3D 感知与重建（点云、Gaussian Splatting、姿态估计等）** | 14+ | 脉冲神经网络低功耗点云去噪、单目轨迹恢复、动态 Gaussian Splatting 优化（TrackGS、EDGS）、低资源 avatar（LUCAS、Avat3r） |
| **连续学习 / 动态适应** | 4+ | VR‑VQA 持续适配（ASAL），持续扩散异常检测（One‑for‑More），Test‑time 模态泛化（TTMG），自适应记忆回放 |
| **弱标注 / 轻量监督** | 7+ | 单点弱监督 3D 实例分割（YoCo），弱监督甲状腺结节分割，轻量化跟踪（CFTrack），高效的哈希检索（LCDH），小样本医疗图像分割（TTMG） |
| **模型安全 & 对抗鲁棒性** | 9+ | MLLM 视觉‑语言对齐攻击（DynVLA），人物重识别属性攻击（AP‑Attack），半隐式物体识别对抗补丁（SAP‑DIFF），交通标志 “Snowball” 攻击，灰盒防御（LISArD），点云黑盒攻击（NoPain） |
| **Foundation Model 分析 & 改进** | 8+ | CLIP 多物体偏差研究（两篇），对象幻觉评估（F‑CLIPScore），信息瓶颈视角的 MAE（MI‑MAE），多模态可靠性去混淆（MLAD） |
| **新基准/数据集** | 6+ | VR‑VQA & CL 基准，RUBIK 图像匹配挑战，LMHLD 大规模滑坡数据集，WalnutData 农业遥感数据，DIPSER 学生参与数据集，LIVS 城市空间对齐数据集 |

> 综上，**多模态融合（尤其是 LLM+视觉）**、**扩散模型在生成、去噪、跨域适配中的统治地位**，以及**低功耗/轻量化 3D 感知** 是当日最集中、也是技术交叉最活跃的三大方向。

---  

## 2️⃣ 代表性方向及核心论文剖析  

下面分别按技术主题罗列所有相关论文，先概述该方向的共同问题与创新点，再对每篇论文的核心贡献、方法亮点、任务场景、实验数据集进行逐条说明。  

### 2.1 Multimodal Large Language Models (MLLMs) 与 Vision‑Language 对齐  

| 编号 | 论文标题 | 关键贡献 |
|------|----------|----------|
| 4 | **Improving Adversarial Transferability in MLLMs via Dynamic Vision‑Language Alignment Attack** | 提出 **DynVLA**，在视觉‑语言连接层注入动态扰动，使对抗样本在不同 MLLM（BLIP2、MiniGPT‑4、LLaVA、Gemini 等）之间的迁移率大幅提升。 |
| 8 | **M‑LLM Based Video Frame Selection for Efficient Video Understanding** | 设计轻量级的 **M‑LLM 帧选择器**，利用两种监督信号（单帧重要性得分、基于 LLM 的多帧选择）自动挑选与用户查询最相关的帧，显著提升 ActivityNet、NExT‑QA、EgoSchema 等长视频 QA 基准的表现。 |
| 28 | **InPK: Infusing Prior Knowledge into Prompt for Vision‑Language Models** | 在可学习的提示 token 初始化阶段注入 **类别特定的先验知识**，并在多层特征上多次交互，显著增强零/少样本图像分类的泛化能力。 |
| 30 | **Open‑Vocabulary Semantic Part Segmentation of 3D Human** | 首个支持 **3D 人体** 的开放词汇分割框架，使用 SAM 生成 2D 视图提案、HumanCLIP 跨模态嵌入以及 **MaskFusion** 将多视图特征融合至 3D 语义掩码。 |
| 53 | **Joint Fusion and Encoding: Advancing Multimodal Retrieval from the Ground Up** | 将视觉‑文本早期融合至单塔结构，利用两阶段训练（后训练适配 + 指令微调）改进大模型检索，尤其在需要复杂跨模态推理的任务中效果突出。 |
| 55 | **AsymLoRA: Harmonizing Data Conflicts and Commonalities in MLLMs** | 提出 **Asymmetric LoRA**，用任务‑特定低秩投影 B 处理冲突目标，公共投影 A 捕获共享知识，实现在多模态指令微调中的显著性能提升。 |
| 57 | **3D‑AffordanceLLM: Harnessing Large Language Models for Open‑Vocabulary Affordance Detection in 3D Worlds** | 将 LLM 迁移到 3D 可供性检测，提出 **Instruction‑Reasoning Affordance Segmentation (IRAS)** 任务，使用多阶段预训练（ROPS）与微调实现约 8% mIoU 提升。 |
| 62 | **New Dataset and Methods for Fine‑Grained Compositional Referring Expression Comprehension via Specialist‑MLLM Collaboration** | 新建细粒度 REC 数据集并提出 **Specialist+MLLM** 双路方案：轻量模型处理简单样本，强大 MLLM 负责复杂推理，显著提升准确率与效率。 |
| 75 | **Multimodal Representation Alignment for Image Generation: Text‑Image Interleaved Control Is Easier Than You Think** | 在 Diffusion Transformer（SD3.5）上加入 **QwenVL** 融合文本‑图像多模态对齐，实现任意文本‑图像交叉控制，GenEval 评测 0.69 分，性能匹配 SOTA。 |
| 84 | **HVI: A New Color Space for Low‑light Image Enhancement**（虽为 LLIE，但提出的 **HVI** 颜色空间与 VLM 对齐有潜在价值） | 将极化 HS 映射与可学习强度相结合，构建更适合亮度恢复的颜色空间，提升 10+ 数据集的 LLIE 指标。 |
| 85 | **Explainable, Multi‑modal Wound Infection Classification from Images Augmented with Generated Captions** | 使用 **Wound‑BLIP** 生成 GPT‑4o 风格的伤口描述，再通过跨模态注意力进行检索，提升 DFU 感染检测的可解释性和准确率。 |
| 101 | **VideoA11y: Method and Dataset for Accessible Video Description** | 结合 MLLM 与视频可访问性指南，构建 **VideoA11l‑40K** 大规模盲人友好视频描述数据集，实现对比人类注释的可竞争性能。 |
| 113 | **Investigating and Enhancing Vision‑Audio Capability in Omnimodal Large Language Models** | 通过 **Self‑KD** 将视觉‑文本的对齐知识传递给视觉‑音频子模型，显著提升 OLLM 在音频查询上的表现。 |
| 115 | **NoPain: No‑box Point Cloud Attack via Optimal Transport Singular Boundary** | 采用 OT 发现点云数据流形的奇异边界，实现 **无梯度、模型无关的黑盒攻击**，兼顾高转移性与计算效率。 |

#### 共同挑战与创新点  

1. **跨模态对齐不稳**：多数 MLLM 在文本‑视觉、文本‑音频、文本‑3D 等多模态对齐上仍存在 **模态不一致、迁移率低** 的问题。  
   - **DynVLA**、**DynVLA**、**AsymLoRA** 通过在视觉‑语言桥接层注入动态扰动或非对称投影，显式提升跨模型鲁棒性。  
   - **InPK**、**Joint Fusion**、**MLAD**（后见于多模态可靠性方向）通过在特征层面强化先验或去混淆，间接提升对齐质量。  

2. **高效帧/样本筛选**：大模型在处理长时视频或海量图像时仍受计算瓶颈。  
   - **M‑LLM 帧选择** 利用 **MM‑LLM** 本体返回的 **单帧重要性分** 与 **LLM 基于字幕的多帧选择**，实现显著的算力/性能折中。  

3. **可解释/可交互的多模态推理**：  
   - **VideoA11l**、**Wound‑BLIP**、**CoCa‑CXR** 等把 **生成式文本** 作为中介，提升模型对视觉信息的可解释性。  
   - **SAP‑DIFF** 通过扩散模型在潜在空间实现 **语义对抗补丁**，为安全评估提供新的可解释手段。  

#### 代表性差异  

| 论文 | 主要技术手段 | 与同类工作的关键区别 |
|------|--------------|-----------------------|
| DynVLA | 动态扰动注入 vision‑language connector | 只针对 **跨模型迁移**（而非单模型鲁棒） |
| M‑LLM 帧选择 | 两种监督信号 + 冻结下游 M‑LLM | **轻量级**、依赖 **LLM 生成的多帧标签**，区别于传统的均匀采样 |
| InPK | 先验注入 + 多层交互 | 通过 **学习 token 初始化即融合先验**，避免后期过拟合 |
| AsymLoRA | 任务‑特定 B + 共享 A 的 **非对称 LoRA** | 同时捕获冲突与共性，优于单一 LoRA 或 LoRA‑MoE |
| 3D‑AffordanceLLM | LLM + 自定义解码器，IRAS 任务 | 将 **自然语言指令** 直接映射到 3D affordance mask，突破传统的标签‑驱动分割 |

---  

### 2.2 Diffusion 模型的多元化应用  

| 编号 | 论文标题 | 任务 & 创新 |
|------|----------|------------|
| 5 | **SubZero: Composing Subject, Style, and Action via Zero‑Shot Personalization** | **零‑shot** 主题‑风格‑动作组合，无需微调；引入 **正交时间聚合** 与 **内容/风格投射器** 抑制泄漏。 |
| 11 | **BEVDiffuser** | 在 **BEV** 特征图上插入 **diffusion denoiser**，以真实目标布局为条件，实现 12.3% mAP、10.1% NDS 提升。 |
| 14 | **Spatial‑Spectral Diffusion Contrastive Representation Network (DiffCRN)** | 将 **DDPM** 与 **对比学习** 结合，创新 **SSAD / SGSAD** 自注意力去噪模块，提升 HSI 分类。 |
| 15 | **Txt2HSI‑LDM(VAE)** | **语言驱动** 的高光谱合成，使用 VAE 降维 + 半监督扩散；实现小样本、类别不均衡问题的缓解。 |
| 31 | **MFSR** | 在 **扩散去噪** 中注入 **分形特征**（多尺度自相似），提升超分细节保真度。 |
| 38 | **One‑for‑More: Continual Diffusion Model for Anomaly Detection** | 为 **持续异常检测** 设计 **梯度投影** + **奇异值分解** 记忆压缩，克服扩散模型的遗忘与幻觉。 |
| 44 | **GenPC: Zero‑shot Point Cloud Completion via 3D Generative Priors** | 将 **单视图 3D 生成模型** 与 **深度提示** 结合，实现零射点云补全，兼顾几何保持。 |
| 45 | **Identity‑preserving Distillation Sampling (IDS)** | 在 **SDS** 中加入 **固定点迭代正则化 (FPR)**，保持身份、姿态等结构信息，提升编辑与 NeRF 应用。 |
| 46 | **Image Referenced Sketch Colorization Based on Animation Creation Workflow** | 使用 **split cross‑attention + LoRA** 将草图与 RGB 参考图分离，避免颜色泄漏与空间伪影。 |
| 48 | **RUBIK: A Structured Benchmark for Image Matching across Geometric Challenges** | 虽不是生成模型，但提供 **几何难度分层** 的评估平台，可帮助评估去噪/匹配模块的鲁棒性。 |
| 55 | **AsymLoRA**（同上） | 在 **扩散+LLM** 的微调阶段加入非对称 LoRA，兼顾冲突与共性。 |
| 60 | **OverLoCK** | 将 **动态卷积 (ContMix)** 与 **概要‑细致双流** 结构引入纯 ConvNet，提升在资源受限设备上的表现（相当于一种“扩散‑式”特征强化）。 |
| 70 | **Show and Tell: Visually Explainable Deep Neural Nets via Spatially‑Aware Concept
