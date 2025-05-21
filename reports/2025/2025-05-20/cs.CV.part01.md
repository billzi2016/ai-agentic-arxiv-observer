# 2025-05-20 · cs.CV · Part 1/1

> 论文数：93 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑05‑20 计算机视觉（cs.CV）每日研究动态报告  
**共 93 篇论文**（第 1/1 部分），涵盖 **多模态视觉语言模型（VLM）**, **3D 场景感知与重建**, **数据集/基准建设**, **高效训练与推理**, **医学与辅助技术**, **生成式模型与风格迁移**, **持续学习与自适应**, **新颖理论方法**等热点方向。以下报告按照主题对论文进行归类、共性概括，并逐篇阐述核心贡献、技术要点、实验设置与值得关注的趋势，力求让非专业读者也能快速把握每项工作的本质。

---

## Ⅰ. 多模态视觉语言模型（VLM）及其应用

### 1）核心共性  
- **任务扩展**：从传统的图文检索、描述，向 **指令跟随、像素级定位、视频理解、道德/文化对齐、鲁棒性提升** 等更细粒度、更真实世界的任务扩展。  
- **数据增益**：大量采用 **自动生成/蒸馏**的指令-响应对（如 Ground‑V、LoVR），或 **检索强化**（RA‑Touch、RAVENEA），显著降低标注成本。  
- **模型瘦身/加速**：通过 **Speculative Decoding（MSD）**、**GRAT**、**Video Compression Commander（VidCom2）**等训练‑free或轻量化技术，突破大模型推理瓶颈。  
- **安全与对齐**：**Hallucination‑Mitigation**、**MORALISE**、**RAVENEA**、**Vision‑ARFT**等工作系统性评估并改进模型在 **可信度、伦理、文化** 等维度的表现。  

### 2）代表性工作  

| 编号 | 题目 | 关键创新 | 任务/场景 | 实验亮点 |
|------|------|----------|-----------|----------|
| **[2] Ground‑V** | 通过知识蒸馏生成指令‑响应对、构建 **Ground‑V** 数据集 | 解决 “幻觉引用、复杂多对象、推理、层次、部件” 五大 grounding 挑战 | 像素级目标定位（RefCOCO/+/g、gRefCOCO） | gIoU 指标提升 4.4%‑7.9%，在 gRefCOCO 上 N‑Acc 83.3%（+20%） |
| **[7] Domain Adaptation of VLM for Soccer Video Understanding** | 大规模足球视频+LLM生成指令，**Curriculum Fine‑tuning** | 将通用 VLM 迁移至高专业化领域 | 足球视频 QA、动作分类 | 视觉 QA 提升 37.5% 相对；动作分类准确率 11.8%→63.5% |
| **[31] Unify Graph Learning with Text** | 将交互图转化为文本，利用 **LLM** 进行图结构推理 | 融合图结构信息与 LLM 语言模型，设计自监督图学习任务 | Session Search（AOL、Tiangong‑ST）| 通过图‑文本转换提升检索准确率 |
| **[40] Visual Agentic Reinforcement Fine‑Tuning** | **Visual‑ARFT** 让 LVLM 具备网页搜索、代码写作等工具使用能力 | 多模态工具调用、强化学习微调 | 多模态 Agentic Tool Bench（MAT）| MAT‑Coding F1 +18.6% / EM +13.0%；整体超 GPT‑4o |
| **[42] Mitigating Hallucination in LVLMs** | 两阶段优化注意力分布，使其与 **信息流** 对齐 | 通过识别核心注意力头并传播其偏好 | 多模态图像描述（3 个基准）| 幻觉率显著下降，提供可调保守度 |
| **[43] Speculative Decoding for MLLMs** | **MSD**：文本/视觉 token 分别草稿、双阶段训练 | 首次针对多模态输入的 **speculative decoding** | 大模型推理加速 | LLaVA‑1.5‑7B 加速 2.29×；13B 加速 2.46× |
| **[46] Vision‑Based Assistive Systems for the Visually Impaired** | 综述最新 **障碍检测、导航、交互** 技术 | 归纳硬件/软件趋势，指出实时性与跨模态融合的挑战 | 综述 | 为后续系统设计提供路线图 |
| **[47] RADAR** | 融合 **LLM 内部知识 + 外部检索** 生成放射报告 | 双源知识注入、分类对齐 | MIMIC‑CXR、CheXpert‑Plus、IU X‑ray | 在语言质量与临床准确度上均领先 SOTA |
| **[50] Breaking Down Video LLM Benchmarks** | 自动划分视频问答为 **LLM‑Answerable / Semantic / Temporal** 三类 | 揭示传统基准的 “语言先验” 与 “帧顺序不敏感” 弱点 | VBenchComp 数据集 | 为准确评估视频 LLM temporal reasoning 提供新基准 |
| **[57] Dual Data Alignment for AI‑Generated Image Detector** | 同时对 **像素 + 频域** 对齐，消除检测器对高频偏置 | 两阶段 DDA 训练、构建 DDA‑COCO、EvalGEN 测试集 | AI 生成图像检测 | 在 8 个真实场景基准上 +7.2% 召回 |
| **[58] Vision‑Language Modeling Meets Remote Sensing** | 综述 **对比学习、指令调优、文本生成** 三大类 RS‑VLM；系统化数据集/任务 | 明确遥感 VLM 从“通用视觉”到 “行业专化” 的迁移路径 | 综述 | 为遥感多模态模型的标准化提供框架 |
| **[59] DeepEyes** | **RL+主动感知** 让模型在推理时主动查询图像信息 | **无需预收集推理数据**，自发学会 “看图思考” | 多种视觉推理基准 | 超越 GPT‑4o、Claude‑3 等模型 |
| **[60] ViC‑Bench** | 首个 **自由式中间视觉状态**（Free‑style IVS）基准 | 评估模型在 **视觉‑交叉‑思考** 中的真实推理过程 | 4 大任务（迷宫、拼图、长程规划、计数）| 细粒度指标揭示 18/22 MLLM 在 VI‑CoT 上仍有显著提升空间 |
| **[61] TemRobBench** | 引入 **视觉 / 文本 时间不一致扰动** 测评 LMM 时间鲁棒性 | 提出 **PanoDPO** 双模态偏好学习 | 16 大 LMM | 显著提升对时间扰动的鲁棒性 |
| **[64] VisualQuality‑R1** | 将 **强化学习到排名（RL‑to‑Rank）** 用于 **无参考图像质量评估** | 通过 GRPO 生成多质量评分，利用 Thurstone 模型计算对比概率 | NR‑IQA 任务 | 超越现有判别式 NR‑IQA，且可生成自然语言质量描述 |
| **[65] RAVENEA** | 跨模态 **检索增强**（RAG）用于 **视觉文化理解** | 两大任务：cVQA、cIC；引入 11 396 条 Wikipedia 文档 | 多模型评估显示 +6%/ +11% 增益 | 揭露文化检索与 VLM 跨语言差异 |
| **[66] Enhancing Interpretability of Sparse Latent Representations** | 在 **变分稀疏编码（VSC）** 基础上加入 **类一致性损失** | 促使同类样本激活相同 latent 维度，提升解释性 | 视觉类实验 | 实现“全局 + 类局部”双层可解释结构 |
| **[71] Dynadiff** | **单阶段扩散** 从 **连续 fMRI** 直接生成图像 | 与传统多阶段、时间压缩方法相比，保留时序信息 | fMRI→图像重建 | 在语义指标上显著超越 SOTA |
| **[73] 3D Reconstruction from Sketches** | 三步流水线：**草图拼接 → CycleGAN 真实化 → MegaDepth 深度估计** | 首创从 **草图** 到 **3D 场景** 的端到端管线 | 斯蒂勒建筑库 | 虽然拼接对真实绘画泛化有限，但单草图→3D 表现仍可观 |
| **[76] VideoEval‑Pro** | **开放式（short‑answer）** 长视频问答基准，抛弃 MCQ 作弊 | 同时评估 **segment‑level** 与 **全片段** 理解 | 21 大模型评测 | 开放式答案下性能下降 >25%，提示现有 LVLM 在长期视频理解仍远未成熟 |
| **[78] Beyond Words: Multimodal LLM Knows When to Speak** | 将 **何时发言** 归结为 **密集response‑type 预测**，融合视频、音频、文本 | 提供 **MM‑When2Speak** 与细粒度对话数据 | 对话流畅度、沉默时机 | 3× 改进发言时机预测 |
| **[82] Visionary‑R1** | 仅用 **RL** 训练 VLM 产生 **caption→reason→answer** 三段式，抑制 “shortcut” | 273K 无 CoT 标注问答 | 多模态推理基准 | 超越 GPT‑4o、Claude‑3.5、Gemini‑1.5‑Pro |
| **[84] BAGEL** | **统一解码器**（decoder‑only）在 **文本‑图像‑视频‑网页** 四模态上 1‑T+ 预训练 | 释放 **跨模态推理、3D 操作、世界导航** 等新兴能力 | 大规模通用评测 | 超越所有公开 Open‑Source 统一模型 |
| **[85] GRAT** | **分组‑后‑稀疏注意**，在 **Diffusion Transformers** 中实现 **训练‑free** 加速 | 通过局部聚类让同组 query 共享 attendable key/value | 生成 8192×8192 超大图像 | 35.8× 加速，保持质量 |
| **[86] MORALISE** | **13 类道德主题**（基于 Turiel）+ 2‑层标注（话题/模态）构建 **MORALISE** 基准 | 评估模型的 **道德判断** 与 **规范归因** | 19 款 VLM（开源/闭源） | 仍有显著道德盲点 |
| **[87] Uncovering Cultural Representation Disparities** | 使用 **Country211** 数据集测评 VLM 对 **国家级文化** 识别的偏差 | 开放式、MCQ、跨语言、对抗式提示对比 | 多模型评测 | 揭露显著地区性能差异，提示训练数据分布不均 |
| **[90] ProgGen** | 将 **LLM/VLM** 用作 **程序代码**，从视觉帧推理 **状态 → 转移 → 渲染** | 可解释、可逆的 **视频预测** | PhyWorld、CartPole | 超越所有对比方法，还支持反事实推理 |
| **[91] MultiMAE Meets Earth Observation** | 多模态多任务 **Masked AutoEncoder** 同时重建光谱、海拔、分割等 | **Modality‑agnostic** 预训练 → 任意子模态 fine‑tune | 多 EO 分类/分割基准 | 超越专门单模态预训练模型 |
| **[92] EmoSign** | 首个 **ASL 情感/情绪** 标注数据集，提供情感标签与描述 | 基准模型（情感/情绪分类） | 200 条 ASL 视频 | 填补手语情感研究空白，开启跨模态情绪识别 |
| **[93] ViTA** | 在 **ViT** 中嵌入 **人工星形胶质细胞**（Artificial Astrocytes），提升解释性 | 通过模拟星形细胞的调制机制提升 Grad‑CAM 对齐度 | ClickMe 视觉注意基准 | 在所有 XAI 度量上均显著提升 |

### 3）趋势洞察
1. **指令/工具化**：从 **Ground‑V**、**MSD** 到 **Visual‑ARFT**，大模型正从“仅理解”转向“主动执行”——搜索、代码生成、工具调用等。”  
2. **对齐安全**：**Hallucination‑Mitigation、MORALISE、RAVENEA、RA‑Touch、Vision‑ARFT** 等工作共同构建 **可信 AI** 的评估体系，显示社区对伦理、文化公平的关注正在深化。  
3. **评估细化**：**LoVR、VBenchComp、VideoEval‑Pro、ViC‑Bench、TemRobBench** 等基准聚焦 **细粒度难点**（长视频、时序、跨模态、道德、文化），预示“宏观 ACC” 将逐步被 **结构化、多维度** 指标取代。  
4. **高效推理**：**Speculative Decoding、GRAT、VidCom2、Dual Precision Quant、FCD** 系列方法表明 **算力瓶颈** 正在被“模型内部结构优化 + 任务特化数据”双管齐下缓解。  
5. **融合外部知识**： **RADAR、RA‑Touch、RAVENEA、MORALISE** 等均通过 **检索、外部文献** 为 VLM 注入 **专域** 信息，体现 **检索增强 + 大模型** 将是主流组合方式。  

---

## Ⅱ. 3D 场景感知、重建与地图构建

### 1）技术共性
