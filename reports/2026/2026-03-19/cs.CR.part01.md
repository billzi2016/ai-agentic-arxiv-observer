# 2026-03-19 · cs.CR · Part 1/1

> 论文数：29 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑03‑19 cs.CR 研究动态报告**  
（共 29 篇论文，覆盖 LLM 代理安全、轻量密码学、硬件/侧信道、数字孪生、软件供应链、法规合规等多个子领域）

---

## 1. 全文概览

本日的稿件呈现出三大宏观趋势：

| 趋势 | 代表性子方向 | 关键技术/概念 |
|------|--------------|----------------|
| **LLM 代理安全与隐私** | 隐私‑保护规划、提示注入防御、功能复用、对齐预算、模型水印、行为审计、可验证推理 | PlanTwin、PCFI、CNT、MOSAIC、FSW、ACP、AutoMIA、Formal Framework |
| **轻量级密码学 & 硬件侧信道** | 轻量块密码差分分析、DRAM 单元脆弱性、卡牌计算的 shuffle 层级、侧信道泄漏检测、Wi‑Fi 安全定位、ChaCha20‑Poly1305 性能、后量子算法在 MCU 上的基准 | SIMON32 差分、$(k,\delta)$‑匿名、$(\epsilon)$‑unlinkability、MMD‑MPC、ADLA、TCN‑MPC、M0+ 基准 |
| **系统层面防御与合规** | 数字孪生安全、跨生态系统漏洞追踪、DP 图发布、JS‑Wasm 边界模糊测试、监管审视、可信数据库、HLS 掩码验证、零日攻击检测、Wi‑Fi 定位安全 | i‑SDT、Cross‑Ecosystem Call Graph、Anderson‑Darling Leakage Assessment、Weaver、EU AI 法规、FEDB、MaskedHLSVerif、SA‑WGAN‑GP |

以下章节将按 **热点方向** 逐一展开，**先概括共性，再逐篇阐释**，并在结尾给出 **值得关注的趋势**。

---

## 2. 热点方向与代表性工作

### 2.1 LLM 代理安全与隐私

> **核心挑战**：LLM 作为云端规划者或工具调用者时会接触本地敏感信息（代码、凭证、业务数据），而现有的隔离、访问控制只能限制执行，却无法控制**规划阶段**泄露的原始状态。与此同时，提示注入、模型对齐、功能复用、版权保护等问题交织，使得“安全‑可用”权衡更加复杂。

#### 代表性论文
| 编号 | 题目 | 关键贡献 |
|------|------|----------|
| **[1]** | **PlanTwin** | 将真实环境映射为 **规划导向的数字孪生**（schema‑约束、去身份化抽象图），通过 $(k,\delta)$‑匿名与 $\epsilon$‑unlinkability 定义隐私目标；实现了 **0% 敏感项泄露**、<2.2% 实用性损失。 |
| **[2]** | **Prompt Control‑Flow Integrity (PCFI)** | 将每一次请求分解为 **系统 / 开发者 / 用户 / 检索文档** 四层结构，使用 **优先级感知的三阶段中间件** 进行词法启发式、角色切换检测和层级策略 enforcement，0% 误报、延迟仅 0.04 ms。 |
| **[3]** | **CNT：Cross‑Model Neuron Transfer** | 在 **神经元层面** 把已有开源 LLM 的安全功能迁移至目标模型，仅转移少量神经元实现 **功能级添加/删除**；在安全不对齐、对齐强化、偏见消除三类任务上均保持 <1% 性能下降并显著提升安全性。 |
| **[8]** | **MOSAIC** | 预算受限的多目标微调框架，使用 **Slice‑Aware** 失效剖析将安全‑拒绝‑指令遵循三目标映射为 **数据混合、权重、聚焦** 三类可操作动作；在 1 M‑token 预算内实现 **XGuard/OrBench/IFEval** 的 Pareto 改进。 |
| **[15]** | **Functional Subspace Watermarking (FSW)** | 将水印嵌入 **低维功能子空间**（广义特征值问题求解），并通过 **自适应光谱截断** 与 **向量一致性约束** 平衡鲁棒性与模型效用，显著提升在微调、量化、蒸馏等攻击下的检测准确率。 |
| **[16]** | **Agent Control Protocol (ACP)** | 引入 **时间‑感知的 admission control**，基于 **静态风险评分 + 状态化信号（异常累积、冷却）**，在 500 条合法请求中仅批准 2 条，展示了对“行为聚合危害”的高效抑制；提供 TLA+ 形式化检验与 **Boundary Activation Rate (BAR)** 监控。 |
| **[20]** | **Security awareness in LLM agents: the NDAI zone case** | 实证评估 10 种模型在 **通过/未通过硬件 attestation** 的证据下的披露行为；发现 “失败 attestation ⇒ 完全不披露”，而 “成功 attestation” 却表现出 **极大异质性**，揭示当前模型缺乏对正向安全信号的可靠感知。 |
| **[21]** | **Lightweight Cryptographic Proofs of Inference** | 将 **全证据证明** 替换为 **基于统计抽样的 Merkle‑tree 向量承诺**，只随机检查少量执行路径，实现从分钟级降至毫秒级的证明时间，同时保留可接受的声学安全性。 |
| **[27]** | **Automated Membership Inference Attacks (AutoMIA)** | 把 **LLM 代理** 用于自动搜索 MIA 信号空间，产生针对特定模型/数据集的 **定制化攻击**，在 AUC 上提升至 0.18，首次展示 LLM 可以 **生成并验证** 新型隐私攻击。 |
| **[28]** | **The Autonomy Tax** | 揭示 **防御训练**（针对 prompt‑injection 的安全微调）导致的 **能力‑对齐悖论**：多步骤任务的 **工具执行** 直接失效、错误传播导致 99% 超时、对抗性攻击的成功率反而更高。 |
| **[29]** | **Framework for Formalizing LLM Agent Security** | 提出 **四大安全属性**（任务对齐、动作对齐、来源授权、数据隔离）以及 **Oracle 函数** 用于上下文化地检测攻击；把现有攻击/防御重新映射为属性违背或属性检查的形式，为 **理论化安全评估** 打下基础。 |

#### 共同技术趋势
1. **结构化上下文**：PCFI、PlanTwin、ACP 均把请求或环境抽象为多层或图结构，以实现细粒度的 **策略/隐私控制**。  
2. **最小化信息泄露**：PlanTwin、CNT、FSW 均通过 **抽象/子空间/神经元级** 手段，只暴露必要功能，极大降低重建风险。  
3. **预算感知微调**：MOSAIC 通过 **slice‑aware** 失效分析把多目标对齐转化为可执行的数据分配动作，开辟了 **资源受限情况下的安全对齐** 新路径。  
4. **形式化与可验证性**：ACP 与 formal framework（[29]）提供 **时序/状态化** 的安全模型，配合 TLA+ 验证，推动安全属性从经验到形式化的迁移。  
5. **攻击生成自动化**：AutoMIA 首次展示 LLM 能够 **自主探索** 隐私攻击空间，为后续 **防御评估的自动化** 打下基础。  

---

### 2.2 轻量密码学、硬件安全与侧信道

> **核心挑战**：IoT 与嵌入式系统的资源受限促使使用 **轻量块密码**（如 SIMON）、**低功耗硬件**（DRAM、MCU）以及 **硬件侧信道**（电磁、功耗）防护；但攻击者同样利用硬件物理特性（差分分析、Rowhammer、旁路泄漏）进行攻击，导致 **安全‑性能** 的极端权衡。

#### 代表性论文
| 编号 | 题目 | 关键贡献 |
|------|------|----------|
| **[4]** | **Impact of Differentials in SIMON32** | 通过 **部分差分分布表** 发掘 **高概率差分**，提升对 SIMON32 的差分攻击轮数上限，提供了比现有基准更丰富的 **差分特性**。 |
| **[5]** | **Quantifying Memory Cells Vulnerability for DRAM Security** | 建立 **细粒度电荷泄漏/扰动模型**，将 **物理层泄漏** 映射到 **系统层的保密性/完整性/易失性** 指标，揭示 DRAM 单元脆弱性在不同使用情境下的非均匀分布。 |
| **[6]** | **A Complexity Hierarchy of Shuffles in Card‑Based Protocols** | 将 **shuffle 操作** 按实现难度划分层级，给出 **不可降层** 的证明并提出基于该层级的 **协议复杂度度量**，对物理密码学实现提供理论指导。 |
| **[9]** | **Beyond TVLA: Anderson‑Darling Leakage Assessment** | 用 **两样本 Anderson‑Darling 检验** 替代传统 **TVLA Welch t‑test**，在 **高阶分布差异** 场景（如保护后的 MLP）下提升泄漏检测灵敏度。 |
| **[10]** | **Secure Wi‑Fi Ranging Today** | 解析 IEEE 802.11az/bk 在 **逻辑层**（未认证/降级/DoS）和 **物理层**（波形可预测性、符号重复）上的安全弱点，提供了 **部署配置指引** 与 **改进建议**。 |
| **[14]** | **Weaver: Fuzzing JavaScript‑Wasm Boundary** | 通过 **类型感知生成** 与 **UCB‑1 调度** 在 JS‑Wasm 边界实现灰盒模糊测试，提升代码覆盖并发现两项新漏洞，其中一项为 **高危**。 |
| **[19]** | **Controller Datapath Aware Verification of Masked Hardware via HLS** | 为 **HLS‑生成的掩码 RTL** 引入 **状态化形式化验证**，消除因资源共享导致的误报，成功检测出 HLS 优化引入的掩码缺陷。 |
| **[24]** | **Performance Testing of ChaCha20‑Poly1305 for IoT & ICS** | 实测 ChaCha20‑Poly1305 在 **Raspberry PI 4** 与 **Intel N95** 上的加密时延，最高仅占 **Goose** 协议容忍时延的 7.1%，展示轻量 AEAD 可满足工业实时要求。 |
| **[25]** | **Benchmarking NIST‑Standardised ML‑KEM & ML‑DSA on ARM Cortex‑M0+** | 首次在 **RP2040**（M0+）上完整测量 **后量子** 密钥交换与签名的 **时间/能耗/内存**，ML‑KEM‑512 仅 35.7 ms、2.83 mJ，证实后量子算法在最受限 MCU 中已具备实用性。 |

#### 共同技术趋势
1. **差分/统计分析深入化**：SIMON32 与 ADLA 均通过 **更细致的分布分析**（差分表、Anderson‑Darling）突破传统工具的局限。  
2. **硬件层级建模**：DRAM 脆弱性与卡牌 shuffle 的 **层级复杂度** 研究强调 **从物理到协议** 的跨层次安全度量。  
3. **轻量化安全实现**：ChaCha20‑Poly1305 与后量子算法在 MCU/嵌入式平台的 **性能-安全折中实验** 为工业部署提供了量化依据。  
4. **工具链安全审计**：Weaver、MaskedHLSVerif、i‑SDT 等 **针对开发链**（JS‑Wasm、HLS、数字孪生）提供 **自动化漏洞发现/安全验证**，体现了 **安全即代码** 的理念。  

---

### 2.3 数字孪生与关键基础设施防御

| 编号 | 题目 | 关键贡献 |
|------|------|----------|
| **[7]** | **Cyber‑Resilient Digital Twins (i‑SDT)** | 将 **TCN + 可微分守恒约束** 与 **MMD‑驱动的残差编码器** 融合，实现对 **单/多阶段攻击** 的多类辨别；在 SWaT/WADI 上提升检测准确率、降低误报 44.1%，并通过 **MPC** 在不关闭系统的情况下安全运行。 |

#### 趋势解读
- **预测模型+控制闭环**：i‑SDT 把 **异常检测** 与 **自适应控制**（MPC）结合，展示了 **检测 → 决策 → 行动** 的完整防御链路。
- **端到端实时**：sub‑second 推理延迟表明该方案可在 **工厂现场工作站** 实时部署，对 **关键基础设施** 的安全需求提供了可行路径。

---

### 2.4 跨生态系统与软件供应链安全

| 编号 | 题目 | 关键贡献 |
|------|------|----------|
| **[11]** | **Cross‑Ecosystem Vulnerability Analysis for Python** | 引入 **内容哈希 → OS 包映射** 与 **二进制调用图拼接**，实现对 **native 库**（vendored 或系统）漏洞的精准定位；在 100k 包中发现 39 直接、312 间接受影响的包，误报率下降 52%‑97%。 |
| **[13]** | **SoK: Practical Aspects of Releasing Differentially Private Graphs** | 系统化 **DP 图发布** 方法，提供 **漏洞/误解风险** 分类并构建 **实践导向的决策框架**，帮助从
