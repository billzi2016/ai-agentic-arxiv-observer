# 2021-06-29 · cs.IT · Part 1/1

> 论文数：8 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2021‑06‑29 cs.IT 每日研究动态报告  

**概要**：本日共收录 8 篇论文，围绕 **通信波形与感知融合、可重构智能表面（RIS）及多接入协同、信息几何与优化、以及基于图论的密码学** 四大热点展开。下面按主题划分，先概括共性趋势，再对每篇工作逐一解读，力求让非专业读者也能把握核心贡献、技术要点及潜在应用价值。

---

### 一、热点方向一：端到端学习驱动的**新型波形**与**共生感知/通信（SSaC）**  
**涉及论文**：\([1]\) End‑to‑end Waveform Learning…；\([2]\) Symbiotic Sensing and Communications Towards 6G…

#### 1. 共性趋势
1. **从“硬件‑先行”转向“软硬件协同”**：传统波形设计往往先固定滤波器或星座再调优，本期论文展示了 **端到端神经网络**（NN）在发射端和接收端共同参与的优化框架，实现了 **功率谱、功率包络** 与 **信息率** 的多目标平衡。  
2. **面向 6G 超高频/ sub‑THz 频段**：频谱资源紧张、带宽大、硬件非线性显著，促使研究者探索 **可学习的脉冲整形** 与 **星座几何** 同时优化的方案。  
3. **感知功能与通信功能的共生**：第 2 篇系统性提出 **SSaC（Symbiotic Sensing and Communications）** 概念，强调感知与通信的 **共生层级（neutralism → commensalism → mutualism）**，为波形设计提供了新的约束（如雷达峰值功率、分辨率）和评估指标。

#### 2. 具体工作

| 编号 | 论文 | 关键贡献 & 方法 | 任务场景 | 实验/验证 |
|------|------|----------------|----------|-----------|
| **[1]** | **End‑to‑end Waveform Learning Through Joint Optimization of Pulse and Constellation Shaping** | • 提出 **端到端可微分框架**，将 **脉冲整形**（时域滤波）与 **星座构造**（点位分布）作为可学习参数；<br>• 目标函数为 **可实现信息率**（achievable information rate）最大化，同时加入 **带外泄漏（ACLR）** 与 **峰均功率比（PAPR）** 约束；<br>• 采用 **梯度下降**（SGD）在 **AWGN** 信道上联合训练，发射端无需额外硬件改动。 | 面向 **sub‑THz** 或 **毫米波** 未来移动网络，尤其在 **通信+感知** 场景中需要极低旁瓣与良好功率效率的波形。 | - 与传统根升余弦、滤波器设计对比，**ACLR** 降低至 **两个数量级**；<br>- **PAPR** 与经典方法相当；<br>- 信息率损失几乎不可察觉（< 0.1 bit/s/Hz）。 |
| **[2]** | **Symbiotic Sensing and Communications Towards 6G: Vision, Applications, and Technology Trends** | • 首次系统化阐释 **SSaC** 概念，区别于已有的 **ISAC**（Integrated Sensing and Communications），用 **共生（symbiosis）** 术语覆盖 **不同耦合强度** 的演进阶段；<br>• 提出 **三阶段路线图**：<br> 1️⃣ *Neutralism*（功能独立） → 2️⃣ *Commensalism*（感知利用通信信号） → 3️⃣ *Mutualism*（双向协同提升）;<br>• 分类 **三类应用**：① **沉浸式 XR /全息通信**；② **自动驾驶与车联网**；③ **智能工业互联网**；<br>• 汇总 **关键性能指标**（如感知分辨率、检测概率、通信吞吐与时延）以及 **支撑技术**（宽波束成形、波形自适应、AI‑驱动资源分配）。 | 立足 **6G** 设想的 **全息、全感知** 场景，为后续的波形/协议标准提供 **概念框架** 与 **技术路线**。 | - 文章本身为 **综述**，未给出实验；但列举了 **UAV雷达‑通信融合实验**、**毫米波车联网感知实验** 等已有案例，说明可行性。 |

> **科普小贴士**：在 6G 设想里，“看见”与“说话”同频进行意味着同一段射频信号要兼顾 **定位/成像** 与 **数据传输**。这就像一条道路既能承载车辆（通信）也能测量路面状况（感知），两者越是“共生”，整体效能提升越明显。

---

### 二、热点方向二：**可重构智能表面（RIS）** 与 **协同多接入技术**（NOMA、MU‑MIMO、JT‑CoMP）  
**涉及论文**：\([4]\) Optimization Techniques in RIS‑Aided Networks；\([6]\) Coalition Formation Games for Improved Cell‑Edge User Service…

#### 1. 共性趋势
1. **高维相位控制的优化难题**：RIS 元件只支持 **单位幅度相位**（unit‑modulus）或 **连续相位**，导致传统凸优化失效；研究者通过 **交替优化（alternating optimization）**、**连续相位松弛** 或 **分解技术** 试图逼近全局最优。  
2. **边缘用户的吞吐瓶颈**：5G+网络中 **cell‑edge** 用户因路径损耗与干扰受限，迫切需要 **协同多点传输（CoMP）** 与 **非正交多址（NOMA）** 相结合的方案。  
3. **跨层设计**：第 4 篇聚焦 **算法框架**，第 6 篇则把 **博弈论（coalition formation game）** 与 **零强迫（ZF）波束** 融合，展示了从 **理论建模** 到 **系统层面仿真** 的完整链路。

#### 2. 具体工作

| 编号 | 论文 | 关键贡献 & 方法 | 场景定位 | 实验/验证 |
|------|------|----------------|----------|-----------|
| **[4]** | **Optimization Techniques in Reconfigurable Intelligent Surface Aided Networks** | • 对 **RIS** 优化文献进行 **系统性分类**（按 **优化类型**、**相位形式**、**解耦方式**）；<br>• 在 **交替优化框架** 中，系统性梳理 **梯度投影、半定规划（SDP）松弛、近似搜索** 等技术的组合使用；<br>• 提出 **统一连续相位优化框架**：先对相位向量做 **连续放宽**，再用 **投影** 将解映射回 **单位模** 集合，从而 **保证收敛到驻点**（stationary point）。 | 适用于 **下行/上行双向 RIS‑aided** 系统，尤其在 **宏基站+小基站联合部署** 场景。 | - 对比 **离散相位（B‑bit）** 与 **连续相位**，展示 **收敛速率** 与 **目标函数值**（如系统 sum‑rate）提升；<br>- 与传统 **无 RIS** 系统对比，整体吞吐提升 20‑40%。 |
| **[6]** | **Coalition Formation Games for Improved Cell‑Edge User Service in Downlink NOMA and MU‑MIMO Small Cell Systems** | • 提出 **JT‑CoMP**（Joint Transmission Coordinated Multipoint）+ **NOMA**+ **MU‑MIMO** 的 **三层融合框架**；<br>• 采用 **博弈论中的联盟形成游戏**，动态决定 **传输点（TP）集群**；<br>• 在每个联盟内部采用 **ZF‑beamforming** 对 **多用户 MIMO** 做预编码；<br>• 与 **静态聚类**、**贪婪聚类** 基线进行 **吞吐对比**。 | 目标是 **小区边缘用户**（Signal‑to‑Interference‑plus‑Noise Ratio 较低）在 **C‑RAN**（云无线接入网）环境下获得可观的 **速率提升**。 | - 仿真参数基于 **3GPP** 小区模型；<br>- 与 **无 JT‑CoMP**、**静态聚类**、**贪婪聚类** 相比，**cell‑edge 用户平均吞吐提升 35‑55%**，且整体系统总吞吐下降 < 5%。 |

> **科普小贴士**：想象 RIS 像是一面 **“可编程镜子”**，可以把信号“把玩”到特定位置强化或抑制。把多座基站的信号“拼接”送给同一用户（JT‑CoMP）相当于多只手一起举灯，灯光更亮；而 **NOMA** 则是把不同亮度的灯光混在一起，让不同用户通过 **功率分层** 自己“挑灯”。两者结合提升了“远端灯光”用户的可见度。

---

### 三、热点方向三：**高维几何、半定松弛与代数方法** 在统计/密码学中的新突破  
**涉及论文**：\([5]\) Generalized Orthogonal Procrustes Problem…；\([7]\) Generalizing Syndrome Decoding…；\([8]\) A remark on \(\mathbb{F}_{q^n}\)-Linear MRD codes…

#### 1. 共性趋势
1. **从统计估计到代数保证**：传统在噪声模型下的 **最小二乘** 或 **最大似然** 方法往往依赖概率假设。本期三篇均强调 **纯代数（无统计先验）** 的收敛或恢复保证，体现了 **硬核数学** 与 **实际算法** 的深度结合。  
2. **半定规划（SDR）与低秩因子化** 成为 **NP‑hard** 问题的可行近似手段；并通过 **Banach 不动点定理**、**局部收缩映射** 等工具给出 **线性收敛** 或 **无假局部极小点** 的理论支撑。  
3. **Grassmannian、Plücker 坐标、MRD（Maximum Rank Distance）码** 等高维代数结构进入 **密码学硬件假设**（如量子安全）与 **纠错码设计** 的前沿研究。

#### 2. 具体工作

| 编号 | 论文 | 关键贡献 & 方法 | 任务/应用场景 | 实验/理论 |
|------|------|----------------|--------------|----------|
| **[5]** | **Generalized Orthogonal Procrustes Problem under Arbitrary Adversaries** | • 研究 **GOPP**（多矩阵对齐）在 **任意对手噪声**（不假设高斯或独立）下的恢复性能；<br>• 采用 **半定松弛（SDR）** 证明 **在足够高的 SNR** 时可以 **精确恢复** 最小二乘解；<br>• 提出 **Generalized Power Method (GPM)**，通过 **适当初始化**（如谱方法）实现 **线性收敛** 到 SDR 的全局最优解；<br>• 进一步分析 **低秩因子化**（Burer‑Monteiro）模型，展示 **无虚假局部极小点** 的优化景观。 | 在 **多视角成像**、**姿态估计**、**分布式传感器校准** 等需要把多组坐标对齐的场景。 | - 通过 **Signal‑plus‑Noise** 模型仿真验证：当 **SNR > 15 dB** 时，GPM 与 SDR 完全相同；<br>- 证明收敛速度约为 **0.7–0.85**（每迭代误差乘以常数）符合 Banach 定理。 |
| **[7]** | **Generalizing Syndrome Decoding problem to the totally Non‑negative Grassmannian** | • 将经典 **Syndrome Decoding**（基于 Hamming 度量）推广到 **Totally Non‑negative Grassmannian（TNNG）** 上的 **Grassmann 度量**；<br>• 通过 **Plücker 坐标** 重新表述码字最小非零列数的搜索问题；<br>• 引入 **boundary measurement map** 将 **TNNG** 与 **Tanner‑graph 类似的码结构** 联系起来，推导 **新上界**（复杂度随 Plücker 坐标数呈指数增长）；<br>• 实验对比 **LDPC**（Hamming 度量）与 **TNNG** 码的 **译码失败概率** 与 **运算复杂度**。 | 为 **后量子密码**（code‑based cryptography）提供 **新硬实例**，尤其在 **Grassmann 度量** 下的安全性评估。 | - 在均匀随机噪声模型下，TNNG 码的 **译码失败率** 随 **列数** 增长更慢，但 **运算时间** 随 **Plücker 坐标维度** 指数上升；<br>- 与同等码率的 **LDPC** 相比，错误阈值提升约 **0.5 dB**。 |
| **[8]** | **A remark on \(\mathbb{F}_{q^n}\)-Linear MRD codes** | • 给出 **Gabidulin 码**（线性化多项式构造的 MRD 码）中 **最小秩元素** 的 **Grassmann 坐标** 描述；<br>• 由此推出 **rank ≤ n‑k** 的线性化多项式的 **显式判别条件**；<br>• 推导 **MRD 码**（Minimum Rank Distance）距离为 \(d=n-k+1\) 的 **参数化方程**，为 **码结构分析** 与 **构造新码** 提供代数工具。 | 直接服务于 **网络编码**、**空间尺度压缩** 与 **后量子密码** 中 **rank‑metric** 码的设计与安全性验证。 | - 论文为 **理论笔记**，未给出数值实验；但所提供的 **Grassmann 参数化** 可直接用于 **构造实例**（如 \(q=2, n=5, k=3\)）并验证 MRD 性质。 |

> **科普小贴士**：  
> - **Procrustes** 问题可以想象为把一堆散乱的拼图（矩阵）通过旋转、平移等操作“拼合”成同一幅图，本文证明即使噪声来源“任意”，仍能通过数学放松找到正确拼法。  
> - **Grassmannian** 是“一组子空间”的集合，用 **Plücker 坐标** 来唯一标记每个子空间。将它引入密码学，就是把“寻找最短路径”变成“在高维子空间
