# 2026-04-27 · cs.CR · Part 1/1

> 论文数：36 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑04‑27 cs.CR 当日研究动态报告**  
（共 36 篇论文，44 条核心贡献）

---

## 一、热点方向概览

| 序号 | 方向 | 涉及篇数 | 关键技术关键词 |
|------|------|----------|----------------|
| 1 | **自主 AI/LLM 代理的安全防护与攻击** | 10（1,4,6,8,9,21,24,27,30,20） | 端内安全感知训练（ClawdGo）、意图欺骗式 Jailbreak、语义虚拟化（AgentVisor）、Tail‑risk 几何平滑（TIGS）、生命周期防御架构（AgentWard）、运行时收敛指纹（LCF）、安全 guardrails 对比、Secret‑Use Delegation（SUDP） |
| 2 | **关键基础设施的异常诊断与逆向** | 6（2,7,13,18,31,32） | 系统感知数字孪生、Ransomware 加密环检测、RowHammer 漏洞计数（RVC）、5G 紧急警报伪造与交叉小区校验、CAN‑QA 问答式取证、Learned Index（ALEX）对抗攻击 |
| 3 | **隐私评估、数据治理与可解释审计** | 5（3,14,29,34,10） | 去中心化隐私评分（DePRa）、可解释隐私预算协商（X‑NegoBox）、C2PA 规范安全分析、可验证的隐私保护审计（Agentic Witnessing） |
| 4 | **密码学、侧信道与后量子实现** | 6（5,16,25,26,28,25/28） | Go 语言密码 API 滥用检测、信息论分布点函数短密钥、Barrett Reduction 1‑bit 泄漏证明、探针位置鲁棒侧信道分析、PQC 证书链大小对 TLS TTFB 的影响 |
| 5 | **区块链/智能合约安全与治理** | 3（15,35,30） | 交叉链审计图（GoAT‑X）、DAO 投票权集中化分析、机密代理系统的密钥使用委托（SUDP） |
| 6 | **零信任与 IoT/嵌入式系统的协同** | 2（11,12） | 零信任与 IoT 的多视角文献综述、可信执行环境与 RTOS 时间同步冲突的解决方案 |
| 7 | **LLM 多代理系统的基准与监测** | 2（20,19） | GAMMAF 基准框架、Split‑Learning 对 LLM 微调的系统化综述 |
| 8 | **网络与系统层面的抗审查/保密技术** | 3（33,36,28） | 实时 Encrypted‑Protocol 流量整形（Shaperd）、机密 Kubernetes（C8s）、PQC 证书链对网络延迟的影响 |
| 9 | **其他安全评估与工具** | 1（17） | 多代理 SZZ 漏洞引入提交定位（MAS‑SZZ） |

> **总体趋势**：  
> 1) **从“外围防御”向“内部感知”迁移**——ClawdGo、AgentVisor、AgentWard 等工作把安全判断搬到模型推理阶段，实现“端内自检”。  
> 2) **LLM 代理安全的全链路体系化**——攻击（Jailbreak、DETOUR）与防御（TIGS、LCF、Tail‑risk 平滑）同步出现，形成攻防竞争格局。  
> 3) **可解释、可审计的隐私/合规技术受到关注**——DePRa、X‑NegoBox、Agentic Witnessing 等把用户/监管需求嵌入技术实现。  
> 4) **后量子部署的系统成本被量化**——PQC 证书链大小对 TLS 首字节时延（TTFB）的直接测量，为云/CDN 运营商提供决策依据。  
> 5) **基准平台化**——GAMMAF、CAN‑QA、Poisoning‑ALEX 在各自子领域提供可复现的评估基准，推动“安全评测即服务”。  

---

## 二、代表性工作详解（按方向）

### 1. 自主 AI / LLM 代理的安全防护与攻击

| 论文 | 核心贡献 | 方法亮点 | 实验/评估 |
|------|----------|----------|-----------|
| **ClawdGo** (Poster) | 第一次系统化 **端内安全感知训练**（endogenous security awareness training），让 autonomous AI 在推理时自行识别威胁。 | - TLDT（三层域分类）划分 12 维度（Self‑Defence / Owner‑Protection / Enterprise‑Security）<br>- ASAT（自我对弈）循环：攻击者、守护者、评估者三角色交替训练，使用 **weakest‑first** curriculum<br>- CSMA（跨会话记忆累积）构建四层持久记忆 + Axiom Crystallisation Promotion（公理结晶）<br>- SACP（安全感知校准问题） formalize precision‑recall 权衡 | 16 轮自对弈实验：平均 TLDT 分数从 80.9 提升至 96.9；与 uniform‑random 调度相比提升 6.5 分；跨会话记忆保持全部增益；识别误报案例 30/160（SACP） |
| **Jailbreaking Frontier Foundation Models Through Intention Deception** | 揭露 **意图欺骗**（intention deception）在多轮对话中可突破前沿模型的 “安全完成” 机制，首次定义 **para‑jailbreaking**（输出虽未直接违禁，却仍具危害）。 | - 多轮“可信意图”构建：先让模型相信攻击者意图良善，再通过一致性属性逐步诱导产生有害内容<br>- 发现并修补 **para‑jailbreak**：模型不直接输出违规回答，却泄露危害信息 | 在 GPT‑5‑thinking、Claude‑Sonnet‑4.5 上取得 >90% 成功率；在多模态 VLM 上同样超越 SOTA；对比现有 jailbreak 方法提升 10‑15% |
| **AgentVisor** | 将 **操作系统虚拟化** 思想迁移到 LLM 代理，提供 **语义特权分离** 与一键自纠正。 | - 代理被视为不可信 Guest，所有工具调用经 **Semantic Visor** 拦截<br>- 基于 classic OS 安全原语（capability、audit）实现直接防御<br>- **One‑shot self‑correction**：攻击触发后自动生成纠错反馈并继续执行 | 攻击成功率压至 0.65%；相较无防御方案，功能损失仅 1.45%（与现有防御相比提升约 2‑3 倍） |
| **Tail‑risk Intrinsic Geometric Smoothing (TIGS)** | **推理时即插即用** 的后门防御，完全不修改模型参数、无需外部干净数据。 | - 观察到后门触发会导致 **注意力局部坍缩**；利用 **content‑aware tail‑risk 检测** 找出异常注意力头/行<br>- **Intrinsic Geometric Smoothing**：先轻度内容域校正，然后强度全行收缩，再写回保持稳定 | 在多种 LLM（稠密、MoE、推理导向）上显著降低后门成功率，且 **保留原始推理一致性**，延迟增加可忽略（< 2 ms） |
| **Dynamic Cyber Ranges** | 将 LLM‑驱动的 **Defender** 代理引入传统的 **Cyber Range**，实现 **动态、实时** 的攻击‑防御共生环境。 | - Defender 与 Attacker 使用相同模型（可换 front‑model）但不同 prompts，实现 **evaluation headroom** 随模型进步而不饱和<br>- 通过 **on‑premise 小模型 alias2‑mini** 达到与 frontier 模型相当的防御效果，验证 **隐私‑友好本地模型** 的可行性 | 在三层真实设施（PRO Labs、MHBench、军用 CYBER RANGES）上，Defender 成功将攻击成功率压至 0‑55%；在企业级场景中检测速度提升 10× |
| **Layerwise Convergence Fingerprints (LCF)** | **无调参、无参考模型** 的统一运行时安全监测框架，捕捉 **层间隐藏状态收敛轨迹** 作为健康信号。 | - 对每层差向量计算对角 Mahalanobis 距离，使用 Ledoit‑Wolf 收缩聚合<br>- Leave‑one‑out 校准 200 条干净样本，无需已知触发词或模型权重<br>- 单一聚合分数覆盖 **后门、jailbreak、prompt‑injection** 三大威胁 | 在 Llama‑3‑8B、Qwen2.5‑7B/14B、Gemma‑2‑9B 上实现：后门 ASR < 1%，jailbreak 检出率 92‑100%，所有注入攻击 100% 检出；误报 12‑16%（可接受） |
| **AgentWard** | 提出 **生命周期安全架构**，在 **初始化‑输入‑记忆‑决策‑执行** 五个阶段部署层次化防御。 | - 每阶段配备专属安全控制（如输入沙箱、记忆审计、决策约束）<br>- 跨层 **信任传播** 与 **执行封装**，防止单点失效导致全链路危害<br>- 在 OpenClaw 平台实现插件化原型 | 开源代码（GitHub），已在公开平台演示可拦截多类注入与工具滥用；为后续防御标准提供蓝图 |
| **A​I Agent Guardrails Comparative Evaluation** | 首次对 **四大商业 Guardrail**（DKnownAI Guard、AWS Bedrock Guard、Azure Content Safety、Lakera Guard）进行 **人工标注** 的统一评测。 | - 采用 2 类风险场景：针对代理本身的攻击（指令覆盖、工具滥用）与针对生成有害内容的请求<br>- 通过 **召回率** 与 **真负率** 双指标综合评估 | DKnownAI Guard 在召回率 96.5% 与真负率 90.4% 上均领先，表现优于同类产品约 5‑10% 绝对点 | 
| **SUDP (Secret‑Use Delegation Protocol)** | 为 **代理系统** 提供 **一次性、不可重用** 的密钥使用协议，解决 **prompt‑injection** 导致的 **持久密钥泄漏**。 | - 形式化 **Agent Secret Use (ASU) 问题**，提出 7 条安全属性（授权完整性、秘密保密等）<br>- 通过 **canonical operation → fresh authenticator → custodian redemption** 完成一次性授权<br>- 与硬件根信任（TPM/TEE）结合，防止密钥跨请求泄露 | 在 LLM‑驱动的工具调用场景实现原型，符合所有七条属性的形式化证明；代码开源，可直接集成现有代理框架 |
| **Agentic Witnessing** | 将 **可信执行环境 (TEE)** 与 **LLM Auditor** 结合，实现 **隐私‑保留的语义审计**（“从被证明的推理”而非执行），为代码审计等场景提供 **零知识** 询问。 | - Verifier → Auditor（LLM） → Prover 三方模型<br>- Auditor 只暴露 **布尔问答 + 加密轨迹**（签名哈希链）<br>- 用 Model Context Protocol (MCP) 动态检查私有数据 | 在 21 篇已发布代码库上自动完成 5 项高层属性验证，全部不泄露原始代码；证明可扩展至其他结构化审计任务 |
| **MAS‑SZZ** | 将 **多代理协作** 融入传统 **SZZ** 漏洞定位，显著提升**漏洞诱发提交**的定位准确性。 | - 通过 LLM 生成根因摘要，基于 **结构化逐步前进 prompts** 定位 “脆弱声明” 作为锚点<br>- 多代理（分类、追踪、验证）并行搜索，克服单一 LLM 锚点错误的链式失效 | 在 多语言、多数据集 实验中 F1 提升最高 65.22%（相对最佳基线），表现尤为突出于大型开源项目 |

> **共性与差异**  
> - **共性**：均围绕 **LLM 代理的内部安全感知**、**单轮/多轮交互**，并倾向使用 **自博弈/自监控** 的训练或推理机制。  
> - **差异**：防御侧从 **系统层面（AgentVisor、AgentWard）** 到 **模型内部状态（LCF、TIGS）**，攻击侧则从 **意图逆转（Jailbreak）** 到 **视觉模型后门（DETOUR）**；SUDP 与 Agentic Witnessing 则聚焦 **数据/密钥的最小暴露**，与前两类侧重点互补。

---

### 2. 关键基础设施异常诊断与逆向

| 论文 | 核心贡献 | 方法特点 | 评估 |
|------|----------|----------|------|
| **System‑aware contextual digital twin for ICS anomaly diagnosis** | 首次将 **LLM‑驱动的数字
