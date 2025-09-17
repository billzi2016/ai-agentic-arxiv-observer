# 2025-09-16 · cs.CR · Part 1/1

> 论文数：32 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑09‑16 cs.CR（计算与密码学）每日研究动态报告**  
（共 32 篇论文，按研究主题归类，详细阐述每篇的核心贡献、方法特点、实验对象与实际意义）

---

## 一、热点方向总览

| 方向 | 涉及论文（编号） | 关键技术/问题 |
|------|------------------|--------------|
| **1. 量子计算与后量子密码的安全性** | 1、5、6、15、28 | 量子电路仿真侧信道、isogeny‑based 常时实现、SNOVA 签名容错、SLH‑DSA Rowhammer、量子密钥分发（QKD）攻击检测 |
| **2. 大语言模型（LLM）安全、隐私与防御** | 2、4、9、12、21、26、27、29、30、14、31 | 水印、参数高效微调、内容具象化 jailbreak、自动渗透测试、多模态量化-鲁棒性权衡、联邦微调+差分隐私、组合隐私泄漏、链式防御、成员推断攻击、基于因果数字孪生的异常检测 |
| **3. 分布式系统、协议与供应链安全** | 3、10、13、18、22、23、24、17 | 电话元数据安全扩展（Sidecar）、跨链真实资产框架、形式化验证（CADP）、可选择加密 SBOM（Petra）、Progressive Web App 安全生命周期、PWA 权限模型、光学鼠标声学侧信道、JavaScript 为特征的钓鱼页面聚类 |
| **4. 机器学习在安全运营中的应用** | 8、19、31 | 图‑基警报上下文化、轻量主机入侵检测（LIGHT‑HIDS）、因果数字孪生用于工业控制系统异常检测 |
| **5. 基础理论与概念性探讨** | 32 | “256 bit 伪无限随机”理念的数学阐释 |

> **趋势解读**  
> - **量子与后量子安全交叉**：从云端量子仿真侧信道到实现层的常时/无 dummy 设计，再到硬件层面的 Rowhammer 与故障注入，显示出攻击者与防御者均在向更底层、更实用的攻击面逼近。  
> - **LLM 安全进入系统化阶段**：从单变量水印到多代理渗透测试、从参数高效微调提升安全代码生成到跨任务的隐私泄漏组合攻击，研究正从“发现漏洞”向“构建防御体系”快速演进。  
> - **供应链与跨域协议安全受关注**：Sidecar、Petra、跨链 RWA 与 PWA 权限等工作共同指向一个目标——在多技术堆栈、跨组织边界中实现**最小泄露、可审计、可失效**的元数据传输。  
> - **机器学习在运营中心的细粒度用例**：利用图神经网络、轻量自编码器、因果推断等手段，对海量警报、主机行为、工业系统进行 **实时、可解释** 的异常检测，满足边缘计算对时延和资源的严格要求。

---

## 二、代表性工作详解

### 1. 量子计算与后量子密码安全

| 编号 | 题目 | 核心贡献 | 方法要点 | 实验/评估 |
|------|------|----------|----------|-----------|
| **1** | Exploiting Timing Side‑Channels in Quantum Circuits Simulation Via ML‑Based Methods | 首次展示 **云端量子电路仿真** 存在 **时间侧信道**，恶意进程可通过细粒度执行时间识别用户电路。 | 使用 **QASMBench** 基准，采集时间与内存特征；利用 **模式识别/机器学习分类** 将 timing profile 映射到具体电路。 | 在多套 benchmark 上实现 **88 %–99.9 %** 的电路识别率，验证攻击可在不接触用户代码的情况下泄露信息。 |
| **5** | Hardened CTIDH: Dummy‑Free and Deterministic CTIDH | 提出 **完全无 dummy** 的 **dCTIDH** 实现，消除常时实现中的填充操作，防止 **故障注入** 攻击。 | 结合 **DACsHUND**（等长差分加法链）与 **Matryoshka 结构重构**，去除所有 dummy 乘法并在每一步进行点校验。 | 实现 **dCTIDH‑2048‑194 / 205**，中位评估时间约 **1.6 Gcyc**；相比 CTIDH 提速 **≈5 %**，且比 dCSIDH 快 **>4×**。 |
| **6** | A Fault Analysis on SNOVA | 对 NIST 候选签名 **SNOVA** 进行 **永久/瞬时故障** 攻击分析，展示仅需 **22–68** 条错误签名即可恢复密钥。 | 发起 **故障注入**（电压/时序干扰），构建 **二次多项式系统** 进行 **故障辅助对齐攻击**。 | 在仿真环境下成功恢复全部私钥；提出 **轻量级计数器措施**，对性能影响 ≤ 5 %。 |
| **15** | SLasH‑DSA: Breaking SLH‑DSA Using an Extensible End‑To‑End Rowhammer Framework | 首个 **纯软件** Rowhammer 攻击 SLH‑DSA 的实现，能够在桌面/服务器上 **通用伪造** 签名。 | 开发 **Swage** 框架，模块化实现 Rowhammer‑based 位翻转、错误签名收集与 **复杂度分析**（挑选最优解码路径）。 | 对 OpenSSL 3.5.1 中的 SHAKE‑128f、SHA2‑128s、SHAKE‑192f 参数集实现 **全通用伪造**；攻击时间：**1 h**（确定性）或 **8 h**（随机）+ 后处理。 |
| **28** | Resisting Quantum Key Distribution Attacks Using Quantum Machine Learning | 将 **量子机器学习** 与传统深度学习相结合，提升 QKD 中常见攻击的检测能力。 | 设计 **Hybrid Quantum LSTM (QLSTM)**，量子门层捕获时序特征，经典层完成分类。 | 在仿真化的 **decoy‑state BB84** 数据集上，针对 5 类攻击（包括 Intercept‑and‑Resend、PNS、Trojan‑Horse 等）实现 **94.7 %** 的检测精度。 |

**总体评价**：这一系列工作从 **侧信道**、**实现常时**、**硬件故障**到 **量子机器学习检测**，覆盖了量子计算与后量子密码的 **全链路安全**，提醒社区在 **云端仿真、硬件实现、协议部署** 三个层面都需加入防护机制。

---

### 2. 大语言模型（LLM）安全、隐私与防御

| 编号 | 题目 | 核心贡献 | 方法亮点 | 评测结果 |
|------|------|----------|----------|----------|
| **2** | Yet Another Watermark for Large Language Models | 第一次 **在白盒/黑盒均可** 通过 **内部参数扰动** 嵌入水印，且不依赖采样后处理。 | 直接 **修改 LLM 参数**（权重微调），使生成文本携带可被 **黑盒提取** 的隐蔽标记。 | 实验表明在 **鲁棒性** 与 **不可察觉性** 上优于基于采样的主流水印。 |
| **4** | A Systematic Evaluation of Parameter‑Efficient Fine‑Tuning Methods for the Security of Code LLMs | 对 **7 种 PEFT**（Prompt‑tuning、Prefix‑tuning 等）进行系统评估，发现 **Prompt‑tuning** 最能提升安全代码生成。 | 在 **CodeGen2‑16B** 上做安全率提升实验；并结合 **采样温度** 优化解码。 | Prompt‑tuning 达 **80.86 %** 安全率，进一步调温提升至 **87.65 %**，相当于每百万行代码减少约 **203,700** 行易受攻击代码。 |
| **9** | Jailbreaking Large Language Models Through Content Concretization | 提出 **Content Concretization (CC)** 攻击：先用低约束模型生成粗糙输出，再经高约束模型迭代细化，显著提升 jailbreak 成功率。 | 两阶段：① 低安全过滤模型生成初稿；② 高安全模型 **基于前稿+原始提示** 进行细化。 | 对 350 条安全评测提示，SR 从 **7 %** 提升至 **62 %**（三次迭代），单次成本约 **0.075 $**。 |
| **12** | xOffense: An Autonomous Multi‑Agent Framework for Penetration Testing with Domain‑Adapted LLMs | 首个完整 **多代理自动渗透测试** 框架，核心模型为 **Qwen3‑32B**（中等规模开源 LLM），经过 **链式思维（CoT）** 微调。 | 3 类专职代理（Recon、Scan、Exploit）+ 调度层；利用 **工具调用** 与 **指令生成** 进行端到端渗透。 | 在 **AutoPenBench** 与 **AI‑Pentest‑Benchmark** 中子任务完成率 **79.17 %**，优于 **VulnBot、PentestGPT**。 |
| **21** | AQUA‑LLM: Evaluating Accuracy, Quantization, and Adversarial Robustness Trade‑offs in LLMs for Cybersecurity QA | 提出 **AQUA‑LLM** 基准，系统评估 **小型 LLM** 在 **量化**、**微调** 与 **对抗鲁棒性** 三者之间的平衡。 | 四种配置：基线、仅量化、仅微调、量化+微调；测试任务为 **网络安全问答**。 | 仅量化导致 **精度 & 鲁棒性最差**；**量化+微调** 在保持 **≈90 %** 推理效率的同时提升 **鲁棒性 & 精度**，实现最佳三元组。 |
| **26** | FedMentor: Domain‑Aware Differential Privacy for Heterogeneous Federated LLMs in Mental Health | 在 **联邦微调** 中结合 **LoRA** 与 **域感知差分隐私**，实现对不同敏感度数据的差异化噪声注入。 | 每个客户端设定 **自适应噪声尺度**；服务器端根据 **效用阈值** 动态调低噪声。 | 在 3 种 mental‑health 数据集上，安全率提升 **≤ 3 %**，ROUGE‑L 与 BERTScore 与非隐私基线相差 **≤ 0.5 %**，通信开销 **< 173 MB/轮**。 |
| **27** | Beyond Data Privacy: New Privacy Risks for Large Language Models | 系统性梳理 **部署阶段**（而非训练阶段）产生的新型 **隐私风险**：输出泄露、模型逆向、跨调用信息聚合等。 | 提出 **风险分类框架**（泄露、外泄、组合攻击）并讨论 **防御路线**（监控、限制功能、审计）。 | 强调仅关注 **训练数据隐私** 不足，呼吁社区关注 **运行时、集成环境** 的防护。 |
| **29** | The Sum Leaks More Than Its Parts: Compositional Privacy Risks and Mitigations in Multi‑Agent Collaboration | 首次定义 **组合隐私泄漏**：多个 LLM 回复的组合可累计泄露敏感信息。 | 构建 **两种防御**：① **Theory‑of‑Mind (ToM)** 防御，预测对手利用场景；② **Collaborative Consensus Defense (CoDef)**，多模型投票抑制敏感输出。 | 实验显示 ToM 能阻断 **97 %** 敏感查询（代价是 benign 成功率下降），CoDef 在 **隐私‑效用平衡** 上达最高 **79.8 %**。 |
| **30** | A Multi‑Agent LLM Defense Pipeline Against Prompt Injection Attacks | 设计 **多代理防御流水线**，通过 **顺序链** 与 **层级协调** 两种架构检测并阻断 **Prompt Injection**。 | 每个代理负责：① 检测、② 过滤、③ 重写；通过 **意图验证** 与 **上下文回溯** 决定是否放行。 | 在 55 种攻击（400 次）上从 **ASR 30 %/20 %** 降至 **0 %**，且额外延迟 **< 1 ms**。 |
| **14** | MIA‑EPT: Membership Inference Attack via Error Prediction for Tabular Data | 首个 **针对表格扩散模型** 的黑盒成员推断攻击，基于 **属性恢复误差** 判断记录是否在训练集。 | 将目标记录属性遮蔽后重构，比较 **恢复误差** 与阈值；无需访问模型内部，仅使用生成的合成数据。 | 在三种扩散模型上 AUC‑ROC 达 **0.599**，TPR@10% FPR ≈ **22 %**；在 MIDST2025 竞赛 **黑盒多表** 赛道获 **第二**。 |
| **31** | Causal Digital Twins for Cyber‑Physical Security: A Framework for Robust Anomaly Detection in Industrial Control Systems | 将 **因果推断** 与 **数字孪生
