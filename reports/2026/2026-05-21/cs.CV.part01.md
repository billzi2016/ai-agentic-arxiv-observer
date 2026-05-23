# 2026-05-21 · cs.CV · Part 1/1

> 论文数：140 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑05‑21 cs.CV 当日研究动态报告  

> 本报告依据当日 **140 篇** 计算机视觉（cs.CV）论文的标题与摘要，严格摘录原文信息，未作任何凭空推断。为帮助非专业读者理解，每篇工作均给出 **核心贡献、技术要点、实验任务/数据集以及主要实验结论**。报告按主题划分，先概述热点方向，再在同一方向内部进行**共性总结 → 代表性工作 → 差异与亮点**的层次化呈现。  

---

## Ⅰ. 医学影像与多模态医学基础模型  

### 1.1 关键共性  
- **多模态医‑视觉** 正在从“单一模态自监督”向 **“模块化、显式协同”** 迁移。  
- **大规模、多源数据集**（上万张、上百种模态）成为基础模型预训练和公平评估的核心。  
- **临床可解释性**（报告质量、解剖约束）是评价模型实用性的首要指标。  

### 1.2 代表性工作  

| 编号 | 题目 | 核心贡献 & 方法 | 任务/数据集 | 主要实验结论 |
|------|------|----------------|------------|-------------|
| **[1]** | **Seizure‑Semiology‑Suite (S3)** | ① 发布 438 条标注 35k+ 细粒度癫痫发作视频；② 构建 7‑层层级基准（视觉感知 → 时间序列 → 报告生成 → 诊断）；③ 提出 **Report Quality Index for Seizure Semiology (Seizure‑RQI)** 用于评估报告的临床可信度。 | 癫痫发作半语言学理解；评估 11 种开源 MLLM。 | MLLM 在**侧向推理、时间定位、症状序列**上普遍弱；专用微调提升显著，双阶段神经‑符号框架在癫痫/非癫痫分类上达到 **F1=0.96**。 |
| **[3]** | **Learning Emergent Modular Representations in Multi‑modality Medical Vision Foundation Models** | 提出 **Director‑Experts (DEX)**：每层堆叠若干专家（专家池）+“导演”通过 **组指数移动平均** 聚合跨专家知识，实现 **专精‑协同** 的模块化表征。 | 新建 **Medical Vision Universe**（4M 图像，10 种模态）+ 26 项下游任务。 | DEX 在全部下游任务上均优于单一自监督基线，显著改善 **优化行为与迁移性能**。 |
| **[6]** | **Universal CT Representations from Anatomy to Disease Phenotype through Agglomerative Pretraining** | **FlexiCT**：三阶段聚合预训练：① 2D 轴向；② 3D 解剖；③ 报告‑驱动的语义对齐。 | 266 k  CT 体积（56 个公开数据集）+ 5 类下游任务（分割、分类、配准、V‑L、检索）。 | 在所有任务上 **匹配或超越** 专用模型；CT 表征能够沿肿瘤分期形成连续梯度。 |
| **[21]** | **Virtual 3D H&E Staining from Phase‑contrast Back‑illumination Interference Tomography** | 建立首个 **HistoBIT3D**（BIT↔荧光核标注）配对数据集；提出 **双向多尺度内容一致 + 跨域风格复用** 的虚拟染色框架。 | BIT 体积 → 虚拟 H&E；评测 3D 细胞分割 (Cellpose) 零样本表现。 | 在真实感指标和 3D 细胞分割上均取得 **SOTA**，实现 **98%+ Dice** 的结构保真。 |
| **[22]** | **ConvNeXt‑FD: A Fractal‑Based Deep Model for Robust Biomedical Image Segmentation** | 将 **ConvNeXt** 作为骨干；引入 **分形维度** 边界正则化损失，提升对细节边缘的敏感度。 | 6 大生物医学分割数据集（乳腺、甲状腺、荧光细胞、视网膜、皮肤、核） | 在多数指标（Dice、Jaccard、Sensitivity 等）上 **跑赢** 当前 SOTA，尤其在小目标与噪声环境下表现稳健。 |
| **[30]** | **AgroVG: A Large‑Scale Multi‑Source Benchmark for Agricultural Visual Grounding** | 首个 **Generalized Set Prediction** 形式的农业定位基准，覆盖 6 大作物/病虫类别、10 个来源数据。提供 **Bounding‑Box** 与 **Instance‑Mask** 两种任务。 | 10 071 对图像‑查询；评测 26 种闭源/开源 VLM。 | 多目标 Set‑F1 最高仅 **0.35**，Mask IoU@0.75 **<0.17**，显示农业视觉定位仍极度挑战。 |
| **[34]** | **Broken Memories: Detecting and Mitigating Memorization in Diffusion Models with Degraded Generations** | 通过 **数值稳定性** 区域（latent update norm）检测记忆；**一步步抑制** 记忆不改变提示或指导。 | Stable Diffusion 1.4 生成；AUC>0.999 | 记忆率降至 **0%**，对图像质量无显著影响（额外 0.01 s/图）。 |
| **[40]** | **JMed48k: A Multi‑Profession Japanese Medical Licensing Benchmark for Vision‑Language Model Evaluation** | 48 862 题（20 142 张图），覆盖 11 种医师执业考试；提供 **画像‑去除审计** 评估模型对视觉证据的依赖程度。 | 21 种模型（专有、开源、医‑专用） | 医‑专用模型对图像使用度低，许多答案在去除图像后仍保持；专业间显著差异（+5.7 → +39.8 分）。 |
| **[33]** | **Physiology and Anatomy Aware Inverse Inference of Myocardial Infarction for Cardiac Digital Twin** | ① 解剖感知的**不规则瘢痕合成**；② 虚拟全体生成 QRS‑T 波形；③ **PAA‑Net** 同时编码 3D 心肌几何 + 多导 ECG。 | LGE‑MRI 与 ECG 联合推断；在自建虚拟数据集上评测。 | Scar Dice **0.7391**，Border‑zone Dice **0.5503**，显著提升可解释性。 |
| **[69]** | **Robustness of breast lesion segmentation under MRI undersampling improves with k‑space‑aware deep learning** | 将 **k‑space→图像** 双层 U‑Net 与直接 k‑space模型进行对比；评估 **加速与噪声** 场景。 | DCE‑MRI（全采样、不同加速、k‑space噪声） | 在中高加速、噪声下 **保留明显更高的 Dice**，验证 **k‑space感知** 的稳健性。 |
| **[74]** | **VEELA: A Clinically‑Constrained Benchmark for Liver Vessel Segmentation in Computed Tomography Angiography** | 基于 CHAOS 40 例 CTA，采用 **严格可视性驱动标注**，提供 **clDice、IoU、NSD、几何指标** 四类评测。 | 肝、门静脉血管的细粒度分割 | 多指标显示 **不同模型在血管拓扑完整性上的差异**，强调需要多视角评估。 |
| **[80]** | **The Neglected Baseline in Model Interpretation** | 重新定义 **baseline** 在梯度、Integrated Gradients、Taylor 展开中的作用；提出改进版 IG 与 **归因误差** 评价方法。 | 各类视觉分类模型 | 通过显式 baseline 改进解释质量，验证 **层级归因一致性** 可提升模型透明度。 |

### 1.3 新颖趋势  

1. **模块化医‑视觉基础模型**（DEX、FlexiCT）正通过“专家‑导演”或分阶段预训练，克服 **Non‑IID** 的模态冲突，呈现出 **可解释的层次结构**。  
2. **跨模态临床报告对齐**（Seizure‑RQI、FlexiCT‑Report、PAA‑Net）体现了 **结构化文本生成** 与 **视觉感知** 的深度耦合，为 **安全关键医学 AI** 打下基准。  
3. **大规模、多源标注数据集**（Medical Vision Universe、JMed48k、AgroVG）已经从 “单一任务” 向 **统一评测平台** 迁移，推动模型在 **跨专业、跨模态** 的泛化研究。  

---

## Ⅱ. 视频理解、时序推理与多模态大型语言模型（MLLM / VLM / VLA）  

### 2.1 共同挑战  
- **时间定位**（何时发生）仍是 MLLM 的薄弱环节。  
- **跨模态噪声与偏差**（视觉‑语言、视觉‑动作）在安全关键场景（驾驶、手术）中会导致错误决策。  
- **后训练与对齐**（DPO、RL）在 **离散/连续** 两大 VLA 结构上的适配尚未系统化。  

### 2.2 代表性工作  

| 编号 | 题目 | 关键技术 | 任务/数据集 | 亮点 |
|------|------|----------|------------|------|
| **[2]** | **CrossVLA: Cross‑Paradigm Post‑Training and Inference Optimization for Vision‑Language‑Action Models** | ① **流匹配对数概率估计器** 让 DPO 可用于连续‑动作模型；② **DoRA** 相比 LoRA 在 **LIBERO 4‑suite** 提升 **+10.4 pp**；③ **Den‑oise Loop** 占 78.6 % 推理时延，**VLA‑Cache** 加速上限 21 % 且会牺牲成功率。 | VLA（OpenVLA、π‑0.5） | 首次系统化 **跨范式 DPO**，证实 DoRA 在 VLA 上显著提升。 |
| **[4]** | **Two‑Stage Multimodal Framework for Emotion Mimicry Intensity Prediction** | 分阶段独立训练 **文本‑音频‑视觉‑运动** 编码器 → 轻量回归器；使用 **模态 dropout** 与受控编码器适配。 | Hume‑ABAW10 EMI 挑战（6 维连续情感强度） | 在验证集 **Pearson=0.4722**，测试集 **0.57**，排名 **第3**，提供实用的可复现基线。 |
| **[5]** | **Thermo‑VL: Extending Vision‑Language Models to Thermal Infrared Perception** | 在冻结 **Molmo‑7B** 上加入 **热红外编码器** + **双注意力融合**（语言‑RGB‑热）+ **门控残差** 注入；构建 **RGB‑thermal 指令微调数据集** 与 **Thermo‑VL‑Bench**。 | 低光/跨光谱 VQA | 热红外显著提升 **thermal‑only** 与 **RGB+thermal** 推理准确率，验证 **提示‑条件多光谱融合** 的价值。 |
| **[7]** | **Guided Trajectory Optimization with Sparse Scaling for Test‑Time Diffusion** | **Reward‑guided 噪声优化** + **稀疏 Test‑Time Scaling**（基于 PCA 曲率分析） | 生成图像（GenEval、ImageReward） | 在 **GenEval** 上提升 **15.6 %**，ImageReward **+60.4 %**，设立新 SOTA。 |
| **[11]** | **Visual‑Advantage On‑Policy Distillation for Vision‑Language Models** | 引入 **Visual Advantage (VA)**：在教师给出有/无精细视觉信息时的 token‑level log‑prob 差异；基于 VA 进行 **双层 KL 重加权**。 | 数学推理（Geometry3K、ViRL39K）+ 8 项综合基准 | VA‑OPD 在所有基准均优于标准 O‑PD，且 **随教师
