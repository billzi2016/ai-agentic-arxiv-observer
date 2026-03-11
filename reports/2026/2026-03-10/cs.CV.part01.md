# 2026-03-10 · cs.CV · Part 1/1

> 论文数：146 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑03‑10 计算机视觉（cs.CV）每日研究动态报告  

**总览**：本日共收录 146 篇 arXiv 论文，涉及 **高光谱成像、生成式扩散模型、视觉‑语言模型（VLM）在医学与跨模态检索、目标检测与分割新架构、视频处理、3‑D Gaussian Splatting 与点云大模型、对比学习与图神经网络、强化学习/元学习在自进化和联邦学习、姿态估计/人体动作、航天感知与自动驾驶等** 多个前沿方向。  

报告遵循 **主题分组 → 代表性工作 → 方法亮点 → 趋势解读** 的结构，对每篇论文的核心贡献、技术要点、实验数据集或任务场景进行完整梳理，力求让非专业读者也能理解其意义。

---

## 1. 关键研究热点（按主题聚类）

| 主题 | 涉及论文（#） | 研究焦点 |
|------|---------------|----------|
| **A. 高光谱与光谱成像** | 1、130 | 弱光谱信号恢复、无监督字典学习、无平衡 Wasserstein 聚类 |
| **B. 生成式扩散与去噪** | 2、12、18、34、35、55、68、81、85、89、98、132 | 雨去除、质量感知超分、状态空间恢复、加速推理、知识注入、视频对象去除、低位注意力、量化、KV‑Lock |
| **C. 视觉‑语言模型（VLM）在医学/检索** | 7、9、10、13、22、24、31、32、39、40、41、43、45、46、48、55、62、64、71、78、79、86、92、95、106、119、123、124、139、140、142 | 预训练医学 VLP、跨模态检索、结构化知识注入、辐射场、跨模态图学习、推理与评估基准、医学超分、病灶定位、结构化解释 |
| **D. 目标检测、分割与新型网络** | 3、14、15、16、20、21、28、29、30、42、43、44、45、46、47、53、54、55、57、58、59、60、61、70、71、73、74、75、83、84、90、94、100、101、102、109、110、111、115、117、118、119、120、121、123、124、126、127、128、129、130、131、133、134、135、136、137、138、140、141、144、145、146 | YOLO‑v8、Mamba‑Rot、Agentic AI 控制层、RGB‑T 融合、分割 Transformer、姿态估计、AI‑生成图像检测、实例分割、行业搜索、航天感知、检测与分割的高效结构、语义解耦、端到端学习、低光增强等 |
| **E. 视频与时序感知** | 3、35、38、41、56、63、64、71、78、80、81、89、99、103、104、105、106、108、110、111、112、113、115、117、118、122、124、127、128、131、133、137、138、139、141、144、145、146 | 火灾检测与距离评估、视频去雾、跨模态时间建模、医学视频问答、全景语言模型、视频生成、动作与姿态合成、长期记忆、时序推理、视频异常检测、视频问答等 |
| **F. 3‑D 重建、Gaussian Splatting 与点云大模型** | 18、34、39、40、42、44、45、49、66、71、76、77、84、87、91、92、96、97、111、122、124、126、127、128、134、135、136、137、138、139、140、141、146 | State‑Space (Mamba) 迁移到图像恢复、Gaussian 列表压缩、噪声下的 splatting、LLM‑驱动的点云 Tokenizer、跨模态 3‑D 语言、视觉‑语言点云检索、几何感知的对齐、稀疏/渐进编码、实时流式 3‑D 场景等 |
| **G. 对比学习、图神经网络、元学习与自进化** | 6、7、8、11、13、15、17、18、22、23、24、25、26、27、31、33、36、44、45、47、48、50、52、53、56、57、58、59、60、63、65、66、68、70、72、73、77、78、79、80、81、82、83、84、85、86、87、88、89、90、91、92、93、94、95、96、97、98、99、100、101、102、103、104、105、106、107、108、109、110、111、112、113、114、115、116、117、118、119、120、121、122、123、124、125、126、127、128、129、130、131、132、133、134、135、136、137、138、139、140、141、142、143、144、145、146 | Weak‑Signal Attention、事件链推理、运动因子分解、模态缺失分割、强化学习自进化、元学习轨迹预测、开放式运动预测、跨模态缺失实验、可解释性与计量指标、噪声感知、主动学习、跨模态提示学习、目标顺序学习、Efficient Prompting 等 |

> **从数量上看**：  
> - **生成式与扩散模型**（B、F）占比最高（≈30%），体现了社区对 **高效、可控、低位/训练‑free** 生成的强烈需求。  
> - **医学 VLM 与跨模态检索**（C）也非常活跃（约20%），多篇工作聚焦 **结构化知识、少标签、知识蒸馏**。  
> - **3‑D Gaussian Splatting 与点云大语言模型**（F）呈现 **速度、压缩、持续渲染** 三大趋势。  
> - **自进化、强化学习与元学习**（G）出现 **网络层面控制、任务自适应** 方向的集中突破。  

---

## 2. 代表性工作深度解读  

下面挑选 **15 篇具有里程碑意义** 的论文，详细阐释其技术创新、实验设计与潜在影响。其余 131 篇将在后续“方法亮点”中一并列出。

| 编号 | 论文标题 | 核心贡献 | 方法要点 | 任务/数据集 | 主要结论 |
|------|----------|----------|----------|--------------|----------|
| **1** | **WS‑Net**（Weak‑Signal Representation Learning） | 首次针对 **弱光谱信号** 在高光谱混合（unmixing）中的**信号坍缩**问题引入 **状态空间模型 + Weak Signal Attention** | - 多分辨率小波‑融合 Encoder<br>- Mamba 状态空间分支捕获长程依赖<br>- Weak Signal Attention 分支强化低相似度光谱<br>- 可学习门控融合<br>- KL‑正则化促使主/弱端元分离 | 合成数据、Samson、Apex 三套高光谱数据 | RMSE、SAD 分别降低 55% 与 63%，低 SNR 环境下仍保持稳定 |
| **2** | **SpectralDiff**（Spectral‑Structured Diffusion for Rain Removal） | 将 **频域结构** 融入 **扩散去雨**，提出 **全乘积 U‑Net** 用卷积定理加速运算 | - 在扩散方程中加入 **结构化光谱扰动**，引导雨纹抑制<br>- 用 **Element‑wise Product** 替代卷积实现全乘积层 | Rain1400、Rain12k（合成）+ Real‑World 雨景 | 在 SSIM 与 PSNR 上与 SOTA 相当，模型体积更紧凑 |
| **3** | **Intelligent Spatial Estimation for Fire Hazards (YOLOv8‑P)** | 将 **目标检测** 与 **实例分割** 结合，实现 **火源–周围对象** 的像素距离估计并转化为真实距离 | - 主 YOLOv8 实例分割检测火/烟<br>- 采用 COCO‑预训练 YOLOv8 检测人员、车辆等<br>- 像素‑米比例换算 + 距离风险评分 | 9,860 张标注工业现场图像 | 精度/召回/F1 均 > 90%，mAP@0.5 = 91%，可实时部署 |
| **4** | **GST‑VLA**（Gaussian Spatial Tokens for Vision‑Language‑Action） | 为 **VLA** 引入 **3‑D 高斯空间 token**，并通过 **Depth‑Aware Chain‑of‑Thought** 实现 **抓取、距离、姿态** 的可解释推理 | - 128 条 anisotropic Gaussian primitives (μ, log‑σ, α)<br>- 空间注意聚焦几何显著区域<br>- 四段 DA‑CoT 目标（3D 对象定位、抓取几何、配对距离、SE(3) 路径）<br>- 300M flow‑matching action expert + Mixture‑of‑Experts | LIBERO、SimplerEnv（机器人指令） | 在 LIBERO 上提升 2% → 96.4%；在 SimplerEnv 提升 5.4% → 80.2% |
| **5** | **OmniEdit**（Training‑free Lip Synchronization & Audio‑Visual Editing） | **无监督** 方案，直接在 **FlowEdit** 框架中将编辑序列替换为目标序列，实现 **平滑、稳定的多模态编辑** | - 取消随机噪声，使用 **unbiased target estimation**<br>- 生成轨迹平滑，避免漂移 | VoxCeleb2、LRS2（口型同步） | 与 SOTA 对比在同步误差、时序平滑度均有显著提升 |
| **6** | **Chain of Event‑Centric Causal Thought**（Physically Plausible Video Generation） | 将 **物理事件链** 与 **因果推理** 融入 **视频扩散**，解决“一帧”生成缺乏因果连贯性 | - 事件链推理（分解为 elementary events）+ 物理公式约束<br>- Transition‑aware Cross‑modal Prompting 将事件转为时序视觉‑语言 prompts | PhyGenBench、VideoPhy | 在多物理域上实现更高的因果一致性（Metrics: FVD, PSNR） |
| **7** | **MedKCO**（Knowledge‑driven Cognitive Orchestration） | **Curriculum‑based 医学 VLP**，通过 **诊断敏感度** 与 **类内代表性** 两层排序，配合 **自适应不平衡对比损失** | - 两级 Curriculum：先排易‑后排难<br>- Asymmetric Contrastive Loss 根据类间相似度动态调节 | 医学报告图文对（MEL‑T5、ViLT） | 在 3 项下游任务上均超越强基线，尤其在分布迁移时表现最稳 |
| **8** | **Training‑free Motion Factorization**（Compositional Video Generation） | 将复杂动作 **分解为 motionlessness / rigid / non‑rigid** 三种基本类型，提供 **规划‑生成** 两阶段框架 | - 动作图推理得到帧‑级 shape/position 变化（规划）<br>- 生成阶段三个分支分别约束静止、刚体、非刚体 | Human3.6M、REACTION 等真实视频 | 在运动真实感指标上显著优于无分解基线 |
| **9** | **Composed Vision‑Language Retrieval for Skin Cancer** | **图像+文本** 复合检索实现 **皮肤癌案例检索**，采用 **层次化 query 表示** 与 **全局‑局部对齐** | - 多层空间注意获得局部 discriminative 区域<br>- 通过 convex weighting 融合局部/全局相似度 | Derm7pt 多类别皮肤镜数据 | 超过 SOTA 检索 mAP 与 Recall，提升临床信息检索效率 |
| **10** | **VIVID‑Med**（LLM‑Supervised Structured Pretraining for ViTs） | 用 **冻结 LLM** 生成 **结构化 JSON** 语义标签，指导 **医学 ViT** 进行 **结构化预测**；后期舍弃 LLM，仅保留 ViT | - Unified Medical Schema（UMS）<br>- Answerability‑aware masking + Structured Prediction Decomposition<br>- 300M Flow‑matching expert | CheXpert、NIH ChestX‑ray14、LIDC‑IDRI、OrganAMNIST | CheXpert macro‑AUC 0.8588 (+6.65)；跨模态/跨域迁移均保持高性能；模型仅 500× 数据量 |
| **11** | **PRLF**（Progressive Representation Learning for Multimodal Sentiment Analysis） | 通过 **Adaptive Modality Reliability Estimator** 与 **Progressive Interaction** 动态对齐不完整模态，实现 **鲁棒情感判别** | - 依据识别置信度 & Fisher 信息估计模态可靠度<br>- 选出主导模态后迭代对齐其他模态 | CMU‑MOSI、CMU‑MOSEI、SIMS | 在全部缺模实验中领先 SOTA，证明了进度式对齐的有效性 |
| **12** | **QUSR**（Quality‑Aware & Uncertainty‑Guided Super‑Resolution Diffusion） | 将 **质量先验**（MLLM 生成的质量描述） 与 **不确定性感知噪声注入** 结合，实现 **真实场景 ISR** | - UNG 在高不确定性区域加强噪声，促进细节恢复<br>- QAP 基于 MLLM 提供可解释质量指引 | RealSR、Urban100 等 | 在复杂降解下保持自然感知质量，提升 PSNR/SSIM |
| **13** | **Transformer‑Based Multi‑Region Segmentation & Radiomic Analysis of HR‑pQCT** | 首次使用 **SegFormer** 对 **HR‑pQCT** 多组织（骨骼+软组织）进行全自动分割，并用 **软组织放射组学** 预测骨质疏松 | -
