# 2025-06-17 · cs.CV · Part 1/1

> 论文数：69 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑06‑17 **Computer Vision (cs.CV)** 当日研究动态报告  

**报告框架**  

1️⃣ **热点方向概览** – 通过对 69 篇论文的主题聚类，指出本日最活跃的研究板块。  
2️⃣ **代表性工作及核心贡献** – 按方向逐篇列出每篇论文的任务、方法亮点、实验对象或应用场景，兼顾非专业读者的可理解性。  
3️⃣ **新颖方法与技术突破** – 汇总跨方向的创新点（如新型网络结构、训练范式、评估基准等），并解释其技术原理。  
4️⃣ **值得关注的趋势与未来展望** – 基于当日成果，提出对整个视觉社区的潜在影响和研究走向的预测。  

> **注**：所有专有名词、模型、数据集、方法名称均保留原英文词形，未出现的内容一律不做推断。

---

## 1️⃣ 热点方向概览

| 序号 | 方向 | 涉及论文（标题） |
|------|------|-------------------|
| **A. 大语言模型 / 多模态视觉语言（LLM / VLM）** | 1、4、5、21、34、38、50、59、60、63、68 | Image Segmentation with LLMs、Interpreting Biomedical VLMs、RadFabric、EVA02‑AT、Dense360、SIRI‑Bench、ASCD、CDP、DET​ONATE、PALETTE |
| **B. 高效生成与扩散模型** | 7、40、45、57、27、28、65、63 | VideoMAR、DiffRWKVIR、Align Your Flow、Cost‑Aware Routing、Factored CFG、Causally‑Steered Diffusion、Frequency‑Calibrated MIA、DET​ONATE |
| **C. 细粒度/专用视觉任务** | 2、3、6、8、9、11、12、13、14、16、18、22、23、24、25、26、30、31、32、33、36、41、42、44、46、48、51、52、54、55、56、58、62、66、67、69 | FADPNet、KDMOS、SceneAware、PMIN、One‑Shot NAS、Ego‑HOIBench、HRGS、UniSpace‑3D、Cross‑Modal Geometric Hierarchy Fusion、Stationary Incident Detection、Leader360V、HydroChronos、DGG‑XNet、Discrete JEPA、DepthSeg、GrFormer、RVHM2D、MoTE、IG‑augmented KD、Radiology VQA、SpeechRefer、DreamLight、Risk Estimation of Knee OA、PoseGRAF、Unsupervised Imaging Inverse Problems、3DGS‑IEval‑15K、FocalClick‑XL、YOLOv11‑RGBT、DiFuse‑Net、Active InSAR Monitoring、SyncTalk++、Scaling Laws for Geospatial FMs、Active View Selection、Vision Transformers for Jet Classification、Vision‑Based Tactile Compliance、Hyper‑Local Deformable Transformers |
| **D. 数据/基准/评测** | 1、18、34、38、48、55、58、62、68、69 | Survey on LLM‑augmented segmentation、Leader360V、Dense360、SIRI‑Bench、3DGS‑IEval‑15K、Active InSAR Monitoring、PhilEO scaling study、Active View Selection、PALETTE、Fine‑Scale Soil Mapping (MISO) |
| **E. 可解释/可靠/安全** | 4、5、23、41、42、59、63、65、70 | BiomedCLIP interpretation、RadFabric reasoning, DGG‑XNet with Grad‑CAM、DreamLight relighting, OA risk estimation, ASCD attention steering, DET​ONATE alignment benchmark, Frequency‑Calibrated MIA, Quark‑Gluon jet classification (interpretability) |
| **F. 模型压缩/知识蒸馏** | 3、31、32、49、57、60 | KDMOS knowledge distillation, MoTE ternary MoE, IG‑augmented KD, DDS‑NAS dynamic hard‑example NAS, Cost‑Aware Routing, Causal Diffusion Policy |

> **总体观察**：本日的论文呈现出 **“大语言模型+视觉”**、**“高效扩散生成”** 与 **“任务专用细化”** 三大热点，且在 **数据/基准**、**可解释性**、**模型压缩** 方面都有显著进展，表明视觉社区正从“规模化”向“可控化、可靠化、任务化”转型。

---

## 2️⃣ 代表性工作及核心贡献（按方向逐篇展开）

### A. 大语言模型 / 多模态视觉语言（LLM / VLM）

| # | 论文标题 | 任务 & 场景 | 方法关键点 | 实验/结果亮点 |
|---|----------|------------|----------|---------------|
| 1 | **Image Segmentation with Large Language Models: A Survey …** | 综述 LLM 与图像分割的结合，聚焦智能交通系统（ITS） | - 分类了基于 **prompting 机制** 与 **核心网络结构** 的方法 <br> - 对实时性、可靠性等安全关键问题提出“可解释·以人为本”的展望 | 为 ITS 中的 **道路场景分割** 指明了技术路径，明确挑战（实时推理、安全关键） |
| 4 | **Interpreting Biomedical VLMs on High‑Imbalance Out‑of‑Distributions: …** | 评估 BiomedCLIP 在放射学多标签任务（IU‑Xray）中的表现 | - 零‑shot、全微调、线性探针三种评估 <br> - 使用 Grad‑CAM 与放射科医生标注进行对比 | 零‑shot时模型严重过预测，微调后显著提升对疾病类别的区分，强调 **高不平衡 OOD** 场景下的调优必要性 |
| 5 | **RadFabric: Agentic AI System with Reasoning Capability for Radiology** | 胸部 X‑光（CXR）全流程诊断，强调跨模态推理和可解释性 | - **Model Context Protocol (MCP)** 实现模块化 <br> - 多 Agent（病灶检测、解剖映射、推理）协同 <br> - 融合 **跨模态特征对齐 + 偏好驱动推理** | 骨折检测 **准确率 1.000**，整体诊断准确率 **0.799**（远高于传统系统 0.229–0.527） |
| 21 | **EVA02‑AT: Egocentric Video‑Language Understanding …** | egocentric 视频‑语言检索（Ego4D、EPIC‑Kitchens‑100、Charades‑Ego） | - 单阶段预训练将 CLIP‑based EVA02 转为视频编码器 <br> - **空间‑时间 Rotary Positional Embedding** + **Joint Attention** <br> - 新的 **Symmetric Multi‑Similarity (SMS) loss** 强化正负样本对齐 | 零 shot 与微调均刷新 SOTA，参数更少，展示 **大模型在 egocentric 场景** 的高效迁移能力 |
| 34 | **Dense360: Dense Understanding from Omnidirectional Panoramas** | 让 MLLM 能够处理 **360° 全景图像** 的密集描述与定位 | - 收集 **160K** 全景图 + **5M** 实体级描述等 <br> - 提出 **ERP‑RoPE** 位置编码，解决经纬度不均匀信息密度 <br> - 建立 **Dense360‑Bench** 评估全景 caption & grounding | 为 **全景视觉‑语言** 研究提供首个大规模数据与基准，开启 “从视角到全景” 的新方向 |
| 38 | **SIRI‑Bench: Challenging VLMs' Spatial Intelligence** | 通过 3D 场景的 **结构化空间推理** 检验 VLM 的空间智能 | - 生成 9,000 条 **视频‑问答**（3D 场景 + 结构推理） <br> - 使用 **LLM 代理自动构建 3D 场景** <br> - 评测显示现有 VLM 在结构空间推理上仍大幅落后 | 为 **空间推理基准** 填补空白，激励 VLM 向 “结构化空间理解” 演进 |
| 50 | **Recognition through Reasoning: Reinforcing Image Geo‑localization with LVLMs** | 图像地理定位（geo‑localization），强调 **基于视觉‑语言的推理** | - 构建 **MP16‑Reason** 多源社交媒体数据集 <br> - 提出 **GLOBE**（Group‑relative policy optimization）提升 **可解释的局部化评估 + 视觉线索推理** | 在多场景、跨视角下显著提升定位准确率，并输出可解释的推理过程 |
| 59 | **ASCD: Attention‑Steerable Contrastive Decoding …** | 解决 **MLLM 幻觉（hallucination）**，提升生成可信度 | - 通过 **正向 steering（放大文本‑中心 head）** 与 **负向 steering（抑制关键视觉 token）** 直接在解码时调节交叉注意力 <br> - 无额外训练，适用于多种 MLLM 与解码方式 | 在 POPE、CHAIR、MMHal‑Bench 上 **降低幻觉率最高 38.2%**，且 VQA 效能提升 |
| 60 | **CDP: Towards Robust Autoregressive Visuomotor Policy Learning via Causal Diffusion** | 机器人视觉‑驱动的动作生成（动作扩散） | - **Causal Diffusion Policy**：在 diffusion 中加入历史动作序列，提升时序一致性 <br> - **KV‑cache** 缓存降低自动回归推理成本 | 在真实及模拟 2D/3D 操作任务上显著超越原始 Diffusion Policy，且对降质的视觉输入保持鲁棒 |
| 63 | **DET​ONATE: A Benchmark for Text‑to‑Image Alignment …** | 文本‑图像对齐安全与公平性评估（种族、性别、残障） | - 引入 **DPO‑Kernels**：混合 **Hybrid Loss**、**Kernelized Representations**（RBF/Polynomial/Wavelet） 与 **多样 divergence**（KL、Wasserstein、Rényi） <br> - 建立 **AQI（Alignment Quality Index）** 评估潜在偏见 | 为 **T2I 对齐** 提供首个大规模公平性基准，展示 **DPO‑Kernels** 可在不牺牲质量的前提下降低偏见 |
| 68 | **Hyper‑Local Deformable Transformers for Text Spotting on Historical Maps** | 传统地图上的文本检测与识别，挑战在于 **长文本、强旋转、复杂背景** | - **PALETTE** 引入 **超局部采样模块** 与 **超局部位置嵌入**，专注于文字边界点 & 字符局部特征 <br> - 利用 **SynthMap+** 合成数据提升训练多样性 | 在两套历史地图基准上明显领先 SOTA，已在 **David Rumsey** 庞大藏品上实现 1 亿+ 文本标注，可直接支撑历史地图检索系统 |

### B. 高效生成与扩散模型

| # | 论文标题 | 生成任务 | 方法创新 | 关键实验 |
|---|----------|----------|----------|----------|
| 7 | **VideoMAR: Autoregressive Video Generation with Continuous Tokens** | 视频生成（image‑to‑video） | - 结合 **temporal‑causality** 与 **spatial‑bi‑directionality** 的掩码自回归框架 <br> - **next‑frame diffusion loss**、**短‑至‑长 curriculum**、**空间‑渐进分辨率** 训练 <br> - **3D rotary embeddings** 支持时空外推 | 在 VBench‑I2V 上 **超越 Cosmos I2V**，参数仅 9.3% ，数据 0.5% ，GPU 0.2% |
| 40 | **Exploring Diffusion with Test‑Time Training on Efficient Image Restoration** | 图像恢复（超分辨、修补等） | - **Omni‑Scale 2D State
