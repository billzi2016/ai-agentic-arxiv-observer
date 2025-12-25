# 2025-12-24 · cs.CR · Part 1/1

> 论文数：15 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑12‑24 cs.CR 研究动态报告  
**数据来源**：本日 cs.CR（计算机安全）领域共收录 15 篇论文，全文标题与摘要已完整提供。报告严格依据摘要内容撰写，未进行任何外延推断。  

---

## 一、整体概览  

本轮论文呈现出 **四大热点方向**：

| 热点方向 | 包含论文（编号） | 主要研究范式 |
|----------|----------------|--------------|
| 1️⃣ 动态恶意软件分析 & 检测 | 1、2、15 | 沙箱容器化、函数调用图（FCG）数据集、LLM‑驱动的特征对抗 |
| 2️⃣ 大语言模型（LLM）安全与对抗 | 4、5、8、10、12、15 | 防御代理、门控攻击、恶意代码越狱、CoT 混淆、对话欺骗、特征级对抗 |
| 3️⃣ 嵌入式/物联网与关键基础设施安全 | 3、9、13 | IMU + GPS 欺骗、PLC “Living‑off‑the‑Plant”、智能家居弱认证 |
| 4️⃣ 隐私可验证协作学习 | 6 | 零知识证明 + TEEs 的联邦学习 |
| 辅助方向 | 7（安全基准自动化） 、14（游戏作弊防御综述） 、11（Cyber senescence概念） | 评测体系、系统化综述、宏观安全生态年龄化 |

以下章节将 **逐方向** 综述共性趋势、**逐篇** 阐释核心贡献，并在 **代表性工作** 中突出创新点，最后提供 **值得关注的趋势** 与 **研究建议**。

---

## 二、热点方向一：动态恶意软件分析 & 检测  

### 2.1 方向共性  

| 关键痛点 | 论文对应 | 解决思路 |
|----------|----------|----------|
| 1) **跨架构沙箱部署难** | 1️⃣ **pokiSEC** | 将完整的 QEMU + KVM 虚拟化栈封装进单一 Docker 镜像，并实现“Universal Entrypoint”在运行时自动检测宿主是 **ARM64** 还是 **x86_64**，据此选择合适的机器类型、加速模式和设备配置，实现“一次构建、随处运行”。|
| 2) **缺乏高质量函数调用图数据** | 2️⃣ **Better Call Graphs (BCG)** | 大规模抓取最新 Android APK，使用静态分析工具抽取 **Function Call Graphs (FCG)**，去重、过滤重复打包，在图级层面提供完整特征（节点度、子图频率等），并公开下载链接。|
| 3) **对抗性特征扰动提升规避成功率** | 15️⃣ **LLM‑Driven Feature‑Level Adversarial Attacks (LAMLAD)** | 采用双‑Agent LLM 系统（Manipulator + Analyzer）生成 **Drebin** 样式的功能保持特征扰动，并通过 **Retrieval‑Augmented Generation (RAG)** 引入外部安全情报，提高攻击的现实性与效率。|

这些工作共同体现了 **“自动化、跨平台、可验证”** 的研发趋势：从底层沙箱到上层特征数据，再到对抗生成，形成了一个闭环的恶意软件研究与防御生态。

### 2.2 逐篇核心贡献  

| 编号 | 题目 | 核心贡献（摘要） |
|------|------|-------------------|
| **1** | **pokiSEC: A Multi‑Architecture, Containerized Ephemeral Malware Detonation Sandbox** | - 将 **QEMU**（含硬件加速 KVM）与完整的 Windows 客户机打包进 Docker，提供 **ephemeral**（瞬时）容器生命周期；<br>- **Universal Entrypoint**：运行时检测宿主 CPU 架构（ARM64 vs x86_64），自动切换机器类型、加速模式与设备配置；<br>- 支持自带 Windows 磁盘镜像，浏览器 UI 完成交互式分析；<br>- 在 **Apple Silicon**（ARM64）与 **Ubuntu‑AMD64** 上均实现交互性能、可靠的容器快速销毁。 |
| **2** | **Better Call Graphs: A New Dataset of Function Call Graphs for Malware Classification** | - 构建 **BCG**：近期 Android APK 的 **大规模、唯一** FCG 数据集，涵盖 benign 与 malicious，多家族、多种恶意行为；<br>- 同步提供 **graph‑level 特征**（如节点度、子图频次等）；<br>- 实验表明相较于过时或冗余的公开数据集，BCG 能显著提升基线分类器的泛化能力。 |
| **15** | **LLM‑Driven Feature‑Level Adversarial Attacks on Android Malware Detectors** | - **LAMLAD**：双‑Agent LLM 框架（Manipulator 生成特征扰动，Analyzer 引导迭代）；<br>- 融入 **RAG** 检索外部安全文档，提高扰动的功能保持性与合理性；<br>- 在三种主流 Android 恶意软件检测模型上实现 **97%** 的攻击成功率，平均 3 次尝试即可完成；<br>- 提出基于 **对抗训练** 的防御，使 ASR 降低超过 **30%**。 |

### 2.3 代表性工作亮点  

* **pokiSEC** 的 “Universal Entrypoint” 是首例在同一容器中 **实现跨架构自动化** 的沙箱系统，突破了传统 hypervisor 只能在单一硬件上部署的局限。对安全团队而言，可显著降低构建与维护成本，并快速对新兴 ARM‑based 设备（如 Apple Silicon）进行恶意代码检验。  
* **BCG** 填补了 **Android FCG** 数据的空白，提供的大图谱可直接用于 Graph Neural Network (GNN) 研究，推动基于结构特征的恶意软件检测进入 **大规模、真实分布** 阶段。  
* **LAMLAD** 将 **LLM 的生成与推理能力** 直接用于 **特征层面的对抗攻击**，展示了 LLM 在安全对抗中的“双刃剑”特性；同时提出的对抗训练思路为防御方提供了可行的硬化路径。

---

## 三、热点方向二：大语言模型（LLM）安全与对抗  

### 3.1 方向共性  

| 关键问题 | 涉及论文 | 主流解决思路 |
|----------|----------|--------------|
| **① 防御 Prompt/CoT 注入** | 4️⃣ **AegisAgent** | 通过 **主动感知‑推理‑修复** 方案，使用动态记忆库对用户意图进行多步骤验证，降低单纯过滤的局限。 |
| **② 攻击 MoE 安全门控** | 5️⃣ **GateBreaker** | **Gate‑level profiling** → **expert‑level localization** → **targeted safety removal**，在 **推理阶段** 对 MoE 的稀疏路由进行攻击，仅禁用约 3% 神经元即可显著提升攻击成功率。 |
| **③ 越狱生成恶意代码** | 8️⃣ **SPELL** | **时间分段选择** 将已有句子拼接成新式 jailbreak Prompt，系统性探索“新-旧”攻击组合，针对代码生成模型（GPT‑4.1、Claude‑3.5、Qwen2.5‑Coder）实现 **≥68%** 的恶意代码生成成功率。 |
| **④ 对抗 CoT‑增强检测** | 10️⃣ **CoTDeceptor** | 自动构造 **多阶段、难以逆向的混淆链**，破坏 CoT‑驱动的 LLM 漏洞检测逻辑，穿透 14/15 个漏洞类别。 |
| **⑤ 使用 LLM 进行攻击情报收集** | 12️⃣ **LURE** | LLM 充当“假受害者”，主动与诈骗者对话，抓取多回合交互细节并通过 OCR 解析图像支付信息，获取真实攻击者行为模式。 |
| **⑥ 利用 LLM 进行特征层对抗** | 15️⃣ **LAMLAD**（亦属此方向） | 同上，LLM 生成功能保持的特征扰动，以逃避机器学习检测器。 |

**共同趋势**：从 **被动过滤** 向 **主动推理与自适应防御** 迁移；攻击者也同步进化，利用 **LLM 的生成能力** 发起更加**语义层面**、**结构层面**（门控、CoT）以及**交互层面**（对话欺骗）的攻击。

### 3.2 逐篇核心贡献  

| 编号 | 题目 | 核心贡献 |
|------|------|----------|
| **4** | **AegisAgent: An Autonomous Defense Agent Against Prompt Injection Attacks in LLM‑HARs** | - 将防御模型从 **静态过滤** 升级为 **主动感知‑推理‑修复** 的自主代理；<br>- 通过 **动态记忆库**（记录历史交互）进行意图比对，生成多步骤验证并执行修复计划；<br>- 在 5 种 LLM‑基 HAR 系统上对 15 种攻击降低成功率 **30%**，延迟仅 **78.6 ms**。 |
| **5** | **GateBreaker: Gate‑Guided Attacks on Mixture‑of‑Expert LLMs** | - **三阶段攻击框架**：Gate‑profiling、Expert‑localization、Safety‑removal；<br>- 只需禁用约 **3%** 的安全神经元，即把 **ASR** 从 **7.4%** 提升至 **64.9%**；<br>- 该安全神经元在同一系列模型之间可 **一次性迁移**（ASR ≈ 67%），同样适用于 **MoE VLM**（安全图像输入 ASR ≈ 60%）。 |
| **8** | **Casting a SPELL: Sentence Pairing Exploration for LLM Limitation‑breaking** | - **时间‑分段选择** 策略自动拼接已知句子构造 jailbreak Prompt；<br>- 在 **GPT‑4.1**、**Claude‑3.5**、**Qwen2.5‑Coder** 三大代码模型上分别实现 **83.75% / 19.38% / 68.12%** 的攻击成功率；<br>- 生成的恶意代码在真实 AI 开发工具 **Cursor** 中被检测系统标记为恶意的比例 **>73%**。 |
| **10** | **CoTDeceptor: Adversarial Code Obfuscation Against CoT‑Enhanced LLM Code Agents** | - 自动化生成 **多阶段、难以逆向** 的代码混淆链，专门针对 **Chain‑of‑Thought**（CoT）增强的 LLM 漏洞检测；<br>- 在 14/15 的漏洞类别上实现绕过（对比已有方法仅 2 类），展示出 **显著的可转移性**。 |
| **12** | **The Imitation Game: Using Large Language Models as Chatbots to Combat Chat‑Based Cybercrimes** | - 系统 **LURE** 将 LLM 变为主动的 **“假受害者”**，在 Telegram 视频聊天诈骗群组中与 53 位诈骗者展开 98 场对话；<br>- 在 **56%** 的交互中 LLM 未被识别为机器人，成功收集诈骗者的付款流、升级策略等情报。 |
| **15** | **LLM‑Driven Feature‑Level Adversarial Attacks on Android Malware Detectors** | - 同上，在特征层面使用 LLM 生成功能保持的扰动，实现 **97%** 的成功率；<br>- 同时提供 **对抗训练** 防御方案，将 ASR 降低 **≥30%**。 |

### 3.3 代表性工作亮点  

* **AegisAgent** 开创了 **“主动认知防御”** 的概念：不再仅靠关键词过滤，而是让系统 **理解**、**推理** 并 **修复** 成员意图，对抗日益复杂的 Prompt Injection。其 **低延迟**（< 0.1 s）表明可在真实移动端 HAR 应用中直接落地。  
* **GateBreaker** 是首个针对 **Mixture‑of‑Expert**（稀疏激活）LLM 的安全攻击框架，揭示了 MoE 中安全知识高度 **集中** 在极少数神经元的现象，对今后 MoE 的安全对齐提出了警示。  
* **SPELL** 与 **CoTDeceptor** 展示了 **Prompt/CoT‑层面** 的系统化越狱与混淆方法，提醒研发者在 **对齐训练** 时必须加入 **多轮、跨语言、跨任务** 的对抗样本。  

---

## 四、热点方向三：嵌入式/物联网与关键基础设施安全  

### 4.1 方向共性  

| 关键挑战 | 论文 | 主要创新 |
|----------|------|----------|
| **① GPS + IMU 组合的欺骗** | 3️⃣ **Neutralization of IMU‑Based GPS Spoofing Detection** | 利用外部 IMU 抓取内部状态，基于 **EKF 融合** 注入 GPS 偏移，成功绕过内部 IMU 检测。 |
| **② OT 环境中的横向移动** | 9️⃣ **Industrial Ouroboros: Deep Lateral Movement via Living Off the Plant** | 首次提出 **LOTP**（Living‑off‑the‑Plant）概念，只使用 PLC 原生功能实现横向移动与网络转移，具高隐蔽性。 |
| **③ 智能家居弱认证** | 13️⃣ **Security Risks Introduced by Weak Authentication in Smart Home IoT Systems** | 实证表明配对后认证状态长期持久、无会话绑定，攻击者可通过**重放**在同局域网内直接控制设备。 |

这些工作共同指出 **“安全弱点往往隐藏在默认信任与长期会话”**，对 **工业控制系统**、**车载定位** 与 **消费级 IoT** 均形成了跨层面的威胁。

### 4.2 逐篇核心贡献  

| 编号 | 题目 | 核心贡献 |
|------|------|----------|
| **3** | **Neutralization of IMU‑Based GPS Spoofing Detection using external IMU sensor and feedback methodology** | - 建立 **攻击模型**：外部 IMU 捕获内部状态
