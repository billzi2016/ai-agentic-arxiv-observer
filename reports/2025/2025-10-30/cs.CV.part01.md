# 2025-10-30 · cs.CV · Part 1/1

> 论文数：79 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑10‑30 计算机视觉（cs.CV）每日研究动态报告**  
（共 79 篇论文，按研究主题梳理，兼顾交叉方向，力求覆盖每篇工作的核心创新、方法要点、实验场景与评测结果，并对整体趋势作出解读。全文使用中文，专有名词、模型、数据集、方法名称均保留原文英文。）

---

## Ⅰ. 热点方向概览

| 方向 | 关键问题 | 代表性突破 | 主要技术/方法 |
|------|----------|------------|----------------|
| **医学影像分割 & 多模态检索** | 标注稀缺、跨模态检索、结构化组织 | FlexICL、SA²Net、OracleAgent、PF‑DAformer、MoME、SYNAPSE‑Net、PF‑DAformer等 | 视觉 in‑context learning、Transformer‑decoder、跨模态大语言模型、证据理论融合、域适应Transformer |
| **视频/跨视角理解 & 时序一致性** | 多视角视频推理、跨视角一致性、长视频生成、时序推理 | EgoExo‑Con、View‑GRPO、LoCoT2V‑Bench、MM‑RAG (CRAG‑MM)、MM‑RAG benchmark, 以及对时间箭头的 AoT‑PsyPhyBENCH 评估 | 强化学习、跨视角一致性约束、长视频文本‑视频对齐、多轮对话检索 |
| **Diffusion‑Based 生成与控制** | 动态负 Prompt、内容安全、细粒度控制、概念滑块 | Dynamic VLM‑Guided Negative Prompting、GLYPH‑SR、FreeSliders、LeMiCa、SteerVLM、MoTDiff、HCLFuse、MovAI、GLYPH‑SR、A‑TPT、A‑TPT | VLM‑驱动负 Prompt、文本‑视觉引导、概念滑块、分层 diffusion、层次控制、离散扩散适配 (DiDA) |
| **多模态大模型安全与鲁棒性** | 文本‑图像对齐不足、对抗攻击、校准、偏差发现 | PReMA、Representation‑Level Counterfactual Calibration、ConceptScope、A‑TPT、SteerVLM、Counteracting Matthew Effect、Zero‑Shot Reasoners评估（MME‑CoF） | 对抗图像生成、因果干预、稀疏自编码器发现概念、角度多样性校准、激活调节 |
| **3D 场景表示与渲染** | 3D‑Gaussian Splatting、姿态估计、动态场景、密集体素 | JOGS、DC4GS、FullPart、PartVerse‑XL、HEIR、The Impact of 3D Gaussian Splatting、JOGS、See4D | 联合姿态‑Gaussian 优化、方向一致性自适应密度、显式体素+隐式扩散、图‑层次运动、无姿态 4D 生成 |
| **自动驾驶 & 机器人规划** | 长尾场景、约束安全轨迹、端到端行为学习 | WOD‑E2E、CATG、Beyond Imitation (CATG)、Scale‑Adaptive Curriculum Learning for Lung Nodule (间接关联) | 长尾数据集、Rater Feedback Score、约束 Flow‑Matching、可调 Aggressiveness、数据高效 curriculum |
| **视觉‑语言模型校准、解释与测评** | 零样本/跨域可靠性、测量任务、知识驱动解释 | AoT‑PsyPhyBENCH、MeasureBench、ChartAB、MME‑CoF、Representation‑Level Counterfactual Calibration、SteerVLM、A‑TPT、ThinkMorph、ThinkMorph、Knowledge‑Guided Textual Reasoning (TbVAD) | 时间方向判断、数值读取、图表对齐、因果校准、激活调节、多轮对话、LLM 解释生成 |
| **数据集/基准建设** | 长视频、跨视角、图表、模块化评估 | CRAG‑MM、LoCoT2V‑Bench、WOD‑E2E、AEOS‑Bench、ChartAB、Measurement Bench (MeasureBench)、ChartAB、CRAG‑MM、MIDP‑... | 多模态多轮 QA、长视频分层评估、卫星任务、图表标注、合成+真实混合 |
| **新型传感器与高效推理** | 事件相机、SLAM、低算力视觉 | Spiking Patches、Exploring Object‑Aware Attention for RGB‑D SLAM、Attention‑guided frame association、FreeSliders、BasicAVSR、Dynamic Context‑Aware Scene Reasoning | 事件代币化、梯度注意力融合、跨模态 Aug、频谱先验、视觉‑语言对齐 |
| **跨模态大模型应用** | 文本‑图像检索、医学解读、OCR 升级、智能问答 | OracleAgent、MV‑MLM、MoME、MoME、MoME、MoME、MoME、MoME、MoME、MoME、MoME | 多模态知识库、跨视图自回归、混合专家、证据融合 |

> **总体趋势**：  
> 1. **少标注学习**（如 FlexICL、A‑TPT、Scale‑Adaptive Curriculum）在医学/自动驾驶等高成本标注场景得到广泛关注。  
> 2. **跨视角/跨模态一致性** 通过强化学习、对齐模型与新基准（EgoExo‑Con、CRAG‑MM）快速推进。  
> 3. **Diffusion 模型的安全、可控与细粒度调控** 成为热点，出现了动态负 Prompt、概念滑块、激活 steering 等多种手段。  
> 4. **3D Gaussian Splatting** 已从初代“渲染加速”阶段进入 **高效密度控制、动态场景、姿态联合优化** 的成熟期。  
> 5. **Zero‑Shot/Small‑Data 评估**（AoT‑PsyPhyBENCH、MeasureBench、ConceptScope）让模型鲁棒性、偏差更透明。  
> 6. **大规模、多模态基准**（AEOS‑Bench、CRAG‑MM、ChartAB）为未来算法提供统一、可比的实验平台。

---

## Ⅱ. 细分方向与代表性工作详解

### 1. 医学影像分割 & 多模态检索

| # | 论文 | 核心贡献 | 方法亮点 | 使用数据集/实验 | 关键指标 |
|---|------|----------|----------|-----------------|----------|
| 1 | **FlexICL** | 首个“视觉 in‑context learning”用于超声骨骼分割，只用 5% 标注帧即可达到可用水平。 | - 设计多种图像拼接策略；<br>- 引入多尺度增强；<br>- 与 Painter、MAE‑VQGAN、U‑Net、TransUNet 对比提升 1‑27% Dice。 | 四个腕部/肘部超声数据集（共 1,252 次扫掠），1,252 US sweeps。 | Dice ↑至 1‑27% ；显著降低标注成本。 |
| 21 | **SA²Net** | 针对超声体积投影（VPI）中的脊柱分割，提出跨结构亲和变换 + 多尺度自适应特征。 | - 结构‑亲和变换将语义特征映射至类‑亲和矩阵；<br>- Transformer decoder 进行结构推理；<br>- 采用特征混合损失。 | 四个臂部/肘部 US 数据外，胸椎、腰椎 US VPI。 | 超越 SOTA，显著提升 Dice 与鲁棒性。 |
| 36 | **PF‑DAformer** | 通过对抗对齐（GRL） + MMD 统计对齐，实现 QCT 跨中心近端股骨分割。 | - 3D TransUNet backbone；<br>- 双重域适应（对抗 + 最大均值差距）。 | 1,024 张 Tulane 数据 + 384 张 Rochester 数据。 | 在跨中心实验中显著提升分割一致性（具体指标未给出）。 |
| 66 | **MoME** | 将 Mixture‑of‑Experts 思路引入视觉‑语言医学分割，动态选取专家并融合文本嵌入。 | - 10 项 CT 数据集（共 3,410 体积）<br>- 基于证据理论的特征融合 | 多数据集医学分割基准 | 在多个数据集上取得竞争性精度，验证多模态专家有效性。 |
| 5 | **OracleAgent** | 首个面向甲骨文（Oracle Bone Script）研究的多模态推理代理系统。 | - 构建 1.4M 文字擦痕图 + 80K 解释文本的专属知识库；<br>- 集成多种 OBS 分析工具；<br>- 通过 LLM 编排工作流。 | 甲骨文文字检索、解释、文献检索任务。 | 在多模态推理与生成上超过 GPT‑4o，显著降低专家查询时间。 |
| 11 | **MV‑MLM** | 利用 CLIP‑style VLM 在多视角乳腺摄影上进行癌症分类与风险预测。 | - 跨视图自监督，配合合成放射学报告；<br>- Joint visual‑text learning，无需真实报告。 | 私有 & 公开乳腺数据集 | 在恶性分类、亚型分类、风险预测三任务均取得 SOTA，且数据利用率更高。 |
| 15 | **ConceptScope** | 自动发现并量化视觉数据集偏差，基于稀疏自编码器从视觉基础模型特征中抽取可解释概念。 | - 将概念划分为 target / context / bias；<br>- 支持空间可视化与子组分析。 | 多个公开数据集（Waterbirds、ImageNet 等） | 能检测已知偏差（如背景偏差）并发现未标注偏差。 |
| 68 | **VitalLens 2.0** | 基于 1,413 人规模数据集，提升远程光学容积血氧（rPPG）对 HR、RR、HRV 的估计精度。 | - 大规模多样训练集；<br>- 新的网络结构提升时序特征捕获。 | 四个公开 + 私有面部视频数据 | HR MAE 1.57 bpm，RR MAE 1.08 bpm，HRV‑SDNN MAE 10.18 ms，领先 SOTA。 |
| 54 | **The Impact of 3D Gaussian Splatting** | 综述 3DGS 近两年发展，聚焦训练/渲染效率、4D 动态扩展、移动/VR 部署等方向。 | - 提供资源‑效率、全局‑局部平衡的技术指引。 | N/A | 为后续工作提供路线图。 |

> **趋势解读**  
> - **少标注 / 少样本学习**（FlexICL、A‑TPT、Scale‑Adaptive Curriculum）在医学、自动驾驶等高标注成本领域快速成熟。  
> - **多模态知识库 + 大语言模型** 正在从检索（OracleAgent）转向端到端推理（MoME、MV‑MLM），显示“语言引导视觉”已渗透医学场景。  
> - **领域偏差分析**（ConceptScope）与 **跨域对齐**（PF‑DAformer）并行，表明未来模型需要在训练前后双向检查偏差与迁移性能。

---

### 2. 视频理解、跨视角一致性与长视频生成  

| # | 论文 | 核心贡献 | 方法亮点 | 数据集/评测 | 结果 |
|---|------|----------|----------|------------|------|
| 4 | **EgoExo‑Con** | 首个同步 **egocentric ↔ exocentric** 视频对齐基准，聚焦 Temporal Verification 与 Grounding。 | - 采用自然语言 query；<br>- 发现现有 Video‑LLM 视频时间一致性差；<br>- 提出 View‑GRPO（RL 框架）强化跨视角一致性。 | 同步摄像头对齐视频对，带人类校对 query。 | View‑GRPO 在跨视角一致性上优于 Naive SFT/GRPO。 |
| 29 | **LoCoT2V‑Bench** | 长视频生成（LVG）基准，提供多场景分层 Prompt 与多维评价（感知、对齐、时序、动态、HERD）。 | - 长片段、层级元数据；<br>- 评估框架 LoCoT2V‑Eval。 | 17 种 LVG 模型 | 发现模型在细粒度对齐、角色一致性仍薄弱。 |
| 13 | **CRAG‑MM** | 面向可穿戴设备的 **Multi‑modal Multi‑turn RAG** 基准，6.5K 图‑问‑答三元组 + 2K 对话。 | - 单源/多源/多轮任务；<br>- 支持图‑KG、网页检索 API。 | 13 领域，6.2K 眼镜视角图像 | 直接 RAG 仅 32%/43% 真话率，赛道竞争激烈。 |
| 19 | **AoT‑PsyPhyBENCH** | 通过物理心理学验证测评 VLM 的 “时间流向” 能力。 | - 基于真实视频的正向/逆向判断；<br>- 与人类基线对照。 | 多种自然视频 | 大多数 VLM 接近随机，提醒时间/因果推理仍是盲点。 |
| 57 | **Masked Diffusion Captioning (MDC)** | 将扩散语言模型用于视觉特征学习，避免位置依赖的自回归损失。 | - 随机遮挡 token，恢复原文；<br>- 训练完后特征直接用于下游任务。 | 多模型、多数据集线性探测 | 与对比学习、autoregressive 相当或更优。 |
| 60 | **MeasureBench** | 用于 **视觉测量读取** 的新基准，涵盖真实与合成仪表图像。 | - 可控合成管线；<br>- 通过 RL‑Fine‑Tuning 提升性能。 | 多种仪表图像 | 现有 VLM 在测量读取上表现不佳（接近随机），RL‑FT 有显著提升。 |
| 71 | **LeMiCa** | 训练‑free 视频生成加速框架，通过 **Lexicographic Minimax Path** 对缓存误差上界进行全局约束。 | - 错误加权图，最小化最坏路径误差；<br>- 与 Latte、Open‑Sora 兼容。 | 多个文本‑to‑video 基准 | 2.9× 推理加速，LPIPS≈0.05，质量几乎不下降。 |
| 59 | **Are Video Models Ready as Zero‑Shot Reasoners?** | 对 Video‑LLM（Veo‑3）进行零‑shot推理能力评估（MME‑CoF 基准）。 | - 12 维度评测（空间、几何、物理等）。 | MME‑CoF | 视频模型在短时空间/动态一致性上表现好，但在长时因果、抽象逻辑上仍薄弱。 |
| 77 | **Chain of Time** | 在视觉‑语言模型推理时插入中间图像序列，实现物理模拟的“链式”推理。 | - 无需再训练，仅在推理阶段生成中间帧；<br>- 详细分析了模型对速度、加速度等隐含物理量的捕获。 | 合成 2‑D 运动、真实 3‑D 视频 | 明显提升物理推理性能，并提供可解释的中间状态。 |
| 70 | **ThinkMorph** | 通过 **Interleaved 多模态 Chain‑of‑Thought** 训练 24K 高质量
