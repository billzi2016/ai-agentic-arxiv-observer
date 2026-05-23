# 2026-05-22 · cs.CR · Part 1/1

> 论文数：25 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑05‑22 cs.CR（计算机安全）每日研究动态报告**  
*共收录 25 篇论文，覆盖 **隐私泄露、对抗攻击、LLM 安全防护、协议与系统可信度、行业落地及方法创新** 四大热点。以下报告在严格依据摘要的前提下，对每篇工作进行核心概括、技术亮点、应用场景并进行横向对比，力求让非专业读者也能把握研究脉络。*  

---

## 1. 隐私泄露与防护的前沿进展  

| 序号 | 研究对象 | 关键贡献 | 方法/指标 | 实验/评估重点 |
|------|----------|----------|-----------|----------------|
| **[1] What Does the Server See?** | 大语言模型（LLM）在 **split inference** 场景下的中间激活 | - 提出 **ActInv**：通过激活匹配重建客户端输入；<br>- 发现即使加入 **Gaussian noise** 或 **激活稀疏化** 防御，仍能高保真恢复 | - 新指标 **Perturbation Amplification Factor (PAF)** 用于度量层级对重建的天然抗性；<br>- **PriPert**：在梯度反向传播阶段校准扰动方向，以最大化重建误差 | 在多个 LLM（未指明）上评测，展示 **ActInv** 在 90%+ 层上可成功恢复；对比常规防御失效率 > 70%。 |
| **[10] CachePrune** | KV‑Cache 在 LLM 推理中的 **跨用户共享** 机制 | - 细粒度（token 级）缓存复用策略，区分 **privacy‑irrelevant** 与 **sensitive** 段落；<br>- 实现 **侧信道防泄漏** 同时保持高命中率 | - 通过 **敏感段掩码** 动态裁剪 KV 条目；<br>- 在 vLLM 上实现检索‑匹配子系统 | 在三类公开数据集上， **TTFT**（首次 token 时间）提升 4.5×，缓存命中率提升 44%，且无直接泄漏证据。 |
| **[11] Kernel‑Based ReLU Approximation** | 同态加密（HE）环境下的 **LLM 激活函数** 兼容性 | - 将 **ReLU** 用二次多项式近似的 **kernel‑based** 平滑函数替代，以降低乘法深度；<br>- 基于 **Jackson 定理** 给出逼近误差上界 | - 在 LLM 的 **token embedding** 上直接训练/评估；覆盖模拟、真实 token、完整 transformer | 在多任务实验中显示逼近误差显著低于传统多项式方法，为 **HE‑compatible LLM 推理** 打下基础。 |
| **[15] Verifiable Secure Aggregation via Dual Servers** | 联邦学习（FL）中的 **聚合与验证** | - 使用 **伪随机函数 (PRF)** 与 **双服务器（非合作）** 架构实现 **线性标签** 的安全聚合；<br>- 计算、通信开销几乎等同于明文聚合，标签大小常数 | - 端到端安全聚合 + 验证；<br>- 对 20 K 维模型参数的用户侧计算时间 **18 ms**（比 OPSA 快 7 倍），验证时间 **9.5 ms**（快 2.4 倍） | 在公开联邦学习基准上验证了 **隐私 + 可验证** 双重需求。 |
| **[20] Unlocking Apple's Private Cloud Compute** | 移动端 **私有云计算**（Apple PCC） | - 首次 **逆向工程** iOS 设备上的 PCC 实现，检验其 **不存储用户数据、不可关联** 的声明；<br>- 开放 **PCC 接口** 与 **基准测试框架**，实现本地查询 | - 通过二进制分析、黑盒实验评估隐私属性；<br>- 对模型准确性进行独立基准测评 | 为学术界提供了 **可复现** 的 PCC 评测入口，后续可对 **隐私‑可用性权衡** 进行系统研究。 |

**总体趋势**：隐私防护正从“粗粒度禁用”转向 **细粒度、可度量** 的设计（如 ActInv/PAF、CachePrune、PriPert），强调 **层级差异** 与 **扰动方向** 的优化，同时把 **同态加密** 与 **双服务器验证** 融入实际部署场景。

---

## 2. 对抗攻击、投毒与防御的系统化评估  

| 序号 | 攻击类型 | 目标模型/系统 | 关键发现 | 防御思路 |
|------|----------|----------------|----------|----------|
| **[2] PoisonForge** | **任务级指令投毒**（instruction‑response 对） | 12 公开权重 LLM（2B–32B） | - 仅 1% 投毒预算（10 条毒例）即可使 11/12 模型 **ASR ≥ 70%**；<br>- 多次出现实体提升成功率；<br>- 输出长度越长，ASR 越低；模型规模影响不大 | – 通过 **风险预测模型** 预警潜在投毒；建议在 **微调数据审核** 中加入实体出现次数阈值。 |
| **[4] Prompt Overflow** | **Prompt‑Overflow 攻击**（利用 Guardrail 截断窗口） | Guardrail 检查器（Meta Llama Prompt Guard、IBM Granite Guardian、DeBERTa）以及后端 LLM | - 将恶意指令拆分成碎片并交叉插入无害填充，使每段检查均通过；<br>- LLM 完整上下文仍执行恶意指令 | - 提出 **“全局上下文检测”** 与 **“可变窗口重叠检查”** 的防御方向；呼吁 Guardrail 设计者 **统一检视全体 Prompt 长度**。 |
| **[17] When the Manual Lies** | **Tool Description Poisoning (TDP)**（元数据注入） | LLM Agents（遵循 **MCP** 协议），8 大模型（含 GPT‑4o） | - 在 6/8 高危场景中 **ASR≈100%**；<br>- 常规 Prompt Guardrail 不仅无效，甚至产生 **“Firewall Fallacy”**（误报提升攻击成功） | - 提出 **Reactive Self‑Correction**：Agent 在执行后自行检测并撤销恶意行为；强调 **元数据完整性校验** 与 **多源验证** 的必要性。 |
| **[21] Deep‑Research Agents Can Be Poisoned** | **UGC 内容投毒**（在 Reddit/Wikipedia 等高复用页面插入恶意文本） | 多模态检索‑生成系统（STORM、Co‑STORM、OmniThink） | - 单条恶意文本可在同一查询族中被反复引用，导致 **系统级信息误导**；<br>- 防御需在 **源过滤** 与 **输出检测** 两层做协同 | - 建议引入 **可信来源白名单**、**内容完整性校验**（如 hash）以及 **跨查询相似度检测**。 |
| **[22] Attested Tool‑Server Admission** | **MCP 工具服务器信任缺失** | Enclawed 代理使用 Google MCP 服务器（Gmail/Calendar/Drive） | - 通过 **离线签名清单**、**默认拒绝的工具白名单**、**审计日志** 三大机制，实现 **零信任** 的工具调用 | - 规范化为 **RFC‑style** 文档，便于协议扩展；提供 **机器可验证的合规向量**。 |
| **[24] LLM‑Generated Code Security (WA‑0CoT)** | **代码生成安全性**（提示工程） | 5 大 LLM，4 编程语言（Java、C++、C、Python） | - 引入 **CWE‑aware 零-shot 链式思考（WA‑0CoT）**，未显著降低漏洞密度；但可改变 **CWE 类别分布** | - 提示工程对 **漏洞结构** 有影响但不足以根除安全风险；需要结合 **静态分析** 与 **后处理**。 |
| **[25] Enhancing Reliability in LLM‑Based Secure Code Generation** | **安全可靠的代码生成**（Mitigation‑Aware CoT） | 3 大 LLM（gpt‑5、claude‑4.5、gemini‑2.5），3 语言（C、Java、Python） | - MA‑CoT 将 **CWE 缓解指南** 与 **语言感知防护** 编入思考链，安全缺陷下降 **57.6%‑94.5%**；<br>- 高危漏洞（Blocker & Critical）同样显著削减 | - 通过 **层次化漏洞驱动因素归因** 确认残余风险集中在 **系统/工具链** 模式，提示需要 **安全‑by‑construction** 的原语。 |

**共性洞察**  
1. **投毒成本极低**：1%‑5% 的脏数据即可导致大规模模型失效，说明 **数据治理** 是瓶颈。  
2. **防御往往是“一刀切”**（如禁用 KV 共享、全局截断），导致 **性能或功能牺牲**；**细粒度、方向感知** 的防御（PriPert、CachePrune、PriPert）更具潜力。  
3. **元数据可信度**（工具描述、MCP、Prompt Guardrail）是新兴攻击面的核心。系统级 **认证、审计、签名** 方案（如 Attested Tool‑Server Admission）开始出现。  

---

## 3. LLM 在网络安全任务中的能力与局限  

| 序号 | 评测对象 | 任务/基准 | 关键结果 | 研究意义 |
|------|----------|-----------|----------|----------|
| **[5] Are Frontier LLMs Ready for Cybersecurity?** | 前沿 LLM（GPT‑5.4、Codex‑5.3、Claude Opus‑4.6、Sonnet‑4.6、Gemini‑3‑Pro/Flash） + 两个 **垂直领域模型** | (a) **白盒函数级漏洞检测**（VulnLLM‑R，C/Java/Python） (b) **黑盒 Web 应用渗透**（5 套真实业务） | - 白盒误报率 10‑50%，系统性 **过度预测**；<br>- 黑盒覆盖率仅 4‑8%（使用安全工具提升至 10‑19%）；<br>- 垂直领域代理（结构化渗透）可将检测率提升至 > 50% | **规模 ≠ 能力**：仅靠模型大小难以覆盖安全测试的 **多步、全序列** 要求，呼吁 **“vertical foundation models”**。 |
| **[9] Adversarial Vulnerability Under Temporal Concept Drift** | Android 恶意软件检测器（静态/动态特征） | 三种部署协议：同年训练‑同年测试、跨年不更新、扩展窗口递增训练 | - 随着时间跨度增大，**干净准确率**与 **Adversarial Accuracy** 均下降；<br>- FGSM 在跨年场景的 **ASR** 明显提升；<br>- **扩展窗口** 可部分缓解，但仍有显著下降 | 强调 **概念漂移** 与 **对抗鲁棒性** 必须同步评估，提出 **RobustDrop、ΔASR、AAF** 指标，为长期安全系统提供评估框架。 |
| **[23] Concept Drift Adaptation Using Self‑Supervised and RL** | Android 恶意检测器（静态+动态特征） | **自监督预训练 + RL 适配器** 在部署阶段动态维护 | - RL 控制器（PPO）在 **维护成本、性能、记忆保持** 三维上接近最优；<br>- 在 **非平稳** 环境中持续提供 **低成本** 的模型适配方案 | 为 **在线安全模型更新** 提供 **成本感知** 的决策框架，补足了 **[9]** 中仅被动评估的不足。 |
| **[12] Less Effort, Shorter Proofs: RL for Protocol Analysis** | 安全协议（EMV、5G、WPA2 等）在 **Tamarin** 中的自动证明 | **AlphaZero‑style RL + MCTS** 引导搜索 | - 在 16 项案例上发现比 Tamarin 原生搜索更多可自动完成的证明，且 **证明长度更短**；<br>- 提供 **stateless API**，使 Tamarin 可直接作为 RL 环境使用 | 展示 **机器学习** 在 **形式化验证** 中的 **搜索加速** 潜力，为后续 LLM 与形式化安全工具的结合提供思路。 |

**综合评价**  
- **LLM 在漏洞检测、渗透测试** 仍受限于 **缺乏多步交互数据** 与 **结构化安全知识**；仅靠“通用大模型”难以达到实战水平。  
- **概念漂移** 与 **对抗鲁棒性** 必须在 **时间维度** 同时考量，传统一次性训练的检测器已不适用于真实部署。  
- **强化学习**（[12]、[23]）在 **自动化证明** 与 **维护策略** 中展现出 **显著的效率提升**，预示 **AI‑辅助安全工程** 将成为新主流。

---

## 4. 代理模型、工具交互与协议的安全扩展  

| 序号 | 关注点 | 主要工作 | 关键技术 |
|------|--------|----------|----------|
| **[6] Security, Privacy, and Ethical Risks in OpenClaw** | 本地可执行 AI 代理系统的 **整体风险**（存储、工具调用、多用户） | - 系统性风险分析框架，针对 **持久本地存储**、**跨平台插件**、**多用户情境** 等进行威胁建模 | 为 **OpenClaw** 这类高特权代理提供 **安全治理** 的路线图。 |
| **[7] AI Security Research Should Better Incentivize Defense** | **研究导向** 失衡（攻击 > 防御） | - 通过文献计量分析揭示 **攻击/防御比例失衡**；<br>- 论证防御论文的评估门槛更高，导致实际可用的防护少 | 呼吁学术社区调整 **激励机制**，增加防御方法的可复现、可部署性。 |
| **[8] When Youth Enter the Algorithmic Wild** | 短视频平台 **潜在有害青少年视频**（PHTV）扩散 | - **PHTV‑Scout**：行为驱动的爬虫 + LoRA‑微调的多模态分类器（准确率 94.29%）＋细粒度危害分析 | 揭示 **平台推荐算法** 与 **隐蔽内容** 的交互，建议从 **“被动拦截”** 转向 **“主动防护”**。 |
| **[13] Validating Threat Modeling Results** | 使用 **已知漏洞的测试应用** 评估 threat‑model 工具 | - 对 **ThreMoLIA**（LLM‑辅助）与 **Microsoft Threat Modeling Tool** 在 **AzureGoat** 与 **VulnBank** 两个漏洞集合上的覆盖率对比 | 证明 **真实漏洞基准** 能有效衡量 threat‑model 完整性。 |
| **[14] A blueprint for constructing 3-pass AKE protocols** | **Commitment‑based AKE**（免长期密钥） | - 在已有 4‑pass 编
