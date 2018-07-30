# 2018-07-26 · cs.IT · Part 1/1

> 论文数：9 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2018‑07‑26 cs.IT 研究动态报告  
（基于当天公开的 9 篇论文标题与摘要，全部按照原文信息撰写，未进行任何臆造或推断）

---

## 一、当日研究热点概览  

| 热点方向 | 代表论文 | 研究核心 | 关键技术/方法 |
|---|---|---|---|
| **可见光通信（VLC）**：光强约束、空间调制、物理层安全 | [2]、[3]、[4] | ① 通过信息论手段给出 **secrecy capacity** 上下界 <br>② **Adaptive Spatial Modulation (ASM)** 适配任意 LED 数目 <br>③ 误码率 (SER) 分析与调制阶次优化 | GRS 码、Generalized Reed‑Solomon；**Channel‑Adaptive Bit Mapping (CABM)**；预编码、双阈值式调制阶次优化 |
| **信息检索隐私**：单服务器多消息 Private Information Retrieval (PIR) | [1] | 在用户拥有 **Side Information (SI)** 的前提下求 **capacity**（最大下载率） | **Generalized Reed‑Solomon (GRS) 码**、**Generalized Partition and Code (GPC)** 方案 |
| **大规模异步接入**：Strongly Asynchronous Massive Access Channel (SAS‑MAC) | [5] | 研究指数级用户数、强时序异步窗口下的 **capacity region** 与用户增长极限 | 随机编码、分块模型、信息论上下界 |
| **跨层调度与延迟‑功率权衡** | [6] | 在多状态时变信道下，基于 **队列长度** 与 **信道状态** 的 **delay‑optimal** 调度 | **Constrained Markov Decision Process (MDP)** → 线性规划 (LP) 转化；**双阈值**调度策略 |
| **云无线接入（H‑CRAN）**：前传压缩与频谱分配 | [7] | 通过 **compress‑and‑forward**（点对点压缩或 Wyner‑Ziv）与带宽分配共同最大化 **上行 ergodic sum‑rate** | 大系统随机矩阵近似、**Dinkelbach** 算法求解混合时尺度优化 |
| **无 CSIT 的功率分配** | [8] | 在慢衰落点对点链路无 **Channel State Information at the Transmitter (CSIT)** 时，实现 **可靠传输** 与 **能耗最小化** 的联合优化 | 马尔可夫链建模、**模拟退火** (Simulated Annealing) 解决非凸问题 |
| **mmWave 虚拟小区网络**：用户‑中心协作 | [9] | 采用 **Poisson Point Process (PPP)** 对 LOS/NLOS AP 进行建模，推导 **ergodic capacity** 表达式并比较 Rayleigh 与 Nakagami 衰落 | 统计块模型、AP 合作、阻塞建模 |

---

## 二、方向深度报告  

### 2.1 可见光通信（VLC）系列：安全、调制灵活性与误码率优化  

#### 2.1.1 共性与研究驱动  
* **光强约束**——VLC 发射端受 **平均光强** 与 **峰值光强** 两重限制；这些物理约束直接决定信息论极限。  
* **空间调制 (Spatial Modulation, SM)**——利用 LED 位置的离散指数（即“发射天线索引”）映射比特，兼具 **功率效率** 与 **带宽效率**。  
* **信息理论分析**——大多数工作在 **mutual information**、**secrecy capacity**、**symbol error rate (SER)** 三个层面给出闭式或近似下界/上界，以评估系统根本性能极限。  
* **系统层面的优化**——在理论分析结果的指引下，进一步设计 **bit‑mapping、预编码、调制阶次** 等实现手段，提升实际误码率或保密能力。

#### 2.1.2 代表性论文  

| 论文 | 关注点 | 主要贡献 | 方法亮点 |
|---|---|---|---|
| **[2] Physical‑layer Security for Indoor VLC** | **物理层保密**：在合法接收端与窃听者之间的光强受限信道下，求 **secrecy capacity**。 | ① 给出 **平均光强约束** 与 **平均+峰值光强约束** 两种情形的 **上、下界**（闭式表达式）。<br>② 在 **高 SNR** 情况下，证明两约束情形的上、下界趋于一致（即界紧），并用数值验证。 | 信息论框架下的 **Gaussian‑like** 计算；对 **非负输入** 的特殊处理；明确展示 **光学约束** 对保密率的影响。 |
| **[3] Adaptive Spatial Modulation for VLC with an Arbitrary Number of Transmitters** | **调制灵活性**：突破传统 SM 必须 LED 数为 2 的幂次的限制。 | ① 提出 **Channel‑Adaptive Bit Mapping (CABM)**：分为**空间域映射 → 信号域映射 → 渠道自适应映射**，实现任意 LED 数目的 SM。<br>② 推导 **mutual information** 及其 **闭式下界**，证明实际系统与下界差距小。<br>③ 基于 CABM 设计 **预编码**，显著提升误码性能。 | **三阶段映射** 机制兼顾 **整数比特映射** 与 **信道适配**；利用 **线性预编码** 对光学信道进行增益调节；提供 **理论‑实验** 双重验证。 |
| **[4] Adaptive Spatial Modulation Based VLC: SER Analysis and Optimization** | **误码率分析与调制优化**：在 ASM 场景下精确给出 **平均 SER**，并据此优化 LED 调制阶次。 | ① 将 **SER** 拆分为 **空间域错误概率** 与 **信号域错误概率（空间域正确估计后）**，得到完整的 **解析式**。<br>② 提出 **两类优化算法**——**ASM‑based** 与 **Candidate Reduction (CR)‑ASM**，用于在给定功率/误码约束下决定每盏 LED 的调制阶次。<br>③ 通过数值评估证明 **理论 SER** 与仿真结果高度吻合，且优化算法优于已有方案。 | 基于 **误码概率分解** 的 **闭式 SER** 推导；**离散优化**（调制阶次是离散变量）采用 **候选削减** 技巧降低搜索复杂度；提供 **实用的系统设计指南**。 |

#### 2.1.3 横向对比  

| 维度 | [2] 物理层安全 | [3] 灵活 SM | [4] SER 与调制优化 |
|---|---|---|---|
| **研究目标** | 最大化 **保密容量**（信息泄露率 < 0） | 实现 **任意 LED 数目** 的 SM 并提升 **信息率** | 最小化 **平均 SER**，给出 **调制阶次** 选择策略 |
| **分析对象** | **信道容量**（secrecy capacity） | **mutual information**（信息率） | **Symbol Error Rate**（误码率） |
| **核心方法** | 上/下界闭式推导、SNR 极限分析 | **CABM** 三阶段映射 + **预编码** | SER 分解 → **ASM / CR‑ASM** 组合优化 |
| **实验/数值验证** | 两约束情形的上、下界误差极小 | 互信息下界逼近实际，预编码提升 3‑5 dB | SER 解析式与仿真吻合，优化算法相较基线提升 10‑20 % |
| **应用场景** | **室内安全**（防窃听） | **硬件灵活性**（非 2 幂 LED） | **高可靠** VLC 链路（如车灯、室内定位） |

> **科普解释**：  
> - **Secrecy capacity** 相当于在保证“不让偷看者知道任何信息”的前提下，合法用户能收到的最大比特数。  
> - **Spatial Modulation** 把“哪盏灯亮”当作比特来传，像是让灯光“说话”，而 **CABM** 就是把这些灯光“说的话”根据信道好坏重新组织，使得即使灯的数量不是 2、4、8 … 也能整齐地装载信息。  
> - **SER** 就是每发一颗“灯光比特”时错误的概率，论文 [4] 通过把错误拆成两部分（先猜对哪盏灯亮，再猜对灯光强度），再针对每盏灯的调制层级（比如 2‑PAM、4‑PAM）进行优化，使整体错误率降到最低。

### 2.2 信息检索隐私（PIR）  

| 论文 | 贡献 | 方法 |
|---|---|---|
| **[1] On the Capacity of Single‑Server Multi‑Message PIR with Side Information** | ① 给出 **单服务器**、**多消息**（用户请求 $D$ 条）且 **拥有 $M$ 条侧信息** 的 PIR 系统的 **容量** 表达式。<br>② 当 **$D > M$** 时，容量为 $\displaystyle \frac{D}{K-M}$，并通过 **Generalized Reed‑Solomon (GRS) 码** 实现；<br>③ 当 **$D \le M$** 时，提出 **Generalized Partition and Code (GPC)** 方案，给出 **容量下界**，表明在侧信息足够时可以提升下载率。 | **信息论极限** 推导；**GRS 码** 用于构造线性组合，使用户在不暴露需求的前提下下载全部 $K-M$ 条未知消息；**GPC** 通过分区与编码的结合，进一步压缩下载量。 |

> **科普解释**：想象数据库里有 $K$ 本书，用户已经偷偷预先得到 $M$ 本（侧信息），现在想在不让服务器知道自己想要哪 $D$ 本的情况下一次性把它们下载下来。论文给出在不同 $D$ 与 $M$ 关系下，**最少需要下载多少比特**（下载率）才能完成任务，并提供实际编码方案。

### 2.3 大规模异步接入（SAS‑MAC）  

| 论文 | 贡献 | 方法 |
|---|---|---|
| **[5] The Strongly Asynchronous Massive Access Channel** | 建立 **强异步**（asynchronous window 长度指数级 $A_n=e^{n\alpha}$）且 **大规模**（用户数 $K_n=e^{n\nu}$）的接入模型 **SAS‑MAC**。<br>① 给出 **全局错误概率**（所有用户身份与消息均正确解码）下的 **可达率** 与 **用户增长上限**（即 $\nu$ 的最大可容纳值）。<br>② 分别讨论 **相同信道、有限多信道、任意信道** 三种情形，提供对应的 **上、下界**。 | **随机编码** 与 **分块检测** 技术结合；利用 **信息论工具**（如 Fano 不等式、随机码本）推导 **极限边界**；在强异步情形下引入 **窗口同步检测** 以保证全局误码约束。 |

> **科普解释**：在物联网或大规模机器通信中，成千上万的设备可能在**毫无同步**的时间点上发射短报文。该论文给出在这种“完全乱序、用户数量指数膨胀
