# 2024-12-10 · cs.CV · Part 1/1

> 论文数：124 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑12‑10 cs.CV 研究动态报告  

**概览**  
本日共收录 124 篇计算机视觉（cs.CV）论文，涉及**视频理解、视觉‑语言多模态、事件相机、扩散模型与图像恢复、模型压缩与高效推理、3D 重建与渲染、医学影像、图像安全与版权保护、数据集与基准、以及面向实际应用的专项任务**等多个热点。下面按照研究方向进行归类、梳理共性并逐篇指出创新点、方法特点、实验场景与主要结果，帮助非专业读者快速捕捉当日核心趋势。

---

## 1️⃣ 热点方向概览  

| 方向 | 代表性论文（编号） | 核心关键词 |
|------|-------------------|------------|
| 视频行为检测 & 时空定位 | 1、18、36、63 | Mean‑Teacher、DoP 时序一致性、Multi‑Scale Contrastive、Hybrid Temporal Relation、Mamba‑enhanced Few‑Shot Action |
| 视频‑语言（V‑L）与跨模态学习 | 2、7、12、14、20、34、86、87、101 | Prompt Ensemble、DiffCLIP、跨模态检索、Process‑of‑Elimination、ULAO、Attention‑Head Purification、RoboTron‑Drive、SAT |
| 事件相机与事件流表示 | 3、46、115 | Self‑Supervised EvRepSL、Gaussian Splatting、低延迟流媒体 |
| 扩散模型与图像恢复/超分 | 11、15、16、32、33、68、70、71、74、94、105、106 | FRE 重构误差、Restoration‑Prior‑Enhancement、Human‑Perception Priors、Mamba‑Pixel‑Interaction、Echo‑Upsampler、FireFlow、Low‑Light‑Joint‑Unrolling、ReCap、MobileVD、Gaussian Avatar、Fast Texture |
| 模型压缩、加速与轻量化 | 6、21、22、30、57、78、84、97 | Test‑time Pruning + Distillation、Fast Occupancy Net、3A‑YOLO、CrackESS (YOLO v8 + SAM LoRA)、Data‑Free Quantization、Group‑Training for 3D‑GS、Procedural‑GS、LoRA3D |
| 3D 重建、渲染与可视化 | 46、53、64、78、84、94、105、109、112、121 | Event‑to‑Video Gaussian Splatting、Photometric‑Stereo Large Reconstruction、Residual Densification、Group‑Training, Procedural Buildings, Gaussian Avatar, Make‑A‑Texture, 360‑Video Novel‑View, UniReal, Diffusion‑Attention Warping |
| 医学影像与临床决策 | 9、10、12、28、34、48、60、61、62、108、110 | 皮肤病灶跟踪、癌症多模态预后、MedCLIP 报告生成、Iris PAD、Domain‑Generalization、FaceX XAI、Plant‑Disease ACE、Radar OD Detection、DeepFake Detection Bias, BiMediX2, PETAL‑face |
| 图像安全、版权与后门 | 8、39、40、41、43、44、67、82、102 | StyleMark 水印、Semantic Backdoor、Camouflaged Patch、DeepFake Identity Recovery、Generative Victim Model、Adversarial PAD,  SR‑Backdoor、TraSCE、3DTrajMaster |
| 数据集、基准与评测方法 | 13、24、45、73、79、81、90、95、114、122、123、124 | MIT‑10M、ECVA、Taylor OE、Reverse Distillation AD、ViewDelta、OmniDocBench、GEXIA、Ultrasound Retrieval、3DSRBench、Evaluation Agent、PASTA、CAP |
| 任务特化（农业、体育、工业等） | 17、23、25、26、27、29、31、33、36、38、55、58、59、65、66、71、75、76、85、89、93、98、100、111、115、117、118、119、120、127 | Judo Phase Classification、Rice‑Leaf Disease, Tactile Map, High‑Order Degradation RS, Fine‑grained T2I, Facial Colorization, Taylor‑Outlier Exposure, Motion‑Aware Contrastive SGG, Driving with Language, CAD Symbol Spotting, USV Tracking, Audio‑Visual Recommendation, Unknown‑aware Multi‑label OOD, Virtual‑Env 3D‑Det, Relighting, Multimodal Retrieval, Manga Generation, FiVA Visual Attribute, World‑Inconsistency SimVS, Scalable Text‑Video, Motion‑by‑Query, PortraitTalk, Fast Autoregressive Video Diffusion, Edge‑Device Streaming, NeuralMDC, Power‑Grid Mapping, Depth‑Aware DVPS, Voronoi‑Based TTA |

> **总体趋势**  
> 1. **时序一致性与对齐**：Video‑Action Detection (Stable Mean‑Teacher) 与 Multi‑Scale Contrastive (MSCL) 通过显式的时序约束提升时空定位，显示出在高噪声标注环境下“伪标签‑闭环学习”仍是主流。  
> 2. **Prompt 与 Ensembling 继续在 V‑L 中发力**：Group‑wise Prompt Ensemble (GPE) 与 Prompt‑Head Purification 对 CLIP 进行知识保留与适配，表明 **Prompt‑Level 多模态适配** 成为提升零样本与跨域迁移的关键手段。  
> 3. **扩散模型向“轻量‑高效”以及“可解释”方向跃进**：MobileVD、FireFlow、One‑step Hero‑SR、RAP‑SR 等通过剪枝、单步逆向或人类感知先验，实现 **毫秒级推理** 与 **频域/语义约束**，为移动端与工业级部署奠定基础。  
> 4. **自监督与跨模态对齐的融合**：EvRepSL、DiffCLIP、Multimodal Process‑of‑Elimination (MM‑PoE) 等把 **自监督对比学习** 与 **少量标注** 结合，使模型在缺标数据上仍保持竞争力。  
> 5. **安全/版权与可解释性并重**：StyleMark、Buster、CAPGen、DFREC、DDI‑Backdoor 等多维度（水印、后门、身份恢复、异常检测）方案相继出现，显示 **AI 生成内容治理** 正在从“事后检测”向“事前嵌入防护”转向。  
> 6. **大规模、多语言、多模态数据集的构建仍是支撑创新的根本**：MIT‑10M、ECVA、CSeg、360‑1M、MIT‑10M、OmniDocBench、GEXIA 等提供 **跨语言、跨任务、跨模态** 的标注框架，为“通用视觉”提供数据基础。  
> 7. **3D Gaussian Splatting 的生态化**：从基础的 Gaussian Splatting 到 Residual Densification、Group‑Training、Procedural‑GS、GASP、Make‑A‑Texture 等，形成 **高保真渲染 ↔ 高效训练 ↔ 可编辑流程** 的闭环。  

下面进入**代表性工作**、**新颖方法**以及**值得关注的趋势**的细化阐述。

---

## 2️⃣ 代表性工作及核心贡献（按方向分组）

### 🔹 视频行为检测 & 时空定位  
| 编号 | 题目 | 关键技术 | 实验/数据 |
|------|------|----------|-----------|
| **1** | *Stable Mean Teacher for Semi‑supervised Video Action Detection* | Teacher‑Student 框架 + **Error Recovery (EoR)** 模块学习学生错误 → 改进伪标签；**Difference of Pixels (DoP)** 强化时序一致性 | 在 **UCF101‑24** (+23.5 %)、**JHMDB21** (+16 %)、**AVA** (+3.3 %) 上显著超越全监督基线；10 %/20 % 标注数据下仍接近 100 % 标注模型 |
| **18** | *Multi‑Scale Contrastive Learning for Video Temporal Grounding* | 多层特征金字塔 + **跨尺度对比学习**（不需额外 augment） | 在长短视频时序定位基准上均实现 SOTA，提高局部‑全局语义对齐 |
| **36** | *Repetitive Action Counting with Hybrid Temporal Relation Modeling* | 双模态自注意力 + 随机矩阵 dropout + 多尺度矩阵融合 | MAE 降低 20 % (相较 TransRAC)；跨域计数表现稳健 |
| **63** | *Manta: Enhancing Mamba for Few‑Shot Action Recognition of Long Sub‑Sequence* | **Matryoshka Mamba**（内外双模块）+ **Hybrid Contrastive**（监督+无监督） | 在 **SSv2、Kinetics、UCF101、HMDB51** 达到新 SOTA ；尤其在长子序列上提升显著 |
| **43** | *A Generative Victim Model for Segmentation* | 用 **生成式网络** 替代传统 segmentation victim，实现跨模型攻击 | 攻击成功率高、迁移性强，为对抗攻击提供新思路 |

### 🔹 视觉‑语言（V‑L）大模型与跨模态适配  
| 编号 | 题目 | 亮点 |
|------|------|------|
| **2** | *Retaining and Enhancing Pre‑trained Knowledge in Vision‑Language Models with Prompt Ensembling* | **Group‑wise Prompt Ensemble (GPE)**：提示分组+Masked Attention + 辅助提示 → 在跨数据集零样本迁移上提升 10 %+ |
| **7** | *DiffCLIP: Few‑shot Language‑driven Multimodal Classifier* | **Mask Diffusion** 预训练 + 共享子空间映射 → 2‑shot 目标检测在遥感数据上提升 10.65 % |
| **12** | *Integrating MedCLIP and Cross‑Modal Fusion for Automatic Radiology Report Generation* | MedCLIP 同时作为视觉特征提取与检索器 → 在 IU‑Xray 上实现报告质量与临床一致性双提升 |
| **14** | *MM‑PoE: Multiple Choice
