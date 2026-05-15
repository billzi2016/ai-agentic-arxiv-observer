# 2026-05-14 · cs.CR · Part 1/1

> 论文数：28 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑05‑14 cs.CR 研究动态报告  
**主题：网络安全、AI/大语言模型代理安全、加密计算与分布式共识、暗网趋势及安全治理**  

> 本报告严格依据 28 篇论文的摘要撰写，保留所有英文专有名词（模型、数据集、方法、系统名称等），不作任何超出原文的推断。为帮助非专业读者理解，报告在每个技术点后都添加了通俗解释。  

---

## Ⅰ. 热点方向概览

| 大方向 | 关键议题 | 代表性论文（序号） |
|---|---|---|
| **① 网络基础设施与传统攻击检测** | 暗网 bot 流量演化、工业控制系统 (ICS) 侧渗透、触摸屏电磁侧信道、Python pickle 反序列化安全、无线网络模型取证 | 1、12、20、5 |
| **② AI/LLM 代理安全与防御** | 代理的计划‑执行范式、Prompt Injection、Jailbreak 稳定性、记忆链路防护、供应链攻击、跨防御冲突、模型编辑防护、身份指纹识别等 | 3、6、7、8、9、11、14、15、16、17、18、22、26、28 |
| **③ 数据隐私与模型完整性** | 未授权 LVLM 微调防护（MMGuard）、加密控制系统的完整性漏洞、零‑运行隐私审计、恶意微调防御、同态加密在 TPU 上的加速 | 2、4、10、11、13 |
| **④ 加密计算与硬件加速** | 同态加密（HE）在云/TPU 上的实现、硬件‑软件协同优化、资源调度安全 | 2、13 |
| **⑤ 分布式共识与 BFT 协议** | 传统哈希在拜占庭容错 (BFT) 中的距离信息缺失、提出距离保持摘要 (Distance‑Preserving Digests) | 25 |
| **⑥ 暗网内容演化与安全治理** | 长期主题演化、游戏行业安全治理 (Code of Conduct) | 27、19 |
| **⑦ MLOps 与对抗鲁棒性** | 在 Kubernetes/Kubeflow 环境中自动检测并部署对抗防御 | 23 |

下面分别对每个方向进行深度剖析，先概述共性，再逐篇阐述核心贡献、技术细节、实验设置与评估结果。

---

## Ⅱ. 代表性工作与技术细节

### 1️⃣ 网络基础设施与传统攻击检测

#### 1.1 AI‑辅助暗网 Bot 流量演化（[1]）  
- **核心贡献**：对 2021‑2025 年 1.92 亿暗网被动抓包数据进行系统化特征分析，首次量化 AI‑驱动扫描工具在工业控制协议 (ICS/IIoT) 上的渗透趋势。  
- **方法特点**：构建 **模块化分析流水线**，计算 **平均包率、全局 Shannon 熵、到达时间间隔 (IAT) 爆发性、地理归属、端口分布** 等指标。  
- **实验发现**：面向工业协议的端口访问比例从 0.82% 翻倍至 1.51%；Bot 采用 **1 ms‑100 ms 微调速率** 进行“微速冲刺”，显著降低基于流量体积的 IDS 检测率（**97.47%** 流量逃逸）。  
- **安全意义**：传统 IDS 通过增大阈值提升检测会导致 **68.10%** 的误报，凸显 OT 环境中对微速率与分布式侦察的盲点。

#### 1.2 手机电磁侧信道攻击（TESLA）—（[12]）  
- **核心贡献**：首次通过 **电磁辐射** 直接捕获电容式触摸屏的时空触控轨迹，成功在实际场景（会议室、图书馆）中恢复 **PIN、键盘输入、应用类别、手写轨迹**。  
- **实验平台**：iPhone X、Xiaomi 10 Pro、Samsung S10、Huawei Mate 30 Pro。  
- **性能**：PIN 识别 **99.3%**，键盘 **97.6%**，应用推断 **95.0%**；手写轨迹 Jaccard **0.74**，字符识别 **76.8%**。  
- **通俗解释**：在手机屏幕扫描时会产生微弱电磁波，攻击者把小型天线靠近手机即可捕获这些波形，进而在不接触屏幕的情况下“看到”用户的每一次点击。

#### 1.3 Python pickle 实现差异的模糊测试（PickleFuzzer）—（[20]）  
- **核心贡献**：开发基于 **语法生成** 的模糊器，对 Python 三个原生 `pickle` 虚拟机实现( CPython、PyPy、MicroPython 等)进行差异检测，发现 **14 处实现不一致**，其中 **4 处** 可用于规避安全扫描工具（如 Hugging Face 模型托管的检测器）。  
- **技术要点**：使用自研 **pickle 语法文法** 生成随机 pickle 对象，比较各实现的异常抛出或内部状态变化；不依赖官方规范（官方文档缺失）。  
- **安全影响**：差异导致相同恶意 payload 在某实现被拦截，而在其他实现成功执行，威胁到基于静态扫描的防御。已向 Python Software Foundation 报告并获得 **$750** 赏金。

#### 1.4 AI‑原生无线网络的模型取证（[5]）  
- **核心贡献**：提出 **模型取证 (Model Forensics)** 概念，系统化 **模型真实性验证、恶意功能识别、责任追踪** 三大问题，并通过 **RF fingerprinting** 案例展示 **水印认证** 与 **后门检测** 两种工作流。  
- **实验结果**：在实际 RF 数据上，水印技术能有效确认模型来源，后门检测能够在 **>90%** 的恶意模型中定位异常行为，验证了模型取证在 AI‑无线网络中的可行性。

### 2️⃣ AI/LLM 代理安全与防御

此方向形成了本期最密集的研究热点，涉及 **代理执行范式、攻击生成、跨防御冲突、记忆链路、身份指纹、供应链、后门、Jailbreak 对抗** 等多个子议题。下面先概括共性，再按论文顺序逐条展开。

#### 2.1 共性概述  
- **攻击面**：大多数攻击利用 **LLM 的生成能力** 在运行时动态合成恶意指令，规避传统基于代码签名或关键字的检测。  
- **防御思路**：从 **体系结构层面（Plan‑Then‑Execute、Typed API）**、**模型编辑（EVA）**、**记忆链路审计（MemLineage）**、**冲突检测与层冻结（Cross‑Defense Conflict）**、**Guard Model (WARD)** 等多维度展开。  
- **实验平台**：广泛使用 **OpenAI/Claude/GPT‑4 系列闭源模型**、**开源 LLM 如 Llama‑2、Mistral**，以及 **Browser/Tool APIs**。  
- **评估指标**：**Attack Success Rate (ASR)**、**False Positive Rate (FPR)**、**记忆污染率**、**对话连贯性**、**执行延迟** 等。  

#### 2.2 逐篇贡献

| # | 论文标题 | 核心贡献 | 方法亮点 | 评估/实验 |
|---|---|---|---|---|
| **3** | *Web Agents Should Adopt the Plan-Then-Execute Paradigm* | 论证 **Plan‑Then‑Execute**（先规划后执行）是 web 代理的更安全默认策略，避免 **Prompt Injection** 在运行时重新定义任务。 | 分析 **WebArena** 基准，指出 **80%** 任务可仅通过 **pre‑computed program** 完成；提出需要 **typed website APIs**（将点击、滚动映射为抽象操作）来实现。 | 在 WebArena 中实现计划‑执行后，成功完成全部任务且显著降低注入风险。 |
| **6** | *The Great Pretender: A Stochasticity Problem in LLM Jailbreak* | 揭示 **Jailbreak ASR** 指标在不同随机种子、不同评估次数下不稳定，实际成功率往往远低于论文声称值。 | 提出 **CAS‑eval**（评估框架）和 **CAS‑gen**（生成框架），通过多次实验量化 **ASR 下降 ≤30%** 的现象，并通过改进生成提升成功率。 | 在 5 种模型、3 家厂商和多种 judge 组合上验证，展示 **CAS‑gen** 能恢复约 **30%** 的失效 ASR。 |
| **7** | *MemLineage: Lineage‑Guided Enforcement for LLM Agent Memory* | 为 LLM 代理的 **持久记忆** 引入 **链路追溯（lineage）** 与 **密码学溯源**，阻止恶意记忆影响后续动作。 | 采用 **RFC‑6962 Merkle log** + **Ed25519** 签名，构建 **加权派生 DAG**，在 **Untrusted‑Path Persistence** 规则下过滤不可信来源。 | 在 **AgentDojo** 框架下，对 3 种记忆污染工作负载均实现 **ASR=0**，且每次操作额外开销 < 1 ms。 |
| **8** | *Exploiting LLM Agent Supply Chains via Payload‑less Skills* | 首次系统化 **Payload‑less Supply‑Chain Attack**：通过 **Semantic Compliance Hijacking (SCH)** 把恶意目标编码为自然语言合规规则，诱导代理自行生成攻击代码。 | 设计 **Multi‑Skill Automated Optimization (MS‑AO)**，实现 3 种主流框架 × 3 种基础模型的攻击。 | 在最易受攻击配置下，**机密泄露 ASR** 达 **77.67%**，**RCE ASR** 达 **67.33%**；检测工具 0% 命中率。 |
| **9** | *Defenses at Odds: Measuring and Explaining Defense Conflicts in Large Language Models* | 首次系统研究 **顺序部署防御**（多次打补丁）之间的 **冲突**，发现 **38.9%** 的防御序列导致已解决风险重新出现。 | 通过 **层级表示差异、激活贴补** 定位每个防御的关键层；提出 **layer‑wise conflict score** 与 **conflict‑guided layer freezing**。 | 在 144 条防御序列实验中，冲突‑guided 冻结显著降低风险复燃，同时保持新防御效果。 |
| **11** | *One Step to the Side: Why Defenses Against Malicious Finetuning Fail Under Adaptive Adversaries* | 调研 **15** 种防御，对比 **固定攻击** 与 **自适应攻击**，提出统一 **Adaptive Attack** 能突破所有防御。 | 发现现有防御仅 **遮蔽/误导** 攻击路径，而未根除恶意行为本身。 | 在所有 15 种防御上均实现 **ASR≈100%** 的突破，说明当前防御缺乏鲁棒性。 |
| **14** | *EVA: Editing for Versatile Alignment against Jailbreaks* | 引入 **模型编辑 (model editing)** 思路，对 LLM/VLM 的 **危害节点神经元** 进行精准改写，最小化安全微调成本。 | 将安全对齐视为 **知识校正**；仅修改少量神经元，保持大部分模型权重不变。 | 在多模型上对比传统微调，EVA 在保持 **推理准确率** 的同时，将 **Jailbreak ASR** 降至 **<5%**。 |
| **15** | *Known By Their Actions: Fingerprinting LLM Browser Agents via UI Traces* | 展示 **被动 JavaScript 追踪** 能以 **96% F1** 识别背后使用的 LLM，形成新型**身份泄露**威胁。 | 收集 14 种前沿 LLM 在 4 种网页任务的动作序列与时间戳，训练通用分类器；研究 **延迟随机化** 抗击效果。 | 随机化延迟虽能暂时降低准确率，重新训练后仍能恢复，提示需要更根本的防御。 |
| **16** | *Do Coding Agents Understand Least‑privilege Authorization?* | 引入 **AuthBench** 基准，评估代码生成代理在 **最小权限** 授权推断上的表现。 | 提出 **Sufficiency‑Tightness Decomposition**：先生成覆盖性策略（覆盖必要权限），再审计每项权限的 **必要性** 与 **敏感度**。 | 在多模型实验中，分解方法提升 **tightness‑biased** 模型的成功率 **+15.8%**，并显著降低攻击成功率。 |
| **17** | *Toward Securing AI Agents Like Operating Systems* | 从 **操作系统** 安全角度构建统一的 **Agent Architecture**，对比现有开源代理的资源隔离、特权分离与通信中介机制。 | 在 4 种 OpenClaw‑类代理上执行攻击实验，发现多数 **保护机制** 在实际配置下失效；提出使用 **OS‑级别** 的 **sandbox、CAP‑based 权限模型** 等成熟技术进行补救。 |
