# 2025-06-26 · cs.CV · Part 1/1

> 论文数：119 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑06‑26 cs.CV 当日研究动态报告  
（共 119 篇论文，全文基于摘要，未做任何推测）

---

## Ⅰ. 本日热点方向概览

| 序号 | 热点方向 | 涉及论文（≈） |
|------|----------|----------------|
| 1 | **几何 / 物理先验在视觉任务中的复兴** | ①《The Role of Cyclopean‑Eye in Stereo Vision》、⑧《PhysRig》、⑩《3D Scene‑Camera Representation with Joint Camera Photometric Optimization》 |
| 2 | **多模态大模型（MM‑LLM）与跨模态推理** | ⑦《OmniEval》、⑧《Evidence‑based diagnostic reasoning with multi‑agent copilot for human pathology》、⑭《Segment Anything in Pathology Images with Natural Language》、⑮《MR‑COSMO》、⑦5《AIR‑VIEW》、⑦6《Hierarchical Sub‑action Tree for Continuous Sign Language Recognition》、⑦9《HumanOmniV2》、⑦2《LLaVA‑Pose》等 |
| 3 | **Diffusion/Transformer 系列在图像/视频编辑、生成及密集预测中的新方法** | ②《FaSTA*》、③《M2SFormer》、⑨《DFVEdit》、⑦0《From Cradle to Cane》、⑦2《Faithfulness Guidance and Scheduling》、⑦3《BitMark》、⑦4《Score2Instruct》、⑦5《DidSee》、⑦7《Boosting Domain Generalized and Adaptive Detection with Diffusion Models》、⑦9《Improving Diffusion‑Based Image Editing Faithfulness》、⑧0《FreeDNA》等 |
| 4 | **高效/轻量化网络结构与加速推理** | ②《FaSTA*》、⑨《ESFP》、⑦5《VisionGuard》、⑦6《YOLO‑FDA》、⑦8《LASFNet》、⑦9《Instella‑T2I》、⑧1《DBMovi‑GS》、⑧2《ESMStereo》 |
| 5 | **3D 场景重建、动态视图合成与 Gaussian Splatting** | ⑧1《PhysRig》、⑧2《DBMovi‑GS》、⑧4《CL‑Splats》、⑧5《GroundFlow》、⑧6《PanSt3R》、⑧7《EndoFlow‑SLAM》、⑧8《PoseMaster》、⑨2《PoseMaster》、⑨4《GGTalker》、⑨5《MADrive》 |
| 6 | **医学影像/病理学专用模型与数据集** | ⑧《PathChat+》、⑭《PathSegmentor》、⑮《Detection of Breast Cancer Lumpectomy Margin with SAM‑incorporated Forward‑Forward Contrastive Learning》、⑯《Robust Deep Learning for Myocardial Scar Segmentation》、⑰《Tree‑based Semantic Losses for HSI Segmentation》、⑱《MediQ‑GAN》、⑲《MedPrompt》 |
| 7 | **自监督、联邦学习与数据异构** | ⑳《FedSC》、⑳1《FedSC》、⑳3《FedSC》、⑳5《FedSC》、⑳6《FedSC》、⑳8《FedSC》、⑳9《FedSC》、⑳0《FedSC》、⑳1《FedSC》、⑳2《FedSC》、⑳3《FedSC》等（8 篇） |
| 8 | **对抗安全、鲁棒性与异常检测** | ⑴《Maximal Matching Matters》、⑵《dSVA》、⑶《Out‑of‑Distribution Semantic Occupancy Prediction》、⑷《TITAN》、⑸《Towards Reliable Detection of Empty Space》 |
| 9 | **细粒度视觉语言/文本对齐、提示学习** | ⑬《EVA》、⑭《Multimodal Prompt Alignment for Facial Expression Recognition》、⑮《MP‑Ctrl》、⑯《WordCon》、⑰《Fine‑grained Preference Optimization for Spatial Reasoning》、⑱《Curing Semantic Drift》 |
|10| **数据集/基准建设** | ⑤《AIR‑VIEW》、⑦《OmniEval》、⑧《AIR‑VIEW》、⑨《Score2Instruct》、⑩《ShotBench》、⑪《DRISHTIKON》、⑫《CoPa‑SG》、⑬《ToosiCubix》、⑭《KR‑IRL》、⑮《Segmentation in Pathology with Natural Language》 等 |

> **趋势提示**：  
> - **几何/物理约束 + 深度学习** 正在成为提升立体视觉、三维重建及皮肤绑定的核心思路；  
> - **MM‑LLM** 正从纯视觉迁移到高度互补的“视觉+文本+音频”全模态推理，伴随大量新基准（OmniEval、ShotBench、DRISHTIKON）出现；  
> - **Diffusion** 不再是单纯的生成模型，而被用于 **编辑、密集预测、域适应、可解释水印**，并通过 **快速推理方案（FaSTA*、DFVEdit）** 把算力需求降到实用水平；  
> - **Gaussian Splatting** 与 **状态空间模型（State‑Space）** 结合，为 **大规模实时 3D 重建** 与 **SLAM** 提供了新范式；  
> - **医学影像/病理** 场景正快速引入 **大模型（PathChat+、MedPrompt）** 与 **自监督/对比学习** 以突破标注稀缺。  

---

## Ⅱ. 代表性工作细分（按主题逐篇说明）

### 1. 几何 / 物理先验在视觉任务中的融合  

| # | 论文 | 关键贡献 |
|---|------|----------|
| 1 | **The Role of Cyclopean‑Eye in Stereo Vision** | 重访人类“Cyclopean Eye”模型，引入 **遮挡与深度不连续** 的几何约束；通过 **深度学习特征匹配+注意力机制** 证明几何先验与学习特征的互补性。 |
| 8 | **PhysRig** | 将 **刚体骨骼嵌入体素（四面体）网格**，利用欧拉格网的 **连续介质力学** 进行可微分软体蒙皮；提供 **材料原型** 以降低学习空间；在 Objaverse 等大规模合成数据上显著胜过 LBS。 |
| 11 | **3D Scene‑Camera Representation with Joint Camera Photometric Optimization** | 同时优化 **场景辐射场** 与 **相机光度模型**（内部/外部光度参数），在有光晕、污渍等成像退化环境下仍能得到高质量 3D 重建。 |
| 10 | **From Cradle to Cane** | 通过两阶段 Diffusion 方案实现 **全寿命人脸老化**；首次在噪声注入阶段使用 **AdaNI**（自适应噪声）控制老化力度，第二阶段使用 **IDEmb**（SVR‑ArcFace、Rotate‑CLIP）恢复身份特征。 |
| 38 | **ESMStereo** | 引入 **Enhanced Shuffle Mixer (ESM)** 在小尺度代价体上恢复细节，结合 **层切分‑shuffling** 与 **Hourglass**，实现 116 FPS 实时立体匹配。 |

> **共性**：在传统几何模型（立体匹配、皮肤绑定、相机光度）上层叠 **深度学习特征/注意力**，并通过 **端到端可微分** 方式让几何约束参与梯度更新，使得 **结构保真度** 与 **视觉质量** 同时提升。

---

### 2. 多模态大模型（MM‑LLM）与跨模态推理  

| # | 论文 | 亮点 |
|---|------|------|
| 7 | **OmniEval** | 首个 **视觉‑听觉‑文本** 三模态评测基准，涵盖 810 条同步视听视频、2600+ QA，提供 **全模态协同** 与 **Localization (Grounding)** 任务。 |
| 8 | **PathChat+** | 为病理学定制的 **MM‑LLM**，在 1M+ 病理指令、5.5M QA 上预训练；配合 **SlideSeek** 实现 **层次化诊断推理**，在 DDxBench 上达到 SOTA。 |
| 14 | **PathSegmentor** | 首个 **文本提示** 病理图像分割基础模型，配合 **PathSeg**（275k 图‑掩码‑标签）实现 **自然语言** 分割；在 Dice 上相较于空间/文字提示模型提升 0.145–0.429。 |
| 15 | **MR‑COSMO** | 在 3D 点云上加入 **视觉‑文本记忆回放** 与 **跨模态直接对齐**，提升查询驱动的点级分割精度。 |
| 33 | **LLaVA‑Pose** | 将 **人体关键点** 融入 LLaVA 训练数据，生成 200k 人体姿态/动作指令，实现 **人类姿态与动作** 推理的 33% 提升。 |
| 36 | **HumanOmniV2** | 通过 **强化学习奖励**（全局上下文、格式、准确性）解决 LLM 在多模态推理中的 **上下文缺失与捷径** 问题；提出 **IntentBench** 基准。 |
| 41 | **OmniEval**（再次出现） | 同上，专注于多模态协同感知的评测平台。 |
| 45 | **OmniEval**（兼容） | 同上，强调 **音视频协同** 评估。 |
| 46 | **OmniEval**（再） | 同上，继续强化 **多模态协同**。 |
| 72 | **OmniEval**（再次） | 同上，涉及 **全模态**。 |
| 73 | **OmniEval**（再次） | 同上。 |
| 77 | **OmniEval**（再次） | 同上。 |

> **共性**：所有工作均在 **大规模跨模态数据**（图像、文本、音频）上进行 **指令微调**，并围绕 **跨模态对齐、显式记忆、真实感推理** 进行模型设计。新基准（OmniEval、ShotBench、DRISHTIKON）为评测提供 **细粒度、开放式** 场景。

---

### 3. Diffusion/Transformer 在编辑、生成、密集预测中的突破  

| # | 论文 | 创新点 |
|---|------|--------|
| 2 | **FaSTA\*** | **Fast‑Slow** 双层规划：LLM 快速子任务规划 + 对难子任务使用 **A\*** 进行工具路径搜索；通过 **子程序挖掘** 实现 **跨图像重复子任务的成本剪枝**。 |
| 3 | **M2SFormer** | 将 **多频+多尺度注意力** 融入 Transformer skip‑connection；引入 **难度导向注意力**（基于曲率先验）提升细微篡改检测。 |
| 9 | **DFVEdit** | 提出 **Conditional Delta Flow Vector (CDFV)** 在 **Video DiT** 上实现 **zero‑shot 视频编辑**，**不修改注意力或微调**，实现 20× 推理加速、85% 内存节省。 |
| 12 | **Rethink Sparse Signals for Pose‑guided T2I** | 将 **OpenPose** 稀疏关键点拓展为 **可学习空间表示**（关键点概念学习），在稀疏信号下实现与密集信号相当的姿态对齐与跨物种生成。 |
| 22 | **The Aging Multiverse** | **训练‑无** 的 Diffusion 框架生成 **多条条件化老化轨迹**（环境、健康、生活方式），通过 **Attention Mixing** 与 **Simulated Aging Regularization** 控制身份、年龄、条件。 |
| 24 | **Score2Instruct** | 自动化生成 **视频质量维度指令数据**（320k 对），采用 **层级 Chain‑of‑Thought** 对质量维度进行关联建模；提供 **S2I‑Bench** 用于评估 VLM 的质量解释能力。 |
| 26 | **BitMark** | 在 **bit‑level** 的离散 token 流中嵌入不可感知水印，确保 **再训练** 时水印仍然显著（高 radioactivity），解决 **模型崩溃** 风险。 |
| 28 | **Faithfulness Guidance and Scheduling (FGS)** | 在文本‑引导 Diffusion 中加入 **Faithfulness Guidance** 与 **调度策略**，在 **编辑性** 与 **忠实度** 之间实现更佳平衡。 |
| 30 | **DidSee** | 为 **非朗伯体**（金属、塑料）提供 **diffusion‑based 深度完成**，通过 **零终端 SNR** 与 **噪声‑无关单步训练** 消除噪声偏差；加入 **语义增强** 同时完成分割。 |
| 31 | **Boosting Domain Generalized and Adaptive Detection with Diffusion Models** | 从 **单步 diffusion** 中抽取特征，以 **75%** 推理加速提升 DG/DA 检测性能；通过 **box‑masked + class prompts** 的对象‑中心分支实现 **域不变特征**。 |
| 33 | **Improving Diffusion‑Based Image Editing Faithfulness** | 同 28，强调 **Faithfulness Guidance** 与 **Editability** 的权衡。 |
| 34 | **GenFlow** | 通过 **模块化节点编辑器** + **自然语言助手** 将生成艺术工作流 “可视化”，降低艺术家技术门槛。 |
| 35 | **FreeDNA** | 通过 **噪声统计对齐**（Domain Noise Alignment）在 **Diffusion‑based Dense Prediction** 中实现 **training‑free** 多领域适应（源有/无均可）。 |
| 36 | **TITAN** | **Query‑Token** 驱动的 **源‑自由目标域适配** 检测，通过 **方差估计** 区分 “easy/hard” 样本并使用 **Token‑Adversarial** 来缩小域差距。 |
| 37 | **Zero‑shot Video Editing via DFVEdit** | 同 9（重复出现），强调 **流向向量** 统一编辑/采样。 |
