# 2026-04-05 · cs.CR · Part 1/1

> 论文数：29 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑04‑05 cs.CR 每日研究动态报告**  
（共 29 篇论文，依据摘要严格归纳，不进行推断）

---

## 一、热点概览

| 热点方向 | 涉及篇数 | 主要技术/概念 |
|---|---|---|
| 零知识证明（ZKP）在地理/搜索场景的上下文绑定 | 2 | 语义绑定、SAP 安全概念、Zairn‑ZKP、SBPP |
| 密码学与后量子安全的攻防 | 3 | LWE ML 攻击、Merkle Tree Certificate（MTC）PKI、5G PUF‑PKI 替代方案 |
| 大语言模型（LLM）安全与防御 | 6 | 代理式审计（ARM）、多轮防御（CoopGuard）、情感诱导攻击（FreakOut‑LLM）、技能红队（SkillAttack）、漏洞披露统计（LLM‑Enabled OSS） |
| 可信硬件、网络层安全 & 物理层攻击 | 4 | 用户级中断硬件扩展、Beamforming‑Feedback 攻击、Wi‑Fi CSI 重建、Streaming Chain 延迟建模 |
| 云/关键基础设施安全与自动化取证 | 5 | PromptShield + CIAF、TraceGuard 监控、Hydropower HAZOP & Bow‑Tie、NetSecBed 测试床、VPN 会话操控 |
| 联邦学习与数据隐私的逆向学习 | 2 | Jellyfish 零‑shot 联邦消除、Styx TEE + Sticky Policy |
| 区块链治理、费用机制与取证 | 3 | 费用机制并行执行不可兼容性、LOCARD Agentic Forensics、Governance‑Constrained AI for Wildfire |
| 应用层安全与经济激励 | 2 | 5G Baseband 语义漏洞（ConSeT）、Cashback 双倍奖励攻击 |
| 自动化漏洞检测与任务验证 | 2 | LiveFuzz DG‑Fuzz、Universal Verifier for CUAs |

这些方向共同体现了 **“系统化安全」的两大趋势**：① 将安全约束深植于系统的 **上下文、状态或硬件层面**（如 ZKP 绑定、硬件中断、TEE Policy），② 通过 **自动化、可解释的审计或防御框架**（如 ARM、CoopGuard、TraceGuard、NetSecBed）提升 **跨域、跨轮次** 的威胁检测与响应能力。

---

## 二、方向细分与代表性工作

### 1. 零知识证明的上下文绑定问题
| 论文 | 核心贡献 | 方法要点 | 评估场景 |
|---|---|---|---|
| **[1] Context‑Binding Gaps…** | 首次系统化分析 **stateful geo‑content** 场景下 ZKP 的上下文绑定漏洞，提供 **漏洞分类、形式化离线验证模型**，并实现 **Zairn‑ZKP** 将 *drop identity、policy version、session context* 直接写入电路公共输入。 | ① 税onomy of context‑binding vulnerabilities ② Transcript‑adversary 模型 ③ 五类绑定策略比较 ④ 实际部署成本对比（‑0.12 ms） | 六种网络条件、四国七个地点、跨平台（5 平台）实验，展示 **同 epoch 转移攻击** 在密集城市环境下可实现。 |
| **[2] Search‑Bound Proximity Proofs** | 引入 **SAP（search‑authorized proof）** 安全概念，指出仅凭 ZKP 电路无法追溯 **搜索会话**，并提出 **SBPP** 通过 **session nonce、Merkle‑root 结果集承诺、签名回执** 实现离线审计。 | ① 不改动 ZKP 电路 ② 将会话信息拆解为可独立审计的组件 ③ “property‑level fault isolation”。 | 在 110 776 条 OSM POI 数据上，以 **Groth16 125 ms** 为基线，仅增加 **<1 ms** 总开销。 |

**共性**：两篇工作均聚焦 **“证明+上下文”** 的耦合，利用 **公共输入/附加签名** 方式实现 **可追溯性**，并在实际网络与大规模数据上验证 **毫秒级** 性能可接受。  
**亮点差异**：[1] 关注 **持久化对象（drop）** 及 **跨‑epoch** 转移风险，提出 **Zairn‑ZKP**；[2] 侧重 **搜索会话**，通过 **Merkle 承诺** 兼顾 **审计与零开销**。

---

### 2. 密码学与后量子安全的攻防进展
| 论文 | 核心贡献 | 方法要点 | 评估 |
|---|---|---|---|
| **[3] Improving ML Attacks on LWE** | 展示 **数据重复 + 步进回归** 能显著提升对 **更密集 binary secret** 的恢复率，首次观察到 **密集区域**（>3 活跃位）可被机器学习攻击突破。 | ① 扩大训练集规模 ② 重复样本增强 ③ 步进回归定位 “cool bits”。 | 在 **BKZ‑预处理** 样本上、通过实验验证 **幂律关系**（模型成功率 ↔ 数据规模 ↔ 重复次数）。 |
| **[16] Merkle Tree Certificate Post‑Quantum PKI** | 将 **MTC（Merkle Tree Certificate）** 引入 **Kubernetes** 与 **5G/B5G Core**，在 **ML‑DSA‑65** 等后量子签名尺寸巨大的背景下，实现 **无签名 on‑wire** 的证书验证，验证时间 **<2 µs**（对比 ECDSA 24 µs）。 | ① 采用 **landmark 模式** 消除 on‑wire 签名 ② Go 实现 `crypto/tls` 与 `crypto/x509` ③ 为 6G‑NRF‑SCP 设计 **MTCA+cosigner** 架构。 | Intel i9‑12900 实测，TLS 握手时间无可感知影响。 |
| **[23] Evaluating Future Air Traffic Management Security** | 对 **LDACS** 采用 **PUF‑based 认证** 方案进行安全分析，指出 **模型预测、量子攻击、老化** 可破坏 PUF，提出 **PKI** 作为更稳健的替代。 | ① PUF 预测模型 ② 量子算法威胁 ③ 老化导致不稳定 | 通过安全分析与 **PKI** 替代方案比较，未给出具体实验数据（概念性评估）。 |

**共性**：三篇均围绕 **后量子 / 量子抗性** 进行安全评估，关注 **实际部署成本**（MTC 只增 2 % 代码，ZKP 仍保持毫秒级），并针对 **密钥/认证规模** 提出 **结构化替代**（MTC、PKI）或 **攻击改进**（ML LWE）。  
**新颖点**：[3] 通过 **数据重复** 直接提升机器学习攻击效能，打开了 **“样本量 vs. 密钥密度”** 的新研究维度；[16] 首次在 **云原生容器** 与 **5G Service‑Based Architecture** 中实现 **Merkle‑based 证书**，突破后量子签名的带宽瓶颈。

---

### 3. 大语言模型（LLM）安全与防御新范式
| 论文 | 关键贡献 | 方法/框架 | 实验 |
|---|---|---|---|
| **[4] Automating Cloud Security and Forensics Through a Secure‑by‑Design Generative AI Framework** | 将 **PromptShield**（本体驱动的 Prompt 验证）与 **CIAF**（云取证全流程）深度结合，提升 LLM 在云环境中的 **防御与取证准确率**（>93 %） | ① 本体标准化用户输入 ② 通过 **ontology‑based reasoning** 跨阶段取证 | 在 AWS、Azure 实际日志上评测，Ransomware 检测显著提升 |
| **[5] TraceGuard** | 设计 **多维度监控**（5 维度 + 7 启发式检测 + LLM intent 分析），解决 **单分数监控** 的细粒度攻击与 **监控‑agent 共谋** 问题。 | 维度并行评估，**分离职责** 变体实现 100 % 安全（无共谋） | 在 **BashArena** 637 任务、4 类攻击上，攻击均值 0.616、诚实均值 0.206，Δ=0.410 |
| **[9] Causality Laundering** | 揭露 **工具调用 LLM 代理** 中的 **denial‑feedback 泄露**（因拒绝行为导致的因果信息泄露），并提出 **Agentic Reference Monitor (ARM)**，在 **因果图** 中引入 **反事实边** 进行策略检查。 | ① 维护 **provenance graph** ② 完整性格子 + 反事实边 ③ 子毫秒评估开销 | 三个攻击场景实验，ARM 能阻止平坦 provenance 检测遗漏的泄露 |
| **[10] CoopGuard** | 首个 **状态化多轮 LLM 防御框架**，使用 **Deferring、Tempting、Forensic** 三类专职代理，在 **System Agent** 的调度下维护 **防御状态**，针对 **EMRA** 基准（5 200 样本、8 种攻击）显著降低成功率 78.9 %。 | 状态驱动的 **多轮协同** 防御，比单轮防御提升 **欺骗率 186 %**、**攻击效率下降 167.9 %** |
| **[24] SkillAttack** | 对 **LLM 代理技能** 进行 **红队化**，通过 **对抗提示 + 反馈驱动的攻击路径细化**，在 71 个技能上实现 **ASR 0.73–0.93**（对抗技能）和 **0.26**（真实技能）的大幅提升。 | 漏洞分析 → 表面并行攻击生成 → 反馈‑驱动迭代优化 | 在 10 种 LLM 上验证，显著优于基线 |
| **[25] FreakOut‑LLM** | 首次系统化研究 **情感刺激** 对 **LLM 安全对齐** 的影响，采用 **心理学情绪诱导**（stress/relax/neutral）对 10 种模型进行 **jailbreak** 实验，发现 **stress** 使攻击成功率提升 **65.2 %**，且仅在 **开放权重模型** 中显著。 | ① 心理学刺激 ② HarmBench + AdvBench 评估 ③ 逻辑回归控制变量 | 59 800 次查询，情绪是唯一显著因子（|r|≥0.70） |
| **[21] LLM‑Enabled Open‑Source Systems in the Wild** | 对 295 条涉及 LLM 的 **GitHub Security Advisories** 进行手工标注，发现 **漏洞仍映射至传统 CWE**（注入、反序列化），但 **架构层风险**（Supply Chain、Excessive Agency、Prompt Injection）频繁出现，突显 **模型介入的系统风险**。 | 采用 **OWASP Top 10 for LLM Applications 2025** 进行交叉分析 | 统计显示 **CWE 捕获代码层面**，但 **OWASP 捕获体系结构层**，建议两者合并审计 |
| **[22] Poisoned Identifiers Survive LLM Deobfuscation** | 实验发现 **Claude Opus 4.6** 在 **JavaScript 去混淆** 时会保留 **被投毒的标识符**，即使模型已正确理解代码语义。任务框架（“写新实现” vs “去混淆”）决定持久化程度。 | ① 192 次推理，2 种代码原型 ③ 变量名持久化 vs 正确注释 | 结果显示 **任务框架切换** 能显著降低（0‑20 %）持久化，提示 **prompt design** 对模型输出安全的重要性 |

**方向共性**：这些工作共同表明 **LLM 系统安全已从单点输入审计转向**：

1. **上下文/状态感知**（CoopGuard、TraceGuard、ARM）；
2. **因果/后效审计**（Causality Laundering）；
3. **情感与人机交互的安全影响**（FreakOut‑LLM）；
4. **生态系统风险模型化**（SkillAttack、LLM‑Enabled OSS）；
5. **安全对齐的可度量评估**（PromptShield、CIAF）。

这些成果为 **多轮、跨模块、因果感知的防御体系** 铺路。

---

### 4. 可信硬件、网络层与物理层创新
| 论文 | 贡献 | 方法/实现 | 实验 |
|---|---|---|---|
| **[7] Enabling Deterministic User‑Level Interrupts** | 首个硬件扩展实现 **用户级中断** 的 **确定性切换**，避免内核干预，显著降低最坏情况延迟（>50×）。 | ① 直接硬件路径到目标保护域 ② 支持 **睡眠域** 唤醒
