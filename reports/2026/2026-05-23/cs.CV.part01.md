# 2026-05-23 · cs.CV · Part 1/1

> 论文数：61 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑05‑23 cs.CV 每日研究动态报告**  
（共 61 篇论文，全文基于摘要严格提炼，未进行任何捏造或推断。专有名词、模型、数据集均保留英文原词）

---

## 一、热点方向概览

| 序号 | 热点主题 | 代表性论文（标题） | 关键技术 / 主要贡献 |
|------|----------|-------------------|----------------------|
| 1 | **自我视角（Egocentric）视频理解与跨模态推理** | 1、15、17、22、23、19、24、25 | • 采用 **Mamba / VideoMAE** 等 State‑Space 模型进行 RGB 与手部骨架融合 <br>• 引入 **CLS‑token 融合、CLS‑mixing、CLS‑token‑mixing**、**Reliability‑Aware Temporal Fusion**、**Category‑Conditioned Routing**、**Routed Reasoning** 等多模态融合策略 <br>• 在 **H2O、EgoProx、EPIC‑KITCHENS‑100、HD‑EPIC、EgoCross、FoodMonitor** 等数据集上取得显著提升 |
| 2 | **可控/解释性生成与世界模型** | 4、5、33、36、39、45、57、41、34、35、37、38、40 | • **统一 3D 场景模型（3WM）** 把深度估计、Novel View Synthesis、交互等任务统一为同一概率图模型 <br>• **Physics‑Steering**、**Group‑Action Consistency (GAC/GAR)**、**Attention‑Focused (AFIP)**、**Vision‑Language Binding** 等方法使模型内部物理/语义推理可读、可干预 <br>• **Phase‑Aware Scattering Encoder‑Decoder**、**LC‑Flow**、**Φ‑Noise** 等在时序/频域上实现细粒度控制 |
| 3 | **稀疏或轻量化世界模型 / 端到端驾驶** | 7、49、56、57、45、46、52、53、54 | • **SparseWorld**、**AdaFuse‑Det**、**MCWC**、**Drift‑Resistant Navigation World Model** 等通过稀疏表示、跨层冗余压缩或事件相机融合显著降低计算成本 <br>• **NudgeVAD**、**VaaWIT** 通过 **FiLM residual**、**Dual‑Stream Attention** 等实现语言、视觉的高效协同 |
| 4 | **关节/刚体/可动对象的 3D 重建与姿态建模** | 2、12、29、32、41、55、59 | • **ArtSplat** 用 **Cross‑State Attention** 与 **per‑pixel joint map** 在单次前馈中完成稀疏视角下的 **3D Gaussian Splatting** 与关节参数估计 <br>• **Artiverse** 提供 5.4K 高质量关节、物理属性标注，推动 **功能建模**、**动力学交互** <br>• **Learnable Shape Prototypes**、**Effort‑Metric Attention**、**DexSIM**、**Ghost‑Removal LiDAR** 等针对遮挡、运动、光学噪声提供专用形状/动力学先验 |
| 5 | **AI‑生成内容检测与安全评估** | 3、21、24、31、42、48、51、55 | • **CoDA** 通过 **Color Distribution Probing**、**Noise‑Quantization Probe** 实现 1.48 M 参数的轻量检测，显著提升 **跨域** 鲁棒性 <br>• **Med‑R2**、**FoodMonitor**、**PedestrianQA** 等构建 **证据‑基准**（evidence‑grounded）并揭示在 **adversarial / cross‑domain** 场景下的脆弱性 <br>• **AmbiCIR**、**HoloFair** 带来 **不确定性校准** 与 **多维公平性** 评估 |
| 6 | **新数据集与基准** | 3、4、6、9、12、13、15、24、28、31、38、58、60 | • **FakeForm**（约 37 万张、62 域）为 **AI‑生成图像检测** 提供跨模型、跨域评估 <br>• **ViViD‑5K**、**SliceWorld**、**Artiverse**、**xView2‑CIR**、**PedestrianQA**、**4KLSDB** 等分别覆盖 **葡萄园果实计数、CT 报告生成、可动对象、灾害遥感检索、行人意图、4K 超分/生成** 等细分任务，极大丰富了 **实验生态** |
| 7 | **图像向量化 / 矢量化** | 10、40、41、47、59 | • **VectorArk** 引入 **Rounded Polygon** 表示与降解模型提升实景矢量化鲁棒性 <br>• **ULF‑Synth** 通过 **synthetic paired training** 实现 **超低场 MRI** 的质量提升 <br>• **DexSIM** 将 **视频扩散** 与 **手部热图** 融合，实现实时 **灵巧模拟** |
| 8 | **图神经网络、图像分类与去噪** | 8、11、34、36、56、57 | • **GRaNDe** 用 **Gaussian Rank‑based Neighborhood Degree** 改进图神经网络的邻居加权 <br>• **DPDiff‑AD** 通过 **Dual Prototype‑conditioned Diffusion** 在 **大类目异常检测** 中保持规模鲁棒性 <br>• **Physen‑Noise2Noise** 将 **偏置噪声** 与 **光学模型** 融合实现低光散焦去模糊 |

> **总体趋势**  
> 1. **跨模态融合** 已从单纯特征拼接进化为 **CLS‑token/概念激活向量 (CAV)**、**权重‑控制**、**路由推理** 等更细粒度的 *信息流设计*。  
> 2. **统一世界模型**（3WM、World‑Models‑as‑Group‑Actions）正尝试把 **深度估计、视图合成、交互操作** 等任务统一进同一图模型，强调 **zero‑shot** 任务迁移。  
> 3. **轻量化/稀疏化** 仍是实践驱动（端到端驾驶、低光检测、权重压缩），同时出现 **自监督‑物理先验**（Physen‑Noise2Noise、Φ‑Noise）作为提升鲁棒性的关键。  
> 4. **数据集与基准** 的快速扩张（FakeForm、Artiverse、4KLSDB、SliceWorld 等）为 **跨域、跨模态、跨任务** 的评估提供了统一入口。  
> 5. **可解释性与安全**（CoDA、Med‑R2、AmbiCIR、HoloFair）从 **颜色分布、因果推理、对话校准** 多维度提升生成模型与 VLM 的可信度。

---

## 二、代表性工作详细拆解

> 以下按主题分块，每篇论文均列出 **核心贡献、技术亮点、实验对象/数据集、潜在应用**。为方便阅读，采用简要的 **项目符号** 形式。

### 1️⃣ Egocentric 视频理解与跨模态推理

| # | 标题 | 核心贡献 & 方法 | 实验对象 / 数据集 | 主要指标 / 亮点 |
|---|------|----------------|-------------------|-------------------|
| 1 | **Cross‑Modal Action Recognition in Egocentric Video Using Mamba** | • 将 **RGB 视频** 与 **手部骨架序列** 融入统一 **Mamba**（基于 State‑Space Model）框架 <br>• 设计四种 **CLS‑token 混合**（Naive / Average / Weighted / Context‑based） <br>• VideoMamba + Skeleton Mamba + 融合模块 | **H2O** 数据集（首个手部骨架 + 视频混合） | Average CLS‑token 融合在 **Tiny** 配置上提升 Top‑1 >10%，在 **Small** 配置上提升 2% |
| 15 | **EgoProx** | • 构建 **认知层级**（意图→探索→利用→链式动作） 的 3D 近距离推理基准 <br>• 大规模 **agent‑based** 生成 QA 对 <br>• 对现有 MLLM 进行 **指令微调** | 自建 **EgoProx** 基准，覆盖多场景 | 微调后跨域提升显著，但仍难以有效利用空间知识 |
| 17 | **TempRet**（EPIC‑KITCHENS‑100 MIR 挑战） | • 基于 CLIP 的双编码器 + **Temporal Transformer**（仅对视频侧） <br>• 两阶段 **Top‑K + Cross‑Encoder ITM** 重排 <br>• 使用 **对称多相似度 loss** 适配软标签 | EPIC‑KITCHENS‑100 **Multi‑Instance Retrieval** | mAP 67.97%，nDCG 82.92% |
| 22 | **EgoAction**（Action Detection） | • EPIC‑finetuned **VideoMAE‑L** 特征 <br>• **Noun / Verb** 两条独立检测流 <br>• **Dynamic Weighted Fusion (DWF)** 根据置信度自适应边界融合 | EPIC‑KITCHENS‑100 Action Detection | 边界定位误差显著下降，系统整体轻量且易复制 |
| 23 | **EgoAdapt**（HD‑EPIC VQA 挑战） | • **Category‑Conditioned Routing**（不同 Prompt / 帧预算） <br>• **Calibrated Option Scoring**：使用 **letter‑token likelihood** + 生成一致性 <br>• **Test‑time Consistency Adaptation**：多选项排列融合 | HD‑EPIC（26K MCQ）七大语义子类 | 对不同子类的专门路由显著提升整体准确率 |
| 19 | **OmniEgo‑R²**（EgoCross 跨域挑战） | • **Temporal‑evidence Normalization**、**Capability Routing**、**结构化感知‑动力‑决策** 三阶段推理 <br>• **Boundary‑aware Option Verification** 与 **Defensive Answer Calibration** <br>• 基于 **Qwen3‑VL‑4B‑SFT** 的多域视频语言模型 | EgoVis 四大领域（手术、工业、极限运动、动物） | 两个赛道均取得 **66%+** 的准确率，排名第二 |
| 24 | **FoodMonitor**（可解释合规分析） | • 477 视频 + 3 307 条违规则标注，双通道（人物 / 环境） <br>• 两阶段匹配评估 **空间定位** 与 **语义理解**，提出 **C_score** 综合指标 | 商业厨房监控视频 | 最高模型 C_score 仅 0.36，定位和规则理解仍是主要瓶颈 |
| 25 | **FDDet**（Food Defect Detection） | • **BBoxMixUp**：同类缺陷区域混合增强 <br>• **CGPC**：基于 **一致性** 的伪标签校准 <br>• 半监督框架适用于 **数据稀缺** 场景 | 新建 **FDD‑48**（13 类食物、48 类缺陷） | 在少标注条件下显著超越主流检测器 |

> **技术演进**：从 **跨模态特征融合（CLS、CAV）** → **动态置信度加权** → **路由推理 + 选项校准**，逐步提升了 **时空一致性、跨域鲁棒性**，并为 **LLM/VLM** 在第一人称视频中的应用奠定基础。

### 2️⃣ 统一/稀疏 3D 场景模型 & 物理推理

| # | 标题 | 方法创新 | 数据 / 评测 | 关键结果 |
|---|------|-----------|--------------|-----------|
| 4 | **Unified 3D Scene Understanding Through Physical World Modeling** | • 将 **RGB、光流、相机位姿** 抽象为 **概率图模型**（3WM） <br>• 任务通过不同 **Prompt**（视图合成、对象操作、深度估计） 实现 zero‑shot 推理 <br>• 共享表示、跨任务 Joint‑Training | 多任务组合（Depth、NVS、Manipulation） | 在 **NVS** 与 **3D Manipulation** 上超越所有专用基线，无需微调 |
| 5 | **Causal Physics Steering in Video World Models via Concept Activation Vectors** | • 在 **Physics Emergence Zone (PEZ)** 中插入 **CAV**（线性探针权向量） <br>• **Training‑free** 通过隐藏层注入物理偏置 | **IntPhys** 基准 | 通过正/负 CAV 注入，模型对物理可行性判断可调（↑/↓） |
| 33 | **World Models as Group Actions** | • 将 **动作条件化** 表述为 **Group Action**（如 SE(2)） <br>• 通过 **Identity / Inverse / Composition** 一致性正则在潜在空间强制结构化 <br>• 提出 **GAC / GAR** 两项度量 | 现有视频世界模型（VideoMAE、DreamFusion 等） | 在不牺牲感知质量的前提下显著提升 **Group‑Action Consistency** 与 **Robustness** |
| 36 | **Correcting
