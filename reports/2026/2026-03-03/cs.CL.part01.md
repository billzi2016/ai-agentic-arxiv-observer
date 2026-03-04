# 2026-03-03 · cs.CL · Part 1/1

> 论文数：51 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑03‑03 cs.CL 研究动态报告  
**共 51 篇论文（第 1/1 部分）**  

---

## 一、整体热点概览  

| 方向 | 关键议题 | 代表性工作 | 研究趋势 |
|------|----------|------------|----------|
| **生成模型（Diffusion / 连续扩散）** | 连续扩散语言模型的质量瓶颈、并行解码、评估自信度 | CoDAR、DiSE、CoDiLA、ByteFlow | 通过在嵌入空间保持连续性、引入上下文自回归解码器或局部 AR 辅助，实现质量与速度双提升；自评估（DiSE）与局部一致性（CoDiLA）成为新评价维度。 |
| **可控性与行为评估** | 细粒度行为约束、层次化基准 | SteerEval、KMP‑Bench、Eval4Sim | 将“要表达什么→怎么表达→怎么实例化”层级化；从教学、对话人格到多轮一致性，全方位可解释评估框架日益成熟。 |
| **安全防护、内容审核与隐私** | 领域特化守卫、对抗攻击、隐私保护 | ExpGuard / ExpGuardMix、MOSAIC、TAO‑Attack、PrivMedChat、TrustMH‑Bench、SafeCRS、SafeRec | 从通用到金融/医学/法律等细分场景的 Guardrail，加入拒绝机制、RLHF 的差分隐私、以及基于个人安全约束的推荐系统，形成完整的安全生态。 |
| **长上下文、效率加速** | GPU 级别 Tokenizer、跨模型压缩、模型切换漂移 | GPUTOK、Cross‑Family Speculative Prefill、Graph‑GRPO、Switch‑Matrix、Locally Coherent Parallel Decoding (CoDiLA) | 通过 GPU Tokenization、跨家族推测预填、相对策略强化学习等手段，显著降低 TTFT 与预填成本；模型切换导致的漂移被系统化量化。 |
| **多模态推理与评价** | 跨模态项目难度、真实场景实时生成 | Real‑Time Game Commentary、M3IRT、Nodes Are Early Edges Are Late、OCR‑or‑Not、Multimodal Item Response Theory (M3IRT) | 通过 Prompt‑only “暂停感知”解码、项目难度分解、视觉‑语言层级探 probing，提升多模态模型的真实性与评估可信度。 |
| **教育/知识追踪** | 专业领域 KT 与 LLM 对比、可解释记忆增强 | Faster‑Cheaper‑More‑Accurate KT、MERIT、KMP‑Bench、KMP‑Pile、Learning Progressions for AI Feedback | 小规模专用 KT 仍优于通用 LLM；融合记忆库的训练‑免费框架（MERIT）提升解释性；学习进度驱动的反馈展示了非规模化可行路径。 |
| **低资源语言模型** | 语言特化、全新预训练管线 | LilMoo（Hindi）、Tucano 2（Portuguese） | 通过透明数据清洗、跨语言增广，证明 0.5‑3 B 参数模型即可在单语种上超越同等规模多语言基线。 |
| **模型合并、参数共享** | 数据‑免费模型融合、协方差估计 | ACE‑Merging | 通过参数差分估计任务协方差，实现闭式解的模型融合，省去数据/再训练成本。 |
| **代码/数学代理与自我进化** | 跨仓库代码修复、数学问题生成 | BeyondSWE、Code2Math、APRES、Think But Don’t Overthink (RLM) | 代理已从单仓库 BugFix 扩展到跨仓库迁移、文档‑到‑代码生成；递归语言模型（RLM）展示“递归深度”对思考与效率的两面性。 |
| **新颖评价方法** | OOD 稀疏性、奖励预测、记忆遮掩 | Sparsity‑Guided Curriculum ICL、Expected Reward Prediction (ERP)、MAD‑M² | 通过分析隐藏层稀疏变化、预测模型‑层级奖励、记忆遮掩提升多代理辩论鲁棒性，提供了“预测‑调度‑纠错”新范式。 |
| **数据集与任务创新** | 假冒仇恨、多维解释、专业技能匹配、信念‑驱动误信息模拟 | HateMirage、UniSkill、Belief‑Sim、SafeRec、RAG‑X | 将细粒度解释（目标/意图/影响）加入仇恨检测，构建 ESCO‑课程匹配基准，或基于心理学信念模拟误信息易感性，推动任务向更细致的因果维度迁移。 |

---

## 二、主题深度拆解  

### 1. 连续扩散语言模型（Diffusion Language Models, DLM）  

| 论文 | 核心贡献 | 方法亮点 | 实验与结果 |
|------|----------|----------|------------|
| **CoDAR** | 发现 **token rounding**（从去噪嵌入到离散 token 的映射）是连续 DLM 质量的主瓶颈；提出 **两阶段框架**：全连续扩散 + **上下文自回归解码器**（交叉注意）实现“上下文‑条件化”离散化。 | - 通过 Transformer 解码器对去噪嵌入进行交叉注意，实现“上下文感知的四舍五入”。<br>- 引入解码器温度 knob，可在流畅度‑多样性之间平滑切换。 | 在 **LM1B** 与 **OpenWebText** 上，CoDAR 在 BLEU/ROUGE 等生成质量指标上显著超越潜在扩散（latent diffusion），并接近最强离散 DLM。 |
| **DiSE** | 为 **dLLM** 提供 **自评估（self‑evaluation）** 手段：利用整个序列在完整上下文下重新生成的概率来量化 **confidence**。 | - 只需要一次前向传播即可得到 **再生成概率**，实现高效的质量评估与不确定性量化。<br>- 基于 DiSE 构建 **可变长度生成**，模型自行决定何时停止生成。 | 在多项基准（如 **CommonGen、StoryCloze**）上，DiSE 的 confidence 与语义连贯性、答案准确率呈正相关；在灵活长度生成任务中显著提升比率。 |
| **CoDiLA** | 解决 **并行采样** 带来的 **局部一致性** 问题；在 **Diffusion** 采样块内部加入 **小型 AR 模型**（0.6 B 参数）实现 **局部自回归**。 | - 将大块并行生成与小块内部 AR 解码结合，既保留 DLM 的 **双向全局视野**，又保证 **块内语法连贯**。<br>- 采用 **局部 Autoregression** 而非全局，显著节约计算。 | 在 **代码生成基准**（HumanEval、MBPP）上，以 **0.6 B** 辅助模型实现 **Pareto 前沿**：比纯离散 DLM 更快且准确率提升 3‑5%。 |
| **ByteFlow** | 完全 **去除 Tokenizer**，通过 **自适应字节压缩** 学习输入的分段边界；采用 **Top‑K** 选择保持静态计算图。 | - 利用 **编码率** 作为压缩目标，动态决定字节块的边界。<br>- 与传统 BPE/Byte‑Level Transformer 相比，避免人为分词偏差。 | 在 **WikiText‑103** 与 **OpenWebText** 上，ByteFlow 超过 BPE‑Transformer 约 **2%** 的 perplexity，同时在长文本上保持更好 **信息保留**。 |

**趋势解读**  
- **连续 DLM** 正在从“噪声‑到‑离散”瓶颈转向 **上下文感知的离散化**（CoDAR）以及 **自我评估**（DiSE）两大方向。  
- **并行生成** 与 **局部一致性** 的矛盾通过 **小型 AR 辅助**（CoDiLA）或 **自适应字节分段**（ByteFlow）得到缓解，预示未来 DLM 将在 **速度‑质量** 两端实现更加细粒度的折中控制。  

---

### 2. LLM 可控性与行为评估  

| 论文 | 核心贡献 | 方法 | 评估维度 |
|------|----------|------|----------|
| **SteerEval** | 首个 **层级化可控性基准**，覆盖 **语言特征、情感、人格** 三大域；每个域细分为 **L1‑L3**（目标→方式→实例化） | - 将高层意图映射到具体文本输出，形成 **从意图到实现的闭环**。<br>- 使用统一评分框架评估 **细粒度控制** 效果。 | 实验显示在 **细粒度（L3）** 控制时，现有 **Steering** 方法的成功率显著下降，提示细粒度可控仍是困难点。 |
| **KMP‑Bench** | 以 **K‑8 数学教学** 为场景，提出 **教学原则驱动评估**（挑战、解释、反馈等）以及 **微技能** 细分任务。 | - **KMP‑Dialogue**：多轮对话模拟全方位教学；<br>- **KMP‑Skills**：错误检测、问题生成等子任务。 | 发现顶级 LLM 在 **可验证解答** 上表现好，但在 **教学原则遵循**（如提供适当挑战）上显著不足。 |
| **Eval4Sim** | 评估 **LLM Persona 模拟** 的 **三维指标**：**Adherence**（背景隐式编码）、**Consistency**（身份一致性）、**Naturalness**（人类对话流畅度）。 | - 基于 **密集检索**（背景编码）与 **作者身份验证**（一致性）以及 **NLI‑derived 分布**（自然度）。 | 在 **PersonaChat** 上，基线模型的 **Consistency** 得分往往高于 **Adherence**，表明模型倾向“过度优化”导致行为失真。 |

**趋势解读**  
- 可控性评估正从 **单一指标**（如情感）向 **多层次、多维度**（SteerEval 的 L1‑L3，KMP‑Bench 的教学原则）迁移。  
- 评估框架开始强调 **可解释性**（如 KMP‑Bench 对教学原则的解耦）以及 **人格一致性**（Eval4Sim），为安全与可控研制提供更细致的度量基准。  

---

### 3. 内容安全、守卫与隐私  

| 论文 | 任务 | 创新点 | 实验/结果 |
|------|------|--------|-----------|
| **ExpGuard / ExpGuardMix** | 针对 **金融、医疗、法律** 三大专业领域的 **内容审查** | - 专属数据集 **58,928 条** 标注 Prompt‑Response 对；<br>- 两阶段 **train / test** 区分，测试集由领域专家标注。 | 在 **ExpGuardTest** 与 8 个公开基准上，Prompt 分类提升 **8.9%**，Response 分类提升 **15.3%**，超过 **WildGuard**。 |
| **MOSAIC** | 为 **Agentic LLM** 提供 **多步工具使用** 的安全决策框架 | - 将 **安全检查** 设为显式 **“检查‑拒绝”** 步骤；<br>- 使用 **偏好‑RL**（pairwise trajectory）而非标量奖励。 | 在 **Qwen2.5‑7B、Qwen3‑4B‑Thinking、Phi‑4** 上，对 **恶意提示、注入攻击** 的拒绝率提升 **20%+**，且保持或略增任务完成度。 |
| **TAO‑Attack** | 优化 **基于梯度的 jailbreak** 攻击 | - 两阶段 loss：第一阶段压制 **refusal**，第二阶段惩罚 **伪有害** 输出；<br>- **DPTO**：在梯度方向优先的 token 更新。 | 在 **GPT‑4、Gemma‑2** 等模型上，攻击成功率最高可达 **100%**，显著优于前沿方法。 |
| **PrivMedChat** | **差分隐私 RLHF**（DP‑RLHF）用于 **医疗对话** | - 在 **监督微调**、**奖励模型**、**策略优化** 三阶段均加入 **DP‑SGD**；<br>- **无标注** 偏好生成：医生回复 vs. 非专家生成配对。 | 在 **MediQA、Clinical Dialogue** 上，保持 **≥90%** 的任务性能同时提供 **ε‑DP**（ε≈1）保证。 |
| **TrustMH‑Bench** | **精神健康 LLM** 的 **可信度** 综合评估 | - 8 大信任维度（可靠性、危机识别、隐私等）映射至 **量化指标**；<br>- 系统评估 12 个模型（通用 + 专业）。 | 大模型（如 **GPT‑5.1**）在 **危机识别**、**公平性** 等维度仍表现不佳；总体信任分数 < 60%。 |
| **SafeCRS / SafeRec** | LLM **对话式推荐** 中的 **个性化安全约束** | - **Safe‑SFT** + **Safe‑GDPO**（安全奖励正则化）；<br>- 引入 **SafeRec** 基准，覆盖 **创伤触发、恐惧等私密安全需求**。 | 在 **SafeRec** 上安全违规率下降 **96.5%**，推荐质量几乎无损。 |
| **Safe‑CRS** 与 **SafeRec** 实验均表明：**安全与效用的双向优化** 已从“后处理”转向 **训练阶段显式建模**。 |

**趋势解读**  
- **领域特化守卫**（ExpGuard）和 **全局安全框架**（MOSAIC、SafeCRS）正在并行发展。  
- **差分隐私 RLHF**（PrivMedChat）展示了 **隐私保护** 可以与高效对话对齐共存，标志着 **安全‑隐私** 双重约束正逐步进入主流。  
- **攻击防御** 仍是挑战，TAO‑Attack 表明 **优化式 jailbreak** 的威力在提升，促使防御必须加入 **多阶段、拒绝‑优先** 机制。  

---

### 4. 长上下文、推理效率及模型切换  

|
