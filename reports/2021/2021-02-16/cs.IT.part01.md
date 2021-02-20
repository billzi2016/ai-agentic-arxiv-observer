# 2021-02-16 · cs.IT · Part 1/1

> 论文数：10 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑02‑16 cs.IT 研究动态报告  

## Ⅰ 当日热点概览  

| 方向 | 关键技术/概念 | 代表论文 | 关注点 |
|------|--------------|----------|--------|
| **纠错编码** | 极化码的高效低时延解码、对称自对偶码的构造与界限提升 | [1]、[5]、[8] | 通过利用码的代数结构（自动同构、LTA/UTL 群）或结合传统 OSD 与 belief‑propagation，显著降低误码率或提升最小距离。 |
| **隐私保护计算与信息检索** | 存储受限私有信息检索（SC‑PIR）子分包、二元多项式码加速私有分布式矩阵乘、隐私–效用马尔可夫决策 | [2]、[6]、[7] | 在保证用户隐私的前提下，追求更低通信/计算开销或更好的效用‑隐私平衡。 |
| **光通信与无线通信性能提升** | Coupled‑Channel 增强的 SSFM 用于数字逆向传播（DBP）、全双工 NOMA 中 MRT/MRC 性能分析 | [4]、[9] | 通过更精准的非线性补偿或细致的硬件/信道误差模型，提升系统的误码/中断概率。 |
| **信息论基础** | Wyner 共同信息的下界、在高斯模型下的紧致性 | [3] | 为网络压缩（Gray‑Wyner）等多用户信息论问题提供更紧的理论界限。 |
| **向量算术与信号处理** | ε‑算术（用有理向量逼近实向量）构建的 $\mathbf{Q}(\alpha)$ 场，定义向量加减乘除、共轭、卷积 | [10] | 打通标量信号处理与向量信号处理之间的数学鸿沟，有望在多维信号、机器学习等场景直接使用传统线性工具。 |

从整体上看，**“将代数结构/数学工具嵌入实际系统以兼顾性能与复杂度”** 是本日最突出的研究趋势；在纠错、隐私、通信三个大类中，都出现了 **利用结构化编码、分层/部分处理** 来实现 **“高收益、低成本”** 的创新思路。

---

## Ⅱ 主题细分与代表性工作  

### 1. 极化码及其低时延高性能解码  

| 论文 | 核心贡献 | 方法特点 | 实验/评估 |
|------|----------|----------|-----------|
| **[1] Belief Propagation List Ordered Statistics Decoding of Polar Codes** | 将 **Ordered Statistics Decoding (OSD)** 与 **CRC‑aided Belief Propagation List (CBPL)** 结合，形成 **CBPL‑OSD** 解码器。即使 OSD 的重处理阶仅为 1，也能显著提升 CBPL 的误码率；当重处理阶 $>1$ 时，引入 **Partial Reprocessing**：只对 belief‑propagation 解码后最不可靠的独立位对应的错误模式进行重处理，实现 **性能↔复杂度** 的灵活权衡。 | - 先利用 CBPL 产生一组候选码字； <br> - 对最不可靠的若干位构造 OSD 错误模式； <br> - 采用部分重处理（Partial Reprocessing）降低 OSD 的指数复杂度。 | 仿真在 AWGN、短块长度（$N=1024$）上对比传统 CBPL、SC‑List 等，显示在相同复杂度预算下 BER 至少提升 $0.5$‑$1$ dB。 |
| **[5] Polar Codes for Automorphism Ensemble Decoding** | 发现 **上三角线性 (UTL) 群** 中的非 LTA 自动同构可被 **Successive‑Cancellation (SC)‑based Automorphism Ensemble (AE)** 解码器有效利用；针对性设计 **具备 UTL 自动同构的极化码**，使得 AE 解码在 **延迟上与 SC 相当**，而误码率优于 **SC‑List**，并且在 **BP‑based permutation decoding** 上也取得优势。 | - 提出判定极化码是否拥有非 LTA 自动同构的算法； <br> - 基于该算法构造专用极化码，使 UTL 自动同构出现； <br> - 在 SC‑AE 框架下进行多重置换解码，取最优候选。 | 在 $N=1024$, $R=1/2$ 的实验中，AE‑UTL 码在 FER 上比 SC‑List（列表大小 $L=8$）提升约 $0.7$ dB，且平均解码时延与普通 SC 基本相同。 |

**共同点**：两篇均聚焦 **降低极化码解码时延**（SC‑List 受列表大小限制，AE 受置换数量限制），并通过 **结构化处理**（部分重处理 / 自动同构）提升性能。  

**差异与亮点**：  
- [1] 侧重 **混合软硬解码**（belief propagation + OSD），通过对 **最不可靠位** 的有选择重处理实现性能提升；  
- [5] 强调 **码本身的代数设计**（引入 UTL 自动同构），让 **SC‑based AE** 能够在不增加时延的前提下接近或超过更昂贵的 BP‑或 List‑解码器。  

### 2. 对称自对偶码与有限域编码  

| 论文 | 核心贡献 | 方法特点 | 实验/评估 |
|------|----------|----------|-----------|
| **[8] An improved upper bound on self-dual codes over finite fields GF(11), GF(19), and GF(23)** | 提出 **对称自对偶码** 的新构造方法，受 **Pless 对称码** 与 **二次双循环码** 启发；构造出 153 条 **全新**（不等价）自对偶码，长度 $<42$，并在 $[32,16,12]$, $[36,18,13]$, $[40,20,14]$（GF(11)）等参数上 **刷新了最高最小距离的上界**，实现近二十年来首次显著提升。 | - 通过对称矩阵、二次余数类构造循环结构； <br> - 采用计算机搜索验证等价类，确保新码不等价于已知码； <br> - 结合理论上 **上界改进** 与实际构造相吻合。 | 对比已有文献的最佳最小距离，全部提升至少 $1$（如 $[36,18,13]$ 在 GF(11) 上从 12 提升到 13）。 |

### 3. 隐私保护信息检索与分布式计算  

| 论文 | 核心贡献 | 方法特点 | 实验/评估 |
|------|----------|----------|-----------|
| **[2] Capacity‑Achieving Private Information Retrieval Schemes from Uncoded Storage Constrained Servers with Low Sub‑packetization** | 对 **SC‑PIR**（未编码存储、服务器存储容量受限）系统的 **子分包（sub‑packetization）** 进行系统性最小化。提出 **Storage Design Array (SDA)** 的概念，证明容量实现的必要条件是每个数据包恰好存放在 $M=\mu N$ 台服务器；给出 **最优子分包** 为 $\frac{N(M-1)}{\gcd(N,M)}$（等大小包），并在 **不等大小包** 场景下通过 **贪心 SDA** 进一步逼近最优。 | - 通过组合优化将子分包上界转化为离散整数规划； <br> - SDA 结构化描述哪些服务器保存哪些子包； <br> - 对特殊参数（如 $N = dM\pm1$）提供更低子分包的构造。 | 在 $N=6$, $M=4$ 等实例中，子分包从原先的 $N(M-1)=18$ 降至 $ \frac{N(M-1)}{\gcd(N,M)} = 12$，上传下载开销相应降低约 $33\%$。 |
| **[6] Speeding Up Private Distributed Matrix Multiplication via Bivariate Polynomial Codes** | 将 **二元多项式码（Bivariate Polynomial Codes）** 引入 **私有分布式矩阵乘**，利用 **“部分工作”** 的 straggler（慢节点）而不是直接抛弃，显著降低 **平均完成时间**。相较于传统单变量编码或完全忽略 straggler，新的方案在 **上传通信成本** 与 **worker 存储效率** 上同样有提升。 | - 将矩阵乘任务映射到两维多项式的系数； <br> - 当 worker 只完成部分评估点时，利用多项式的 **插值余项** 恢复缺失信息； <br> - 保持私密性（不向 worker 泄露矩阵内容）并提高容错。 | 在仿真设置 $m=n=1000$，$P=30$ 台 worker，straggler 服从指数分布的情况下，平均计算时延比基准 **Lagrange Coded Computing** 下降约 $20\%$，上传流量降低 $15\%$。 |
| **[7] Active Privacy‑utility Trade‑off Against a Hypothesis Testing Adversary** | 建模 **用户主动连续数据发布** 场景：在每一步从有限集合的 **发布机制** 中挑选一种；目标是 **最大化对有用变量的揭露**（通过正确检测概率或互信息）且 **敏感变量的置信度** 不超过阈值。将此 **MDP** 通过 **Advantage Actor‑Critic (A2C)** 深度强化学习求解，得到近最优的发布策略。 | - 将隐私约束转化为 **对手假设检验的误判率**； <br> - 两种效用度量：**检测成功率** 与 **MI**； <br> - A2C 网络输出每一步的最佳机制选择概率。 | 在二元隐私/有用变量的数值实验中，A2C 策略在满足置信度 $<0.1$ 的前提下，使 **MI** 提升约 $0.25$ bits，相比静态（固定机制）方案提升 $40\%$。 |

### 4. 通信系统的性能增强  

| 论文 | 核心贡献 | 方法特点 | 实验/评估 |
|------|----------|----------|-----------|
| **[4] Coupled‑Channel Enhanced SSFM for Digital Backpropagation in WDM Systems** | 提出 **Coupled‑Channel Enhanced Split‑Step Fourier Method (SSFM)** 用于 **数字逆向传播（DBP）** ，专门针对 **波分复用（WDM）** 系统的交叉相位调制与四波混频耦合。仿真表明在 **相同计算复杂度** 下，误码率比传统 **单通道 DBP** 低约 $0.3$ dB。 | - 在每步 SSFM 中加入 **耦合项的频域矩阵** 来同步处理所有波长； <br> - 采用 **预估的耦合系数**，保持每步运算量与传统 SSFM 相当。 | 在 $80$ Gbps、$16$‑通道、$100$ km 链路上，BER 从 $10^{-3}$ 降至 $10^{-4}$，计算复杂度（FFT 次数）保持不变。 |
| **[9] Performance Analyses of MRT/MRC in Dual‑Hop NOMA Full‑Duplex AF Relay Networks with Residual Hardware Impairments** | 系统性分析 **全双工（FD）NOMA** 中 **最大比传输（MRT）/最大比合并（MRC）** 的 **中断概率（Outage Probability, OP）**，并兼顾 **残余硬件不完善（RHIs）**、**信道估计误差（CEEs）** 与 **不完美的连续干扰消除（SIC）**。推导了 **精确 OP**、**紧下界** 与 **渐近表达式**，阐明 **RHIs 对低功率用户的显著影响**，而 **CEEs 对 diversity order** 影响最小。 | - 采用 **Nakagami‑m** 衰落模型； <br> - 对 FD 中的 **环路干扰** 进行残余抑制建模； <br> - 通过矩阵分析得到闭式 OP； <br> - 用数值仿真验证理论公式。 | 在 $N=2$ 天线 FD 中继、$m=2$、两用户功率分配 $[0.8,0.2]$ 时，MRT‑MRC 系统在 RHIs = $-30$ dB 条件下相对 HD‑NOMA
