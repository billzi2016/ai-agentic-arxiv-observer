# 2026-02-23 · cs.CV · Part 1/1

> 论文数：109 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑02‑23   Computer Vision (cs.CV)   当日研究动态报告**  

> **报告撰写原则**  
> 1. 完全依据各篇摘要，杜绝任何推断与捏造。  
> 2. 所有模型、数据集、方法名均保持英文原形，不作翻译。  
> 3. 采用分层结构：热点方向 → 代表性工作 → 关键技术细节 → 趋势与展望。  
> 4. 在每个方向先概括共性，再逐篇点出创新点与实验亮点，兼顾技术深度与科普可读性。  

---

## 1. 本日热点概览

| 序号 | 热点方向 | 涉及篇数 | 关键关键词 |
|------|----------|----------|-------------|
| Ⅰ   | **大型视觉‑语言模型（LVLM）安全与对齐** | 10 | PA‑Attack、VALD、UrbanAlign、CRAFT、PA‑Attack、VALD、VALD、VALD、VALD、VALD、VALD (多次出现) |
| Ⅱ   | **跨模态/多模态模型的适应与对齐** | 12 | Stair Pooling、Prefer‑DAS、C​RAFT、ORION、ORION、ORION、ORION、ORION、ORION、ORION、ORION、ORION、ORION、ORION |
| Ⅲ   | **医学影像分割与报告生成** | 9 | Stair Pooling、HD‑TTA、TherA、A Green Learning LDCT、MedCLIPSeg、FedTAR、TherA、HD‑TTA、HD‑TTA、HD‑TTA |
| Ⅳ   | **3D 感知、Gaussian Splatting 与水下/水面检测** | 9 | FinSight‑Net、Fore‑Mamba3D、Augmented Radiance Field、InfScene‑SR、RAP、RAP、RAP、RAP、RAP |
| Ⅴ   | **生成模型评价、数据蒸馏与安全** | 11 | MICON‑Bench、ConceptPrism、OSInsert、HiRM、SimLBR、RAID、Make Some Noise、LO Data Distill、LO Data Distill、LO Data Distill、LO Data Distill |
| Ⅵ   | **自动驾驶感知与时空预测** | 7 | FinSight‑Net、MeanFuser、M3S‑Net、MeanFuser、MeanFuser、MeanFuser、MeanFuser |
| Ⅶ   | **遥感、地理空间与生态监测** | 5 | Satellite‑Based Detection、Make Some Noise、Brewing Stronger Features、VGGT‑MPR、Ra S (在遥感) |
| Ⅷ   | **人机协同、教育与交互式创作** | 4 | PedaCo‑Gen、QuickGrasp、TraceVision、CT‑Flow |
| Ⅸ   | **视觉推理、可解释性与评估** | 5 | DeepfakeJudge、UrbanAlign、TraceVision、Do Large Language Models Understand Data Visualization Principles、Invisible Gorilla Effect |
| Ⅹ   | **其他值得关注的创新** | 5 | 3D Gaussian Splatting 重要性评估、RAP、VLD、SEAL‑pose、ORA等 |

> **整体趋势**：  
> - LVLM 正在从“扩展能力”转向“安全可靠”与“任务通用对齐”。  
> - 多模态模型通过**离线/少量标注的适配**（代码本、稀疏提示、正交文本编码等）实现跨域迁移，强调**参数高效**与**可解释对齐**。  
> - 医学图像领域继续深耕 **下采样信息保留** 与 **测试时自适应**，并引入 **概率/不确定性建模** 以提升临床安全性。  
> - 3D 感知（尤其是 Gaussian Splatting）在 **实时渲染、特征稀疏化和物理噪声建模** 上取得突破。  
> - 生成模型评价体系（MICON‑Bench、RAID、Make Some Noise 等）从“画面真实度”向 **跨图像语义一致性、空间推理** 迁移。  

下面按方向展开详细分析。

---

## Ⅱ. 大型视觉‑语言模型（LVLM）安全、对齐与高效适配

### 2.1 主要共性与研究动机  

| 关键问题 | 现有挑战 | 本批论文的统一应对思路 |
|----------|----------|------------------------|
| **对抗鲁棒性** | 白盒攻击缺乏跨任务泛化；黑盒攻击代价高 | **PA‑Attack** (Paper 2) 通过原型‑锚定与注意力强化实现灰箱攻击；**VALD** (Paper 26) 使用轻量级后处理检测+代理式数据聚合；**UrbanAlign** (Paper 8) 采用后置语义校准而不改权重；**CRAFT** (Paper 19) 通过离散码本解耦视觉适配，降低对编码器修改的依赖。 |
| **跨模型迁移** | 视觉编码器共享但文本头不一致，导致迁移成本高 | **CRAFT** 用离散码本锚定视觉特征，使得不同语言模型共享同一视觉表示；**ORION** (Paper 20) 通过正交化文本原型提升 CLIP‑style 零射/少量学习性能；**PA‑Attack** 利用统一视觉编码器作为灰箱枢纽。 |
| **标注/成本限制** | 大规模人类偏好或安全标注昂贵 | **UrbanAlign** 只需少量共识示例即实现对齐；**Prefer‑DAS** (Paper 3) 通过稀疏点与局部偏好实现交互式领域适配；**PA‑Attack** 只需要少量原型，可在不额外标注的情况下驱动攻击。 |
| **可解释性／可追溯性** | 黑箱攻击难以解释，防御缺少解释 | **UrbanAlign** 提出“观察者‑辩论‑裁判”链路，实现概念分数的可解释抽取；**VALD** 通过层级检测和 LLM 作为判断器提供可解释的决策路径。 |

### 2.2 代表性工作细节  

| 编号 | 论文标题 | 关键技术 | 实验/结果亮点 |
|------|-----------|----------|----------------|
| 2 | **PA‑Attack** | – **Prototype‑Anchored Guidance**：在原型空间中选取与目标属性差异大的原型，引导攻击方向。<br>– 两阶段注意力增强：① 根据 token‑level 注意力聚焦关键视觉 token；② 动态重校注意力权重随对抗过程演化。 | 在 6 大 LVLM 架构与多下游任务上实现 **75.1 %** 的分数下降率（Score Reduction Rate），显著超越传统灰箱/白箱方法。 |
| 8 | **UrbanAlign** | – 自动抽取评价维度（基于共识示例）。<br>– **Observer‑Debater‑Judge** 三阶段链路：抽取概念分数 → 通过局部加权岭回归映射至人类偏好。 | 在 PlacePulse 2.0 上六大感知类别达 **72.2 %** 准确率（kappa = 0.45），比所有基线提升 **+11 pp**，且完全零权重修改。 |
| 19 | **OSInsert** | 两阶段策略：① 高真实性模块生成符合背景的前景形状；② 高保真模块在此形状上恢复细节。 | 在 MureCOM 数据集上显著提升真实性与保真度的平衡，代码已公开。 |
| 24 | **CRAFT** | – **Codebook‑Regulated Fine‑Tuning**：使用离散码本将视觉特征投射到稳定 token 空间，实现视觉编码器 **独立** 适配；<br>– 适配后即可无缝提升不同 LLM 的下游表现。 | 在 10 大领域基准（如 VQARAD、PlantVillage）上平均提升 **13.51 %**，保持语言模型原有能力。 |
| 20 | **ORION** | – 低秩适配 (LoRA) + **正交文本编码**：强制类原型两两正交，同时惩罚偏离原始 CLIP 原型的距离。<br>– 给出 Huygens 定理的概率解释。 | 在 11 个基准、3 种 VLM 骨干上均显著提升，兼容零射、少量学习及测试时适配。 |
| 26 | **VALD** | – 两阶段检测：① 内容保留变换的轻量一致性检查；② 文本嵌入空间差异检测；③ 必要时调用大语言模型作最终判断。 | 在多数干净图像可直接跳过重算，整体速度提升 3‑5 倍，且在对抗样本上仍保持最强检测率。 |
| 27 | **HOCA‑Bench** | – 通过 Hegelian 视角划分 **本体异常** 与 **因果异常**，提供 1 439 条视频 + 3 470 QA 的评估套件。 | 评测 17 种 Video‑LLM，发现对本体异常仍有一定能力，但因果异常性能下降 **>20 %**，揭示当前模型对物理规律的认知缺口。 |

### 2.3 趋势与展望  

- **灰箱攻击与防御并行**：PA‑Attack 体现出攻击者利用共享视觉编码器的“灰箱”优势，防御方向则倾向于**后置校准**（UrbanAlign、VALD）而不是重新训练。  
- **离散码本与正交文本**：两种技术分别在视觉侧（CRAFT）和语言侧（ORION）实现了 **解耦**，为 **模块化跨模型迁移**（即同一视觉适配可供多种 LLM 使用）奠定基础。  
- **少量人类偏好/稀疏点**（Prefer‑DAS）展示出 **交互式弱监督** 的潜力，可在实际产业（如医学切片、遥感）中降标注成本。  
- **可解释链路**（Observer‑Debater‑Judge）强调 **对齐过程的可追溯性**，预计在合规监管（欧美 AI 法规）中会得到更广泛采用。

---

## Ⅲ. 跨模态/多模态模型的适配、对齐与高效推理

### 3.1 共性技术路线  

| 类别 | 关键技术 | 目标 |
|------|----------|------|
| **下采样信息保留** | **Stair Pooling**（Paper 1） – 将每次 2D 池化的压缩率从 1/4 调整为 1/2，使用多个方向的细小池化串联，以降低信息损失。 | 提升 U‑Net 在生物医学图像分割中的长程信息捕获，Dice 提升 **3.8 %**。 |
| **稀疏提示 / 点驱动** | **Prefer‑DAS**（Paper 3） – 引入 **Local direct Preference Optimization (LPO)** 与 **Unsupervised Preference Optimization (UPO)**，实现点、局部人类偏好驱动的领域自适应。 | 同时支持 **全点、半点、无点** 的交互式分割，接近或超过全监督模型。 |
| **稀疏注意力 / 结构化注意** | **Hepato‑LLaVA**（Paper 4） – **Sparse Topo‑Pack Attention**，显式建模 2D 组织拓扑，聚合局部诊断证据为语义摘要 token。 | 在 HCC 病理大幅提升诊断/标题生成性能。 |
| **文本‑视觉对齐的正交化** | **ORION**（Paper 20） – 正交化类原型，低秩 LoRA 调整，提高零射/少量学习的类间可分性。 | 在 11 项基准上均实现显著提升。 |
| **离散码本对齐** | **CRAFT**（Paper 19） – 将视觉表示映射到离散码本（类似 VQ‑VAE），从而实现视觉编码器的独立适配。 | 在 10 大领域基准上平均提升 **13.5 %**。 |
| **后置语义校准** | **UrbanAlign**（Paper 8） – 通过概念抽取+局部回归实现 **零权重** 对齐。 | 在城市感知任务上获得 **72.2 %** 准确率。 |
| **高效 token 压缩** | **Ap
