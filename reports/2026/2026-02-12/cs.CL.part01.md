# 2026-02-12 · cs.CL · Part 1/1

> 论文数：50 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑02‑12 cs.CL 研究动态报告  
**总览**：本日共收录 50 篇来自计算语言学（cs.CL）的预印本，涵盖 **医疗健康、跨模态推理、模型训练与高效算力、可验证对齐与强化学习、评测基准与测度创新、语言变体与个性化、模型安全、资源与工具** 等八大热点方向。以下按照主题对研究趋势进行系统梳理，并对每篇论文的核心贡献、方法特点、实验场景与应用前景作完整呈现。

---

## 1. 医疗健康与临床辅助（7 篇）

| 论文 | 关键贡献 | 方法与实验 | 应用前景 |
|------|----------|------------|----------|
| **ADRD‑Bench: A Preliminary LLM Benchmark for Alzheimer’s Disease and Related Dementias** | 首个专注于阿尔茨海默及相关痴呆（ADRD）的 LLM 基准，提供统一问答（1,438 条）与护理情境问答（149 条）两大子集。 | 对 36 种前沿模型（开源通用、医学专用、闭源商业）进行零样本评估，报告准确率区间（0.63–0.93）并通过案例分析指出推理稳定性不足。 | 为医学领域 LLM 开发提供客观测评基准，推动模型在日常护理数据上的知识与推理提升。 |
| **Quantifying Hallucinations in Language Models on Medical Textbooks** | 系统量化医学教材问答中的幻觉率，首次使用闭源 zero‑shot 提示对 LLaMA‑70B‑Instruct 进行评估。 | 两阶段实验：① 在固定教材段落上测量 19.7% 幻觉率；② 多模型对比显示幻觉率与实用性评分呈显著负相关（ρ=‑0.71）。 | 明确指出当前 LLM 在医学场景仍不可直接用于临床，提供校准与审查的量化依据。 |
| **PatientHub: A Unified Framework for Patient Simulation** | 建立统一、模块化的患者角色模拟平台，统一数据、Prompt 与评测协议。 | 实现多种已有患者模拟方法的跨模型对比；扩展实现两种新模拟变体，展示框架的可插拔性与评估一致性。 | 为医疗教育、心理咨询训练提供可复现、可对标的仿真基准，降低新方法研发门槛。 |
| **LLM‑based Triplet Extraction from Financial Reports** | 通过本体驱动的代理指标（Ontology Conformance、Faithfulness）评估金融报告三元组抽取，规避缺失标注的困境。 | 对比手工本体 vs. 自动文档特定本体；提出正则+LLM‑as‑judge 的混合验证，将主语幻觉率从 65.2% 降至 1.6%。 | 为金融知识图谱构建提供高质量、可扩展的自动抽取流水线，降低人工标注成本。 |
| **Automatic Simplification of Common Vulnerabilities and Exposures Descriptions** | 首次探索使用 LLM 对 CVE 描述进行自动文本简化的可行性。 | 构建 40 条 CVE 简化测试集并通过两轮安全专家评审；结果显示 LLM 可提升可读性但易损失原意。 | 为安全行业非专业用户提供早期可读化技术方向，提示必须结合专家校验。 |
| **Do Large Language Models Adapt to Language Variation across Socioeconomic Status?** | 实证分析 LLM 在 Reddit 与 YouTube 上的 SES 语言风格适配能力。 | 四种 LLM 对 94 项社会语言特征进行生成‑原文对比，发现模型对高 SES 风格模仿较好，低 SES 适配仅有轻微趋势。 | 揭示 LLM 可能放大语言层级不平等，提醒在社交媒体模拟与社会实验中慎用。 |
| **Which Feedback Works for Whom? Differential Effects of LLM‑Generated Feedback Elements Across Learner Profiles** | 探索六类反馈要素对高中生学习效果的差异化影响，并将其与 Big‑Five 人格特质关联。 | 使用 GPT‑5 生成多元素反馈，321 名学生完成生物选择题学习实验，统计学习成绩与主观接受度。 | 为教育 LLM 设计提供“反馈元素‑人格”映射框架，推动个性化学习辅导系统研发。 |

**趋势解读**  
- **基准化**：ADRD‑Bench 与 PatientHub 把分散的医疗/护理评测统一为可复现的数据集，标志着 LLM 医疗评估进入系统化阶段。  
- **幻觉与安全**：Hallucination 量化实验表明，即使在高度结构化的教材上，主流 LLM 仍保持 20% 以上的错误率，提示后续必须在 **可验证推理** 与 **事实根植** 方向投入更多研究。  
- **语言公平**：对 SES 与语言变体的审视凸显模型在社会语言功能上的偏差，呼吁在大规模部署前进行更细粒度的公平评估。  

---

## 2. 跨模态推理、事实归因与可验证性（8 篇）

| 论文 | 关键贡献 | 方法亮点 | 实验与发现 |
|------|----------|----------|------------|
| **Multimodal Fact‑Level Attribution for Verifiable Reasoning (MuRGAt)** | 首个评测**事实层级**多模态归因的基准，要求模型对视频/音频等多源信息进行时间段级引用。 | 引入自动评估框架（高相关度→人工），并展示即便答案正确也常出现引用幻觉。 | 发现**推理深度↑**或**结构化归因强制↑**会导致准确率下降，显示内部推理与可验证归因之间的显著差距。 |
| **Thinking with Drafting: Optical Decompression via Logical Reconstruction (TwD)** | 将视觉推理视作“光学解压”，提出 **Drafting** 步骤：先用 DSL 生成可执行代码再进行视觉验证。 | 采用最小化 DSL 作为中间表示；在 **VisAlg** 基准上实现显著提升。 | 通过“代码草稿+视觉证明”闭环，显著降低视觉推理的幻觉率。 |
| **Visual Reasoning Benchmark (VRB)** | 汇聚 701 道来自非洲/印度小学考试的真实视觉题，测试 MLLM 在课堂级视觉推理上的表现。 | 采用未编辑的原始图片，强调 **“课堂真实”** 与 **“空间上限”**（fold、rotate）两大难点。 | 结果显示模型在计数/伸缩等静态任务上表现可接受，但在动态空间变换上出现 **“空间天花板”**。 |
| **ExStrucTiny: A Benchmark for Schema‑Variable Structured Information Extraction from Document Images** | 提出面向文档图像的 **可变模式** 信息抽取基准，统一 KEE、RE、VQA 任务。 | 通过手工+合成管线生成多样文档与可自定义 schema；评估模型在**schema 适配** 与 **答案定位** 上的薄弱环节。 | 开源数据集与评测脚本，帮助定位 VLM 在企业文档处理中的关键瓶颈。 |
| **WavBench: Benchmarking Reasoning, Colloquialism, and Paralinguistics for End‑to‑End Spoken Dialogue Models** | 首个兼顾推理、口语化、声学特征的端到端语音对话基准。 | 三子集：Pro（高难推理）、Basic（口语自然度）、Acoustic（声学细粒度）。 | 5 大模型在 **Acoustic** 子集表现仍大幅落后，表明 **语音‑LLM** 仍需突破声学感知与推理融合。 |
| **When Audio‑LLMs Don't Listen: A Cross‑Linguistic Study of Modality Arbitration** | 通过 57,602 条音频‑文本冲突样本（8 语言）测量 **模态仲裁** 行为，提出 **Text Dominance Ratio (TDR)**。 | 实验显示即使指令要求听音频，模型仍倾向于文本，且 TDR 与 **仲裁可访问性**（Transcript 可直接使用）高度相关。 | 结果提示未来音频‑LLM 必须提升 **音频路径的可利用性** 与 **跨模态推理** 能力。 |
| **Cross‑Modal Robustness Transfer (CMRT)** | 在 **端到端语音翻译** 场景中，将文本层面的形变对抗训练的鲁棒性迁移到语音层面，无需生成对抗语音数据。 | 采用 **Adversarial Text** 攻击生成形变，随后通过 **跨模态模型蒸馏** 在 ST 任务上提升 3+ BLEU。 | 为低资源、实时语音翻译提供 **无需昂贵对抗语音** 的鲁棒训练路径。 |
| **Moonshine v2: Ergodic Streaming Encoder ASR for Latency‑Critical Speech Applications** | 引入 **滑动窗口自注意** 的流式 Encoder，实现 **边缘设备** 上的低时延、低资源 ASR。 | 与全注意力模型在同等数据集上达成 **相当甚至更好** 的词错误率，同时在 A6000 上实现 6× 推理加速。 | 为实时转写、语音指令、现场翻译等 **边缘场景** 提供可商用的轻量化方案。 |

**共性与差异**  
- **共性**：所有工作均关注 **“从输入到答案的可验证路径”**（引用、代码草稿、时间段、模式匹配），强调 **可解释性** 与 **误差定位**。  
- **差异**：  
  - **数据形式**：MuRGAt（视频/音频） vs. VRB（纯视觉） vs. ExStrucTiny（文档图像） vs. WavBench（声学+语言）。  
  - **技术路线**：TwD 采用 **DSL 草稿** → 硬代码验证；MuRGAt 采用 **自动评估框架**；CMRT 通过 **跨模态鲁棒性迁移**；Moonshine v2 侧重 **流式低延迟**。  
  - **应用场景**：教育课堂（VRB） → 企业文档处理（ExStrucTiny） → 医疗/科研对话（WavBench） → 实时语音服务（Moonshine v2）。  

**趋势**：跨模态模型正从**单一感知**转向 **可验证多步骤推理**，并在 **时间/空间引用**、**代码草稿**、**声学对抗**等维度展开系统化基准建设。

---

## 3. 高效算力与模型训练新范式（7 篇）

| 论文 | 创新点 | 训练/推理机制 | 性能与可扩展性 |
|------|--------|----------------|----------------|
| **Pretraining A Large Language Model using Distributed GPUs: A Memory‑Efficient Decentralized Paradigm (SPES)** | **Sparse Expert Synchronization (SPES)**：在 MoE LLM 训练中仅在每节点存储子集专家，显著降低显存需求。 | 通过 **专家‑合并热身** 与 **周期性同步**，在 16 台 48GB GPU（普通互联网）上训练出 2B‑parameter MoE，随后扩展至 7B/9B。 | 在相同算力预算下匹配中心化基准，展示 **去中心化、低成本大模型预训练** 可行性。 |
| **MiniCPM‑SALA: Hybridizing Sparse and Linear Attention for Efficient Long‑Context Modeling** | 将 **稀疏注意 (InfLLM‑V2)** 与 **线性注意 (Lightning Attention)** 以 1:3 比例混合，辅以 **HyPE** 混合位置编码。 | 通过 **层选择算法** 与 **持续训练框架**（从全注意模型迁移）实现约 **75%** 的训练成本下降。 | 9B 参数模型在 256K token 长度上实现 3.5× 推理加速，支持最高 1M token，克服传统全注意模型的显存瓶颈。 |
| **P‑GenRM: Personalized Generative Reward Model with Test‑time User‑based Scaling** | 引入 **User Prototypes** 与 **双粒度尺度**（个人层 + 原型层）实现实时用户偏好自适应。 | 通过结构化评价链将用户偏好转化为 **Persona** 与 **Scoring Rubrics**，并在 RL 训练中动态加权。 | 在标准个性化奖励基准上提升 **2.31%**，且在未见用户上额外 **3%** 增益，证明 **测试时自适应** 的有效性。 |
| **AdaptEvolve: Improving Efficiency of Evolutionary AI Agents through Adaptive Model Selection** | 在 **演化式智能体** 中利用生成置信度进行 **实时模型切换**，实现 **成本‑精度** 两面优化。 | 采用 **confidence‑driven 选择** 代替静态层级，形成 **模型级联** 的自适应版本。 | 在多任务基准上平均降低 **37.9%** 推理成本，且保留 **97.5%** 的最高精度。 |
| **dVoting: Fast Voting for dLLMs** | 利用 **Diffusion LLM** 的任意位置并行生成特性，实现 **不训练的投票式推理**。 | 多次采样 → **一致性检测** → 对不确定 token 进行 **迭代重生成**（投票），直至收敛。 | 在 GSM8K、MATH500、ARC‑C、MMLU 等基准上提升 **4–15%**，展示 *后处理投票* 方案的通用增益。 |
| **Few‑Step Diffusion
