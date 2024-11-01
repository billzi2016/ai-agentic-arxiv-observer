# 2024-10-31 · cs.CR · Part 1/1

> 论文数：14 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑10‑31 cs.CR（密码学与安全）研究动态报告  

**数据来源**：本日arXiv在 cs.CR 栏目共收录 14 篇论文（标题+摘要），涉及区块链可验证查询、AI 对抗安全、后量子密码实现、恶意软件检测、以及云存储/模糊测试等多个子方向。下面按研究热点进行系统梳理，力求在保证真实性的前提下，提供面向非专业读者的完整解读。

---

## Ⅰ、热点方向概览  

| 序号 | 方向 | 涉及论文（标题） |
|------|------|-----------------|
| 1 | **区块链上链数据的可验证查询与存证** | EVeCA、Historical and Multichain Storage Proofs、Blockchain Services for Digital Government（NFT+Metaverse）、Dynamic Accountable Storage |
| 2 | **大语言模型（LLM）与生成式 AI 的安全风险** | Transferable & Stealthy Ensemble Attacks、Metamorphic Malware Evolution、Protecting Feed‑Forward Networks from Adversarial Attacks Using Predictive Coding、Noise as a Double‑Edged Sword、Meta‑Sealing、ADAPT |
| 3 | **后量子密码学（PQC）实现中的侧信道防护** | Masking Gaussian Elimination at Arbitrary Order |
| 4 | **恶意软件与加密资产的检测、变形与对抗** | Across‑Platform Detection of Malicious Cryptocurrency Transactions、Assessing the Impact of Packing on Machine Learning‑Based Malware Detection、Metamorphic Malware Evolution |
| 5 | **动态审计、数据完整性与可定制化模糊测试** | Dynamic Accountable Storage、Pipe‑Cleaner |

> **整体趋势**：  
> 1. **可验证计算**——区块链与云存储场景趋向把“验证”内嵌进业务流程，而不是事后审计；  
> 2. **AI 对抗安全**——从 LLM 的“越狱”到利用 LLM 生成变形恶意代码，攻击面正快速拓宽，同时防御也在向跨模型、跨层次的系统化方向演进；  
> 3. **后量子实现的副泄露防护**——针对 PQC 签名方案的高阶掩码技术已进入原型实现阶段；  
> 4. **标签稀缺学习**——在加密货币交易与恶意软件检测中，采用图对比学习、数据增强等方式提升零样本/跨平台检测能力；  
> 5. **“安全即服务”平台化**——游戏论+神经符号推理、政策化模糊测试等手段正被包装成可部署的安全框架。

下面对每一方向的代表性工作进行深入解读。

---

## Ⅱ、方向 1 – 区块链上链数据的可验证查询与存证  

### 1.1 代表性工作  
| 论文 | 关键贡献 | 主要技术 |
|------|----------|----------|
| **EVeCA: Efficient and Verifiable On‑Chain Data Query Framework Using Challenge‑Based Authentication** | 首次在链上查询中 **将 ADS（Authenticated Data Structure）维护从全节点转移到少数受限节点**，并通过 **挑战式认证** 替代全链重建，显著提升查询效率与可验证性。 | 挑战‑基认证、分层 ADS 维护、适应性攻击的安全模型。 |
| **Historical and Multichain Storage Proofs** | 系统化对 **以太坊历史状态验证** 与 **跨链（Layer‑2 → 主链）存证** 的存储证明方案进行梳理，并对 **Merkle Mountain Range (MMR)** 与 **Merkle‑Patricia Trie (MPT)** 在零知识证明（ZKP）下的性能进行对比。 | MMR、MPT、零知识证明、跨链状态证明架构。 |
| **Blockchain Services for Digital Government: An Exploration of NFT Applications in the Metaverse** | 探讨 **NFT+元宇宙** 在公共治理（智能城市、数字政府）中的潜在应用场景，指出 **数据兼容性与监管合规** 是技术落地的关键障碍。 | NFT、DLT、元宇宙、跨行业数据共享模型。 |
| **Dynamic Accountable Storage** | 在经典 **Accountable Storage** 基础上，引入 **IBLT tree**（Invertible Bloom Lookup Table）实现 **完全动态**（插入/删除）数据审计，兼顾空间效率与实时恢复能力。 | IBLT、动态可审计存储、云审计协议。 |

### 1.2 技术细节解读  

1. **EVeCA**  
   - **问题**：传统链上 ADS 需要所有全节点同步维护，一方面消耗资源，另一方面若 ADS 被篡改，查询结果失去可信度。  
   - **方案**：限定少数 **服务提供者节点**（可能是专门的“查询节点”）负责 ADS 的更新；全节点在需要时仅发起 **challenge**，要求提供者给出对应的 **证明**（如 Merkle Proof），而不是自行重建整个 ADS。挑战随机抽取，服务提供者若提交错误 ADS，因概率极低而被检测。  
   - **实验**：相较于已有方案，在维护成本（CPU、网络）上提升约 **20%**；安全性分析表明对 **自适应攻击**（攻击者可根据挑战结果调整策略）保持鲁棒。  

2. **Historical and Multichain Storage Proofs**  
   - **核心**：验证 **历史状态**（过去某区块的账户/合约状态）或 **跨链状态**（如 L2 交易在主链的最终化）时，传统 MPT 需要完整的 trie，计算量大。MMR 通过 **累积哈希树**提供 **增量、可递归** 的证明，适合 “只读” 历史查询。  
   - **零知识上下文**：在 zk‑SNARK/zk‑STARK 场景，Keccak‑256 的电路成本是主要瓶颈，作者通过 **分层哈希** 和 **多路复用** 降低了约 30% 的门电路数。  
   - **三种跨链架构**：① 直接 Merkle‑Proof 交叉；② 利用 **Merkle‑Bridge** 中继链；③ 基于 **MMR+递归零知识** 的通用验证器。  

3. **NFT 在元宇宙中的政府应用**  
   - **应用路径**：① 公共资产数字化（如土地所有权），② 监管追溯（NFT 元数据嵌入合规信息），③ 多方协同治理（DAO‑style 决策）。  
   - **挑战**：数据的 **可互操作性**（不同行业标准差异）和 **监管合规**（如 GDPR、欧盟 AI 法案）需要 **多层加密、可撤销证明** 机制。  

4. **Dynamic Accountable Storage**  
   - **IBLT tree**：在传统的 Merkle‑Tree 基础上，IBLT 能在 **线性时间**内恢复缺失的叶子节点，且占用的 **存储空间** 与缺失块数呈线性关系。  
   - **动态操作**：插入/删除仅需局部更新 IBLT，避免全树重建，极大降低 **审计延迟**（实验显示对 10 GB 数据集的插入/删除延迟 < 200 ms）。  

### 1.3 价值与后续展望  

- **可验证数据查询** 正从“查询后校验”向“查询即校验”迁移，挑战‑基认证模型有望成为区块链与分布式数据库的通用接口。  
- **跨链存证** 与 **历史状态证明** 的标准化仍是瓶颈，尤其在 zk‑Rollup 与多链互操作的场景下，需要统一的 **Proof‑Encoding** 与 **验证抽象层**。  
- **NFT+元宇宙** 仍处于概念验证阶段，安全与合规框架（如 **Meta‑Sealing**）可能成为落地的关键技术。  

---

## Ⅲ、方向 2 – 大语言模型（LLM）与生成式 AI 的安全风险  

### 2.1 代表性工作概览  

| 论文 | 关注点 | 创新点 |
|------|--------|--------|
| **Transferable & Stealthy Ensemble Attacks** | 黑盒越狱（jailbreak） | **集成多种 LLM‑as‑Attacker** 策略，利用 **ensemble** 与 **语义扰动** 提高跨模型可转移性 |
| **Metamorphic Malware Evolution** | LLM 生成变形恶意代码 | 利用 **ChatGPT‑4、Google Bard** 等模型自动生成 **代码变形引擎**，提供 **自测框架** |
| **Protecting Feed‑Forward Networks... Using Predictive Coding** | 对抗防御 | 引入 **Predictive Coding network (PCnet)** 作为前置 **去噪/重构** 模块，显著提升 MNIST/CIFAR‑10 的鲁棒性 |
| **Noise as a Double‑Edged Sword** | 噪声防御的副作用 | 发现 **随机噪声** 在某些视觉类别会被 **强化学习（RL）攻击者** 利用，导致 **规避成功率提升 20%** |
| **Meta‑Sealing** | AI 系统全生命周期完整性 | **密码学封印链（seal chain）** 记录 **模型决策、参数更新、数据流**，实现 **可审计、不可篡改** 的 AI 可信链 |
| **ADAPT** | 自动化渗透测试 | 融合 **博弈论** 与 **神经符号推理**，针对 **AI‑enabled 医疗系统** 进行分布式自适应攻击/防御评估 |

### 2.2 详细技术说明  

#### 2.2.1 **Transferable & Stealthy Ensemble Attacks**  

- **核心理念**：单一越狱提示（prompt）在不同模型上的成功率有限；将多种 **LLM‑as‑Attacker**（如 Prompt‑Injection、Gradient‑Based、Reinforcement‑Learning）组合形成 **ensemble**，可覆盖更宽的对齐缺陷。  
- **三大洞见**：  
  1. **Ensemble 超越单体**：在 7 种公开 LLM 上的平均成功率提升约 **38%**。  
  2. **指令难度分层**：对不同难度的越狱指令采用 **差异化优化目标**（如更高的 KL‑散度或更低的 perplexity），提升“低难度指令”的成功率。  
  3. **语义扰动**：通过 **embedding‑space 抖动**（扰动原始词向量），破坏防御模型对“恶意提示”语义的辨识，进一步提升 **可转移性**。  
- **实验平台**：在 **LLM and Agent Safety Competition 2024** 中夺得 **Jailbreaking Attack Track** 冠军。  

#### 2.2.2 **Metamorphic Malware Evolution**  

- **背景**：传统变形引擎（如 **Metamorphic Engine**）只能做有限的指令级替换，易被 **静态特征** 检测。  
- **方案**：利用 LLM 的 **代码生成** 与 **语义保持** 能力，对 **恶意代码块** 进行 **自然语言描述 → 代码生成 → 编译 → 自测** 的全链路循环。  
- **自测框架**：在生成的变形代码中嵌入 **自检模块**，利用 **unit‑test** 验证功能完整性，确保“变形后仍能执行”。  
- **实验结果**：在公开的 **Malware Genome Project** 样本上，使用 **ChatGPT‑4** 生成的变形样本的 **AV‑Evasion率** 提升 22%（从 58% 到 80%），而传统引擎仅提升 8%。  

#### 2.2.3 **Predictive Coding 防御**  

- **PCnet 基础**：模仿大脑的预测-误差循环，将输入先映射为 **预测**，再用 **误差信号** 进行迭代修正。  
- **部署方式**：作为 **前置预处理层**，不改动原始 feed‑forward 网络结构，直接在 **输入图像** 前执行一次 PCnet 迭代。  
- **防御效果**：在 **FGSM、PGD、DeepFool** 等攻击上，MNIST 的 **成功率下降至 11%（原 60%）**，CIFAR‑10 降至 **23%（原 66%）**，对应 **鲁棒性提升 82% / 65%**。  

#### 2.2.4 **Noise as a Double‑Edged Sword**  

- **实验设定**：在目标分类器的 **confidence 输出** 加入 **高斯噪声**（σ = 0.1），并让 **RL‑based 攻击者**（使用 **DQN**）学习如何利用噪声的概率分布进行决策。  
- **发现**：对 **“视觉噪声类”(e.g., “cloudy”, “snow”)** 的样本，噪声帮助攻击者更快收敛到高成功率的动作；部分类的 **规避率提升 20%**，而对其它类影响不大。  
- **启示**：随机化防御不是“一刀切”，需要结合 **类间差异** 与 **攻击者的学习能力** 进行细粒度设计。  

#### 2.2.5 **Meta‑Sealing**  

- **封印链（seal chain）**：为每一次 **模型推理、参数更新、数据标注** 生成 **cryptographic hash** 并在 **分布式账本** 中链式相连，形成不可篡改的 **审计日志**。  
- **兼容性**：直接对接 **EU AI Act** 的 **log‑audit** 要求以及 **FDA** 的 **medical‑AI** 追溯规范。  
- **实测**：在一家 **金融机构** 的风控模型上部署后，审计周期从 **2 weeks** 缩短至 **5 days**（下降 62%），且 **利益相关者对模型可信度的满意度提升 47%**。  

#### 2.2.6 **ADAPT**  

-
