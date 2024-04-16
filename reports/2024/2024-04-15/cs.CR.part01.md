# 2024-04-15 · cs.CR · Part 1/1

> 论文数：18 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑04‑15 cs.CR 每日研究动态报告**  
（共计 18 篇论文，全文基于摘要原文撰写，未加入任何未出现的信息）

---

## 一、热点方向概览

| 方向 | 关键议题 | 代表性论文（编号） |
|------|----------|-------------------|
| **硬件/形式化随机性** | 真随机数生成、随机Oracle的可靠性、基于混沌物理系统的伪随机性 | 1、4、5、17 |
| **隐私计算·安全协同学习** | 2‑PC 协议与量化共优化、联邦学习攻击效率、联邦删除、隐私保护的入侵/短信检测、区块链+FL 的安全框架 | 2、3、6、9、11、14 |
| **对抗机器学习与漏洞检测** | 对抗转移、模型鲁棒性、漏洞语义化检测、钓鱼网站检测 | 8、12、16 |
| **区块链规模安全** | 节点规模 vs. 延迟与攻击成本、区块链与医疗数据的融合 | 13、14 |
| **硬件/形式化安全验证** | Sancus 嵌入式安全、Feistel 构造的抗子路攻击、随机 Oracle 纠错、生物特征密钥交换 | 4、5、7、18 |
| **社会因素与安全行为** | 社会人口学特征与安全行为之间的关联研究 | 15 |
| **边缘计算平台安全** | 开放边缘计算生态的技术实现、节点分布及实际攻击面 | 10 |

> **总体趋势**：  
> 1. **硬件随机性与形式化安全**正尝试把物理真随机源与可证明安全模型相结合，形成“硬件‑数学‑实现”三位一体的安全体系。  
> 2. **隐私计算**不再单纯追求安全性，而是同时关注 **通信/计算效率**（如 Winograd‑量化共优化）以及 **撤销/删除机制**（Starfish）。  
> 3. **对抗机器学习**的研究已从白盒转向 **黑盒迁移** 与 **实际攻击路径**（如逆向后门、跨模型转移），提示防御需兼顾模型不可知性。  
> 4. **区块链安全**的学术讨论开始从 **去中心化即安全** 的传统观念，转向 **规模‑延迟‑攻击成本** 的综合权衡。  
> 5. **社会行为学**在安全研究中的出现标志着 **人因因素** 正日益成为系统安全评估的关键变量。  

下面分章节详述每一方向的核心贡献、技术要点以及各篇论文的差异亮点。

---

## 二、硬件/形式化随机性

### 1. 物理真随机数生成  
**[1] Data Analysis Methods Preliminaries for a Photon‑based Hardware Random Number Generator**  
- 论述了 **基于光子层面的硬件随机数生成器 (HRNG)** 的数据分析方法。  
- 重点在于 **对光子探测信号的统计特性进行预处理**，确保生成的随机数满足高熵、低偏差的密码学需求。  
- 对比传统的 **伪随机数生成器（PRNG）**，强调 HRNG 在 **不可预测性** 与 **一次性使用** 上的优势，适用于 **加密密钥** 生成等安全关键场景。

### 2. 随机 Oracle 纠错与子路攻击抵御  
**[4] Correcting Subverted Random Oracles**  
- 探索 **“被篡改的随机 Oracle”**（在少量输入上与真实随机函数不符）的修正方法。  
- 提出 **一种简单的转换构造**，使得即便对手知道所有随机化过程，也只能得到 **与随机函数不可区分** 的对象（indifferentiable）。  
- 该构造为 **kleptographic 环境**（攻击者可能替换基础密码算法）提供了 **可信的随机 Oracle 黑盒**。

**[5] Crooked indifferentiability of the Feistel Construction**  
- 将 **Feistel 网络** 视作将 **子路攻击（algorithm substitution）**的防御结构。  
- 证明 **> 2000 n / log(1/ε)** 轮 Feistel 能把 **子路随机函数（误差 ε）** 转换为 **crooked‑indifferentiable** 的 **随机置换**。  
- 进一步给出 **下界 2 n / log(1/ε)**，说明轮数不可任意压缩。此结果对 **块密码设计** 提供了 **形式化安全保障**。

### 3. 基于混沌物理系统的伪随机数  
**[17] To what extent are multiple pendulum systems viable in pseudo‑random number generation?**  
- 采用 **多摆系统（双摆）** 的 **混沌动力学** 生成 **伪随机数**。  
- 通过 **常微分方程** 与 **混沌理论** 构造 PRNG，并使用 **NIST 统计测试套件** 与 Java 标准 PRNG 进行对比。  
- 实验表明该系统在 **不可预测性** 上优于传统 PRNG，且在 **计算效率** 上具备潜在提升，适用于 **游戏等不要求真随机的场景**。

### 4. 综合评述  
- 1、4、5、17 共同体现了 **“硬件‑数学‑实现”** 的安全思路：  
  - **HRNG**（1）提供 **物理熵源**；  
  - **随机 Oracle 纠错**（4）和 **Feistel 抗子路**（5）在 **抽象模型层面** 给出 **可证明的安全性**；  
  - **混沌摆系统**（17）则在 **软件层面** 探索新型 **高熵伪随机生成** 方法。  
- 趋势上，研究者正尝试把 **硬件物理随机性** 与 **形式化安全证明** 结合，以弥补单纯 PRNG 在安全性上的缺口。

---

## 三、隐私计算·安全协同学习

### 1. 超高效的私有推理框架  
**[2] EQO: Exploring Ultra‑Efficient Private Inference with Winograd‑Based Protocol and Quantization Co‑Optimization**  
- 针对 **安全两方计算 (2PC) 中的卷积层**，提出 **Winograd 转换 + 量化** 的新协议。  
- 识别 **Winograd 引入的局部加法与权重异常** 会导致 **量化位宽膨胀**，进而增大通信。  
- 解决方案包括：  
  - **协议层面**：一系列 **图级优化** 降低通信；  
  - **网络层面**：**基于敏感度的混合精度量化**，在给定通信预算下最大化精度；  
  - **位宽重加权**：在不提升位宽的前提下处理权重异常。  
- 实验显示相较 **SiRNN、COINN、CoPriv**，通信分别降低 **11.7×、3.6×、6.3×**，且精度提升约 **1.2%**。

### 2. 联邦学习中的高效隐私攻击  
**[3] On the Efficiency of Privacy Attacks in Federated Learning**  
- 从 **攻击效率** 角度审视 **Gradient Leakage** 等隐私攻击。  
- 三大贡献：  
  1. **系统性评估** 现有攻击的 **计算成本**，揭示可进一步优化的空间；  
  2. 提出 **三种 early‑stopping 技术**，在保持攻击成功率的前提下显著削减计算量；  
  3. 实验表明，在多个基准数据集上 **计算成本大幅降低**，而 **攻击成功率仍与最先进方法持平**。  
- 代码已开放（GitHub），有助于 **社区复现与防御研究**。

### 3. 隐私保护的短信垃圾检测  
**[6] SpamDam: Towards Privacy‑Preserving and Adversary‑Resistant SMS Spam Detection**  
- 组合 **四大模块**：  
  - **SMS Spam Radar**：从 **Twitter、Weibo** 等社交平台抓取潜在垃圾信息；  
  - **SMS Spam Inspector**：对抓取数据进行 **统计分析**；  
  - **SMS Spam Detectors (SSDs)**：支持 **中心化训练** 与 **联邦学习**，实现 **数据本地化**；  
  - **SSD Analyzer**：衡量模型面对 **逆向后门攻击** 的鲁棒性。  
- 构建了 **超过 76K 条短信垃圾** 数据集，是目前最大规模公开短信垃圾数据集；并通过 **联邦学习** 验证了 **隐私保护** 与 **高检测准确率** 的兼容性。  
- 引入的 **reverse backdoor attack** 展示了在 **实际部署** 中的潜在风险。

### 4. 基于 CNN 的隐私保护入侵检测  
**[9] Privacy‑Preserving Intrusion Detection using Convolutional Neural Networks**  
- 将 **PriMIA 框架**（原用于医疗数据的隐私计算）迁移至 **网络入侵检测** 场景。  
- 采用 **CNN** 进行攻击流量分类，同时通过 **安全多方计算**（或同态加密）确保 **客户端数据** 与 **模型参数** 均不泄露。  
- 讨论了 **准确率下降、计算与通信开销** 三大折中，并在实验中给出 **最优配置**。

### 5. 联邦学习中的隐私‑安全删除  
**[11] Privacy‑Preserving Federated Unlearning with Certified Client Removal**  
- 关注 **“被遗忘权” (RTBF)**，提出 **Starfish**：在 **2PC** 环境下实现 **Federated Unlearning (FU)**。  
- 关键创新：  
  - 两个 **非协作服务器** 共享历史客户端数据，利用 **2PC** 防止信息泄露；  
  - 为 **FU 算法** 中的若干步骤提供 **2PC‑友好实现**，降低运算成本；  
  - 给出 **理论上** 与 **从头重新训练** 的全局模型之间的 **误差上界**，实现 **可认证的客户端删除**。  
- 实验表明 **隐私保护、删除效果与效率** 三者在该方案中均取得良好平衡。

### 6. 区块链+联邦学习在医疗中的安全框架（教程）  
**[14] Integration of Federated Learning and Blockchain in Healthcare: A Tutorial**  
- 系统梳理 **FL** 与 **区块链 (BC)** 在 **医疗数据** 场景的结合：  
  - **FL** 解决数据本地化、协同建模；  
  - **BC** 提供 **防篡改账本** 与 **智能合约**，加强 **模型完整性** 与 **访问控制**。  
- 展示 **三种架构**（去中心化、半中心化、混合），并讨论在 **疾病预测、医学影像、患者监护、药物发现** 中的应用。  
- 虽为教程，但对 **隐私计算与可信计算的融合趋势** 给出清晰指引。

### 7. 综合评述  
- **效率提升** 是本批研究的核心驱动：**Winograd‑量化共优化**（2）体现了 **协议层面** 与 **网络层面** 的协同；**EPAFL**（3）通过 **早停** 降低攻击成本；**Starfish**（11）通过 **2PC** 保证 **删除过程的隐私**。  
- **联邦学习** 逐步从 **模型训练** 扩展到 **模型审计**（删除、鲁棒性）以及 **跨域数据**（医疗、短信）场景。  
- **隐私保护的对抗性**（SpamDam 逆向后门、PriMIA 入侵检测）说明 **防御技术** 必须同时兼顾 **数据保密** 与 **模型稳健**。  

---

## 四、对抗机器学习与漏洞检测

### 1. 基于图神经网络的细粒度漏洞检测  
**[8] Enhancing Code Vulnerability Detection via Vulnerability‑Preserving Data Augmentation**  
- 提出 **FGVulDet**，通过 **多分类器体系** 实现 **漏洞类型细粒度判别**（5 类）。  
- 数据增广手段 **“vulnerability‑preserving augmentation”** 在保持漏洞语义的前提下扩大样本规模。  
- 采用 **Edge‑aware GGNN**，在传统 **GGNN** 基础上加入 **边类型信息**，提升对代码结构的感知。  
- 在 **GitHub 大规模数据集** 上对比 **静态分析** 与 **其他学习模型**，显著提升 **检测精度** 与 **泛化能力**。

### 2. 钓鱼网站检测的序列模型对比  
**[12] The Performance of Sequential Deep Learning Models in Detecting Phishing Websites Using Contextual Features of URLs**  
- 将 **URL** 视为序列，分别使用 **Multi‑Head Attention、Temporal Convolutional Network (TCN)、BI‑LSTM、LSTM** 进行分类。  
- 实验结果显示 **Multi‑Head Attention** 与 **BI‑LSTM** 在 **Precision、Recall、F1** 上均优于 **TCN** 与 **LSTM**，验证 **双向注意力** 对捕捉 URL 语义的优势。

### 3. 黑盒对抗转移的安全风险  
**[16] Black‑box Adversarial Transferability: An Empirical Study in Cybersecurity Perspective**  
- 系统评估 **黑盒对抗样本**（从 **surrogate model** 生成）在 **目标模型** 上的 **误分类转移** 效果。  
- 使用 **CIC‑DDoS‑2019** 数据集，分别测量 **Accuracy、Precision、Recall、F1**。  
- 结果表明：即便攻击者仅掌握 **surrogate模型**（完全黑盒），仍能显著降低目标模型性能；且 **白盒攻击** 的破坏力更大。  
- 强调 **防
