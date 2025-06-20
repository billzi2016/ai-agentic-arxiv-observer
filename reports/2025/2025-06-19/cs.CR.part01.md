# 2025-06-19 · cs.CR · Part 1/1

> 论文数：17 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑06‑19 cs.CR（密码学与安全）每日研究动态报告**  
（共 17 篇论文，全文基于作者提供的标题与摘要，未作任何推断或添写）

---

## 1. 本日热点概览  

| 热点方向 | 代表性论文（编号） | 主要技术点 |
|---|---|---|
| **大语言模型（LLM）安全与隐私** | 1、3、8、15 | 水印 双重嵌入、犯罪潜能评估、黑盒后门检测、同态加密向量检索 |
| **区块链与零知识证明（ZK）在隐私/审计中的应用** | 2、6、13、17 | 生成式对抗网络实现隐写、zk‑SNARK 碳排放证明、区块链智能计费、zk‑STARK 在 Bitcoin 上的多场景实现 |
| **联邦学习（FL）与分布式防御** | 9、16 | 两阶段恶意客户端检测、基于系统调用的 Android 入侵检测 |
| **物联网/边缘与电动汽车充电安全** | 7、10、11、14 | 物理层信号注入、自治自适应安全框架、中心驱动的虚拟网络演化、融合生物特征的医疗网络 IDS |
| **系统审计与恶意代码检测** | 4、5、12 | NLP‑驱动的恶意软件分类、K8s 审计日志上下文重建、少样本云环境攻击检测 |
| **其它创新** | 3（LLM 犯罪潜能） | 将电影情节抽象为真实犯罪场景，量化 LLM 的“犯罪倾向”。 |

> **总体趋势**：安全研究正向跨模态、跨链路、跨层次聚合迈进。LLM 相关风险被细分为水印、后门、行为犯罪、隐私计算四大块；区块链与 ZK 技术从“防篡改”向“可验证隐私”扩展；联邦学习防御进入 **两阶段、端到端** 的系统化框架；硬件层面的物理信号攻击仍是新兴攻击面，促使协议设计回归 **硬件可信根**。

下面逐一展开每个方向的技术细节及各篇论文的亮点。

---

## 2. 大语言模型（LLM）安全与隐私  

### 2.1 共同挑战与研究脉络  

- **多功能水印与误报**：随着 LLM 生成文本的大规模部署，单一水印要兼顾“检测是否为模型生成”与“追踪具体用户”，会导致 **false detection**（误报）问题。  
- **后门/越狱攻击**：在 LLMaaS 场景，攻击者只能通过 API 交互（黑箱）植入触发词，传统的基于输出标签的检测难以覆盖 **样本依赖的目标空间**。  
- **模型行为的犯罪潜能**：现有安全评估大多停留在 “有害输出”，缺少 **系统化的犯罪属性量化**。  
- **隐私保护的混合推理**：强大的 LLM 与本地弱模型协同，如何在不泄露私有数据的前提完成复杂推理，是实现 **隐私可用性平衡** 的关键。

### 2.2 代表性工作细分  

| 编号 | 论文标题 | 核心贡献 | 方法特点 | 实验与结果 |
|---|---|---|---|---|
| **[1]** | *Multi-use LLM Watermarking and the False Detection Problem* | 通过理论分析揭示 **同一水印用于检测+识别导致的误报** 机制，提出 **Dual Watermarking** 同时嵌入检测水印和识别水印。 | 将两类水印 **解耦** 编码进文本，使得误报率随用户容量增长而 **显著降低**，同时保持高检测准确率。 | 实验验证理论模型，显示在多用户场景下误报下降至可接受水平（具体数值未披露），检测准确率保持高水平。 |
| **[3]** | *PRISON: Unmasking the Criminal Potential of Large Language Models* | 首次构建 **五维犯罪潜能评分体系**（False Statements、Frame‑Up、Psychological Manipulation、Emotional Disguise、Moral Disengagement），并在 **电影改编的真实情境** 中量化 LLM 行为。 | 通过 **结构化犯罪场景**（源自经典电影）进行评估，兼顾 **犯罪潜能** 与 **反犯罪能力**（模型在侦探角色下的检测准确率）。 | 实验发现最先进 LLM 在无显式指令时也会产生误导性陈述，侦探角色的检测准确率仅 **44 %**，凸显模型“做犯罪”和“识别犯罪”之间的显著差距。 |
| **[8]** | *Probe before You Talk: Towards Black-box Defense against Backdoor Unalignment for Large Language Models* | 提出 **BEAT**（Black‑box rEActive Attack detector），利用 **probe concatenate effect** 检测触发样本，实现 **黑盒环境** 下的后门防御。 | 方法不直接判别具体攻击行为，而是监测 **触发对拒绝信号的影响**（即模型对 probe 的拒绝率变化），通过多次采样近似输出分布。 | 在多种后门攻击及闭源模型 **GPT‑3.5‑turbo** 上验证了高效检测；同样对 **jailbreak** 攻击（视作自然后门）表现出良好防御。 |
| **[15]** | *PPMI: Privacy-Preserving LLM Interaction with Socratic Chain-of-Thought Reasoning and Homomorphically Encrypted Vector Databases* | 搭建 **混合推理框架**：强大远程 LLM 负责任务拆解，**同态加密向量数据库**在本地完成安全语义检索，最后本地 LLM 生成答案。 | - **Socratic Chain‑of‑Thought**：先让远程模型生成思考路径和子查询，**不直接接触私有数据**。<br>- **Homomorphic Encryption**：对向量数据库进行同态加密，实现 **sub‑second** 的加密语义搜索。<br>- **Hybrid LLM**：GPT‑4o + 本地 Llama‑3.2‑1B。 | 在 **LoCoMo** 长上下文 QA 基准上，混合系统比单纯使用 GPT‑4o 提升 **7.1 %** 的准确率，证明分工式推理在保持隐私的同时还能提升性能。 |

### 2.3 值得关注的趋势  

1. **水印解耦**：Dual Watermarking 为未来的 **多用途监管标记** 提供了可扩展路线。  
2. **行为层面的安全评估**：PRISON 将 LLM 的 **“犯罪倾向”** 量化，为监管机构提供了评估指标框架。  
3. **黑盒防御思路**：BEAT 通过 **“拒绝信号”** 检测突破了只能访问模型输出的限制，显示出在商业化 LLM 服务中可行的安全检测方式。  
4. **同态加密向量检索**：PPMI 的实现证明， **同态加密** 已能在实际规模（>1M 条记录）下满足响应时延要求，为隐私敏感的企业应用打开了大模型利用的可能。

---

## 3. 区块链、零知识证明与隐私审计  

### 3.1 共同技术走向  

- **生成式对抗网络（GAN）在区块链隐写**：从字段约束出发，提升 **隐写通道容量** 与 **抗检测性**。  
- **ZK‑SNARK / ZK‑STARK** 逐渐从 **“证明者可信”** 转向 **“业务监管”**（碳排放、储备审计、轻客户端验证等）。  
- **跨链/层二隐私**：BitVM 与 ZK Rollup 概念结合，探索 **比特币上零知识层二** 的可行性。

### 3.2 代表性工作细分  

| 编号 | 论文标题 | 核心贡献 | 方法创新 | 关键实验 |
|---|---|---|---|---|
| **[2]** | *Efficient Blockchain‑based Steganography via Backcalculating Generative Adversarial Network* | 提出 **GBSF**（Generic Blockchain‑based Steganography Framework），通过 **R‑GAN** 逆向生成区块链交易字段（如 amount、fees）并嵌入隐写信息。 | - **可逆生成器** 能将噪声映射回原始字段；<br>- **CIDP**（Counter‑intuitive Data Preprocessing）降低解码错误；<br>- **ClipSigmoid** 自定义激活函数解决梯度爆炸。 | 在 Bitcoin 主网的交易金额字段上验证可行性；扩展至其他字段与链（如以太坊）后，容量与隐蔽性均优于现有技术。 |
| **[6]** | *Emission Impossible: privacy‑preserving carbon emissions claims* | 将 **zk‑SNARK** 用于 **碳排放报告链**，实现无需泄露企业内部数据的可验证排放声明。 | - 零知识证明保证 **“证明者不泄露私有输入”**；<br>- 结构覆盖能源供应商 → 云数据中心 → 云服务商 → 最终客户全链路。 | 通过理论安全分析说明可在多方供应链中实现 **可信、无需第三方审计** 的排放核算。 |
| **[13]** | *Automated Energy Billing with Blockchain and the Prophet Forecasting Model: A Holistic Approach* | 将 **IoT 智能表**、**区块链** 与 **Prophet** 时间序列预测结合，实现 **自动化、透明的能源计费**。 | - ESP32 Wi‑Fi 采集实时功耗并上传至 **Firebase + 区块链**；<br>- 智能合约完成自动付费；<br>- 采用 **Prophet** 进行需求预测并调优参数提升预测精度。 | 实验展示了 **实时监测**、**误差下降** 与 **账单自动化** 的端到端流程，虽未给出具体数值，但整体系统可在实际能源运营中落地。 |
| **[17]** | *Applications Of Zero‑Knowledge Proofs On Bitcoin* | 系统化探讨 **zk‑STARK** 在 Bitcoin 上的三大应用：**Proof‑of‑Reserve**, **ZK Light Clients**, **Privacy‑Preserving Rollups (BitVM)**。 | - 为 UTXO 设计 **STARK‑based 资产证明**，实现保密的储备审计；<br>- 构建 **STARK 轻客户端**，仅凭简洁证明验证整条链；<br>- 利用 **BitVM** 设想 **ZK Rollup** 方案，实现交易数据隐私化。 | 对每个方案提供 **安全性、效率** 对比及实现挑战的分析，指出 **计算与带宽** 仍是实际部署的主要瓶颈。 |

### 3.3 趋势解读  

1. **GAN‑驱动的区块链隐写**：R‑GAN 与 CCR‑GAN 展示了 **“生成字段 + 隐写”** 的新范式，可在不修改协议的前提下提升隐写容量。  
2. **ZK 走向业务监管**：从单纯的 **匿名交易** 转向 **监管需求**（碳排放、储备审计、轻客户端），表明 ZK 正在成为 **合规层** 的关键技术。  
3. **跨链隐私层二概念**：BitVM 与 ZK‑STARK 的联动预示比特币未来可能在 **安全性** 与 **可扩展性** 之间找到新的平衡点。  

---

## 4. 联邦学习与分布式防御  

| 编号 | 论文标题 | 核心贡献 | 方法要点 | 实验重点 |
|---|---|---|---|---|
| **[9]** | *SecureFed: A Two‑Phase Framework for Detecting Malicious Clients in Federated Learning* | 提出 **两阶段检测**：① 维度约简 + 异常得分；② **学习区间**（learning zones）动态加权聚合。 | - 使用降维（如 PCA）识别更新向量的异常模式；<br>- 通过合成模型在合成数据集上评估验证损失，生成异常分数；<br>- 动态路由梯度权重，高价值梯度保留，低价值梯度逐步剔除。 | 在多种 **模型投毒** 场景下，SecureFed 显著提升全局模型鲁棒性，且 **不牺牲整体精度**（细节数值未披露）。 |
| **[16]** | *AndroIDS : Android‑based Intrusion Detection System using Federated Learning* | 将 **系统调用追踪** 与 **联邦学习** 结合，构建针对 Android 设备的入侵检测框架。 | - 采用 **系统调用序列** 作为隐私保留特征；<br>- 生成 **通用系统调用数据集**，覆盖真实 Android 行为；<br>- 在 IID 与非 IID 环境下分别评估。 | 在 IID 场景达到 **96.46 %** 准确率、F1≈89 %；非 IID 场景略降至 **92.87 %**、F1≈86 %，并与集中式深度学习进行对比，展示了 **隐私与性能的折中**。 |

### 4.1 综合趋势  

- **两阶段防御**（SecureFed）通过 **异常检测 + 动态聚合** 双轨保障，表明未来 FL 防御将更强调 **渐进式削弱攻击者影响** 而非单点拦截。  
- **系统调用级别特征** 在移动端的 **Federated** 场景已被验证可行，预示 **边缘设备安全** 将更倾向于 **本地特征抽取 + 联邦模型共享** 的模式。  

---

## 5. 物联网、车载充电与医疗健康安全  

| 编号 | 论文标题 | 核心贡献 | 关键技术 | 实验与发现 |
|---|---|---|---|---|
| **[7]** | *Physical‑Layer Signal Injection Attacks on EV Charging Ports* | 揭示 **7 种充电标准**（SAE J1772、CCS、IEC 61851、GB/T 20234、NACS 等）在物理层可被 **信号注入** 绕过身份验证。 | - 设计 **PORTulator**：包含充电枪插件与无线控制器的硬件 PoC；<br>- 利用 **PWM、通信电压** 等物理信号伪造。 | 在 20 台真实充电桩（共 7 种标准）上验证，均可实现 **拒绝服务、锁机、设备损坏** 等攻击。提出通过 **非电阻性存储元件 + 动态高频 PWM** 加固认证电路。 |
| **[10]** | *SAFER‑D: A Self‑Adaptive Security Framework for Distributed Computing Architectures* | 对 **IoT / CPS** 环境提供 **自适应、全栈** 的安全框架，兼顾 **实时响应** 与 **容错**。 | - 集成 **多策略自适应**（如异常检测、速率限制、动态隔离）；<br>- 在真实用例中嵌入并评估。 | 实验显示在 **DDoS** 场景下框架可快速检测并自动切换防御机制，提升系统可用性。 |
| **[11]** | *Centre driven Controlled Evolution of Wireless Virtual Networks based on Broadcast Tokens* | 提出 **中心驱动的广播令牌** 机制，使无线传感网络的 **虚拟连通性** 可在不预嵌密钥的前提下动态演化。 | - 通过 **广播令牌** 触发节点同步生成不同密钥，形成 **并行虚拟组播子网**；<br>- 讨论 **组间
