# 2025-10-10 · cs.CV · Part 1/1

> 论文数：86 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑10‑10 计算机视觉（cs.CV）每日研究动态报告**  
（共 86 篇论文，覆盖农业监测、视觉‑语言（V‑L）大模型、鲁棒性与防御、三维感知、生成式模型、医学影像及跨模态推理等多条前沿脉络）

---

## 一、当日热点方向概览  

| 热点方向 | 关键技术/概念 | 代表性论文（篇号） |
|----------|--------------|-------------------|
| **视觉‑语言大模型（VLM / MLLM）** | 超曲率嵌入、层级‑组合表征、感知‑时间伸缩、离线防篡改、Hallucination 过滤 | 2、13、14、31、38、39、41、43、48、49、57、59、65、68、71、73 |
| **生成式扩散模型的高效与可控** | 结构化稀疏（MoE）、自回归并行解码、时序条件 LoRA、后置误差回收、噪声‑引导采样 | 12、14、20、34、44、63、64、70、84 |
| **鲁棒性 / 对抗攻击与防御** | 迁移式分割攻击、特征空间扰动、未授权蒸馏防御、颜色化防护、视觉‑语言的Hallucination 抑制 | 3、4、11、13、31、41、49、71 |
| **三维感知与点云/姿态** | mmWave 姿态估计、点云法线估计、Gaussian Splatting 稠密化、LiDAR 语义分割噪声标签、森林生物量、3D 重建（Transient） | 8、15、18、19、30、33、50、51、55、66、81 |
| **医学影像与临床 AI** | 病灶感知的 LDM 后训练、超分辨率防蒸馏、手部质量评估、微电极植入异常检测、胸部 CT 病灶定位、PET 去噪、交互式分割评估 | 1、5、16、17、21、24、28、32、36、45、54、60、62、66、71、85 |
| **农业/动物监测专用数据与方法** | 时间序列作物表征、无人机动物检测增强、牛行为识别、作物/动物专用数据增强 | 1、6、7、32、55 |
| **跨模态检索 / 多模态推荐** | 多向量图像检索调度、标签增强多注意力、语义搜索、跨域序列推荐 | 9、10、23、35、40、47、56 |
| **专用数据集与基准** | Ro‑Bench、CHUG、SilvaScenes、CattleBehaviours6、HandPair、MVBench‑扩展、PhysToolBench、SpaceVista、LTGS、HDR‑UGC 数据集 | 5、10、13、21、25、39、54、60、71、78、79 |
| **用于细粒度/结构化任务的创新结构** | 极化分离变换（PSepT）、混合‑稀疏 DETR、局部‑全局特征融合、注意‑驱动层级特征、视觉‑语言 Token 感知等 | 24、52、54、57、64、70、73、77、82 |

> **趋势解读**：  
> 1. **视觉‑语言模型正从“对齐”向“感知‑理解”深化**——不仅要处理文本‑图像对齐，还要在嵌入空间捕获层级与组合结构（PHyCLIP)、在推理时对视觉 Token 的感知度做显式建模（Visually‑Perceptive Policy Optimization)。  
> 2. **生成式扩散模型进入“高效‑可控”双轨**：从结构化稀疏 MoE（Dense2MoE）到时序 LoRA（TC‑LoRA）再到误差回收的递归学习（Stable Video Infinity），强调在保持质量的前提下降低 FLOPs 与显存占用。  
> 3. **鲁棒性与防御并行升级**：对抗迁移（SegTrans）与知识蒸馏防御（ASVP）同台竞技，显示在生成式、恢复式、色彩化等任务上防护已不再是单一手段，而是多维度的特征‑空间扰动、感知‑约束、Entropy‑过滤等组合。  
> 4. **跨模态检索和多媒体推荐进入 “标签‑大语言模型驱动” 时代**（TEMA‑LLM），体现大语言模型的语义抽取能力在视觉搜索、序列推荐等传统 CV 场景的渗透。  
> 5. **真实世界应用数据集快速丰沛**：从农业时间序列、动物行为、HDR‑UGC、森林树种，到医疗 VQA 隐私、工具理解基准（PhysToolBench），为评估新模型提供更具挑战性的真实分布。  

---

## 二、代表性工作深度解读  

| 篇号 | 题目 | 核心贡献 & 方法亮点 | 适用任务 / 场景 |
|------|------|----------------------|----------------|
| **2** | **PHyCLIP: ℓ₁‑Product of Hyperbolic Factors** | 在多个双曲空间因子上使用 ℓ₁‑乘积度量，实现概念层级（树形）与跨类别组合（布尔代数）统一表征；在零样本分类、层级分类等任务上显著领先单一空间基线。 | 视觉‑语言检索、层级/组合语义推理 |
| **3** | **SegTrans: Transferable Adversarial Examples for Segmentation Models** | 将输入划分为局部区域并重映射语义，生成多样化增强样本用于扰动优化；实现跨模型迁移成功率提升 8.55% 且计算开销下降 2×。 | 语义分割安全评估、对抗鲁棒性 |
| **4** | **Defense against Unauthorized Distillation in Image Restoration via Feature Space Perturbation** | 提出 Adaptive Singular Value Perturbation (ASVP)，在教师特征图的奇异值上注入高频扰动，削弱学生的蒸馏学习，PSNR 降低至 4 dB，且对教师输出几乎无损。 | 超分辨、去雾、低光等图像恢复模型版权保护 |
| **5** | **RO‑Bench: Large‑scale robustness evaluation of MLLMs with text‑driven counterfactual videos** | 首个针对视频 MLLM 的 OOD 基准，系统编辑 Style / Object / Background 并构造 4 类对抗视频；展示现有 8 种模型在该基准上性能大幅下降，且使用对抗数据微调可提升 21.73% 的鲁棒性。 | 视频理解、跨模态大模型评估 |
| **6** | **Denoised Diffusion for Object‑Focused Image Augmentation** | 先分割动物，再利用扩散模型对分割对象进行噪声‑引导合成，实现针对农业无人机的域‑特定数据增强；实验表明目标检测 mAP 提升显著。 | 农业动物监测、数据稀缺场景的数据增广 |
| **7** | **Unleashing Perception‑Time Scaling to Multimodal Reasoning Models** | 引入 Perception‑Time Scaling (PTS) 让 LVLM 在推理阶段采用递归感知子任务；在新设基准 DisTANCE 上将高精度率从 8% 提至 64.7%。 | 多模态推理、视觉测量任务 |
| **8** | **mmJoints: Expanding Joint Representations Beyond (x,y,z) in mmWave‑Based 3D Pose Estimation** | 为每个关节输出感知概率与位置可靠性两项描述子，显著提升姿态估计（误差 < 4.2%）并在后续手势/活动识别上提升 16%。 | mmWave 低功耗姿态感知、智慧建筑、人机交互 |
| **9** | **MIRAGE: Runtime Scheduling for Multi‑Vector Image Retrieval with Hierarchical Decomposition** | 采用多层次划分与跨层相似度一致性约束，自动调参实现检索准确率提升并将计算量削减 3.5×。 | 多向量图像检索、RAG（检索增强生成）系统 |
| **10** | **HandEval: Taking the First Step Towards Hand Quality Evaluation in Generated Images** | 构建 HandPair（48k 手部高/低质量对）与 HandEval 手部质量评估模型（基于 MLLM + 关键点先验），在多种 T2I 生成图上与人类评分高度吻合。 | 文本‑图像生成质量控制、AIGC 检测 |
| **11** | **Uncolorable Examples: Preventing Unauthorized AI Colorization via Perception‑Aware Chroma‑Restrictive Perturbation** | PAChroma 通过拉普拉斯滤波与多变换优化，使灰度图在保持不可感知的前提下失去可靠的上色信息；在 ImageNet/Danbooru 上显著降低色彩化 PSNR。 | 版权保护、漫画/老电影防止非法上色 |
| **12** | **Speculative Jacobi‑Denoising Decoding for Accelerating Autoregressive Text‑to‑image Generation** | 将去噪过程嵌入 Jacobi 迭代，实现并行 token 生成；通过概率接受判据在保持视觉质量的同时显著减少前向次数。 | 自回归 T2I 加速、实时生成 |
| **13** | **On Epistemic Uncertainty of Visual Tokens for Object Hallucinations in Large Vision‑Language Models** | 通过对 VE 前层 adversarial perturbation 识别高不确定性 token，并在中层自注意力中 mask 掉，显著降低 hallucination 率，可与其他校正技术叠加。 | LVLM 可信度提升、医学 VQA |
| **14** | **Towards Better & Faster Autoregressive Image Generation: From the Perspective of Entropy** | 动态温度调节 + Entropy‑aware 采样规则，使 AR 生成在 mask‑based 与 scale‑wise 模型上均提升质量并将采样成本压至 85%。 | 高效图像生成、AR 采样策略研究 |
| **15** | **Exploring Single Domain Generalization of LiDAR‑based Semantic Segmentation under Imperfect Labels** | 首次提出 DGLSS‑NL 任务，并用 DuNe 双视图框架（强‑弱分支 + 置信过滤）在 3 大 LiDAR 数据集上取得 56.86%‑42.28%‑52.58% mIoU（10% 对称噪声）。 | 自动驾驶 LiDAR 语义分割、跨域鲁棒性 |
| **16** | **Lesion‑Aware Post‑Training of Latent Diffusion Models for Synthesizing Diffusion MRI from CT Perfusion** | 通过病灶‑感知像素空间目标（DWI / ADC）做后训练，使 LDM 在生成脑部 CT‑to‑MRI 时保持病灶解剖细节，整体 SSIM/PSNR 超过同类方法。 | 医学图像跨模态合成、急性中风诊断 |
| **17** | **Visual Anomaly Detection for Reliable Robotic Implantation of Flexible Microelectrode Array** | 基于 ViT 的渐进粒度补丁特征抽取与信噪比过滤，实现四个检查点的实时异常检测，保障微电极植入安全。 | 医疗机器人、微创植入监控 |
| **18** | **MambaH‑Fit: Rethinking Hyper‑surface Fitting‑based Point Cloud Normal Estimation via State Space Modelling** | 在局部 Patch 上使用 PSSM（基于 Mamba SSM）并加入层级特征融合 (AHFF)，在多个点云基准上实现法向误差最小化 12.5%。 | 3D 重建、点云前处理 |
| **19** | **GL‑DT: Multi‑UAV Detection and Tracking with Global‑Local Integration** | 通过 STFF 融合时空特征并采用全局‑局部协同检测 + JPTrack 跟踪，显著降低 ID‑switch 与碎片化，实时保持 30 FPS。 | UAV 多目标跟踪、航空监视 |
| **20** | **Dense2MoE: Restructuring Diffusion Transformer to MoE for Efficient Text‑to‑Image Generation** | 将 DiT 中的 FFN 替换为 MoE (62.5% 参数激活率) 并引入 MoB 块激活选择；通过多步蒸馏保持原有质量，显著降低推理 FLOPs。 | 大规模扩散生成加速、模型压缩 |
| **21** | **A Novel Multi‑branch ConvNeXt Architecture for Identifying Subtle Pathological Features in CT Scans** | 三分支 (GAP / GMP / Attention‑Weighted Pooling) + 两阶段迁移学习，在 COVID‑19 CT 上实现 0.9937 ROC‑AUC，显著领先现有方法。 | 医疗 CT 病灶检测、细粒度疾病筛查 |
| **22** | **Synthetic Object Compositions for Scalable and Accurate Learning in Detection, Segmentation, and Grounding** | 通过几何布局 & 生成式调和实现高质量 3D 合成对象；在 100k 合成图上即可超越 20M 真实标注的 LVIS、GRIT；并提供可控的类内 Referring 基准。 | 大规模稀缺标注任务、视觉 grounding |
| **23** | **MSDM: Generating Task‑Specific Pathology Images with a Multimodal Conditioned Diffusion Model for Cell and Nuclei Segmentation** | 多模态 Diffusion (形态图 + RGB + BERT 文字) 通过多头交叉注意力生成精准细胞图‑掩码对；加入生成样本后分割 mIoU 对柱状细胞提升显著。 | 病理细胞/核分割数据增强 |
| **24** | **Polar Separable Transform (PSepT) for Efficient Orthogonal Rotation‑Invariant Image Representation** | 将
