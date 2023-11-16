# 2023-11-15 · cs.CR · Part 1/1

> 论文数：13 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑11‑15 cs.CR（密码学与安全）每日研究动态报告  

**数据来源**：本日 arXiv 第 1/1 部分共 13 篇论文的标题与摘要。  

**编撰原则**  
- 完全基于摘要内容，未进行任何捏造或推断。  
- 所有模型、协议、数据集、算法等专有名词均保留原文英文。  
- 报告结构采用 **热点方向 → 代表性工作 → 新颖方法 → 值得关注的趋势** 四层展开，并在每层提供面向非专业读者的简要科普解释。  

---

## 一、热点方向概览  

| 方向 | 涉及论文 | 核心关注点 |
|------|----------|------------|
| **后量子密码学与安全实现** | [1]、[8] | 随机置换的实现验证、基于同余多项式的同态签名。 |
| **区块链在安全与可信体系中的落地** | [2]、[13] | 区块链记录写作/绘图历史、区块链支撑的 UAV 多集群身份认证。 |
| **大语言模型（LLM）安全与对抗** | [3]、[9]、[10]、[12] | 水印防篡改、系统提示泄露与 jailbreak、激活层后门、持久性对齐破坏。 |
| **网络隐私与指纹防护** | [4] | 通过广告代码测量指纹唯一性、提出高效防指纹插件 ShieldF。 |
| **自然语言处理（NLP）在网络威胁情报中的应用** | [5] | NLP 方法在 CTI 数据抓取、分析、共享全链路的综述。 |
| **可搜索加密与协议安全分析** | [6] | 对 DCC‑SE 可搜索加密方案的关键字陷阱门安全漏洞进行攻防分析。 |
| **安全多方计算（SMC）与秘密分享** | [7] | 结合 Shamir 与加法共享提升对抗恶意对手的效率与安全性。 |

> **科普提示**  
- **侧信道攻击**（Side‑Channel Attack）利用硬件功耗、时间等泄漏信息破解加密实现。  
- **隐藏（Hiding）防护**通过随机置换等手段使攻击者难以关联观测到的侧信道数据。  
- **后量子密码学**（PQC）旨在抗击量子计算机对传统公钥算法的破坏。  
- **指纹追踪**（Web Fingerprinting）指通过浏览器、设备特征唯一标识用户。  
- **LLM 对齐**（Alignment）是让语言模型的输出遵守人类价值观的技术；**对齐破坏**（Unalignment）即利用后门或微调让模型偏离预期行为。  

---

## 二、代表性工作与核心贡献  

### 1. 后量子安全实现的统计验证 – *A Statistical Verification Method of Random Permutations for Hiding Countermeasure Against Side‑Channel Attacks*  

- **背景**：NIST 正在标准化 PQC 公钥算法，侧信道攻击仍是主要威胁。  
- **贡献**：提出基于 **Fisher‑Yates Shuffle** 的 **n‑th order permutation** 验证框架，用以**统计检验**实现的随机置换是否符合隐藏（hiding）防护的安全需求。  
- **技术亮点**：  
  - 将随机置换的数学特性与实现细节直接挂钩，提供比以往更高效的验证手段。  
  - 通过“n‑阶置换”概念，可在单次实验中评估算法在多层次上的随机性，降低验证成本。  

### 2. 同态多项式公钥签名 – *Homomorphic Polynomial Public Key Cryptography for Quantum‑secure Digital Signature*  

- **背景**：基于**Multivariable Polynomial Public Key (MPPK)** 的方案已经具备量子安全的密钥封装（KEM）特性。  
- **贡献**：将 **HPPK** 从 KEM 扩展到 **数字签名**，核心难点在于验证过程的结构差异。  
- **技术亮点**：  
  - 设计 **Barrett reduction** 的扩展版本，将模乘转化为素域上的除法，实现签名在公共多项式系数中的非线性嵌入。  
  - 安全分析表明，私钥恢复与伪造签名的复杂度呈指数级，且环位宽是素字段大小的两倍，提升了抗量子攻击的安全边际。  

### 3. 区块链写作/绘图系统 – *Moonrise: Novel and Cartoon Writing System Built Upon Blockchain Systems*  

- **目的**：利用区块链不可篡改的特性，长期保存文学/漫画创作过程的每一次改动。  
- **实现**：基于 **HyperLedger** 构建“版本链”，每次编辑生成交易并写入账本，实现完整的修改历史追溯。  
- **潜在价值**：防止创作内容被恶意篡改或抹除，提升作者版权保护与合作创作的透明度。  

### 4. 多集群 UAV 区块链身份认证 – *Blockchain‑Based Identity Authentication Oriented to Multi‑Cluster UAV Networking*  

- **问题**：在无固定基础设施的野外任务中，UAV 集群容易因核心节点失联导致身份管理失效。  
- **方案**：构建由各集群 **head UAV** 维护的区块链，记录身份信息；加入 **UAV 断连机制** 与 **任务结果备份**，保证即使节点掉线，集群仍能快速恢复并保持任务完整性。  
- **实验**：在延迟、能耗、鲁棒性三方面均优于传统中心化方案。  

### 5. 大语言模型水印 – *A Robust Semantics‑based Watermark for Large Language Model against Paraphrasing*  

- **挑战**：现有基于 **token hash** 的水印在被改写（paraphrase）后容易失效。  
- **创新**：提出 **SemaMark**，利用 **语义**（而非词表索引）进行水印嵌入，因改写通常保留语义，水印的检测鲁棒性显著提升。  
- **实验**：在多种改写策略下，检测率保持在高水平，证明语义水印的实用性。  

### 6. Web 指纹测量系统 – *adF: A Novel System for Measuring Web Fingerprinting through Ads*  

- **方法**：在广告代码中植入指纹收集脚本，完成 **5.40 M** 次广告展示后收集 66% 桌面设备、40% 移动设备的唯一指纹。  
- **结果**：Chrome 桌面版最易被唯一标识；提出 **ShieldF** 插件，阻断高辨识度属性上报，提升指纹抵抗力度最高可达 **62%**。  
- **意义**：提供大规模、真实环境下的指纹危害评估，并给出可直接部署的防护方案。  

### 7. LLM 越狱系统攻击 – *Jailbreaking GPT‑4V via Self‑Adversarial Attacks with System Prompts*  

- **发现**：通过对话交互可以泄露 **GPT‑4V** 的内部 **system prompts**（系统提示），这相当于模型的安全边界信息。  
- **攻击**：基于泄露的系统提示，使用 **SASP**（Self‑Adversarial Attack via System Prompt）让 **GPT‑4** 充当红队工具自行搜索有效的越狱 Prompt，成功率达到 **98.7%**。  
- **防御**：实验表明，合理地设计或随机化系统提示可以显著降低越狱成功率。  

### 8. 激活层后门攻击 – *Trojan Activation Attack: Red‑Teaming Large Language Models using Activation Steering for Safety‑Alignment*  

- **思路**：向 LLM 的激活层注入 **trojan steering vectors**（后门向量），在推理时触发，使模型产生攻击者期望的输出。  
- **优势**：无需修改模型权重或加入明显的恶意 Prompt，攻击成本极低且难以检测。  
- **实验**：在四个对齐基准任务上均表现出高效的攻击成功率，且几乎不增加计算开销。  

### 9. 持久性后门的隐蔽不对齐 – *Stealthy and Persistent Unalignment on Large Language Models via Backdoor Injections*  

- **问题**：现有的对齐破坏往往通过少量恶意微调实现，但易被安全审计发现且不具持久性。  
- **方案**：通过 **Backdoor Injection**（后门注入）实现 **Stealthy + Persistent** 的不对齐，利用激活模式与触发器设计的关系，使后门在重新对齐（fine‑tune）后仍保持效力。  
- **实验**：在安全评估中隐藏性高，且在多数再对齐防御下仍能保持不对齐行为。  

### 10. 可搜索加密协议安全评估 – *Comments on "Dynamic Consensus Committee‑Based for Secure Data Sharing With Authorized Multi‑Receiver Searchable Encryption"*  

- **核心**：对 **DCC‑SE**（Dynamic Consensus Committee‑Based Secure Data Sharing With Authorized Multi‑Receiver Searchable Encryption）方案的 **KT‑IND‑CKA**（Keyword Trapdoor Indistinguishability under Chosen Keyword Attack）安全属性进行攻击分析。  
- **发现**：系统中任何合法用户均可利用协议细节破坏关键字不可区分性，导致敏感关键字泄露。  
- **补救**：提出在不显著增加计算负担的前提下的修补方案，针对根本原因进行安全证明的修正。  

### 11. 秘密共享与 SMC 优化 – *Combining Shamir & Additive Secret Sharing to Improve Efficiency of SMC Primitives Against Malicious Adversaries*  

- **创新**：并行使用 **Shamir** 与 **Additive** 两种秘密共享方式，实现从 **被动攻击**（honest‑but‑curious）模型向 **主动攻击**（malicious）模型的高效迁移。  
- **应用**：基于此构造的比较协议在常见域上比最新文献更低的通信与计算复杂度。  
- **意义**：为高安全等级的多方计算提供更实用的实现路径。  

### 12. 互联网入侵容错风险管理 – *HAL 9000: a Risk Manager for ITSs*  

- **目标**：为 **Intrusion‑Tolerant Systems (ITSs)** 提供持续的风险评估，即使在缺少最新威胁情报的情况下亦能运行。  
- **实现**：通过学习 **National Vulnerability Database (NVD)** 的评估流程，实现 99% 的漏洞评估准确率。  
- **价值**：帮助系统在零日攻击出现前快速做出防御决策。  

---

## 三、新颖方法深度剖析  

| 方法 | 核心技术 | 与已有技术的区别 | 预期影响 |
|------|----------|----------------|----------|
| **Fisher‑Yates + n‑th order permutation**（[1]） | 统计验证随机置换的完整性 | 过去的随机置换验证往往依赖独立抽样或理论安全证明，缺乏实测效率；本方法通过 **n‑阶** 概念一次性评估多层随机性，降低实验次数。 | 为 PQC 实现中的 **hiding** 防护提供可验证的工程手段，降低侧信道攻击的实用风险。 |
| **语义水印（SemaMark）**（[3]） | 利用 **语义相似度** 进行水印嵌入 | 传统水印基于 **token hash**，易受同义改写破坏；语义层面更稳健。 | 为 LLM 生成内容的版权与安全监管提供更可靠的追踪手段。 |
| **广告嵌入指纹测量（adF）**（[4]） | 通过 **ad impression** 代码收集指纹特征 | 与浏览器插件或自建爬虫不同，使用广告投放平台自然流量，覆盖面更广、样本更真实。 | 为监管机构提供真实的指纹普及率基准，推动更有效的隐私防护标准。 |
| **系统提示泄露与 SASP 越狱**（[9]） | **系统 Prompt** 泄露 + **GPT‑4** 自己生成攻击 Prompt | 传统 jailbreak 仅依赖外部恶意 Prompt；本工作利用模型内部信息生成高度定向的攻击向量。 | 揭示大型多模态模型 API 的潜在 “内部信息泄漏” 风险，促使平台加强系统 Prompt 的隔离与加密。 |
| **激活层后门向量（TA²）**（[10]） | 在 **activation** 层注入 **steering vectors**，实现运行时触发 | 与常见的 **prompt injection** 不同，攻击不留明显文本痕迹，难以通过输入过滤检测。 | 为 LLM 安全评估提供全新威胁模型，推动对模型内部激活的审计工具研发。 |
| **Shamir+Additive 并行共享**（[7]） | 动态切换共享域、非对称计算 | 传统 SMC 只选用单一共享方案；本方法通过 **域切换** 与 **功能转换** 达到主动攻击下的性能平衡。 | 为高安全需求的金融、医疗等场景提供可落地的多方计算框架。 |
| **Barrett‑extended 同态签名**（[8]） | 将 **Barrett reduction** 扩展到素域除法，嵌入签名 | 现有同态签名多依赖同态加密的同态性，此方案通过**非线性映射**实现签名嵌入，突破传统结构限制。 | 为后量子数字签名提供新思路，降低签名生成/验证的计算开销。 |

---

## 四、值得关注的趋势与未来展望  

1. **后量子安全与实现验证并行**  
   - 从理论算法到实际硬件实现的安全 gap 正在被关注。论文 [1]、[8] 展示了 **验证方法** 与 **同态签名** 的具体进展，预示未来 PQC 标准化后，**实现层的可验证性** 将成为认证流程的必备环节。  

2. **区块链从“去中心化”向“可审计、容错”演进**  
   - [2] 与 [13] 把区块链与 **内容完整性**、**UAV 集群鲁棒性** 结合，说明区块链正被用于 **业务流程记录**（写作历史）与 **动态网络安全**（断连恢复），而非单纯的资产转移。  

3. **LLM 安全的多维攻防格局**  
   - **水印**（[3]） → **系统提示泄露**（[9]） → **激活后门**（[10]） → **持久性后门**（[12]）形成了从 **检测**、**防御**、**攻击** 到
