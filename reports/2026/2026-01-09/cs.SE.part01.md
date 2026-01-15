# 2026-01-09 · cs.SE · Part 1/1

> 论文数：25 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑01‑09 cs.SE 研究动态报告  

**数据来源**：本报告基于 arXiv 当天（2026‑01‑09）cs.SE 类别下 25 篇论文的标题与摘要。所有阐述均严格依据原文，未进行任何推测或添油加醋。  

---  

## 1. 热点方向概览  

| 主题 | 代表性论文（编号） | 关键技术/概念 |
|------|-------------------|--------------|
| **LLM‑驱动的软件工程安全与可靠性** | 3 (STELP)、4 (RoFTCodeSum)、6 (LIDL)、12 (Bias‑Neuron)、17 (EET)、21 (PCapGen) | 安全转译、可读性鲁棒的摘要、知识图谱+多Agent、神经元层面去偏、经验驱动早停、隐私说明生成 |
| **LLM 在软件开发生产力提升中的应用** | 5 (DOM‑LLM), 8 (Test‑Oracle), 9 (Policy‑as‑Code), 10 (Package‑Aware Completion), 15 (RAG‑Explanation), 20 (AuDoPEDA) | 自动DOM优化、测试oracle生成、政策即代码、仓库层级代码补全、检索增强生成解释、自动化EDA代码改进 |
| **结构化测试、验证与缺陷检测** | 1 (SaFUZZ), 2 (MIP‑BasisPath), 13 (Drivora), 16 (StriderSPD), 18 (SSR), 25 (Bug‑Severity) | 状态感知模糊、整数规划路径集、统一搜索测试平台、结构导向二进制补丁检测、DeFi Staking 逻辑缺陷、机器学习故障严重度预测 |
| **软件供应链与合规透明** | 11 (SBOM adherence), 14 (AIBoMGen), 23 (SAFER) | 标准遵循差距评估、AI 物料清单生成、AI 安全需求模型驱动分析 |
| **新兴技术领域的工程实践** | 22 (Quantum Patterns), 24 (Green Software) | 量子软件模式抽取、绿色软件实践经验 |

> **总体趋势**：LLM 已从“助力代码生成”向“保障代码安全、提升可解释性、嵌入系统治理”全面渗透；同时，传统的软件验证（模糊测试、结构化路径分析、二进制补丁检测）与 LLM 技术相结合，形成了“LLM + 硬核安全/测试” 的新范式。  

---  

## 2. 代表性工作及细分主题  

### 2.1 LLM‑驱动的代码安全与鲁棒性  

| 编号 | 题目 | 贡献与方法 | 实验/评估 |
|------|------|-----------|-----------|
| **3** | **STELP: Secure Transpilation and Execution of LLM‑Generated Programs** | 提出 **STELP**：先对 LLM 生成的代码进行安全转译（删除危险 API、插入沙箱检查），再在受控执行环境中运行。通过 **人类验证的不安全代码片段数据集** 进行基准，比较安全性、正确性与执行时延。 | 在公开数据集上，STELP 的安全执行成功率显著高于现有方法，且延迟增长有限。 |
| **4** | **Readability‑Robust Code Summarization via Meta Curriculum Learning** | 发现现有代码摘要模型在**可读性差**（变量/函数名被混淆）时性能急剧下降。提出 **RoFTCodeSum**：基于 **curriculum + meta‑learning**，逐步在训练集中加入更难的混淆代码，元梯度更新使模型同时提升准确率和对可读性扰动的鲁棒性。 | 在多套代码摘要基准（含人工混淆数据）上，RoFTCodeSum 在BLEU、ROUGE 上均优于 GPT‑4o、DeepSeek‑V3，且鲁棒性提升约 15%。 |
| **6** | **LIDL: LLM Integration Defect Localization via Knowledge Graph‑Enhanced Multi‑Agent Analysis** | 构建 **代码知识图**（源代码、提示、配置文件）并加上 LLM‑感知的注解；三个 Agent 产生 **错误证据**（运行时异常、模型输出差异、静态分析），随后进行 **反事实验证** 过滤假阳性。 | 在 146 个真实缺陷（105 项 GitHub 项目）上，Top‑3 准确率 0.64、MAP 0.48，提升 64.1% 并降低 92.5% 成本。 |
| **12** | **Tracing Stereotypes in Pre‑trained Transformers: From Biased Neurons to Fairer Models** | 将 **“biased neuron”** 概念与 **knowledge neuron** 类比，构造 9 类偏见三元组数据集；使用 **神经元归因** 找出携带偏见的神经元并通过 **抑制**（权重置零）降低偏见。 | 在 BERT 上的 SE 任务（代码补全、缺陷预测）中，抑制后偏见指标下降显著，模型性能几乎不受影响。 |
| **17** | **EET: Experience‑Driven Early Termination for Cost‑Efficient Software Engineering Agents** | 从历史 issue‑resolution 记录抽取 **结构化经验**，在 SE Agent（基于 LLM）生成补丁/答案时预测是否已达“足够好”，提前终止无效迭代。 | 在 SWE‑bench Verified 上，成本下降 19‑55%（平均 32%），分辨率率下降 ≤0.2%。 |

**比较与亮点**  

- **安全层次**：STELP 关注 **运行时安全**（沙箱、转译），LIDL 关注 **根因定位**（跨层依赖），EET 关注 **成本效益**，RoFTCodeSum 则聚焦 **输入噪声鲁棒**。  
- **技术手段**：STELP 使用 **代码转译 + 执行监控**；LIDL 采用 **知识图 + 多Agent 融合**；RoFTCodeSum 结合 **Curriculum + Meta‑Learning**；EET 则是 **经验驱动的 early‑stop 判定**。  
- **评估规模**：LIDL（146 实例）> STELP（公开基准）> RoFTCodeSum（多个公开摘要数据）> EET（SWE‑bench）> Bias‑Neuron（BERT 小规模实验）。  

### 2.2 LLM 在软件开发生产力提升（代码、测试、文档、治理）  

| 编号 | 题目 | 任务/场景 | 方法亮点 |
|------|------|----------|----------|
| **5** | **Evaluating the Use of LLMs for Automated DOM‑Level Resolution of Web Performance Issues** | 自动化 **DOM** 优化（SEO、可访问性、加载性能） | 将 **DOM 树 + Lighthouse 报告** 作为提示，九种 LLM 生成修改方案；对比多模型的改进幅度（如 GPT‑4.1 在 Initial Load 降幅 ~48%）。 |
| **8** | **Understanding LLM‑Driven Test Oracle Generation** | 基于 LLM 创造 **测试 Oracle**（判定正确行为） | 系统性实验不同 **prompt** 与 **上下文** 组合，评估 oracle 的缺陷捕获率与误报率。 |
| **9** | **An Empirical Study of Policy‑as‑Code Adoption in Open‑Source Software Projects** | 探索 **PaC**（Policy‑as‑Code）在开源项目中的使用 | 采集 399 项仓库，利用 LLM 辅助分类管线构建 **5 大类、15 小类** 体系；发现 OPA 与 Gatekeeper 的强耦合。 |
| **10** | **Package‑Aware Approach for Repository‑Level Code Completion in Pharo** | 代码补全（跨包全局名称） | 新的层次搜索启发式：**包→同仓库→全局**，在 Pharo 中提升 MRR。 |
| **15** | **From Issues to Insights: RAG‑based Explanation Generation from Software Engineering Artifacts** | 依据 **Issue‑tracking** 自动生成 **解释性文档** | 采用 **Retrieval‑Augmented Generation**（检索 + LLM 生成），在 GitHub 项目实验中 90% 与人工解释对齐。 |
| **20** | **Automated QoR improvement in OpenROAD with coding agents** | 使用 LLM 改进 **EDA（OpenROAD）** 设计质量 | 基于 LLM 的 **闭环编码系统**（读取仓库 → 提出改进 → 提交 diff），在 PPA 指标上实现显著提升（wirelength‑5.9% 等）。 |
| **21** | **Automated Generation of Accurate Privacy Captions From Android Source Code Using Large Language Models** | 生成 **隐私说明**（Privacy Caption） | 两阶段：① 精准抽取实现隐私行为的代码片段；② LLM 生成简洁、完整的自然语言说明。专家评审满意度 ≥71%。 |
| **25** | **Bug Severity Prediction in Software Projects Using Supervised Machine Learning Models** | 预测 **Bug 严重度**（自动分流） | 对比线性模型、梯度提升树、DistilBERT 等，重点关注 **不平衡校正** 与 **特征抽取**（TF‑IDF、n‑grams）。 |

**共性与差异**  

- **输入来源**：DOM 优化（5）使用 **页面结构 + 性能审计**；代码补全（10）侧重 **仓库层级结构**；隐私说明（21）聚焦 **源代码上下文**；解释生成（15）利用 **Issue 文本+历史讨论**。  
- **模型使用方式**：5、8、15、21 均为 **直接生成**（Prompt‑to‑output），而 9、10、20 则把 LLM 当作 **辅助推理/过滤**（分类、检索、代码审查）。  
- **评估维度**：大多数工作提供 **准确率 / 改进幅度**（如 5 中的加载时间下降），少数提供 **人类评审**（21 中 71% 选中率）。  

### 2.3 结构化测试、缺陷检测与安全评估  

| 编号 | 题目 | 关键技术 | 实验对象 |
|------|------|----------|----------|
| **1** | **Uncovering Failures in Cyber‑Physical System State Transitions: A Fuzzing‑Based Approach Applied to sUAS** | **SaFUZZ**：状态感知模糊、自动 Fault Tree 生成 | 在高保真 sUAS 仿真 + 实机场景发现多处未捕获的状态转移错误 |
| **2** | **Rethinking Basis Path Testing: Mixed Integer Programming Approach for Test Path Set Generation** | **MIP**（整体最优）+ **Incremental MIP**（可扩展） | 对真实代码和大规模合成控制流图，100% 生成完整基路径，计算成本可接受 |
| **13** | **Drivora: A Unified and Extensible Infrastructure for Search‑based Autonomous Driving Testing** | **OpenScenario** 统一场景描述 + Evolutionary 搜索引擎 + 多 ADS 接口 | 在 CARLA 上并行执行数千场景，支持 12 种 ADS，提供开源基准 |
| **16** | **StriderSPD: Structure‑Guided Joint Representation Learning for Binary Security Patch Detection** | **LLM + 图适配器** 融合汇编与伪代码结构，双阶段训练 | 新建的二进制补丁基准（项目、领域不交叉），在闭源二进制上验证有效性 |
| **18** | **SSR: Safeguarding Staking Rewards by Defining and Detecting Logical Defects in DeFi Staking** | **LLM‑驱动的结构化模型** + 静态分析 | 在 15 992 合约中检测 22.24% 存在逻辑缺陷，精度 92.31% |
| **25** | **Bug Severity Prediction…** | **监督机器学习**（包括 Transformer） | Eclipse Bugzilla 数据，评估指标多维度（AUC‑ROC、F1） |

**共同点**：  
- **自动化** 与 **可解释性** 是核心目标。SaFUZZ 通过 Fault Tree 让工程师可视化故障因子；Drivora 用统一的 OpenScenario 保证场景可复现；StriderSPD 用图结构解释二进制补丁的语义。  
- **技术融合** 越来越明显：MIP 与结构化测试、LLM 与二进制分析、LLM 与 DeFi 静态检查等，形成 **LLM + 传统验证** 的新组合。  

### 2.4 供应链、合规与安全需求工程  

| 编号 | 题目 | 关注点 | 关键发现 |
|------|------|--------|----------|
| **11** | **A Large Scale Empirical Analysis on the Adherence Gap between Standards and Tools in SBOM** | SBOM 标准遵循度、工具一致性、信息准确性 | 6 种工具对 55 444 份 SBOM 的产出中，跨工具一致率仅 7‑13%；许可证信息准确率 <20%。 |
| **14** | **AIBoMGen: Generating an AI Bill of Materials for Secure, Transparent, and Compliant Model Training** | 为 AI 模型训练生成 **AIBOM**（签名、可追溯） | 通过哈希、数字签名、in‑toto 证明，检测到所有未授权修改，运行时开销可忽略。 |
| **23** | **Foundational Analysis of Safety Engineering Requirements (SAFER)** | 自动化安全需求映射、冲突检测 | 在无人机系统案例中，SAFER 能定位需求缺失/重复/矛盾，显著提升安全需求分析效率。 |
| **24** | **Putting green software principles into practice** | 实际绿色软件实践（云端 Serverless 成本驱动优化） | 通过成本视角引导能源效率改进，提出若干可迁移的绿色软件原则。 |

**趋势解读**：  
- **供应链可追溯性** 正在从传统 SBOM 向 **AI‑专属 AIB
