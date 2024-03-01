# 2024-02-29 · cs.CL · Part 1/1

> 论文数：51 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑02‑29 cs.CL 研究动态报告  
（共 51 篇论文，全文基于作者提供的标题与摘要撰写，未加入任何外部推断）

---

## 一、热点方向概览  

| 序号 | 方向 | 关键议题 | 代表性论文（篇号） |
|------|------|----------|-------------------|
| 1 | **面向特定语言或多语言的开源大模型** | 构建、指令调优、跨语言迁移、低资源语言快速适配 | 1（葡萄牙语 Gerv\'asio PT*），3（多语言工作流 MWork & PLND），9（AdaMergeX 跨语言适配），21（在‑fly 学习壮族 Zhuang），23（巴西葡萄牙语 PeLLE），29（WanJuan‑CC 英文 Web 文本），34（地理知识伸缩规律） |
| 2 | **模型安全、可信与对齐** | 知识编辑评估、幻觉抑制、偏见放大、后门清洗、可控偏好、信任度追踪 | 8（AKEW 知识编辑基准），18（FAITH 防止假前提幻觉），15（Controllable Preference Optimization），31（模型合并消除后门），36（预训练期间的可信度探测），48（编辑后偏见放大），41（PROC2PDDL 规划文本化的可信度） |
| 3 | **生成质量提升 & 幻觉/噪声控制** | 事实模板分解、记忆增强、流行度对齐、医学/政策领域专业化 | 6（SlotSum事实‑模板分解），24（Memory‑Augmented GAN‑Transformers），13（MentalCLOUDS 心理咨询摘要），44（EROS 政策文档摘要），33（OpenMedLM 医学问答），17（TEncDM 基于编码的扩散模型） |
| 4 | **任务特化模型与新评估范式** | 层次文本分类、角色扮演决策、情感转换、弱监督短语定位、长文推理、数学鲁棒性、多模态推理等 | 2（角色扮演决策），4 & 47（层次分类 HiAdv / TELEClass），5（词序重要性），14（关系抽取对抗），19（弱监督短语定位 IECI），20（摄像头凝视代替人工标注），22（罗马尼亚法律判决），30（离散语音单元压缩翻译），38（LIPS 桌面游戏提问），39（Query‑OPT 多查询会议摘要），40（Resonance RoPE 长上下文），26（GSM‑Plus 数学鲁棒性），27（捕获困惑实体的无监督 MT 选取） |
| 5 | **数据与基准建设** | 新指令数据、评测基准、语料库、标注工具 | 1（葡萄牙语指令集），6（WikiFactSum），8（AKEW 三种编辑场景），11（SemEval‑2024 EDiReF），13（MentalCLOUDS），25（CDQA 动态中文 QA），29（WanJuan‑CC），31（模型合并基准），36（信任度探针），41（Proc2PDDL），45（Tree‑Averaging），46（EBBS），51（X‑AMR 注释工具） |

> **总体趋势**  
> 1. **开源、轻量化**：从 7B 级别的 Gerv\'asio PT*、AdaMergeX 的适配器，到离散语音单元的紧凑翻译模型，显著降低硬件门槛。  
> 2. **安全/可信度从“事后检测”转向“事前可控”**：FAITH、CPO、模型合并、信任度线性探针等方法让安全性嵌入训练/推理流程。  
> 3. **对事实与知识的显式建模**：SlotSum、FAITH、EROS 等通过模板、注意力约束或强化学习把“事实”从生成中剥离出来。  
> 4. **评测多样化**：从语言学的多语言工作流 (MWork) 到医学问答 (OpenMedLM)、法律判决 (Romanian LJP) 再到动态新闻 QA (CDQA)，评测覆盖了 **任务、语言、数据稀缺性** 三大维度。  
> 5. **跨模态、长文、交叉推理**：TV‑TREES、Resonance RoPE、TEncDM、LIPS、Query‑OPT 等工作表明，**模型对长序列、图像‑语言、程序化推理的适配正在加速**。

---

## 二、代表性工作深度解读  

### 1️⃣ 面向特定语言或多语言的开源大模型  

| 论文 | 核心贡献 | 方法亮点 | 数据/实验 |
|------|----------|----------|-----------|
| **[1] Advancing Generative AI for Portuguese with Open Decoder Gerv\'asio PT*** | 首个完全开源、指令微调的葡萄牙语解码器，达到 SOTA。| 在 LLaMA‑2 7B 基础上，使用专门收集的葡萄牙语指令数据集进行进一步微调；模型可在消费级硬件上运行。| 公开所有模型权重与指令数据；实验表明在多项葡萄牙语 NLU/生成基准上超越已有闭源模型。|
| **[3] How do Large Language Models Handle Multilingualism?** | 提出 **MWork** 假设：LLM 先把多语言输入映射到英语进行“思考”，再在最后层恢复原语言；并给出 **PLND** 无标签语言‑特定神经元检测方法。| 通过层级神经元失活实验验证 MWork；利用 PLND 在 400 条文档的微调上实现 **+3.6%（高资源） / +2.3%（低资源）** 的多语言性能提升。| 详细实验覆盖 10+ 种语言，验证对不同层/结构的语言‑专属神经元的作用。|
| **[9] AdaMergeX: Cross‑Lingual Transfer with Large Language Models via Adaptive Adapter Merging** | 首创 **适配器自适应合并**：使用参考任务的适配器分布来推断目标任务在源/目标语言间的差异，从而仅合并三个已训练适配器得到目标适配器。| 引入 **结构自适应合并**，在保持任务能力的同时有效桥接语言差距。| 在 6 种跨语言任务上均超越现有方法，尤其在极少数据情境下表现尤为突出。|
| **[21] Teaching Large Language Models an Unseen Language on the Fly** | 证明仅凭**字典 + 5 k 并行句子**的 **DiPMT++** 框架即可让 GPT‑4 学会壮族语（Zhuang）和 Kalamang，BLEU 从 0 提升至 16‑32。| 采用 **in‑context learning** + 轻量化模板，实现“即时语言学习”。| 在中文↔壮族、Kalamang 双向翻译任务上均取得显著提升，展示对极低资源语言的快速适配潜力。|
| **[23] PeLLE: Encoder‑based language models for Brazilian Portuguese based on open data** | 构建 **PeLLE** 系列 RoBERTa‑style 编码器，训练语料来源于 **Carolina** 开放数据集，提供 **大模型 vs 小模型+精选数据** 两条比较路线。| 通过严格的预训练细节复现，揭示在部分任务（如情感分析）小模型甚至优于更大但未专门清洗的模型。| 在 10+ downstream PT‑BR 基准上系统评测，数据、模型公开，可复现。|

> **为何值得关注**  
> - **语言多样性**正从 “大模型覆盖所有语言”转向 **“专用、轻量、易部署”**（Gerv\'asio、PeLLE、DiPMT++）。  
> - **适配器层面的跨语言迁移**（AdaMergeX）提供了“任务‑语言解耦”的新思路，可在资源受限场景下实现高效迁移。  
> - **多语言工作流 MWork** 揭示了模型内部的 **语言‑转英语‑再转语言** 机制，为后续 **层级微调、神经元编辑**提供了直接切入点。

### 2️⃣ 安全、可信与对齐  

| 论文 | 核心贡献 | 方法亮点 | 实验/结果 |
|------|----------|----------|-----------|
| **[8] AKEW: Assessing Knowledge Editing in the Wild** | 首个覆盖 **结构化事实、非结构化文本、抽取三元组** 三种编辑场景的基准；引入 **真实世界** 与 **反事实** 更新。| 对比 SOTA 知识编辑方法（如 ROME, MEMIT），揭示在真实新闻、网页等噪声文本上的显著性能缺口。| 结果显示现有方法在 **真实世界编辑任务** 上只提升约 10%‑15%，远低于在人工构造数据集上的表现。|
| **[18] Whispers that Shake Foundations: Analyzing and Mitigating False Premise Hallucinations in LLMs** | 定义 **False Premise Hallucination**，定位 **少数注意力头**（FAITH heads）负责此类错误。| 在推理阶段约束这 1% 注意力头即可提升约 **20%** 的整体准确率，且几乎不影响原有能力。| 在 GPT‑2、Llama‑2 系列模型上完成消减实验，显示头部约束的 **高效性 & 可解释性**。|
| **[15] Controllable Preference Optimization: Toward Controllable Multi‑Objective Alignment** | 引入 **CPO**，在训练时显式对 **helpfulness、honesty、harmlessness** 三维偏好打分，引导模型在多目标间实现**可控权衡**。| 通过 **多样化数据** 与 **目标分数标注**，在保持单目标基线的同时显著降低 **alignment tax**（多目标冲突）。| 在 3H 评估上，CPO‑模型在 **helpfulness+6%**、**harmlessness+5%** 的同时保持 **honesty** 不降。|
| **[31] Here's a Free Lunch: Sanitizing Backdoored Models with Model Merge** | 通过 **模型合并**（同结构模型平均）在 **推理阶段** 清除后门，且无需额外防御数据或计算。| 在 BERT‑Base、RoBERTa‑Large、Llama‑2‑7B、Mistral‑7B 上对比多种后门攻击，平均 **75%** 攻击成功率下降。| 与最新防御方法（Neural Cleanse、STRIP）比较，合并方案在 **成本、兼容性** 上更具优势。|
| **[36] Towards Tracing Trustworthiness Dynamics: Revisiting Pre‑training Period of LLMs** | 首次在 **预训练阶段** 用 **线性探针** 与 **互信息** 评估 **可靠性、隐私、毒性、公平性、鲁棒性** 五维信任度。| 发现 **早期预训练** 已能区分这些概念，提出 **Steering Vectors** 进一步提升特定维度表现。| 两阶段（拟合‑压缩）现象与语言模型学习曲线相吻合，为 **可信度预调** 提供新途径。|
| **[48] "Flex Tape Can't Fix That": Bias and Misinformation in Edited Language Models** | 建立 **Seesaw‑CF** 基准，系统量化 **模型编辑后** 对 **种族、性别、地域** 偏见的放大效应。| 对比多种 **权重编辑** 方法（如 ROME、MEMIT），显示 **编辑少量事实** 会导致 **性别/种族关联度显著下降**。| 通过定性长文生成分析，证实编辑后模型在 **偏见** 与 **事实完整性** 两方面均出现退化。|

> **为何值得关注**  
> - **安全评估向真实场景迁移**（AKEW）已经显露出 **方法与实际差距**，预示后续要在 **噪声、非结构化文本** 上进一步强化编辑技术。  
> - **注意力头约束（FAITH）** 与 **模型合并** 展示了 **极小代价
