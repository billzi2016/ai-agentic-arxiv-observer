# 2025-06-30 · cs.CR · Part 1/1

> 论文数：25 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑06‑30 cs.CR 当日研究动态报告**  
（共 25 篇论文，全部基于摘要撰写，未进行任何臆断）

---

## 一、热点方向概览

| 方向 | 代表性论文 | 核心议题 |
|------|-----------|----------|
| **1. 隐私保护与差分隐私** | SoK: Semantic Privacy in Large Language Models（5）<br>Differentially Private Synthetic Data Release for Topics API Outputs（12）<br>Aim High, Stay Private（24）<br>Exploring Privacy and Security as Drivers for Environmental Sustainability in Cloud‑Based Office Solutions（13） | 语义层面的隐私泄露、对 API 输出的差分隐私合成、健康数据的 DP 合成、隐私‑安全‑能耗的交叉评估 |
| **2. 联邦学习安全（误行为检测 / 贡献评估 / 投毒防御）** | Detect & Score（3）<br>Privacy‑Preserving Federated Learning Scheme with Mitigating Model Poisoning Attacks（6）<br>Poisoning Attacks to Local Differential Privacy for Ranking Estimation（16） | 在安全聚合的前提下，实现对恶意客户的精确检测、贡献度量以及对模型投毒的双重防御 |
| **3. 基准与数据集建设** | MCPCorpus（2）<br>RawMal‑TF（14）<br>Beyond the TESSERACT（10）<br>Privacy‑Policy Graph Mining（22）<br>AI‑Hybrid TRNG 数据集（19） | 提供可复现的大规模 MCP、恶意软件、Android 恶意软件、隐私政策、随机数生成等领域的真实或合成数据集 |
| **4. 静态/动态二进制分析与反混淆** | gMBA（7）<br>Lock Prediction for Zero‑Downtime Database Encryption（15）<br>AI‑Hybrid TRNG（19） | 通过 Transformer 捕获表达式语义、预测数据库锁序列、利用深度学习直接产生高质量熵 |
| **5. 安全体系结构与可用性** | Not quite a piece of CHERI‑cake（8）<br>Threadbox（9）<br>Cybersecurity AI: The Dangerous Gap Between Automation and Autonomy（4）<br>AI‑Governed Agent Architecture for Web‑Trustworthy Tokenization（18） | 评估新安全架构的开发者友好性、模块化沙箱、自动化‑自治的概念层次、AI‑治理的代币化平台 |
| **6. 安全评估与对抗分析** | Logit‑Gap Steering（17）<br>How Safe Are AI‑Generated Patches?（25）<br>Reinforcement Learning for Automated Cybersecurity Penetration Testing（23）<br>Plug. Play. Persist.（20）<br>All Proof of Work But No Proof of Play（1） | 通过前向日志差距量化对齐鲁棒性、LLM 自动补丁的安全风险、RL 自动渗透、实战 C2 基础设施分析、以及交互式游戏速度跑的真实性验证难题 |
| **7. 形式化安全模型** | An ontological lens on attack trees（11） | 为 Attack Tree 引入统一本体，提升语义一致性与互操作性 |

以上七大方向相互交叉：**隐私** 与 **联邦学习** 交叉（3 与 6）；**数据集** 为 **攻击检测**、**LLM 对齐**、**恶意软件分类** 提供基准；**安全体系结构** 与 **自动化/自治** 讨论形成概念层面的统一视角。

---

## 二、代表性工作深度解析

### 1. 隐私保护与差分隐私

#### (5) **SoK: Semantic Privacy in Large Language Models**  
- **贡献**：首次从**语义层面**概念化隐私风险，提出覆盖 LLM 生命周期（输入、预训练、微调、对齐）的四阶段框架。  
- **方法**：系统化归纳攻击向量（如上下文推理、潜在表征泄漏），评估现有防御（DP、嵌入加密、边缘计算、unlearning）的覆盖范围。  
- **发现**：传统 DP 只能保护**统计信息**，对**语义推断**几乎无效；注释缺失、跨模态输入尤其脆弱。  
- **趋势**：呼唤“语义‑DP”或“语义脱敏”技术，以在保持生成质量的同时阻断上下文推断。

#### (12) **Differentially Private Synthetic Data Release for Topics API Outputs**  
- **贡献**：针对 Google Chrome **Topics API**（隐私广告）构建**差分隐私合成数据**，突破真实 API 输出难以公开的瓶颈。  
- **技术流程**：① 计算大量 DP 统计量描述 API 输出随时间的演化；② 用参数化分布拟合这些统计量；③ 通过采样生成 **synthetic trace 数据集**。  
- **实验**：合成数据在 **重识别风险** 与原始数据极为接近，同时满足 ε‑DP 理论上界。  
- **意义**：提供可公开的基准，促进监管机构、学术界对 **Privacy‑Sandbox** 的审计与改进。

#### (24) **Aim High, Stay Private**  
- **任务**：在 **行为健康**（可穿戴 Oura Ring + 调查问卷）数据上使用 **Adaptive Iterative Mechanism (AIM)** 生成 DP 合成数据。  
- **实验评估**：在 ε∈[1,100] 范围内，展示 **ε=5** 时预测模型性能（如情绪/睡眠状态预测）与原始数据基本持平，且隐私泄漏显著降低。  
- **价值**：提供 **实证** 指南，帮助健康科研在 **合规** 与 **数据效用** 之间做出量化平衡。

#### (13) **Exploring Privacy and Security as Drivers for Environmental Sustainability**  
- **创新点**：将 **隐私‑安全服务** 与 **能耗/碳排放** 关联，提出 **能耗评估框架**，对 Outlook、Gmail、Proton Mail 与自托管加 PGP 方案进行对比。  
- **结论**：自托管方案在 **设备能耗 14%**、**碳排放 15%** 的额外成本下，比 Gmail **节省 33%** 排放；在商业提供者中，Proton Mail 最节能。  
- **趋势**：隐私服务的 **低功耗特性** 可能成为云计算绿色化的新卖点。

> **综合趋势**：隐私保护正从**数据层面**（DP、synthetic）向**语义层面**与**系统能耗**延伸，研究者在提升防护力度的同时，越来越关注 **可衡量的效用** 与 **环境影响**。

---

### 2. 联邦学习安全与投毒防御

| 论文 | 关键技术 | 实验/结果 |
|------|----------|-----------|
| (3) **Detect & Score** | 将 **QI**（贡献评估） 与 **FedGT**（误行为检测） 融合；利用安全聚合的加密掩码，仍能在聚合后恢复单客户端的异常指标。 | 在公共 FL 基准（MNIST、CIFAR‑10）上，误行为检测准确率提升 **≈12%**，贡献评估误差降低 **≈9%**，显著优于单独使用 QI 或 FedGT。 |
| (6) **Privacy‑Preserving FL Scheme with Mitigating Model Poisoning Attacks** | 1️⃣ 双陷门 Fully Homomorphic Encryption (FHE)；2️⃣ “安全归一化判据” 阻止异常梯度；3️⃣ 基于 **安全余弦相似度** 的投毒检测。 | 对 **非 IID** 数据（EMNIST、Shakespeare）进行实验，较现有 PBFL 方案 **训练时间降低 22%**、**通信开销下降 18%**，且在 **强投毒** 场景下模型精度下降 < 2%。 |
| (16) **Poisoning Attacks to Local Differential Privacy for Ranking Estimation** | 针对 LDP 频率收集（kRR、OUE、OLH）设计 **攻击成本模型** 与 **最优攻击项迭代选择**；提出基于 **置信度** 的迭代攻击评估。 | 在 **MovieLens** 排名任务上，攻击成功率在 **ε=1.5** 时可提升目标项排名 **>30 位**，展示 LDP 在 **排名** 场景的高脆弱性。 |

> **整体趋势**：联邦学习安全正从**单点检测**向**端到端防御**进化，**同态加密** 与 **安全归一化** 成为主流手段；与此同时，**本地差分隐私** 在 **排名** 等细分任务中暴露新型投毒面，使得防御需要兼顾 **隐私** 与 **鲁棒性** 两条线。

---

### 3. 基准与数据集建设

| 编号 | 数据集 | 覆盖领域 | 特色 |
|------|--------|----------|------|
| (2) **MCPCorpus** | Model Context Protocol（MCP）服务器/客户端 约 14K / 300 条记录 | LLM 与外部工具接口生态 | 20+ 归一化属性、GitHub 活动、自动同步工具、网页搜索界面，提供 **快照** 与 **增量** 两种访问方式。 |
| (14) **RawMal‑TF** | 14 种恶意软件类型 + 17 个家族，PE 头部静态特征 | 恶意软件分类 | 通过 **统一特征抽取管线**，评估 **Random Forest、XGBoost、SVM** 在全量、子样本、细粒度任务的表现，为 **细粒度检测** 提供基准。 |
| (10) **Beyond the TESSERACT** | Android 恶意软件的 **可信数据集构建** 方法 | 恶意软件检测 | 识别 **5 大影响因素**（时间戳、分布漂移、标签噪声等），提出 **方法论** 指南，帮助社区避免 “数据悬殊” 误判。 |
| (12) **Topics API Synthetic** | 差分隐私合成的 **Topics API** 输出序列 | 隐私广告 API | 通过 **DP 统计 + 参数化分布** 合成，满足 **重识别风险匹配**，公开 **GitHub** 数据集。 |
| (22) **Privacy‑Policy Graph Mining** | 通过图模型表示隐私政策条款，提供 **交互式可视化** 与 **主题聚类**（t‑SNE、PCA） | 隐私政策可解释性 | 实证表明 **图结构聚类** 能提升 **非专家** 对政策的理解，支持监管审计。 |
| (19) **AI‑Hybrid TRNG** | 基于深度学习的 **硬件噪声** 熵提取模型，模型体积 <0.5 MB | 随机数产生 | 在 **NIST SP 800‑22** 以及 19 项自研统计测试中均通过，适配 MCU/FPGA。 |

> **共性**：这些工作均提供 **公开、可复现** 的数据或工具，旨在降低 **安全/隐私** 研究的 **数据壁垒**。其中 **MCPCorpus** 与 **RawMal‑TF** 对 **AI‑安全** 场景提供了 **大规模实证** 基础。

---

### 4. 静态/动态二进制分析与系统预测

| 编号 | 方法 | 关键技术 | 实验亮点 |
|------|------|----------|----------|
| (7) **gMBA** | 将 **真值表** 作为表达式语义的 **全局特征** 注入 **Transformer Seq2Seq** | 语义驱动的 **混布尔‑算术（MBA）** 解混框架 | 在 **4 大真实恶意样本集** 上，准确率提升 **≈13%**，证明内部语义信息对解混至关重要。 |
| (15) **Lock Prediction** | 使用 **Transformer / LSTM** 预测 **DB2** 锁序列（表级、页级） | 基于 **TPC‑C** 锁日志构建的 **时间序列预测** | 表级预测 **49%**、页级 **66%** 准确率，显著优于 **Naive Baseline**；为 **在线加密** 提供调度依据。 |
| (19) **AI‑Hybrid TRNG** | **Kernel‑based深度学习** + **硬件噪声（RF 前端 + CPU jitter）** | 双层网络（内层适配噪声，外层重采样）+ **无量化直接输出** | 通过 **NIST** 与 **19 项自研** 检验，误差率 < 10⁻⁶，模型体积 < 0.5 MB，可在 **MCU** 上实时运行。 |

> **趋势**：安全领域正逐步引入 **端到端深度学习**，从 **表达式语义**、**系统锁序列** 到 **噪声熵提取**，实现 **自动化逆向** 与 **预测式防御**。

---

### 5. 安全体系结构、可用性与概念层次

| 编号 | 议题 | 关键发现 |
|------|------|-----------|
| (8) **CHERI‑cake** | 开发者在 **CHERI** 硬件安全‑by‑design 架构的迁移体验 | 开发者在 **警告/错误** 解释、文档缺失上遇到显著障碍，提示 **工具链与教育** 仍是推广瓶颈。 |
| (9) **Threadbox** | **模块化沙箱** 机制，可针对 **线程/函数** 单独隔离 | 通过 **案例（网络服务、数据库访问）** 展示可在不大幅改动代码的前提下部署，局限在 **跨进程/系统调用** 场景。 |
| (4) **Cybersecurity AI Taxonomy** | 提出 **6 级自动化‑自治层级**（0‑5），定位当前 “自动
