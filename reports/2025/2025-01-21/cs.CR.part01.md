# 2025-01-21 · cs.CR · Part 1/1

> 论文数：18 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑01‑21 cs.CR（密码学与信息安全）研究动态报告**  
（共计 18 篇论文，全文基于提供的标题与摘要撰写，未进行任何推测或捏造）

---

## Ⅰ. 当日热点概览

| 热点方向 | 关联论文 | 主要关注点 |
|----------|----------|------------|
| **对抗性与逆向攻击** | 1、3、4、6、11、12、14、16 | 数据投毒、联邦学习撤销、区块链前置抢先、格点签名、后门防御、LLM 越狱防御、硬件 IP 逆向、工业 IoT 入侵检测 |
| **区块链安全与量子威胁** | 2、4、10、13 | 量子时代的密码危机、BRC20 前置抢先、去中心化金融机器人检测、基于自我主权身份的健康数据保护 |
| **隐私保护与合规** | 5、7、8、15、18 | 元宇宙开发者隐私、NoC 流量安全、游戏化钓鱼防护、LLM 隐私防护框架、数据治理框架 |
| **新型密码原语与零知识** | 9、10、17 | 基于天平与硬币的布尔函数计算、LoRA 零知识验证、去中心化融合学习检测金融机器人 |
| **安全机器学习系统** | 3、7、11、12、16、17 | 联邦学习失误撤销、NoC IDS、FL-CLEANER、LLM 越狱防御效能评估、IIoT LSTM‑CNN‑Attention、ZKLoRA 零知识协议 |

> **科普提示**  
> - **对抗性攻击**指攻击者主动制造输入或模型更新，使系统误判或泄漏信息。  
> - **量子安全**涉及在量子计算机出现后，传统密码（如 RSA、ECC）失效，需要使用抗量子算法。  
> - **自我主权身份（SSI）**是指用户自身掌控身份凭证，无需中心化机构。  
> - **零知识证明（ZKP）**让证明者在不泄露秘密本身的前提下，向验证者证明某件事是真实的。

---

## Ⅱ. 代表性工作详解

### 1️⃣ 对抗性攻击与检测  

#### 1.1 数据投毒检测 —— **Provably effective detection of effective data poisoning attacks**  
- **核心贡献**：首次给出“数据投毒攻击”的数学定义，并证明只要攻击成功就必然可被检测。  
- **方法亮点**：提出 **Conformal Separability Test**（统计检验），提供形式化的可检测性保证。  
- **实验**：在真实数据集上验证该检验能有效捕获投毒尝试。  

#### 1.2 联邦学习撤销攻击 —— **FedMUA**  
- **问题**：在“联邦撤销”场景（满足“被遗忘权”）中，攻击者通过恶意撤销请求让全局模型意外丢失关键信息。  
- **攻击流程**：两步法  
  1. **Influential Sample Identification**：定位对目标样本影响最大的训练样本。  
  2. **Malicious Unlearning Generation**：构造特征撤销请求，使模型在撤销这些样本时错误地“忘记”目标样本。  
- **实验结果**：在三个真实数据集上攻击成功率达 80%，仅需 0.3% 的恶意撤销请求。  
- **防御**：作者同步提出一个基于 **Conditional Variational Autoencoder** 的防御机制，对比其他防御显著降低误删率。  

#### 1.3 区块链前置抢先攻击 —— **BRC20 Snipping Attack**  
- **场景**：BRC20 代币在 Bitcoin 生态的开放市场采用 **Partially Signed Bitcoin Transactions (PSBT)** 进行买卖。  
- **攻击原理**：利用 mempool 按手续费优先的交易排序，构造更高费的 PSBT 来前置签名并取代合法买家交易。  
- **实现**：在 Bitcoin 测试网 (regtest) 上完成多轮实验，验证攻击能够稳定“抢先”合法交易。  
- **影响**：攻击适用于使用 PSBT 的主流交易平台（Magic Eden、Unisat、Gate.io、OKX），对 BRC20 市场公平性构成严重威胁。  

#### 1.4 格点签名攻击 —— **Ratio Attack on G+G Convoluted Gaussian Signature**  
- **背景**：G+G 方案是 2023 年 ASIACRYPT 提出的基于格点的签名，在量子随机预言模型下被认为安全。  
- **攻击点**：作者证明签名比例的期望值服从截断 Cauchy 分布，利用该分布可从若干签名中恢复密钥。  
- **实验**：使用 **SageMath** 在多组参数下完成概念验证，展示攻击在理论上可行。  
- **后续**：虽然修订稿已针对该攻击加固，但作者指出在修订参数下仍存在签名不可生成或易伪造的风险。  

#### 1.5 FL 防御 —— **FL-CLEANER**  
- **挑战**：大多数现有防御假设数据 **IID**，而真实联邦学习往往 **non‑IID**。  
- **创新**：  
  1. **Client confidence score**：利用 **Conditional VAE** 在服务器端重建触发集上的激活图，计算重建误差作为可信度。  
  2. **Trust propagation algorithm**：基于可信度进行聚类，自动划分出可信客户端并过滤拜占庭/后门更新。  
- **实验**：在 MNIST 与 FashionMNIST 上，对比多种最新防御，误判率低于 1%，在无攻击情况下几乎不影响整体性能。  

#### 1.6 LLM 越狱防御效能评估 —— **You Can't Eat Your Cake and Have It Too**  
- **研究空白**：此前大多只测防御的“成功率”，忽视防御对模型日常性能的损耗。  
- **提出**：**USEBench**（评估套件）和 **USEIndex**（综合指标）来量化 **utility degradation**、**safety elevation** 与 **exaggerated‑safety escalation**。  
- **实验**：在 7 种主流 LLM（包括 LLaMA、ChatGPT）上评估多种防御（prompt 检测、模型微调等），发现大多数防御在提升安全的同时会显著降低业务性能；仅微调类防御在整体上取得最优平衡。  

#### 1.7 硬件 IP 逆向攻击 —— **Library‑Attack**  
- **威胁模型**：拥有供应链特权且熟悉目标 IP 与现有防护（混淆、伪装、裁剪）的 adversary。  
- **攻击步骤**：  
  1. 构建已知 IP **design library**；  
  2. 使用商业 EDA 工具的 **结构相似度度量** 对目标芯片进行匹配，找出最相近的候选 IP。  
- **评估**：在 **ISCAS89** 基准上做了转换实验，展示现有 IP 级防护在此高级威胁模型下仍可被破解。  

#### 1.8 IIoT 入侵检测 —— **Adaptive Cyber‑Attack Detection in IIoT Using Attention‑Based LSTM‑CNN Models**  
- **模型架构**：**LSTM‑CNN‑Attention**，先用 LSTM 捕获时序依赖，再用 CNN 提取局部特征，最后用 Attention 聚焦关键时间点。  
- **数据处理**：采用 **SMOTE** 解决 **Edge‑IIoTset** 数据集的类别不平衡。  
- **结果**：二分类 **准确率 ≈ 100%**，多分类 **准确率 99.04%**，损失 0.0220%，显著优于其他深度学习基线。  

### 2️⃣ 区块链安全与量子防护  

#### 2.1 量子时代的区块链风险评估 —— **Blockchain Security Risk Assessment in Quantum Era**  
- **核心**：系统性分析 **Bitcoin、Ethereum、Ripple、Litecoin、Zcash** 等主流链在面对量子攻击时的薄弱环节（网络、矿池、交易验证、合约、钱包）。  
- **方法**：结合 **STRIDE** 威胁模型，列举量子破解对 **数字签名、哈希、加密** 的直接危害。  
- **对策**：提出 **Hybrid Migration Strategy**：在保留经典密码的同时，逐步引入 **量子抗性算法**（如基于格点的签名、哈希‑基‑签名），并给出迁移路线图和安全蓝图。  

#### 2.2 去中心化金融机器人检测 —— **BotDetect**  
- **目标**：在 **Ethereum、BSC、Solana** 等 EVM 兼容链上检测恶意交易机器人。  
- **框架**：**Decentralized Federated Learning (DFL)**，采用智能合约协调节点本地模型训练，使用 **permissioned consensus** 在链上聚合模型更新。  
- **优势**：兼顾 **隐私**（本地数据不泄漏）与 **去中心化**（无单点失效），实验表明检测精度高且可横向扩展。  

#### 2.3 基于 SSI 的健康数据治理 —— **Empower Healthcare through a Self‑Sovereign Identity Infrastructure**  
- **技术栈**：**Decentralized Identifiers (DIDs)**、**Verifiable Credentials (VCs)**、区块链不可篡改账本、代理模型。  
- **功能**：支持患者‑医师‑实验室全链路交互、数据访问撤销、紧急授权、备份与恢复。  
- **实现**：构建原型并在患者‑医生交互场景下验证，突出 **患者中心化存储** 与 **合规审计** 能力。  

### 3️⃣ 隐私保护与合规框架  

#### 3.1 元宇宙开发者隐私调研 —— **The Dilemma of Privacy Protection for Developers in the Metaverse**  
- **调查**：面向元宇宙开发者的问卷、法律框架研读、API 文档分析。  
- **发现**：开发者对隐私重要性有共识，但缺乏 **敏感数据识别** 与 **保护指南**；现有 API 文档只说明收集方式，未覆盖识别与防护。  

#### 3.2 NoC 安全的机器学习 IDS —— **Application of Machine Learning Techniques for Secure Traffic in NoC‑based Manycores**  
- **场景**：片上网络（Network‑on‑Chip）是多核处理器的通信骨干，易受 **DoS** 攻击。  
- **方案**：利用 **机器学习 + 时间序列** 方法构建入侵检测系统（IDS），并在 **OVP** 高层仿真平台上收集流量数据，计划与低层仿真对齐以提升精度。  

#### 3.3 钓鱼防护游戏化学习 —— **Phishing Awareness via Game‑Based Learning**  
- **创新**：基于 **Large Language Model** 动态生成对话与题目，加入随机状态与时限挑战，提高沉浸感。  
- **实验**：两组受试者对照实验，游戏组的钓鱼识别意识提升 **24%**，自信度提升 **30%**。  

#### 3.4 LLM 隐私防护框架对比 —— **Deploying Privacy Guardrails for LLMs**  
- **系统**：**OneShield Privacy Guard**，在企业（Data and Model Factory）与开源（PR Insights）两种部署情境下评估。  
- **性能**：在 26 种语言上 F1 达 **0.95**，优于 **StarPII**、**Presidio** 最高 12%；在开源案例中 F1 **0.86**，三个月削减人工审查 300 小时，捕获约 **8.25%** 的隐私风险 PR。  

#### 3.5 数据治理框架 —— **Data Protection through Governance Frameworks**  
- **内容**：系统阐述 **治理框架**（风险管理、访问控制、数据质量、合规）对 GDPR、HIPAA、CCPA 的支撑作用。  
- **案例**：跨行业案例分析，指出实施难点（文化、技术、组织）与新兴技术（自动化合规、AI 监控）对治理的助力。  

### 4️⃣ 新型密码原语与零知识技术  

#### 4.1 基于天平与硬币的布尔函数计算 —— **Balance‑Based Cryptography**  
- **贡献**：将 **天平 + 硬币** 物理道具用于 **安全多方计算（MPC）**，设计四套协议能够 **任意 n‑变量 Boolean 函数** 的零知识计算。  
- **意义**：展示了密码学可在极简硬件（无电子元件）实现，适用于资源极端受限或需要可验证的实物交互场景。  

#### 4.2 LoRA 零知识验证 —— **ZKLoRA**  
- **背景**：LoRA 是对大模型进行低秩适配的流行手段，权重商业价值高。  
- **方案**：提出 **Multi‑Party Inference** 与 **succinct ZK proof**，在 **1‑2 秒** 内验证 LoRA 与基模型的兼容性且不泄露 LoRA 权重。  
- **价值**：为模型市场、合约式训练提供可信的交付机制，兼顾 **IP 保护** 与 **合作安全**。  

---

## VI. 综合趋势与未来工作指引

1. **对抗性安全成为主流研究核心**  
   - 从传统数据投毒到跨模型、跨系统的 **撤销攻击、前置抢先、硬件逆向**，攻击向量呈现“深度融合”趋势。  
   - 对策从 **统计检验（Conformal Separability）**、**基于 VAE 的可信度评估** 到 **Hybrid Migration（量子）**、**Zero‑Knowledge 验证**，均在追求 **理论可证、实测可行** 的双重保障。

2. **区块链安全进入多层次防护**  
   - **量子抗性** 与 **去中心化学习** 双轨并进：既要在密码层面迁移到格点/哈希基签名，又要在系统层面通过 **DFL+Smart Contract** 实现检测与防护。  
   - **前置抢先（Snipping）** 暴露了对 **交易池** 费用机制的系统性弱点，提示未来需引入 **公平排序（Fair Mempool）** 或 **加密拍卖** 机制。

3. **隐私合规与机器学习深度融合**  
   - **OneShield**、**USEBench**、**FL‑CLEANER** 等展示了 **隐私监管** 与 **算法安全** 的协同设计思路：在数据/模型层面植入 **可审计、可度量** 的安全策略。  
   - **元宇宙**、**健康数据** 领域的 **SSI** 方案暗示，未来隐私将从 “合规” 向 “用户自主管理” 转变，区块链的不可篡改与可验证特性将是关键支撑。

4. **硬件与物理层面的密码创新**  
   - **Balance‑Based Cryptography** 与 **Library‑Attack** 分别展现了“极简物理实现” 与 “逆向高级威胁模型” 两极的研究路向，提醒学界在推动新型原语的同时，需要同步评估 **供应链安全** 与 **逆向防护**。  

5. **可解释与可量
