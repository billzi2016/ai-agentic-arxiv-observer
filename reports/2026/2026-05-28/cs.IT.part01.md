# 2026-05-28 · cs.IT · Part 1/1

> 论文数：13 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑05‑28 cs.IT 领域每日研究动态报告**  
（共 13 篇论文，全文基于摘要原文撰写，未加入任何推断或假设）

---

## 一、今日热点方向概览  

| 方向 | 代表性论文 | 关键技术关键词 |
|------|------------|---------------|
| **编码理论 & 信息论** | ① 《On the Maximal Length of MDS Elliptic Codes》 ② 《List Recovery for Random Low‑Rate Linear Codes》 ③ 《Majorization precursors to supermodularity and subadditivity on the majorization lattice》 | MDS 椭圆码、最大长度界、列表恢复、低率线性码、主要子模性、Tsallis / Rényi 熵 |
| **下一代无线接入 & ISAC** | ② 《User‑Centric Clustering for uRLLC in Cell‑Free RAN via Extreme Value Theory》 ③ 《Rate Maximization for Multi‑Waveguide PASS》 ④ 《A Unified Two‑Stage Generative Diffusion Framework for Channel Estimation and Port Selection in Multiuser MIMO‑FAS》 ⑦ 《Tackling Interference in HAPS Networks via Angular‑Aware Clustering and RSMA》 ⑧ 《On the Effect of Pulse Shaping Filters in Zak‑OTFS Waveform for Radar Sensing》 ⑨ 《Gesture‑Aware Indoor THz ISAC Systems for Adaptive Resource Allocation》 ⑩ 《CRB‑Guided Framework Design and Resource Allocation for Indoor mmWave ISCC Systems》 ⑪ 《Low‑Overhead Receiver Design for Data‑Dependent Superimposed Training via Deep Learning》 | uRLLC、极值理论、Pinching‑Antenna‑System（PASS）、生成式扩散模型、流体天线（FAS）、RSMA、角度感知聚类、Zak‑OTFS、THz 手势感知、Cramer‑Rao‑Bound 导向资源分配、Superimposed Training、Vision‑Transformer 接收机 |
| **安全分布式推断** | ⑥ 《Secure Distributed Hypothesis Testing》 | 私密同步消息（PSM）、单比特共享密钥、信息保密 |
| **数据结构 & 存储优化** | ⑤ 《Using Set Shaping Theory to Trade RAM Accesses for CPU Computation》 | Set Shaping Theory（SST）、哈希预处理、查询尾延迟、元数据标签 |

总体来看，**信息论/编码**仍是理论核心；**无线/ISAC**在多模态感知、极端可靠性与机器学习融合方面呈现爆发；**安全推断**与**存储结构**则围绕资源、高效与保密展开细分创新。

---

## 二、编码理论与信息论新进展  

### 1. MDS 椭圆码的最长可达长度（论文 ①）  

- **研究问题**：给定有限域 \(\mathbb{F}_q\) 上的椭圆曲线 \(E\)，求出维数为 \(k\) 的 **最大距离可分（MDS）椭圆码** 的**最长码长** \(\operatorname{MEC}(k,q)\)。  
- **已知背景**：前人已证明在 \(q\ge 289\) 且 \(3\le k\le (q+1-2\sqrt q)/10\) 时 \(\operatorname{MEC}(k,q)\le \frac{q+1}{2}+\sqrt q\)，且对奇数 \(k\) 与奇数平方 \(q\) 可达到该界。  
- **关键贡献**：  
  1. **奇偶性完整划分**：对 **偶数维度 \(k\)**、**非平方 \(q\)**，以及 **特征 2 的域** 进行系统分析。  
  2. **限制点集合**：当码的支撑集合 \(G\) 只包含 \(\mathbb{F}_q\)‑有理点时，界被收紧为 \(\frac{q+1}{2}+\sqrt q-1\)。  
  3. **构造性上界匹配**：在不限制支撑点的情况下，构造出 **偶数 \(k\)** 的 MDS 码，仍能达到 \(\frac{q+1}{2}+\sqrt q\)。  
  4. **统一表达式**：对所有 \(q\) 给出  
     \[
     \operatorname{MEC}(k,q)=
     \begin{cases}
       \displaystyle\frac{q+1+\lfloor2\sqrt q\rfloor}{2}, & q+1+\lfloor2\sqrt q\rfloor \text{ 为偶数}\\[6pt]
       \displaystyle\frac{q+\lfloor2\sqrt q\rfloor}{2},   & \text{否则}
     \end{cases}
     \]
- **意义**：彻底解决了椭圆曲线 MDS 码最长码长的 **紧致性问题**，为基于代数几何的纠错码设计提供了明确的上限与可达构造。

### 2. 随机低率线性码的列表恢复（论文 ②）  

- **核心概念**：**列表恢复**是错误更正的推广：在每个坐标给出一个候选列表，接收端需在所有候选集合的笛卡尔积中找到合法码字。  
- **主要定理**：对任意固定维度 \(d\)、错误率 \(\alpha\) 与容差 \(\varepsilon\)，当 **素数域** \(\mathbb{F}_p\) 足够大时，随机选取的 \(d\) 维线性码几乎必然满足  
  \[
  (\alpha,\ell,\tfrac{1+\varepsilon}{1-\alpha}\ell)\text{-list recoverable},
  \]
  其中列表大小 \(\ell\) 可高达 \(2^{O_{\alpha,\varepsilon,d}(n/\log n)}\)。  
- **技术手法**：借鉴 Matoušek‑Prívětivý‑Škrovon 在投影重建中的 **图论证书**、**非零行列式判据** 与 **Schwartz‑Zippel 引理**，构造出一种 **确定性判定** 方法，证明随机码在极大列表规模下仍保持强恢复能力。  
- **下界匹配**：证明任何维数 \(\ge 2\) 的线性码若列表规模 \(\ell \ge 2^{\Omega_{\alpha,\varepsilon}(n)}\) 则不可能满足相同的列表恢复参数，表明上面的正向结果在指数尺度上几乎是最优的。  
- **影响**：为 **低率（large‑n, small‑k）** 线性码在高噪声、列表解码等场景提供理论保障，推动了 **纠错码在分布式存储与网络编码** 中的实际应用。

### 3. 主导格（majorization lattice）上的超模性与次可加性（论文 ③）  

- **数学框架**：在 **主导关系**（majorization）诱导的格结构上，研究 **超模性（supermodularity）** 与 **次可加性（subadditivity）** 的根本起因。  
- **创新概念**：提出两类 **“precursor”**（前置）主导关系，能够**直接推导**所有 **concave function 求和**（称为 **sum‑concave functions**）在该格上必为 **超模且次可加**。  
- **具体成果**：  
  1. 证明 **Tsallis 熵**（所有 \(\alpha\)）与 **Rényi 熵**（\(\alpha>1\)）在主导格上 **严格次可加**；  
  2. 进一步证明 **Tsallis 熵**（因而包括 **Shannon 熵**）在该格上 **严格超模**；  
  3. 对 Shannon 熵的已知超模/次可加性质提供更加结构化的解释与更强的不等式。  
- **可能应用**：该结构性认识对 **信息不等式、资源分配、网络流量调度** 等需要利用函数的 **边际递增/递减** 特性的领域具有潜在的理论支撑。

---

## 三、下一代无线接入与 ISAC 系统（13 篇中 9 篇）  

### 3.1 可靠性与极端延迟：uRLLC 与极值理论（论文 ②）  

- **场景**：B5G/6G 中的 **超可靠低时延通信（uRLLC）**，目标是 **极低的尾部延迟**（如 99.999% 可靠性），而传统的 **平均指标** 难以捕获罕见但致命的极端事件。  
- **方法创新**：  
  1. 将 **极值理论（Extreme Value Theory, EVT）** 中的 **Peaks‑Over‑Threshold（POT）模型** 引入 **队列延迟尾部概率** 的分析。  
  2. 在 **有限块长（Finite Blocklength, FBL）** 传输模型下，构造 **尾风险感知的用户中心聚类**，动态决定哪些基站（AP）加入同一用户的协作集合。  
  3. 把 **能效（Energy Efficiency, EE）最大化** 与 **尾部延迟约束** 融合，形成 **Lyapunov 优化 + 连续凸逼近（SCA）** 的在线求解算法。  
- **实验发现**：相比只考虑平均延迟的基线，提出的框架在 **极端延迟事件**（如 99.999% 分位）上降低数十倍，同时保持或提升整体能效。  
- **行业意义**：为 **工业自动化、车联网、远程手术** 等对极端可靠性有严格要求的场景提供了 **统计学上可验证的设计工具**。

### 3.2 可调天线与波导系统：PASS 与流体天线（论文 ③、④）  

| 论文 | 关键技术 | 主要贡献 |
|------|----------|----------|
| ③ 《Rate Maximization for Multi‑Waveguide PASS》 | Pinching‑Antenna System (PASS)；**层次用户调度（HUS）**；功率分配 + 天线位置一维搜索 | 1. 明确建模 **波导内部传播损耗** 与 **耦合效应**；2. HUS 通过 **最小化用户‑波导距离平方和** 同时实现路径损耗降低与干扰抑制；3. 联合功率分配采用 **拉格朗日对偶 + 分式规划**，得到闭式或低复杂度数值解；4. 实验显示 HUS 明显优于随机配对，功率分配方案优于最大比传输（MRT）。 |
| ④ 《A Unified Two‑Stage Generative Diffusion Framework for Channel Estimation and Port Selection in Multiuser MIMO‑FAS》 | Fluid Antenna System (FAS)；**两阶段扩散模型**（连续流式 + 离散扩散） | 1. 将 **高维 CSI 采样** 与 **离散端口选择** 统一为 **MAP 推断**，通过 **plug‑in approximation** 分解为两步采样；2. **Stage I**：使用 **连续 flow‑based diffusion** 作为 2‑D FAS 信道的隐式先验，配合 **并行导引采样** 实现在 **极低子抽样率** 下的准确信道重构；3. **Stage II**：训练 **离散扩散模型**，结合 **启发式标签监督** 与 **强化学习微调**，克服传统启发式搜索的局部最优；4. 仿真显示在最小可达速率方面同时提升信道估计精度与全局最优端口配置。 |

- **共性洞察**：两篇工作都聚焦 **硬件可调（可动天线/波导）** 所带来的 **高维状态空间** 与 **组合优化难题**，分别采用 **层次调度 + 传统优化** 与 **生成式扩散模型 + 强化学习** 两种截然不同的思路，实现 **从物理层到资源层的端到端协同**。

### 3.3 空中平台（HAPS）与角度感知聚类（论文 ⑦）  

- **系统模型**：单座 **高空平台站（HAPS）** 通过多波束向地面用户下发服务，受限于 **少量正交资源块（RB）**。  
- **核心技术**：  
  1. **角度感知聚类**：利用用户的 **方位角信息** 将相邻角度用户划分为同一簇，降低 **波束间干扰**。  
  2. **干扰感知 RB 分配**：在簇内部进行 **资源块调度**，最大化同簇用户的 **光谱效率**。  
  3. 引入 **率分割多址（Rate‑Splitting Multiple Access, RSMA）** 对每个 RB 进行 **内部干扰管理**，实现对 **信号公共/私有分量** 的灵活分配。  
- **实验结果**：与传统仅基于距离或随机分配的基线相比，**每用户光谱效率**提升约 25%~35%，且在 **强 LoS** 环境下的 **干扰抑制** 更为显著。  
- **意义**：展示了 **空间几何信息（角度）** 与 **高级多址技术（RSMA）** 的深度耦合，为 **空地协同网络** 的干扰治理提供了新思路。

### 3.4 波形设计与雷达感知（论文 ⑧）  

- **研究对象**：基于 **Zak‑OTFS**（Zak 变换下的正交时频分复用） 的雷达波形，关注 **脉冲成形滤波器** 对 **自歧义函数（self‑ambiguity function）** 的影响。  
- **对比滤波器**：  
  - **Gaussian**（已有工作，低旁瓣、主瓣宽）  
  - **sinc**（锐利主瓣）  
  - **Gaussian‑sinc (GS)**（兼具两者特性）  
- **理论贡献**：推导 **sinc** 与 **GS** 过滤器下 **Zak‑OTFS** 波形的闭式 **自歧义函数**，并分析主瓣宽度、旁瓣水平与 **目标密度**（稠
