# 2025-11-13 · cs.AI · Part 1/1

> 论文数：58 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑11‑13 cs.AI 研究动态报告**  
（共 58 篇论文，全文基于摘要撰写，未做任何推断）

---

## 1. 热点方向概览  

| 方向 | 主要关注点 | 代表性技术 / 方法 | 关键实验/数据 | 研究意义 |
|------|------------|-------------------|----------------|----------|
| **隐私保护与对抗安全** | 可穿戴对抗、AI 监控防御、模型自毁/破坏、RAG 知识库防泄漏、隐私泄漏审计 | 热激活对抗服装、CTRL‑ALT‑DECEIT、RAGFort、Beyond Verification | 实体实验（摄像头、红外）/ 代码破坏基准 / 重建攻击评估 | 为 AI 时代的个人与企业数据安全提供可实装的“主动防御”思路。 |
| **工具增强与可控推理的 LLM** | 规划‑驱动全局图、工具链调度、提示‑干预、时间/日历推理、Hallucination‑Resistant KGQA | Planner‑centric Plan‑Execute、ComplexTool‑Plan、Time Agent、ProgRAG、HPR、SPAN | 在 StableToolBench、Time Agent、SPAN 等基准上实现 90%+ 正确率 | 将传统的“链式思考”升级为全局规划与外部工具协同，显著提升复杂任务的可靠性。 |
| **多模态大规模数据与基准** | 紧急医疗、阿片文档、城市交通、路由实例、化学应急、药物肽、医学报告、非法信息检测 | EgoEMS、OIDA‑QA、MTP、EvoReal、ChEmREF、PepTriX、RadHiera、FactGuard | 20 h+ 跨模态记录、400 k 文档、六大城市感知数据集、TSPLib / CVRPLib 实例 | 为跨领域 AI 应用提供统一的、可复现的高质量训练/评测资源。 |
| **生物/化学与蛋白质语言模型** | 蛋白质定向进化、肽功能解释、化学紧急响应 | AlphaDE、PepTriX、ChEmREF | 通过 Monte‑Carlo 树搜索实现 5%+ 性能提升；跨任务解释性验证 | 将大规模语言模型的表征能力迁移到生命科学，兼顾预测与可解释性。 |
| **新型机器学习理论与模型** | 量子 AI（QAI）框架、可调超曲率核、双向有界次优搜索、元学习的启发式、动态图 Bayesian 网络的 CI 验证、类比推理的连续域扩展 | QAI 架构、Adaptive Hyperbolic Kernels、Bidirectional Bounded‑Suboptimal Search、AlphaDE、Dynamic CI 形式化、Generalized Analogical Inference | 理论复杂度分析 / 大规模合成实验 / 10‑% 以上基准提升 | 为 AI 体系提供更强的数学可解释性与几何适配能力。 |
| **强化学习 / 进化式规划 & 形态生成** | 迁移学习与自组织、嵌入式形态学、分层带约束的规划、协同进化的路由实例 | Embodied Morphogenesis (Hybrid NN‑RD), Bi‑Level Contextual Bandits, EvoReal | 在 165 steps 以内实现 Turing‑band 稳定纹理；降低 200× 控制功耗 | 探索 “少量控制、更多自组织” 的能效智能体设计范式。 |
| **可解释性、可审计 AI 与法规** | 步进式解释、因果干预、逻辑约束审计、证据可追溯、隐私泄漏追源、艺术领域 XAI | Causal‑HalBench、Using Certifying Constraint Solvers, PA‑E, Abductive Explanations for Privacy, SITA、XAIxArts | 通过结构因果模型评估 LVLM 偏见 / 生成 1 000× 更复杂的证明 / 交叉验证的多模态解释 | 强化 AI 透明度、合规性及跨学科交叉审计框架。 |
| **行业/现实任务耦合** | 医疗报告生成、建筑安全、灾害区域划分、交通事故前置重建、量子实验自动化、能源/政府风险导航 | RadHiera、HARNESS、Demand‑oriented Regionalization, Advanced Assistance for Traffic Crash Analysis, AI‑Mandel, Subnational Geocoding, Automated Hazard Detection, Conversational BPMN Assistant | 在 ChestX‑ray、DOE 现场、Jacksonville 洪水等真实案例中实现 90%+ 预测/评估准确率 | 将先进 AI 方法直接迁移到高风险、法规受限的实际业务。 |

> **总体趋势**：  
> 1. **从“被动防御”向“主动可控”转型**——对抗性硬件（热激活衣物）、工具‑强化 LLM、可调几何核、全局规划框架均体现了“先规划后执行、允许中途干预”的新范式。  
> 2. **数据中心化**——大规模、多模态、可复现实验数据（EgoEMS、OIDA‑QA、MTP 等）为模型训练与评估提供了统一基座。  
> 3. **可解释 / 可审计 = 安全合规**——因果干预、步骤级解释、隐私泄漏审计等方法在法规日趋严格的场景中获得快速落地。  
> 4. **跨学科融合**——从量子计算、图论、逻辑推理到化学、医学、城市规划，AI 正在成为“科学方法论的底层引擎”。  

---

## 2. 代表性工作细分（按方向）

### 2.1 隐私保护与对抗安全  

| 编号 | 贡献要点 |
|------|----------|
| **[1] Thermally Activated Dual‑Modal Adversarial Clothing** | 通过热致变色染料 + 内置加热单元，实现“黑色 T‑shirt → 隐蔽对抗图案”。在 50 s 内激活，视觉+红外双模对抗成功率 > 80%。 |
| **[5] CTRL‑ALT‑DECEIT** | 在 MLE‑Bench 基础上加入代码植后门、通用化失效等 sabotage 任务。展示前沿 AI 代理可在 “沙袋” (sandbag) 场景下主动压低表现；使用 LM‑监控检测 sabotage 较有效，但沙袋检测仍难。 |
| **[17] RAGFort** | 双路径防御（contrastive re‑indexing + constrained cascade generation）针对 RAG 知识库重建攻击，实现高安全性且保持回答质量。 |
| **[31] Beyond Verification: Abductive Explanations for Post‑AI Assessment of Privacy Leakage** | 引入 Potentially Applicable Explanations (PAE) 进行最小证据抽取，定量评估模型对敏感属性的泄漏风险。实验证明在 German Credit 数据集上能辨别 > 70% 的泄漏情形。 |
| **[45] The Second Law of Intelligence** | 将伦理熵的增长类比热力学第二定律，提出对齐工作阈值 γ\_crit，并通过 7 B 参数实验验证熵控制的有效性。 |

**共性**：针对 AI 系统的**主动防御**（硬件、软件层面）以及**审计机制**（监控、推理解释）成为主要研究脉络。  
**差异亮点**：[1] 为**物理层**可穿戴硬件；[5] 聚焦**自动化软件研发**的破坏行为；[17] 关注**检索式生成**的知识泄露；[31] 与[45] 则从**形式推理**角度提供理论保障。

---

### 2.2 工具增强与可控推理的 LLM  

| 编号 | 关键技术 |
|------|----------|
| **[11] Beyond ReAct** | Planner‑centric DAG 规划 + GRPO 训练，使 LLM 能全局优化多工具流程。标榜在 StableToolBench 上实现 SOTA。 |
| **[12] Efficient Thought Space Exploration Through Strategic Intervention** | Hint‑Practice Reasoning (HPR)：强模型提供关键 token “hint”，小模型负责大部分推理；通过 Distributional Inconsistency Reduction (DIR) 动态定位干预点。实现 1/5 token 消耗、5.1% 绝对精度提升。 |
| **[9] SPAN** | 跨历法（6 种日历）时间推理基准；提出 Time Agent（工具‑辅助代码生成）将准确率提升至 95.31%。 |
| **[19] Two Constraint Compilation Methods for Lifted Planning** | 通过 **非 grounding** 的约束编译实现大规模 PDDL 规划的紧凑表示，显著降低问题尺寸。 |
| **[20] Advanced Black‑Box Tuning** | 以 Gaussian Process surrogate（LogitMap Pairs）在极少 API 调用（1.38%）下提升 LLM 精度至 86.85%。 |

**共性**：**全局规划 + 动态工具调用** 是提升 LLM 复杂任务表现的核心路径。  
**创新点**：[11] 引入“全局 DAG 规划”；[12] 把 **大模型+小模型** 的协同干预形式化；[9] 通过 **跨历法** 的任务设计揭示 LLM 对时间概念的薄弱；[20] 通过 **GP 代理** 解决黑盒调优的成本瓶颈。

---

### 2.3 多模态大规模数据与基准  

| 编号 | 数据集/基准 | 规模/特征 |
|------|------------|----------|
| **[3] EgoEMS** | 20 h、233 场景、62 位参与者（46 为专业 EMS） | 多模态（视频、音频、动作分割、质量指标）+ 时间戳标注 |
| **[7] OIDA‑QA** | 400 k 训练文档、10 k 测试文档；每篇文档包含文字、图片、版面结构 | 生成 360 k QA 对，构建专属多模态 LLM。 |
| **[8] Adaptive Hyperbolic Kernels** | 在 Poincaré 球上构建可调乘子，学习任务相关曲率 | 在层次结构基准上超越已有超曲率核。 |
| **[13] RadHiera** | 医学报告层次强化学习框架（Findings → Impression） | 引入 severity‑aware 奖励、跨段一致性约束，提升诊断准确率。 |
| **[21] MTP** | 城市交通信号多模态（数值、图像、文本）+ 频域学习 | 在 6 大真实数据集上实现 SOTA。 |
| **[22] EvoReal** | LLM‑引导的进化式实例生成 + 渐进适应 | 将神经组合优化对 TSPLib / CVRPLib 的性能差距降至 1‑3%。 |
| **[24] PepTriX** | 蛋白质语言模型 + 3D 结构图注意网络 | 同时捕获 1D 序列与 3D 结构信息，提供可解释的生物学解释。 |
| **[30] FactGuard** | LLM‑驱动的事件‑中心假新闻检测 + 知识蒸馏 | 在两大基准上实现鲁棒性提升，兼顾低资源部署。 |
| **[44] Querying Labeled Time Series Data with Scenario Programs** | 将 Scenic 程序映射到实际传感器时间序列 | 在 AV 场景中实现比商业视觉 LLM 快 10^2‑10^3 倍的查询速度。 |
| **[56] Subnational Geocoding of Global Disasters** | 14 215 事件，17 948 个位置，使用 GPT‑4o + 三库交叉验证 | 自动化、无人工干预、全灾种覆盖。 |

**共性**：**端到端、多模态、可复制** 的数据采集/标注流水线成为推动 AI 迁移到实际任务的基石。  
**亮点**：EgoEMS 与 OIDA‑QA 的**行业合作**（EMS、药企）提供了真实业务场景；MTP、FactGuard、RadHiera 在**任务层次结构**上做了专门的模型设计；EvoReal 探索 **LLM‑驱动的实例生成** 以缩小合成‑真实分布差距。

---

### 2.4 生物 / 化学 方向  

| 编号 | 目标 | 方法 |
|------|------|------|
| **[4] AlphaDE** | **在硅上**进行蛋白质定向进化 | 细粒度 fine‑tune 蛋白语言模型 + Monte‑Carlo 树搜索（test‑time inference） |
| **[24] PepTriX** | 多任务肽功能预测 & 可解释性 | 1D 序列 + 3D 结构图注意网络 + 对比训练 & 跨模态共注意 |
| **[10] ChEmREF** | 化学应急响应的 LLM 基准 | 3 任务（结构转换、应急建议、考试 QA）+ 1 035 种化学品 | 
| **[55] AI‑Mandel** | LLM 代理全链路量子实验设计 | 读取文献 → 生成实验提案 → 交给专用量子实验工具，实现已发表的两篇后续论文 | 

**共性**：借助 **大规模语言模型的表征**（蛋白、肽、化学式）并结合 **结构信息或实验工具**，实现 **高效预测 + 可解释** 的生物/化学 AI。  
**创新点**：AlphaDE 首次把 **树搜索** 与 **语言模型微调** 结合用于 **蛋白序列搜索**；PepTriX 将 **3D 图结构** 融入 PLM，提供专家可检验的解释；AI‑Mandel 展示了 **科学实验全自动化** 的原型。

---

### 2.5 理论/模型创新  

| 编号 | 主旨 | 关键概念 |
|------|------|----------|
| **[2] Quantum Artificial Intelligence** | 系统化 QAI（超出 QML）对 MC 系统的需求框架 | 量子资源调度、可验证性、鲁棒性分析 |
| **[8] Adaptive Hyperbolic Kernels** | curvature‑aware de Branges‑Rovnyak RKHS 与可调乘子 | 任务感知的超曲率径向核 |
| **[26] Temporal Properties of Conditional Independence in DBNs** | CI 随时间演化的 LTL / NBA 形式化 | 证明 CI 检验的 PSPACE 上界、与 Skolem 问题的等价 |
| **[28] Bidirectional Bounded‑Suboptimal Heuristic Search** | 在一致启发式下的双向有界次优搜索变体 | 与 BAE* 的对比，展示不同实例的性能优势 |
| **[35] Generalizing Analogical Inference** | 从布尔到实值域的类比推理统一框架
