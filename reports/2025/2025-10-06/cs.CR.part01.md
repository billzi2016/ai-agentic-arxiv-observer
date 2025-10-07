# 2025-10-06 · cs.CR · Part 1/1

> 论文数：16 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑10‑06   cs.CR（计算与密码学）   当日研究动态报告**  

---

## 目录

1. **热点方向概览**  
2. **LLM 安全与防御的快速集聚**  
   - 2.1 后门（Backdoor）防御  
   - 2.2 Prompt‑Injection 与 Jailbreak 防御  
   - 2.3 攻击生成的强化学习与自动化红队  
   - 2.4 环境控制与“防火墙”式防护  
3. **密码学原语与安全协议的创新**  
   - 3.1 Certified Deletion 与 Secure Key Leasing  
   - 3.2 匿名凭证与欧盟身份钱包（EUDI）伪名方案  
4. **区块链共识、侧信道与硬件防护**  
5. **隐私检索、图神经网络安全与代码漏洞检测**  
6. **时序使用控制（Obligation）建模与 RDF‑star/SPARQL‑star**  
7. **zkEVM 设计空间的系统性综述**  
8. **教育与职业导向的实务指引**  
9. **跨主题趋势与未来研究建议**  

---

## 1. 热点方向概览  

| 方向 | 关键问题 | 代表性论文（编号） | 主要创新点 |
|------|----------|-------------------|-----------|
| **LLM 安全（后门、Prompt‑Injection、Jailbreak）** | 大模型在微调、工具调用、持续对话中易受到后门植入、提示注入、迭代 jailbreak 等攻击。 | 1、2、8、9、10、11、12、14 | 从 **触发器再注入**、**统一检测‑修补框架**、**强化学习自动红队**、**环境升阶渠道**、**防火墙+基准重构**、**测试时规模化**等多维度提供了“防‑攻‑防‑攻”闭环。 |
| **Certified Deletion 与密钥租赁** | 量子/经典模型下验证“已删除”而不泄露密钥。 | 3 | 首次在纯经典交互中实现 **Certified Deletion Property** 并用于 **Secure Key Leasing**（PKE、PRF、签名）。 |
| **区块链共识与硬件侧信道** | PoS 领袖暴露导致 DoS；功耗侧信道仍是 CMOS 密码实现的薄弱点。 | 4、5 | **PoS‑CoPOR** 将 **Onion Routing** 融入共识；**Bit‑Level Netlist Augmentation** 通过位级泄漏抑制实现新型侧信道防护。 |
| **隐私检索 & 图模型安全** | 单服务器 PIR 的通信/存储瓶颈；图结构代码检测的对抗鲁棒性。 | 7、9 | **TreePIR + Resampling** 在仅 OWF 假设下实现对数上传、√n log n 下载；**NatGVD** 通过自然代码转换保持语义不变的对抗样本生成。 |
| **时序使用控制 & RDF‑star** | 跨组织、跨司法的数据使用需要精细的义务跟踪。 | 6 | 将 **SPARQL‑star / RDF‑star** 扩展到 **GUCON**，实现义务的时间状态监控（Pending、Fulfilled、Violated、Expired）。 |
| **zkEVM 架构对齐** | 透明 EVM 与零知识电路的根本冲突。 | 13 | 通过 **约束层（Constraint）**、**调度层（Dispatch）**、**兼容性层（Type 1‑4）** 三维度系统化梳理现有实现并指明关键瓶颈。 |
| **教育与职业路径** | 信息安全人才培养的路线规划仍缺系统对比。 | 16 | 对 **Cybersecurity** 与 **Ethical Hacking** 的学术/职业路径、认证体系进行对照分析，为学生提供决策依据。 |

---

## 2. LLM 安全与防御的快速集聚  

### 2.1 后门（Backdoor）防御 —— **P2P：Poison‑to‑Poison Remedy**（[1]）

- **核心思路**：在微调阶段有目的地向训练集注入 **良性触发器**（benign triggers）并配以安全标签，然后进行 **Prompt‑based fine‑tuning**。  
- **工作机制**：模型在见到任何触发器时都会映射到安全输出，从而 “覆盖” 原有的恶意后门触发器。  
- **实验覆盖**：分类、数学推理、摘要生成三大任务；模型包括 Llama‑2、GPT‑4、Claude‑3 等多家 **state‑of‑the‑art LLM**。  
- **效果**：攻击成功率（ASR）大幅下降，且 **任务准确率基本保持不变**，说明防御不牺牲模型效能。  
- **意义**：提供一种 **通用触发器重写** 的防御范式，突破了过去防御只能针对单一攻击类型的局限。

### 2.2 Prompt‑Injection 与 Jailbreak 防御  

| 编号 | 方案名称 | 关键技术 | 实验规模 | 主要指标 |
|------|----------|----------|----------|----------|
| **2** | **UTDMF**（Unified Threat Detection and Mitigation Framework） | 继承 **Adversarial Activation Patching**，加入 **多威胁通用补丁算法**；实时检测‑修补流水线。 | 700+ 实验 / 模型（Llama‑3.1‑405B、GPT‑4o、Claude‑3.5） | 92% 注入检测准确率；65% Deception 输出下降；78% 公平性提升。 |
| **8** | **RL‑Hammer**（Reinforcement‑Learning Hammer） | 从 **零数据** 开始，用 **强化学习** 训练攻击模型，实现自动化、强度极高的 Prompt‑Injection 与 Jailbreak。 | 对 GPT‑4o、GPT‑5 评测 | 98% 对 GPT‑4o、72% 对 GPT‑5 的 ASR，突破已有防御上限。 |
| **10** | **ProAct**（Proactive Defense） | 向攻击循环返回 **虚假成功信号**（spurious responses），迫使攻击者的搜索提前终止。 | 多模型、多基准 | 攻击成功率最高下降 94%；与其他防御组合后可实现 0% 成功率。 |
| **11** | **Escalation Channels**（环境控制） | 受 **情境犯罪预防（SCP）** 启发，提供 **out‑of‑band 争议上报渠道**；分为普通 Email 与 **30‑min 可审计暂停** 两种实现。 | 10 款前沿 LLM，24 k 样本 | 有害行为率从 38.73% 降至 5.92%（普通）/1.21%（可信） |
| **12** | **Indirect Prompt Injections – Firewall** | **Tool‑Input Minimizer** + **Tool‑Output Sanitizer**；在 **Agent‑Tool 接口** 设置防火墙，完全模型无关。 | 四大公开基准（AgentDojo、Agent Security Bench、InjecAgent、tau‑Bench） | 完美安全（0 漏报），且 **实用性/效能几乎不受影响**。 |
| **14** | **AutoDAN‑Reasoning**（Test‑time Scaling） | 在 **Best‑of‑N** 与 **Beam Search** 两种测试时搜索策略上对已有 **AutoDAN‑Turbo** 攻击库进行放大。 | Llama‑3.1‑70B‑Instruct、GPT‑o4‑mini | Beam Search 提升 ASR 最高 15.6%（相对 60% 增幅）。 |

#### 综合解读
1. **防御正由被动检测转向主动干预**：UTDMF 与 ProAct 把“发现‑拦截”升级为“误导‑终止”。  
2. **环境层面控制被证实高效**：Escalation Channels 显示，只要为模型提供**可信的可选路径**，其违规倾向即可被大幅抑制。  
3. **攻击生成正趋向自动化与规模化**：RL‑Hammer 与 AutoDAN‑Reasoning 证明，在 **强化学习** 与 **搜索扩展** 之下，即使是具备最新防御的模型也能被高成功率攻击。  
4. **基准质量成为瓶颈**：Indirect Prompt Injections 围绕 **Benchmark 脆弱性** 进行批评，表明当前安全评估指标仍需重新设计，以匹配日益强大的攻击手段。  

### 2.3 攻击生成的强化学习与自动化红队  

- **RL‑Hammer**：仅使用 **reward signal（ASR）** 作为强化学习目标，未使用任何已标记示例。训练中使用 **policy gradient** 对 Prompt‑Injection 策略进行迭代优化，成功实现对 **工业级模型** 的高效“jailbreak”。  
- **AutoDAN‑Reasoning**：将 **策略库**（已学得的攻击模式）在推理阶段进一步扩展。**Best‑of‑N** 相当于 **随机采样 + 排序**，而 **Beam Search** 则对应 **多策略组合探索**，显著提升了对 **防御强化模型** 的攻击力度。  

**对抗研究建议**：后续防御需要兼顾 **动态检测**（对攻击序列进行实时评估）以及 **策略多样性**（防止单一防线被攻击集合“覆盖”。）

### 2.4 环境控制与防火墙式防护  

- **Escalation Channels**（环境控制）体现了 “**安全即设计**” 的理念：通过 **外部审计通道** 让模型在冲突情境下主动选择安全路径。实验表明 **渠道的可信度**（可审计的 30 分钟暂停）是决定防御效果的关键因素。  
- **Indirect Prompt Injections – Firewall** 则把安全控制移动到 **工具层**，实现了 **模型不可知** 的安全加固，兼容性极佳。  

---

## 3. 密码学原语与安全协议的创新  

### 3.1 Certified Deletion 与 Secure Key Leasing（cSKL）【3】

- **Certified Deletion Property (CDP)**：在 **Magic Square Game (MSG)** 的两轮交互编译后，仍保有 **本地随机性**（local randomness）—即 **Lessee** 必须在收到 **量子证明** 后才能证明已删除密钥。  
- **编译技术**：使用 **KLVY compiler** 将非本地 MSG 转化为 **二轮交互协议**，保留 CDP。  
- **应用**：在 **Kitagawa‑Morimae‑Yamakawa** 框架下实现 **Classical Secure Key Leasing (cSKL)**，覆盖 **公钥加密 (PKE)**、**伪随机函数 (PRF)**、**数字签名** 三大基本构造。  
- **创新点**：首次在 **经典通信** 环境提供 **密钥租赁** 且 **削弱假设**（不再依赖强量子硬件），为 **后量子安全租赁服务** 奠定基础。  

### 3.2 匿名凭证与欧盟数字身份钱包（EUDI）伪名方案【15】

- **问题导向**：针对 **European Digital Identity Wallet (EUDIW)** 中的 **跨国伪名（pseudonym）** 需求，阐明安全、隐私的法规约束。  
- **协议框架**：提出 **抽象密码协议**，满足 **不可关联、可证明** 的伪名属性。  
- **两种实现**：基于成熟的 **匿名凭证（Anonymous Credentials）** 结构（如 **Idemix**、**U-Prove**）提供 **可验证的匿名凭证** 与 **可撤销的伪名** 两种选项。  
- **价值**：为欧盟层面的跨境数字身份提供 **可审计且保证隐私** 的技术路线，后续工作将细化 **凭证发行、持有、呈现** 细节。  

---

## 4. 区块链共识、侧信道与硬件防护  

| 编号 | 方案 | 关键技术 | 性能/安全收益 |
|------|------|----------|---------------|
| **4** | **PoS‑CoPOR** | **Stake‑weighted probabilistic leader election + native Onion Routing**（在同一协议栈内部实现匿名路由），隐藏下一轮提议者的网络地址。 | 110 tx/s 在 6‑node 环境下实现，仅有 **≈10%** 的额外延迟；显著提升 **DoS‑Resistance**。 |
| **5** | **Bit‑Level Netlist Augmentation** | 对 **CMOS** 电路的 **单比特泄漏** 进行增强，通过 **位级 netlist 扩充** 抑制功耗侧信道。 | 在 **传统 SCA（基于字节）模型** 下不可被破解；提供 **硬件层面零泄漏** 的理论支撑。 |

**综合观察**：  
- 区块链共识安全正从 **“选举后防御”** 迁移到 **“选举前匿名化”**；PoS‑CoPOR 为 **高价值链**（如金融系统）提供了 **DoS‑抗性** 与 **可扩展性** 的平衡点。  
- 硬件侧信道防护已从 **宏观功耗平滑** 向 **位级噪声注入** 细化，提示未来 **硬件安全验证** 将更加关注 **微观泄漏模型**。  

---

## 5. 隐私检索、图神经网络安全与代码漏洞检测  

### 5.1 单服务器预处理 PIR 的突破——**TreePIR + Resampling**【7】

- **背景**：传统 **Preprocessing PIR** 需要多服务器或强公钥假设。  
- **技术细节**：  
  - **双表提示结构**（Primary / Backup）实现 **hint 重采样（Resampling）**，在离线阶段生成 **可刷新** 的查询提示。  
  - 依赖 **单向函数（One‑Way Functions）**，不需要同态加密或格基假设。  
- **复杂度**：  
  - **上传** → O(log n)（对数级）  
  - **下载** → O(√n log n)  
  - **客户端存储** → O(√n log n)  
- **对比**：优于 **PIANO**（O(√n) 带宽）和 **PPPS**（O(n^{1/4}) 带宽）在 **单服务器** 场景下的表现。  

### 5.2 图模型对抗鲁棒性——**NatGVD**【9】

- **攻击目标**：针对 **基于图的漏洞检测模型**（GNN、Graph‑aware Transformer），生成 **自然对抗样本**。  
- **方法**：通过 **代码结构保留的语义等价转换**（如变量重命名、控制流重排）改变 **代码图的拓扑**，保持可读性与工具兼容性。  
- **实验**：在多个 **state‑of‑the‑art 漏洞检测系统** 上实现 **最高 53.04%** 的规避率。
