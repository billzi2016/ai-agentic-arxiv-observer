# 2026-05-11 · cs.IT · Part 1/1

> 论文数：19 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑05‑11 cs.IT 每日研究动态报告**  
（基于当天 19 篇论文标题与摘要，严格忠实原文，未进行任何捏造）

---

## 1. 当日热点方向概览  

| 主题 | 涉及论文 | 主要技术亮点 |
|------|----------|--------------|
| **跨域感知压缩 & 隐私‑感知率失真** | 【1】、【4】 | 将 **最小熵耦合 (MEC)** 与 **Rényi 信息度量** 引入有噪观测的源编码框架，兼顾分类任务与隐私泄露；提供闭式解析与神经实现。 |
| **量子与代数纠错码的构造/解码** | 【2】、【8】、【9】、【10】、【11】、【13】 | 从 **有限域 OFDM**、**QC‑LDPC**、**QLDPC**、**MDS数组码**、**Hermitian**、**Reed‑Solomon** 到 **基于 Mamba 的神经译码**，呈现从代数结构到机器学习的全链路创新。 |
| **机器学习理论/稀疏恢复** | 【3】、【5】、【6】、【7】、【12】 | **多源 PID** 的闭式高斯估计、**随机超图的非自适应学习**、**2‑bit 相位阵列 + 梯度提升树** 的抗干扰 GNSS、**模型错配下的 universal learning**、**对数求和正则化 + 自适应平滑** 的稀疏恢复。 |
| **图结构存储 + 灵活隐私需求的 PIR** | 【14】、【15】 | 提出 **local PIR** 与 **任意隐私集合 PIR**，从图的连通性、对称性出发推导容量/下界。 |
| **新型存储介质与随机访问** | 【16】 | 在 **DNA 存储** 场景下，利用 **完全对称线性码 ≈ LT 码** 的等价性，给出随机访问预期的理论极限。 |
| **无标签室内无线电图构建** | 【17】、【18】 | 基于 **物理感知轨迹推断** 与 **HMM‑Coarse‑to‑Fine** 两种完全不依赖定位标签的方案，分别利用 CSI 的 **PADP** 连续性和 RSS 的时空 Markov 结构。 |
| **信息论驱动的传感器设计** | 【19】 | 通过 **最大熵后验 + 最小 KL 散度** 逆向合成测量似然，实现“给定误差上限，自动生成测量模型”。 |

> **整体趋势**：信息论工具（MEC、Rényi 信息、最大熵）正与深度学习、量子代码、DNA 存储以及室内定位等传统 IT 场景深度融合；在保证 **性能‑隐私‑成本** 三元平衡的同时，出现了大量 **闭式解析** 与 **高效实现**（如神经译码、ML‑augmented 波束形成）的交叉创新。

---

## 2. 详细主题分块与论文解读  

### 2.1 跨域感知压缩与隐私‑感知率失真  

| 论文 | 核心贡献 | 方法要点 | 任务/实验 |
|------|----------|----------|------------|
| **【1】Cross‑Domain Lossy Compression via Constrained Minimum Entropy Coupling** | 将 **最小熵耦合 (MEC)** 与 **分类约束** 融入跨域有损压缩；证明在公共随机性的假设下 **中间表示可去除**，得到等价的 **确定性耦合** 表述。 | 采用 **信息‑基目标**（最大化源‑重构耦合强度）而非逐样本失真；对 **Bernoulli** 源给出完整闭式解；实现了 **量化 → 熵模型 → 分布匹配 → 分类正则化** 的端到端神经恢复框架。 | 在 **MNIST 超分辨率** 与 **SVHN 去噪** 任务上，实验表明 **码率提升** 可同步提升 **分类准确率**，且重建图像更具判别信息。 |
| **【4】R\'enyi Rate‑Distortion‑Perception‑Privacy Tradeoff under Indirect Observation** | 引入 **R‑Rényi** 视角的 **RDPP** 框架，度量 **率 (Sibson α‑mutual information)**、**感知失真**、**隐私泄露 (β‑mutual information)** 以及 **语义边际约束**；给出 **标量高斯** 情形的 **闭式表达式**。 | 发现传统隐私度量会 **惩罚合法语义恢复**，提出 **条件隐私**（仅计剩余泄露）以平衡。利用 **Poisson 功能表示** 改进 α>1 时的可达界，并推导 **整数阶 Rényi 熵** 的精确闭式。 | 通过 **几何混合分布** 的构造，展示在特定参数 regime 下新界显著紧于已有 **对数矩** 方法。 |

**科普要点**：  
- **MEC** 本质上是让压缩输出的分布“尽可能接近”目标分布，而不是单纯逼近每一张图片的像素值。  
- **Rényi 信息** 与传统 Shannon 信息相比，可调节聚焦在 **罕见事件**（α>1）或 **常规事件**（α<1），为 **隐私‑感知压缩** 提供更细粒度的度量手段。  

---

### 2.2 代数纠错码与高效解码  

| 论文 | 研究对象 | 主要创新 | 性能/复杂度 |
|------|----------|----------|-------------|
| **【2】A Global Coding Scheme for OFDM over Finite Fields** | **FF‑OFDM**：在有限域 \(\mathrm{GF}(2^s)\) 上的正交频分复用 | 采用 **素数长度循环码 + Hadamard 子载波** 形成 **全局 QC‑LDPC**；在接收端使用 **二进制分解定理** 将非二进制码字并行解码为 **二进制软判决迭代**。 | 达到 **接近界限的误码率**、**快速收敛**、**线性摊销解码复杂度**，且不存在误差底 floor。 |
| **【8】Syndrome Adaptive Gain Control for Min‑Sum Decoding of Quantum LDPC Codes** | **QLDPC**（量子低密度奇偶校验码） | 提出 **SAGMS**：根据信息子空间中 **未满足 stabilizer 的比例** 动态调节消息增益；克服 SMS 固定比例随校验结点度变化导致的性能退化。 | 在 **自行车型 QLDPC** 上实验表明 SAGMS **匹配或超越** 经过离线调参的 SMS，并在多数情况下逼近 **Belief Propagation** 的极限，同时保持 **Min‑Sum 级别的复杂度**。 |
| **【9】Optimal Repair Bandwidth and Repair I/O of \((n,n‑2,2)\) MDS Array Codes** | **MDS (n,n‑2,2) 码**（2‑冗余、2‑子包） | 完全求解 **最坏情况修复带宽** 与 **修复 I/O** 的理论下界；给出 **\(\lceil(5n‑8)/4\rceil\)** 与 **\(2n‑q‑3\)** 的上/下界（以及例外情况），并给出对应 **I/O** 公式 **\(\lceil(4n‑6)/3\rceil\)**。 | 为 **小冗余、子包化存储系统**（如分布式对象存储）提供最优修复方案的理论依据。 |
| **【10】List‑Decodable Folded Quantum Hermitian Codes** | **折叠量子 Hermitian 码**（CSS 构造） | 将 **Folded Reed‑Solomon** 思路迁移至 **Hermitian** 曲线码；证明在 **量子 Singleton 界** 下可 **列表解码**，实现与 **折叠量子 RS** 同等的错误容忍能力，且 **alphabet 更小**（有利硬件实现）。 |
| **【11】Weight distributions of cosets of weight 2 of the generalized doubly extended Reed‑Solomon codes** | **GDRS**（广义双扩展 RS） | 给出 **Coset weight‑2** 分布的 **充分条件**：当 **\(q‑1\) 与 \(d‑2\) 互质** 时，所有 Coset 具相同分布（Case S），并证明此时码为 **2‑regular**；另提供 **两类等价组合问题**（\(A_{q,\mu}^\times\) 与 \(A_{\mathfrak{R},\mu}^+\)）并给出 **通用求解方法**，从而得到 **Case NS** 的分布。 |
| **【13】Scalable Mamba‑Based Message‑Passing Neural Decoder for Error‑Correcting Codes** | **二元线性码**（LDPC） | 设计 **MMPD**：结合 **局部配对聚合**（保持 Tanner 图结构）与 **双向 Mamba 状态空间块**（代替全连接注意力），实现 **注意力‑free**、**线性** 的长码神经译码。 | 在 **(1056, 880) LDPC** 上比 **CrossMPT** 提升 **0.45 dB**，且 **内存占用** 降低 **1.5×**；对更长码的优势更为显著。 |

**科普要点**：  
- **Finite‑field OFDM** 把传统的复数调制搬到离散代数上，使得 **多用户全局编码** 能够在不损失速率的前提下共享可靠性信息。  
- **Quantum LDPC** 的 **Min‑Sum** 译码在量子纠错中因硬件限制难以实现全精度 BP，**SAGMS** 通过实时调节增益克服了这一瓶颈。  
- **Folded** 码的核心思想是 **把相邻符号“折叠”在一起**，从而将 **列表解码** 的极限提升到 **Singleton**，而 **Hermitian** 曲线提供更小的符号集，降低实现门槛。  
- **Mamba** 系列模型是一种 **基于状态空间的长程依赖建模**，在不使用 O(N²) 注意力的情况下仍能实现信息在码字上远距离传播，因而适合 **大规模** 编码方案。

---

### 2.3 信息论驱动的机器学习理论与稀疏恢复  

| 论文 | 研究焦点 | 关键方法 | 结论/实验 |
|------|----------|----------|-----------|
| **【3】Closed‑Form Gaussian Estimators for Multi‑Source Partial Information Decomposition** | **PID**（部分信息分解）在 **连续多源** 场景下的闭式计算 | 基于之前提出的 **条件独立信息度量**，所有 PID 项均化为 **协方差块的对数行列式**；得到 **两源冗余、K‑阶协同、总协同** 的显式公式。 | 估计器满足 **plug‑in 一致性、仿射不变、源置换对称、独立系统可加**；在 **高维 Gaussian 基准** 上验证了 **数值稳定性** 与 **计算效率**。 |
| **【5】A Fast Hierarchical Splitting Approach for Non‑Adaptive Learning of Random Hypergraphs** | **3‑uniform 随机超图** 的 **非自适应查询学习**（edge‑detecting queries） | 将 **二分裂 (binary splitting)** 框架推广至 **3‑uniform**；在 **Erdős–Rényi** 模型下实现 **\(O(\bar m \log n)\)** 次查询且 **解码时间** 降至 **\(O(\bar m^{5/3}\log n)\)**（\(\theta>2/3\)）或 **\(O(\bar m^{5/3}\log^2\bar m\log n)\)**（\(\theta\le 2/3\)）。 | 与之前 **\(O(\bar m\log n)\) 查询 + \(\Omega(n^3)\) 解码** 的方案相比，在保持查询复杂度的同时大幅提升 **解码效率**。 |
| **【6】Low‑Cost GNSS Anti‑Jamming Through 2‑Bit Phase Shift Beamforming with Machine Learning** | **GNSS** 抗干扰的 **2‑bit 相位阵列**（QPSK）实现 | 首先将 **离散 4‑相位权值** 的波束形成视为 **离散最优化**；比较 **暴力搜索、贪心、Oracle**；随后提出 **梯度提升树 + 局部搜索** 的 **ML‑aided** 方法，实现接近 **oracle** 的性能且延迟可控。 | 实验显示，在 **J/S=70 dB** 的强干扰下，普通接收机 **C/N₀≈9.3 dB‑Hz**，而 **QPSK Oracle** 仍保持 **20.8 dB‑Hz**，提升约 **11.5 dB**。 |
| **【7】Misspecified Universal Learning** | **模型错配** 环境下的 **universal learning**（log‑loss） | 对 **\(\Theta\subset\Phi\)** 的假设空间与真实分布空间进行 **极小化 regret** 分析；给出 **错配情况下的最小极大 regret** 与 **对应最优学习器** 的结构性描述。 | 将 **online 与 batch、监督与无监督** 场景统一在同一框架，提供了在 **未知噪声/分布** 环境中 **无先验假设** 的学习策略。 |
| **【12】Sparse Signal Recovery
