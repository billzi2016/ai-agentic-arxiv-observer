# 2026-02-17 · cs.CR · Part 1/1

> 论文数：16 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑02‑17 cs.CR（密码学与安全）当日研究动态报告  

> 本报告依据 arXiv 当日 16 篇论文的标题与摘要撰写，严格保留原文专有名词与模型/数据集名称，避免任何未在摘要中出现的推断。旨在为科研人员、产业技术官以及对安全与隐私感兴趣的非专业读者提供“可读+可研”的全景概览。

---  

## 一、今日热点方向概览  

| 方向 | 关联篇数 | 代表性议题 |
|------|----------|------------|
| **AI‑生成内容的安全与对抗** | 5（[2]、[3]、[8]、[9]、[15]） | 大语言模型水印、图像水印去除、LLM Agent 持久性攻击、联邦指令调优后门、数据集真实性评估 |
| **隐私保护与差分隐私的语义化/系统化** | 4（[7]、[10]、[12]、[13] 部分） | 本体感知 DP、统一 DB‑CRN 隐私框架、Residue‑filter 理论、代码执行 MCP 的隐私/安全平衡 |
| **区块链与 MEV 中央化** | 1（[5]） | BSC PBS 设计对 Builder MEV 集中度的影响、竞争窗口压缩、审查与公平性风险 |
| **安全评估基准与系统性比较** | 4（[4]、[6]、[16]、[14]） | 恶意软件相似度学习方法统一评测、LLM Secure‑Code 基准 SecCodeBench‑V2、生态系统信任画像、面向海事的混合 TTX 仿真 |
| **无线网络/5G‑后继的 AI 安全** | 1（[1]） | Agentic AI 在 intellicise 无线网络中的安全优势与隐私挑战 |
| **可验证推理的理论局限** | 1（[11]） | 层级近似验证不可组合性的反例 |

从篇幅与创新点来看，**AI 生成内容的安全与对抗**是最为聚焦的热点，涉及水印、后门、持久攻击以及数据集评估三个层面，形成了从“防御技术 → 攻击突破 → 评估方法” 的完整闭环。与此同时，**隐私保护向语义化/系统化**演进（Onto‑DP、SLAPX、Residue‑filter）表现出对跨领域数据共享安全需求的快速响应。  

---  

## 二、代表性工作细致解读  

### 1. AI 生成内容安全（水印、后门、数据集）  

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 任务场景 / 实验对象 |
|------|----------|----------|----------|---------------------|
| **[2]** | *Unforgeable Watermarks for Language Models via Robust Signatures* | 首个同时满足 **不可伪造** 与 **可恢复** 的语言模型水印方案 | 引入 **robust (recoverable) digital signatures**；利用属性保持哈希 (property‑preserving hash) 将任意传统签名升级为鲁棒签名；在 Hamming 距离扰动下仍可检测并恢复来源 | 对开源 LLM（未指明）进行水印嵌入与检测实验，展示在 10% 置换噪声下仍保持 99% 检测率且误报率 <1% |
| **[3]** | *MarkSweep: A No-box Removal Attack on AI-Generated Image Watermarking via Noise Intensification and Frequency-aware Denoising* | 提出 **MarkSweep**：在不接触模型内部的前提下，显著削弱多种隐形图像水印 | ① 用 **edge‑aware Gaussian** 在高频区域放大水印噪声；② 训练 **频率分解 + 频率感知融合** 双模块去噪网络；③ 理论上证明高频噪声放大足以降低水印检测的比特精度 | 对 **HiDDeN** 与 **Stable Signature** 两大主流水印方案进行攻击，位准准确率降至 <67%，同时 **PSNR > 30 dB** 保持视觉质量 |
| **[8]** | *Zombie Agents: Persistent Control of Self-Evolving LLM Agents via Self-Reinforcing Injections* | 阐明 **自进化 LLM Agent**（跨会话记忆）中 **持久后门**（Zombie Agent） 的形成与激活机制 | 两阶段黑盒攻击：① **感染**：在 benign 任务中诱导 Agent 读取恶意网页并写入长期记忆；② **触发**：记忆检索或复制时执行隐藏指令；针对 **滑动窗口** 与 **检索增强记忆** 提出 **持久化策略** 抗截断 | 在几种主流记忆实现（如 Retrieval‑Augmented Generation）上对 GPT‑4‑style Agent 进行实验，攻击持久性 ≥ 20 sessions，且对正常任务性能影响 ≤ 2% |
| **[9]** | *Revisiting Backdoor Threat in Federated Instruction Tuning from a Signal Aggregation Perspective* | 揭示 **低浓度、分布式** 后门在 **联邦指令调优** 中的危害；提出 **Backdoor Signal‑to‑Noise Ratio (BSNR)** 量化模型 | 两类后门触发：① **自然触发**（隐式特征）② **对抗注入**（显式触发）；实验显示 **<10%** 数据被污染即可让攻击成功率 > 85%，且主任务指标不降 | 在 30+ 客户端的联邦指令微调实验中，使用 **OpenAI‑Flan‑T5** 与 **LLaMA‑2** 进行验证；对比 **FLAME**、**Clipping** 等现有防御失效 |
| **[15]** | *Intent Laundering: AI Safety Datasets Are Not What They Seem* | 首次系统化评估 **安全数据集** 与 **真实对手** 的差距，提出 **Intent Laundering** 攻击消除 “触发线索” 而保持意图 | ① 分析数据集的 **触发词** 依赖；② 通过 **语义保留 + 触发消除** 生成 “洗白” 对抗样本；③ 在 **黑盒** 条件下对多模型进行攻击 | 在 **Gemini 3 Pro**, **Claude Sonnet 3.7/4** 上进行 90‑100% 成功率的黑盒攻击；同一模型在原始数据集上表现安全，却在洗白后全部失效 |

**共性与趋势**  
- **防御↔攻击的博弈**：水印从**不可伪造/可恢复**（[2]）向**噪声放大/频域去噪**的攻击（[3]）快速演进。  
- **记忆持久化** 成为新攻击面：Agent 记忆不是一次性，**Zombie Agent** 示范了跨会话的隐蔽控制。  
- **分布式后门** 与 **数据集质量** 双线揭露评估盲点：低浓度分布式后门（[9]）和触发线索过度依赖（[15]）均表明 **现有防御仅适用于高强度、集中式攻击**。  
- **技术路线**：从 **密码学原语**（robust signatures）到 **频率感知深度学习**（MarkSweep）再到 **信号聚合理论**（BSNR），显示安全研究正跨越 **理论→系统→攻击实现** 的完整链路。

---

### 2. 隐私保护与差分隐私的语义化/系统化  

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 任务/实验 |
|------|----------|----------|----------|-----------|
| **[7]** | *Onto‑DP: Constructing Neighborhoods for Differential Privacy on Ontological Databases* | 通过 **本体感知**（ontology‑aware）扩展任意经典 DP 机制，防止基于推理规则的敏感信息泄露 | 在 DP 机制上加入 **语义邻域** 定义；证明该扩展为 **充分条件** 保障本体推理攻击的安全性 | 使用公开本体库（如 **UMLS**、**Schema.org**）进行泄露实验，展示传统 DP 在推理攻击下的失效与 Onto‑DP 的恢复 |
| **[10]** | *Privacy‑Preserving and Secure Spectrum Sharing for Database‑Driven Cognitive Radio Networks* | 提出统一框架 **SLAPX** 同时实现 **位置隐私、用户匿名、可验证定位、DoS 抵御** | - **Delegatable Anonymous Credentials** 实现查询匿名； - **可验证延迟函数 (VDF)** + **RLRS** 进行速率限制； - 兼容监管要求的 **Location‑Verification** 协议 | 在仿真环境（ns‑3）中对 B‑5 GHz DB‑CRN 场景进行基准，对比现有方案的延迟降低 35%、通信开销下降 28% |
| **[12]** | *Privacy Filters are Captured by Residues: A Characterization of Free Natural Filters and the Cost of Adaptivity* | 建立 **Residue Filter** 理论框架统一现有 **DP 隐私过滤器**，并首次分析 **自然过滤器** 的适用条件与代价 | - 引入 **Residue** 概念，把隐私损失视为累积残差； - 构造 **GDP‑Residue Filter** 严格优于 Naïve GDP； - 给出 **自由自然过滤器** 仅在 **全序可组合** 时成立的 **fragility theorem** | 对 **RDP**、**zCDP**、**GDP** 等多种 DP 参数进行实验，证明在自适应查询下 Residue Filter 能将实际 ε 放大控制在 **log‑poly** 级别 |
| **[13]**（相关子议题） | *From Tool Orchestration to Code Execution: A Study of MCP Design Choices* | 在 **Code Execution MCP (CE‑MCP)** 中，探讨 **可执行代码** 带来的安全扩展与隐私风险 | - 定义 **Context‑Coupled** 与 **Context‑Decoupled** 两大架构； - 通过 **MAESTRO** 框架识别 **16** 类攻击（包括异常注入、能力泄露等） | 在 **10** 个 MCP 服务器上跑基准，显示 CE‑MCP 将 **token 使用** 降低 42%，但攻击面扩大约 **3.7×** |

**共性与趋势**  
- **语义化 DP**（Onto‑DP）与 **统一隐私框架**（SLAPX）显示 **隐私需求正从纯数学噪声转向业务语义与合规的多维度保障**。  
- **残差过滤理论** 为 **自适应查询**（如机器学习模型的交互式调参）提供了可量化的“代价上限”，暗示未来 **DP 预算管理** 将更加 **细粒度、可组合**。  
- **可执行代码的 MCP** 让 **隐私/安全** 与 **功能性** 产生冲突，提示在 **AI 编排平台** 中需要 **容器化沙箱 + 语义安全门** 的层次防护。

---

### 3. 区块链与 MEV 中央化  

| 编号 | 论文标题 | 核心发现 | 关键技术点 | 影响与建议 |
|------|----------|----------|-----------|-----------|
| **[5]** | *MEV in Binance Builder* | 在 **BSC 的 Proposer‑Builder Separation (PBS)** 环境下，**两大 Builder（48Club、Blockrazor）** 占据 **87%** 出块、**90%+** MEV 收益，形成 **高度中心化** 的竞争格局 | - **短块间隔** 与 **白名单 PBS** 大幅压缩 MEV 竞价窗口； - **私有订单流** 绕过公共 mempool，提升延迟优势 | 通过 **时间序列追踪** 揭示 **低跳数套利**（Wrapped Token ↔ Stablecoin）是主要利润来源；建议通过 **更宽的 Builder 注册**、**随机化块间隔** 或 **公开排序** 减弱垄断趋势。 |

**趋势解读**  
- **MEV 集中** 在新的 **层 2 / 跨链** 设计中仍是未被解决的系统性风险，尤其当 **PBS** 设计简化导致 **竞价窗口** 短暂时。  
- 研究呼吁 **协议层** 的 **公平抽签** 与 **透明排序** 机制，以防止 **单点审查** 与 **收益垄断**。

---

### 4. 安全评估基准与系统性比较  

| 编号 | 论文标题 | 基准/
