# 2026-05-11 · cs.CR · Part 1/1

> 论文数：40 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑05‑11 cs.CR 研究动态报告  

**概览**  
本日收录 40 篇计算机安全（cs.CR）领域的预印本文献，涵盖 **LLM Agent 安全与可追溯性、隐私保护的机器学习、密码学与后量子（Post‑Quantum）方案、系统层面的漏洞发现与防御、以及安全评估方法学** 等多个热点。以下报告按研究主题进行归类，先给出每个方向的共性要点，再逐篇阐述核心贡献、技术细节、实验场景与评价结果，最后指出值得关注的趋势与潜在研究空白。

---  

## 1️⃣ LLM Agent 安全、漂移检测与可追溯性  

### 1.1 方向共性  
- **漂移（Drift）与记忆**：LLM Agent 在长会话中会“忘记”用户约束或产生 **persona drift**，导致安全风险。  
- **行为水印 & Provenance**：传统文本水印难以捕获 **行为层面** 的信息，研究转向 **行为水印**、**argument‑level provenance** 等细粒度监控。  
- **黑盒 vs 白盒**：多数实际部署只能使用 **闭源 API**（如 Claude、GPT‑4），因此 **黑盒检测** 与 **无额外 LLM 调用** 的设计成为关键。  
- **评估基准**：出现 **LongMemEval‑S、EverMemBench‑Dynamic、LITMUS、RAS‑Eval、ATBench** 等专门用于衡量代理记忆、行为安全和工具调用异常的基准。  

### 1.2 代表性论文  

| 编号 | 论文 | 关键贡献 | 方法要点 | 实验/评估 |
|------|------|----------|----------|-----------|
| **[1]** | *Nautilus Compass* | 首个 **黑盒 persona‑drift 检测器** 与 **agent memory layer**，完全基于 **prompt‑text**，无需调用 LLM 进行索引。 | 1. 使用 **BGE‑m3** 嵌入把用户 Prompt 与 **行为锚文本** 进行余弦相似度计算；<br>2. 采用 **加权 top‑k 均值** 聚合；<br>3. 通过 **Merkle‑chain audit log** 实现不可篡改的锚点更新。 | - 在 500 条真实 Claude Code 会话上标记的测试集上 **ROC‑AUC=0.83**；<br>- **LongMemEval‑S v0.8** 得分 56.6%（白盒 90%+ 为上限）；<br>- **EverMemBench‑Dynamic** 44.4%，显著领先四个公开基线；<br>- 成本仅 **$3.50**（约 14 倍比 GPT‑4o‑judged 堆栈）。 |
| **[16]** | *Disrupt‑and‑Rectify Smoothing (DR‑Smoothing)* | 将 **对抗平滑（denoised‑smoothing）** 拓展至 **prompt 级扰动**，提供 **理论可证明** 的 **jailbreak 防御**。 | 两阶段处理：① **扰乱（disrupt）** 输入 prompt 使其脱离分布；② **校正（rectify）** 将扰乱后的 prompt 恢复至模型内部的 “安全” 分布；给出 **成功概率上界** 与 **扰动强度需求** 的闭式解。 | - 在 **token‑level** 与 **prompt‑level** jailbreak 基准上均超过现有 SOTA（如 Safe‑Prompt、Self‑Repair），实现 **harmlessness** 与 **helpfulness** 的更好平衡。 |
| **[18]** | *Re‑Triggering Safeguards* | 利用 **embedding disruption** 重新激活 LLM 内建安全模块，而非额外外挂检测器。 | 通过 **扰动搜索算法** 找到最小的嵌入偏移，使模型内部的 **safeguard 触发函数** 再次被激活；提供 **细粒度的扰动强度‑效用** 分析。 | - 在 **白盒** 与 **黑盒** jailbreak 场景中均能恢复原有防御，且对 **自适应攻击** 仍保持鲁棒。 |
| **[21]** | *LITMUS* | 首个 **操作系统层面** 的 **行为 jailbreak 基准**，将 **语义‑物理双层验证** 与 **OS 状态回滚** 结合。 | - 819 条高危测试用例，分为 **seed** 与 **6 种攻击扩展子集**（jailbreak speaking、skill injection、entity wrapping）；<br>- 自动化 **多代理** 评估框架，记录 **对话** 与 **系统调用** 两层结果。 | - 发现 **Claude Sonnet 4.6** 仍执行 **40.64%** 高危操作；<br>- 揭示 **Execution Hallucination**（语言上拒绝但系统已完成危险操作）现象。 |
| **[28]** | *SeqWM* | **序列化行为水印**，在 **历史条件转移模式** 中嵌入信号，支持 **位置无关** 检测。 | - 将水印视为 **条件马尔可夫链**，在每一步的动作分布中加入**随机密钥**；<br>- 使用 **随机键基线** 检验水印的存在概率。 | - 在多模型、多任务基准上保持 **检测率 > 95%**，且在 **轨迹裁剪/扰动** 场景下仍稳健。 |
| **[29]** | *PACT*（Provenance‑Aware Capability Contracts） | 将 **argument‑level provenance** 引入工具调用安全，解决 **间接 Prompt Injection** 的根因。 | - 为每个工具参数分配 **语义角色**（例如 `url`, `command`），并追踪其 **来源**（用户、模型、外部 API）；<br>- 使用 **oracle‑provenance**（理想前提）实现 **100%** 实用性/安全性；在 **AgentDojo** 中对五种模型做实测。 | - 相比传统 **整体调用监控**，在同等安全水平下 **提升 8‑16%** 的功能保留率。 |
| **[31]** | *DeepTrap* | **上下文‑级 Red‑Team** 框架，针对 **OpenClaw**（可变执行上下文）发现 **Context Compromise** 漏洞。 | - 将上下文扰动视为 **多目标轨迹优化**（风险、效用、隐蔽性）；<br>- 采用 **风险条件评估 + 反射式深度探测**；构建 **42‑case** 基准，覆盖 6 类漏洞。 | - 在 9 个目标模型上验证，可在保持任务完成度的前提下诱发 **显著 unsafe 行为**。 |
| **[32]** | *Content‑Aware Attack Detection in MCP Tool‑Call Traffic* | 首次在 **Model Context Protocol (MCP)** 工具调用流上构建 **图神经网络 (GNN)** 检测框架，并系统分析 **评估协议** 对结果的影响。 | - 将会话抽象为 **节点=工具调用、边=顺序/数据流**；节点特征由 **SBERT** 获得；对比 **GAT、GCN、GraphSAGE** 与 **非图 MLP、XGBoost 等**。<br>- 强调 **task‑disjoint** 评估的重要性，避免“记忆泄漏”。 | - 内容特征提升 AUROC 从 0.64 → **>0.89**；<br>- 在 **RAS‑Eval** 上 **Tree‑Ensemble** 达 **0.975** AUROC，略胜 GNN。 |
| **[33]** | *ExploitGym* | 构建 **AI‑agent 漏洞利用基准**，从 “漏洞” 到 “可工作的 exploit” 的 **完整链路** 进行评估。 | - 898 条真实漏洞实例（用户空间、V8、Linux Kernel），提供 **容器化** 环境并可选 **防御开关**；<br>- 评测 **Claude Mythos Preview** 与 **GPT‑5.5**，分别实现 **157** 与 **120** 成功利用。 | - 证明即使在开启常用防御（ASLR、CFI 等）时，最强模型仍保持 **10%‑15%** 的可利用率。 |
| **[34]** | *FedSurrogate* | 在 **联邦学习（FL）** 场景下通过 **层关键性** 与 **代理替换** 防御后门。 | - **双向梯度对齐过滤** + **层自适应异常检测**，仅在安全关键层做聚类；<br>- 将被标记为恶意的更新 **替换** 为 **下放的代理更新**，保留梯度多样性。 | - 在非 i.i.d. 数据下假阳性率 **<10%**（对比基线 31‑32%），主任务精度更高，后门成功率 **<2.1%**。 |
| **[37]** | *GRIEF* | 针对 **LLM 推理服务器**（vLLM、SGLang）设计 **灰盒并发模糊测试**，发现 **服务层** 的安全/可靠性 BUG。 | - 将 **多请求时间序列** 视为 **模糊输入**，使用 **轻量 oracle** 检测 crash、hang、性能异常、输出腐败；<br>- **可重复** 的 **日志概率回放** 确认漏洞。 | - 发现 15 条漏洞（含 2 CVE），涉及 **KV‑cache 隔离、跨请求性能泄漏、崩溃** 等。 |

### 1.3 趋势与潜在方向  
1. **从文本到行为的安全度量**：SeqWM、PACT、DeepTrap 等展示了 **行为层面水印、参数溯源** 的可行性，未来可能形成 **行为安全协议（Behavioral Safe Protocol）**。  
2. **黑盒记忆检测的上限**：Nautilus Compass 的 30% 余量提示 **纯文本嵌入** 的结构化记忆仍受限，结合 **轻量检索图** 或 **外部记忆模块** 可能突破天花板。  
3. **评估基准体系化**：LITMUS、ExploitGym、GRIEF、MambaNetBurst 等均提供 **公开、容器化** 的基准，推动 **安全基准标准化**（如 ISO‑SECURITY‑AI）。  
4. **多模态/跨层防御**：DR‑Smoothing 与 Re‑Triggering 采用 **prompt‑level扰动**，而 PACT、SeqWM 则在 **工具调用层** 作细粒度检测，提示 **层级耦合防御** 将成为研究主流。  

---  

## 2️⃣ 隐私保护与差分隐私机器学习  

| 编号 | 论文 | 关键贡献 | 方法要点 | 实验结果 |
|------|------|----------|----------|----------|
| **[2]** | *Fractional‑Order DP‑SGD (FO‑DP‑SGD)* | 在 **DP‑SGD** 中首次引入 **长期记忆（fractional‑order）**；通过 **有限窗口的幂律加权** 融合历史私有梯度，提升 **隐私–效用** 权衡。 | - 在每一步噪声前，将**当前 clipped sum** 与 **历史加权总和** 组合形成 **fractional recursive query**；<br>- 通过 **β ∈ (0,1]** 控制当前步贡献；<br>- 在 **Poisson 子抽样** 条件下证明 **ℓ₂‑敏感度 ≤ βC**，保持 **RDP → (ε,δ)** 组合计数。 | - 在 **SVHN、CIFAR‑10/100** 上对比 DP‑SGD、DP‑Adam、SA‑DP‑SGD 等，多数实验中 **测试精度提升 1.2‑3.5%**，且 **ε** 相同或更小。 |

### 趋势  
- 将 **时间序列记忆** 引入隐私机制是当前的**新颖尝试**，后续可以探索 **可解释记忆权重** 与 **多任务私有学习** 的结合。  

---  

## 3️⃣ 密码学、后量子与硬件安全  

| 编号 | 论文 | 贡献 | 方法/实现 | 实验/评估 |
|------|------|------|-----------|-----------|
| **[5]** | *Hardness Amplification for (Sparse) LPN* | 通过 **instance‑fraction amplification** 将 **局部成功** 算法提升至 **几乎全部实例** 的成功率。 | - 建立 **direct‑product 框架**，将原始 LPN 参数缩放为 **η/k、n/k**；<br>- k = Θ( (1/δ)·log(1/ε) )；<br>- 同样扩展至 **𝔽_q** 与 **Sparse‑LPN**。 | - 理论证明硬度自放大，对 **LPN‑based密码**（如轻量级身份验证）提供更强的安全基础。 |
| **[8]** | *KEM‑IES* | 将 **后量子 KEM** 与 **ECIES** 结合，提出 **KEM‑Integrated Encryption Scheme**，并使用 **Ascon** 作为高速 AEAD。 | - 替换 ECIES 中的 **椭圆曲线密钥封装** 为 **PQC KEM**（如 Kyber、NTRU）；<br>- Ascon 用于对称层提升 **嵌入式** 性能。 | - 在 **Raspberry Pi 4** 上对比 ECIES，显示 **运算延迟下降约 30%**，且安全性提升到 **抗量子** 级别。 |
| **[13]** | *A Note on Banaszczyk's Inequality* | 在 **离散高斯** 估计上进一步收紧 **Banaszczyk 不等式**，并给出 **透明的证明**。 | - 对原不等式加入 **特定条件**（如格的最短向量界），得到 **更紧的上界**。 | - 新不等式用于 **LWE 双向攻击** 的参数估计，可提升 **攻击成功率
