# 2025-11-14 · cs.CR · Part 1/1

> 论文数：21 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑11‑14 计算机安全（cs.CR）每日研究动态报告**  
*共 21 篇论文（第 1/1 部分）*  

---

## 一、热点概览

| 主题 | 涉及篇数 | 主要趋势 |
|------|----------|----------|
| **联邦学习/分布式学习的安全与隐私** | 2（Armadillo、Bridging Local and Federated Data Normalization） | 侧重 **抗扰动聚合** 与 **隐私‑保密归一化**；采用零知识证明、同态加密等轻量密码学，力求在不增加通信轮次的情况下提升鲁棒性。 |
| **大模型（LLM）在安全中的新角色** | 5（PATCHEVAL、Prompt‑vs‑Fine‑Tuning、SEAL、NegBLEURT Forest、VULPO） | 从 **漏洞修补**、**水印所有权**、**攻击检测** 到 **上下文感知漏洞检测**，呈现 **评测基准化 + 多模态优化** 的趋势。 |
| **生成式 AI 与隐私** | 2（Privacy Challenges and Solutions in RAG‑Enhanced LLMs for Healthcare Chatbots、Securing Generative AI in Healthcare） | 关注 **检索‑增强生成（RAG）** 与 **机密计算** 双重防护，提出 **零信任框架** 与 **隐私评估标准化**。 |
| **软件供应链与供应链攻击路径** | 2（Finding Software Supply Chain Attack Paths with Logical Attack Graphs、Data Poisoning Vulnerabilities Across Healthcare AI Architectures） | 通过 **逻辑攻击图** 与 **跨行业威胁建模**，暴露 **供应链倾斜** 与 **少量样本即能毒化** 的高危态势。 |
| **硬件/网络层安全** | 4（SALT‑V、Adaptive Intrusion Detection for Evolving RPL IoT Attacks、Wi‑Fi CSI Biometrics SoK、Automated Side‑Channel Analysis） | 从 **V2X 实时认证**、**RPL 入侵检测的增量学习**、**CSI 生物识别安全** 到 **二进制侧信道分析**，显示 **低延迟、增量适应、统一评测** 的需求。 |
| **区块链/加密货币激励攻击** | 1（Incentive Attacks in BTC） | 通过 **短期/长期效益指标** 细化了 **自私挖矿、区块隐藏、币跳转** 等攻击的真实经济后果。 |
| **游戏安全与反作弊** | 1（Synopticon） | 引入 **用户共识投票** 机制，提供 **隐私友好的反作弊** 替代方案。 |
| **行业特化安全知识体系** | 1（Grid‑STIX） | 将 **STIX 2.1** 扩展至 **电网‑OT** 场景，支撑 **跨域威胁情报共享**。 |
| **属性基访问控制的率提升** | 1（HetDAPAC） | 通过 **属性异构** 与 **中心‑分布混合** 设计，提升 **下载率** 并兼顾 **隐私弹性**。 |
| **本地差分隐私频率估计** | 1（Private Frequency Estimation Via Residue Number Systems） | 利用 **剩余数系统（RNS）** 与 **SubsetSelection**，在 **通信、解码复杂度** 与 **安全性** 之间取得更佳平衡。 |

> **总体趋势**：  
> 1. **LLM 与安全的深度耦合**——从漏洞自动修补到所有权保护，再到对抗 jailbreak 的检测，均出现专门基准或新算法。  
> 2. **轻量化、低时延的密码协议**——面向 V2X、联邦学习、IoT 等实时场景，强调 **三轮以内** 完成安全聚合或 **微秒级** 认证。  
> 3. **供应链与跨域威胁建模** 逐渐从网络层扩展至 **医疗、能源、区块链** 等关键基础设施。  
> 4. **隐私保护从“加密”向“零信任+硬件根基”迁移**——机密计算、可信执行环境（TEE）与多方同态加密成为新标准。  

---

## 二、关键技术方向与代表性工作

### 1. 联邦学习安全与隐私

| 论文 | 核心贡献 | 方法亮点 | 适用场景 |
|------|----------|----------|----------|
| **Armadillo: Robust Single‑Server Secure Aggregation for Federated Learning with Input Validation** | 实现 **扰动抗性**：即使恶意客户端在允许阈值内误报输入，也只能对聚合结果产生受限影响。 | ① 两层轻量安全聚合，仅需整数运算；② **协议协商**（agreement protocol）在 **3 轮** 内剔除恶意贡献；③ 零知识证明用于输入合法性验证。 | 单服务器‑多弱客户端的联邦学习（例如移动端模型训练）。 |
| **Bridging Local and Federated Data Normalization in Federated Learning: A Privacy‑Preserving Approach** | 提出 **“联邦归一化”**——在不泄露单个客户端均值/方差的前提下，模拟全局归一化效果。 | 使用 **同态加密** 计算 **第 k 大/中位数**；基于 **多方全同态加密（MHE）** 实现安全、低通信的归一化参数交换；系统性评估本地 vs 联邦归一化在 **非 IID** 环境下的影响。 | 大规模异构数据联邦学习（如跨医院、跨企业协同建模）。 |

**共性**：均围绕 **“可信聚合”** 与 **“数据不泄露”** 两大安全需求展开；分别从 **协议层**（Armadillo）和 **算法层**（归一化）提供解决方案。不同点在于前者处理 **聚合输出的鲁棒性**，后者关注 **前置特征预处理的隐私**。

---

### 2. 水印与所有权保护

| 论文 | 核心贡献 | 方法亮点 | 评估重点 |
|------|----------|----------|----------|
| **On the Information‑Theoretic Fragility of Robust Watermarking under Diffusion Editing** | 理论证明 **扩散模型编辑** 可使水印信息熵趋于 0，导致几乎 **0%** 的恢复率。 | 提出 **Guided Diffusion Attack**，直接在生成过程中抹除水印信号；提供信息论分析与实验验证。 | 对现有 **深度隐形水印** 系统的 **鲁棒性** 进行极限测试。 |
| **SEAL: Subspace‑Anchored Watermarks for LLM Ownership** | 在 **模型潜在空间** 中嵌入 **多比特签名**，兼顾 **白盒/黑盒** 验证。 | 通过 **模型编辑** 把选定锚点的隐藏向量对齐到 **正交比特向量**；保持原有预测不变，防止常规 **微调/蒸馏** 擦除。 | 与 11 种已有指纹/水印技术对比，展示 **效果、保真度、效率、鲁棒性** 的全方位优势。 |

**共性**：都关注 **AI 作品的版权保护**，但 **攻击模型** 不同——前者针对 **生成式编辑**（图像），后者针对 **模型参数/行为**（语言模型）。两者均通过 **信息论或子空间约束** 来量化并提升水印持久性。

---

### 3. 大语言模型（LLM）在漏洞修补与检测中的新范式

| 论文 | 任务 | 关键创新 | 实验结论 |
|------|------|----------|----------|
| **PATCHEVAL: A New Benchmark for Evaluating LLMs on Patching Real‑World Vulnerabilities** | 为 LLM‑驱动 **自动漏洞修复（AVR）** 设立 **多语言（Go、JavaScript、Python）** 基准。 | 1,000 条 **CVEs（2015‑2025）**，覆盖 65 类 CWE；230 条配套 **沙箱运行时** 用来 **功能+安全** 双重验证。 | 明确展示当前 LLM（GPT‑4、Claude 等）在不同语言、不同 CWE 上的 **成功率差异**，为后续改进提供基准。 |
| **Prompt Engineering vs. Fine‑Tuning for LLM‑Based Vulnerability Detection in Solana and Algorand Smart Contracts** | 检测 **Solana（Rust）/Algorand（PyTeal）** 合约中的 **OWASP‑类漏洞**。 | 构建 **合成标注数据集**；对比 **Prompt、Fine‑Tune、Hybrid** 三种方案；分析不同语言的 **语义稀疏性** 对检测的影响。 | Prompt 方案具 **鲁棒性**，Fine‑Tune 在 **语言结构弱** 时显著提升 **精确率/召回率**。 |
| **VULPO: Context‑Aware Vulnerability Detection via On‑Policy LLM Optimization** | 在 **仓库级上下文** 中检测漏洞并给出定位与因果推理。 | 新数据集 **ContextVul**（函数 + 仓库上下文 + 推理轨迹）；两阶段 **冷启动微调 + On‑Policy RL**，使用 **多维奖励** 与 **难度自适应**。 | VULPO‑4B 在 **Pairwise Pass@1** 上比 Qwen‑3‑4B 提升 203%，接近 1.5× 参数规模的 DeepSeek‑V3.1。 |
| **NegBLEURT Forest: Leveraging Inconsistencies for Detecting Jailbreak Attacks** | 检测 **LLM jailbreak**（规避安全防护）攻击。 | 引入 **NegBLEURT**（基于否定感知的语义评分）+ **Isolation Forest** 进行异常检测；不需要阈值调参或模型微调。 | 在多模型、多数据集上均位居 **前二**，表现对模型/数据变化的 **鲁棒性** 高。 |
| **Privacy Challenges and Solutions in Retrieval‑Augmented Generation‑Enhanced LLMs for Healthcare Chatbots** | 对 **RAG‑LLM** 在医疗聊天机器人中的 **隐私风险** 进行系统综述。 | 搭建 **四层（存储‑传输‑检索‑生成）** 隐私风险框架；评估 23 篇 RAG 应用与 17 篇隐私防护技术；给出 **标准化评估指标** 与 **未来路线图**。 | 指出 **缺乏临床验证、标准化评估、自动化检测工具** 是当前最大短板。 |

**共性**：这些工作共同推动 **LLM 从生成工具向安全防护/修复工具的演进**，呈现 **基准化 → 多模态优化 → 细粒度安全评估** 的发展脉络。值得关注的趋势是 **从单一模型微调向 RL‑based 多目标优化**（如 VULPO）转变，以及 **安全评估指标的标准化**（PATCHEVAL、NegBLEURT）。

---

### 4. 软件供应链与跨行业攻击路径

| 论文 | 研究对象 | 方法创新 | 实际价值 |
|------|----------|----------|----------|
| **Finding Software Supply Chain Attack Paths with Logical Attack Graphs** | 传统 **MulVal** 攻击图工具对 **SSC**（Software Supply Chain）缺乏建模能力。 | 在 MulVal 语法中新增 **SSC 资产、依赖、妥协、额外防御** 断言；实现 **双向** 推理（网络 → 供应链，供应链 → 网络）。 | 能够自动生成 **真实攻击路径**（如 XZ、3CX 事件），为组织提供 **前瞻性风险分析**。 |
| **Data Poisoning Vulnerabilities Across Healthcare AI Architectures: A Security Threat Analysis** | 医疗 AI（CNN、LLM、RL）在 **数据毒化** 场景下的脆弱性。 | 综合 **8 种攻击场景**（架构、基础设施、资源分配、供应链）；量化 **成功率 >60%**，并指出 **检测延迟 6‑12 个月** 的现实风险。 | 提出 **多层防御、强制对抗测试、跨国标准** 等建议；警示 **黑箱模型** 在高风险临床决策中的不适用性。 |

**共性**：两篇论文均从 **供应链视角**（软硬件、数据）审视安全，凸显 **少量恶意样本即可危害全局** 的 **“蝴蝶效应”**，并提供 **系统化建模** 与 **防御路线**。  

---

### 5. 硬件/网络层实时安全

| 论文 | 目标 | 创新点 | 关键指标 |
|------|------|------|------|
| **SALT‑V: Lightweight Authentication for 5G V2X Broadcasting** | 兼顾 **即时认证** 与 **计算效率** 的车联网安全。 | **Hybrid**：10% BOOT 帧用 **ECDSA** 建立信任锚，90% DATA 帧用 **GMAC**；引入 **Ephemeral Session Tag (EST) Whitelist** 与 **Bloom‑filter** 撤销。 | **0.035 ms** 计算时间（57 × ECDSA），**1 ms** 端到端延迟，**41 B** 开销，支撑 **2000 台车辆**。 |
| **Adaptive Intrusion Detection for Evolving RPL IoT Attacks Using Incremental Learning** | 针对 **RPL**（低功耗网络）新旧攻击的 **自适应检测**。 | 评估 **5 种模型族**（集成、深度）在 **增量学习** 场景下的 **忘记抑制** 与 **训练时间** 优化。 | 增量学习 **恢复新攻击检测**，且 **训练时间** 远低于全量重训；兼顾 **旧攻击** 不被遗忘。 |
| **SoK: Security Evaluation of Wi‑Fi CSI Biometrics: Attacks, Metrics, and Open Challenges** | 对 **CSI 生物识别** 的安全性进行系统化审视。 | 建立 **统一评估框架**（EER、FCS、Gini）并实证 **重放、几何模仿、环境扰动** 攻击；指出当前研究 **缺乏威胁模型** 与 **风险分布报告**。 | 为后续 **安全基准** 提供 **量化指标** 与 **实验复现** 方向。 |
| **Automated Side‑Channel Analysis of Cryptographic Protocol Implementations** | 将 **二进制侧信道** 与 **形式化协议验证** 结合。 | ① 提取二进制 → IR → 注入 **泄漏契约**；② 将 **观察轨迹** 转为 **Sapic**，交给 **Tamarin/ProVerif/DeepSec** 分析；③ 实例化 **WhatsApp Desktop** 与 **e‑passport BAC**。 | 发现 **指令缓存侧信道
