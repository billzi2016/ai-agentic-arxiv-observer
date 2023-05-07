# 2023-05-06 · cs.CL · Part 1/1

> 论文数：23 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑05‑06 cs.CL 每日研究动态报告**  
（共 23 篇论文，覆盖语言模型评估、参数高效微调、跨语言翻译、信息抽取、生成式模型、对话系统、鲁棒安全、多模态理解以及社会舆情等多个热点方向）

---

## 1. 语言模型评估与预训练的最新进展  

| 编号 | 论文标题 | 关键贡献 | 任务/数据 | 实验亮点 |
|------|----------|----------|-----------|----------|
| **[1]** | **NorBench – A Benchmark for Norwegian Language Models** | 建立 **NorBench**：统一的挪威语 NLP 任务套件，提供标准划分与评价指标；发布一批新 **encoder / encoder‑decoder** 挪威语模型。 | 挪威语文本分类、命名实体识别、问答等任务。 | 对比现有模型（包括 mBERT、XLM‑R）与新模型的表现，给出细粒度分析，帮助社区快速定位瓶颈。 |
| **[9]** | **Pre‑training Language Model as a Multi‑perspective Course Learner** | 在 **ELECTRA** 框架上引入 **Multi‑Perspective Course Learning (MCL)**：三条自监督课程 + 两条自校正课程 + “course‑soups”。 | GLUE、SQuAD 2.0 等下游任务。 | 在 GLUE 上提升 **2.8 %**，SQuAD 2.0 提升 **3.2 %**，并在公开基准上超过最新 ELECTRA‑style 变体。模型已在 HuggingFace 发布。 |
| **[11]** | **ANTONIO: Towards a Systematic Method of Generating NLP Benchmarks for Verification** | 分析 NLP 任务难以直接套用于 **神经网络验证**（如 ERAN、Marabou）的技术根源；提供 **数据 & 模型预处理 heuristics**，实现可验证的 NLP 基准。 | 验证基准 R‑U‑A‑Robot（法律关键 NLP 应用）。 | 通过 Python 库 **ANTONIO** 将 NLP 数据转化为可供抽象解释器使用的形式，为验证竞赛打开新入口。 |

### 综合点评  
- **评测标准化** 正在向低资源语言扩展（NorBench），说明社区已经意识到语言多样性的重要性。  
- **预训练改进思路** 从 **任务层面**（MCL）到 **可验证性层面**（ANTONIO）呈现出 **多维度** 的深化趋势，未来可能出现更多 **训练‑验证闭环** 的工具链。  

---

## 2. 参数高效微调 & 零样本/少样本推理  

| 编号 | 论文标题 | 方法核心 | 任务/数据 | 主要收益 |
|------|----------|----------|-----------|----------|
| **[2]** | **Residual Prompt Tuning** | 将 **soft prompt** 经过 **shallow residual network** 重参数化。 | SuperGLUE（T5‑Base） | 提升 **+7** 分；可将 prompt 长度 **压缩 10×**，对学习率、初始化更鲁棒，亦适用于 few‑shot。 |
| **[7]** | **DiscoPrompt: Path Prediction Prompt Tuning for Implicit Discourse Relation Recognition** | 将层级标签路径（如 “Comparison → Contrast → however”）作为 **prompt**，让 PLM 预测完整路径而非单一标签。 | Implicit Discourse Relation Recognition（IDRR） | 首次把层级结构注入 PLM，显著超过传统基线。 |
| **[17]** | **Plan‑and‑Solve Prompting** | **两阶段 prompting**：先生成任务 **计划**（子任务划分），再 **逐子任务求解**；进阶版 **PS+** 加入更细致指令以降低计算/遗漏错误。 | 10 套数学/逻辑推理数据集（Zero‑shot CoT 基准） | 在 GPT‑3 上超过 **Zero‑shot‑CoT**，与 **8‑shot CoT** 持平，甚至优于 **Zero‑shot‑Program‑of‑Thought**。 |
| **[21]** | **Controllable Mixed‑Initiative Dialogue Generation through Prompting** | 为 **混合主动权对话** 设计特定 **prompt 模板**，控制生成的对话意图/策略；直接在 LLM 上进行 **条件生成**，省去微调成本。 | PersuasionForGood、Emotional Support Conversations | 人类评估与自动指标均超越传统 fine‑tuning 基线。 |
| **[20]** | **Exploring Human‑Like Translation Strategy with Large Language Models** | **MAPS**：Multi‑Aspect Prompting + Selection（关键词、话题、示例）+ 质量估计过滤；模拟人类先分析再翻译的流程。 | 3 大 LLM（GPT‑3/3.5/ChatGPT）× 11 语言对 | 自动与人工评测均显示 **Hallucination、歧义、翻译错误** 大幅下降。 |

### 综合点评  
- **Prompt 重参数化**（Residual Prompt）与 **层级路径**（DiscoPrompt）展示了 **结构化信息** 在少量参数调优中的价值。  
- **计划‑求解** 思路（Plan‑and‑Solve）为 **Zero‑shot 多步推理** 提供了系统化框架，未来可能与 **Tool‑use** 结合形成更强的“思考+行动”链。  
- 通过 **主动学习** 与 **质量过滤**（MAPS、Controllable Dialogue）实现的 **“提示+选择”** 模式，正在取代传统微调的成本劣势，指向 **可解释、可控的 LLM 调用** 路线。

---

## 3. 实体识别、噪声标注与跨任务转化  

| 编号 | 论文标题 | 创新点 | 任务/数据 | 成果 |
|------|----------|--------|-----------|------|
| **[4]** | **Beyond Rule‑based NER & RE for Process Model Generation** | 完全 **数据驱动** 的流水线；扩展 **PET** 数据集加入 **指代消解** 信息，提升实体/关系统一性。 | 业务流程文本 → BPMN 模型 | 消除特征工程成本，适配新领域、更丰富的实体/关系类型。 |
| **[5]** | **NER‑to‑MRC** | 将 NER 完全转化为 **Machine Reading Comprehension** 形式；摆脱大规模外部数据依赖。 | 6 条 benchmark（包括 WNUT‑16） | 在无外部数据情况下取得 **SOTA**，WNUT‑16 提升 **11.24 %**。 |
| **[16]** | **SANTA** | 针对 **远程监督 NER** 的两类噪声（不准确 vs 不完整）采用 **分离策略**：Memory‑smoothed Focal + Entity‑aware KNN / Boundary Mixup + 噪声鲁棒 loss。 | 5 大公开数据集 | 同时抑制两类噪声，取得 **新 SOTA**。 |
| **[14]** | **Actively Discovering New Slots for Task‑oriented Conversation** | 将 **新槽位发现** 视作信息抽取任务；结合 **主动学习**（不确定性 + 多样性）与 **弱监督**（价值候选抽取）。 | 多个任务导向对话数据集 | 在限定标注预算下显著提升新槽位检出率。 |
| **[18]** | **Rhetorical Role Labeling of Legal Documents using Transformers and Graph Neural Networks** | 融合 **Transformer** 与 **GCN / Label Propagation** 对长篇法律文书进行修辞角色标注。 | 印度法院判决（SemEval Task 6‑A） | 通过图结构捕获文档层次关系，提高分类准确率。 |

### 综合点评  
- **任务形式的跨界**（NER‑to‑MRC）和 **噪声分离**（SANTA）说明 **数据效率** 正在成为实体识别的核心驱动力。  
- **指代消解**（[4]）与 **图神经网络**（[18]）的加入，使得 **结构化信息** 能够在 NER/RE 中更好地被利用，推动从 **浅层序列标注** 向 **深层语义关联** 迁移。  

---

## 4. 多域机器翻译与翻译策略探索  

| 编号 | 论文标题 | 方法概览 | 数据/实验 | 关键发现 |
|------|----------|----------|-----------|----------|
| **[3]** | **Label‑Free Multi‑Domain Machine Translation with Stage‑wise Training** | 三模块：Backbone、Domain Discriminator、Expert Set。采用 **stage‑wise** 训练；判别器通过 **聚类 + 多分类** 捕获域差异；Expert 路由使用 **Gumbel‑Max**。 | 德译英六个领域 | BLEU 明显提升，甚至超越了使用域标签的模型。 |
| **[20]** | **Exploring Human‑Like Translation Strategy with Large Language Models** | **MAPS**（多面向提示 + 质量过滤），模拟人类先 **分析关键字/话题/示例** 再翻译。 | 3 大 LLM × 11 语言对 | 大幅降低 **幻觉、歧义、风格** 等错误，验证 LLM 在翻译中的 **预处理** 价值。 |

### 综合点评  
- **无标签多域翻译**（[3]）通过 **判别器+专家路由** 的解耦，展示了 **隐式域适应** 的可行路径。  
- LLM 侧 **人类式翻译**（[20]）进一步提示，未来的机器翻译可能会把 **“先分析后生成”** 作为标准流程，而不只是端到端的映射。

---

## 5. 生成式模型的结构创新：GAN / Diffusion / 非自回归  

| 编号 | 论文标题 | 模型/技术 | 主要技术突破 | 实验结论 |
|------|----------|-----------|--------------|----------|
| **[8]** | **Unlocking the Power of GANs in Non‑Autoregressive Text Generation** | **ANT**（Adversarial Non‑autoregressive Transformer） | 1) **Position‑Aware Self‑Modulation** 提供多样化潜在向量；2) **Dependency Feed‑Forward Network** 改进注意力对依赖建模；采用 **GAN** 训练的 NAR 结构。 | 单次前向即可达与主流自回归模型相当的生成质量；展示潜在空间插值、半监督学习潜能。 |
| **[13]** | **Diffusion‑NAT: Self‑Prompting Discrete Diffusion for Non‑Autoregressive Text Generation** | **Discrete Diffusion Model (DDM)** 与 **BART** 融合 | 将 BART 的 **masked token recovery** 与 DDM 的 **迭代去噪** 统一为同一 NAR 任务；引入 **自提示（self‑prompting）** 迭代提升。 | 在 7 个数据集上超过竞争 NAR 方法，甚至超越部分自回归模型。 |
| **[19]** | **“When Words Fail, Emojis Prevail” – Generating Sarcastic Utterances with Emoji** | 两段式生成：① 文本讽刺生成（**情感倒置 + 语义不一致**）② 关联 Emoji 采集 | 引入 **情感倒置** 与 **常识不一致** 两大讽刺要素；输出包括文字+表情符号。 | 人类评估显示生成的讽刺句子与 Emoji 组合在自然度与幽默感上具备竞争力。 |

### 综合点评  
- **非自回归** 与 **生成对抗/扩散** 的结合（ANT、Diffusion‑NAT）突破了传统 NAR 的 **单一噪声模型** 局限，实现了 **多样性 + 高效推理**。  
- **情感/语义操控**（讽刺+Emoji）展示了生成模型在 **跨模态情感表达** 的潜力，为人机交互提供新思路。  

---

## 6. 对话系统：离线模仿学习、策略规划与混合主动权  

| 编号 | 论文标题 | 方法概述 | 场景 | 成果 |
|------|----------|----------|------|------|
| **[10]** | **Replicating Complex Dialogue Policy of Humans via Offline Imitation Learning with Supervised Regularization** | **离线模仿学习**（不依赖用户模拟器），加入 **状态转移信息** 与 **正则化技巧** 缓解 covariate shift。 | 任务导向对话的动作预测 | 在 4 个公开数据集上均优于传统 SL 与 RL 基线。 |
| **[21]** | **Controllable Mixed‑Initiative Dialogue Generation through Prompting** | 使用 **LLM Prompt** 控制对话意图/策略，替代传统 fine‑tuning。 | PersuasionForGood、Emotional Support 对话 | 人类评估显示更自然、更符合预设策略。 |

### 综合点评  
- **离线模仿学习**（[10]）通过利用真实对话的转移概率，显著降低对 **模拟器** 的依赖，解决了现实部署中的 **数据稀缺** 与 **安全** 难题。  
- **Prompt‑driven 控制**（[21]）与 **Plan‑and‑Solve**（[17]）的思路相似，均强调 **通过语言指令** 而非梯度更新实现行为调节，预示对话系统未来将更依赖 **可解释的指令层**。  

---

## 7. 鲁棒性、对抗安全与语义修复  

| 编号 | 论文标题 | 方法核心 | 对抗/偏差场景 | 关键实验 |
|------|----------|----------|---------------|----------|
| **[6]** | **Adaptive loose optimization for robust question answering** | **自适应松弛损失**：根据当前/上一步的优化比率动态降低 loss，兼顾 **去偏** 与 **保持微弱偏差**。 | VQA v2, VQA‑CP v1/v2, GQA‑OOD, SQuAD | 同时在 **in‑distribution** 与 **out‑of‑distribution** 上取得 SOTA。 |
| **[15]** | **The Best Defense is Attack: Repairing Semantics in Textual Adversarial Examples** | **Rapid**：先用检测器捕获假标签，再借助 **对抗攻击器** 进行 **语义修复**（扰动的“逆向”），并使用 **噪声消除** 训练。 | 四大公开对抗数据集 | 在多种攻击下显著提升恢复准确率。 |

### 综合点评  
- 两篇工作都采用 **“先识别再纠正”** 的思路，但 **Adaptive loose optimization** 用 **优化过程的自适应** 来平衡偏置，适用于 **大规模 QA**；而 **Rapid** 则专注 **语义层面的修复**，为文本对抗防御提供了新范式。  

---

## 8. 多模态结构表示的前沿探索  

| 编号 | 论文标题 | 方法概况 | 结构化知识来源 | 评测表现 |
|------|----------|----------|----------------|----------|
| **[22]** | **Structure‑CLIP:
