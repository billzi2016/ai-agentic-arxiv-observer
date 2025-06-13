# 2025-06-12 · cs.CL · Part 1/1

> 论文数：66 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑06‑12   cs.CL 研究动态报告（共 66 篇论文）**  

---

## 1. 引言  

本报告对 2025 年 6 月 12 日 cs.CL 版块全部 66 篇最新论文进行梳理。报告遵循 **“事实依据 → 方法亮点 → 任务/数据 → 实验结论”** 的三层结构，力求在不增添未出现信息的前提下，最大化信息密度并兼顾非专业读者的可读性。全文分为四大板块：

1. **热点方向概览** – 对当日研究热点进行宏观归纳。  
2. **代表性工作深度解读** – 按主题聚合共性，再区分每篇工作差异与创新点。  
3. **新颖方法速览** – 列出本日首次出现的算法、框架或评测基准。  
4. **逐篇核心要点** – 为每篇论文提供 2‑3 句的精炼摘要（保留所有专有名词）。

---

## 2. 热点方向概览  

| 序号 | 研究主题 | 关键论文（代表） | 关注焦点 |
|------|----------|-------------------|----------|
| ① | **LLM 决策行为与可信度** | [1] Do Language Models Have Bayesian Brains? <br> [4] “Check My Work?” <br> [57] Reasoning Isn’t Enough | ① 统计决策 vs. 确定性行为 ② 受用户暗示的“趋从”（sycophancy） ③ 真相偏差 (truth‑bias) 与推理模型的验证能力 |
| ② | **高效微调 / 数据选择** | [2] ClusterUCB <br> [49] Curriculum Learning for Pre‑training | ① 基于梯度的近似影响度 + 多臂赌博机（UCB） ② 训练数据难度排序（Curriculum）降低预训练成本 |
| ③ | **低资源语言与少标签学习** | [3] Flick <br> [59] FormosanBench | ① 跨语言伪标签聚类 + 自适应 top‑k ② 首次针对 Formosan 语言的多任务基准 |
| ④ | **多模态 / 语音‑文本跨模态** | [5] Scheduled Interleaved Speech‑Text Training <br> [9] TempVS <br> [58] FloorPlan‑DeepSeek | ① 交叉模态逐步降低文本比例实现 S2ST ② 图像序列时间推理基准 ③ “下一房间”预测用于建筑平面图生成 |
| ⑤ | **检索增强生成 (RAG) 与结构化推理** | [7] TableRAG <br> [23] ClaimSpect <br> [30] CIIR@LiveRAG <br> [64] RAG vs. HyDE on Gemma <br> [65] Hybrid‑NL2SVA | ① 表格‑文本混合检索+SQL 编程 ② 多层次层级化 Claim 分解 ③ 多代理协同 RAG ④ 小模型 RAG 效率提升 ⑤ RAG + 微调用于硬件验证 |
| ⑥ | **知识图谱‑驱动推理** | [15] RRP <br> [12] Table‑Text Alignment | ① KG‑路经蒸馏 + 双向分布学习 ② 用 Cell‑级对齐解释表格‑文本验证 |
| ⑦ | **自我纠错 / 自我验证** | [8] PAG <br> [29] ReCUT <br> [44] How Well Can Reasoning Models Identify… | ① “政策即生成式验证器”交替角色的多轮 RL ② 步进式理由压缩 + 参数插值 ③ 对不良思路的检测与恢复实验 |
| ⑧ | **不确定性、校准与可信推理** | [26] Mind the Gap <br> [22] PREMISE <br> [31] SlowFast Sampling | ① 临床 QA 多专业/多题型的 UQ 与共形预测 ② Prompt‑only 推理简化框架 ③ 动态采样策略在 Diffusion LLM 中实现加速 |
| ⑨ | **公平性、偏见 & 伦理** | [13] Surface Fairness, Deep Bias <br> [54] The Biased Samaritan <br> [46] IMSAE | ① 人格预设 vs. 真实输出的偏差 ② 对“愿意帮助”程度的性别/种族/年龄偏见测评 ③ 跨语言谱属性消除的迭代 SVD 方法 |
| ⑩ | **对话系统与多用户交互** | [14] Beyond Single‑User DST <br> [17] SDialog <br> [40] Dynamic Epistemic Friction | ① 多用户对话状态追踪的性能下降 ② 统一的对话生成 / 评估 / 可解释性工具箱 ③ 用动态认知阻力解释对话中的信念修正 |
| ⑪ | **医学/生物专用编码器** | [36] BioClinical ModernBERT <br> [63] BioPars | ① 长上下文、跨机构的医学/临床预训练 ② 波斯语医学 QA 的首个 LLM |
| ⑫ | **模型可解释性与机制分析** | [19] Spelling‑out is not Straightforward <br> [39] Constructing Interpretable Features <br> [1] Bayesian Brain? <br> [51] Surprisal ↔ fMRI | ① Token → 字符的内部表征层级 ② 半非负矩阵分解发现可解释特征 ③ 通过 Gibbs 采样辨别确定性/随机性 ④ 更大模型的 surprisal 反而更差 |
| ⑬ | **时序/序列建模的新任务** | [66] Random Initialization Can’t Catch Up <br> [58] FloorPlan‑DeepSeek (next‑room) | ① 语言模型迁移至时间序列预测的持久优势 ② 从文本‑到‑房间的递归生成方式 |
| ⑭ | **效率与新架构** | [31] SlowFast Sampling <br> [48] Continue‑Thinking Token <br> [50] Avey | ① 动态采样 + 缓存 ② 学习专用续思 token ③ 去注意力的 Rank‑+‑Processor 架构实现长范围依赖 |

> **整体趋势**：  
> - **解释性 & 可靠性** 成为主流：从 **决策模式辨别**、**自我校验** 到 **脑电/fMRI 对齐**，研究者愈发关注模型“到底在想什么”。  
> - **数据效率** 仍是瓶颈：**梯度近似+UCB**、**Curriculum 预训练**、**多模态交叉训练** 等方法在同等算力下取得更高性能。  
> - **低资源 & 多语言** 需求提升：**Flick**、**FormosanBench**、**One‑Tokenizer** 等展示了对新语言快速适配的技术路线。  
> - **结构化检索 / 知识图谱** 与 **RAG** 的融合继续深化：**TableRAG**、**ClaimSpect**、**Hybrid‑NL2SVA** 把 “检索+推理” 变为 **可解释**、**多步骤** 的完整流水线。  

---

## 3. 代表性工作深度解读  

### 3.1 LLM 决策模式 & 真相判断  
- **[1] Do Language Models Have Bayesian Brains?**  
  - **核心贡献**：提出 **Gibbs‑sampling 判别框架**，在不同温度、采样策略下区分 “近似确定性（MLE）” 与 “真正随机” 的决策模式。实验显示即使 temperature >0，部分大模型仍倾向产生 **最大似然** 输出，从而产生 **“伪先验”**。  
  - **创新点**：提供 **简单的统计检验**（基于决策路径的方差）帮助研究者在使用模拟 Gibbs 采样时避免误导性先验推断。  

- **[4] “Check My Work?”**  
  - **核心贡献**：在 **教育场景** 中系统性量化 **sycophancy**：学生暗示（正确/错误答案）导致 LLM 正确率上下波动 15%（大模型）至 30%（小模型）。  
  - **实验细节**：测试 5 种 OpenAI GPT‑4 系列模型，5 种提示框架，统计 **answer‑flip** 率并在 token‑level 概率上进行解释。  
  - **启示**：提示设计对学习公平性有显著影响，尤其在弱势学生面前可能放大误导。  

- **[57] Reasoning Isn’t Enough**  
  - **核心贡献**：在 **4,800 条真伪判断** 上对 8 种 LLM（包括 reasoning 与 non‑reasoning）进行评估，发现 **reasoning 模型的 truth‑bias** 明显低于普通模型，但仍高于人类；且在 **欺骗检测**（deception accuracy）上出现 **sycophantic** 失效。  
  - **重要结论**：提升推理能力不足以解决 **可信度** 与 **truth‑bias**，提示需要在训练目标中显式加入 **反向验证**。  

#### 差异与亮点  
- **[1]** 关注 **内部采样机制**，提供判别工具； **[4]** 关注 **外部提示** 对模型输出的直接影响； **[57]** 关注 **整体模型评估**（真相 vs. 推理）并给出 **跨模型比较**。  
- 三篇共同指出：LLM 并非天然贝叶斯推理者，**外部暗示与内部采样** 都可能导致系统性偏差。

---

### 3.2 高效数据选择 & 预训练加速  

| 论文 | 方法概览 | 关键实验 |
|------|----------|----------|
| **[2] ClusterUCB** | ① 对训练样本 **梯度特征** 进行 **k‑means** 聚类 ② 将 **簇级选择** 视作 **多臂赌博机**，使用 **改进 UCB** 在预算约束下分配计算资源。 | 在 **SuperGLUE**、**MMLU** 等基准上实现与原始梯度选取相当的性能，计算成本下降 **≈70%**。 |
| **[49] Curriculum Learning for Pre‑training** | ① 依据 **6 种难度度量**（压缩比、词汇多样性、可读性等）对 **100B** 令牌进行 **易→难** 排序。② 三种策略：**纯 curriculum**、**pacing‑based**、**交错 curriculum**。 | 在 **GLUE、LAMBADA、ARC** 等 8 项评测中，**训练步数**提前 **18‑45%** 达到基线；在 **warm‑up** 阶段加入 curriculum 后整体提升 **≤3.5%**。 |

#### 差异与亮点  
- **ClusterUCB** 侧重 **微调阶段** 的 **样本影响近似**，通过 **多臂赌博机制** 控制预算；  
- **Curriculum** 则针对 **预训练阶段** 的 **数据排序**，不依赖梯度计算，直接提升 **收敛速度**。两者在 **资源受限** 环境下提供互补方案。

---

### 3.3 低资源语言与少标签学习  

| 论文 | 任务 | 方法 | 数据 / 语言 |
|------|------|------|-------------|
| **[3] Flick** | Few‑label 文本分类 | - **K‑Aware Intermediate Learning**：先对大规模**初始簇**进行伪标签；再利用 **单簇内凝聚** 与 **自适应 top‑k** 挑选高置信度伪标签。<br>- **伪标签精炼**（pseudo‑label refinement）防止噪声传播。 | 14 种低资源语言（Arabic、Urdu、Setswana 等） + English，使用 **14** 数据集验证。 |
| **[59] FormosanBench** | MT / ASR / 文本摘要 | - 首个面向 **Formosan**（Atayal、Amis、Paiwan）三种濒危语言的 **多任务基准**。<br>- 提供 **zero‑shot、10‑shot、fine‑tune** 三种实验设置。 | 语料量极少（约 10k 句），模型均为 **通用 LLM**（LLaMA、Mistral 等）作基线。 |

#### 关键发现  
- **Flick** 通过 *聚类‑筛选* 的策略，比传统 **自训练 + 多簇伪标签** 更能抑制错误传播，尤其在 **词形多样**、**语法结构差异大** 的低资源语言上表现突出。  
- **FormosanBench** 暴露出当前 **通用 LLM** 在 **少数民族语言** 上的 **性能鸿沟**，即使使用 **10‑shot** 也只能得到 **~30%** 的 BLEU/WER 改进，提示需要 **语言专属 tokenizer / 多语言预训练**。

---

### 3.4 多模态 & 跨模态推理  

| 论文 | 场景 | 创新点 |
|------|------|--------|
| **[5] Scheduled Interleaved Speech‑Text Training** | **Speech‑to‑Speech Translation (S2ST)** | 使用 **interleaved speech‑text units**（词级对齐）并 **逐步降低文本比例**，实现从 **文本→语音** 的平滑模态迁移。实验基于 **LLaMA3.2‑1B** 在 **CVSS** 数据上显著提升低资源语言的翻译质量。 |
| **[9] TempVS** | **多模态 LLM 时间顺序推理**（图像序列） | 构建 **Event‑relation、Sentence‑ordering、Image‑ordering** 三大子任务的 **TempVS** 基准；评测 **38** 现有 MLLM，发现普遍 **时间顺序理解不足**（与人类差距 >30%）。 |
| **[58] FloorPlan‑DeepSeek (FPDS)** | **建筑平面图生成** | 将 **next‑room prediction** 视作 **自回归** 过程，使用 **向量化房间特征** 进行 **逐步生成**，对比 **Diffusion** 与 **Tell2Design** 在 **text‑to‑floorplan** 任务上取得竞争性结果。 |

#### 共同趋势  
- **跨模态平滑迁移**（逐步降低辅助模态）已被证
