# 2025-12-29 · cs.CR · Part 1/1

> 论文数：17 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2025‑12‑29 cs.CR 研究动态报告  
**数据来源**：本日 arXiv cs.CR 板块共收录 17 篇论文（标题 + 摘要）。本报告严格依据摘要撰写，杜绝任何凭空推断。所有模型、数据集、技术名词均保留原英文表记，以便专业读者辨识。

---

### Ⅰ 热点方向概览

| 方向 | 涉及论文 | 主要驱动因素 |
|------|----------|--------------|
| **AI/LLM 安全与防御** | 2、4、6、8、10、14 | 大语言模型（LLM）在金融、医疗、关键基础设施中的广泛部署，带来 **提示注入、越狱、过生成、对抗扰动** 等新型攻击；安全研究转向 **多模态、跨工具链、自动化威胁图谱** 等系统化防御。 |
| **零信任与治理驱动的系统安全** | 1、12 | 金融监管、云原生多集群部署的合规需求促使 **Zero‑Trust、意图驱动的治理、影响度量** 成为设计核心。 |
| **联邦学习与隐私合规（‘被遗忘权’）** | 3 | 隐私法规（GDPR 等）推动 **Vertical Federated Learning（VFL）** 环境下的 **样本/标签删除** 研究，需在跨方特征共享的前提下保持模型效能。 |
| **硬件/后硅安全** | 7、15 | 传统软硬件边界模糊，**微码级模糊测试** 与 **功耗侧信道** 成为发现高危硬件缺陷的关键手段。 |
| **边缘/IoT 经济性防御** | 17 | 资源受限的 Edge/IoT 设备难以部署高成本检测系统，**Economic Denial Security（EDS）** 通过“让攻击成本呈指数级增长”实现 **检测独立** 防护。 |
| **加密存储与可审计协议** | 5、9 | 云数据泄露、身份隐私需求促使 **属性基加密（ABE）+功能流密码**、**短暂中介+秩亏矩阵幂函数（RDMPF）** 等可审计、可销毁的加密方案。 |
| **新兴业务场景的身份认证** | 13、16 | **无人机递送** 与 **视觉化垃圾邮件** 通过 **生物特征/视觉特征** 实现无需额外硬件的安全验证。 |
| **系统性综述** | 15 | 对 **功率侧信道攻击** 的全景梳理，为后续防御技术提供研究基线。 |

> **整体趋势**：安全研究正从“检测‑响应”向 **“结构化安全架构 + 经济/法规驱动 + 多模态防御”** 迁移，尤其在 AI 体系、云/金融合规以及资源受限的边缘场景中表现突出。

---

### Ⅱ 代表性工作细分与对比  

#### 1. AI/LLM 安全与防御  

| 论文 | 核心贡献 | 方法亮点 | 评估对象/实验 |
|------|----------|----------|----------------|
| **[2] Multi‑Agent Framework for Threat Mitigation and Resilience in AI‑Based Systems** | 首次构建面向 **Foundation Model、Multimodal、RAG** 系统的 **全生命周期威胁图谱**；从 MITRE ATLAS、AI Incident DB 等抽取 **93 条威胁**，并通过 **多代理 RAG（ChatGPT‑4o）** 自动化构建本体驱动的 **TTP‑Vul‑Stage** 图。 | - 多源情报融合<br>- 采用大语言模型（temp 0.4）进行 300+ 篇文献的自动抽取<br>- 发现 **未公开的商业 LLM API 模型窃取、参数记忆泄漏** 等新威胁 | 854 个 GitHub/Python 代码库的依赖分析；漏洞聚类展示库补丁传播不足的风险。 |
| **[4] EquaCode: A Multi‑Strategy Jailbreak Approach for Large Language Models via Equation Solving and Code Completion** | 将 **数学方程求解 + 代码补全** 跨域任务包装为恶意指令，实现 **一次查询即成功** 的高效越狱；在 **GPT 系列** 与 **3 种 SOTA LLM** 上平均成功率 **91.19 % → 98.65 %**。 | - 双模块协同：方程模块生成数学约束，代码模块强迫模型执行计算；<br>- 通过 **跨域复杂任务** 抑制安全约束的激活。 | 单查询攻击实验，比较单一数学或代码模块的性能，展示协同效应。 |
| **[6] RobustMask: Certified Robustness against Adversarial Neural Ranking Attack via Randomized Masking** | 为 **神经排序模型**（尤其在 **RAG** 场景）提供 **随机掩码平滑** 机制，给出 **Top‑K** 级别的 **可认证鲁棒性**（对 30% 内容扰动仍保证 20%+ 位置安全）。 | - 融合 **预训练语言模型的上下文预测** 与 **随机化掩码**；<br>- 基于 **对偶统计分析** 进行理论证明。 | 在公开检索基准上评估，证实对 20%+ 的候选文档实现认证。 |
| **[8] Agentic AI for Autonomous Defense in Software Supply Chain Security** | 将 **LLM + RL + 多代理协同**（LangChain/LangGraph）引入软件供应链防御，实现 **主动漏洞发现&自适应修复**，并通过 **区块链安全账本** 记录每一次决策。 | - **Model Context Protocol (MCP)** 让 AI 直接与 CI/CD（GitHub Actions、Jenkins）交互；<br>- RL 用于平衡安全收益与构建开销，LLM 用于语义漏洞分析与解释。 | 在模拟与真实 CI/CD 环境中对 **注入攻击、反序列化、访问控制违规、配置错误** 进行实验，较基线提升检测准确率并缩短缓解延迟。 |
| **[10] Toward Trustworthy Agentic AI: A Multimodal Framework for Preventing Prompt Injection Attacks** | 提出 **跨代理多模态 Provenance‑Aware 防御框架**：文本、视觉、元数据全部经过 **Sanitizer** 与 **Validator**，并由 **Provenance Ledger** 追踪信任等级。 | - 三类独立防护（Text Sanitizer、Visual Sanitizer、Output Validator）<br>- 采用 **元数据可信度评分** 控制信息流向。 | 实验显示 **多模态注入检测率显著提升，跨代理信任泄漏显著降低**。 |
| **[14] Prompt‑Induced Over‑Generation as Denial‑of‑Service: A Black‑Box Attack‑Side Benchmark** | 首个 **黑盒查询‑仅** 的 **DoS 级别 Over‑Generation** 基准；实现 **EOGen**（进化搜索）和 **RL‑GOAL**（目标长度强化学习）两类攻击，并用 **Over‑Generation Factor (OGF)** 衡量危害。 | - **EOGen**：基于进化算法搜索抑制 EOS 的短前缀；<br>- **RL‑GOAL**：训练生成器直接控制输出长度；<br>- 定义 OGF、Stall、Latency 三维评价指标。 | 对 **Phi‑3** 与其他模型发起攻击，RL‑GOAL 实现 OGF≈2.7（成功率 64%），显著提升 DoS 效果。 |

**共性与差异**  
- **共性**：均围绕 **LLM / RAG** 的安全弱点展开，强调 **自动化、跨域或跨模态** 的攻击/防御路径；实验均采用 **公开模型** 与 **真实系统（CI/CD、检索引擎）**进行评估。  
- **差异**：  
  - 论文 2 侧重 **威胁建模与情报图谱**，提供行业级 **TTP‑Vul‑Stage** 可视化；  
  - 论文 4/14 则关注 **攻击方法的创新与测量**（方程+代码 vs 进化/强化学习），强调 **单查询高效性** 与 **DoS 规模**；  
  - 论文 6/10/8 引入 **防御层面**：随机化平滑、跨模态清洗、代理自适应修复，分别对应 **对抗鲁棒、提示注入、供应链** 三大风险场景。  

#### 2. 零信任与治理驱动的系统安全  

| 论文 | 核心贡献 | 方法亮点 | 实验/验证 |
|------|----------|----------|-----------|
| **[1] SecureBank: A Financially‑Aware Zero Trust Architecture for High‑Assurance Banking Systems** | 为 **金融** 环境设计 **金融感知 Zero‑Trust** 框架，加入 **Transactional Semantics、Financial Risk Modeling、Adaptive Identity Scoring、Impact‑Driven Automation**。 | - 将 **Transaction Integrity Index (TII)**、**Identity Trust Adaptation Level (ITAL)**、**Security Automation Efficiency (SAE)** 纳入评估指标；<br>- 使用 **Monte Carlo** 仿真与规则基线对比。 | 实验显示 **自动化攻击响应加速、身份信任适配提升**，且 **交易完整性** 与监管要求保持一致。 |
| **[12] Secure and Governed API Gateway Architectures for Multi‑Cluster Cloud Environments** | 提出 **意图‑驱动、声明式** 的 API Gateway 治理体系，把 **安全‑治理‑性能** 三大目标抽象为 **高层 Intent**，通过 **自动翻译‑验证‑遥测闭环** 实现跨集群一致性。 | - **Declarative Intent → Enforced Config** 双向映射；<br>- **Policy Verification** 与 **Telemetry‑Driven Feedback** 双环路；<br>- 支持异构 Gateway（多种实现）而不牺牲治理。 | 多集群 Kubernetes 实验：**策略漂移降低 42%**、**配置传播提升 31%**、**p95 延迟增幅 <6%**。 |

**共性**：两篇均把 **业务/法规约束** 融入 **系统层面的安全控制**，并以 **量化指标** 验证。  
**差异**：SecureBank 专注 **金融交易** 的 **经济影响** 与 **身份自适应**；API Gateway 则定位 **云原生多集群** 的 **政策一致性** 与 **性能可预测**，侧重点不同但都体现了 **从“检测”到“治理”** 的范式转变。

#### 3. 联邦学习隐私合规（‘被遗忘权’）  

| 论文 | 核心贡献 | 方法亮点 | 实验 |
|------|----------|----------|------|
| **[3] Certifying the Right to Be Forgotten: Primal‑Dual Optimization for Sample and Label Unlearning in Vertical Federated Learning** | 首次在 **Vertical Federated Learning（VFL）** 场景下实现 **样本/标签删除**，提出 **FedORA**（Primal‑Dual）算法，定义 **Unlearning Loss（提升不确定性）**，并通过 **不对称批次设计** 降低通信与计算开销。 | - **约束优化 + Primal‑Dual 求解**；<br>- **Adaptive Step‑Size** 稳定收敛；<br>- **理论证明**：FedORA 与 **从零训练** 的模型差距有上界。 | 在 **表格与图像数据集** 上，FedORA 在 **删除效果** 与 **模型效用** 上接近全新训练，且 **通信/计算成本** 显著下降。 |

#### 4. 硬件/后硅安全  

| 论文 | 核心贡献 | 方法亮点 | 实验 |
|------|----------|----------|------|
| **[7] Fuzzilicon: A Post‑Silicon Microcode‑Guided x86
