# 2025-09-10 · cs.CR · Part 1/1

> 论文数：24 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑09‑10 cs.CR（密码学与安全）当日研究动态报告  

**信息来源**：本报告基于 arXiv 于 2025‑09‑10 发布的 24 篇论文摘要，全部内容均严格引用原文信息，未进行任何超出摘要的推断或补充。  

---

## 一、热点方向概览  

| 方向 | 代表性议题 | 关键技术/模型 | 主要应用场景 |
|------|-----------|--------------|--------------|
| **供应链安全与可重建性** | 二进制与源码对齐、透明 CI/CD | Macaron 扩展、自动化重建 Maven 产物、GitHub Actions 解析 | 软件供应链可信度、开源生态安全 |
| **加密通信与 DNS 安全** | 零信任流量、元数据隐藏、链路信任破碎 | EFPIX、TLS + IP‑based 证书、SilentLedger、Renewable Anonymous Certificate | 隐私关键的消息传递、互联网根域名解析、区块链审计 |
| **区块链在 IoT / 医疗领域的落地** | 去中心化数据完整性、细粒度访问控制 | 私有链 + Proxy Re‑Encryption、Ethereum/Hyperledger‑Fabric/Corda 对比、Membrane 的 SQL‑aware 加密 | 医疗物联网数据共享、工业/医疗设备的可信记账 |
| **网络钓鱼与欺诈检测** | 大规模资源收集、可视化完整性、检测技术全景 | Phish‑Blitz 数据抓取工具、Phishing 检测综述、零日摄像头识别 | 反钓鱼模型训练、实时威胁情报 |
| **联邦学习的鲁棒与轻量化** | 对抗拜占庭攻击、非 IID 场景、低开销安全聚合 | DSFL 双服务器聚合、组‑基过滤、奖励‑惩罚机制 | 边缘设备协同学习、隐私保护模型训练 |
| **大模型安全与隐私** | 自动化诱骗、计划‑执行框架、差分隐私微调 | LLM‑驱动 scambait、Plan‑then‑Execute (P‑t‑E)、DPFinLLM、AVEC | 金融/诈骗情报、可审计的 LLM 系统、边缘隐私 |
| **差分隐私审计与验证** | 单次运行审计、Gaussian 分布验证、Metric DP 优化 | Tight Privacy Audit、DipApprox、PAnDA‑anchor‑based LP | 隐私机制可信度评估、位置数据保护 |
| **形式化安全分析与安全语言** | 非交互审计、堆栈密钥分离、非干涉分析 | SilentLedger、SecSep + Octal TAL、Wanilla (WebAssembly) | 密码软件防投机攻击、Wasm 代码安全、区块链审计 |
| **网络/系统安全自动化** | 5G 核心服务模糊、合规自动化、持续风险管理 | FivGeeFuzz、Grammar‑based API fuzzing、FedRAMP 20x KSIs | 运营商网络防护、云原生合规、持续授权 |

> **总体趋势**：  
> 1. **安全与隐私向 AI/ML 深度融合**——从供应链自动化到 LLM 隐私微调，密码学方法被系统性地嵌入 AI 流水线。  
> 2. **去中心化信任机制的细化**——区块链、TLS + IP 证书、零信任协议等方案在传统网络层（DNS、5G）与行业垂直（医疗 IoT、金融）中同步推进。  
> 3. **自动化与“一次运行”审计**——对构建、审计、合规的全链路自动化正从手工迁移到机器可读的持续证据/根因分析。  
> 4. **轻量化、边缘化安全**——面向 IoT、边缘 LLM 与联邦学习的方案强调计算/通信开销极限，确保在资源受限的设备上仍能提供强安全保障。  

---

## 二、代表性工作详细解读  

### 1. 供应链安全与可重建性  
- **论文 2 – “Unlocking Reproducibility: Automating re‑Build Process for Open‑Source Software”**  
  - **核心贡献**：在 Macaron 框架上实现了 *自动化* 从源码重建 Maven 二进制包的完整流水线。  
  - **技术亮点**：① 通过 GitHub Actions 工作流抽取构建规范，提升源码检测性能；② 系统性根因分析 1200+ 常用 Java 产物的构建失败，提出可扩展的依赖全链路重建方案。  
  - **应用场景**：提升开源软件供应链透明度，帮助安全审计团队验证二进制与源码的一致性，降低对不透明 CI/CD 环境的信任风险。  

### 2. 加密通信与 DNS 安全  
- **论文 3 – “EFPIX: A zero‑trust encrypted flood protocol”**  
  - **核心贡献**：提出基于 flood‑relay 的 EFPIX 协议，实现端到端加密、不可追踪的通信以及元数据匿名（发送者/接收者不可见），并具备自带的垃圾信息抵抗机制。  
  - **适用场景**：隐私关键的通信（如军用、空间任务）以及中心服务器不可用的灾难恢复。  

- **论文 4 – “Overcoming DNSSEC Islands of Security: A TLS and IP‑Based Certificate Solution”**  
  - **核心贡献**：针对 DNSSEC 链条中出现的 “安全岛” 问题，提出一种 **去中心化** 的 TLS + IP 证书方案，使层级之间可实现端到端身份验证，无需全局统一部署 DNSSEC。  
  - **创新点**：降低对注册局的依赖，提升 DNS 安全的部署灵活性。  

- **论文 15 – “SilentLedger: Privacy‑Preserving Auditing for Blockchains with Complete Non‑Interactivity”**  
  - **核心贡献**：设计了 **可续发的匿名证书** 与 **可追踪交易** 机制，使审计者仅凭链上数据即可实现身份与金额的恢复，且整个过程 **无需交互**。  
  - **安全属性**：形式化证明了身份匿名性、机密性、可验证性与审计完整性。  

### 3. 区块链在 IoT / 医疗场景的适配  
- **论文 6 – “MIoT‑Driven Comparison of Open Blockchain Platforms”**  
  - **核心贡献**：对 **Ethereum、Hyperledger Fabric、Corda** 三大开源链在 **Medical IoT** 环境下的安全、能耗与计算开销进行系统对比，指出在资源受限的 MIoT 场景中寻找合适平台的挑战。  

- **论文 7 – “Leveraging Blockchain and Proxy Re‑Encryption to secure Medical IoT Records”**  
  - **核心贡献**：将 **私有区块链** 与 **Proxy Re‑Encryption (PRE)** 结合，实现 **可追踪、细粒度、可再加密** 的医疗物联网数据共享。  
  - **技术链路**：区块链负责防篡改、审计日志；PRE 负责在不泄露明文的情况下授权新接收者。  

- **论文 17 – “Membrane: A Cryptographic Access Control System for Data Lakes”**  
  - **核心贡献**：提出 **SQL‑aware 加密** 方案，对数据湖的 **数据依赖视图** 进行基于块密码的加密，同时在查询时仅一次性解密视图，实现 **低 amortized 开销**（首次查询延迟 ~20×，后续查询接近原始性能）。  

### 4. 网络钓鱼与恶意网页检测  
- **论文 5 – “Phish‑Blitz”**  
  - **核心贡献**：提供能够 **实时抓取网页截图** 并保持资源路径完整性的爬取工具，构建了 8,809 条合法 + 5,000 条钓鱼网页的完整数据集（包括所有资源文件），供后续机器学习模型训练使用。  

- **论文 8 – “Phishing Webpage Detection: Unveiling the Threat Landscape and Investigating Detection Techniques”**  
  - **核心贡献**：系统性分类 **URL‑based、内容‑based、视觉‑based** 三大检测方法，指出当前研究的空白（如对抗性样本、跨语言钓鱼）并提出潜在解决思路。  

### 5. 联邦学习的鲁棒性与轻量化  
- **论文 9 – “DSFL: A Dual‑Server Byzantine‑Resilient Federated Learning Framework via Group‑Based Secure Aggregation”**  
  - **核心创新**：  
    1. **双服务器安全聚合**：无需加密或密钥交换即可保护客户端更新。  
    2. **组‑基信用过滤**：通过偏差分数对客户端进行信用评估，剔除拜占庭参与者。  
    3. **动态奖励‑惩罚机制**：实现公平激励，防止恶意协同。  
  - **实验结果**：在 CIFAR‑10/100 上，即使 30% 客户端为拜占庭，也能保持 97.15% 与 68.60% 的准确率，且每轮仅 55.9 ms、1088 KB 通信。  

### 6. 零日 IoT 摄像头检测  
- **论文 10 – “Flow‑Based Detection and Identification of Zero‑Day IoT Cameras”**  
  - **核心贡献**：构建 **zCamInspector**，利用 62 维流量特征并结合 **XGBoost、OCSVM、DeepSVDD** 等模型，实现对已知摄像头的 >99% 识别率以及对未知（零日）摄像头的最高 96.55% 检测准确率。  
  - **意义**：提供了在网络层面快速定位新增 IoT 摄像头的手段，适用于企业或家庭网关的自动化安全防护。  

### 7. LLM 安全、隐私与可审计部署  

| 论文 | 主要贡献 | 关键技术 | 适用场景 |
|------|----------|----------|----------|
| **11 – “Send to which account? Evaluation of an LLM‑based Scambaiting System”** | 首次大规模实地评估 LLM 驱动的 **对话蜜罐**：5 个月、2600 次交互、18 700 条消息。<br>信息披露率 32%，人工接受率 70%。 | GPT‑类模型生成欺诈者对话，自动化诱骗并提取金融信息。 | 诈骗情报收集、主动破坏欺诈基础设施。 |
| **12 – “Architecting Resilient LLM Agents: A Guide to Secure Plan‑then‑Execute Implementations”** | 系统性阐述 **Plan‑then‑Execute (P‑t‑E)** 架构，比较 LangChain(LangGraph)、CrewAI、AutoGen 三大框架，实现 **控制流完整性** 与 **间接 Prompt Injection** 防御。 | 状态图规划、工具最小权限、沙箱执行、HITL 验证 | 生产级 LLM 代理的安全设计与实现。 |
| **21 – “When FinTech Meets Privacy: Securing Financial LLMs with Differential Private Fine‑Tuning”** | 提出 **DPFinLLM**：在保持金融任务性能的同时，使用差分隐私微调实现 **本地化**、**轻量化** 的金融 LLM。 | 轻量化模型结构 + DP 机制（RDP 计量） | 金融分析、情感识别、合规 AI 部署。 |
| **22 – “AVEC: Bootstrapping Privacy for Local LLMs”** | 设计 **AVEC** 框架，对本地 LLM 查询进行 **自适应隐私预算分配** 与 **可验证转换**，提供 RDP‑odometer 计量模型与理论上限。 | 预算适配算法、可验证的本地转换、RDP odometer | 边缘 LLM 隐私保护的概念验证与理论基石。 |

### 8. 差分隐私审计与验证工具  

- **论文 13 – “Tight Privacy Audit in One Run”**  
  - **贡献**：在单次运行框架下提供 **紧致（tight）** 的隐私审计方法，能够对 **(ε,δ)-DP** 算法给出理论下界，克服以往在某些参数设置下失效的局限。  

- **论文 14 – “PAnDA: Rethinking Metric Differential Privacy Optimization at Scale with Anchor‑Based Approximation”**  
  - **创新**：通过 **锚点 (anchor) 选择** 将原本 O(N²) 的线性规划规模压缩至 O(N·k)（k 为每用户选取的锚点数），实现对 **geo‑location** 数据的可扩展 **metric DP** 优化，支持 5 000 条记录的秘密域。  

- **论文 19 – “Approximate Algorithms for Verifying Differential Privacy with Gaussian Distributions”**  
  - **核心**：提出 **DipApprox**，利用高精度积分（FLINT 库）与尾部概率界，对含 **Gaussian/Laplace** 噪声的循环自由程序近似计算隐私参数，证明 **(ε,δ)-DP** 验证在几乎所有 δ 上是可判定的。  

### 9. 形式化安全分析与低层语言硬化  

- **论文 16 – “Securing Cryptographic Software via Typed Assembly Language (Extended Version)”**  
  - **贡献**：研发 **SecSep** 与新型 **Octal** Typed Assembly Language，能够在 **汇编层面** 将秘密数据与公共数据在栈上分离，从而在 **Spectre‑类投机执行** 场景下保持常数时间安全，平均性能开销仅 1.2%。  

- **论文 18 – “Wanilla: Sound Noninterference Analysis for WebAssembly”**  
  - **创新**：将 **reachability 分析** 提升为 **非干涉 (non‑interference)** 静态分析，通过值敏感关系推理与污点跟踪实现 **第一个全自动、声学（sound）且完全静态的 Wasm 非干涉工具**，可验证内存完整性与信息流安全。  

### 10. 5G 核心网络安全自动化  

- **论文 20 – “Cross‑Service Token: Finding Attacks in 5G Core Networks”**  
  - **核心贡献**：基于 3GPP API 规范自动生成 **Grammar‑based Fuzzer (FivGeeFuzz)**，在开源 5G 核心 **free5GC** 中发现 **8** 处未公开的漏洞，包括严重的 **Cross‑Service Token Attack**，已促使 7 处补丁上线。  

### 11. 合规与风险管理自动化  

- **论文 24 – “Automating the RMF: Lessons from the FedRAMP 20x Pilot”**  
  - **要点**：阐述 **FedRAMP 20x** 试点如何将 **NIST 800‑53 控件
