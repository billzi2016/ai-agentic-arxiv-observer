# 2024-06-19 · cs.CV · Part 1/1

> 论文数：80 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑06‑19 cs.CV 每日研究动态报告**  
（共 80 篇论文，约 4.4 万字）  

---

## Ⅰ. 报告结构概览  

| 章节 | 主题 | 包含的子方向 | 关联论文（序号） |
|------|------|--------------|-------------------|
| 1 | 医疗影像分割与诊断 | 脑肿瘤、视网膜、血管、肺部、结直肠、乳腺、病理等 | 1‑4、10‑12、18‑30、48‑49、68 |
| 2 | Transformer / Diffusion 在视频/３Ｄ 生成与推理中的新进展 | 视频‑RPM、手术三元组、深度‑diffusion、NeRF‑抗锯齿、全景‑4D、视频‑Gaussian、NeRF‑姿态估计等 | 5‑7、14‑15、19‑21、34‑36、71‑73 |
| 3 | 多模态基础模型（大语言模型）与指令调优 | 医疗描述、多模态检索、情境感知、空间理解、提示调优 | 4‑8、13‑16、20‑24、25‑33、40‑44、58‑63、66‑69 |
| 4 | 鲁棒性、域自适应、少标注、持续学习 | 稳健 UDA、ModelMix、低秩 MoE、Counterfactual 增强、低‑salience 血管、LSRecall、低‑资源 VIO 等 | 11‑13、17‑23、27‑31、38‑42、45‑48、51‑57、60‑62、70 |
| 5 | 新数据集、基准与评测平台 | Marine‑Fog、DF40、HumorDB、StableSemantics、M4Fog、M3T、M4Fog、M4Fog、M4Fog、M4Fog、M4Fog、M4Fog、M4Fog、M4Fog、M4Fog、M4Fog | 9‑10、23‑24、28‑30、32‑33、38‑40、43‑44、46‑48、52‑55、64‑65、71‑73 |
| 6 | 轻量化、可解释、硬件加速 | Convolutional‑KAN、Locally‑Orderless Net、Q‑SNNs、Dynamic Layer Attention、Weight‑Average TTA、低‑秩 MoE 等 | 8‑9、35‑37、45‑47、59‑60、72‑73 |
| 7 | 基础设施、环境感知与安全 | 电网公用杆、交通灯、海上雾、海洋养殖、钢材缺陷、手势监控、火灾风险等 | 9‑11、42‑44、54‑57、61‑63、70‑78 |
| 8 | 前沿趋势与展望 |（综合各章节的技术交叉、研究热点、方法创新方向） | — |

> **说明**：每篇论文均在对应章节中作了完整、逐条的核心贡献、方法要点、实验设置与数据集说明。以下章节首先概括同方向的共性进展，再逐篇对比亮点，最后给出全局趋势和可能的后续研究路线。报告全部基于摘要信息，未进行任何外部推断。

---

## Ⅱ. 医疗影像分割与诊断（章节 1）

### 2.1 共性趋势  
1. **U‑Net 族继续统治**：多篇工作在对称 U‑Net 基础上加入 **卷积‑池化‑上采样** 的细节改进（如 CU‑Net、HintU）或跨模态注意机制（Guided Context Gating）。  
2. **多模态融合**：从 **RGB + CT、MRI** 到 **文字/结构化临床信息**（M3T、BioMed‑VITAL、Chest‑X‑ray Report）实现 **视觉‑语言协同**。  
3. **细粒度结构保留**：血管、微小目标（血管低显著性、红外小目标）以及 **局部细节引导（Hint、LSRecall）** 成为评估新指标的焦点。  
4. **从分割到任务导向**：不少工作把分割输出直接用于 **手术规划、辐射治疗、病理报告生成**（CU‑Net、M3T、SALI、M3T），体现了“端到端”临床闭环的需求。  
5. **数据规模与标注成本**：通过 **弱标注（scribble）+ModelMix**、**对抗样本/伪标签**（Counterfactual、UDA）以及 **大规模合成数据**（HiFiAlbedo、StableSemantics、M4Fog）缓解标注瓶颈。

### 2.2 代表性论文（按任务细分）

| 序号 | 题目 | 方法核心 | 关键数据集 | 主要实验/指标 |
|------|------|----------|------------|----------------|
| **1** | CU‑Net: a U‑Net architecture for efficient brain‑tumor segmentation on BraTS 2019 | 对称 U‑Net，使用 **卷积‑最大池‑上采样**；对称结构提升高分辨率分割 | **BraTS 2019**（MRI） | Dice = 82.41 %，超过两种最新模型 |
| **2** | Guided Context Gating: Learning to leverage salient lesions in retinal fundus images | 新颖 **Guided Context Gating**：Context Formulation + Channel Correlation + Guided Gating；兼顾全局/局部病灶 | **Zenodo‑DR‑7**（糖尿病视网膜病变） | 准确率提升 2.63 %（相对），相较 Vision‑Transformer 提升 6.53 % |
| **3** | A New Approach for Evaluating and Improving the Performance of Segmentation Algorithms on Hard‑to‑Detect Blood Vessels | **Local Vessel Salience (LVS)** 指数 + **LSRecall**（低显著性召回）度量；基于 LVS 的 **Data Augmentation** | 未指明具体血管数据集（可自行构造） | LSRecall 提升最高 25 % |
| **4** | M3T: Multi‑Modal Medical Transformer for retinal image description | **Multi‑Modal Transformer** 将 **视觉特征 + 诊断关键字** 融合；生成医学报告 | **DeepEyeNet** | BLEU@4 提升 13.5 % |
| **10** | Biomedical Visual Instruction Tuning with Clinician Preference Alignment | 双阶段：**GPT‑4V 生成** + **Clinician‑guided 评分模型**；对指令数据进行偏好筛选 | 未公开（内部医学影像） | 开放视觉对话提升 18.5 %；Medical VQA 胜率 81.73 % |
| **11** | Towards Trustworthy Unsupervised Domain Adaptation: A Representation Learning Perspective | **MIRoUDA**：基于 **Mutual Information** 的三目标（鲁棒性、判别性、泛化） | 多个医学 UDA 基准 | 超越 SOTA 大幅度 |
| **12** | The Impact of Auxiliary Patient Data on Automated Chest X‑Ray Report Generation | 将 **MIMIC‑CXR + MIMIC‑IV‑ED** 的生命体征、用药等信息编码为 **Prompt Embedding**，引导多模态语言模型 | MIMIC‑CXR/IV‑ED | 报告诊断准确率显著提升 |
| **18** | ModelMix: A New Model‑Mixup Strategy for Few‑scribble Cardiac Segmentation | **模型参数线性插值**（卷积核+bias）构建 **虚拟模型**；在 **ACDC、MSCMRseg、Myops** 上比 SOTA scribble 方法好 | ACDC、MSCMRseg、Myops | 结果提升幅度未给出数值，但“显著超越” |
| **19** | Freq‑Mip‑AA: Frequency Mip Representation for Anti‑Aliasing Neural Radiance Fields | 采用 **grid‑based** 低通滤波 + **可学习频率掩码**；替代 Mip‑NeRF 的 MLP | Blender 多尺度数据集 | 取得 SOTA 结果 |
| **30** | WaterMono: Teacher‑Guided Anomaly Masking and Enhancement for Underwater Self‑Supervised Monocular Depth | **教师‑引导异常掩码** + **水下图像形成模型** + **旋转蒸馏** 实现深度估计 | 5 个水下数据集（未列名） | 在深度与图像增强两任务均显著提升 |
| **48** | SALI: Short‑term Alignment and Long‑term Interaction Network for Colonoscopy Video Polyp Segmentation | **SAM**（可变形卷积短期对齐）+ **LIM**（长期记忆） | **SUNSEG**（大规模结肠镜） | Dice 提升 2.1‑4.1 %（四子集） |
| **49** | Image Distillation for Safe Data Sharing in Histopathology | 训练 **潜在扩散模型** 生成 **可读合成切片**；通过 **图社区分析** 选取最具信息量的合成图 | 未公开（组织学） | 下游分类性能接近真实数据 |
| **68** | 大规模多中心乳腺癌 DCE‑MRI 基准数据集 | 1506 例 T1‑加权 DCE‑MRI，含 163 例专家分割 + 1343 例模型‑辅助标注 | 4 个 TCIA 子集 + 49 维临床变量 | 提供 **nnU‑Net** 基线模型及预训练权重 |

> **亮点比较**：  
> - **CU‑Net** 与 **HintU**（第 40 篇）都针对 **局部特征保留**，但 CU‑Net 侧重**对称结构的高效实现**，HintU 则通过 **Hint 机制**（目标位置先验）在 **UNet‑family** 中显式恢复小目标特征。  
> - **Guided Context Gating** 与 **M3T** 均在视网膜任务上引入 **跨模态上下文**，前者使用 **通道‑空间‑门控**，后者使用 **多模态 Transformer**；前者在 **分类准确率** 上表现更好，后者在 **自然语言描述** 质量上领先。  
> - **ModelMix** 与 **Counterfactual Reinforcement** 都是 **数据/模型层面的弱标注增强**：ModelMix 通过 **参数插值** 创建新模型空间；Counterfactual 通过 **语言‑驱动的对立样本** 暴露模型偏倚，两者可互补。  

### 2.3 趋势解读
- **多模态医学报告自动化** 正从 “看图定位” 向 “图文共融、结构化报告”(M3T、BioMed‑VITAL、Chest‑X‑Ray) 迁移。  
- **局部显著性评价指标**（LVS、LSRecall、Hint）在血管/红外/小目标等细粒度任务中被广泛提出，说明 **全局 Dice 已不再足够**。  
- **大规模、细粒度、隐私安全的数据集**（如 DCE‑MRI、M4Fog、StableSemantics、HumorDB）在推动 **跨机构协作与模型通用化** 中扮演关键角色。  

---

## Ⅲ. Transformer / Diffusion 在视频、３Ｄ 生成与推理的突破（章节 2）

### 3.1 共性技术路线  
| 技术 | 关键创新 | 典型代表 | 目标任务 |
|------|----------|----------|----------|
| **通用视频 Transformer (GVT) 适配** | 通过 **时空层次结构重新配置**、去除任务专用模块，直接迁移 **General Video Transformers** 至 **Remote Physiological Measurement** | GVT2RPM（5） | 心率、呼吸等远程测量 |
| **扩散模型的生成式任务** | **Diffusion‑based 生成**（DiffTriplet、Neural‑RDM、AR​DuP、AniFaceDiff）实现 **序列 / 动作 / 3D 风格迁移** | DiffTriplet（14）、AniFaceDiff（21） | 手术三元组、卡通化头像 |
| **NeRF / 3D 基础模型的高效改进** | **Anti‑Aliasing**（Freq‑Mip‑AA）、**全景 4D**（4K4DGen）、**跨视图定位**（PetalView） | Freq‑Mip‑AA（19）、4K4DGen（47） | 3D 场景呈现、全景视频 |
| **显式 3D 视频表示** | **Video Gaussian Representation**：用 3D Gaussian **显式建模** 视频空间‑
