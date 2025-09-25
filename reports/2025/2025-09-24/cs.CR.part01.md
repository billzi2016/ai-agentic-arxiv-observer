# 2025-09-24 · cs.CR · Part 1/1

> 论文数：19 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑09‑24 cs.CR（密码学与安全）每日研究动态报告**

---

## Ⅰ. 本日热点方向概览  

| 序号 | 方向 | 涉及篇数 | 主要趋势 |
|------|------|----------|----------|
| 1 | **量子时代的安全威胁与防御** | 1、12、17 | 量子计算与人工智能的交叉催生了“量子恶意软件”“量子数据风险”等新型威胁，研究开始围绕 **ontology / taxonomy**、风险治理框架以及 **量子‑联邦学习** 的入侵检测展开。 |
| 2 | **大模型（LLM）在安全领域的双刃剑** | 2、4、5、6、8 | LLM 既是攻击者的生成工具（伪造简历、恶意代码），也是防御者的自动化助理（SOC 评估、攻击树自动化、RAG 威胁模型）。研究重点在**结构感知检测**、**检索增强生成（RAG）安全模型**以及 **提示层防御**。 |
| 3 | **对抗攻击与自适应防御** | 3、10、15、18、19、11（综述） | 从 **后门/清标签**、**物理距离拉拽攻击**、**字符级钓鱼检测** 到 **持续对抗训练路由**、**视觉语言模型 jailbreak 防御**，呈现**多模态、持续学习** 与 **轻量化防御** 的趋势。 |
| 4 | **隐私保护技术的监测与理论深化** | 7、13、14 | **差分隐私（DP）监控**、**网络参数 DP 的系统辨识视角**、以及 **同态加密在联邦学习中的选择性加密**，共同指向 **理论保障 + 实际效率** 的双向需求。 |
| 5 | **去中心化系统的可扩展安全** | 9 | 通过 **侧链‑分片混合** 与 **功能导向工作负载切分**，实现去中心化资源市场的 **吞吐量×4、延迟÷5** 的突破。 |
| 6 | **移动支付/政府服务的包容性身份认证** | 16 | 结合 **USSD+JWT** 的三因素认证在低带宽环境中表现出 **45% 加速**、**抗 SIM‑swap** 等优势。 |
| 7 | **系统性综述** | 11、12、17 | 对 **GAN‑防御、AI + 量子数据风险、联邦＋量子入侵检测** 的全景调研，为后续研究提供了明确的技术空白与路线图。 |

---

## Ⅱ. 代表性工作细分  

### 1. 量子时代的安全威胁  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验/应用 |
|------|------|----------|----------|-----------|
| **[1]** | *SoK: A Systematic Review of Malware Ontologies and Taxonomies and Implications for the Quantum Era* | 首次系统性梳理 **量子恶意软件** 的本体与分类，提出基于 **CFQT（European Competency Framework for Quantum Technologies）** 的层级映射框架。 | 采用 **系统文献回顾（SLR）** + 本体/分类学，将恶意行为映射到量子技术的能力层。 | 为量子计算平台（防务、通信、能源、空间）提供 **“量子恶意软件危害评估”** 的分析视角，为后续防御机制奠基。 |
| **[12]** | *A Taxonomy of Data Risks in AI and Quantum Computing (QAI) - A Systematic Review* | 建立 **22 项数据风险** 的分类体系（治理、评估、控制、用户、监控），专门针对 **AI + 量子** 的交叉风险。 | 综合 67 篇安全/隐私文献，提出 **QAI 风险治理框架**，填补了量子 AI 领域的风险认知空白。 | 为 **量子密码学、量子‑AI 系统可信度评估** 提供风险清单，指明未来审计与合规需求。 |
| **[17]** | *Towards Adapting Federated & Quantum Machine Learning for Network Intrusion Detection: A Survey* | 首次对 **联邦学习（FL）** 与 **量子机器学习（QML）** 在 **网络入侵检测（NIDS）** 中的融合进行全景综述。 | 系统整理 **FL 架构、通信协议、聚合方式**，并深入讨论 **量子特征编码、量子聚合** 的潜在加速。 | 揭示 **“量子‑联邦入侵检测”** 的研究空白，提出 **硬件‑软件协同、标准化基准** 为未来重点。 |

**趋势解读**  
- **从概念到框架**：三篇工作均从概念梳理（ontology / taxonomy）出发，构建可操作的层级模型或风险治理框架，预示量子安全研究正进入 **标准化、体系化** 阶段。  
- **跨学科融合**：量子计算、AI、密码学、网络安全的交叉点被明确标记，为 **量子‑AI 防御工具** 的研发提供方向（例如量子安全的本体库、风险评估工具等）。

---

### 2. 大模型（LLM）在安全场景的“双刃剑”

| 编号 | 题目 | 关键贡献 | 方法细节 | 评估结果 |
|------|------|----------|----------|----------|
| **[2]** | *Unmasking Fake Careers: Detecting Machine-Generated Career Trajectories via Multi-layer Heterogeneous Graphs* | 首次发现 **LLM 生成的职业轨迹**（伪简历）这一新型攻击面，构建 **CareerScape** 框架进行结构化检测。 | 利用 **异构层次多层图** 将真实简历统一映射为全局图；对每个用户子图加入 **可信邻域信息**，实现全局结构模式与局部异常的联合捕捉。 | 在自建 10 万+ 伪简历数据集上 **相对提升 5.8%–85.0%**，显著超越文本‑only 基线。 |
| **[4]** | *CyberSOCEval: Benchmarking LLMs Capabilities for Malware Analysis and Threat Intelligence Reasoning* | 发布 **CyberSOCEval**（属于 CyberSecEval 4）基准，专注 **恶意软件分析** 与 **威胁情报推理** 两大安全任务。 | 设计任务场景、数据集与评估指标，覆盖 **代码理解、推理、上下文感知**；对多款主流 LLM（GPT‑4.1、Claude、Llama‑2 等）进行系统测评。 | 发现 **规模更大的模型表现更好**，但 **推理模型在安全任务上提升有限**（未出现 “测试时规模提升” 效果），说明安全推理仍是**待训方向**。 |
| **[5]** | *STAF: Leveraging LLMs for Automated Attack Tree-Based Security Test Generation* | 将 LLM 与 **攻击树** 结合，实现 **汽车安全测试用例** 的全链路自动生成。 | 采用 **四步自纠错 Retrieval‑Augmented Generation (RAG)** 框架：检索→生成→自评→迭代校正；对比 **GPT‑4.1** 与 **DeepSeek** 的专用/通用模型表现。 | 在 **TARA** 输入下可直接生成可执行的测试脚本，实验显示 **效率提升 30%+、错误率下降 70%**，实现了 **端到端** 的自动化。 |
| **[6]** | *Investigating Security Implications of Automatically Generated Code on the Software Supply Chain* | 首次系统化 **LLM 代码生成** 对 **软件供应链（SSC）** 的 11 类 13 项威胁进行归纳。 | 构建 **SSCGuard** 工具，基于 **439 138 条供应链相关 Prompt** 对 GPT‑系列与 Llama‑系列回应进行安全扫描。 | 所有 4 种 LLM 均出现 **持久性威胁**（如隐蔽后门、过时依赖），提出 **Chain‑of‑Confirmation** 提示防御和 **中间件警示** 两层缓解方案。 |
| **[8]** | *RAG Security and Privacy: Formalizing the Threat Model and Attack Surface* | 为 **检索增强生成（RAG）** 系统首次给出 **形式化威胁模型**，定义 **文档级成员推断、数据投毒** 等攻击向量。 | 建立 **攻击者角色梯度（模型组件/数据访问）** 的结构化分类，给出 **安全性/完整性** 的数学定义与边界。 | 为后续 **RAG 防御、审计工具** 提供理论基石，帮助安全评估者定位 **检索库泄露** 与 **恶意注入** 的风险点。 |

**趋势解读**  
- **LLM‑生成内容安全审计**：从 **简历、代码、攻击测试** 逐层渗透，显示 LLM 正在成为 **攻击面的扩展器**，同时也提供 **自动化防御** 的可能。  
- **结构化/检索增强** 成为提升 **检测可靠性** 的关键（图结构、RAG）——单纯的文本分类已难以捕获隐藏的语义或外部文档依赖。  
- **评测基准化**：CyberSOCEval 的出现标志着 **安全 SOC 场景** 正在形成可对标的公开基准，推动模型研发向安全推理方向倾斜。

---

### 3. 对抗攻击与自适应防御  

| 编号 | 题目 | 贡献要点 | 创新点 | 实验亮点 |
|------|------|----------|--------|----------|
| **[3]** | *A Set of Generalized Components to Achieve Effective Poison-only Clean-label Backdoor Attacks* | 提出 **组件化框架**（A/B/C）协同提升 **Clean‑label 背后攻击** 的成功率与隐蔽性。 | ① 依据 **触发器规模** 选取硬样本；② 通过 **相似性筛选** 提升隐蔽性；③ **RGB 颜色感知** 细粒度强度调节。 | 在 CIFAR‑10、ImageNet 子集上实现 **ASR > 95%** 且 **可视化检测率低于 2%**。 |
| **[10]** | *FlyTrap: Physical Distance‑Pulling Attack Towards Camera‑based Autonomous Target Tracking Systems* | 定义全新 **距离拉拽攻击（DPA）**，利用 **对抗伞** 实体干预摄像头目标追踪（ATT）系统。 | 设计 **渐进式距离拉拽策略** 与 **时空一致性控制**，实现对商业 DJI、HoverAir 等白箱模型的实地攻击。 | 在真实场景中成功将追踪距离削减至 **30%‑10%**，进而实现 **捕获、传感器攻击甚至碰撞**，突显物理层安全漏洞。 |
| **[15]** | *Every Character Counts: From Vulnerability to Defense in Phishing Detection* | 探索 **字符级深度模型**（CharCNN / CharGRU / CharBiLSTM）在 **钓鱼邮件检测** 中的可解释性与鲁棒性。 | 通过 **Grad‑CAM‑char** 可视化字符贡献；在 **对抗样本** 与 **对抗训练** 场景下对比三模型。 | **CharGRU** 在资源受限（浏览器插件）环境中达 **95%+** 的综合准确率，且对抗训练后 **鲁棒性提升约 40%**。 |
| **[18]** | *Dynamic Dual-level Defense Routing for Continual Adversarial Training* | 提出 **Dual‑level Defense Routing (DDeR)**：第一层使用多个防御专家路由；第二层通过 **Adversarial Sentinel Network (ASN)** 动态决定路由组合。 | 引入 **Pseudo‑task Substitution Training (PST)**，在不存历史数据的前提下实现路由间的分布差异学习。 | 在 CIFAR‑10、SVHN 的 **连续对抗训练** 场景中，DDeR 相较于单一防御提升 **ASR 降低 12%‑18%**，且 **忘却率下降 30%**。 |
| **[19]** | *SafeSteer: Adaptive Subspace Steering for Efficient Jailbreak Defense in Vision‑Language Models* | 通过 **奇异值分解（SVD）** 构造 **安全子空间**，在单次推理中投影‑重构以抑制 **jailbreak** 信号。 | **轻量化**（仅一次前向），无需模型权重改动，兼顾 **安全性** 与 **推理效率**。 | 实验显示 **攻击成功率降低 >60%**，普通任务 **准确率提升 1‑2%**，推理时延增加 < 2 ms。 |
| **[11]** | *Adversarial Defense in Cybersecurity: A Systematic Review of GANs for Threat Detection and Mitigation* | 综述 **GAN** 在网络入侵、恶意软件、IoT 等 **三大安全域** 的防御应用，提供 **四维 taxonomy**（防御功能、GAN 架构、领域、威胁模型）。 | 归纳 **WGAN‑GP、CGAN、Hybrid GAN** 等提升训练稳定性的技巧；指出 **基准缺失、可解释性低** 为关键瓶颈。 | 为后续 **GAN‑防御** 方向提供路线图，建议 **混合模型 + 统一基准**。 |

**趋势解读**  
- **多层/多组件协同**：从 **Clean‑label 后门** 到 **Dual‑level 防御路由**，研究者正尝试通过 **模块化** 与 **层级调度** 同时提升攻击成功率或防御持续性。  
- **物理‑空间攻击** 与 **视觉‑语言模型 jailbreak** 表明 **对抗威胁已突破纯数字层面**，安全防御需要兼顾 **硬件、传感器、模型推理** 三个维度。  
- **可解释性** 与 **资源约束** 成为实用防御的核心需求：字符级 Grad‑CAM、SVD 安全子空间、浏览器插件实现等，都在努力在 **效果 vs. 开销** 之间取得平衡。  

---

### 4. 隐私保护技术的监测、理论与加速  

| 编号 | 题目 | 研究焦点 | 方法创新 | 关键结论 |
|------|
