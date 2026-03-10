# 2026-03-06 · cs.IT · Part 1/1

> 论文数：9 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑03‑06 cs.IT 研究动态报告  

**数据来源**：当天 arXiv cs.IT 类别共 9 篇论文（标题 + 摘要）  
**撰写原则**  
- 完全依据摘要，未出现的信息不作捏造。  
- 所有专有名词、模型、数据集、算法名称均保留原英文。  
- 结构层次分明，兼顾专业深度与非专业读者的可理解性。  

---

## 一、热点方向概览  

| 序号 | 方向 | 代表性论文（标题） |
|------|------|-------------------|
| 1 | **极大规模可重构智能表面（XL‑RIS）与近场物理层安全** | “Beamforming Optimization for Extremely Large-Scale RIS-Aided Near-Field Secure Communications” |
| 2 | **增强型、非对角 RIS（STAR BD‑RIS）建模与优化** | “STAR Beyond Diagonal RISs with Amplification: Modeling and Optimization” |
| 3 | **语义通信与干扰信道的博弈论协同设计** | “Distributed Semantic Alignment over Interference Channels: A Game-Theoretic Approach” |
| 4 | **连续孔径阵列（CAPA）在有线/无线保密通信中的性能分析** | “On the Secrecy Performance of Continuous-Aperture Arrays Over Fading Channels” |
| 5 | **分子扩散通信（MCvD）中的信号检测** | “Belief‑Adaptive MAP Detection for Molecular ISI Channels with Heteroscedastic Noise” |
| 6 | **准扭曲码（Quasi‑twisted codes）与可加常数循环码的代数联系** | “Quasi‑twisted codes and their connection with additive constacyclic codes over finite fields” |
| 7 | **DNA 数据存储中的覆盖深度（Coverage Depth）理论** | “The DNA Coverage Depth Problem: Duality, Weight Distributions, and Applications” |
| 8 | **MIMO 编码缓存（MIMO‑CC）中的非对称流分配与线性可解性** | “Asymmetric Stream Allocation and Linear Decodability in MIMO Coded Caching” |
| 9 | **并行高斯信道（如 OFDM）目标速率最小二乘功率分配** | “Target‑Rate Least‑Squares Power Allocation over Parallel Channels” |

> **总体趋势**：  
> - **RIS 系统向更大尺度、更复杂硬件（非对角耦合、放大）发展**，并同步考虑 **近场安全** 与 **功率/相位离散化** 的实现难题。  
> - **语义层面的协同与对抗** 逐步从信息论向 **博弈论** 与 **分布式优化** 跨越。  
> - **安全物理层** 研究从离散天线阵列向 **连续孔径阵列（CAPA）** 迁移，强调 **高‑SNR 多样性** 与 **空间自由度**。  
> - **非传统通信介质**（分子、DNA）进入信息论建模主流，出现 **噪声异方差** 与 **覆盖深度** 的专门分析。  
> - **缓存 + MIMO** 设计从对称流模型向 **非对称调度** 的实际可实现性迈进；而 **功率分配** 关注从 **容量最大化（水位）** 向 **目标速率追踪** 转向，提出了 **闭式解 + Lambert W** 的高效算法。  

下面分别在 **代表性工作**、**新颖方法**、**值得关注的趋势** 三个层面展开详细解读。

---

## 二、代表性工作与技术贡献  

### 1. 极大规模 RIS 与近场保密（Paper [1]）  
- **系统模型**：在 **XL‑RIS**（尺寸可达波长的数百倍）辅助的近场场景下，基站（BS）向合法用户发送信息，同时引入 **人工干扰（artificial jamming）** 抑制窃听者。  
- **目标**：最大化 **secrecy rate**（合法用户速率与窃听者速率之差）。  
- **关键技术**  
  - **交替优化（alternating optimization）** 将原非凸问题拆为：  
    1. **BS 预编码向量**的优化：利用 **加权最小均方误差（WMMSE）** 与 **连续凸近似（SCA）** 将问题转化为凸形式。  
    2. **XL‑RIS 相位矩阵**的优化：采用 **交替方向乘子法（ADMM）**，兼顾 **离散相位**（实际硬件只能取有限相位）约束。  
- **实验与发现**：在窃听者与合法用户同方向、且窃听者更靠近 XL‑RIS 时，仍能保持正的保密速率，验证了 **空间分辨率** 与 **人工干扰** 的协同效应。  

### 2. 带放大与非对角耦合的 STAR BD‑RIS（Paper [2]）  
- **系统模型**：提出 **simultaneous transmitting and reflecting beyond‑diagonal RIS (STAR BD‑RIS)**，每个单元具备 **放大（amplification）** 能力且可 **无损功率分裂（lossless power splitting）** 反射/透射。模型将耦合分解为三部分：  
  1. **对角增益矩阵**（放大）  
  2. **元素级反射/透射比例**（功率分裂）  
  3. **被动非对角耦合矩阵**（跨单元耦合）  
- **约束**：每元件的 **发射功率上限** 与 **整体 RIS 功率预算**（在协方差矩阵下）必须满足。  
- **算法框架**：  
  - 将 **下行总速率最大化** 转化为等价的 **加权最小均方误差（WMMSE）** 问题。  
  - **交替优化**：  
    * **MMSE 组合器** 与 **权值** 直接闭式更新。  
    * **波束形成器** 采用 **单一对偶变量** 的 **水位式（waterfilling‑like）** 更新。  
    * **放大系数** 通过满足发射上限的投影完成更新。  
    * **功率分裂比例** 通过 **循环坐标下降** 加 **全局接受检验**（global acceptance test）实现。  
    * **非对角耦合矩阵** 在 **复 Stiefel 流形** 上执行 **黎曼梯度（Riemannian gradient）** 步，并用 **QR / 极化（polar）回撤** 保持 **被动性（passivity）**。  
- **实验结果**：相较于传统 **被动 BD‑RIS**，该方案在 **sum‑rate** 上取得显著提升，验证了放大与非对角耦合的协同增益。  

### 3. 干扰信道中的分布式语义对齐（Paper [3]）  
- **背景**：**语义通信** 关注在传输前提取 “意义”，而不同设备的内部语义空间可能不一致，导致 **semantic mismatch**。在 **干扰信道（interference channel）** 中，多用户的信号相互扰动进一步放大该问题。  
- **模型**：针对 **线性 MIMO** 发射/接收端，构建 **非合作博弈（non‑cooperative game）**：每个用户是自私的玩家，分别优化 **传输策略** 与 **语义对齐策略**。  
- **理论贡献**：  
  - 给出 **Nash Equilibrium（NE）** 的 **存在性充分条件**，适用于 **点对点 MIMO** 的多用户情形。  
  - 推导了 **闭式解**，在每个玩家的最佳响应中同时考虑 **信息压缩率**、**干扰抑制** 与 **语义对齐误差**。  
- **仿真**：展示在 **目标导向（goal‑oriented）** 语义任务下，系统在 **压缩率**、**干扰抑制**、**语义对齐** 与 **任务性能（task performance）** 之间的权衡；验证了在有干扰的场景中，博弈论框架能够实现显著的 **语义协同** 效果。  

### 4. 连续孔径阵列的保密性能（Paper [4]）  
- **系统**：研究 **CAPA（continuous‑aperture array）** 作为发射天线，配合 **最大比传输（MRT）**，在 **Rayleigh 褪色** 环境中对 **wiretap channel** 进行保密分析。  
- **分析手段**：利用 **Mercer 定理** 与 **Landau 本征值定理** 推导 **Bob** 与 **Eve** 的 **SNR** 近似概率密度函数（PDF）。  
- **场景**：  
  1. 单一窃听者  
  2. 多个相互独立的窃听者  
  3. 多个协作窃听者（联合处理）  
- **主要结果**：  
  - 给出 **secrecy rate** 与 **secrecy outage probability（SOP）** 的解析式。  
  - 在高 SNR 区域得到 **斜率（slope）**、**功率偏移（power offset）**、**分集阶（diversity order）** 与 **阵列增益（array gain）**。  
  - 证明 **CAPA** 在三种窃听者模型中均保持相同的 **高‑SNR 斜率** 与 **分集阶**（等价于空间自由度），但 **单 Eve** 场景下的 **功率偏移** 最小、**阵列增益** 最大。  
- **对比**：与 **半波长离散阵列** 相比，CAPA 在 **secrecy rate** 更高、**SOP** 更低，凸显了 **连续孔径** 的保密优势。  

### 5. 分子扩散通信的自适应 MAP 检测（Paper [5]）  
- **问题**：在 **Molecular communication via diffusion (MCvD)** 中，**ISI** 与 **状态依赖噪声（heteroscedastic noise）** 同时出现，传统检测器（固定阈值、均衡）未能利用噪声方差随历史状态的变化。  
- **提出方法**：  
  1. **Belief‑Adaptive MAP (BA‑MAP)**：在每个符号时根据信道当前的 **后验信念（belief）** 计算 **自适应阈值**，实现 **状态感知的 MAP 检测**。  
  2. **Soft BA‑MAP**：对所有可能的 ISI 状态进行 **混合对数似然比（mixture log‑likelihood ratios）** 加权，保留软信息供后续译码使用。  
- **性能**：仿真与信息论分析表明，相比于传统 **equalization** 与 **fixed‑threshold** 检测，二者在 **吞吐量（throughput）** 上提升最高可达 **100 %**，在实际 MCvD 参数下表现尤为突出。  

### 6. 准扭曲码与可加常数循环码的代数等价（Paper [6]）  
- **核心贡献**：  
  - 给出 **quasi‑twisted (QT) 码** 在 **有限域 \(\mathbb{F}_q\)** 上的 **多项式表征**，并系统化其 **欧几里得（Euclidean）**、**Hermitian** 与 **symplectic** 对偶形式（针对指数 2 的 QT 码）。  
  - 建立 **QT 码 (长度 \(lm\)，指数 \(l\))** 与 **可加 constacyclic 码（additive constacyclic codes）**（长度 \(m\)，基域 \(\mathbb{F}_{q^l}\)）之间的一一对应。  
  - 通过 **迹内积（trace inner product）** 与 **欧几里得／symplectic 内积** 的对应关系，证明 **求可加 constacyclic 码的迹欧几里得/迹 Hermitian 对偶** 与 **求相应 QT 码的欧几里得/对称对偶** 本质等价。  
- **意义**：为 **码的构造**、**对偶判定** 与 **自正交（self‑orthogonal）** 条件提供统一代数框架，便利了后续 **量子纠错码** 与 **安全编码** 的设计。  

### 7. DNA 数据存储的覆盖深度理论（Paper [7]）  
- **背景**：在 **DNA 数据存储** 中，读取（sequencing）过程需要足够的 **coverage depth**（每条编码链被读取的次数）才能保证完整恢复。  
- **理论工具**：  
  - 将 **覆盖深度** 等价为 **随机抽取列形成满秩所需的期望次数**，即 **线性码的生成矩阵** 的列抽样问题。  
  - 通过 **对偶性（duality）** 与 **扩展权重分布（extended weight enumerator）** 推导通用公式，针对 **simplex、Hamming、三元 Golay、扩展三元 Golay、一级 Reed‑Muller** 等经典码给出 **闭式覆盖深度**。  
- **总体表达式**：覆盖深度与 **更高域扩展码的权重分布** 有直接关系，提供了从 **码的结构** 到 **读写成本** 的桥梁。  

### 8. MIMO 编码缓存中的非对称流分配（Paper [8]）  
- **问题**：在 **MIMO‑coded caching (MIMO‑CC)** 中，传统研究假设 **对称流分配**（每用户分配相同的数据流）来简化 **DoF**（Degrees‑of‑Freedom）分析与线性接收器设计。实际系统往往需要 **非对称（asymmetric）** 的流调度以匹配用户需求或信道条件。  
- **主要贡献**：  
  - 推导了 **基于每用户流分配** 的 **线性可解性判据**，该判据在 **对称** 与 **非对称** 两类 **比特层缓存（bit‑level coded caching）** 方案中均成立。  
  - 基于该判据提出 **启发式的 MIMO‑CC 交付与调度框架**：在满足线性可解性的前提下允许 **不均匀流分配**，显著扩大 **可实现 DoF 区域**。  
- **实验**：仿真展示相对于对称受限的基准方案，非对称调度能够在相同 SNR 条件下提升 **系统吞吐量** 与 **DoF**。  

### 9. 目标速率最小二乘功率分配（Paper [10]）  
- **场景**：在 **并行高斯信道**（如 **OFDM 子载波**）中，每条子信道有预设的 **目标谱效率 \(T_i\)**，希望在总功率约束下使实际速率 **\(\log_2(1+a_i P_i)\)** 与目标最接近（最小化平方偏差）。  
- **理论发现**：  
  - 最优解 **从不超过** 任意目标（即不出现“超额”），并且当全部目标在总功率下可实现时，**可能留下未使用的功率**——这与传统 **水位（water‑filling）** 完全不同。  
  - 通过 **KKT 条件** 推导出 **闭式表达**：对每个 **激活子集**（即实际使用功率的子信道），解可用 **Lambert W** 函数表示；剩余的对偶变量通过 **单维单调二分** 求解。  
- **算法复杂度**：\(O(N\log(1/\varepsilon))\)，在 **\(N=1024\)** 时相
