# 2025-08-12 · cs.CR · Part 1/1

> 论文数：19 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑08‑12 cs.CR（计算机安全）当日研究动态报告  

**报告目的**：基于当天 arXiv 上 19 篇论文的标题与摘要，系统梳理本日的研究热点、代表性工作、创新方法以及值得持续关注的趋势。报告全部采用中文撰写，专有名词、模型、数据集、方法名称均保留原英文形式，确保信息完整、真实、可追溯。  

---

## Ⅰ. 热点方向概览  

| 方向 | 关键问题 | 代表性论文 | 近期趋势 |
|------|----------|------------|----------|
| **AI 安全全景化与治理** | ① AI 技术在社会系统中的安全风险交叉复杂 ② 治理框架缺乏统一视角 | ① *AI Security Map* ③ *Never Compromise to Vulnerabilities* ④ *CIV* ⑤ *Attacks and Defenses Against LLM Fingerprinting* ⑥ *EditMF* | ‑ 从单一攻击/防御技术向 **整体图谱**、**治理三柱**（Intrinsic/Derivative Security、Social Ethics）演进；<br>‑ **可验证、可追溯的安全装置**（如 token‑level provenance）正快速落地；<br>‑ LLM 所有权与隐私的“指纹”技术成为新竞争点。 |
| **生成式 AI 在关键基础设施（电网、EMS）中的安全** | ① 智能电网协议（IEC61850/GOOSE）暴露的网络攻击面 ② 异常检测数据稀缺 ③ 多模态威胁感知 | ② *Generative AI for Critical Infrastructure in Smart Grids* ⑦ *Large Language Models for Power System Security* ⑧ *Load‑Altering Attacks Against Power Grids* | ‑ **生成式模型（GenAI）**被用于 **合成攻击流量**（AATM）和 **多模态异常检测**（SoM‑GI），提高检测的逼真度和覆盖面；<br>‑ 仿真平台（DIgSILENT PowerFactory、IEEE‑14‑Bus）与公开数据集（GB‑36）相结合，推动理论与实际的闭环验证。 |
| **勒索软件与对抗攻击的低层行为建模** | ① 双重敲诈（Double Extortion）导致数据泄露与勒索 ② 对抗样本通过微调行为特征逃逸检测 | ③ *Hypervisor‑based Double Extortion Ransomware Detection* ④ *Evasive Ransomware Attacks Using Low‑level Behavioral Adversarial Examples* | ‑ **超管层（hypervisor）**采集底层存储/内存与网络特征，配合 **Kitsune NIDS** 实现对数据泄露阶段的精准捕获；<br>‑ 通过 **微行为控制函数**（线程数、加密比率、延时）生成 **低层行为对抗样本**，揭示对手可在代码层面“调参”规避检测。 |
| **分布式/联邦入侵检测** | ① 跨组织/跨设备的 IDS 需要 **可迁移学习** ② 数据隐私与标签稀缺 | ⑨ *Developing a Transferable Federated Network Intrusion Detection System* | ‑ **CNN+Block‑Based Smart Aggregation (BBSA)** 与两步预处理提升 **跨数据集迁移** 能力；<br>‑ 代码开源（GitHub）促进实际部署与社区复现。 |
| **区块链可编辑、隐私与差分隐私聚类** | ① 不可变链条在合规、错误纠正场景受限 ② 聚类结果的隐私泄露风险 | ⑩ *Redactable Blockchains: An Overview* ⑪ *Approximate DBSCAN under Differential Privacy* | ‑ **可编辑区块链**通过 **Chameleon hash** 等密码技术实现 **可审计的删改**，在医疗、金融等监管场景具备落地前景；<br>‑ **DP‑DBSCAN** 提出 **span‑based** 隐私定义并给出线性时间算法，为数据可视化提供 **高效、可解释的差分隐私** 方案。 |
| **对抗字符攻击与信息泄露评估** | ① LLM 对特殊字符、Unicode 同形异义攻击极度脆弱 ② 加密图像信息泄漏缺少量化度量 | ⑬ *Special‑Character Adversarial Attacks on Open‑Source Language Model* ⑭ *Image selective encryption analysis using mutual information in CNN based embedding space* | ‑ **Unicode/ homoglyph/结构编码** 的字符扰动已能在几千次尝试中显著 **破解安全过滤**；<br>‑ 利用 **Mutual Information (MI) / MINE** 在 **CNN‑嵌入空间** 评估图像选择性加密的泄漏程度，为 **信息论安全** 提供可操作的度量工具。 |
| **Agentic AI 与网络监控的安全框架** | ① 将 LLM 与自主代理结合产生新攻击面（资源 DoS、记忆投毒） ② 跨节点协同的监控效率与安全 | ⑮ *Securing Agentic AI: Threat Modeling and Risk Analysis for Network Monitoring Agentic AI System* ⑯ *NetMoniAI: An Agentic AI Framework for Network Security & Monitoring* | ‑ **MAESTRO** 七层威胁模型用于系统化 **Agentic AI** 的风险评估；<br>‑ **NetMoniAI** 通过 **微代理 + 中央协调** 架构实现 **分布式实时检测**，展示了 **资源受限** 环境下的可扩展性。 |
| **跨境云数据传输的法律/技术合规** | ① 美国政府对云数据的隐私与安全审查 ② 跨境合规框架不足导致法律与技术冲突 | ⑰ *Case Studies: Effective Approaches for Navigating Cross‑Border Cloud Data Transfers Amid U.S. Government Privacy and Safety Concerns* | ‑ 从 **法律案例** 出发，提出 **技术+治理** 双重路径（加密、访问控制、审计日志）以满足 **多国监管** 要求，为 **云计算合规** 提供参考模型。 |

> **总体趋势**：  
> 1. **整体化安全视角**（AI Security Map、AI Governance）正取代碎片化的“攻击‑防御”对抗，强调 **技术、社会、法律的耦合**。  
> 2. **生成式 AI** 正从 “内容创作” 转向 “安全支撑”，既用于 **攻击流量合成**（AATM），也用于 **异常检测**（GenAI‑ADS、SoM‑GI）。  
> 3. **低层行为特征**（hypervisor、系统调用、微行为）与 **对抗样本生成** 成为绕过现有 AI 防御的主要手段。  
> 4. **可验证、可审计的安全机制**（CIV token‑level provenance、可编辑区块链、MAESTRO 多层模型）正在形成可落地的 **安全防护标准**。  
> 5. **跨域、跨组织协同**（联邦 IDS、Agentic AI、跨境云）在保证 **隐私** 与 **合规** 的前提下，逐步迈向实用化。

---

## Ⅱ. 代表性工作详解（逐篇）

### 1️⃣ AI 安全全景化与治理  

| 编号 | 题目 | 核心贡献 | 方法特点 | 适用场景 | 亮点/创新 |
|------|------|----------|----------|----------|-----------|
| 1 | **AI Security Map: Holistic Organization of AI Security Technologies and Impacts on Stakeholders** | 首次提出 **AI 安全全景图（AI security map）**，将 **信息系统层面（ISA）** 与 **外部影响层面（EIA）** 两大维度的技术、攻击、风险、负面影响统一组织。 | 通过系统化分类并标注每一要素对应的负面影响，帮助研究者快速定位因果链与防御对策。 | AI 研发、企业安全治理、政策制定 | ① 明确 **Stakeholder**（用户、企业、监管机构）受影响路径；② 提供 **开放问题** 与 **未来研究建议**，引导社区聚焦未被覆盖的风险。 |
| 6 | **Never Compromise to Vulnerabilities: A Comprehensive Survey on AI Governance** | 归纳 300+ 研究，构建 **AI 治理三柱框架**：Intrinsic Security、Derivative Security、Social Ethics。系统评估 **技术漏洞**（偏见、对抗性）与 **社会风险**（信息误导、信任缺失）。 | 综合 **技术评估基准**、**政策分析**，并提供 **开源知识库（Awesome‑AI‑SG）**。 | 研究机构、企业合规、政府监管 | ① 点出 **Generalization Gap** 与 **评估协议碎片化** 两大根本瓶颈；② 提出 **技术‑治理融合** 的研究议程。 |
| 13 | **Can AI Keep a Secret? Contextual Integrity Verification: A Provable Security Architecture for LLMs** | 在推理阶段为 **每个 token** 加上 **加密签名的来源标签**，并在 transformer 前软注意力层强制 **低信任 token 不影响高信任 token**（硬注意力掩码）。 | **零修改（no fine‑tuning）** 插件式实现，可直接在 Llama‑3‑8B、Mistral‑7B 上部署；性能下降 < 5%。 | LLM 在线服务、API 安全、企业内部模型保护 | ① 提供 **形式化的非干扰保证**；② 实现 **实用的低延迟补丁**（仅代码层面改动）。 |
| 11 | **Attacks and Defenses Against LLM Fingerprinting** | ① 利用 **强化学习** 自动挑选 3 条高信息量查询，实现比随机查询更高的指纹识别准确率；② 提供 **语义保持的输出过滤**（二次 LLM）以降低指纹成功率。 | 攻防均在 **黑盒** 场景下实现，兼顾 **实用性** 与 **输出质量**。 | LLM 产品服务、模型版权保护 | ① 展示 **少量查询即可实现指纹攻击** 的危害；② 提出 **可部署的防护层**（输出过滤），为业界提供即插即用的缓解方案。 |
| 8 | **EditMF: Drawing an Invisible Fingerprint for Your Large Language Models** | **Training‑free** 指纹嵌入：使用 **加密知识库** 中的 **三元组（author‑novel‑protagonist）** 作为隐形水印；通过 **因果追踪（causal tracing）** 定位影响层，执行 **零空间更新** 实现嵌入。 | 只需 **一次黑盒查询** 即可验证，几乎不影响模型性能，鲁棒性优于 **LoRA**、接近 **SFT**。 | LLM 商业化、版权争议 | ① 实现 **高隐蔽性+低计算开销**；② 提供 **开源实现** 与 **全面对比实验**。 |

**共性总结**  
- **系统化、可视化**：安全图谱与治理框架把技术细节与社会影响联系起来，帮助非技术决策者快速把握全貌。  
- **可验证的安全装置**：CIV、EditMF、指纹防御均在 **模型推理阶段** 添加 **不可篡改的安全标记**，形成 **可审计、可追溯** 的防护链。  
- **低成本、零训练**：EditMF、CIV 等方法不需要重新训练大型模型，降低了实际落地的门槛。  

**值得关注的趋势**  
1. **从“攻击‑防御个体”向“全景映射 + 治理制度”迁移**；AI 安全地图有望成为后续标准化安全评估的基准。  
2. **指纹与水印技术的攻防竞争** 将进一步推动 **模型版权** 与 **隐私** 的法律争议。  
3. **基于密码学的 token‑level 可信度**（CIV）可能成为 LLM 交互服务的 **强制安全层**，尤其在高风险行业（金融、医疗）具备直接商业价值。

---

### 2️⃣ 生成式 AI 在智能电网与能源管理系统（EMS）中的安全应用  

| 编号 | 题目 | 核心贡献 | 方法特点 | 实验/验证 | 亮点 |
|------|------|----------|----------|-----------|------|
| 2 | **Generative AI for Critical Infrastructure in Smart Grids: A Unified Framework for Synthetic Data Generation and Anomaly Detection** | 提出 **Advanced Adversarial Traffic Mutation (AATM)** 生成符合 IEC 61850/GOOSE 协议的 **合成攻击流量**，解决真实攻击数据稀缺；基于 **Task‑oriented Dialogue (ToD)** 的 GenAI‑ADS 与传统 ML‑ADS 对比，取得显著提升。 | ① 协议层面的 **语法约束** 保证数据合法；② 生成 **零日攻击** 场景；③ 结合 **对话式任务模型** 改进异常检测。 | 在公开的 **GOOSE 消息数据集** 上与多种 ML‑ADS 基准比较，指标均优于传统方案。 | 首次将 **生成式对抗流量** 与 **对话式任务** 融合用于电网安全。 |
| 16 | **Large Language Models for Power System Security: A Novel Multi‑Modal Approach for Anomaly Detection in Energy Management Systems** | 将 **GenAI** 引入 **EMS** 的异常检测，提出 **Set‑of‑Mark Generative Intelligence (SoM‑GI)**：① 数值异常检测（传统），② 视觉标记（
