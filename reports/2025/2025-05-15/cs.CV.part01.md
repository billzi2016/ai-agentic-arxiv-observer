# 2025-05-15 · cs.CV · Part 1/1

> 论文数：66 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑05‑15 cs.CV 研究动态报告  

**报告撰写原则**  

* 仅依据摘要内容进行阐述，禁止虚构信息。  
* 保留所有模型、数据集、方法的英文原名（如 **NeRF、3DGS、CLIP、YOLOv8** 等），不做译名。  
* 兼顾专业深度与科普可读性，对每篇论文的核心贡献、方法特点、任务场景、实验对象或应用方向做简明但完整的说明。  
* 对同一研究方向的多篇论文先概括共性，再逐篇指出差异与亮点。  
* 报告结构分为 **热点方向 → 代表性工作 → 新颖方法 → 值得关注的趋势**，层层展开，避免“一句话概括”。  

---

## Ⅰ. 本日热点方向概览  

| 序号 | 主题 | 关键技术/关键词 | 代表性应用 |
|------|------|----------------|------------|
| 1 | **三维重建 & 大规模视觉 SLAM** | Neural Radiance Fields (NeRF)、3D Gaussian Splatting (3DGS)、连续子图、特征对齐 warping | 室内外大规模场景建图、AR/VR 实时渲染 |
| 2 | **视觉‑语言模型 (VLM) 适配与评估** | CLIP、AdaptCLIP、MMRL / MMRL++、MoB、UniEval、PointArena | 零/少样本异常检测、跨模态指向、通用多任务迁移 |
| 3 | **医学图像跨域适应 & 隐私** | Source‑Free Domain Adaptation (SFDA)、MambaControl、MIPHEI‑ViT、Human‑AI alignment、Membership inference (PartCrop) | 医疗图像分割、疾病轨迹预测、隐私风险评估 |
| 4 | **智能交通 & 行人/车辆行为预测** | VRU‑CIPI、APCoTTA、Sage Deer、Trail‑Map extraction、跨模态指向 (PointArena) | 交叉路口行人意图、持续在线点云分割、自动驾驶地图更新 |
| 5 | **遥感 / 环境监测** | 非配准变化检测 (NRCD)、MFogHub、Saliency 数据集偏差、海雾检测、森林点云 SfM | 自然灾害快速响应、全球海雾预报、森林资源评估 |
| 6 | **小目标与红外检测** | CSPENet、ARFC‑WAHNet、Infrared Small Target Detection、UV‑Splatting、ARFC‑WAHNet | 军事监视、夜视/热成像目标定位 |
| 7 | **生成 / 压缩 & 多模态内容创作** | HQUIC、3D‑Fixup、Depth Anything with Any Prior、ToonifyGB、MathCoder‑VL、Image‑to‑Code (FigCodifier) | 水下图像传输、3D 角色造型、数学图形推理、个性化服装 |
| 8 | **模型结构创新 & 资源效率** | Visual Token Pruning (MoB)、Parameter‑efficient MMRL++, End‑to‑End Vision Tokenizer Tuning (ETT)、SpikeVideoFormer、ControlGS、SRMamba | 大模型部署、能耗优化、实时推理 |
| 9 | **跨领域公平、可解释与安全** | Human‑AI alignment in medical imaging、MorphGuard、PsOCR（低资源 OCR）、AI‑Generated Image Detection (CLIP‑Embeddings) | 医疗公平、身份伪造防御、低资源语言 OCR、AI‑生成图像鉴别 |

> **整体趋势**：  
> 1) **从离散点云/体素向连续高效的 Gaussian 表示迁移**（3DGS、ControlGS、GaussianFormer3D 等），推动大规模实时渲染与压缩。  
> 2) **跨模态模型向“即插即用”与“零/少样本”能力演进**（AdaptCLIP、MMRL++、UniEval、PointArena），强调不依赖大量任务特定微调。  
> 3) **隐私与公平成为医学/安全领域的核心评估点**（PartCrop、Human‑AI alignment、MorphGuard），模型部署不再仅关注精度。  
> 4) **资源受限场景（移动端、车辆、海底）引入多任务、轻量化、无配对学习策略**（Learned ISP、HQUIC、SRMamba、SpikeVideoFormer）。  

---

## Ⅱ. 代表性工作细分  

### 1️⃣ 大规模视觉 SLAM 与 3D 重建

| 论文 | 核心贡献 | 方法亮点 | 任务/数据集 |
|------|----------|----------|-------------|
| **Large‑Scale Gaussian Splatting SLAM** (LSG‑SLAM) | 首个基于 **3DGS** 的双目/立体视觉 SLAM 系统，突破室外大尺度重建**无需 RGB‑D** 的限制。 | 多模态姿态先验、**特征对齐 warping** 约束、**连续 Gaussian 子图**（解决无限场景内存），基于渲染+特征损失的回环检测与全局优化。 | EuRoc、KITTI（室内/车载） |
| **ControlGS** | 为 **3DGS** 提供统一的 **结构压缩‑质量控制轴**，实现“一键调节”在不同设备/带宽下的渲染质量。 | 将 Gaussian 数量与渲染质量映射为全局连续超参数；跨场景（小物体→大户外）均表现出更高质量/更少 Gaussian。 | 多种公开 3DGS 场景 |
| **GaussianFormer3D** | 将 **3D Gaussian** 与 **LiDAR‑Camera 融合** 用 **3D Deformable Attention** 进行语义占据预测。 | 采用 **voxel‑to‑Gaussian** 初始化、LiDAR‑引导注意力，兼顾记忆效率与多模态特征融合。 | 自动驾驶/机器人语义占据数据集（路面/非路面） |
| **ToonifyGB** | 首个将 **StyleGAN** 与 **Gaussian Blendshapes** 结合，实现 **实时 3D 角色卡通化**。 | 两阶段：① 用改进 StyleGAN 生产高质量风格视频；② 从视频学习 **高频细节友好的 Gaussian blendshapes**。 | Arcane、Pixar 两大风格数据集 |
| **MambaControl** | 把 **Mamba (长程状态空间模型)** 与 **扩散** 融合，用 **图‑引导的解剖控制** 预测阿尔茨海默病进程影像序列。 | **Fourier‑增强谱图** 捕获空间一致性；针对解剖结构保持形态完整性。 | ADNI Alzheimer 病程 MRI 数据集 |

> **共性**：均围绕 **高效连续表示 (Gaussian / Mamba)**、跨模态对齐、以及 **大规模、实时** 需求展开。  
> **差异**：LSG‑SLAM 侧重 **SLAM 与记忆回环**；ControlGS 关注 **部署可调**；GaussianFormer3D 加入 **语义占据**；ToonifyGB 解决 **可动画卡通化**；MambaControl 聚焦 **医学时间序列**。

---

### 2️⃣ 视觉‑语言模型的适配、评估与指向能力

| 论文 | 核心贡献 | 方法亮点 | 任务/数据集 |
|------|----------|----------|-------------|
| **AdaptCLIP** | 在 **Zero/Few‑Shot** 场景下实现 **通用视觉异常检测**；仅添加 **三个轻量 Adapter**（视觉、文本、Prompt‑Query）。 | 交替学习视觉/文本表征、比较学习结合 **上下文+残差特征**；零/少样本无需再次微调目标域。 | 12 项工业/医疗异常检测基准 |
| **MMRL / MMRL++** | 提出 **共享模态无关表示空间**，在 **Vision‑Language Model** 中插入 **Representation Tokens**，实现 **参数‑高效、交互感知** 的多任务适配。 | token 插入在 **高层 Encoder**，保留底层通用知识；加入 **正则化** 对齐 zero‑shot 特征；MMRL++ 通过 **梯度共享与层内交互** 大幅压缩可训练参数。 | 15+ 下游任务（分类、检索、VQA） |
| **MoB (Multi‑Objective Balanced Covering)** | 为 **视觉 Token Pruning** 提供 **闭式误差界**，并利用 **ε‑covering** 理论实现 **多目标（视觉保留‑Prompt 对齐）** 预算分配。 | **线性复杂度**、可在 **LLaVA‑1.5‑7B、Qwen2‑VL** 等大型 MLLM 中直接集成，保持 96% 性能，仅用 11% Token。 | 各类视觉‑语言任务 |
| **PointArena** | 构建 **三层评测平台 (Point‑Bench、Point‑Battle、Point‑Act)**，系统评估 **多模态模型的指向（pointing）能力**。 | 超过 4.5k 次盲评投票；在 **机器人实操** 中验证模型指向的真实效果。 | 1k 指向任务 + 实际机器人平台 |
| **UniEval** | 首个 **统一、无需额外模型/标注** 的 **多模态理解/生成评估框架**（UniBench + UniScore）。 | 81 条细粒度标签、跨模态生成、对齐人类评估；提供 **统一分数** 便于比较不同模型。 | 各类统一多模态模型（如 GPT‑4V、Gemini） |
| **Vision Language Models have difficulty recognizing virtual objects** | 系统性分析 **VLM 对虚拟对象的情景理解缺失**，用 “想象” 场景检验模型对 **隐含空间关系** 的推理。 | 揭示 VLM 在 **场景补全** 时倾向保持原始视觉信息，忽视文字中加入的虚拟实体。 | 多种近期 VLM（如 GPT‑4V、LLaVA） |

> **共性**：围绕 **适配少样本、提升跨模态交互、提供系统评测**；强调 **平衡通用知识与任务专化**。  
> **亮点对比**：AdaptCLIP 聚焦 **异常检测**，极简 Adapter；MMRL⁺ 关注 **参数效率** 与 **跨层交互**；MoB 为 **Token 剪枝** 提供理论保证；PointArena 侧重 **指向能力** 的 **benchmark**；UniEval 主打 **统一评估**；虚拟对象实验揭示 **场景理解盲点**。

---

### 3️⃣ 医学图像跨域适应、轨迹预测与公平性

| 论文 | 核心贡献 | 方法亮点 | 任务/数据集 |
|------|----------|----------|-------------|
| **DDFP** | 首个 **Source‑Free Domain Adaptation (SFDA)** 框架用于 **医学图像分割**（腹部、心脏多模态）。 | **预适应** 生成高质量增强伪标签、**数据依赖频率 Prompt** 将目标图像翻译成源域风格、**样式层微调** 降低训练成本。 | 跨模态腹部/心脏分割 |
| **MambaControl** | 结合 **Mamba** 长程建模与 **图‑控制**，在 **Alzheimer 病程预测** 中提升时间连续性与解剖一致性。 | **Fourier‑增强图谱** 捕获多尺度空间结构。 | ADNI MRI 序列 |
| **On the Interplay of Human‑AI Alignment, Fairness, and Performance Trade‑offs in Medical Imaging** | 首次系统评估 **Human‑AI 对齐** 对 **公平性** 与 **跨域泛化** 的影响。 | 人类专家指引可显著降低族群偏差，过度对齐会带来性能折衷。 | 多种医学图像任务（肺部、皮肤） |
| **MIPHEI‑ViT** | 将 **ViT 病理基础模型** 用于 **从 H&E 预测多重免疫荧光 (mIF)** 标记。 | **U‑Net‑结构 + ViT 编码器**，跨数据集（OrionCRC、HEMIT、PathoCell 等）均表现领先。 | 胃肠道癌组织 mIF 预测 |
| **PartCrop** | 针对 **自监督视觉模型** 的 **membership inference**，提出 **Part‑aware 攻击** 与 **crop‑scale 防御**。 | 通过裁剪对象部件提升查询特征区分度，兼容不同自监督范式（MAE、SimCLR）。 | ImageNet、CIFAR‑10 等 |
| **MorphGuard** | 为 **人脸识别** 引入 **Morph‑Specific Margin Loss**，实现对 **面部融合攻击** 的鲁棒提升。 | **双支路分类** 兼容 morph 标记，训练无额外推理开销。 | 公共人脸 Morph 基准 |
| **CLIP Embeddings for AI‑Generated Image Detection** | 探索 **CLIP 向量** 是否天然携带 **AI‑生成图像** 信息，使用 **轻量分类头** 实现 95% 准确率。 | 少样本微调即可达 85% 以上；分析了难点（宽幅照片、油画）对分类的影响。 | CIFAKE 基准 |

> **共性**：**跨域适应**、**结构/时间一致性** 与 **公平/安全** 成为医学 AI 的三
