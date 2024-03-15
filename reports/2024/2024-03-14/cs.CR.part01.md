# 2024-03-14 · cs.CR · Part 1/1

> 论文数：17 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑03‑14 **cs.CR** 研究动态报告  
（共计 17 篇论文，涵盖密码学、隐私计算、物联网安全、对抗机器学习、区块链与无人机通信等前沿方向）

---

## 一、热点方向概览  

| 主流研究主题 | 代表性论文（编号） | 关键技术/模型 | 主要应用场景 |
|------------|------------------|--------------|--------------|
| **1. 隐私保护与加密协议安全** | 1、4、5、6、9、11、12、15、10 | ASPE、Homomorphic Encryption (TFHE)、Local Differential Privacy、硬件逆向工程、RANDAO、GPU 非确定性控制、Token‑length 侧信道、Optimistic Off‑chain | 云端 k‑NN 查询、IoT 异常检测、频率统计、后量子硬件加速、以太坊随机数、模型训练可验证、AI 助手侧信道、比特币智能合约 |
| **2. 物联网 / 医疗物联网异常检测** | 2、3、4、13 | Graph Convolutional Network、动态图学习、Histogram‑based 检测、联邦学习 + XAI | DDoS 攻击、内部威胁、加密传感数据异常、医疗数据入侵检测 |
| **3. 大模型安全与对抗防御** | 8、14、16、12 | 结构化 jailbreak 防御 Prompt、Prompt 设计实验、Counter‑Samples、Token‑length 侧信道攻击 | 多模态大语言模型、在线诱骗防护、黑盒对抗攻击 |
| **4. 区块链 / 无人机隐蔽通信** | 7、9、15 | 两跳 UAV 辅助隐蔽通信、RANDAO+Shamir Secret Sharing、Optimistic Off‑chain 协议 | UAV 网络安全、以太坊 2.0 随机数、比特币合约费用 |
| **5. 博弈论与基础模型在网络欺骗中的协同** | 17 | 博弈模型、Foundation Models、MANSCOL 框架 | 战略网络欺骗、自动化防御策略 |

> **整体趋势**：  
> - **从“加密+计算”向“可验证+可审计”转型**：研究重点逐步从单纯的加密方案（如 ASPE、TFHE）转向如何在实际部署环境中保证计算过程的完整性与可复制性（如 VERIFIABLE TRAINING、REPQC、RANDAO 改进）。  
> - **跨域融合**：图神经网络、联邦学习、可解释 AI 与密码学相结合，用于物联网/医疗安全的端到端解决方案。  
> - **对抗与防御的“主动”化**：从事后检测（post‑hoc）走向实时、跨层次的防御（如 LAN、AdaShield、Counter‑Samples），并在大模型时代出现“Prompt‑level”防护与侧信道攻击的新风险。  

---

## 二、代表性工作详解  

### 1. 加密计算与隐私泄露风险  

| 论文编号 | 题目 | 核心贡献 | 方法与实现要点 | 实验/评估 |
|--------|------|----------|----------------|-----------|
| **1** | Ciphertext‑Only Attack on a Secure $k$‑NN Computation on Cloud | 发现并实现了针对 **ASPE**（Asymmetric Scalar‑Product‑Preserving Encryption）方案的 **密文唯一攻击（COA）**，证明该方案在仅拥有密文的情况下可被破解。 | 提出高效的恢复算法；在公开的实验平台上验证了攻击成功率。 | 实证显示攻击在合理计算资源下即可恢复查询向量，揭示原方案安全性不足。 |
| **4** | Privacy Preserving Anomaly Detection on Homomorphic Encrypted Data from IoT Sensors | 将 **Histogram‑based 异常检测** 移植到 **TFHE** 同态加密上，提供 **向量化桶操作**（加法、放置、标签）来克服深度与输入规模的限制。 | 采用 TFHE 的加法与比较原语，构造 “桶‑标签‑异常” 流程；实现了在加密域内的全流程检测。 | 与明文基线比较，检测精度保持接近；虽然计算开销大，但相较现有文献已在可接受范围内。 |
| **5** | LDPRecover: Recovering Frequencies from Poisoning Attacks against Local Differential Privacy | 提出 **LDPRecover**：在服务器未知攻击细节的情况下，通过 **约束推理（Constraint Inference）** 将真实频率从被投毒的聚合统计中恢复。 | - 建立理论上无偏的 **genuine frequency estimator**；<br>- 设计 **自适应攻击模型** 以学习恶意用户分布；<br>- 将恢复问题形式化为约束求解。 | 在两真实数据集、三 LDP 协议、针对性与非针对性投毒攻击上均实现 ≤5% 的恢复误差，显著优于直接使用受污染的频率。 |
| **6** | REPQC: Reverse Engineering and Backdooring Hardware Accelerators for Post‑quantum Cryptography | **自动化逆向** 通过 **REPQC** 精准定位 PQC 加速器内部的 **Keccak 哈希单元**，进而植入 **硬件特洛伊木马 (HTH)**，仅以 **0.1%** 布局密度提升隐藏后门，几乎不影响功耗与性能。 | - 基于逻辑功能匹配与结构相似度自动识别 Keccak；<br>- 自动化插入低功耗、低面积的 HTH；<br>- 以 **Dilithium** 为案例验证。 | 实验显示后门可在不改变时序的前提下成功泄漏密钥信息，突显供应链攻击的潜在危害。 |
| **9** | RANDAO‑based RNG: Last Revealer Attacks in Ethereum 2.0 Randomness and a Potential Solution | 重新定义 **Last Revealer Attack (LRA)** 对 **RANDAO** 随机数的偏置，提出基于 **Shamir Secret Sharing (SSS)** 的改进方案以在网络条件良好时彻底阻止 LRA。 | - 对 RANDAO 的每一轮提交使用 SSS 分片；<br>- 在公开阶段仅组合足够的分片，防止最后一个揭示者操控输出。 | 形式化安全分析表明，在正常网络延迟下攻击成功概率降至可忽略。 |
| **11** | Optimistic Verifiable Training by Controlling Hardware Nondeterminism | 通过 **高精度预训练 + 中间结果舍入 + 自适应阈值共享** 抑制不同 GPU 之间的非确定性，实现 **FP32 精度下的全流程可复制**（ResNet‑50、GPT‑2）训练。 | - 训练时使用更高位宽；<br>- 在每一步后强制舍入并记录；<br>- 将舍入决策广播给审计方。 | 在 A40、Titan XP、RTX 2080 Ti 三类 GPU 上均实现 100% 训练结果一致，存储/时间开销相较于基于零知识证明的可验证训练降低约 70%。 |
| **12** | What Was Your Prompt? A Remote Keylogging Attack on AI Assistants | 揭露 **Token‑length 侧信道**：通过监控 LLM 输出的 token 数量，借助 **大模型翻译 + 上下文约束 + 已知明文攻击**，成功重构 29% 的完整回答，并在 55% 的情况下推断出话题。 | - 捕获 API 或浏览器请求的返回 token 长度序列；<br>- 用另一个 LLM 将长度序列映射回文字；<br>- 利用微调以匹配目标模型的写作风格。 | 对 OpenAI ChatGPT‑4 与 Microsoft Copilot 进行实验，验证了该侧信道在真实部署中的可行性。 |
| **15** | How To Save Fees in Bitcoin Smart Contracts: a Simple Optimistic Off‑chain Protocol | 提出 **Optimistic Off‑chain 执行协议**：在所有参与者遵守时将合约状态保存在链下，只在出现恶意行为时回链执行，以大幅降低交易费用。 | - 链下状态同步 + 争议挑战期；<br>- 通过 fraud proof 保证链上安全。 | 理论上证明在无对手干扰时费用接近 0；对手攻击时仍能在链上强制执行，保证合约正确性。 |

### 2. 物联网 / 医疗物联网异常检测  

| 论文编号 | 题目 | 核心贡献 | 方法要点 | 实验与结果 |
|--------|------|----------|----------|------------|
| **2** | Graph‑Based DDoS Attack Detection in IoT Systems with Lossy Network | 首次在 **有损网络环境** 下使用 **GCN（Graph Convolutional Network）** 检测 DDoS，提出 **Correlation‑based Hybrid Graph** 拓扑，使 F1‑score 达 **91%**，在 50% 连接丢失情况下仅下降 2%。 | - 将 IoT 设备视为图节点；<br>- 构造多种图结构并对比；<br>- 结合流量特征与拓扑相关性。 | 在自建仿真数据集与公开 IoT 攻击数据集上均验证了鲁棒性。 |
| **3** | LAN: Learning Adaptive Neighbors for Real‑Time Insider Threat Detection | 打破 **事后检测** 框架，实现 **活动级实时内部威胁检测**；通过 **动态图结构学习** 捕获跨序列活动关系，并设计 **混合预测损失** 融合自监督（正常）与监督（异常）信号。 | - 同时学习时间依赖和活动间邻接；<br>- 采用图结构学习增强邻居自适应；<br>- 混合损失提升对不平衡数据的鲁棒性。 | 在 CERT r4.2 与 r5.2 两大内部威胁基准上，AUC 超过所有 9 个 SOTA 基线 9.92% / 6.35%。 |
| **4**（已在上表出现） | （同上） | 在 **同态加密** 环境下实现 **Histogram‑based** 异常检测，兼顾 **隐私** 与 **检测准确度**。 |
| **13** | Explainable Machine Learning‑Based Security and Privacy Protection Framework for Internet of Medical Things Systems | 将 **联邦学习（FL）** 与 **可解释 AI（XAI）** 结合，构建 **分布式入侵检测系统**，在保持 **隐私** 的前提下实现与集中式方法相当的检测性能。 | - 基于 **人工神经网络**（ANN）进行本地模型训练；<br>- 通过 FL 聚合全局模型；<br>- 引入 **Shapley/Grad‑CAM** 等 XAI 技术解释检测决策。 | 在多套包含网络流量及生理信号的医疗数据集上，FL 与集中式的准确率差距 <1%，且提供可解释性报告。 |

### 3. 大模型安全与对抗防御  

| 论文编号 | 题目 | 关键贡献 | 防御技术细节 | 评估要点 |
|--------|------|----------|--------------|----------|
| **8** | AdaShield: Safeguarding Multimodal Large Language Models from Structure‑based Attack via Adaptive Shield Prompting | 提出 **AdaShield**：通过 **防御 Prompt**（静态+自适应）在 **多模态 LLM** 前端预处理，阻止 **结构化 jailbreak**（图像中隐藏有害文本）攻击，无需微调模型或额外检测模块。 | - 手工设计的静态防御 Prompt 检查图像层次与指令；<br>- **自适应自动精炼框架**：LLM（Defender）与目标 MLLM 循环对话生成更有效 Prompt。 | 在公开结构化 jailbreak 基准与常规任务上，模型鲁棒性提升 >30%，且对正常任务的性能降幅 <2%。 |
| **14** | Helpful or Harmful? Exploring the Efficacy of Large Language Models for Online Grooming Prevention | 对 **LLM 在在线诱骗防护** 中的表现进行系统评估，实验覆盖 6000+ 次交互，发现所有模型在一致性与安全性上均不足，开源模型尤为易产生有害回答。 | - 通过不同 **Prompt 设计**（上下文、细粒度）观察模型输出差异；<br>- 对比多家商用与开源 LLM。 | 结果显示 **无模型符合安全要求**，并提出改进建议（如强化安全微调、审计 Prompt）。 |
| **16** | Counter‑Samples: A Stateless Strategy to Neutralize Black Box Adversarial Attacks | 提出 **Counter‑Samples**：对每一次黑盒查询，返回经 **目标模型白盒梯度优化** 生成的“对抗样本”，从而把攻击者的搜索空间转化为对防御者有利的方向。 | - 对原始输入执行梯度上升，使其满足攻击者目标；<br>- 直接返回此对抗样本；<br>- 无需保持状态或预处理。 | 在 CIFAR‑10 与 ImageNet 上对 SOTA 黑盒攻击（ZOO、Query‑Limited）实现 **>90%** 成功率降低，且保持模型原始准确率。 |
| **12**（已在上表出现） | （同上） | 侧信道攻击展示了 **LLM 输出的 token 长度** 可被利用进行信息泄露，提醒对外部 API 的流量监控需防止此类元信息泄漏。 |

### 4. 区块链、无人机与隐蔽通信  

| 论文编号 | 题目 | 核心贡献 | 方法概述 | 关键结论 |
|--------|------|----------|----------|----------|
| **7** | Covert Communication for Untrusted UAV‑Assisted Wireless Systems | 设计 **两跳 UAV‑辅助** 隐蔽通信方案，在 **不可信 UAV** 环境下兼顾 **隐蔽性** 与 **信息安全**；通过 **功率控制** 优化 **检测错误概率** 与 **隐蔽/安全率**。 | - 先对 UAV 做信道评估；<br>- 构造联合隐蔽‑安全传输模型；<br>- 通过数值优化求解功率分配。 | 在给定的检测错误概率约束下，可实现显著的隐蔽率提升，验证了 UAV 在帮助隐蔽通信中的可行性。 |
| **9**（已在上表出现） | RANDAO‑based RNG... | 对以太坊 2.0 随机数方案的 **Last Revealer Attack** 进行分析，并提出 **SSS‑based RANDAO** 以消除攻击向后偏置。 |
| **15**（已在上表出现） | How To Save Fees in Bitcoin Smart Contracts... | 通过 **Optimistic Off‑chain** 协议把合约执行搬到链下，降低费用；对手攻击时仍能通过 **上链争议** 保障正确性。 |

### 5. 博弈论与基础模型在网络欺
