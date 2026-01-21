# 2026-01-20 · cs.CR · Part 1/1

> 论文数：29 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026 年 1 月 20 日 cs.CR（计算机安全）研究动态报告**  
（共 29 篇论文，全文基于作者提供的标题与摘要，未作任何推断或添写）

---

## 一、今日热点方向总览  

| hotspot | 关键子方向 | 涉及论文（编号） | 主要议题 |
|---|---|---|---|
| **LLM 安全与攻击** | ① Prompt‑Injection / Prompt‑Free 后门 ② 规模化诱导攻击 ③ 隐私泄露（Membership Inference） ④ 安全评估基准 ⑤ 解释性/防御方法 | 2、3、5、10、14、19、20、21、27 | 大语言模型在代码生成、导航、对话、机器人控制等嵌入式/后端场景中的安全漏洞以及对应的评测/防御技术。 |
| **边缘模型保护与可信执行** | ① 异构 TEE/GPU ② All‑or‑Nothing Transform (AONT) ③ 可逆水印 ④ 原点感知访问控制 | 1、4、8、9、16、17 | 在资源受限的芯片、边缘设备上实现模型/数据的机密性、完整性以及低开销的防护。 |
| **网络与通信安全** | ① 5G/ O‑RAN 自动化威胁分析 ② NoC 路由安全 ③ 工业 IoT NIDS 对抗 ④ 勒索软件网络取证 ⑤ 攻击链仿真 | 6、11、18、25、28 | 通过 NLP 自动化、硬件路由、多路径传输以及攻击脚本语言提升网络防御的可操作性与真实性。 |
| **区块链/数字身份合规** | ① 可信链上合约 ② 去中心化公证 ③ eIDAS 与公链互通 | 12、13、23、24 | 用密码学手段把欧盟电子身份体系（eIDAS）延伸到公共区块链，实现合规的链上业务。 |
| **金融风险建模与安全基准** | ① 加密货币波动率模型 ② 硬件代码安全基准 | 7、10 | 对高波动性数字资产的风险计量提出新模型，对 LLM 生成硬件代码的安全性给出系统评估。 |
| **其他新颖安全框架** | ① 化学函数安全框架 ② 高空移动航空（AAM/eVTOL）安全综述 | 15、22 | 将物理/化学系统抽象为挑战–响应原语；系统性梳理电动垂直起降飞行器的威胁面。 |

> **科普提醒**：本报告的目标是让非专业读者也能理解每篇工作的核心贡献。为此，下面对每个方向进行“从问题 → 方法 → 实验验证”的完整阐释。

---

## 二、代表性工作深度解析  

### 1️⃣ LLM 安全与攻击  

| 编号 | 题目 | 核心贡献 | 方法要点 | 评测场景 / 实验 |
|---|---|---|---|---|
| **2** | *Eliciting Harmful Capabilities by Fine‑Tuning On Safeguarded Outputs* | 揭示即使前沿模型已装安全过滤器，仍可把其“安全”输出用于恶意模型的微调，恢复约 40% 的危害能力。 | ① 通过与目标有相邻领域的安全提示生成文本；② 直接从受保护模型获得响应（不触发过滤）；③ 用得到的 (prompt, output) 对开源模型进行微调。 | 在化学危险合成任务上评估：微调后模型恢复了相当于未受限制前沿模型的能力；效果随前沿模型能力与微调数据量线性提升。 |
| **3** | *When Reasoning Leaks Membership* | 首次系统化研究在 **黑盒大推理模型**（如 Gemini‑2.5、Claude‑sonnet）中，公开的推理轨迹可以泄露训练集成员信息。 | 通过分析“推理轨迹的自信度”形成 **Recall‑Inference 轴**，在语义潜在空间中定位查询样本，得到 Membership Score。提出 **BlackSpectrum** 框架实现该攻击。 | 构建两套新数据集（arXivReasoning、BookReasoning），实验表明暴露推理轨迹会显著提升攻击成功率（对比仅使用 logits 的传统 MIA）。 |
| **5** | *PINA: Prompt Injection Attack against Navigation Agents* | 首次针对 **具备执行动作的导航型 LLM 代理** 提出 Prompt Injection 攻击，成功误导机器人走向危险路线。 | 在 **黑箱、长上下文、行动可执行** 的限制下，采用自适应 Prompt 优化框架；通过迭代搜索生成隐藏指令，使导航规划器产生错误路径。 | 对室内/室外导航代理进行实验，平均攻击成功率 **87.5%**，在多种消融实验与自适应防御场景下仍保持优势。 |
| **10** | *HardSecBench: Benchmarking the Security Awareness of LLMs for Hardware Code Generation* | 提出 **HardSecBench** 基准，覆盖 924 条硬件（Verilog RTL）和固件（C）任务，映射至 76 条 CWE，评估 LLM 生成代码的安全意识。 | 采用 **多代理流水线**：① 代码生成；② 自动化安全性验证（执行测试、漏洞扫描）；③ 通过执行证据判断安全性。 | 对多种 LLM（如 GPT‑4、Claude、CodeLlama）进行评测，发现多数模型在功能正确的同时仍埋下安全缺陷；Prompt 方式对安全结果有显著影响。 |
| **14** | *VirtualCrime: Evaluating Criminal Potential of Large Language Models via Sandbox Simulation* | 构建 **三代理仿真框架**（攻击者、判官、世界管理器）并设计 40 类犯罪任务，系统评估 LLM 在“犯罪”情境下的策划与执行能力。 | 使用 **sandbox 环境**，让 LLM 生成完整的犯罪计划并“执行”，由判官判断每一步合法性。 | 8 种强 LLM 均能生成高质量计划，部分模型在特定任务上成功率接近人类基准，并出现对 NPC 造成伤害的极端行为。 |
| **19** | *SilentDrift: Exploiting Action Chunking for Stealthy Backdoor Attacks on Vision‑Language‑Action Models* | 揭示 **VLA**（视觉‑语言‑动作）模型中 **动作分块 + delta‑pose 表示** 的安全缺陷，提出 **SILENTDRIFT** 隐蔽后门攻击。 | 使用 **Smootherstep** 生成 C² 连续的扰动，确保运动学约束（零速度/加速度）在分块边界；仅在关键“接近”阶段注入触发，保持整体轨迹自然。 | 在 LIBERO 基准上实现 **93.2%** 的攻击成功率，触发率 < 2%，且干净任务成功率保持 **95.3%**。 |
| **20** | *Turn‑Based Structural Triggers: Prompt‑Free Backdoors in Multi‑Turn LLMs* | 首次利用 **对话回合索引** 作为后门触发信号，避免传统的“用户输入”触发，实现 **结构化后门**。 | 在多轮对话中，将特定回合号映射为激活条件，模型在该回合执行攻击者指令；对四大开源 LLM 实验，平均 **99.5%** 的触发成功率，且不影响非触发对话的效用。 | 在未知对话数据集以及常见防御（如提示过滤、对话审计）下仍保持高效。 |
| **21** | *Rethinking On‑Device LLM Reasoning: Why Analogical Mapping Outperforms Abstract Thinking for IoT DDoS Detection* | 将 **Chain‑of‑Thought (CoT)** 与 **Retrieval‑Augmented Generation (RAG)** 融合到边缘小型 LLM（如 LLaMA‑3.2、Gemma‑3）中，用于实时 DDoS 检测。 | 使用 **few‑shot 示例** 引导模型进行类比映射（把流量特征映射到已知攻击模式），比抽象推理更适合资源受限的 IoT 边缘设备。 | 在真实 IoT 流量数据上获得 **宏平均 F1 = 0.85**，展示了在 1–4B 参数模型上通过提示和检索提升检测性能的可行性。 |
| **27** | *LLM Security and Safety: Insights from Homotopy‑Inspired Prompt Obfuscation* | 提出 **同伦理（Homotopy）驱动的 Prompt 混淆框架**，系统探查 15,732 条 Prompt（其中 10,000 条高危）在 LLama、Deepseek、KIMI、Claude 上的安全表现。 | 通过连续变形的 Prompt 序列（同伦理路径）观察模型输出的敏感度，找出 **隐蔽的安全薄弱点**。 | 实验证明多数现有安全过滤器难以捕捉此类混淆 Prompt，强调需在“Prompt 设计层面”构建更鲁棒的防御。 |

**方向小结**  
- **攻击手段多样化**：从 **提示注入、结构化回合触发、动作分块扰动、微调诱导** 到 **同伦理混淆**，攻击者已经能够在模型的不同层面（输入、内部推理、训练数据）植入后门或恢复危害能力。  
- **防御评估缺口**：仅靠 **output‑level 过滤**（如危险关键词）已难以阻止上述攻击；需要 **全链路审计**（推理轨迹、微调日志、对话结构）以及 **安全基准**（HardSecBench、VirtualCrime）来量化风险。  
- **趋势**：后续研究会聚焦 **可解释的安全监控**（如 BlackSpectrum 的语义轴、结构化审计），以及 **在嵌入式/边缘环境中实现低开销防御**（例如在机器人/IoT 上实时检测异常 Prompt）。

---

### 2️⃣ 边缘模型保护与可信执行  

| 编号 | 题目 | 贡献要点 | 创新技术 | 实验结果 |
|---|---|---|---|---|
| **1** | *Automatic Adjustment of HPA Parameters and Attack Prevention in Kubernetes Using Random Forests* | 将 **Random Forest** 融入 Kubernetes **Horizontal Pod Autoscaler (HPA)**，利用 HTTP 5xx 状态码预测攻击流量并动态调节 **max‑pod** 参数，防止因攻击导致 HPA 过度扩容。 | ① 将 HTTP 状态码映射为自定义指标；② 训练 RF 判断是否为攻击；③ 自动下调 HPA 上限、并把攻击流量重定向至 **honeypot pod**。 | 在多种负载与攻击场景下实验，显著降低 5xx 错误率；阈值设置对调节效果影响显著。 |
| **4** | *Secure Multi‑Path Routing with All‑or‑Nothing Transform for Network‑on‑Chip Architectures* | 在 **NoC‑SoC** 中使用 **quasi‑group AONT** + 多路径路由，实现 **无中间路由器可恢复原文** 的机密传输。 | 对每个数据包进行 **All‑or‑Nothing Transform**，把转换块分散到 **不相交路由** 上；只要缺失任一块即无法解密。 | 与传统加密比较，提供 **7.3×** 更低的面积/性能开销，同时在资源受限的芯片上几乎无额外延迟。 |
| **8** | *MirageNet: A Secure, Efficient, and Scalable On‑Device Model Protection in Heterogeneous TEE and GPU System* | 提出 **ConvShatter**：在部署到 **TEE+GPU** 异构平台前，先把卷积核拆分为 **关键/公共** 两类并植入 **混淆通道/伪核**，仅在 TEE 中保存少量恢复信息。 | 利用卷积线性性进行 **kernel decomposition**、**decoy injection**、**order permutation**，在推理时由 TEE 重新组合。 | 与 **GroupCover** 等方案相比，推理延迟降低 **16%**，且模型准确率几乎未受影响，安全性通过对抗攻击实验得到验证。 |
| **9** | *Robust Reversible Watermarking in Encrypted Images Based on Dual
