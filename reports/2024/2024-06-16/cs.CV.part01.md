# 2024-06-16 · cs.CV · Part 1/1

> 论文数：36 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2024‑06‑16 cs.CV 研究动态报告  
（共 36 篇论文，覆盖 **多模态大语言模型、文本‑图像生成、医学/遥感图像、3D 感知、对抗安全、解释性、基准数据集等** 多个前沿方向）

---

### 一、热点方向概览  

| 方向 | 代表性论文（编号） | 关键技术关键词 | 主要实验/数据集 |
|------|-------------------|----------------|----------------|
| 多模态大语言模型（MLLM）与视觉‑语言理解 | 1, 4, 6, 12, 14, 15, 24, 32, 33 | LLM/LLM‑vision 接口、检索增强标签、视频‑LLM、Hallucination 生成、概念‑引导、数据选取、Human‑in‑the‑loop 评估 | CrashEvent、GUI‑World、VELOCITI、AutoHallusion、COG、COINCIDE、WildVision‑Arena、NeRF‑intrinsic |
| 高分辨率文本‑驱动图像生成 | 2, 23, 35 | 自动回归（Auto‑Regressive）+尺度递进、因果时间注意、量化压缩 | STAR（1024×1024）、ViD‑GPT（长视频）、Diffusion‑Transformer 量化 |
| 长尾与稀疏医学/皮肤影像分类 | 3, 28 | Saliency‑Guided Mixup、SAM‑增强数据增强 | ISIC2018、三大医学数据集 |
| 遥感图像语义分割与自监督预训练 | 5, 10, 22 | PyramidMamba（Mamba‑结构‑金字塔融合）、SAM 自动标注、ExPLoRA（LoRA+自监督） | OpenEarthMap、ISPRS Vaihingen/Potsdam、PIXray、PIDray、卫星图像 |
| 3D 感知（LiDAR／多视图重建／占用预测） | 16, 9, 27, 20, 31 | SparseDet、Multi‑View CAD‑Sketch、α‑OCC（不确定性传播+层级共形预测）、迭代视差校正、相机色彩/调光融合 | nuScenes、KITTI、MV2Cyl dataset、SceneFlow、ETH3D |
| 人体检索 / 姿态估计 | 7, 30, 25 | 局部对齐（Bidirectional Attention、Mask Phrase）、实时类目姿态估计（ResNet‑FPN+解耦解码）、混合现实 3D 目光追踪 | CUHK‑PEDES、ICFG‑PEDES、RSTP‑Reid、 CAMERA/REAL、MR 场景 |
| 对抗攻击与防御 | 11, 18 | 语义遮罩攻击、解耦视觉特征掩码 | FaceForensics++、多种对抗基准 |
| 可解释性与特征归因 | 8 | IG2（迭代梯度路径） | ImageNet、MNIST、CelebA、Wafer‑Map |
| 基准数据集、评测平台 | 4, 12, 13, 14, 17, 32 | 动态 GUI 视频、严格视频‑语言蕴含、噪声标注基准、自动 Hallucination 生成、电影 Tropes 推理、真实交互偏好 | GUI‑World、VELOCITI、COCO‑N/Cityscapes‑N、AutoHallusion、TiM、WV‑Arena |
| 其它创新 | 21（X‑射线开放词汇检测）、29（太阳耀斑预测）、34（GAN 生成表情）、36（Diffusion‑OOD） | CLIP‑Adapter、主动学习、GAN‑情感空间、Diffusion‑重构 OOD | PIXray、PIDray、Solar‑Flares、Aff‑Wild2、AffNet |

> **总体趋势**：  
> - **MLLM 向“动态、检索增强、概念驱动”跨模态推理演进**；  
> - **高分辨率文本‑图像生成从扩散转向高效 Auto‑Regressive**；  
> - **遥感与医学领域普遍采用 “Foundation‑Model + 自动标注” 的低成本标注方案**；  
> - **稀疏/全局特征聚合（如 SparseDet、Alpha‑OCC）提升 3D 感知实时性与鲁棒性**；  
> - **对抗安全关注从像素级噪声转向语义遮罩、特征解耦**；  
> - **解释性方法（IG2）开始兼顾前向/逆向梯度**；  
> - **新基准（GUI‑World、VELOCITI、TiM、AutoHallusion）聚焦动态、长程、Hallucination 多维度评测**。

---

### 二、代表性工作与核心贡献（按方向归类）

#### 1️⃣ 多模态大语言模型与视觉‑语言系统  

| 编号 | 题目 | 核心创新 | 任务/场景 | 实验亮点 |
|------|------|----------|-----------|----------|
| **1** | **Learning Traffic Crashes as Language** | 将真实交通事故报告转化为**文本语言**，构建 **CrashEvent**（19.3k 条结构化报告+基础设施、环境、视觉信息），并 **微调大型语言模型（LLM）** 进行事故类型、严重程度、伤亡人数等多任务预测。 | 交通安全因果分析、What‑if 场景推理。 | F1 从 34.9% 提升至 53.8%，并实现 **开放式情境推理**（可生成“若‑则”分析）。 |
| **4** | **GUI-World** | 首个 **视频‑GUI** 多模态基准，覆盖 6 类桌面/Web/移动 GUI 场景、8 种任务问答（多帧、操作历史），并提供 **Human‑MLLM** 标注。 | 动态 GUI 感知与指令生成。 | 评测现有 Image‑LLM、Video‑LLM，发现 **缺少关键帧/历史信息** 时性能急剧下降；微调的 **GUI‑Vid** 可略提升但仍受限于底层 LLM。 |
| **6** | **Reminding Multimodal LLMs of Object‑aware Knowledge with Retrieved Tags** | 引入 **检索增强标签（Tag）** 作为视觉‑语言对齐的中间桥梁（TUNA），通过 **Tag‑grounded 视觉指令微调** 来解决 **新颖对象、虚假对象、属性遗漏** 三大缺陷。 | 视觉指令遵循、细粒度对象描述。 | 在 12 项基准上均超过同模型基线；在 **零样本** 场景使用自建 Tag 数据库亦可保持优势。 |
| **12** | **VELOCITI** | 设计 **StrictVLE**（严格视频‑语言蕴含）评测，要求模型对正/负描述做 **分类** 而非排序；提供 **ClassicVLE** 与 **MC** 两种对比评价。 | 短片段视频的 **角色‑动作‑关联** 复合推理。 | 最佳模型 LLaVA‑OneVision 44.5% 仍远低于人类 93%；动作理解明显落后于角色识别。 |
| **14** | **AutoHallusion** | 自动化生成 **视觉‑语言 hallucination** 基准，利用 **场景噪声注入、答案对抗生成**，覆盖合成与真实图像两大子集。 | 检测 LVLM **幻觉**（错误/过度自信回答）。 | GPT‑4V、Gemini‑Pro 等在合成/真实集上成功诱发 **97.7% / 98.7%** 幻觉；提供错误模式与可解释性分析。 |
| **15** | **Light Up the Shadows** | 引入 **概念‑引导（Concept‑Guided）** 双阶段框架 **COG**，先用 **Concept Integration** 过滤长尾实体的图文配对，再通过 **Evidence Fusion** 给出可解释证据。 | 长尾实体图文匹配（MMKG 构建）。 | 在自建 25k 长尾实体对数据上提升 **准确率** 并提供 **人类可验证解释**。 |
| **24** | **Concept‑skill Transferability‑based Data Selection for LVLMs** | 基于 **小模型激活聚类** 挑选高 **概念‑技能（concept‑skill）** 多样性与 **可迁移性** 的指令微调样本（COINCIDE），大幅降低训练成本。 | LVLM 指令微调数据规模压缩。 | 只用 **20%** LLaVA‑1.5 数据即可匹配全数据表现，训练时长下降 70%。 |
| **32** | **WildVision** | 通过 **WV‑Arena** 在线收集人类偏好，构建 **WV‑Bench**（500 条高质量交互），并使用 **GPT‑4** 充当判官，实现 **Spearman 0.94** 与 Elo 排名的高度一致。 | 真实场景下 VLM 人类偏好评估。 | 大模型（GPT‑4V、Claude‑3‑Sonnet）在细粒度上下文、空间推理、专业知识上仍存在显著缺陷。 |
| **33** | **Learning Relighting and Intrinsic Decomposition in Neural Radiance Fields** | 将 **光照变化** 用作 **伪标签**，在 NeRF 框架中联合学习 **反射率/阴影**，无需真实标注；加入 **物理约束** 防止过拟合。 | 场景内部光照分离、图像编辑。 | 在合成与真实场景上均实现 **显著提升**，且可直接用于后期 ** relighting** 与 **图像编辑**。 |

> **趋势解读**  
> 1. **检索增强的标签或概念** 正成为弥补视觉‑语言对齐不足的关键手段（如 TUNA、COG）。  
> 2. **动态/时序信息**（GUI‑World、VELOCITI）逐渐成为衡量 MLLM 实际智能的硬指标，迫切需要 **视频‑LLM** 与 **时序注意** 的改进。  
> 3. **Hallucination 评估** 正从手工构造向 **自动化、大规模** 转换，推动模型在安全可信方向的自检能力。  
> 4. **数据选取（COINCIDE）与人类偏好评测（WildVision）** 正在形成闭环：高质量、低成本的指令数据 + 实际交互反馈 = 更高效的 LVLM 迭代。

---

#### 2️⃣ 高分辨率文本‑驱动图像生成  

| 编号 | 题目 | 创新点 | 关键技术 | 结果/效率 |
|------|------|--------|----------|-----------|
| **2** | **STAR** | **Scale‑wise Auto‑Regressive** 生成，突破 256×256 限制，实现 **1024×1024**；采用 **预训练文本编码器**、**归一化 2D‑RoPE**、以及 **因果采样** 稳定高分辨率结构。 | Auto‑Regressive、2D‑RoPE、Stable Sampling | 在 A100 上 1024×1024 生成仅 **2.21 s**，图像质量、文本‑一致性超过扩散/AR 基线。 |
| **23** | **ViD‑GPT** | 将 **GPT‑style 单向生成** 引入 **Video Diffusion Models**；使用 **因果时间注意** 与 **kv‑cache** 实现 **长程上下文** 与 **显著加速**。 | Causal Temporal Attention、Prompt‑as‑Frames、kv‑cache | 在长视频生成上取得 **SOTA** 定量/定性成绩，推理速度提升数倍。 |
| **35** | **Quantizing Diffusion Transformers** | 首次在 **Transformer‑only Diffusion** 上实现 **后训练量化（PTQ）**，提出 **单步激活校准 + 分组权重量化**，无需再训练。（针对低位 4‑bit/8‑bit） | PTQ、Group‑wise Quantization | 在条件图像生成任务上保持 **视觉质量**（与原始 Float32 差距 < 2%），显著降低显存与推理时间。 |

> **趋势**：  
> - **Auto‑Regressive** 逐步取代 **扩散** 成为高分辨率图像的主流路径，尤其在 **文本‑约束一致性** 与 **推理速度** 上表现更佳。  
> - **因果/单向** 设计（ViD‑GPT）与 **kv‑cache** 为 **长视频** 提供了可扩展的技术思路。  
> - **模型压缩**（量化）已从 **UNet** 向 **纯Transformer** 迁移，为边缘部署打开新路。

---

#### 3️⃣ 长尾医学影像与分类  

| 编号 | 题目 | 方法亮点 | 数据集 | 主要结果 |
|------|------|----------|--------|----------|
| **3** | **Saliency‑guided Patch‑based Mixup (SPMix)** | 按 **显著图** 引导 **Patch‑Mixup**，仅在 **tail‑class** 与 **head‑class** 图像间混合，保留尾类判别特征，避免 head 类特征干扰。 | ISIC2018（皮肤癌） | 在长尾分布下显著超越 **Class‑Reweight / Re‑sampling**，F1 提升 3‑5%。 |
| **28** | **Boosting Medical Image Classification with Segmentation Foundation Model** | 使用 **SAM** 生成 **语义遮罩** 进行 **数据增强（SAMAug‑C）**；并行输入 **原始 + 增强** 双流网络提升分类性能。 | 三个公开医学分类数据集（未详） | 在所有数据集上提升 **2‑4%** 的准确率，证明 **SAM** 可跨任务迁移到 **分类** 场景。
