# 2019-07-30 · cs.CR · Part 1/1

> 论文数：6 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2019‑07‑30 cs.CR（密码学与安全）每日研究动态报告**  
（共 6 篇论文，覆盖后量子密码、TLS 1.3 部署、IoT BLE 安全、网页隐私、区块链软件供应链以及可信执行环境（TEE）特权分离等前沿方向）

---

## 一、当日热点方向概览  

| 方向 | 代表性论文 | 关键技术关键词 |
|------|-----------|----------------|
| **后量子密码** | *Code based Cryptography: Classic McEliece* | Classic McEliece、KEM、信息集解码（ISD） |
| **TLS 1.3 大规模部署** | *The Era of TLS 1.3: Measuring Deployment and Use with Active and Passive Methods* | TLS 1.3、主动扫描、被动监测、CDN、Android Measurement App |
| **IoT BLE 安全** | *A Robust Algorithm for Sniffing BLE Long‑Lived Connections in Real‑time* | BLE、Ubertooth One、实时嗅探算法、长时连接 |
| **网页跟踪与隐私** | *Clash of the Trackers: Measuring the Evolution of the Online Tracking Ecosystem* | GDPR、第三方追踪器、双向图（publisher‑tracker / tracker‑tracker）、cookie‑synchronization |
| **区块链在软件供应链的应用** | *Capivara: A decentralized package version control using Blockchain* | 区块链、去中心化、proof‑of‑download、软件包版本控制 |
| **TEE 中的特权分离** | *EnclaveDom: Privilege Separation for Large‑TCB Applications in Trusted Execution Environments* | Intel SGX、Memory Protection Keys（MPK）、Graphene‑SGX、内存标签、函数粒度访问控制 |

> **科普提示**：  
> - **后量子密码**是指在量子计算机出现后仍然安全的密码体系，代码基（code‑based）方案是最成熟的候选之一。  
> - **TLS 1.3**是网页安全的最新协议，简化握手、提升性能并使用更强的加密原语。  
> - **BLE**（Bluetooth Low Energy）是物联网设备常用的无线标准，安全漏洞往往源自无线嗅探。  
> - **GDPR**（欧盟通用数据保护条例）自 2018 年实施后，迫使网站调整追踪行为。  
> - **区块链**的分布式账本特性被尝试用于管理开源软件包的元数据和下载证明。  
> - **TEE（Trusted Execution Environment）**如 Intel SGX 可以在硬件层面隔离敏感代码，但“大 TCB”应用仍面临内部数据泄露风险。

---

## 二、代表性工作详解  

### 1. 代码基后量子密码 —— Classic McEliece KEM  
**论文**：*Code based Cryptography: Classic McEliece*  

**核心贡献**  
- 系统性回顾了 **McEliece**（1978）与 **Niederreiter**（1986）两大代码基公钥体系的数学基础与实现细节。  
- 解析了密码学安全所依赖的 **hard problems**（如一般线性码的解码难题），并列举了常见的 **Information‑Set Decoding (ISD)** 攻击手段。  
- 在附录中提供了针对 **小参数集** 的 ISD 攻击实现代码，展示了实际攻击的可行性与成本。  
- 在此基础上，正式介绍了 **Classic McEliece** 作为 **KEM（Key Encapsulation Mechanism）** 的设计思路，旨在利用代数编码理论为两个用户建立对称密钥。  

**技术特点**  
- 采用 **Goppa 码** 或其他高纠错能力的线性码，实现公钥加密与解密的“码字+错误向量”模型。  
- KEM 结构把公钥用于封装随机密钥，私钥用于解封，兼容 **Hybrid Encryption**（对称+非对称）方案。  

**实验/实现**  
- 实现了针对特定参数的 **ISD 攻击**，验证了在 **参数不足** 时的实际可破解性。  
- 代码随文档附上，便于研究社区复现与进一步参数安全评估。  

**应用前景**  
- 作为 NIST **后量子密码标准化** 竞赛的候选者之一，Classic McEliece 为未来 **量子抗性** 的安全通信奠定了实用基础。

---

### 2. TLS 1.3 部署与使用的全景测量  
**论文**：*The Era of TLS 1.3: Measuring Deployment and Use with Active and Passive Methods*  

**核心贡献**  
- 首次在 **TLS 1.3** 标准化后，对其全球部署情况进行 **大规模量化**。  
- 采用 **主动扫描**（对 275 M 域名及约 90 M 国家/地区顶级域进行握手尝试）和 **被动监测**（在全球两处观测点捕获真实用户流量）相结合的混合方法。  
- 深入分析 **CDN 与托管服务商** 对协议快速普及的关键推动作用。  
- 利用 Android 平台的 **广泛部署测量应用**，评估 **移动网络** 与 **移动浏览器** 中 TLS 1.3 的使用率及新特性的实际开启情况。  

**技术特点**  
- 主动扫描通过 **TLS 1.3 握手** 的 **0‑RTT**、**加密套件协商**、**密钥更新** 等特性辨识协议版本。  
- 被动监测记录实际 **加密流量**，能统计用户真实受益程度（如延迟下降、加密套件强度提升）。  

**实验结果**  
- 发现 **TLS 1.3** 在早期阶段就获得 **“史上最高的支持率”**，远超历史上任何 TLS 版本的首次部署。  
- 支撑度高度集中在 **少数全球大型运营商/平台**（如大型云服务商），这些玩家的技术与商业推动是协议快速渗透的关键。  

**意义**  
- 为业界评估 **新协议的生态接受度**、制定 **后向兼容策略** 提供了实证数据。  
- 强调了 **平台垄断** 对安全协议普及的“双刃剑”效应：既加速部署，又可能带来 **单点依赖** 的风险。

---

### 3. 实时嗅探 BLE 长连接的鲁棒算法  
**论文**：*A Robust Algorithm for Sniffing BLE Long‑Lived Connections in Real‑time*  

**核心贡献**  
- 针对 **BLE**（Bluetooth Low Energy）长期保持的连接状态，提出一套 **低成本单无线电**（Ubertooth One）实时嗅探方案。  
- 设计了 **一系列实时算法**，能够在 **已连接（connected）** 階段捕获关键参数（如 **连接间隔、事件计数、加密会话密钥的推断信息**），从而实现对 **长时连接** 的完整抓取。  

**技术特点**  
- 与传统嗅探器只在 **连接初始化阶段** 捕获信息不同，本文算法持续追踪 **连接间隔的微小漂移** 与 **频道跳频**，实现 **>80 %** 的嗅探成功率。  
- 使用 **Ubertooth One** 开源平台，实现 **硬件成本低、部署灵活**。  

**实验评估**  
- 对比 **已有最先进方案**，在 **嗅探开销**（CPU、内存占用）与 **准确率** 两项指标上均表现更佳，特别是在 **BLE 动态环境**（频繁频道切换、功耗调节）下仍保持 **稳定性**。  

**应用场景**  
- 为 **IoT 安全审计**、**蓝牙设备渗透测试** 以及 **加密破解前置信息收集** 提供可落地的工具。  

---

### 4. 在线追踪生态系统的演化测量  
**论文**：*Clash of the Trackers: Measuring the Evolution of the Online Tracking Ecosystem*  

**核心贡献**  
- 在 **GDPR** 实施近两年的时间窗口内，系统化追踪 **第三方追踪器**（trackers）在 **顶级网站** 中的演变。  
- 通过 **六个时间截点**（每隔数月一次）收集数据，构建三类分析视角：  

  1. **网络流量视角**：量化每个发布者（publisher）因嵌入追踪器而产生的 **进/出流量**。  
  2. **Publisher‑Tracker 双向图**：连接 **出版商 ↔ 第三方追踪器**，衡量追踪器在出版商中的 **嵌入度** 与 **受欢迎度**。  
  3. **Tracker‑Tracker 图**：捕捉追踪器之间的 **共现关系**，进而推断 **Cookie 同步**（cookie‑synchronization） 网络。  

**关键发现**  
- **追踪器数量**、**流量占比** 与 **嵌入度** 随时间出现 **显著波动**，部分大型追踪器在 GDPR 后 **迁移或整合**。  
- **Alexa 排名** 高的出版商仍倾向使用 **更集中、流量更大的追踪器**，而中小型站点的追踪器多样性略有提升。  
- **Tracker‑Tracker 关联度** 较高的子图往往对应 **跨域 Cookie 同步** 场景，暗示数据共享网络仍在持续运作。  

**意义**  
- 为监管机构、隐私保护组织提供 **量化的“隐私健康指数”**，帮助判断 GDPR 实施效果。  
- 为广告技术公司提供 **竞争格局与合作关系** 的可视化参考。

---

### 5. 基于区块链的去中心化软件包版本控制——Capivara  
**论文**：*Capivara: A decentralized package version control using Blockchain*  

**核心贡献**  
- 将 **区块链** 的 **去中心化共识** 与 **不可篡改账本** 引入 **开源软件包管理** 场景，提出 **Capivara** 系统架构。  
- 引入 **Proof‑of‑Download** 机制，确保每一次软件包的 **下载与分发** 都能被链上记录并可被验证，从而 **防止包篡改、回滚攻击**。  

**技术要点**  
- 使用 **公共区块链**（文中未指明具体链）保存 **包元数据、版本号、哈希值** 以及 **下载证明**。  
- 每个 **节点（用户）** 通过 **共识协议** 对新包或更新做出 **投票**，实现 **无中心化的信任模型**。  

**潜在应用**  
- **软件供应链安全**：抵御 “供应链攻击” 中常见的篡改或恶意替换库文件。  
- **分布式镜像网络**：通过链上记录激励节点提供下载带宽，提升 **可用性** 与 **抗审查性**。  

---

### 6. 大 TCB 应用的特权分离——EnclaveDom  
**论文**：*EnclaveDom: Privilege Separation for Large‑TCB Applications in Trusted Execution Environments*  

**核心贡献**  
- 针对 **Intel SGX** 中 **大 TCB（Trusted Computing Base）** 应用的安全隐患，提出 **EnclaveDom**——在单一 **enclave** 内实现 **细粒度特权分离**。  
- 通过 **Memory Protection Keys (MPK)** 为 enclave 中的 **内存区域** 打标签（tagging），并在 **函数粒度** 上强制 **访问控制规则**（per‑region access rules）。  

**实现细节**  
- 将 enclave 分割为 **多个“标记区域”（tagged memory regions）**，每个区域关联 **MPK**，从而在执行不同函数时自动切换 **访问权限**。  
- 与 **Graphene‑SGX**（一种在 SGX 中运行的 library OS）深度集成，使得 **libOS 管理数据结构**（如文件描述符表）仅在对应系统调用期间对应用代码开放。  

**评估**  
- **安全性**：防止 **应用层代码** 对 **libOS 内部结构** 的非法写入或读取，降低因第三方库漏洞导致的 **enclave 内部数据泄露**。  
- **性能**：在保留 Graphene‑SGX 原有功能的前提下，评估显示 **额外开销** 在可接受范围内（报告未给出具体数值，强调“原型帮助保护”）。  

**意义**  
- 为 **迁移传统大规模软件** 到 SGX 而不进行大幅代码重构提供 **软硬件协同的安全补丁**。  
- 为未来 **多租户 SGX** 环境提供 **内部特权隔离** 的可行路径。

---

## 三、创新方法一览（新颖技术点）  

| 方向 | 创新点 | 简要说明 |
|------|--------|----------|
| **后量子密码** | **Classic McEliece KEM** | 将传统 **McEliece/Niederreiter** 结构包装成 **KEM**，兼容现代混合加密框架。 |
| **TLS 1.3** | **双向测量框架**（主动+被动
