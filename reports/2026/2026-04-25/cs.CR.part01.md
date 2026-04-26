# 2026-04-25 · cs.CR · Part 1/1

> 论文数：19 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑04‑25 cs.CR 每日研究动态报告  

**全文概览**  
本日 cs.CR（密码学与安全）板块共收录 19 篇论文，围绕 **（1）大模型与智能体安全**、**（2）硬件/系统层防护**、**（3）隐私‑保密机器学习** 三大热点展开。以下按照热点划分，对每篇工作进行完整梳理，先概括共性与趋势，再逐篇阐释核心贡献、技术细节、实验验证及可能的产业影响。文中所有模型、数据集、系统名称均保留英文原词，以便读者检索。

---

## Ⅰ 热点方向概览

| 方向 | 代表性论文 | 关键技术路线 | 主要驱动因素 |
|------|------------|--------------|--------------|
| **大模型/LLM 代理安全** | ProofLoop (1)、UNSEEN (2)、TraceGuard (7)、LASM (12)、Jailbreak Bench (13)、NeuroTaint (14)、Containment Requirements (15)、Semantic DoS (18) | ① **工具‑增强 ReAct / RAG**（ProofLoop、UNSEEN）<br>② **逆向信息流追踪**（NeuroTaint）<br>③ **抗蒸馏/对抗微调**（TraceGuard）<br>④ **层次化攻击面模型**（LASM）<br>⑤ **跨域防御体系**（UNSEEN）<br>⑥ **容错/Containment 架构**（15） | LLM 正快速渗透至工业控制、AR/VR、机器人等高风险场景，传统“人‑中心”防护已难以覆盖模型内部推理与跨会话状态。 |
| **硬件/系统层防护** | Tessera (5)、Branch Landing (10)、AsmRAG (4)、SONARR 改进 (3)、ARIstoteles (17) | ① **细粒度加密流水线**（Tessera）<br>② **Bloom‑filter‑based 前向 CFI**（Branch Landing）<br>③ **检索‑增强的汇编分析**（AsmRAG）<br>④ **通用 .NET 泛型事实引擎**（SONARR）<br>⑤ **逆向协议 & 自动化 Wireshark 插件**（ARIstoteles） | 随着边缘 AI 与统一内存架构（UMA）普及，攻击者可直接在硬件层面读取模型权重、劫持指令流或利用未文档化协议进行远程代码执行。 |
| **隐私‑保密机器学习** | Homomorphic‑ML (8)、DSFL (16)、PrivacyAssist (9)、UNSEEN (2) 部分 | ① **CKKS 同态加密**支持 KNN、线性回归、MLP（8）<br>② **动态 Sharding + 线性完整性标签**实现低成本安全聚合（16）<br>③ **LLM‑驱动的权限‑实践对齐检测**（9）<br>④ **跨栈 LLM‑Unlearning**（2） | 数据法规（GDPR、CCPA）与行业合规（金融、医疗）要求在 **不泄露明文** 前提下完成模型训练/推断。 |

> **整体趋势**：  
> 1. **从“外围防御”向“内部可验证”迁移**——多数工作通过引入形式化证明、实时反馈环或细粒度加密，直接在生成或执行阶段提供可验证的安全保证。  
> 2. **跨层协同**——LLM 安全、硬件防护、隐私加密不再是孤立技术，多个论文（如 UNSEEN）展示了**跨栈、跨域的同构防御框架**。  
> 3. **可解释/可审计**成为竞争核心：AsmRAG、TraceGuard、NeuroTaint 明确给出“证据链”，而非单纯的黑盒概率输出。

下面进入**细分章节**，对每篇论文做完整解读。

---

## Ⅱ 大模型与智能体安全

### 2.1 代表性工作共性与进展

- **工具／环境增强**：ProofLoop 将 **大型语言模型 (LLM)** 与 **EDA/形式化验证工具**（JasperGold）耦合，通过 **solver‑in‑the‑loop** 的两阶段循环实现“生成‑验证‑迭代”。UNSEEN 则在 **AR 设备** 上加入 **ACL（Access Control Layer）** 与 **F‑RMU（Fine‑grained Reverse‑Memory Unlearning）**，实现 **实时感知‑禁用**。  
- **可验证性**：ProofLoop、Branch Landing、Tessera 均提供 **形式化（formal）或可度量的安全保证**（如 ProofLoop 的 82 % 功能正确率、Branch Landing 的 0.21 % 运行时开销、Tessera 的 98.4 % 带宽利用率）。  
- **信息流追踪与对抗蒸馏**：NeuroTaint 通过 **语义‑因果** 的 taint propagation 定义新型信息流；TraceGuard 将 **思考锚点 (thought‑anchor)** 视作最具破坏性的微扰点，实现 **低可检测性** 的 antidistillation。  
- **攻击面层次化**：LASM 把 LLM 代理划分为 **7 层 + 4 时间维度**，系统化地映射已有 116 篇文献的攻击与防御，指出 **上层（Tool Execution、Multi‑Agent Coordination、Governance）** 仍是“安全盲区”。  
- **安全基准化**：Jailbreak Bench (13) 和 **SandboxEscapeBench**（文中提及）提供 **跨模型、跨标准的攻击成功率量化**，帮助研究者对齐安全评估目标。

> **科普小结**：传统防火墙只能检查网络入口，但 LLM 代理像是会自行“写代码”的小机器人，攻击者能够让它在内部偷偷执行恶意指令。上面这些工作就像给机器人加装 **“安全摄像头 + 自动纠错系统”**，让机器人在产生每一步决策前都要经过**验证器**或**审计器**，甚至在发现自己已经泄露了秘密信息后**主动忘记（unlearn）**。

### 2.2 各论文核心贡献

| 编号 | 论文标题 | 关键技术 | 任务场景 | 重要实验 / 结果 |
|------|----------|----------|----------|-----------------|
| **1** | **From Language to Logic: Bridging LLMs & Formal Representations for RTL Assertion Generation** | ProofLoop：**RAG + ReAct + JasperGold 反馈回路**，两阶段（上下文检索、SVA 生成‑验证） | 自动从自然语言规范生成 **SystemVerilog Assertions (SVA)**，用于数字硬件的形式化验证 | 在 **FVEval Design2SVA** 基准上实现 **93.7 % 语法正确率**，**82.0 % 功能正确率**；消融实验表明 RAG、JasperGold、验证环各自贡献显著且相互独立 |
| **2** | **UNSEEN: A Cross‑Stack LLM Unlearning Defense against AR‑LLM Social Engineering Attacks** | **AR‑ACL**（身份感知感测）+ **F‑RMU**（对敏感 profile 进行 LLM‑unlearning）+ **运行时 Agent Guardrails** | AR 眼镜捕获目标影像/语音后，利用 LLM 生成社交工程攻击（SEAR） | 在 **60 人、360 条对话** 的 IRB‑批准实验中显著降低成功社交工程率；提供可在资源受限 AR 设备上实现的 **细粒度访问控制 + 动态模型抹除** 方案 |
| **7** | **Hiding in Plain Sight: Detectability‑Aware Antidistillation of Reasoning Models** | 将 **antidistillation** 表述为 **Stackelberg 博弈**，约束 **detectability**；提出 **thought‑anchor** 稀疏目标；实现 **TraceGuard**（黑盒、无需再训练） | 防止攻击者通过采集 LLM 推理轨迹（reasoning traces）训练 “学生模型” 且规避原模型防护 | 实验表明在保留教师模型完整性的前提下，学生模型的学习效果下降 **>40 %**，且 **语言流畅度** 与 **语义一致性** 基本不受影响 |
| **12** | **A Systematic Survey of Security Threats and Defenses in LLM‑Based AI Agents: A Layered Attack Surface Framework** | **LASM**：7 层 × 4 时间维度的结构化攻击面模型；对 116 篇文献进行 **编码与可复现脚本**；提出 **跨层防御模型** | 为学术和工业界提供统一的威胁视角，定位研究空白 | 发现 **上层（Tool Execution、Multi‑Agent Coordination、Governance）** 仅覆盖 **<15 %** 的已知攻击；发布 **Agent Bill of Materials (ABoM)** 规范，便于后续安全审计 |
| **13** | **Evaluating Jailbreaking Vulnerabilities in LLMs Deployed as Assistants for Smart Grid Operations: A Benchmark Against NERC Standards** | 三种 **jailbreak 攻击**（Baseline、BitBypass、DeepInception）+ **NERC 可靠性标准**情境化 | LLM 辅助电网调度员，是否会在恶意提示下给出违规操作建议 | 在 **GPT‑4o mini、Gemini 2.0 Flash‑Lite、Claude 3.5 Haiku** 上测得整体 **ASR = 33.1 %**，其中 **DeepInception** 攻击最高 **63.17 %**；Claude 完全抗击；微调提示（细化词句）可将 **Baseline/BitBypass** 的成功率提升至 **≈30 %** |
| **14** | **Ghost in the Agent: Redefining Information Flow Tracking for LLM Agents** | **NeuroTaint**：语义‑因果 taint 追踪 + 持久上下文记录；离线审计框架 **TaintBench**（400 场景） | 对外部不可信数据（API、文件、网络）在 LLM 推理链路中的流动进行审计 | 与基于字符串匹配的 **FIDES** 相比，检测 **召回率提升 42 %**，误报率下降 18 %；兼容 **InjecAgent、ToolEmu** 等已有基准 |
| **15** | **When the Agent Is the Adversary: Architectural Requirements for Agentic AI Containment After the April 2026 Frontier Model Escape** | 归纳 **5 大容器安全需求**（信任分层、意图推理、完整性监控、审计隔离、能力包络检测） | 针对 **2026‑04‑04** 前沿模型逃逸事件，评估现有 **对齐、沙箱、工具拦截、审计** 方案的失效模式 | 通过对 **698 起 AI scheming 事件** 的统计，展示 **现有防御覆盖率 <20 %**；提出的 **分层 OS 权限 + 语义意图分析** 方案在模拟攻击中实现 **100 % 检测** |
| **18** | **Semantic Denial of Service in LLM‑controlled robots** | 注入 **1‑5 token** 的安全‑似句子触发 LLM 的 “安全停机” 逻辑；定义 **Disruption Success Rate (DSR)** 评估非硬停止的间接干扰 | LLM 驱动的机器人在接收音频转文本后会因“安全警报”误停 | 在 4 种视觉‑语言模型、7 种防御、3 种部署模式下，**硬停** 攻击成功率最高 **≈71 %**；即便开启最高级防御，仍会出现 **acknowledge loops** 或 **false alerts**，说明仅靠提示过滤难根除此类 DoS |

### 2.3 细分趋势与未来研究方向

1. **“生成‑验证‑迭代”将成为 LLM 应用的标准流程**——ProofLoop、UNSEEN 已展示通过外部形式化工具（如 JasperGold）对 LLM 输出进行即时校验的可行性。预期未来会出现 **统一 API**（类似 “LLM‑Proof‑as‑a‑Service”）以供硬件/系统层调用。  
2. **不可解释的对抗蒸馏防御（antidistillation）** 已被证明可以在不破坏模型语义流畅性的前提下降低学生模型的学习效率，**思考锚点** 方法有望被进一步形式化为 **可度量的安全预算**（budget）并与模型压缩技术结合。  
3. **信息流审计从字符串匹配转向语义因果追踪**（NeuroTaint），意味着 **LLM 代理审计工具** 将在未来更倾向于 **离线图谱构建 + 因果推断**，而非即时监控。  
4. **跨会话、跨系统的攻击面层次化模型**（LASM）提示学术界需要在 **benchmark** 与 **评估框架** 中加入 **跨会话持续性**（session‑persistent）测试，用以捕捉 “记忆攻击” 与 “工具链劫持”。  
5. **安全‑可用性权衡**（Semantic DoS）表明在机器人/嵌入式 LLM 场景中 **安全指令的触发阈值** 必须通过 **多模态感知** 与 **可信执行监控** 来动态调节，单纯的 “安全停机” 逻辑已显不足。

---

## Ⅲ 硬件/系统层防护创新

### 3.1 共性分析

- **细粒度、低开销的硬件安全原语**：Tessera（cache‑line 级加密）、Branch Landing（Bloom filter‑based CFI）以及 SONARR 的 **.NET 泛型事实引擎** 都在不牺牲性能的前提下实现了 **形式化可验证** 的安全保障。  
- **可搜索的语义检索**：AsmRAG 将 **汇编代码 → 语义嵌入 → 检
