# 2026-05-04 · cs.CR · Part 1/1

> 论文数：37 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑05‑04 cs.CR 每日研究动态报告**  
（共 37 篇论文，约 13 万字）

---

## Ⅰ 热点方向概览  

| 大类 | 代表性主题 | 关键技术/模型 | 典型实验平台/数据集 |
|------|-----------|--------------|--------------------|
| **二进制安全 / 静态修补** | 源码层次的二进制补丁、反编译修正 | *binary‑aware recompilation*、Decompiler‑error repair | Hex‑Rays、14 真实 CVE、用户实验 |
| **LLM 安全（攻击‑防御）** | Relay‑tampering、隐私泄漏、越狱、持久化蠕虫、长时序威胁 | RTA、RootGuard、JBShield、RTW‑A、MAGE、SSC​GV、SRPO | AgentDojo、ASB、Llama‑3‑8B、Claude、OpenClaw、多轮交互实验 |
| **隐私保护（差分隐私、LDP、联邦学习）** | 本地差分隐私最优 Trade‑off、隐私‑效用分析、差分隐私运行时监控 | Blackwell‑order polytope、Tree‑based noise injection、Gaussian Privacy Protector (GPP) | 多种统计决策任务、MNIST / CelebA / HAPT‑Recognition、公共交通监控 |
| **后量子密码学 (PQC) 迁移与硬件安全** | 实时支付系统中的 PQC、掩码 NTT 硬件泄漏、标准模数约减 | ML‑DSA、Falcon、SLH‑DSA、SPHINCS+、PF‑PINI、QANARY、Lean‑4 形式化验证 | 澳大利亚 New Payments Platform、7‑stage NTT 流水线、Lean‑4 机器检查 |
| **物联网 (IoT) 与工业 OT 安全** | BLE 身份验证、无线流量隐私、网络望远镜流量统计、硬件 Trojan、自动化 OT 漏洞管理 | nRF5340、RSSI、Retro‑reflector、Zephyr RTOS、APIOT 框架 | 实验室 BLE 节点、3‑周相邻房间捕获、网络望远镜 ORION、真实工业控制系统 |
| **智能合约/DeFi 安全** | 自动化漏洞检测与 PoC 生成、知识图谱驱动的 Exploit 合成 | Hierarchical Knowledge Graph (HKG)、SMT 求解、资产级仿真 | 88 真实 DeFi 攻击、72 项审计项目、2 573 合约 |
| **安全机器学习 / 对抗检测** | 生成式模糊测试、机器生成文本检测、鲁棒水印、轻量 IDS | FunFuzz、REACT、VertMark、LiteShield、PIIGuard、PHANTOM | GCC/Clang 编译器、4 数据集、UNSW‑NB15、网页 PII、蜜罐 token |
| **系统可观测性 / 可信计算** | Post‑quantum TLS 可观测框架、Confidential Computing 综述、区块链保险、风险‑成本自适应身份验证 | Multi‑surface evidence, TEE (SGX/TDX/SEV‑SNP/TrustZone/CCA/H100), RCM | 29‑场景 TLS 测试、Hyperledger Fabric、NHANES 医疗模板 |
| **社会‑技术研究** | Web 追踪检测演进、Zero‑day 攻击行为考察、网络望远镜威胁画像、大型社区 CTI 数据集 | SOK、漏洞类型 taxonomy、HackerSignal、网络望远镜分析 | 832 篇文献、10 天 22 M 包、7.45 M 文档 |

> **整体趋势**：  
> 1. **LLM‑驱动安全** 正在从“攻击模型”迅速扩展到“系统防御”——从单轮 Prompt‑Injection 到跨轮持久化蠕虫、从对抗检测到影子记忆（MAGE）与根式隐私（RootGuard）。  
> 2. **后量子密码学** 从**理论安全证明**向**真实系统迁移**迈进，蒙特卡罗仿真、硬件泄漏分析以及 Lean‑4 形式化共同构成完整的端到端评估链。  
> 3. **隐私保护** 正在形成统一的 **功能‑几何框架**（LDP）与 **差分隐私运行时监控**（DP‑Runtime），两者均强调 **可计算性** 与 **可解释的隐私预算**。  
> 4. **工业/物联网** 场景正被 **LLM Agent** 与 **自动化红队** 技术重新定义，APIOT 显示出 LLM 可在裸金属协议层完成完整的“发现‑利用‑补丁‑验证”循环。  
> 5. **数据与可观测** 方向出现 **跨域数据集**（HackerSignal）和 **多面证据框架**（TLS‑Observability），为安全测量提供可复制、可审计的标准化路径。

---

## Ⅱ 代表性工作深度解读  

### 1. **二进制补丁——SCRIBE**  
- **核心贡献**：在无源码、无原始工具链的情形下，实现 **源代码层面的二进制修补**。  
- **技术亮点**：  
  - **binary‑aware recompilation**：在反编译后通过直接读取原始二进制的符号表、控制流图（CFG）和寄存器使用信息，自动纠正 **语义错误**（如错误的函数调用约束、误判的结构体布局）。  
  - **Patch‑generation pipeline**：从源码层面提交补丁后，系统在 **函数级别** 自动生成对应的 **汇编修正块** 并完成 **链接重定位**。  
- **实验与验证**：  
  - 81 % 的 Hex‑Rays 失真函数被成功修复；在 14 个公开 CVE 中，13 个实现了 **全自动** 补丁，无需手工编辑。  
  - **用户实验**（18 人）显示使用 SCRIBE 时补丁成功率 100 % vs. 3.7 %（无帮助）。  
  - **LLM 辅助**：三种大型语言模型在 SCRIBE 环境下生成源码补丁，成功率同样 100 %。  
- **影响**：为 **供应链安全**、**遗留系统维护** 提供了可落地的工具链，降低对专业逆向工程师的依赖。

### 2. **LLM Agent 安全系列**  

| 论文 | 攻击/防御 | 关键思路 | 实验平台 |
|------|----------|----------|----------|
| **When Alignment Isn't Enough** (2) | **Relay‑Tampering Attack (RTA)** | 恶意中继在 LLM 生成后篡改响应；利用 **多轮策略重写**、**最小安全关键编辑** 与 **隐蔽恢复**（重新提交到上游 LLM） | AgentDojo、ASB、6 大模型 |
| **On the Privacy of LLMs** (3) | **隐私攻击全景**（MIA、AIA、DEA、BA） | 统一威胁模型 + 系统因素消融（模型规模、检索配置等） | 多种公开 LLM、检索增强系统 |
| **Autonomous LLM Agent Worms** (17) | **持久化蠕虫** | **SSC​GV** 追踪文件 I/O→LLM 注入点；**SRPO** 生成抗摘要 Payload；**RTW‑A** 防御：写前读阻断、密封配置、类型提升 | 三种生产 LLM Agent 框架 |
| **JBShield 复盘** (28) | **越狱防御破坏与重建** | 通过 **cosine‑similarity** 强化对拒绝向量的抑制；提出 **Representation Trajectory Verification (RTV)** 采用 **Mahalanobis** 检测多层指纹 | Llama‑3‑8B |
| **Dependency‑Aware Privacy** (34) | **多轮隐私预算泄露** | **RootGuard**：一次根值噪声后，后续所有派生值 **零边际隐私成本**；利用 **后处理定理** 与 **结构化预算分配** | NHANES 8 个医疗模板 |
| **MAGE** (36) | **长时序威胁检测** | **Shadow Memory** 保存安全关键上下文，预先评估即将执行的动作风险；类似 **Shadow‑Stack** 思想 | 多轮 LLM Agent 场景 |
| **Survey of Confidential Computing** (35) | **硬件根植防御** | 分类 6 种 TEE、9 项安全目标、4 类跨‑hop 可信证明需求 | 综合文献综述 |

**共性**：这些工作都把 **LLM Agent** 视作 **状态化系统**，重点在 **跨轮信息流**（输入‑输出‑持久化‑任务调度）上发现新的攻击面；防御侧则倾向于 **全链路完整性**（RTA & time‑based 检测）或 **信息论隐私**（RootGuard、MAGE）。

**差异化亮点**：  
- **RTA** 强调 **外部中继** 的 **后生成篡改**，验证了即便模型完美对齐，网络层仍是薄弱点。  
- **RootGuard** 通过 **根值一次性噪声** 彻底突破 **独立噪声** 的累积泄露问题，提供 **理论上** 的隐私不增长特性。  
- **MAGE** 引入 **影子记忆**，在 **行为层面**（动作执行前）直接评估风险，而非仅在 **模型输出** 层面进行过滤。  
- **SSC​GV/SRPO** 通过 **图分析 + 多跳 Payload 优化** 实现 **跨平台 3‑hop 蠕虫**，展示 LLM‑Agent 的 **自我复制** 能力。

### 3. **后量子密码学迁移实验——澳大利亚实时支付平台** (4)  
- **研究目标**：评估 NIST FIPS 204/205/206（ML‑DSA、SLH‑DSA/SPHINCS+、Falcon）在 **New Payments Platform (NPP)** 的 **实际时延 SLA 2 s** 下的可行性。  
- **方法**：  
  - **Monte‑Carlo** 模拟 1 000 天、80 M 事件，结合 **M/M/c 队列模型**（HSM 服务器）和 **GEV (Generalized Extreme Value) 尾界** 统计。  
  - **Crypto Dilution Index (CDI)**：Δp99 / p99_e2e，用于量化签名算法对整体延迟的“稀释”。  
  - **跨架构实验**：Intel Ice Lake / Cascade Lake、AMD EPYC Milan、ARM Graviton3，用 **liboqs 0.15.0** 实现 PQC。  
- **主要发现**：  
  - **ML‑DSA‑87** 与 **Falcon‑512** 完全满足 SLA，p99 额外开销仅 1.57 ms（<0.08 %）。  
  - **SPHINCS+** 在 HSM 队列 **ρ = 1.8855** 时出现 **DoS 放大**（利用率约 9 428× ECDSA），**0 % SLA**。  
  - **HNDL（Harvest‑Now‑Decrypt‑Later）** 资产风险模型估计 95.6 亿条记录受威胁。  
  - **迁移成本**：2026 年峰值 2.14 亿美元，2028 年降至 1.5 百万美元/年。  
- **意义**：提供 **金融场景** 中 **PQC‑Ready** 的 **实证评估**，为全球实时支付系统的 **后量子升级** 提供决策依据。

### 4. **Unifying LDP Trade‑off via Functional‑Geometric Theory** (5)  
- **创新点**：将 **局部差分隐私 (LDP)** 的 **隐私‑效用曲线 (PUT)** 抽象为 **函数属性**（DPI、准凸性、对称性），并利用 **Blackwell 顺序** 与 **多维多面体** 直接求解最优 LDP 通道。  
- **几何视角**：在 **Blackwell order** 下的 **极大通道** 对应 **多面体顶点**，通过 **顶点枚举** 或 **线性规划** 可求得全局最优。  
- **对称情形**：若风险函数在 **可传递群 (transitive group)** 上保持不变，可得到 **闭式解析** 的 PUT 表达式，免去数值优化。  
- **适用范围**：不仅覆盖 **风险最小化**，还适用于 **互信息、f‑散度、Fisher 信息** 等信息论度量的最大化。  
- **实验**：在 **已知 LDP 结果**（如 Randomized Response、Unary Encoding）上复现或强化已有结论；在 **新任务**（如协同过滤）上给出首个解析最优 PUT。  

### 5. **APIOT – 自动化工业 OT 漏洞管理** (6)  
- **系统结构**：  
  - **LLM‑Agent**（5 大前沿模型）直接 **解析 Modbus/TCP 与 CoAP 报文**，无需文件系统或 shell。  
  - **Action‑Space** 重新定义为 **协议字段编辑、状态机迁移**。  
  - **Runtime Overseer**（治理层）监控 LLM 行为，防止 **循环重复、探测死锁**。  
- **实验**：在 Zephyr RTOS 上的 5 种 IIoT 拓扑、2 种网络阻塞水平、290 次完整循环（发现‑利用‑补丁‑验证）中取得 **90 %** 成功率。  
- **启示**：LLM 已可在 **裸金属协议层** 执行全流程渗透测试，**攻击者** 的技术门槛大幅下降，防御者必须假设 **LLM‑augmented 对手**。

### 6. **Differentially Private Runtime Monitoring** (10)  
- **问题**：流式监控中的 **时序运算**（如滑动窗口、累计计数）会让同一输入在多个时间戳上多次泄露。  
- **解决方案**：  
  - **依赖分析**：自动化检测哪些 **Temporal Operator** 会导致 **多次使用**。  
  - **噪声注入点选择**：在 **聚合边界**（如窗口结束）使用 **Tree‑Based** 噪声构造，降低累计方差。  
- **案例**：公共交通使用量监控显示，经过噪声注入后 **误差 <5 %**，同时满足 **ε‑DP**（ε=0.5）要求。  

### 7. **VertMark – 训练‑自由
