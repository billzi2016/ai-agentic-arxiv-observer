# 2021-02-04 · cs.IT · Part 1/1

> 论文数：21 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑02‑04 cs.IT 每日研究动态报告  

## Ⅰ 热点方向概览  

| 方向 | 关键技术 / 研究对象 | 代表性论文 (编号) |
|------|-------------------|-------------------|
| **信息论与编码** | BSC 反馈编码、MDS/RS/GRS/ Gabidulin 纠错、极限容量、访问带宽下界、字母表大小优化 | 1、2、5、12、13、14、16、19 |
| **无线通信‑物理层** | 毫米波波束对齐、RIS‑辅助下行传输、反馈延迟、功率分配、正相关衰落结构 | 3、4、11、17、18 |
| **分布式学习 / 统计估计** | 分布式均值估计、联邦学习、侧信息利用、贝叶斯优化、强化学习调度 | 4、9、18、20 |
| **年龄信息 (AoI) 与调度** | Whittle 指数策略、睡眠‑唤醒调度、Gossip 版本年龄 | 10、20、21 |
| **量子信息检索** | QPIR、弱自对偶星积码 | 7 |
| **缓存与多媒体传输** | 位置相关码缓存、嵌入式多速率多播 | 8 |
| **安全与隐私泄露度量** | 密码实现信息泄露的累积子展开 | 6 |
| **系统可靠性 / 存储** | 降低读‑写延迟、退化读取友好 (DRF) 访问 | 5、16 |

可以看到，**信息论 / 编码**、**毫米波与 RIS** 以及 **AoI / 低功耗调度** 是当天最为集中、论文数量最多的三个热点。各方向之间出现了交叉：如 **Bayesian Optimization** 被用于 RIS 的未知 CSI 估计（4），而 **侧信息** 同时出现在分布式均值估计（9）和低功耗状态更新（20）的设计中。

---

## Ⅱ 代表性工作详解  

### 1. 信息论与纠错编码  

#### 1.1 反馈编码与容量逼近  
- **[1] A Practical Coding Scheme for the BSC with Feedback**  
  - **核心贡献**：将 Ahlswede 等人的 “rubber method” 用于二元对称信道（BSC），并给出一种实际可实现的编码方案。  
  - **方法要点**：通过针对特定 *k‑阶马尔可夫链* 设计的 **算术解码器** 生成“骨架”序列；随后在 BSC 上进行实际传输。  
  - **理论结果**：在某些参数下，方案在强意义上接近信道容量的最优性能。  

#### 1.2 光通信功率约束下的容量分析  
- **[2] First- and Second-Moment Constrained Gaussian Channels**  
  - **核心贡献**：在 IM/DD 可见光通信 (VLC) 系统中，分别对 **峰值约束、第一矩约束、第二矩约束** 推导了高/低 SNR 极限容量。  
  - **关键发现**：在低 SNR 极限下，**第一矩与第二矩约束永远不会同时激活**；而在高 SNR 极限，二者仅在少数情形共同生效。第二矩约束在低 SNR 时更为严格。  

#### 1.3 MDS 阵列码访问带宽下界  
- **[5] Lower Bound on the Optimal Access Bandwidth of (K+2,K,2)-MDS Array Code with Degraded Read Friendly**  
  - **核心贡献**：针对 **2 冗余节点、子分段度 2** 的 DRF‑MDS 阵列码，给出了 **访问带宽的理论下界**。此下界直接关联到退化读取（degraded read）延迟。  

#### 1.4 Reed‑Solomon 码的 Gröbner 基解码  
- **[12] Decoding Reed–Solomon codes by solving a bilinear system with a Gröbner basis approach**  
  - **核心贡献**：将 RS 码的译码问题形式化为 **双线性方程组**，随后利用 **Gröbner 基** 求解。  
  - **技术亮点**：对比一般双线性系统的指数复杂度，此特例在 **苏丹半径 (Sudan radius)** 以内可在 **多项式时间** 完成求解；超过该半径时还能自动恢复用于提升至 **Johnson 半径** 的多项式恒等式，从而得到更强的解码能力。实验表明，在部分情况下可纠正略多于 Johnson 半径的错误。  

#### 1.5 Gabidulin 码在空间对称误差下的解码  
- **[13] Decoding of Space‑Symmetric Rank Errors**  
  - **核心贡献**：针对 **空间对称误差**（行列空间相同）构造的 **Gabidulin 码**，证明在 **高概率** 下可解码至 **2(n‑k)/3** 的秩错误，使用 **弱自正交基** 作为定位子。  

#### 1.6 受限错误集合的最小字母表  
- **[14] Minimizing the alphabet size in codes with restricted error sets**  
  - **核心贡献**：将 **最小字母表大小** 与表征指定错误模式的 **超图** 的组合性质关联；进一步阐明 **误差‑擦除等价** 并给出 **非线性码优于线性码** 的上界。  
  - **拓展**：考虑允许小概率解码失误的近似超图着色问题，为实际系统（如无线、闪存）提供更小字段的码实现方案。  

#### 1.7 多重交叉插入/删除纠错码  
- **[16] Multiple Criss‑Cross Insertion and Deletion Correcting Codes**  
  - **核心贡献**：定义 **t‑交叉删除**（任意 t_r 行 + t_c 列，t_r+t_c = t）并证明 **插入/删除纠错** 与 **行/列擦除纠错** 等价。给出冗余下界 **tn + t log n – log(t!)**。  
  - **构造要点**：利用 **系统二进制 t‑删除纠错码** 确定行/列索引，再用 **Gabidulin 码** 完成擦除纠错，实现 **冗余上界 tn + O(t² log² n)**。  

#### 1.8 广义 Goppa 码与 McEliece  
- **[19] Decoding of (Interleaved) Generalized Goppa Codes**  
  - **核心贡献**：推导 **二进制广义 Goppa 码** 的 **奇偶检查矩阵**（适用于任意度的定位多项式），并通过 **定位子精选** 改进 **最小汉明距离下界**。  
  - **算法**：提供 **二次时间** 的译码器，可纠正至 **距离的一半**；对 **交错广义 Goppa 码** 给出 **联合译码**，在概率上突破半距离限制。实验展示了对 **Classic McEliece** 后量子密码系统的适配潜力。  

### 2. 毫米波与 RIS 物理层创新  

#### 2.1 反馈延迟对交互式波束对齐的影响  
- **[3] On Single‑User Interactive Beam Alignment in Millimeter Wave Systems: Impact of Feedback Delay**  
  - **核心贡献**：在 **固定反馈延迟** 条件下，对 **交互式波束对齐 (BA)** 进行建模。把反馈序列视作 **源编码** 的码字，发现它们构成 **d‑unimodal 码**。  
  - **理论成果**：基于 d‑unimodal 码的性质推导 **期望波束宽度的下界**，证明相较于不考虑延迟的现有 BA 方法，可在相同期望不确定区宽度下 **缩短对齐时长**。  

#### 2.2 RIS‑辅助下行传输的 Bayes 优化框架  
- **[4] Reconfigurable‑intelligent‑surface‑assisted Downlink Transmission Design via Bayesian Optimization**  
  - **核心贡献**：在 **RIS 无 RF 链路**、**CSI 不可得** 的情形下，采用 **贝叶斯优化 (Bayesian Optimization)** 作为 **黑盒函数** 的搜索手段。  
  - **实现细节**：把 **波束形成向量、相位移、接收滤波器** 视为输入；把 **用户在训练符号上的 MSE** 作为反馈值。通过 **高斯先验** 与 **Acquisition function** 迭代更新查询点，且把 **功率约束** 用 **球坐标** 表示，使原约束问题转化为 **无约束优化**。  
  - **实验**：在下行数据传输、能量传输以及公平性场景中均验证了 **收敛快、性能优** 的效果。  

#### 2.3 采用 LIDAR 辅助的联邦 mmWave 波束选择  
- **[18] Federated mmWave Beam Selection Utilizing LIDAR Data**  
  - **核心贡献**：利用车载 **LIDAR** 侧信息联合 **联邦学习** 训练 **共享神经网络** 来预测最优波束，显著降低波束搜索开销。  
  - **技术创新**：提出 **轻量化卷积神经网络 (CNN)** 分类器和 **LIDAR 预处理** 流程，使得 **模型大小与计算复杂度** 均低于已有方案，同时保持更高的 **准确率**。  

#### 2.4 衰落依赖结构与正零失效率 (ZOC)  
- **[11] On Fading Channel Dependency Structures with a Positive Zero‑Outage Capacity**  
  - **核心贡献**：在 **慢衰落、恒功率、无完美 CSI** 条件下，借助 **Copula** 方法构造 **通道增益的依赖结构**，从而实现 **正的零失效率容量 (ZOC)**。  
  - **结果**：对 **MRC** 与 **SC** 两种合并方式均给出 **正 ZOC** 的可实现集合；对 **Rayleigh** 与 **Nakagami‑m** 衰落给出 **明确的数值上界**，证明在特定依赖结构下可以 **无需重传** 实现可靠通信。  

#### 2.5 反馈容量与 Kalman 滤波的关联  
- **[17] Feedback Capacity of Parallel ACGN Channels and Kalman Filter: Power Allocation with Feedback**  
  - **核心贡献**：将 **并行加色噪声高斯通道 (ACGN)** 的 **反馈容量** 与 **Kalman 滤波** 的递归结构对应，得到 **容量下界** 与 **对应的递归编码/功率分配策略**。  
  - **特例**：在 **并行 AWGN 反馈** 场景下，递归编码退化为 **反馈“水填” (water‑filling) 功率分配**，与已知单通道结果一致。  

### 3. 分布式学习、估计与低功耗调度  

#### 3.1 带侧信息的分布式均值估计  
- **[9] Improved Communication Efficiency for Distributed Mean Estimation with Side Information**  
  - **核心贡献**：在 **服务器拥有侧信息**（如历史均值或上一次通信的结果）的情形下，提出基于 **r‑比特 Wyner‑Ziv** 估计器的 **改进方案**。  
  - **创新点**：同时利用 **客户端数据与服务器侧信息的相关性** 以及 **不同客户端之间的相互关联**，在不作概率假设的前提下降低通信成本。  
  - **理论**：给出 **误差上界** 并据此设计 **两套参数选取算法**，明确在何参数区间该方案优于原始 Mayekar 等人的方法。  

#### 3.2 Bayesian 优化用于 RIS（已在 2.2 中阐述）  

#### 3.3 低功耗状态更新的睡眠‑唤醒调度  
- **[20] Low‑Power Status Updates via Sleep‑Wake Scheduling**  
  - **核心贡献**：针对 **大量低功耗节点** (如传感器) 的 **AoI** 优化，提出 **睡眠‑唤醒** 参数的 **两层嵌套凸优化**（当感知时间为 0 时）以及 **近似非凸求解**（感知时间 > 0）。  
  - **强化学习**：当 **平均传输时长未知** 时，引入 **RL** 算法实现 **在线学习** 参数并同步生成 **接入控制**。通过 **regret** 分析保证 **性能间隙** 与已知参数下的最优解相差甚微。  
  - **实验**：NS‑3 仿真表明在保证 **10 年电池寿命** 的前提下，所提调度显著降低 **峰值 AoI**。  

#### 3.4 Age‑of‑Information 的 Whittle 指数策略全局最优性  
- **[10] On the Global Optimality of Whittle's index policy for minimizing the age of information**  
  - **核心贡献**：针对 **仅部分用户能同时传输** 的不可靠信道，提出 **全局最优性证明**：在 **大用户数极限** 下，**Whittle 指数** 策略实现 **AoI** 的 **渐近最优**。  
  - **方法亮点**：使用 **高阶数学技巧**（不依赖任何特定假设）给出 **下界** 与 **上界** 的匹配，形成 **严格的渐近最优性** 结论。数值实验验证了 **有限用户** 场景下的 **优秀表现**。  

#### 3.5 Gossip 网络中的版本年龄  
- **[21] The Age of Gossip in Networks**  
  - **核心贡献**：在 **记忆无关 Gossip 协议** 下，定义 **版本年龄**（离最新版本的“版本数”），给出 **平均版本年龄** 的计算方法。  
  - **结果**：在 **完全图**（对称更新率）中，**平均年龄随网络规模对数增长**，提供了 **大规模信息扩散** 的理论上界。  

### 4. 量子信息检索  

- **[7] High‑Rate Quantum Private Information Retrieval with Weakly Self‑Dual Star Product Codes**  
  - **核心贡献**：在 **量子 PIR (QPIR)** 场景中，基于 **弱自对偶广义 Reed–Solomon (GRS) 星积码** 的 **稳定子形式**，实现 **任意 1 ≤ t ≤ n‑k** 个串通服务器下的 **高检索率**。  
  - **比较优势**：相较于经典 PIR 与此前的量子编码方案，新方案的 **检索率** 更高，且对 **服务器串通数 t** 的限制更宽松。  

### 5. 缓存与多媒体传输  

- **[8] Non‑Symmetric Coded Caching for Location‑Dependent Content Delivery**  
  - **核心贡献**：针对 **沉浸式/
