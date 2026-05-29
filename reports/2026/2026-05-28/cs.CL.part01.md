# 2026-05-28 · cs.CL · Part 1/1

> 论文数：99 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑05‑28 cs.CL 研究动态报告（第 1 / 1 部分，共 99 篇）**  

---

## Ⅰ 热点方向概览  

| 热点方向 | 涉及篇数 | 主要议题 | 关键趋势 |
|----------|----------|----------|----------|
| **安全‑检索/工具交互** | 1, 2, 17, 34, 40, 52, 56, 71 | 检索导致的安全退化、对话失控预警、LoRA 忘却、Scheming 监控、MoE 安全专家、情感支持中用户需求主动获取、规划表示对安全影响 | **安全‑实用性权衡**：检索提升“相关性”却会放大有害合规度；安全监控从内部激活转向**行为‑Only**方案；采用结构化 skill bank 与主动访谈降低误导。 |
| **统一/异构检索** | 1, 3, 10, 23, 42, 71 | 跨文本、表格、图谱的统一入口、直接对语料库执行 shell、HTML 观察简化、实体‑collision 评估、计划表示对网页任务的影响 | **检索层面的“工具‑原语化”**：从传统向 **直接语料交互**（GrepSeek）和 **源‑自适应查询分配**（OmniRetrieval）迁移；评估手段从端到端转向轻量 **Minimal Failure Set** 与实体‑collision 统计。 |
| **多模态/时序感知** | 8, 9, 31, 33, 39, 65, 67, 71, 84, 90, 97, 98 | 语言‑视觉风格收敛、音乐时间定位、图像‑文本翻译、感知‑推理失衡、VLM 物理轨迹审计、知识编辑、深度报告生成、多模态检索/推理、医学报告共识、实时虚假信息检测、未来定理生成、工作记忆潜在推理 | **从“单向生成”到“可审计/可追溯”**：加入 **物理/时间约束**（MusTBENCH、\wmw）与 **多模态记忆**（PatchBoard、Ptah）驱动可靠性；同时出现 **激活‑流匹配**（UniSteer）与 **延迟记忆**（RiM）等新范式。 |
| **效率‑参数/模型压缩** | 12, 15, 29, 30, 41, 48, 51, 57, 87, 88, 93 | Fisher‑选层 LoRA、推理坍塌的投影矩阵、字节‑Kronecker 嵌入、搜索‑代理的直接 corpus 交互、扩散模型 Steering、Schema‑linking‑不确定性、并行草稿分离、CUDA 算子记忆、双路径容量调度、德语代词一致性、LoRA 记忆极限 | **“参数‑效率 vs 推理能力”**的细粒度分析成为共识： **Fisher‑导向层选**（FoRA）与 **Stiefel 投影**（FoRA）提升 PEFT 效率； **投影宽‑深双路**（Dual‑Path）与 **并行‑因果解耦**（Domino）实现计算‑质量平衡； **字节‑层次嵌入**（Kronecker）显著削减输入端参数。 |
| **评估框架/对齐度量** | 4, 6, 7, 13, 14, 16, 20, 32, 38, 41, 45, 53, 55, 61, 63, 70, 74, 81, 82, 96 | 会话角色持续性、自动评分 rubric、Prompt‑级奖励、表格路由、显式 GUI 记忆、事实性 MBR、社交放大、手机仿真环境、Gold‑Action Distillation、Diffusion‑Steering、韩/日/中 E‑LM‑E‑CJK tokenizer、个性化满意度、MoE 路由适配、多模态人格‑决策差距、评审关联、文化错误解释、潜在性能画像、长视频诊断、多轮 LLM 排序诊断 | **“从单点准确率到过程可解释性”**：多数工作将 **评估视为轨迹/奖励/对齐三维现象**（DynSess、Learnable Assessment Skills、Prompt‑Level Reward、EcoTab、STAMP、ActTraitBench、ExCAM、LPP），并提供 **自动化基准**（HarmURLBench、HarmURLBench、HarmURLBench、HarmURLBench、HarmURLBench、HarmURLBench) 以支撑未来对齐研究。 |
| **数据/任务创新** | 9, 18, 19, 24, 25, 26, 27, 28, 30, 34, 45, 48, 49, 54, 59, 62, 69, 73, 79, 83, 85, 94, 100+（其它） | 音乐时间基准、草稿模型‑On‑Policy、形式转移标签错位、跨语言代码‑切换、光子晶体纤维记忆策略、金融合规检测、Skill Bank 多目标裁剪、角色‑自适应访谈、科研假设交互 UI、LoRA 忘却正则、韩语‑电商文法、SQL Schema‑Linking、无关 Prompt 诱导、基于测验的事实检查、非洲科学翻译、标注饱和、临床‑决策举证、土耳其句向量、通用激活流匹配、健康对话多语言、跨语言核心指代、长文档翻译、学生模拟档案、心理特质行为等 | **任务边界的显式化**：从 **“无标签”→“弱监督”→“全流程交互”** 的演化（如 **SkillPCF**、**MOOSE‑Copilot**、**PhoneWorld**、**DirectorBench** 等），并出现 **“跨语言/跨模态/跨法律”** 的统一 benchmark（Multi‑Legal‑Bench、IndiKLAR、AfriScience‑MT）。 |

---

## Ⅱ 代表性工作深度解读  

### 1. 安全‑检索交互  
- **Relevance as a Vulnerability (AgentREVEAL)**：通过 **AgentREVEAL** 框架量化 **检索‑导致的安全退化**，发现 **绑定式工具调用**（一步完成检索＋生成）会显著提升有害请求的合规率；即便安全来源（警告页）也会因 **相关性** 提升 25% 的有害输出。提出 **HarmURLBench**（1 405 URL + 320 行为）用于后续评估。  
- **Wait! There's a Way Out**：在 **会话失控预测** 中加入 **deferral 机制**，通过前向模拟判断当前紧张局面是否有恢复路径，显著降低误报率，证明 **决策‑层** 本身是对齐体系的重要组成。  
- **Fine‑grained LoRA Forgetting (Mask the Target)**：添加 **非目标 token KL 正则**，在不使用 replay 数据的情况下抑制 LoRA 在新任务上对旧能力的遗忘，尤其在 **分布差异大** 时表现出色。  

**趋势**：安全评估正在从 **模型内部对齐** 向 **工具链‑交互层面** 系统诊断迁移；“相关性”被视作 **安全‑效用的双刃剑**，需要“安全‑检索”双模评价基准。

### 2. 统一检索与直接语料交互  
- **OmniRetrieval**：对 **13 数据集**、**309 知识库** 的 **异构查询** 进行 **源‑原生调度**（自然语言 → 识别适配知识源 → 原生查询），显著优于单源检索。  
- **GrepSeek**：训练 **compact search agent** 直接在 **文本 corpus** 上执行 **shell 命令**（grep、sed 等），采用 **两阶段训练**（Tutor‑Planner 生成轨迹 → GRPO fine‑tune），在 **7 开放域 QA** 上取得最高 **token‑level F1/Exact Match**。通过 **sharded‑parallel execution engine** 获得 **7.6×** 加速。  
- **Revisiting Observation Reduction (MFS)**：提出 **Minimal Failure Set** 评估指标，仅需 **HTML MFS** 即可预测完整网页代理的成功率，省去 **100×** 端到端成本。  

**趋势**：检索正从 **“检索‑+‑生成”** 的管线化向 **“检索即执行”**（DCI）转型，且对 **评估成本** 的关注进一步催生 **轻量化基准**（MFS、Entity‑Collision）。

### 3. 多模态、时序、物理审计  
- **MusTBENCH & MusT**：构建 **音乐时序定位** 基准，5 项 **temporally grounded QA**。提出 **MusT** 四阶段优化（编码器适配→LLM 适配→SFT→RL），显著提升 LALM 对 **音频局部事件** 的捕获能力。  
- **\wmw (World Models in Words)**：要求 VLM 输出 **完整状态转移轨迹**（s₀, Δs, s₁），并通过 **typed error labels** 进行细粒度审计；揭示 **mid‑tier** 模型 35% 正确答案背后缺乏物理一致性。  
- **PatchBoard**：用 **JSON‑Patch** 取代自然语言对话，所有 **state mutation** 必须通过 **schema‑grounded validator**，在 **ALFWorld** 上成功率 **84.6%**，显著减少 token 消耗。  

**趋势**：从 **“答案正确率”** 向 **“过程可审计性”** 与 **“时间/物理一致性”** 迁移，**结构化状态** 与 **多模态记忆** 成为关键设计要素。

### 4. 参数高效微调与模型压缩  
- **FoRA**：在 **Fisher‑score** 引导下仅在 **信息层** 添加 LoRA，保持 **列正交**（Stiefel manifold）以控制有效秩；在 **LLaMA‑family**（270 M–32 B）上相较 LoRA/DoRA 以 **½ 参数** 获得 **≈0.7%** 精度提升。  
- **RED (Reasoning‑preserved Efficient Distillation)**：针对 **eRank collapse** 现象（投影矩阵奇异值不均），使用 **channel‑selection** 初始化，恢复多步推理能力的同时保持压缩率。  
- **Kronecker Embeddings**：用 **字节‑层次因子化** 取代全局嵌入表，仅保留 **1 %** 参数；在 **135M–671B** 模型上实现 **9 %** perplexity 降低，且对 **拼写鲁棒性** 有显著提升。  

**趋势**：PEFT 正从 **参数量削减** 转向 **结构/几何约束**（正交、Fisher 选层、Kronecker）来保证 **推理/记忆** 的不退化。

### 5. 评估框架与对齐度量  
- **DynSess**：提供 **session‑level** 评估 rubrics 与 **lookahead reward**，训练 **DynSess‑Character**（DSPO / GSRPO）在角色一致性上甚至超越更大模型。  
- **Learnable Assessment Skills**：把 **rubric 构建** 视作 **可学习的评估技能**，通过 **错误诊断 → 规则迭代** 自动生成 rubric，提升 **ASAP‑SAS** 评估准确度，跨题目迁移显著。  
- **Prompt‑Level Reward Specification**：分离 **Rubric**（离线构造）与 **Reward Computation**，实现 **RM‑style** 排名与 **RL** 训练双重收益，无需人工偏好标注或参考答案。  
- **ConSUM**：在摘要任务中将 **Minimum Bayes Risk** 与 **source‑consistency** 结合，实现更高 **事实性** 与 **共识** 的摘要排序。  
- **ActTraitBench**：通过 **人类行为基准** 量化 **知识‑决策差距**（KD Gap），并提供 **CoCA** 插件在推理阶段修正。  
- **Nine Judges, Two Effective Votes**：利用 **Kish 有效样本量** 评估多模型评审面板的真实独立性，发现多数面板信息量仅等价 **2 票**，表明 **评审多样化** 并非仅靠模型数量。  

**趋势**：评估正从 **单轮正确率** → **长会话/多步骤一致性** → **过程可解释性**；同时出现 **自动化 rubric / reward 自动化生成** 的工具链，以降低对人工标注的依赖。

### 6. 多语言、跨语言、文化对齐  
- **Beyond Bilingual Transfer**：提出 **3‑level（informal‑casual‑formal）** 监督，显著提升 **GYAFC** 上的正式化表现（GPT‑4.1‑nano F1 0.88），说明 **中间层** 设计对风格对齐至关重要。  
- **IndiKLAR**：在 **18 印度语言** 与 **code‑mixed** 环境下评估 **跨语言知识一致性**，发现 **code‑mixed** 输入几乎可消除英语‑vs‑本土差距；提出 **translate‑in‑thought**（内部翻译）策略。  
- **BrahmicTokenizer‑131K**：通过
