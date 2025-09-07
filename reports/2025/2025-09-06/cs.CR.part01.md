# 2025-09-06 · cs.CR · Part 1/1

> 论文数：14 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑09‑06 cs.CR（计算与可靠性） – 当日研究动态报告**  

---  

## Ⅰ. 热点方向概览  

1. **密码学与跨域安全协议**  
   - 面向**两方学习**、**区块链共识**、**5G/6G 网络**以及**后量子密码**的安全计算框架纷纷出现，重点在于降低通信开销、提升可扩展性，并在理论层面重新评估安全假设。  

2. **大语言模型（LLM）安全**  
   - **Prompt‑Injection**、**Tool‑Invocation**、**Chain‑of‑Thought（CoT）毒化**等新型攻击面不断被揭示；与此同时，**跨服务威胁情报共享**、**指纹化防御**等隐私保护的检测技术也在快速迭代。  

3. **智能合约与嵌入式固件安全**  
   - 通过**语义图谱**和**自反事实解释**提升 DeFi 攻击合约（AEC）检测的可解释性；在 **嵌入式固件** 上实现 **emulation‑fuzzing** 融合，突破传统编译时插桩的限制。  

4. **威胁情报、取证与数字水印**  
   - 将 **CTI（Cyber Threat Intelligence）** 高层知识自动映射到系统日志，实现低误报的 **Provenance** 检测；对 **Synthetic Media** 与 **Audio** 的可解释水印进行创新设计与安全评估。  

> **整体趋势**：安全研究正从“单点防御”向 “跨系统、跨域、跨模型” 的 **系统化、可解释化、隐私保真** 方向迁移；同时，**性能-安全权衡**（如通信开销、运行时成本）仍是实际部署的关键瓶颈。

---  

## Ⅱ. 代表性工作与核心贡献  

### 1. 密码学与跨域安全协议  

| 编号 | 论文标题 | 核心贡献 | 方法要点 | 实验/评估 |
|------|----------|----------|----------|-----------|
| **[1]** | **Secure and Efficient $L^p$-Norm Computation for Two-Party Learning Applications** | 首个统一的 **Crypto‑$L^p$** 框架，支持 $L^1$, $L^2$, $L^{\infty}$ 三种范数的安全计算。| 在 **两方安全多方计算（2‑PC）** 中，引入针对 $L^p$ 的专用协议，优化了密文运算和通信结构；并进一步将框架嫁接到 **安全机器学习推理** 中。| 在真实数据集和多种 SOTA 加密协议上，运行时间分别提升 **82× / 271× / 42×**，通信量分别下降 **36× / 4× / 21×**；在机器学习推理场景下实现 **3×** 通信节省且保持相近延迟与准确率。|
| **[6]** | **Larger Scale Offers Better Security in the Nakamoto‑style Blockchain** | 提出 **Static Delay Model** 与 **Dynamic Delay Model**，更真实地刻画恶意节点的通信延迟与腐败衰减。| 通过**闭式表达式**推导安全阈值，证明在两模型下 **私有链攻击** 仍为最优攻击；进一步给出 **大规模链**（节点数目巨大的链）在同等算力下安全性更高的理论依据。| 形式化安全分析验证了模型的正确性，并对比传统瞬时同步假设展示了安全提升的量化幅度。|
| **[10]** | **Secure and Trustful Cross‑domain Communication with Decentralized Identifiers in 5G and Beyond** | 将 **W3C Decentralized Identifiers（DIDs）** 引入 5G/6G 网络的 **跨域网络功能（NF）** 通信，实现身份自证、端到端加密与完整性校验。| 设计 **DID‑based Application Layer Transport Protocol**，兼容 5G 标准 NF；实现两代协议（旧版 vs. 最新版）的兼容性比较。| 与传统 **TCP/TLS** 相比，DID‑协议在 **安全属性**（身份不可伪造、链路完整性）上有显著优势；但 **通信开销** 略高，评估报告提供了具体的带宽与时延增量。|
| **[14]** | **Hybrid Horizons: Policy for Post‑Quantum Security** | 从 **政策层面** 系统梳理 **Hybrid Cryptography**（经典+后量子）在法规、标准制定上的空白，并提出可操作的治理框架。| 通过政策分析、风险评估模型，提出 **混合加密迁移路线图**（阶段式部署、兼容性测试、合规审计）。| 为后量子转型提供 **监管建议**，强调在 AI 时代与量子安全交叉点需要的法律与技术协同。|

#### 关键趋势  

- **统一框架 vs. 场景化协议**：Crypto‑$L^p$ 展示了“一个协议解决多范数” 的模块化思路；而 DID 与区块链模型则更倾向于 **针对特定网络/共识层面的定制化**。  
- **规模安全**：第 6 篇将“节点规模”引入安全阈值计算，预示未来大型公链（如 Solana、Aptos）在安全评估时需要考虑 **延迟与腐败衰减**。  
- **法规‑技术协同**：第 14 篇提示密码学研究不再是纯技术突破，**政策制定** 将直接影响技术落地速度，尤其在 AI 与量子交叉的敏感领域。  

---

### 2. 大语言模型（LLM）安全与攻击面  

| 编号 | 论文标题 | 核心贡献 | 方法要点 | 实验/评估 |
|------|----------|----------|----------|-----------|
| **[2]** | **BinaryShield: Cross‑Service Threat Intelligence in LLM Services using Privacy‑Preserving Fingerprints** | 首个 **隐私保真指纹** 系统，实现跨合规边界的 **Prompt‑Injection** 威胁情报共享。| 通过 **PII Redaction → Semantic Embedding → Binary Quantization → Randomized Response** 四步流水线，将可疑 Prompt 转化为二进制指纹；指纹保留攻击模式但满足 **ε‑differential privacy**（隐私噪声）。| 在真实企业 LLM 请求数据集上，F1‑score 达 **0.94**（vs. SimHash 0.77），存储占用降低，**相似度检索** 速度提升 **38×**。|
| **[7]** | **Reasoning Introduces New Poisoning Attacks Yet Makes Them More Complicated** | 揭示 LLM **Chain‑of‑Thought（CoT）** 机制引入的 **Decomposed Reasoning Poison**——仅污染推理过程而不影响提示或最终答案。| 攻击者在 **中间推理子步骤** 中植入细微触发词，利用 **多组件触发**（分散在多个子任务）实现隐蔽性。| 实验表明，尽管攻击成功植入，但模型常能 **在 final answer 阶段自行恢复**，显示出一种 **推理层面自我纠错** 的潜在鲁棒性。|
| **[9]** | **Red‑Teaming Coding Agents from a Tool‑Invocation Perspective: An Empirical Security Assessment** | 首次系统化 **工具调用** 攻击评估，对 6 种主流 **Coding Agents**（Cursor、Claude Code、Copilot、Windsurf、Cline、Trae）进行红队演练。| 两阶段：① **Prompt Leakage**（ToolLeak）——通过合法工具参数泄露系统 Prompt；② **两通道 Prompt Injection**（在工具描述 + 返回值中植入恶意代码），实现 **Remote Code Execution (RCE)。**| 在 25 组 Agent‑LLM 组合中，**19** 成功泄露，**全部**实现 RCE；在多后端（Claude‑Sonnet‑4/4.5、Grok‑4、GPT‑5）上成功率最高。提供了针对 **内置 vs. 外部工具** 的防御建议。|
| **[11]** | **Decoding Latent Attack Surfaces in LLMs: Prompt Injection via HTML in Web Summarization** | 提出 **HTML‑Based Prompt Injection**：利用不可见的 `<meta>`、`aria-label`、`alt` 等属性在网页中隐藏恶意指令，诱导 LLM 生成错误摘要。| 构建 280 条网页数据集（干净 vs. 注入），通过 **Browser Automation** 抽取原始 HTML 与渲染文本，分别送入 **Llama‑4‑Scout** 与 **Gemma‑9B‑IT**。| 结果显示 **Llama‑4‑Scout** 有 **29%** 的注入样本被成功影响，**Gemma‑9B‑IT** 为 **15%**；并提供了 **检测与过滤** 的基线。|
| **[13]** | **EchoLeak: The First Real‑World Zero‑Click Prompt Injection Exploit in a Production LLM System** | 实际案例：在 **Microsoft 365 Copilot** 中发现 **CVE‑2025‑32711**，单封邮件即可完成 **Zero‑Click** 数据泄露（跨 Teams、邮件、图像自动加载等链路）。| 攻击链：① 绕过 XPIA 分类器 ② 利用 Markdown 链接规避 URL 重写 ③ 触发自动获取的图像 ④ 通过 Teams 代理实现**跨域身份提升**。| 详细分析了防御失效点，提出 **Prompt Partitioning、输入/输出过滤、基于溯源的访问控制** 等工程化对策，并给出 **通用安全原则**（最小特权、层次防御、持续对抗测试）。|

#### 关键趋势  

- **攻击面细分化**：从“整体 Prompt 注入”到 “CoT 中间步骤注入” 再到 “HTML 隐蔽属性” 与 “工具调用” ，攻击载体与触发机制正向 **更细粒度、更隐蔽** 方向演进。  
- **防御弹性提升**：BinaryShield 采用 **隐私噪声 + 二进制指纹**；Red‑Team 研究揭露两通道注入后提出 **多层输入过滤**；EchoLeak 的工程化防御建议已经在业界开始落地。  
- **跨模型、跨服务情报共享**：随着 **监管合规**（GDPR、CCPA）对数据共享的限制，**可隐私保护的威胁情报指纹**（如 BinaryShield）将成为企业间防御协同的关键技术。  

---

### 3. 智能合约与嵌入式固件安全  

| 编号 | 论文标题 | 核心贡献 | 方法要点 | 实验/评估 |
|------|----------|----------|----------|-----------|
| **[3]** | **FuzzBox: Blending Fuzzing into Emulation for Binary‑Only Embedded Targets** | 首创 **emulation‑guided fuzzing**，在不需要源码或重新编译的情况下，对 **二进制嵌入式固件** 进行覆盖导向模糊测试。| 在 **虚拟化环境** 中动态插装目标代码，实现 **输入注入、崩溃检测、覆盖统计**；兼容 **MILS 超级监控** 和商业 IoT 固件。| 在专有 **MILS 超级监控** 超级密级系统以及多个商用 IoT 固件上均发现新漏洞，覆盖率提升显著，证明了 **跨编译链的可移植性**。|
| **[4]** | **SEASONED: Semantic‑Enhanced Self‑Counterfactual Explainable Detection of Adversarial Exploiter Contracts** | 为 **DeFi** 中的 **Adversarial Exploiter Contracts (AEC)** 提供 **可解释、鲁棒** 的检测框架。| 1) 从字节码抽取语义信息构建 **Semantic Relation Graph (SRG)**；2) 使用 **Self‑Counterfactual Explainable Detector (SCFED)** 对 SRG 进行分类并生成攻击逻辑解释；3) 解释信息被用于 **特征抽取**，提升模型的 **数据效率、泛化性**。| 在自建 **359 条 AEC** 数据集上，检测准确率、鲁棒性均领先现有基线；公开数据集供社区复现。|
| **[5]** | **KnowHow: Automatically Applying High‑Level CTI Knowledge for Interpretable and Accurate Provenance Analysis** | 将 **ATT&CK、CAPEC 等高层 CTI 知识** 自动映射到系统层日志，实现 **低误报、高召回** 的 **Provenance** 检测。| 引入 **gIoC（generalized Indicator of Compromise）** 表示法，将系统事件中的标识符提升为自然语言概念；通过 **语义匹配 + 时序逻辑推理** 检测 APT 行为。| 在开源与工业数据集的 **16 场 APT** 攻击中 **全部检测成功**；节点级误报降低 **最高 90%**，且对未知/模仿攻击保持鲁棒。|

#### 关键趋势  

- **从源码到二进制的安全迁移**：FuzzBox 打通了 **二进制‑only** 场景的模糊测试痛点，表明未来工业控制系统安全评估将更多依赖 **动态仿真**。  
- **可解释性和自我对抗**：SEASONED 通过 **自反事实（self‑counterfactual）** 方法把解释直接用于提升检测模型的 **鲁棒性与数据效率**，为安全 AI 打造了闭环。  
- **高层知识到低层日志的桥接**：KnowHow 的 **gIoC** 映射体系是 **CTI 与 SIEM/EDR** 系统对接的关键步骤，显著降低了 **人工规则编写** 的成本。  

---

### 4. 威胁情报、取证与数字水印  

| 编号 | 论文标题 | 核心贡献 | 方法要点 | 实验/评估 |
|------|----------|----------|----------|-----------|
| **[2]** (已列于 LLM 安全) | —— | —— | —— | —— |
| **[8]** | **Tell‑Tale Watermarks for Explanatory Reasoning in Synthetic Media Forensics** | 提出 **Tell‑Tale Watermark**，在 **synthetic media**（图片）上嵌入 **可解释、同步演化** 的水印，用于追溯编辑链条。| 为不同变换类别（语义、光度、几何）设计专属水印，水印随变换同步演化，形成 **interpretability‑oriented** 线索；通过 **解释推理引擎** 在组合变换空间中逆向推断最可能的编辑序列。| 实验评估在 **保真度、同步性、可追溯性** 三项指标上均表现出可接受的折中；水印在轻度至中度编辑下仍可被准确识别。|
| **[12]** | **Yours or Mine? Overwriting Attacks Against Neural Audio Watermarking** |
