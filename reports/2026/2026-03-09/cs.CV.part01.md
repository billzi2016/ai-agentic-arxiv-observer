# 2026-03-09 · cs.CV · Part 1/1

> 论文数：138 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑03‑09 cs.CV 每日研究动态报告**  
（共 138 篇论文，约 26000 字；以下报告在保证真实性的前提下，对每一篇的核心贡献、方法特征、实验任务与结果进行梳理与归纳，力求信息密度高、结构清晰、面向非专业读者的科普解释）

---

## 1️⃣ 总览

本日的 arXiv 投稿呈现出 **四大宏观趋势**：

| 趋势 | 关键关键词 | 代表性论文（数量） |
|------|------------|-------------------|
| **A. 多模态统一表示 & 自动驾驶** | CLIP、对齐张量、跨传感器融合、雷达‑LiDAR、VLA、OOD 检测 | 1、9、38、45、96、17、96 |
| **B. Vision‑Language Model（VLM）评估与增强** | 微妙比较推理、提示工程、概念‑贝叶斯、Zero‑Shot、解释性、对齐** | 2、6、14、20、21、22、24、30、31、34、36、39、41、45、54、56、58、62、66、74、79、94、98 |
| **C. 医学影像 & 跨模态监督** | 病理‑转录组、结构‑进度‑扩散、空间‑光谱融合、CT‑生成、血管中心线、手术导航 | 3、4、53、55、61、63、64、71、80、84、89、108 |
| **D. 高效模型、压缩与蒸馏** | MLP 剪枝、稀疏注意、张量‑蒸馏、单步扩散、参数‑友好 LoRA、Sparse‑3D‑GS | 37、43、44、46、47、51、57、70、71、85、92、101、104、108、119、124、125、126 |

> **科普解释**  
> - *多模态统一表示*：把图像、点云、文本、雷达等不同感官的信号投射到同一个向量空间，机器可以同时比较它们的相似度，像人类在“听到雷达声后还能看见 LiDAR 图”一样。  
> - *VLM*：将视觉特征与大语言模型的文字理解相结合，能实现“一图说话”“图中找差异”等高级任务，但仍受限于提示（prompt）设计与细粒度推理。  
> - *医学跨模态*：把组织形态（显微图）和基因表达（转录组）绑定，从而让 AI 同时懂“这张图看起来像癌细胞”和“它对应的基因是高表达 A”。  
> - *高效模型*：在算力受限的移动端、无人机或实时车载系统中，需要把大模型“瘦身”，比如只调节 MLP 部分、用稀疏 attention、把 3D 高斯点压成更少的参数。

下面分别对每个热点方向展开，先 **概括共性**，再 **逐篇点出差异与亮点**，最后给出 **新颖方法** 与 **未来趋势**。

---

## 2️⃣ 热点方向细分与代表性工作

### 🔹 2.1 多模态统一表示 & 自动驾驶

| 论文 | 核心贡献 | 方法特点 | 实验任务 |
|------|----------|----------|----------|
| **[1] Toward Unified Multimodal Representation Learning for Autonomous Driving** | 将 CLIP‑style 对齐扩展为 **多模态张量对齐**（图像‑文本‑点云三元组） | 提出 **Contrastive Tensor Pre‑training (CTP)**：利用 3‑维相似度张量代替两两余弦相似度；张量损失 (tensor loss) 同时优化所有模态 | (i) 3D Encoder 与 CLIP 对齐；(ii) 从零开始预训练全部模态 |
| **[9] RLPR: Radar‑to‑LiDAR Place Recognition** | 首次实现 **雷达到 LiDAR 的跨模态定位**，兼容单芯片、4D 多线雷达 | 双流网络抽取结构特征 → **Two‑Stage Asymmetric Cross‑Modal Alignment (TACMA)** 用雷达分支做锚点引导 LiDAR 对齐 | 四大雷达数据集，零样本迁移表现 SOTA |
| **[38] SAMoE‑VLA** | 为 **Vision‑Language‑Action (VLA)** 设计场景自适应 **Mixture‑of‑Experts**，路由信号来源于 **BEV 场景图** 而非 token | 通过 BEV 特征决定专家权重，保证场景级决策而不是局部 token；加入 **Conditional Cross‑Modal Causal Attention** | nuScenes 开环规划、LangAuto 闭环基准，参数更少、鲁棒性提升 |
| **[45] ALOOD** | 将 **语言向量** 融入 LiDAR 检测，实现 **OOD（未知类别）检测** 的零-shot 分类 | 对齐检测器特征到 CLIP 语义空间 → 用语言描述未知类进行判别 | nuScenes OOD 基准，显著提升检测安全性 |
| **[96] FOMO‑3D** | 将 **大型视觉基础模型 (OWL‑v2、Metric3D)** 引入 **长尾 3D 检测** | 双阶段：LiDAR proposal + **相机‑OWL‑v2 融合**，注意力聚焦在稀有类别特征 | 实车数据集长尾类别 AP 大幅提升 |
| **[17] AutoReg3D** | 将 **3D 目标检测** 视作 **自回归序列生成**，不再使用 anchor/NMS | 从近到远的顺序生成，每个目标由 **离散 token 序列** 表示（中心、尺寸、姿态、速度、类别） | nuScenes 上与传统 anchor‑based 检测等效或更好，开启语言模型在 3D 检测中的迁移 |
| **[55] DynamicVGGT** | 将 **静态 3D 重建 (VGGT)** 扩展为 **4D 动态场景**，预测点云随时间的运动 | 同时预测当前与未来点图 + **Motion‑aware Temporal Attention (MTA)** + **动态 3D 高斯 splatting** | 自动驾驶数据集，显著提升运动部件的几何误差 |

**共性**：  
- **跨模态对齐**均采用 **对比学习** 或 **特征映射到共享语义空间**（CLIP / OWL‑v2）。  
- **张量/序列化** 的思路让多模态之间的关系不再是两两比较，而是一次性在 **高阶结构** 中统一优化。  
- 大多数工作都在 **零样本 / 零标注** 场景下评估，强调 **通用性** 与 **实时性**（如 SAMoE‑VLA 只用几 MB 参数即可运行）。

**差异亮点**：  
- **CTP** 引入 **三元张量损失**，解决了 pairwise 对齐导致的 **模态不一致** 问题；  
- **RLPR** 通过 **不对称对齐**（雷达→LiDAR）利用雷达稀缺但抗天气的优势；  
- **SAMoE‑VLA** 将 **MoE** 路由从 token‑level 迁移到 **场景‑level**，显著提升安全关键决策的鲁棒性；  
- **ALOOD** 把 **语言向量** 直接当作 OOD 判别器，打开了 **语言‑驱动的异常检测** 新方向；  
- **AutoReg3D** 将检测任务完全转为 **序列生成**，使得后续可以直接套用 **大语言模型的强化学习**（GRPO）技巧；  
- **DynamicVGGT** 的 **Motion‑aware Temporal Attention** 把时间信息显式建模，从而在 **4D 重建** 中保持几何一致性。

---

### 🔹 2.2 Vision‑Language Model（VLM）评估、提示工程与安全对齐

| 论文 | 关注点 | 方法亮点 | 关键实验 |
|------|--------|----------|----------|
| **[2] VLM‑SubtleBench** | **细粒度比较推理**（属性、状态、情绪等 10 类） | 收集 **工业/航空/医学** 细微差异图像对 + 细粒度问答 | 多家 VLM 在 10 类上均显著低于人类，定位具体短板 |
| **[6] Beyond Heuristic Prompting: A Concept‑Guided Bayesian Framework** | 用 **概念** 作为隐藏变量进行 **Zero‑Shot** 分类 | **概念生成 LLM → DPP 多样性** + **自适应软截断 likelihood** | 在 7 大公开数据集上均超越 SOTA 提示工程 |
| **[14] VisualAD** | **语言‑Free zero‑shot 异常检测** | 两个可学习 token（normal/abnormal）嵌入 ViT，**Spatial‑Aware Cross‑Attention** + **Self‑Alignment Function** | 13 大基准 (+5%~10% 相对增益) |
| **[20] ViSA‑Enhanced Aerial VLN** | 解决 **航拍视觉‑语言导航** 中空间推理不足 | 三阶段协同结构，**结构化视觉提示** 直接在图像平面上推理 | CityNav 成功率提升 70.3% |
| **[21] It's Time to Get It Right: Analog Clock Reading** | 诊断 VLM 在 **时空推理**（读时钟）上的缺陷 | 新数据集 **TickTockVQA** + **Swap‑DPO** 微调 | 读取准确率提升至近 90% |
| **[22] Missing No More** | **红外‑可见融合** 在 **缺失 IR** 场景 | **共享卷积字典 + VIS‑Guided IR 推断**，利用 LLM 做语义先验 | 视觉质量 & 检测性能双提升 |
| **[24] Not Like Transformers: Mamba‑Dance** | 用 **Mamba**（状态空间模型）代替 Transformer 进行 **舞蹈生成** | 两阶段扩散 + **Gaussian beat 表示** 引导节拍 | AIST++、FineDance 上长序列舞蹈质量领先 |
| **[30] SkyLink** | 用 **LVLM** 为 **跨视角 UAV 定位** 进行 **重排** | **关系感知损失** + 大模型跨视图语义匹配 | 多基准检索精度显著提升 |
| **[31] Evaluating Generative Models via One‑Dimensional Code Distributions** | 用 **离散 token 直方图** 替代 FID 评估指标 | **Codebook Histogram Distance** + **Code Mixture Model Score** | 在 62‑种视觉形态上相关性最高 |
| **[34] From Reactive to Map‑Based AI** | 将 **LLM‑驱动导航** 从 “reactive” 迁移到 **map‑based** 记忆系统 | LoRA‑微调 Llama‑2 → **语义区推理** + TSP 规划 | AI2‑THOR 中 SR、SPL 均提升 |
| **[36] TrianguLang** | **姿势‑自由 3D 定位**（文字 → 3D点） | **Geometry‑Aware Semantic Attention** 无需相机标定 | ScanNet++、uCO3D 上 1‑帧 57 ms |
| **[39] Foley‑Flow** | **视频‑音频协同** 生成 **同步音轨** | **Masked Audio‑Visual 对齐** + **动态条件流** | 多项音视频基准显著优于对比 |
| **[44] MERLIN** | **电磁信号** 跨模态 LLM 框架 | 100k EM‑text 对齐数据 + **EM‑Bench** 基准 + **低 SNR 稳健训练** | EM‑任务 SOTA |
| **[47] MM‑TS** | **多模态对比学习的温度/边距调度**，解决长尾分布 | **局部温度 + Margin 统一** | Flickr30K、MSCOCO、EPIC‑KITCHENS‑100、YouCook2 均提升 |
| **[58] Prototype‑Guided Concept Erasure** | 删除 **宽泛不良概念**（如 “violent”） | **概念原型聚类** → 负向条件 | 在多基准上保留图像质量的同时更彻底地抹除概念 |
| **[66] Local‑Global Prompt Learning via Sparse Optimal Transport** | **稀疏最优传输** 为 **类‑局部 Prompt** 分配唯一视觉区域 | **共享稀疏 Patch 支持** 防止 prompt 重叠 | 16‑shot ViT‑B/16 上 85.1% 准确率 + OOD AUC 94.2% |
| **[74] Can Vision‑Language Models Solve the Shell Game?** | 检测 VLM 对 **同形对象随时间追踪** 能力 | **SGCoT** 生成显式轨迹链作为中间状态 | Gemini‑3‑Pro 由 17% → >90% 解决率 |
| **[79] Reading ≠ Seeing** | 评估 VLM 对 **字体、排版** 的感知差距 | 26 种字体、4 种脚本、三层难
