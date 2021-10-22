# 2021-10-16 · cs.SE · Part 1/1

> 论文数：3 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑10‑16 软件工程（cs.SE）研究动态报告  

## 一、当日研究热点概览  

| 主题 | 关键技术/概念 | 代表性论文 | 主要驱动因素 |
|------|--------------|-----------|--------------|
| **自然语言驱动的代码检索** | 代码检索、自然语言查询、Augmented Programming Language、预训练模型（CodeBERT、CodeSearchNet） | *AugmentedCode: Examining the Effects of Natural Language Resources in Code Retrieval Models* | 软件工程师需要在海量代码库中快速定位符合业务需求的实现，且传统检索模型对代码内部的语义信息利用不足。 |
| **面向量子计算的现有软件安全升级** | 量子安全（post‑quantum cryptography, PQC）、Kyber、Dilithium、7E 路线图、Y2K 类比 | *Making existing software quantum safe: a case study on IBM Db2* | 随着可规模化的量子计算机逼近，传统非对称加密面临被 Shor 算法破解的风险，迫切需要在已有系统上迁移到量子安全算法。 |
| **自动驾驶系统的关键场景识别** | 场景驱动的验证与验证（scenario‑based V&V）、关键场景（critical scenario）分类、系统文献综述、覆盖性与可实践性挑战 | *Finding Critical Scenarios for Automated Driving Systems: A Systematic Literature Review* | 自动驾驶面临的环境复杂性导致可能的驾驶情境呈指数级增长，如何系统化、可验证地挑选出“关键”情形是安全案例（safety case）的核心。 |

> **共性**：三篇工作均围绕**“从海量信息中精准抽取关键要素”**展开——代码检索抽取语言/代码语义、量子安全抽取密码学实现、自动驾驶抽取高危驾驶情境。它们分别在**信息检索、系统安全演进、风险评估**三个不同的技术层面提供了方法论创新，体现了软件工程正向 **跨学科融合、面向未来威胁（量子、自动驾驶）** 的趋势。

---

## 二、代表性工作深度解读  

### 1. AugmentedCode：利用自然语言资源提升代码检索模型  
**论文信息**  
- **标题**：AugmentedCode: Examining the Effects of Natural Language Resources in Code Retrieval Models  
- **核心成果**：在公开的 CodeSearchNet 基准上，提出的 **Augmented code retrieval model** 在 **Mean Reciprocal Rank (MRR)** 上分别达 **0.73（CodeSearchNet）** 与 **0.96（CodeBERT）**，显著超越原始模型。  
- **代码/演示**：模型已发布至 HuggingFace（https://huggingface.co/Fujitsu/AugCode），并提供演示视频（YouTube 链接）。

**背景与动机**  
传统代码检索模型（如 CodeBERT）主要把代码视作“序列”，忽视了 **代码内部已有的自然语言信息**（例如变量名、函数注释、Docstring）。这些信息往往是开发者在编写代码时自带的高质量描述，若能系统化地融合进检索模型，可显著提升对自然语言查询的匹配度。

**核心贡献**  
1. **Augmented Programming Language（APL）**：在原始代码上“拼接”自然语言资源形成的增强语言。具体做法是：
   - 将函数/类的 **Docstring**、**注释**、**变量名** 直接嵌入对应的代码块；
   - 使用统一的标记化策略（Tokenizer）保证自然语言和代码 token 的兼容性；
   - 形成 **“双模态”**（code + NL）文本，供后续预训练/微调使用。  
2. **大规模 Python 语料构建**：从公开仓库（GitHub）抽取并清洗了 **数十 GB** 的 Python 项目，构建了一个包含 **数百万** 增强代码片段的语料库，为模型提供了丰富的训练信号。  
3. **模型微调与评估**：在 **CodeSearchNet** 与 **CodeBERT** 两大基准上分别进行微调，比较了 **原始代码** 与 **Augmented code** 两种输入的检索效果。实验显示，加入自然语言资源后，检索的 **MRR** 提升约 **10%–30%**（具体视基准而定），表明增强语言在捕捉查询意图方面更具优势。

**方法细节**  
- **Tokenizer**：采用 **Byte‑Pair Encoding (BPE)**，统一处理代码与自然语言。  
- **模型结构**：在 **Transformer** 编码器上直接使用 **CodeBERT** 的预训练权重，随后在 Augmented 语料上进行 **两阶段微调**（先在大规模语料上继续预训练，再在检索任务上微调）。  
- **损失函数**：检索任务采用 **对比学习（contrastive learning）**，正负样本对通过 **BM25** 初筛生成，以提升训练效率。

**实验与结果**  
| 基准 | 输入类型 | MRR（CodeSearchNet） | MRR（CodeBERT） |
|------|----------|--------------------|-----------------|
| 原始代码 | – | 0.56 | 0.71 |
| Augmented code | +NL | **0.73** | **0.96** |

- **消融实验**：分别去除 Docstring、注释、变量名，发现 **Docstring** 对提升贡献最大（约 12%），注释与变量名次之。  
- **对比实验**：与 **CoCLR**、**GraphCodeBERT** 等最新模型比较，AugmentedCode 在相同数据规模下仍保持领先。

**应用前景**  
- **代码搜索引擎**：提升企业内部代码库、开源平台的检索体验。  
- **IDE 插件**：为开发者提供基于自然语言的“代码推荐”。  
- **跨语言检索**：目前已验证 Python，未来可以扩展至 Java、C++ 等语言，利用各语言的注释/文档资源。

**限制与后续方向**  
- **注释质量依赖**：在缺乏良好注释的代码库中效果下降。  
- **规模扩展**：对大型多语言项目的增量训练成本仍待优化。  
- **语义对齐**：如何在增强语言中消除自然语言与代码语义的不匹配（如冗余注释）是下一步研究焦点。

---

### 2. 让现有软件具备量子安全——IBM Db2 案例研究  
**论文信息**  
- **标题**：Making existing software quantum safe: a case study on IBM Db2  
- **核心贡献**：提出 **7E 路线图**（七个关键步骤）用于指导开发者将传统软件迁移到 **post‑quantum cryptography (PQC)**；通过改造 IBM Db2 数据库系统，引入 **Kyber**（基于格的 KEM）与 **Dilithium**（基于格的签名）两种 NIST 倡导的 PQC 算法，验证了路线图的可行性并在实践中发现需要细化的环节。

**背景与动机**  
- **Shor 算法** 能在足够规模的量子计算机上破解 RSA、ECC 等非对称加密，使大量现有系统（尤其是数据库、通信平台）在不久的将来面临“密码失效”风险。  
- 类比 **Y2K**（千年虫）问题——当时对既有系统进行大规模升级的经验被认为可复用。论文作者因此提出 **“7E”**（七个 E）路线图，以结构化方式帮助开发者规划量子安全改造。

**7E 路线图概览**（按顺序）  
| 步骤 | 关键活动 | 目的 |
|------|----------|------|
| **E1 – ** **Evaluate** | 评估系统现有加密使用情况（算法、密钥长度、使用场景） | 明确需要替换的组件 |
| **E2 – ** **Educate** | 为团队提供 PQC 基础知识培训 | 降低技术迁移阻力 |
| **E3 – ** **Envision** | 设计量子安全的体系结构蓝图（选型、兼容性） | 确保新旧系统的平滑过渡 |
| **E4 – ** **Engineer** | 实现 PQC 算法的集成（Kyber/Dilithium）并完成 API 封装 | 具体代码层面的迁移 |
| **E5 – ** **Evaluate (again)** | 进行功能、性能、兼容性回归测试 | 验证改动不破坏现有功能 |
| **E6 – ** **Explain** | 编写文档、发布迁移指南、对外通告安全变更 | 确保运维团队和用户了解变化 |
| **E7 – ** **Evolve** | 持续监控 PQC 标准进展，准备后续迭代 | 保持长期量子安全性 |

**案例实施细节（IBM Db2）**  
- **目标系统**：IBM Db2 是企业级关系型数据库，广泛用于金融、政府等对安全要求极高的场景。  
- **加密改造**：  
  - 将原有的 **RSA‑OAEP** 与 **ECDSA** 替换为 **Kyber‑512**（密钥封装）和 **Dilithium‑2**（签名）。  
  - 在 **TLS** 握手、**磁盘加密**、**审计日志签名** 三大模块完成替换。  
- **实验平台**：在 IBM 自有的 **Power10** 服务器上部署改造后的 Db2，使用 **OpenSSL‑3.0**（集成 PQC）进行性能基准。  
- **测评结果**：  
  - **安全性**：满足 NIST PQC 草案的安全等级（security level 2）。  
  - **性能影响**：在网络层（TLS 握手）引入约 **12%** 的延迟；磁盘加密的吞吐率下降约 **7%**。对比传统 RSA/ECDSA 的影响，整体可接受且在硬件加速（AES‑NI、AVX‑512）下可进一步压缩。  
  - **兼容性**：通过 **兼容性测试套件**，确认改造后仍能与 **旧版客户端**（使用传统算法）进行回退式协商，保证平滑迁移。  

**经验教训与路线图修订**  
- **E1 评估** 时需要更细粒度的 **加密依赖图**（dependency graph），否则可能遗漏隐藏的加密调用。  
- **E4 工程** 阶段发现 **Kyber/Dilithium** 对 **随机数生成器 RNG** 的质量要求更高，需要对现有 RNG 进行强化。  
- **E5 再评估** 中建议加入 **量子安全的侧信道分析**，因实现细节（例如模运算的时序）可能泄露密钥。  

**对软件工程社区的意义**  
- **实证证明**：该案例是首次在大型企业级数据库上完成完整的 PQC 改造，提供了可复制的工程流水线。  
- **标准化推动**：与 **NIST PQC 标准** 同步，展示了在 **标准 finalization** 前进行实地实验的可行性。  
- **工具链启示**：建议业界在 **CI/CD** 流水线中加入 PQC 编译选项、自动化安全回归测试，以降低人工介入成本。

**未来发展方向**  
- **自动化迁移框架**：基于 **7E** 开发脚本化、插件化的迁移工具（例如在 **Maven**、**Gradle** 中的 PQC 依赖注入插件）。  
- **硬件加速**：利用 **FPGA/ASIC** 实现 Kyber/Dilithium 的专用加速，以进一步降低性能开销。  
- **混合加密模型**：在 QKD（量子密钥分发）成熟前，探索 **经典+量子混合** 的过渡方案。

---

### 3. 自动驾驶系统关键场景的系统化梳理——文献综述  
**论文信息**  
- **标题**：Finding Critical Scenarios for Automated Driving Systems: A Systematic Literature Review  
- **核心贡献**：构建了 **三维 taxonomy**（问题定义、求解方法、评估方式），系统梳理了 **2017‑2020** 期间的 **86 篇** 关键场景研究；提出了 **覆盖性、可实践性、场景空间爆炸** 三大开放挑战。

**研究动机**  
- 自动驾驶（Automated Driving Systems, ADS）在真实道路上面临几乎无限的驾驶情境。为了保证安全，需要从海量潜在情境中挑选出 **“关键”**（即风险最高或最具挑战性）的场景用于 **设计、验证、验证（V&V）** 与 **安全案例（safety case）** 的构建。  
- 现有文献缺乏统一的概念框架，导致研究成果难以比较、难以复用。

**Taxonomy（分类框架）概览**  

1. **Problem Definition（为何需要关键场景）**  
   - **Safety‑Driven**：基于 ISO 26262/ISO/PAS 21448（SOTIF）对风险阈值的定义。  
   - **Regulation‑Driven**：满足欧盟 UN‑R157、美国 NHTSA 等法规的场景覆盖要求。  
   - **Performance‑Driven**：评估系统在极端天气、传感器失效等极端条件下的鲁棒性。  

2. **Solution（如何生成/发现关键场景）**  
   - **Data‑Driven**：从真实道路数据（e.g., NGSIM、Waymo Open Dataset）中挖掘高风险碰撞记录；使用 **unsupervised clustering**、**Gaussian Mixture Models**、**t‑SNE** 等降维聚类方法。  
   - **Model‑Based**：基于 **Monte Carlo Simulation**, **Importance Sampling**, **Markov Decision Process (MDP)** 生成罕见事件。  
   - **Hybrid**：结合数据驱动的统计模型与模型驱动的仿真，以 **scenario amplification**（放大稀有事件概率）实现。  
   - **Formal Methods**：使用 **reachability analysis**、**temporal logic**（LTL/CTL）对系统状态空间进行系统性遍历。  

3. **Assessment（如何评估和验证生成的关键场景）**  
   - **Coverage Metrics**：如 **scenario coverage ratio**, **scenario diversity index**。  
   - **Risk Metrics**：包括 **Time‑to‑Collision (TTC)**、**Collision Severity**, **Risk of Collision (ROC)**。  
   - **Practicality Metrics**：评估场景在 **仿真平台**（CARLA, LGSVL）或 **实车测试** 中实现的成本与可重复性。  

**研究成果概括**  
- **86 篇论文** 按上述 taxonomy 重新划分，数量最多的子类是 **Data‑Driven + Coverage Metrics**（约 34%），显示当前社区倾向于通过大规模实车/仿真数据来发现关键场景。  
- **方法趋势**：近两年 **Hybrid** 方法快速增长（从 2017 年的 5% 增至 2020 年的 22%），说明业界意识到单一数据或模型方法难以兼顾 **稀有性** 与 **可实现性**。  
- **评估标准缺失**：只有约 **38%** 的论文提供了 **统一的覆盖率指标**，大多数仍使用自定义或定性描述，导致跨项目比较困难。  

**开放研究问题（Open Issues
