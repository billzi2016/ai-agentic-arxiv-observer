# 2024-03-20 · cs.CV · Part 1/1

> 论文数：108 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑03‑20 cs.CV 当日研究动态报告  
（共 108 篇论文，约 5 千字，信息密度高，遵循摘要原文，无任何捏造）

---

## 1. 全文概览  

本日 **cs.CV** 方向涉及 **医学影像自动化、文本/视频/3‑D 生成、多模态大模型、运动与姿态预测、模型压缩/蒸馏、视觉检索与表示学习、以及可解释/安全性研究** 等八大热点。  

- **医学影像**：从细胞/器官级别的自动分割与特征提取（*Nellie*、*SAMCT*、*HyperFusion*、*Brain‑SubGNN*、*D‑Persona* 等）到跨模态融合（影像+表格、报告）以及少标注的自监督学习。  
- **文本‑驱动 3‑D/视频生成**：开源多代理框架 *Mora*、自回归视频生成 *S2DM*、时序补偿的 *VSTAR* 与 *VSTAR*、基于扩散的 4‑D 体积生成（*Learning Coherent Matrixized Representation…*）等。  
- **大型多模态模型的自洽与解释**：自洽微调 *SC‑Tune*、基于自注意力的向量符号体系 *Self‑Attention Based Semantic Decomposition*、以及针对 Hallucination 的 Counterfactual Inception。  
- **运动/姿态预测**：从 **自监督点云运动预测**（*Self‑Supervised Class‑Agnostic Motion Prediction…*）到 **GPT‑style 自回归运动预测**（*AMP*），再到 **多条件人体运动扩散**（*LaserHuman*）。  
- **模型压缩/蒸馏**：**数据蒸馏鲁棒性基准** *DD‑RobustBench*、**层次模型融合** *FissionFusion*、**稀疏注意力路由的 CapsNet** *OrthCaps*、**可解释的 NAS** *AutoBuild* 等。  
- **视觉检索/表示**：**旋转位置嵌入 RoPE 在 ViT 中的分析**、**跨模态检索的统一 OT 框架** *UOT‑RCL*、**跨视图 Geo‑Localization** *ConGeo*。  
- **安全/可解释**：**对抗鲁棒 OOD 检测**（*ODPC*）、**大模型后门攻击**（*FMM‑Attack*、*Mask‑based Invisible Backdoor*）、**神经元解释**（*Describe‑and‑Dissect*）、**Hallucination 抑制**（*Multi‑Modal Mutual‑Information Decoding*）。

以下章节将 **按主题聚类**，先给出该主题的共性概括，再逐篇点出 **创新点、实验数据集、代码开放情况**。随后选出 **代表性工作** 作更深层次解读，最后提出 **值得关注的趋势**。

---

## 2. 主题聚类与详细解读  

### 2.1 医学影像自动化与跨模态融合  

| 论文 | 任务 | 方法亮点 | 数据/实验 | 开源 |
|------|------|----------|-----------|------|
| **Nellie** | 2D/3D 活细胞器分割、跟踪、层次特征提取 | 完全免交互的 Napari‑GUI；多尺度预处理 + 半径自适应模式匹配 + 亚体素流插值；可生成*内部运动捕获标记* | 展示三个用例：同通道多器官解混、线粒体图谱的图自动编码器、ER 网络比较 | ✅ 代码公开 |
| **SAMCT** | CT 通用分割（无人工提示） | 在 SAM 基础上并行 U‑形 CNN 编码器 + 交叉分支交互 + 任务指示 Prompt Encoder，实现“劳动免费”提示 | 大规模 1.1M CT + 5M 掩码数据；在多任务基准上超越任务特化模型 | ✅ 代码、数据公开 |
| **HyperFusion** | 脑 MRI + EHR 表格融合的预测（年龄、AD分类） | **超网络**把表格向量调制图像卷积层；在两个 MRI 任务上均显著提升 | 两个公开脑 MRI 数据集（年龄、AD） | ✅ 代码公开 |
| **Brain‑SubGNN** | 基于 T1‑MRI 构建脑网络，预测轻度认知障碍转化 | 动态子图挖掘 + 循环增强的子图层；提供子图解释性 | 多中心 T1‑MRI 数据，验证对早期 AD 预测的有效性 | ✅ 代码公开 |
| **D‑Persona** | 多标注医学分割（多专家多样性） | 两阶段：Probabilistic U‑Net 多样化 + 多注意力投射头实现个人化 | Nasopharyngeal Carcinoma 数据 + LIDC‑IDRI 肺结节 | ✅ 代码公开 |
| **TiBiX** | 双向 X‑光 ↔ 报告生成（利用时间序列） | 融入先前扫描的时序信息；提出时间基准数据集（MIMIC‑CXR） | 在报告生成任务上 SOTA；在图像生成上对标 | ✅ 代码公开 |
| **FissionFusion** | 医学图像模型 Soups（模型集合） | 层次聚合 + 循环学习率产生多模型；显著提升 HAM10000、CheXpert 6% | 多医学影像数据集 | ✅ 代码公开 |
| **AD‑PC** (未列在表中，但在 *自监督运动预测* 部分) | 基于点云的自监督运动预测 | 采用最优传输生成粗标签 + 三种空间/时间正则化损失 | Waymo、nuScenes 等 LiDAR 数据集 | ✅ 代码公开 |
| **AdaViPro** | 大模型视觉 Prompt 的“哪里加”优化 | Gumbel‑Softmax 学习区域化 mask (0/1) 决定 Prompt 是否作用 | 多任务视觉微调实验表明更好效率-精度权衡 | ✅ 代码公开 |
| **SC‑Tune** | LVLM 的自洽性提升（object‑level referential） | 循环描述‑定位系统 + 数据高效微调 | 在多个对象级 VQA/定位基准上显著提升 | ✅ 代码公开 |

**共性**：  

1. **多模态/跨模态融合**（影像+表格、影像+文本）正成为提升医学 AI 预测的通用策略。  
2. **自监督或弱标签**（如 *Nellie* 的内部运动标记、*Self‑Supervised Motion Prediction*）在标注成本极高的医学领域受到关注。  
3. **可解释与个性化**（*Brain‑SubGNN*、*D‑Persona*）通过子图或潜在空间的显式建模，为临床决策提供可视化依据。  
4. **开源与大规模标注**：几乎所有工作均提供代码、数据或模型，推动社区快速复现与迭代。

**差异化亮点**：  

- *Nellie* 侧重 **细胞器层级** 分割与 **亚体素流**，适用于活细胞显微镜；  
- *SAMCT* 通过 **任务指示 Prompt** 扩展 SAM，实现 **劳动力‑free** 的医学通用分割；  
- *HyperFusion* 引入 **超网络调制**，在 **表格 → 图像** 方向首次实现端到端融合；  
- *Brain‑SubGNN* 强调 **子图层解释性**，对 **认知障碍早筛** 具备临床价值；  
- *D‑Persona* 同时提供 **多样化** 与 **个性化** 两条分支，解决多专家分割的长久痛点。  

---

### 2.2 文本驱动的 3‑D/视频生成  

| 论文 | 目标 | 核心创新 | 数据 / 实验 | 开源 |
|------|------|----------|-------------|------|
| **Mora** | 通用开源 Text‑to‑Video（对标 Sora） | 多代理协同微调 + 数据自由合成 + 人‑in‑the‑Loop LLM 过滤 | 在 VBench 6 任务上 Video Quality 0.800 > Sora 0.797，Image‑to‑Video 动态度 1.00 | ✅ 代码 |
| **S2DM** | 视频生成的时空一致性 | **Sector‑Shaped Diffusion**：一束逆向扩散射线形成扇形区域；光流做时序条件 | 在多项视频基准上超越无显式时序模块的方法 | ✅ 代码 |
| **VSTAR** | 长时段动态视频合成（Temporal Nursing） | 视频梗概 Prompt 通过 LLM 自动生成 + **Temporal Attention Regularization** | 对比现有开源 T2V，生成更长、更动态的 30s+ 视频 | ✅ 代码 |
| **Learning Coherent Matrixized Representation…** | 4‑D 体积序列生成（形状+颜色随时间） | **矩阵化 4‑D 表示** + **空间‑时间 Diffusion**，支持自由视角渲染 | ShapeNet、3DBiCar、DeformingThings4D、Objaverse | ✅ 待公开 |
| **LaserHuman** | 语言‑驱动的场景感知人体运动 | 新数据集 **LaserHuman**（真实 3‑D 场景 + 自然语言描述）+ **多条件扩散模型** | 在现有人体运动基准上 SOTA | ✅ 代码 |
| **Portrait4D‑v2** | 单张图片 4‑D 头像合成（伪多视） | 先学习 3‑D 头部合成 → 用伪多视进行 4‑D 生成；使用 Vision Transformer + Cross‑Attention | 在多人头部视频中提升几何一致性、运动控制 | ✅ 代码 |
| **ZigMa** | 高分辨率视频/图像扩散（Mamba + DiT） | **Zigzag Mamba** 解决 Mamba 空间连续性；结合 Stochastic Interpolant 规模化 1024×1024 | 在 FacesHQ、UCF101、MS‑COCO 上展示速度/内存优势 | ✅ 代码 |
| **Ground‑A‑Score** | 多属性图像编辑的 Score‑Distillation | 引入 **grounding** 在 Score‑Distillation 中，提供位置约束 + 对比损失 | 多属性编辑任务上比原始 SD 更好保留原图属性 | ✅ 代码 |
| **EMCID** | 大规模概念编辑（1k+） | 双层自蒸馏 + 闭式层编辑；提供 **ICEB** 基准 | 超过 1k 类概念编辑，显著提升一致性 | ✅ 代码 |
| **ACDI**（未列但在 *tiny*） | 2‑Stage 层次 3‑D 生成 | 使用 **triplane** 自动编码器 + **3‑D‑aware cross‑attention** | 在单图 3‑D 生成上 7 s/单卡 | ✅ 代码 |  

**共性**：  

- **多代理/多模块协同**是提升开源 Text‑to‑Video 的关键手段（*Mora* 中的三大技巧）。  
- **时序/动态约束**通过 **Temporal Attention Regularization**（*VSTAR*）或 **Sector‑Shaped Diffusion**（*S2DM*）解决传统扩散模型缺乏时间连贯性的问题。  
- **数据自由合成**（大模型合成数据、LLM 生成梗概）正成为弥补高质量视频数据稀缺的主流方案。  
- **四维（4‑D）连续体积**的 **矩阵化表示** 与 **条件化扩散**（文本+图像）在 ShapeNet、3DBiCar 等大规模 3‑D 数据集上展示了“自由导航”能力。  

**差异化亮点**：  

- *Mora* 通过 **human‑in‑the‑loop** 过滤，直接在对标 Sora 的多任务指标上领先；  
- *S2DM* 的 **sector‑shaped** 扩散通过 **射线集合** 实现自然的时空共享，省去显式光流网络；  
- *VSTAR* 的 **Temporal Nursing** 将 **LLM 生成视频梗概** 与 **注意力正则化** 结合，突破了公开模型只能生成 3–5 s 静态视频的瓶颈。  
- *Learning Coherent Matrixized Representation* 首次提出 **矩阵化 4‑D** 表示，使扩散在 **空间‑时间** 双维度上保持一致。  

---

### 2.3 大型多模态模型的自洽、解释与 Hallucination 控制  

| 论文 | 任务 | 创新点 | 数据 / 结果 | 开源 |
|------|------|--------|--------------|------|
| **SC‑Tune** | LVLM 对象级自洽（生成描述 ↔ 重新定位） | **循环描述‑定位系统** + **自洽微调**，数据高效 | 多 LVLM 基准上显著提升对象‑level VQA 与定位 | ✅ 代码 |
| **Self‑Attention Based Semantic Decomposition in VSAs** | 向量符号架构的语义解耦 | 使用 **自注意力更新规则** 取代传统 resonator network；提升关联记忆容量 | 在感知模式识别、场景分解等任务上优于 baselines | ✅ 代码 |
| **PuzzleVQA** | 抽象视觉模式推理基准 | 2000 视觉抽象谜题（颜色、大小、形状） | GPT‑4V 仅 46.4% 正确率；揭示视觉‑语言模型的归纳/演绎瓶颈 | ✅ 数据公开 |
| **What if…? Counterfactual Inception** | 大型多模态模型 Hallucination 抑制 | **Counterfactual Keywords** 生成 + **Plausibility Verification Process**；无需额外微调 | 在多模型、25 种深度伪造技术上实现 SOTA 泛化 | ✅ 代码 |
| **Multi‑Modal Mutual‑Information Decoding (M3ID)** | Hallucination 控制（视觉‑语言） | **信息增益驱动的采样**，放大图像信息在自回归生成中的权重 | 在 LLaVA‑13B 上将 Hallucination 降 25%‑28%，VQA 评分提升 21%‑24% | ✅ 代码 |
| **ODPC** | OOD 检测（图像） | 使用 **LLM 生成的 Peer‑Class** 作为辅助模态 + 对比损失 | 在 5 大 OOD 基准上 SOTA | ✅ 代码 |
| **FMM‑Attack** | 视频‑LLM 对抗攻击 | **流‑基多模态扰动** 只对少数帧；成功诱导错误答案与幻觉 | 在公开视频‑LLM 上验证有效性 | ✅ 代码 |
| **Mask‑based Invisible Backdoor** | 目标检测后门（隐形） | **Mask‑驱动的三种攻击**（消失
