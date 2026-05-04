# 2026-05-03 · cs.CR · Part 1/1

> 论文数：20 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑05‑03 cs.CR（计算与行​​业安全）每日研究动态报告**  
（共 20 篇论文，以下内容均依据摘要原文撰写，未出现的细节一律不作推断。）

---

## Ⅰ. 当日热点方向概览  

| 方向 | 关键议题 | 代表性论文（编号） |
|------|----------|-------------------|
| **① 图像/信号层面的密码学与加密原理** | 线性标准变换、Riesz 潜能、GPU 指纹、全同态计算的可否认性 | 1、10、14、16、20 |
| **② AI/大模型驱动的安全与隐私** | 差分隐私、LLM 多代理、知识驱动漏洞修复、RAG 毒化追踪、数据集水印、对抗记忆、AI 生成内容的隐私度量 | 2、4、5、6、7、8、9、13、19 |
| **③ 形式化验证与学习增强的隐私/可靠性** | 分布式协议通道故障分析、DP 在线查询、入侵检测的置信评估、基于 LTL 的攻击路径合成 | 3、11、12 |
| **④ 网络与通信层面的异常检测/可靠性建模** | 加密流量的频谱失配、PIN 码部分泄漏的随机建模、GPU 位置鉴别 | 17、18、10 |
| **⑤ 实际应用中的隐私合规与治理** | 心理健康 App 隐私调查、区块链匿名交易、链上隐私协议、MEV 中的 ECDSA 漏洞 | 15、16、20、14 |

> **趋势洞察**  
> - **LLM 与安全工具深度融合**（多代理漏洞管理、SAST 过滤、记忆后门检测）正逐步从概念验证走向可部署原型。  
> - **形式化与学习相结合**（学习增强 DP、基于 LTL 的通道攻击合成）呈现“安全可验证 + 性能提升”双重诉求。  
> - **以“标记/水印”实现数据资产防护**（对比学习数据集水印、GPU 指纹）显示出硬件/数据层面的防篡改思路正被重新挖掘。  
> - **可否认性与隐私可审计性**（全同态计算可否认、Algorand LSAG 匿名、对抗性数据集）凸显在监管压力下，对“可撤回”和“可审计”机制的需求。

---

## Ⅱ. 代表性工作细分与核心贡献  

### 1. 图像/信号层面的密码学创新  

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验/评估 |
|------|----------|----------|----------|-----------|
| **1** | *Limit Properties at Critical Indices of Linear Canonical Riesz Potentials and Their Applications to Security of Multi-Image Encryption* | 提出 **Linear Canonical Riesz Potential (LCRP)**，给出其在 **Linear Canonical Transform (LCT)** 下的符号表达；系统分析 LCRP 在不同函数（格函数、凸多边形指示函数）上的收敛/发散行为，解释为何在离散图像上会产生“好”与“坏”函数的区别。 | 基于 **Linear Canonical Laplacian** 的逆算子，设计 **asymmetric cascaded LCRP** 加密流，实现多图像同步加密；相较于分数阶 Riesz 潜能，其在单图像上更高效。 | 完整的安全性评估：敏感度、统计特性、噪声攻击、遮挡攻击；在公开数据集上实现比现有分数 Riesz 方法更快的加解密。 |
| **10** | *GPU Fingerprinting for Location Verification* | 将 **硬件指纹** 而非密钥用于 GPU 位置信息验证，解决密钥泄露导致的身份冒充风险。 | 提出基于功耗、时钟抖动等硬件特征的指纹采集与比对方案；实现 **100 %** 小规模重识别率。 | 通过实验验证指纹在不同机器、不同负载下的可区分性，展示了在 GPU 监管场景的可行性。 |
| **14** | *Plausible Deniability in Fully Homomorphic Computation* | 构建 **PD‑FHC** 框架，使用户在云上外包布尔计算时，既拥有普通 FHE 的计算隐私，又能在受胁迫时提供**可否认的**假计算结果。 | 引入 **Deniable Computation Medium (DCM)** 与 **Deniable Computation Scheme (DCS)**，利用 **RGB 图像 + Fredkin‑gate 电路** 实现多场景（真实 + 多个诱导）同批处理；提供多轮胁迫游戏的安全证明。 | 在 5–289 门布尔电路、128²–512² 像素图像上，运行时间可与 **TFHE** 相媲美，且实现了指数级的存在隐藏优势。 |
| **16** | *Obscura: Privacy‑Preserving Protocol for the Algorand Blockchain Using LSAG Ring Signatures* | 为高吞吐量的 **Algorand** 区块链提供链上 **匿名交易**，克服了 zk‑SNARK 在该平台的执行预算限制。 | 采用 **Linkable Spontaneous Anonymous Group (LSAG)** 签名（BN254 曲线），并设计 **Box Storage** 为 O(1) 成员判断的状态模型；通过 **动态 opcode‑budget 扩展** 实现多层内部调用。 | 实现了无需可信设置的全链上匿名，证明了在 Algorand 虚拟机（AVM）约束下的可行性与效率。 |
| **20** | *Chain Reactions: How Nonce Collisions in ECDSA Compromise Polygon MEV Searchers* | 揭露 **Polygon MEV** 市场中因执行时延压力导致的 **nonce 重用**，进而实现私钥恢复。 | 给出 **线性系统** 表达式，能够利用跨钱包 nonce 碰撞进行全链攻击；提供了实际链上数据的案例分析。 | 实验证明只要出现系统性的 nonce 重复，就能在数秒内恢复私钥，危及多个账户。 |

### 2. AI/大模型驱动的安全与隐私  

| 编号 | 论文标题 | 任务场景 | 关键方法 | 实验结果 |
|------|----------|----------|----------|----------|
| **2** | *Class‑Aware Adaptive Differential Privacy in Deep Learning for Sensor‑Based Fall Detection* | 老年人跌倒检测（传感器时间序列） | **CA‑ADP**：根据 minibatch 中各类别比例动态调节梯度噪声幅度；结合 **3D CNN‑BiLSTM**。 | 在 SisFall / UP‑Fall / MobiAct 三个公开数据集上，F‑score 分别提升 **3.3 % / 8.5 % / 7.5 %**，且满足 \((\epsilon,\delta)\)‑DP 形式化保证。 |
| **4** | *AgenticVM: Agentic AI for Adaptive Software Vulnerability Management* | 大规模漏洞报告自动化（CVSS 评估、优先级排序） | 多智能体框架：**规则引擎 + BERT‑based CVSS 预测 + 专用 LLM 代理**；整合 NVD、EU‑VVD 数据。 | 在真实企业环境中将 3 983 条原始扫描结果压缩至 82 条高危项（**98 %** 报告削减），CVSS 属性预测准确率 **89.3 %**。 |
| **5** | *Architectural Obsolescence of Unhardened Agentic‑AI Runtimes* | 评估现有单用户 LLM 代理运行时的安全结构 | 对 **OpenClaw** 与 **enclawed‑oss** 两个实现进行 **四类审计失效（F1–F4）** 的实验对比；提出七项缺失的安全结构（双向检查、哈希链审计日志等）。 | 在 1 600 条交互样本上，OpenClaw 完全未捕获任何违规（Recall = 0），而 enclawed‑oss 在所有指标上 **100 %** 正确。 |
| **6** | *VulKey: Automated Vulnerability Repair Guided by Domain‑Specific Repair Patterns* | 自动化漏洞修补（C/C++ 与 Java） | **层次化安全知识抽象**（CWE‑type → 语法动作 → 语义关键要素） → 两阶段管线：**模式匹配 → Pattern‑guided LLM 生成**。 | 在 PrimeVul 上修复率 **31.5 %**，比最佳基线提升 **7.6 %**；在 Java 基准 **Vul4J** 也取得最前沿表现。 |
| **7** | *Needle‑in‑RAG: Prompt‑Conditioned Character‑Level Traceback of Poisoned Spans in Retrieved Evidence* | RAG（检索增强生成）中的细粒度毒化追踪 | **RAGCharacter** 双通路：Pass‑0 记录执行痕迹，Pass‑1 使用 **预算受限的反事实掩码 + 重放** 定位字符级攻击片段。 | 在 2 大 QA 语料库、5 类攻击、6 种目标 LLM 上，兼顾 **定位准确率** 与 **低过度归因**，优于所有文献基准。 |
| **8** | *Repurposing and Evaluating the (In)Feasibility of Dataset Poisoning enabled Watermarking for Contrastive Learning* | 对比学习数据集的版权保护 | 通过 **统计密度度量** 检测触发样本的分布异常，构建 **多层级水印**（特征层、软标签层、硬标签层）。 | 实验证明部分后门攻击可转化为可靠的水印，实现 **可验证性 vs. 失真 vs. 鲁棒性** 三者的权衡。 |
| **9** | *QASecClaw: A Multi‑Agent LLM Approach for False Positive Reduction in Static Application Security Testing* | SAST 结果的误报削减 | **SAST + LLM Filter Agent**（带源码上下文）+ **Mission Orchestrator** 协调多代理（计划、验证、证据关联等）。 | 在 OWASP Benchmark v1.2（2 740 条 Java 用例）上 F1 由 **78.39 %** 提升至 **90.93 %**，误报率下降 **88.6 %**，召回仅跌 **3.1 %**。 |
| **13** | *Trojan Hippo: Weaponizing Agent Memory for Data Exfiltration* | LLM 代理长期记忆中的后门攻击 | 创建 **持久记忆后门**（单次不可信工具调用植入），激活条件为用户讨论敏感话题；提供 **OpenEvolve‑based 自适应红队基准** 与 **四种防御**（基于安全原则的记忆防护）。 | 对 OpenAI 与 Google 前沿模型的攻击成功率 **85‑100 %**（可在 100 次良性会话后触发），防御可将成功率降至 **0‑5 %**，但伴随显著的效用损失。 |
| **19** | *Contrastive Privacy: A Semantic Approach to Measuring Privacy of AI‑based Sanitization* | AI 生成内容的概念级隐私评估 | **对比隐私**：使用 CLIP 等跨模态语义模型对 **已消毒媒体** 与 **同语料库的其他媒体** 进行对比，量化 **语义相似度**；不依赖人工标注。 | 在 34 种图像模型、15 种文本模型组合上，能够自动发现 **特定概念未被彻底删除** 的案例，提供跨模态、机制无关的隐私度量。 |

### 3. 形式化验证、学习增强隐私与可靠性  

| 编号 | 论文标题 | 方法概览 | 关键创新 | 评估要点 |
|------|----------|----------|----------|----------|
| **3** | *Automated Channel Fault Analysis with Tofu* | **Tofu**：针对任意 LTL 协议规范，自动生成 **通道故障攻击轨迹** 或证明不存在。 | 采用 **完备的状态空间搜索**，在 **线性时序逻辑** 下实现 **音速级的可达性检查**；案例研究为 **TCP**。 |
| **11** | *LAPRAS: Learning‑Augmented Private Answering for linear query Streams* | 结合 **预测查询集合** 与 **矩阵机制**，在 **DP 在线查询** 场景下优化隐私预算分配。 | 引入 **Smooth Allocation**：通过前 T=Θ(log²S) 条未预测查询估计 **停止时间**，实现预算自适应、无偏分配。 | 在 两个真实工作负载上，预测度高时接近离线最优效用，预测度低时退化至传统 DP 基线。 |
| **12** | *FIRCE: A Framework for Intrusion Response and Conformal Evaluation* | 为 IDS 加入 **置信度量** 与 **概念漂移检测**，支持四种 **Conformal Evaluation**（Inductive, Cross, Approx‑Transductive, Approx‑Cross‑Conformal）。 | 提出 **自适应块划分** 根据流量波动调节评估粒度；实现 **低开销的漂移感知**。 | 在 **IoT 测试床**、CICIDS2018、UNSW‑NB15 上均展示出对概念漂移的快速检测与自动模型重训。 |
| **17** | *Stochastic Modeling of Human‑Machine Authentication Channels under Partial Information Leakage* | 将 PIN 输入建模为 **带缺失符号的随机通信通道**，利用 **上下文条件概率** 推断缺失数字。 | 与传统序列模型不同，**不显式建模转移/发射**，而是通过 **平滑条件分布** 与 **先验回退** 捕获跨位依赖。 | 在 1 000 000 条 4‑位 PIN 样本上，单缺失数字预测准确率 **55.31 %**，三缺失数字 **12.12 %**，超越常规序列模型与传统机器学习基线。 |
| **18** | *Decompose to Understand, Fuse to Detect: Frequency‑Decoupled Anomaly Detection for Encrypted Network
