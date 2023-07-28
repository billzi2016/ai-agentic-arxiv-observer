# 2023-07-26 · cs.CV · Part 1/1

> 论文数：68 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑07‑26 cs.CV 每日研究动态报告**  
（共 68 篇论文，按照主题聚类后逐篇概括核心贡献、方法亮点、实验设置与评估结果）

---

## 1. 热点方向概览

| 热点方向 | 涉及篇数 | 研究动机 | 代表性技术 | 关键趋势 |
|----------|----------|----------|------------|-----------|
| **Vision‑Transformer（ViT）轻量化与数据高效** | 3（AViT、Sparse Double Descent、Adaptive Frequency Filters） | ViT 参数量大、对大规模标注数据依赖强 | Adapter‑style 参数冻结、$\ell_{2}$ 正则化缓解 Sparse Double Descent、在频域实现的 Adaptive Frequency Filtering (AFF) 代替自注意力 | **“在保持全局建模能力的前提下降低计算/标注成本”** 成为主流思路；同时出现 **频域卷积** 与 **轻量化 adapter** 两条平行路线。 |
| **多模态/跨模态学习** | 8（YOLOBench、AIDE、VP‑FAS、Set‑level Guidance Attack、ECO、ShaSpec、Visual Instruction Inversion、ADAPT） | 单模态模型在现实部署中经常遭遇缺模态、跨域、鲁棒性等问题 | 统一的多模态数据接口（trajdata、AIDE）；视觉 Prompt（VP‑FAS）实现缺失模态自适应；零成本对抗迁移（Set‑level Guidance Attack）；多任务 Prompt Ensemble（ECO）；共享‑特定特征分离（ShaSpec） | **“模态弹性”**（Missing‑Modality‑Robustness）与 **“跨域泛化”** 成为评价新标准；Prompt‑Learning 与 Transformer‑based attention 逐步渗透到视觉‑语言、视觉‑深度等多模态任务。 |
| **3D 生成与形状控制** | 5（Points‑to‑3D、3D Semantic Subspace Traverser、Car‑Studio、Creative Birds、Virtual Mirrors） | 3D 内容创作仍受限于形状可控性与真实感 | 稀疏点云引导（Points‑to‑3D）＋NeRF‑style 视角一致化；子空间线性遍历实现语义编辑（3D Semantic Subspace Traverser）；单视图对车体学习 Radiance Field（Car‑Studio）；单视图鸟类风格迁移（Creative Birds）；利用“虚拟镜面”突破 NLOS 第三跳限制 | **从“隐式体积”向“可编辑子空间”转变**；同时 **稀疏几何先验 + Diffusion** 成为提升真实感的关键手段。 |
| **协同感知与轨迹预测** | 4（trajdata、SCOPE、ADAPT、Human‑centric HuCenLife） | 自动驾驶与机器人需要多车/多体协同、长时序预测 | 统一的轨迹数据接口（trajdata）+ 多尺度时空特征融合（SCOPE）+ 动态权重自适应头（ADAPT）+ 大规模 3D 人体场景数据（HuCenLife） | **统一数据+端到端时空特征交互** 是提升协同感知的首要路径；**轻量化自适应头** 与 **多模态融合** 成为提升实用性的突破口。 |
| **小数据/低资源医学/工业视觉** | 7（AViT、EasyNet、DFR‑Net、Centroid‑aware, Dental‑DDPM‑pretrain、ProtoASNet、RPG‑Palm） | 医疗/工业标注成本极高，需在少量数据上取得高鲁棒性 | Adapter+CNN Prompt（AViT）实现小数据皮肤病分割；无预训练 & 无记忆库的 EasyNet 直接在 Real‑Time 端部署；利用全局/局部密度差异的 DFR‑Net 改进去雾；质心感知的特征再校准（Centroid‑aware）提升癌症分级稳健性；DDPM‑预训练统一 UNet 在牙科影像分割上实现标签效率提升；基于原型的可解释原型网络（ProtoASNet）在主动脉瓣狭窄诊断中提供不确定性估计；伪数据生成模型（RPG‑Palm）在手掌识别上实现数据“完全免标”。 | **“不依赖大规模预训练”** 与 **“利用密度/几何先验”** 成为小数据时代的关键手段；同时 **可解释原型** 与 **不确定性估计** 为临床部署提供可信度。 |
| **鲁棒性、对抗与安全** | 4（Set‑level Guidance Attack、Defending Adversarial Patches、VP‑FAS、Visual‑Instruction‑Inversion） | 多模态模型在对抗情境下表现脆弱 | 通过跨模态对齐与增强的 set‑level 指导提升 VLP 模型的迁移攻击成功率；利用局部‑全局视觉特征共同定位对抗贴片并进行修复（inpainting）；视觉 Prompt (VP‑FAS) 通过少量可学习参数适配缺失模态并提升防伪鲁棒性；视觉指令反演将单张前后映射对图像编辑进行“一键”逆向学习 | **跨模态一致性** 成为提升对抗迁移与防御的核心；**少量可学习的 Prompt/Adapter** 已被证明在安全任务中同样高效。 |
| **评测基准与理论分析** | 5（YOLOBench、Video Quality Minimalist Models、Sparse Double Descent、Causal Reasoning Review、Co‑12 Recipe） | 学术进展需要统一、可重复的评测平台和理论洞察 | 550+ YOLO 变种 + 4 硬件平台构建的实测基准；最小化 BVQA 模型揭示数据集“易学”问题；对 ViT 的稀疏双重下降进行正则化分析；系统性综述因果推理在视觉/视觉‑语言任务中的应用；针对解释型部件模型的 Co‑12 评估矩阵 | **基准统一化** 与 **理论可解释性** 正在从“经验驱动”向“可量化评估”转型。 |

---

## 2. 代表性工作细分

> **每篇均保留专有名词，避免任何未出现的推断，力求把核心贡献、方法特点、实验场景完整呈现。**

### 2.1 Vision‑Transformer 轻量化与高效适配

| 论文 | 核心贡献 | 方法细节 | 实验与结果 |
|------|----------|----------|-------------|
| **AViT: Adapting Vision Transformers for Small Skin Lesion Segmentation** | 在皮肤病灶分割上，用 **Adapter** 模块实现仅微调少量参数，结合 **CNN Prompt Generator** 捕获细粒度特征；显著降低对大规模标注的依赖。 | 在每个 Transformer 层加入轻量 Adapter，不更新预训练权重；浅层 CNN 生成 Prompt embedding 作为额外输入，引入 CNN 的归纳偏置。 | 在 4 个公开皮肤病灶数据集上，与 SOTA 方法竞争甚至超越；可训练参数远低于全微调基线。 |
| **Sparse Double Descent in Vision Transformers: real or phantom threat?** | 系统探究 ViT 是否出现 **稀疏双重下降**（模型极度过参数化导致的异常泛化曲线），并给出 **$\ell_2$ 正则化** 能有效抑制该现象的结论。 | 通过对 ViT 参数稀疏化后在不同正则化强度下进行大量实验，比较泛化误差随稀疏率的变化。 | 发现最优 $\lambda$（正则化系数）能够消除双重下降，但会牺牲模型压缩潜力；对实际部署提供了正则化选取指南。 |
| **Adaptive Frequency Filters As Efficient Global Token Mixers** | 将 **Fourier 频域变换** 引入 ViT，提出 **Adaptive Frequency Filtering (AFF)** 作为全局 token‑mixer，替代自注意力，实现 **线性计算** 与 **大感受野** 的等效效果。 | 将特征先做 FFT → 频域乘以 **语义自适应过滤器**（元素级乘积） → 逆 FFT。该过程对应在空间域的 **动态大卷积**。以 AFF 为核心搭建 **AFFNet**，轻量化网络结构。 | 在视觉识别和密集预测任务中，AFFNet 在 FLOPs 与精度上均优于当前轻量化网络（如 MobileNet 系列），验证了频域过滤的实用性。 |

*趋势解读*：ViT 从 **全参数微调** 向 **Adapter / Prompt** 方向迁移；从 **自注意力** 向 **频域卷积** 取代；同时 **正则化** 成为防止稀疏双重下降的必要手段。

---

### 2.2 多模态、跨模态与缺失模态鲁棒性

| 论文 | 任务 | 创新点 | 实验体现 |
|------|------|--------|----------|
| **YOLOBench: Benchmarking Efficient Object Detectors on Embedded Systems** | YOLO 系列单阶段目标检测在 **嵌入式硬件** 上的 **精度‑延迟** 权衡基准 | 收集 550+ YOLO‑family 模型，在 x86、ARM、Nvidia GPU、NPU 四平台统一训练/评测；引入 **Pareto‑optimal** 分析；评估 **Zero‑Cost** 估计器在 NAS 场景的有效性。 | 证明加入现代 detection heads 可在旧模型（YOLOv3/v4）上获得更好 Trade‑off；使用零成本 proxy 在 Raspberry Pi 4 CPU 上找到可与 YOLOv8 相匹配的模型。 |
| **AIDE: A Vision‑Driven Multi‑View, Multi‑Modal, Multi‑Tasking Dataset for Assistive Driving Perception** | 驾驶员监控（内部/外部视角）+ 四大任务（姿态、手势、视线、行为） | **多视角 + 多模态**（RGB、深度、光流等）数据集；提供 **两套融合策略**（early‑fusion / late‑fusion）并设立 **基准**。 | 在 3 大基线框架上对 4 项任务进行评测，显示多模态融合显著提升驾驶行为识别精度。 |
| **Visual Prompt Flexible‑Modal Face Anti‑Spoofing (VP‑FAS)** | 跨模态人脸活体检测在 **缺失模态** 场景下的鲁棒性 | 将 **视觉 Prompt**（Vanilla Prompt + Residual Contextual Prompt）插入 **冻结的多模态 Transformer**，只学习 <4% 参数；引入 **Missing‑Modality Regularization** 强化不同模态缺失时的特征一致性。 | 在两大公开 FAS 数据集上，VP‑FAS 在各种缺模态组合下均优于全模型微调基线，且训练成本大幅下降。 |
| **Set‑level Guidance Attack (SGA)** | 提升 **Vision‑Language Pre‑training (VLP)** 模型的 **对抗迁移** 能力 | 通过 **跨模态对齐引导** 与 **多模态交叉数据增强**，把 VLP 中的 **many‑to‑many** 对齐关系显式利用；针对 Image‑Text Retrieval 任务生成跨模型可迁移的对抗样本。 | 在 ALBEF → TCL 迁移场景中，攻击成功率提升 9.8%~30.2%（相较于最强白盒基线），展示了跨模态攻击的潜在威胁。 |
| **ECO: Ensembling Context Optimization for Vision‑Language Models** | CLIP‑style **few‑shot 分类** 中 **Prompt Ensemble** 的效果提升 | 学习 **多个短文本上下文**（Prompt Ensemble），并在推理时对每张图像使用 **所有 Prompt 的加权平均**，不增加推理时延。 | 在 11 个公开 benchmark 上均显著超过单 Prompt 基线，验证 “多样化 Prompt” 兼具 **效果提升** 与 **推理高效**。 |
| **ShaSpec: Shared‑Specific Feature Modelling for Missing Modality** | 通用 **多模态**（classification & segmentation）缺失模态处理框架 | 通过 **Auxiliary Distribution Alignment** 与 **Domain Classification** 任务学习 **共享特征** 与 **特定特征**；引入 **Residual Feature Fusion**；可直接迁移至不同下游任务。 | 在医学分割（BraTS2018）上提升 3%~5% 以上，在 ImageNet 分类任务也取得显著优势，展现了 **任务无关性** 与 **缺模态弹性**。 |

*趋势解读*：**Prompt / Adapter** 机制在多模态模型中被广泛用于 **参数高效化** 与 **缺模态自适应**；**跨模态对齐** 已成为提升 **对抗迁移** 与 **鲁棒性** 的核心手段；同时 **统一数据接口**（如 trajdata、AIDE）为跨任务、跨模态实验提供了统一评估基线。

---

### 2.3 3D 生成、形状可控与编辑

| 论文 | 目标 | 关键技术 | 评价 |
|------|------|----------|------|
| **Points‑to‑3D: Bridging the Gap between Sparse Points and Shape‑Controllable Text‑to‑3D Generation** | 解决 **score‑distillation** 产生视角不一致、形状随意的问题 | 1) 采用 **Point‑E** 生成的稀疏点云作为几何先验；2) **Point Cloud Guidance Loss** 强制 NeRF 几何向稀疏点对齐；3) 用 **ControlNet**（2D diffusion）在 **深度图 + 文本** 条件下提升视角一致性。 | 在公开数据集上显著提升视角一致性与形状可控度，可视化对比显示更自然 3D 结构。 |
| **3D Semantic Subspace Traverser** | 让 **3D 生成模型** 能在 **语义属性** 上进行编辑 | 使用 **隐式函数** 作为 3D 表示；构建 **latent‑space GAN + 线性子空间**，每个子空间对应特定语义维度；通过系数遍历实现属性编辑。 | 生成的 3D 形体保持结构合理，同时可在局部语义（如椅子扶手长度）上进行平滑编辑。 |
| **Car‑Studio: Learning Car Radiance Fields from Single‑View and Endless In‑the‑wild Images** | 从单视角、海量网络图片学习 **汽车 Radiance Field**，用于自动驾驶模拟
