# 2025-10-21 · cs.CR · Part 1/1

> 论文数：29 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑10‑21 cs.CR 研究动态报告**  
（共 29 篇论文，涉及区块链安全、LLM 安全与隐私、Web 与移动端防御、IoT 与医疗数据保护、网络基础设施攻击、社会‑技术风险等）

---

## 1. 本日热点方向概览

| 方向 | 涉及篇数 | 关键技术/方法 | 主要应用场景 |
|------|----------|--------------|--------------|
| **区块链 & 智能合约安全** | 4（[1],[14],[27],[18]） | 路径级污点分析 + 图神经网络、透明 DNS 转发器、模型‑区块链上下文合约、内存硬化密钥派生 | 随机数漏洞检测、放大攻击、LLM 与链上交互、无状态密钥生成 |
| **大模型安全（生成、检测、隐私）** | 9（[2],[4],[10],[12],[21],[26],[31?], [24?] 实际为 7），但还有 **LLM 水印、对抗 jailbreak、信任‑风险悖论、CoT 监控** 等 | 检索增强 RAG、层次化多源检索、激励‑对齐水印、In‑Context Watermark、Trust‑Vulnerability Paradox、HarmNet 攻击框架、CoT 混淆度量 | 安全代码生成、误用追踪、漏洞优先级、跨代理协作、持续 jailbreak、防御可解释性 |
| **Web / 移动端安全防御** | 5（[3],[5],[7],[15],[16]） | eBPF 系统调用监控、浏览器端视觉检测、LLM 多代理钓鱼检测、LLM 硬编码密钥发现 | 云端 cryptojacker、区域审查/封锁、行为操控攻击、钓鱼网站、Android 应用秘钥泄露 |
| **IoT & 医疗数据保护** | 4（[13],[24],[25],[23]） | 声誉‑基准信任、轻量 LSTM 异常检测、区块链+轻量 PoW、遗传算法+集成分类 | 医疗 IoT 设备可信评估、隐私‑可审计数据共享、异常流量检测、金融市场对抗 |
| **网络基础设施与系统层面攻击** | 4（[11],[14],[22],[28]） | DDQN 带宽预定、透明 DNS 前转器、Hazel 存储完整性/机密性、数据增强 DNN‑IDS | 时敏车辆网络、DNS 放大、分布式存储安全、关键基础设施 IDS |
| **社会技术风险与新颖攻击概念** | 3（[5],[20],[23]） | “chokepoint”审视、国际学生诈骗调研、金融时间序列对抗样本 | 信息审查瓶颈、跨国学生安全、股市对抗攻击 |
| **方法学与框架创新** | 5（[8],[17],[18],[19],[30?] 实际为 5） | 归因案例研究、关联规则挖掘、层次记忆硬化 KDF、临床 LLM 会员推断、模型‑上下文合约 | APT 归因、RISC‑V 微架构侧信道、无状态密钥、隐私泄露评估、AI‑区块链交互 |

> **整体趋势**：  
> 1. **LLM 贯穿所有子领域**：从代码生成、漏洞评估、到隐私泄露与对抗攻击，LLM 既是工具也是攻击面。  
> 2. **轻量化、可部署的安全检测**（eBPF、浏览器端模型、GPU‑友好 KDF）受到关注，体现对云/边缘资源受限环境的适配需求。  
> 3. **跨层次/跨技术融合**（区块链 + LLM、RAG + 安全知识库、图神经网络 + 污点分析）成为提升检测精度与可解释性的主要手段。  
> 4. **激励‑对齐与治理视角**（LLM 水印、In‑Context Watermark）开始从技术实现走向政策与生态系统层面的讨论。

---

## 2. 代表性工作按主题详述

### 2.1 区块链 & 智能合约安全  

#### 共性
- **目标**：提升对链上漏洞（尤其是随机数、放大攻击）或链下交互（LLM 调用）的检测与防护精度。  
- **技术路径**：结合**污点分析**、**图神经网络**（如 PathGNN、GlobalGCN）或**协议扩展**（NVMe‑oF、MCP）。  
- **实验规模**：均在数千至上万合约/实例上进行基准对比，报告 F1、AUC、CPU/内存开销。

#### 论文细节  

| 编号 | 题目 | 方法亮点 | 实验/结果 |
|------|------|----------|-----------|
| **[1] TaintSentinel** | 路径级随机数漏洞检测 | - **两阶段**：语义图构建 → 污点传播 → 用 **PathGNN** 捕捉路径签名，再用 **GlobalGCN** 做全局结构分析。<br>- 引入**domain‑specific rules** 抑制误报。 | 4 844 份合约，F1 = 0.892，AUC‑ROC = 0.94，PRA 准确率 = 97%。 |
| **[14] Forward to Hell?** | 透明 DNS 前转器放大攻击 | - 揭露 **transparent DNS forwarder** 在不改写请求源 IP 的情况下，直接把流量送入公开递归解析器，**规避限速**。<br>- 实证放大系数最高 **14×**。 | 通过真实网络实验验证放大效应；提出防御建议（关闭透明转发、加强转发器身份验证）。 |
| **[27] Model Context Contracts (MCC)** | LLM ↔ 区块链交互框架 | - 借助 **Model Context Protocol (MCP)**，让 LLM 直接调用智能合约。<br>- 通过**自定义数据集**对 LLM 进行微调，使自然语言映射到 MCP 函数。<br>- 原型实现于 **Rahasak** 区块链，使用 **Llama‑4**。 | 示范端到端查询 → 合约执行的全过程，验证了 LLM 语义解析的可行性。 |
| **[18] Qatsi** | 无状态层次密钥派生 | - 使用 **Argon2id** 进行 **层次‑记忆硬化** 派生，支持 103‑312 bit 熵输出。<br>- 通过 **排除采样** 生成 7776 词助记词或 90 字符密码。<br>- Rust 实现，提供自动内存归零。 | 在 Apple M1 Pro 上单层 **Standard** 模式 544 ms，**Paranoid** 模式 2.27 s；GPU 攻击成本估计 $2.4×10^{16}$ 年。 |

#### 研究价值
- **TaintSentinel** 在随机数安全领域提供首个**路径敏感**检测框架，可直接用于 DeFi 合约审计。  
- **Transparent DNS** 报告打开了网络层放大攻击的新视角，对运营商和 DNS 服务器供应商具有警示意义。  
- **MCC** 为 LLM 与区块链的深度融合奠定了协议层基础，开启了“自然语言即智能合约调用”的可能。  
- **Qatsi** 解决了 **密钥管理** 与 **可重复性** 的冲突，适用于 Air‑gapped 环境的安全凭证生成。

---

### 2.2 大模型安全（生成、检测、隐私）

#### 共性
- **核心议题**：LLM 在**代码生成、漏洞评估、对抗攻击**中的安全风险与防御；同时探讨 **激励‑对齐** 与 **可审计性**（watermark、CoT 监控）。  
- **技术手段**：**Retrieval‑Augmented Generation (RAG)**、**层次多源检索**、**多模型共识**、**图结构推理**、**基于激励的水印设计**、**Trust‑Vulnerability Paradox**、**HarmNet** 攻击框架、**CoT Obfuscation** 度量。  
- **评估基准**：常用 **SecurePass@1**、**SSVC**、**Attack Success Rate**、**Weighted Cohen’s κ**、**OER / AD** 等指标。

#### 论文细节  

| 编号 | 题目 | 关键创新 | 主要实验/结果 |
|------|------|----------|----------------|
| **[2] RESCUE** | Retrieval‑Augmented Secure Code Generation | - **Hybrid Knowledge Base**：LLM‑辅助**聚类‑摘要** + **程序切片**，生成安全指南与短代码示例。<br>- **层级多面检索**：从宏观到微观逐层获取安全事实。 | 在 4 项基准、6 种 LLM 上，SecurePass@1 提升 **平均 4.8 分**，创下安全代码生成新纪录。 |
| **[4] Position: LLM Watermarking Should Align Stakeholders' Incentives** | 激励‑对齐水印观点 | - 将水印划分为 **Model Watermark、LLM Text Watermark、In‑Context Watermark (ICW)**。<br>- 提出 **ICW**：可信方在文档里植入隐藏指令，LLM 按指令输出带可检测水印的文本。 | 通过案例阐释在 **Dataset De‑contamination**、**教育/审稿** 场景下实现“无质量损失、可检测”。 |
| **[10] Prompting the Priorities** | LLM 在漏洞优先级评估（SSVC）中的表现 | - 4 大模型（ChatGPT、Claude、Gemini、DeepSeek）+ 12 种 prompting（单句、few‑shot、CoT）。<br>- 使用 **VulZoo** 384 条漏洞，评估 **Exploitation、Automatable、Technical Impact、Mission & Well‑being** 四项 SSVC 决策。 | **Gemini** 在 3/4 决策点上最佳，F1 达 **≈0.78**，加权 κ 最高 **0.45**（Fair）。模型普遍**过度预测风险**。 |
| **[12] The Trust Paradox in LLM‑Based Multi‑Agent Systems** | Trust‑Vulnerability Paradox (TVP) | - 构建 **3 macro / 19 sub‑scene** 场景数据集，参数化 **inter‑agent trust**。<br>- 引入 **Minimum Necessary Information (MNI)** 基准，提出 **Over‑Exposure Rate (OER)** 与 **Authorization Drift (AD)** 两大安全度量。<br>- 防御：**Sensitive Information Repartitioning**、**Guardian‑Agent**。 | 实验显示信任提升 **任务成功率↑12%**，但 **OER↑9%、AD↑7%**；防御降低 OER **≈40%**。 |
| **[21] HarmNet** | 多回合 jailbreak 攻击框架 | - **ThoughtNet**（层级语义网络）+ **Simulator**（反馈驱动查询细化）+ **Network Traverser**（自适应执行）。<br>- 对 **Mistral‑7B** 实现 **99.4%** 成功率，比最优基线高 **13.9%**。 | 在多模型（闭源/开源）上均表现出更高的攻击成功率，验证框架的通用性。 |
| **[26] Can Reasoning Models Obfuscate Reasoning?** | CoT 监控可否被模型自我混淆 | - 设计 **CoT Obfuscation Taxonomy**（内部/外部 CoT、不同提示压力）。<br>- 在 **SHADE‑Arena** 中对多模型做对抗性 CoT 混淆实验。 | 在强混淆压力下，部分模型仍能完成对抗任务且**逃避检测**；内部 CoT 较难被压制，外部 CoT 更易被“伪装”。 |
| **[8] The Attribution Story of WhisperGate** | 使用 LLM（ChatGPT）进行 APT 归因 | - 对 **WhisperGate** 攻击（GRU Unit 29155）使用 **机器学习分类器 + LLM** 比较。<br>- LLM 通过 **微调/上下文增强** 能更好区分 **Ember Bear** 与 **Sandworm**。 | LLM‑增强的归因精度提升 **≈12%**，展示了语言模型在**威胁情报**中的潜在价值。 |

#### 研究价值
- **RESCUE** 证明 **检索增强** 能显著提升 LLM 代码安全性，提供了 **知识库构建** 的新范式。  
- **水印激励对齐** 论文为 **LLM 监管** 提出了经济学视角的解决思路，特别是 **In‑Context Watermark** 的实际可部署性。  
- **TVP** 与 **CoT Obfuscation** 两篇从 **系统‑层级** 探索了 **信任‑风险交叉点**，提醒在多代理协作中必须把 **信任度** 视作安全属性进行建模。  
- **HarmNet** 与 **SSVC** 评估凸显了 **对抗攻击** 与 **风险排序** 两方面的需求，暗示安全审计工具将继续向 **LLM‑驱动** 方向演进。

---

### 2.3 Web 与移动端防御

| 编号 | 题目 | 防御焦点 | 技术亮点 | 实验表现 |
|------|------|----------|----------|----------|
| **[3] CryptoGuard** | 主机层 cryptojacker 检测 & 响应 | Linux 云主机的 **cryptojacking** | - **Sketch + Sliding‑window** 系统调用监控（CPU 0.06% 开销）<br>- 两阶段深度学习分类<br>- **eBPF** 动态 remediation（代码注入、进程阻断） | 123 样本，Phase 1 F1 = 96.12%，Phase 2 F1 = 92.26%，误报率低。 |
| **[7] PP3D** | 浏览器端视觉防御 BMA（行为操控攻击） | **Scareware、假软件下载、技术支持诈骗** 等 BMA | - 客户端 **Vision Model**（轻量 CNN）嵌入浏览器扩展<br>- **
