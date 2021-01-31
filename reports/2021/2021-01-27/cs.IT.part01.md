# 2021-01-27 · cs.IT · Part 1/1

> 论文数：17 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑01‑27 cs.IT 研究动态报告**  
（共 17 篇论文，依据摘要逐条提炼核心贡献，遵循“信息完整 + 易懂科普”原则）

---

## 一、热点方向概览  

| 方向 | 关键技术/概念 | 代表性论文 | 主要突破 |
|------|--------------|-----------|----------|
| 信息论极限与容量上界 | Relay channel 上界、非对称稀疏线性回归、非渐近块长界、变分编码、AMP 变体 | 【1】、【2】、【11】、【10】、【3】 | 提出更紧的容量上界、在子线性稀疏度下给出 MMSE 表达式、利用辅助信道得到新型非渐近上界、用信息论视角统一解释编码/自编码器 |
| 高效信号处理与编码算法 | Convolutional AMP、Reed‑Muller 递归译码、List‑Decodable 编码计算、APN（几乎完美非线性）函数构造 | 【3】、【7】、【15】、【12】 | 引入卷积‑Onsager、先解高码率子码、利用列表解码与折叠 RS 实现对抗容错、基于相对迹函数构造无限族 APN |
| 物联网/无线接入的语义感知与时序关联 | 语义感知 grant‑free 接入、时序相关用户活性、RSMA 与干扰、广播网异构内容偏好 | 【5】、【8】、【6】、【9】 | 通过共享码本利用事件语义提升接入效率、在 AMP 中嵌入历史活性侧信息、在 MISO‑BC 中实现通信+干扰的统一波形、把用户兴趣纳入随机几何覆盖模型 |
| 通信与控制的协同设计 | 预测控制‑通信协同、Age‑of‑Information（AoI）驱动调度、强化学习波束赋形 | 【14】、【17】 | 用高斯过程回归填补缺失控制信息、在 Lyapunov 框架下最小化 AoI 与功耗、通过 Q‑learning 实现免信道估计的干扰抑制 |
| 其它创新 | 非自适应分组检测、双散射信道超分辨率 | 【4】、【13】 | 采用二进制码直接构造测量矩阵、利用离格超分辨与条件梯度算法实现高分辨时频识别 |

> **总体趋势**：  
> 1. **极限分析趋向更精细**——传统上采用几何或弱逆定理的上界被信息论的“辅助随机变量/信道”手段进一步紧化。  
> 2. **算法与理论深度融合**——AMP、列表解码、卷积‑Onsager 等算法在满足极限性能的同时，亦提供可验证的状态演化（SE）或误差界。  
> 3. **语义与时序信息被显式利用**——从共享码本的“语义感知”到 AMP 中的“历史活性”侧信息，系统设计正从“纯比特层面”向“业务/场景层面”迁移。  
> 4. **通信‑控制、通信‑干扰协同设计**开始出现统一的优化框架，尤其在资源受限的 IoT 与 5G 场景。  
> 5. **机器学习（RL、GP）在物理层直接落地**，提供无需完整 CSI 的低复杂度方案。

---

## 二、代表性工作详析  

### 1. 信息论与容量上界  

#### 1.1 **A Strengthened Cutset Upper Bound on the Capacity of the Relay Channel and Applications**【1】  
- **核心贡献**：提出一种比现有上界更紧的上界（cutset 型），通过**弱逆定理**与**Gallager‑type 辅助随机变量**构造证明。  
- **适用场景**：  
  - **Gaussian 中继信道**（非零增益）——上界严格优于所有已知上界。  
  - **正交接收组件的确定性中继信道**——解决了 Kim 提出的猜想。  
  - **乘积形式、正交接收的二元对称信道**——恢复并改进 Wu et al., Barnes et al. 的最近结果。  
- **技术亮点**：对正交接收的特殊情形，进一步引入**辅助接收器**构造第二上界，证明该上界在 Tandon‑Ulukus 的上界之上，并在 i.i.d. 中继输出序列的高斯情形下再次提升。  

#### 1.2 **Fundamental limits and algorithms for sparse linear regression with sublinear sparsity**【2】  
- **核心贡献**：在**子线性稀疏度**（即稀疏度 $k=o(n)$）下，给出归一化互信息 $I/n$ 与 MMSE 的**精确渐近表达式**。  
- **方法**：将 **自适应插值法**（adaptive interpolation）从线性稀疏（$k=O(n)$）推广到子线性稀疏。  
- **算法**：基于 **AMP**（Approximate Message Passing） 的改进版本，能够在理论 MMSE 限制下运行；对该改进 AMP 的 **状态演化（SE）** 进行严格分析。  
- **重要意义**：破除“信号维度与观测数线性关系”这一传统假设，为更稀疏的机器学习/信号恢复任务提供理论依据。  

#### 1.3 **Non-Asymptotic Converse Bounds Via Auxiliary Channels**【11】  
- **核心贡献**：针对 **离散弱对称记忆无记忆信道**，基于**有限块长统计**与**辅助信道**构造新型**非渐近（finite‑blocklength）上界**。  
- **结果**：在 **q‑元擦除信道（QEC）**、**二元对称信道（BSC）**以及带**停顿反馈的 QEC**上进行数值验证，除后者外得到与现有上界相当的紧度；对后者则实现更紧的上界。  

#### 1.4 **Variational Encoders and Autoencoders : Information‑theoretic Inference and Closed‑form Solutions**【10】  
- **核心贡献**：系统化 **变分推断** 与 **信息论**（率失真、信息瓶颈、统计充分性）之间的联系，分别在四类输入信息条件下给出 **编码器** 与 **自编码器** 的数学表述。  
- **技术**：在 **线性高斯模型** 中导出 **闭式解**，并通过数值实验验证收敛性与理论预期。为理解 **VAE**（Variational Auto‑Encoder）等深度生成模型背后的信息学原理提供了明确框架。  

#### 1.5 **Bayes‑Optimal Convolutional AMP**【3】  
- **核心贡献**：在 **Convolutional AMP (CAMP)** 框架下，推导 **Bayes‑optimal 去噪器** 的 **状态演化（SE）方程**。  
- **创新点**：CAMP 用 **卷积** 取代传统 AMP 中的 **Onsager 校正**，保留低复杂度的 **匹配滤波（MF）**；通过 SE 设计的去噪器在 **右正交不变**（right‑orthogonally invariant）感知矩阵且**条件数中等**的情况下，能够实现 **Bayes‑optimal** 性能。  

> **科普说明**：上述工作均在探讨 “在噪声或干扰存在的情况下，信息能被多大程度上可靠传输或恢复”。上界告诉我们“最不可能超过的速率”，而算法（AMP、CAMP）则努力在实际系统中逼近这条极限。

### 2. 高效信号处理与编码  

#### 2.1 **Recursive Decoding of Reed‑Muller Codes Starting With the Higher‑Rate Constituent Code**【7】  
- **核心贡献**：在 **递归列表译码** 中逆转传统顺序——先译码**高码率子码**而非低码率子码。  
- **技术实现**：利用 **Plotkin 构造** 把原码分解为两个子码；通过 **自动同构群** 中的 **软信息驱动置换**，在译码过程中即时挑选最有利的置换。  
- **实验结果**：对 **长度 ≤256** 的 RM 码取得近 **ML（Maximum‑Likelihood）** 性能；对更长的 **$2^m$，阶 $m-3$** 的 RM 码亦保持相似复杂度下的优势。  

#### 2.2 **List‑Decodable Coded Computing: Breaking the Adversarial Toleration Barrier**【15】  
- **核心贡献**：将 **折叠 Reed‑Solomon（FRS）** 的 **列表译码** 引入 **分布式编码计算**，并通过 **侧信息（Side Information）** 将列表缩至唯一正确结果。  
- **实现细节**：主节点在每轮任务中执行少量 **额外计算**（开销可忽略）以获取侧信息；利用该信息 **剪枝** 列表，从而提升对 **恶意工作节点** 的容错阈值。  
- **新方案**：提出 **Folded Lagrange Coded Computing (FLCC)**，相较于传统 **Lagrange Coded Computing (LCC)**，理论上容错阈值提升 **约 2 倍**（渐进因子）。  

#### 2.3 **Constructing new APN functions through relative trace functions**【12】  
- **核心贡献**：基于 **相对迹（relative trace）** 构造 **几乎完美非线性（APN）** 函数族。  
- **数学背景**：从 2020 年的四项式家族出发，观察其可写为 **$a\operatorname{Tr}^{n}_{m}(F(x)) + a^{q}\operatorname{Tr}^{n}_{m}(G(x))$**（$q=2^{m}$），并在此框架下给出 **通用判别条件**。  
- **结果**：得到 **无限族 APN**：$f(x)=a\operatorname{Tr}^{n}_{m}(b x^{3})+a^{q}\operatorname{Tr}^{n}_{m}(b^{3}x^{9})$，其中 $a+a^{q}\neq0$ 且 $b$ 为 **非立方** 元。该族在 $n=2m$（$m$ 为奇数）时成立。  

> **科普说明**：APN 函数是密码学中 **S‑box** 设计的关键属性，保证对差分攻击的最大抵抗力。此工作提供了系统化的构造方法，丰富了密码学工具库。

### 3. 物联网与无线接入的语义/时序感知  

#### 3.1 **Joint Source‑Channel Coding for Semantics‑Aware Grant‑Free Radio Access in IoT Fog Networks**【5】  
- **系统模型**：IoT 传感器在 **Fog‑Radio Access Network (F‑RAN)** 中向多个 **边缘节点（EN）** 发射，EN 通过 **有限容量前传链路** 与中心处理器（CP）相连。  
- **创新点**：采用 **信息中心（semantic‑aware）** 的 **Joint Source‑Channel (JSC) 编码**，将 **相同事件** 的传感器统一为 **同一本码本（非正交码字）**；相同本地估计的传感器发送相同码字。  
- **优势**：系统直接在 EN/CP 端 **检测事件值**，免去先对每个设备单独解码的步骤。  
- **实现方法**：提出 **基于贝叶斯消息传递（Bayesian Message Passing）** 的 **云端** 与 **边缘端** 检测方案，分别评估 **计算/通信资源权衡**。  

#### 3.2 **On Massive IoT Connectivity with Temporally‑Correlated User Activity**【8】  
- **问题**：在大规模 IoT 场景下，**用户活动检测** 与 **信道估计** 必须在 **短时隙** 完成。  
- **关键假设**：**时间相关性** ——上一次时隙检测得到的 **侧信息（SI）** 与本时隙真实活动有关。  
- **算法**：在 **AMP** 框架中引入 **MMSE 去噪器** 与 **LLR 检测器**，利用 **状态演化** 明确量化前后时隙间的相关系数。  
- **理论与实验**：对比 **SI‑aided AMP** 与 **无 SI（传统）AMP**，给出严格的 **性能上界**；数值仿真展示 **检测准确率** 明显提升。  

#### 3.3 **Rate Splitting Multiple Access for Multi‑Antenna Multi‑Carrier Joint Communications and Jamming**【6】  
- **系统**：MISO 广播信道（BC）中，基站使用 **多载波（MC）** 波形，同时 **通信（对 IUs）** 与 **干扰（对 AUs）**。  
- **核心技术**：**Rate‑Splitting Multiple Access (RSMA)**，将信息分为公共和私有部分，提升对 **不完美 CSI**（对 IUs）和 **统计 CSI**（对 AUs）的鲁棒性。  
- **目标**：在 **对抗用户**（Adversarial Users, AU）使用的 **pilot 子载波** 上设置 **功率约束** 进行 **干扰**，并最大化 **总吞吐**。  
- **结果**：数值对比 **SDMA**（空间分割多址）显示 **RSMA** 在同等条件下实现 **显著的 sum‑rate 增益**。  

#### 3.4 **Coverage Analysis of Broadcast Networks with Users Having Heterogeneous Content/Advertisement Preferences**【9】  
- **模型**：使用 **随机几何（stochastic geometry）** 分析 **广播网络** 中用户的 **覆盖率**，考虑 **多内容/广告偏好** 的异构用户群。  
- **关键假设**：同一基站同步发送 **相同信号**，但 **用户兴趣类别** 影响其支付意愿和实际感知。  
- **分析结果**：  
  - 存在 **最优连接半径**，使 **rate coverage** 最大。  
  - **内容颗粒度**、**连接半径**、**速率阈值** 等参数对 **运营商收入** 有显著影响。  
  - 两种用户分布情形（兴趣随地理位置相关 vs. 独立）均给出相应的 **收入模型**。  
- **实验**：通过数值仿真展示不同参数下的 **覆盖率/收入曲线**，提供运营商的 **设计指引**。  

> **科普说明**：这些工作共同体现了 **“从单纯比特传输向语义、业务层面协同”** 的转
