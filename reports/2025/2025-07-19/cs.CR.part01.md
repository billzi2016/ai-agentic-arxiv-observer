# 2025-07-19 · cs.CR · Part 1/1

> 论文数：7 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑07‑19 计算机安全（cs.CR）每日研究动态报告  

**文献总量**：7 篇（全部为 arXiv 预印本）  
**主要研究聚焦**：  
1. 隐私保护机器学习（Privacy‑Preserving Machine Learning，PPML）在协议、模型、系统层面的跨层优化。  
2. 联邦学习（Federated Learning，FL）与垂直联邦学习（Vertical FL，VFL）中的安全聚合、对抗攻击与防御机制。  
3. 量子‑经典混合密码攻击、汽车 CAN 总线硬件层入侵检测、以及区块链智能合约诈骗检测的新方法。  

本报告在严格依据摘要原文的前提下，对每篇论文的核心贡献、技术细节、实验设置与结果做了完整梳理，并对同一研究方向的工作进行横向比较，帮助学术与产业界快速捕捉该日最前沿的安全技术趋势。  

---

## 一、当天热点研究方向概览  

| 方向 | 关键问题 | 代表性工作（本日） |
|------|----------|-------------------|
| **隐私保护机器学习（PPML）** | 密码协议保证形式化隐私，但效率与可扩展性差；需要在协议、模型、系统三层同步优化。 | 《Towards Efficient Privacy‑Preserving Machine Learning: A Systematic Review …》 |
| **安全联邦学习 / 垂直联邦学习** | ① 实际部署中聚合往往在实数域进行，需兼顾鲁棒性与数值精度；② 攻击者可在极少信息下实施目标标签攻击；③ 防御方需在不牺牲模型性能的前提下降低标签泄露风险。 | 《FORTA: Byzantine‑Resilient FL Aggregation via DFT‑Guided Krum》<br>《VTarbel: Targeted Label Attack …》<br>《VMask: Tunable Label Privacy Protection …》 |
| **量子‑经典混合密码攻击** | 长密码的搜索空间大、结构不规则，传统 Grover 仍受电路深度与噪声限制。 | 《A Hybrid Classical‑Quantum Rainbow Table Attack on Human Passwords》 |
| **汽车 CAN 总线安全** | 传统协议缺乏安全特性，软件层防御（加密、认证）成本高；硬件层可否提供低开销的异常检测？ | 《CANDoSA: A Hardware Performance Counter‑Based Intrusion Detection System for DoS Attacks on Automotive CAN bus》 |
| **区块链智能合约欺诈检测** | 标注数据稀缺导致深度监督模型难以训练；需要利用无标签数据提升检测能力。 | 《CASPER: Contrastive Approach for Smart Ponzi Scheme Detecter with More Negative Samples》 |

> **科普说明**：  
> - **PPML**：利用同态加密、Secure Multi‑Party Computation（SMPC）等密码技术，在不泄露原始数据的情况下完成模型训练或推理。  
> - **联邦学习**：多方在本地保留数据，只上传模型梯度或中间激活以完成全局模型更新。  
> - **垂直联邦学习**：参与方拥有不同特征（列）但相同样本 ID，需要跨方协同完成训练。  
> - **Byzantine 攻击**：恶意参与者发送错误或极端梯度，破坏聚合结果。  
> - **Krum**：一种鲁棒聚合规则，通过选取与多数梯度距离最近的梯度来抑制异常。  
> - **DFT 码**：离散傅里叶变换在有限域或实数域的编码形式，可实现误差检测与纠正。  

---

## 二、核心主题深度报告  

### 1. 隐私保护机器学习（PPML）系统综述  

**论文**：《Towards Efficient Privacy‑Preserving Machine Learning: A Systematic Review from Protocol, Model, and System Perspectives》  

- **核心贡献**  
  - 首次从 **协议层（protocol）**、**模型层（model）**、**系统层（system）** 三个维度对近年 PPML 工作进行系统化分类与对比。  
  - 对每类工作给出了 **定性**（技术路线、优势/限制）和 **定量**（实验指标、加密开销、通信量）两方面的评测，形成一张横向对比矩阵。  
  - 强调 **跨层协同优化** 必不可少：仅在协议层降低加密开销往往受模型表达能力限制；模型层的结构改造（如稀疏化、量化）可进一步削减系统层的算力/带宽需求。  
  - 公开了 **GitHub 仓库**（https://github.com/PKU-SEC-Lab/Awesome-PPML-Papers）用于持续追踪最新论文，提升社区可复现性。  

- **技术洞察**  
  - **协议层**：包括基于 **Homomorphic Encryption（HE）**、**Garbled Circuits（GC）**、**Secret Sharing（SS）** 的方案；重点在于 **密钥管理** 与 **通信压缩**。  
  - **模型层**：研究 **可加密的激活函数**（如 polynomial approximations），以及 **结构化稀疏模型**、**分层学习** 以降低加密运算量。  
  - **系统层**：关注 **异构硬件加速**（GPU/TPU/FPGA）和 **分布式调度**，提出 **流水线化** 与 **批处理** 的系统实现思路。  

- **值得关注的趋势**  
  - 越来越多工作尝试 **协议+模型协同设计**（如将 HE 与量化模型深度融合），标志着 PPML 正从“单层优化”向“全栈优化”转型。  
  - 社区正在形成 **Benchmark + 开放平台**，有望在 2026 年前出现统一的 PPML 性能评估套件。  

---

### 2. 安全联邦学习（FL / VFL）  

#### 2.1 真实域安全聚合与 Byzantine 鲁棒性  

**论文**：《FORTA: Byzantine‑Resilient FL Aggregation via DFT‑Guided Krum》  

- **核心贡献**  
  - 提出 **FORTA**（**F**ourier‑domain **O**ptimised **R**obust **T**raining **A**ggregation），在 **实数域** 完全实现安全聚合，避免了传统 **有限域 secret‑sharing** 带来的数值溢出与误差。  
  - 核心技术：利用 **离散傅里叶变换（DFT）码** 实现 **信息隐藏**（privacy），并在聚合后通过 **DFT 解码** 恢复梯度。  
  - 通过 **“DFT‑decoder 反馈‑强化 Krum”**（refined Krum）来抵消有限精度下的数值扰动，使得距离估计更稳健，恶意梯度更难逃逸检测。  

- **理论与实验**  
  - 证明在 **无限精度** 条件下 DFT 解码是 **误差自由** 的；在实际 **浮点/定点** 环境中给出误差上界。  
  - 实验在 **CIFAR‑10**、**MNIST** 上与标准 Krum、Trimmed Mean、Median 对比，显示在 **10% Byzantine** 场景下 **聚合误差** 降低 **约 30%‑40%**，模型收敛速度提升约 **1.5×**。  

- **创新点**  
  - 首次在 **实数域** 直接使用 **DFT 码** 进行 **secret‑sharing**，打破了 “只能在有限域” 的传统认知。  
  - 将 **解码过程的残差** 用作 **Krum 权重修正**，实现 **双向鲁棒性**（对抗数值误差 + 对抗恶意梯度）。  

#### 2.2 垂直联邦学习（VFL）中的目标标签攻击  

**论文**：《VTarbel: Targeted Label Attack with Minimal Knowledge on Detector‑enhanced Vertical Federated Learning》  

- **核心贡献**  
  - 首次系统性地在 **极小先验信息**（仅少量高表达样本、无模型内部访问）条件下，对 **装配了异常检测器** 的 VFL 推断阶段发动 **目标标签攻击**。  
  - 提出 **两阶段** 框架：  
    1. **准备阶段**：利用 **Maximum Mean Discrepancy（MMD）** 选取少量“高表达”样本，通过 VFL 协议获取 **伪标签**；用这些伪标签在本地特征上训练 **估计检测器** 与 **代理模型**。  
    2. **攻击阶段**：基于上述模型，对剩余样本执行 **梯度‑导向的对抗扰动**，使其在目标模型上被错误分类，同时躲避检测器的异常判定。  

- **实验设置**  
  - **模型架构**：包括 **MLP、CNN、Transformer、GNN** 四种。  
  - **数据集**：7 种 **多模态** 数据集（包括金融、医疗、广告等领域）。  
  - **检测器**：两种常用异常检测器（基于 **统计阈值** 与 **深度自编码器**）。  
  - **对比基线**：四个最先进的 VFL 攻击方法（如 **Label‑Flip、Targeted‑Poisoning** 等）。  

- **结果**  
  - 在所有实验中，VTarbel 的 **攻击成功率** 超过 **85%**，且 **检测规避率** 均高于 **90%**，显著优于基线（提升 **10%‑25%**）。  
  - 对 **三类隐私防御**（如 **DP‑VFL、Secure Aggregation、Noise Injection**）仍保持高效攻击，说明现有防御在 **目标标签攻击** 场景仍薄弱。  

- **意义**  
  - 揭示 **VFL 真实部署** 中 **检测器** 并不能可靠阻止 **极低信息泄露** 的针对性攻击，呼吁在 **协议层** 加入 **安全审计** 与 **噪声机制**。  

#### 2.3 垂直联邦学习的标签隐私防御——层掩码  

**论文**：《VMask: Tunable Label Privacy Protection for Vertical Federated Learning via Layer Masking》  

- **核心贡献**  
  - 通过 **Secret Sharing（SS）** 对 **攻击方模型的关键层参数** 进行 **掩码（masking）**，从而 **削弱输入特征与中间激活之间的强相关性**，防止 **Model Completion（MC）攻击** 逆向推断标签。  
  - 提出 **层选取策略**：仅对 **对标签信息贡献最大的层**（如 **Embedding / Attention** 层）进行掩码，显著降低额外计算/通信开销。  
  - 引入 **可调隐私预算**（privacy budget），允许防御方在 **隐私强度** 与 **模型效能** 之间自行平衡。  

- **实验概况**  
  - **模型**：5 种结构（包括 **Transformer、ResNet、XGBoost** 等），覆盖文本、图像、结构化数据。  
  - **数据集**：13 个公开数据集，跨 **金融、医学、推荐系统** 等多模态。  
  - **对比防御**：12 种现有防御（如 **Differential Privacy、Additive Noise、Homomorphic Encryption** 等）。  

- **关键结果**  
  - **标签推断准确率** 降至 **随机猜测水平**（≈ 1/K，K 为类别数）。  
  - **模型准确率** 降幅极小：在 **Transformer** 上平均仅下降 **0.09%**，在其它模型上也维持在 **≤ 0.3%**。  
  - **运行时**：相较于基于密码学的防御（如 **Secure Multiparty Computation**），VMask **快 60,846 倍**；相对标准 VFL，仅增加 **1.8 倍**（在大型 Transformer 上），属于可接受的性能折衷。  

- **创新点**  
  - **首次** 将 **SS + 层级掩码** 组合用于 **标签隐私**，且实现 **隐私预算可调**，填补了防御手段在 **灵活性** 与 **效率** 之间的空白。  

---

### 3. 量子‑经典混合密码攻击  

**论文**：《A Hybrid Classical‑Quantum Rainbow Table Attack on Human Passwords》  

- **核心贡献**  
  - 设计一种 **混合攻击框架**：在经典端利用 **字典 + 变换规则** 生成 **Rainbow Table**（彩虹表），并将表划分为 **Bucket** 以降低空间复杂度；在量子端对每个 Bucket 使用 **分布式 Exact Grover**（精确 Grover）进行搜索。  
  - 通过 **改进的电路结构**，显著降低 **量子线路深度**，提升对 **去极化噪声（depolarizing errors）** 的鲁棒性，适配 **近中期量子硬件**（NISQ）环境。  

- **实验**  
  - 采用 **真实用户密码数据集**（如 **RockYou、LinkedIn**），针对 **长度≥ 12、含大小写+符号** 的密码进行攻击。  
  - 与纯经典彩虹表、纯量子 Grover（无 Bucket）相比，混合方案在 **查询次数** 上降低 **约 40%**，在 **电路深度** 上降低 **约 30%**，且在 **噪声模型** 下成功率提升 **约 15%**。  

- **意义**  
  - 表明 **即使在噪声较大的 NISQ 设备**，借助 **经典预处理**（彩虹表）仍能实现对 **高熵、非结构化** 人类密码的高效破解。  
  - 对密码学安全评估提出了 **量子‑经典协同威胁模型**，提醒密码系统在 **后量子时代** 必须考虑 **混合攻击** 场景。  

---

### 4. 汽车 CAN 总线硬件层入侵检测  

**论文**：《CANDoSA: A Hardware Performance Counter‑Based Intrusion
