# 2026-01-10 · cs.IT · Part 1/1

> 论文数：12 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑01‑10  cs.IT  当日研究动态报告**  
（共计 12 篇最新预印本，全文基于摘要内容撰写，未进行任何臆断）

---

## 一、整体概览  

当天的 cs.IT 版面呈现了 **四大研究热点**：

1. **无线通信的安全、鲁棒与资源感知**  
   - 通过天线结构、阻塞感知、反馈机制等手段提升系统的保密率与可靠性。  
2. **编码理论与误差校正的系统化、非对称与多功能化**  
   - 从传统的错误更正、函数校正分区码、删除信道的子序列计数到稀疏信号在异常噪声下的恢复，均围绕 **“在更弱假设下仍能提供可靠保障”** 展开。  
3. **量子信息与非渐近信息论的可计算性**  
   - 首次给出 **Petz‑Augustin 容量** 的可收敛数值算法，标志着量子信道理论向工程实现迈进。  
4. **机器学习（尤其是大模型）在通信编码与机器人定位中的融合**  
   - Transformer‑CNN、语言模型（LLM）用于 CSI 的有损‑无损混合压缩；LED‑ArUco 视觉标记实现“光‑信息‑定位”一体化。

此外，**代数编码结构（对称壳）** 与 **非对称信道的组合计数** 等更具理论深度的工作，也在本批次中出现，显示出信息论与代数几何的持续交叉。

---

## 二、热点方向深度剖析  

### 1. 阻塞感知与安全的天线系统  
**代表论文**：  
- **[1] Robust and Secure Blockage‑Aware Pinching Antenna‑assisted Wireless Communication**  

**核心贡献**  
- 构建 **多波导 + 多 Pinching Antenna（PA）** 的基站模型，兼顾 **合法单天线用户** 与 **多天线窃听者**。  
- 引入 **几何感知不确定集**（joint eavesdropper‑position & array‑orientation error），克服传统线性 CSI 误差界的过度保守。  
- 设计 **鲁棒联合优化**：每根波导的波束形成、人工噪声（AN）协方差、PA 功率比例、以及 PA **可移动定位**，目标是最大化 **系统总速率** 同时满足 **保密约束**。  
- 采用 **块坐标下降 + 惩罚法 + 主小化 + S‑procedure + Lipschitz 代理函数** 的低复杂度迭代算法，显著降低求解非凸问题的计算负担。  

**实验结果**  
- 与固定天线基站相比，**sum‑rate 提升 4.7 dB**，且保密性能同步提升。  
- **自适应 PA 位置** 能在保持合法用户 LOS（视线）链路的同时，利用波导几何破坏窃听者通道。  
- 若忽略阻塞效应，系统设计出现显著性能退化，保密保证不足，凸显阻塞感知的重要性。

**非专业解释**  
把天线当成可以在空中“移动”和“旋转”的小镜子，系统会实时找出最佳位置，让合法用户看到清晰的信号，而让窃听者只能收到模糊的噪声。  

---

### 2. 编码理论与误差校正的多元突破  

| 论文 | 研究对象 | 关键思路 | 主要成果 |
|------|----------|----------|----------|
| **[2] Error correction methods based on two‑faced processes** | 通信链路的错误更正 | 将输入序列 **强相关化**（两面过程），利用传输后仍保持的相关性进行纠错 | 编码/解码 **线性复杂度**，错误率显著下降 |
| **[3] Function‑Correcting Partition Codes (FCPCs)** | 多函数的统一保护（函数校正码的推广） | 直接在 **信息空间的划分** 上构造码；使用 **划分并** 生成一次性可保护多函数的码；定义 **partition gain** 衡量带宽节省 | 给出冗余的上下界；通过 **partition graph** 的 **clique** 构造最优冗余；提供 **局部有界划分、分组权重划分** 的显式构造；自然实现 **部分隐私**（仅公开划分结构） |
| **[5] On the Number of Subsequences in the Nonbinary Deletion Channel** | 非二进制删除信道的子序列计数 | 分析 **r‑run**（运行段）结构对子序列数量的影响；构造 **最大子序列数的 r‑run 字符串族** | 给出 **多项式时间** 计算该最大子序列数的算法，提升了对删除信道容量上界的理解 |
| **[7] Some New Results on Sequence Reconstruction Problem for Deletion Channels** | 序列重建（两个球的交集） | 在 Levenshtein 框架下，针对 **N(n,3,t)** 提供下界；对 **t=4** 完全紧致 | 证明 **N(n,3,4)=20n‑166**（n≥13），解决了 Pham‑Goyal‑Kiah 的公开问题 |
| **[9] Robust Sparse Signal Recovery with Outliers: A Hard Thresholding Pursuit Approach Based on LAD** | 带异常值的稀疏信号恢复 | 研究 **稀疏约束的 LAD（最小绝对偏差）** 最小化；提出 **GFHTP₁**（带分位截断步长的快速硬阈值追踪） | **无需稀疏度先验**；理论证明 **至多 s 次迭代即精确恢复**；实验显示在稀疏度/异常支撑变化下均优于其他方法且计算时间更短 |
| **[12] The Sample Complexity of Lossless Data Compression** | 非渐近无损压缩的样本复杂度 | 将压缩视为 **统计‑计算的样本复杂度** 问题；定义在 **特定率 + 超额率概率** 下的最小块长 | 对任意源，样本复杂度与 **前缀自由码/定长码** 的复杂度等价；对记忆无源，复杂度由 **Rényi entropy（α=½）** 决定；对马尔可夫源延伸同理；给出 **通用压缩** 的下界（基于 **Rényi divergence**）并关联到 **identity testing** 的分离速率 |

**共性与趋势**  

1. **从单一功能到多功能/多目标**：  
   - FCPC 将 **多个函数** 合并到一个码本中，展示了 **“一次编码，多重保护”** 的思路；  
   - GFHTP₁ 在不预先知道稀疏度的前提下仍能恢复稀疏信号，体现 **自适应鲁棒**。  

2. **几何/代数结构的深度利用**：  
   - 区分 **run‑structure** 在删除信道计数中的作用；  
   - 使用 **partition graph 中的 clique** 实现冗余下界；  
   - **symplectic hull** (见第 11 篇) 通过代数环结构探索码的对偶性质。  

3. **非渐近、样本复杂度取向**：  
   - 传统信息论侧重 **极限容量**，而 **[12]** 直接给出 **finite‑block** 的可实现率与样本需求，符合 **大数据·小样本** 场景的需求。  

---

### 3. 量子信道容量的可计算化  

**[4] Algorithms for Computing the Petz‑Augustin Capacity**  

- **研究背景**：Petz‑Augustin 容量是 **古典‑量子信道** 的 **最佳误差指数**，其表达为 **Petz‑Rényi 信息** 与 **Petz‑Augustin 信息** 的最大化。  
- **算法创新**：  
  - 将 **Petz‑Rényi 信息** 视为 **凸 Hölder‑smooth** 优化问题，直接套用 **Nesterov (2015) 的通用快速梯度法**，得到明确的收敛速率。  
  - 对 **Petz‑Augustin 信息** 采用 **二层结构**：外层 **熵镜像下降（Entropic Mirror Descent）**，内层通过 **固定点迭代** 计算信息本身。该固定点算法在 **Thompson 度量** 下是 **收缩映射**，因而保证全局收敛。  
- **意义**：首次提供 **非渐近、可证明收敛** 的数值工具，使得 **量子信道设计** 与 **实际系统仿真** 能够在可接受的计算成本内完成。  

---

### 4. 反馈与多路径在衰落信道中的新编码  

**[6] Coding for Fading Channels with Imperfect CSI at the Transmitter and Quantized Feedback**  

- **从 Schalkwijk‑Kailath (SK) 方案出发**，原始 SK 在 **加性高斯噪声 + 完全反馈** 环境下实现 **双指数衰减误码率**。  
- 本文将 SK **扩展至带有记忆的衰落信道**：  
  1. 对 **2‑path 准静态衰落**，把第二路径视为 **放大‑转发 (AF) 中继**，利用 **路径信号的相干叠加** 提升传输速率。  
  2. 对 **任意多路径**，提出 **时域‑频域变换**：将时域衰落信道映射为 **频域 MIMO**，在该等效模型上执行 SK‑type 编码。  
- 虽未给出实验数据，但理论上表明 **反馈利用** 与 **多路径协同** 能显著提升 **信道容量** 与 **可靠性**。  

---

### 5. 视觉光通信 + 机器人定位的跨模态融合  

**[8] Visible Light Communication using Led‑Based AR Markers for Robot Localization**  

- **技术要点**：将传统 **ArUco** 二值标记的 **黑白格子** 信息转化为 **LED 灯的闪烁频率**，保持对人眼的 **均匀亮度**，而相机可捕获频率差异恢复格子图案。  
- **系统原型**：LED 矩阵按照 ArUco 网格布置，软件通过 **频率解码** 重建二值图案，再进行 **ID 解析 + 位姿求解**。  
- **实验验证**：在不同 **距离** 与 **视角** 条件下测得 **识别率** 与 **定位误差**，证明该方法在 **人机共存** 环境中的可行性。  

**科普说明**：想象把“二维码”搬到灯光上，灯光看起来一样亮，但摄像头能辨认出灯光的“闪烁花纹”，从而定位机器人，同时不打扰人类视线。  

---

### 6. 大模型驱动的 CSI 压缩新范式  

**[10] TCLNet: A Hybrid Transformer‑CNN Framework Leveraging Language Models as Lossless Compressors for CSI Feedback**  

- **背景**：在 **FDD‑massive MIMO** 中，**下行 CSI** 必须反馈给基站，数据量随天线数指数增长。  
- **两级压缩**：  
  1. **有损压缩**：**Hybrid Transformer‑CNN** 结构（Transformer 捕获全局时频关联，CNN 抓取局部细节），实现 **低失真压缩**。  
  2. **无损压缩**：**Hybrid Language Model (LM) + Factorized Model (FM)** 机制。LM 通过 **zero‑shot** 提示把压缩比特视作自然语言序列，进行 **上下文感知编码**；FM 则提供 **并行化** 的子块编码，以适配不同 **RDC（Rate‑Distortion‑Complexity）** 需求。  
- **实验表现**：在多个真实与仿真 CSI 数据集上，比现有方法 **提升约 5 dB** 的重构 SNR，且 **计算复杂度** 与 **延迟** 均保持在实际系统可接受范围。  
- **创新点**：首次把 **大语言模型** 当作 **无损压缩器** 使用，展示了 **LLM 在非语言信号压缩** 领域的潜力。  

---

### 7. 代数结构视角的编码研究  

**[11] Symplectic Hulls over a Non‑Unital Ring**  

- 研究对象是 **非幺环** \(E=\langle \kappa,\tau \mid 2\kappa=2\tau=0, \kappa^2=\kappa, \tau^2=\tau, \kappa\tau=\kappa, \tau\kappa=\tau\rangle\)。  
- 主要贡献：  
  - 给出 **左、右、双侧 symplectic hull** 的 **残差码** 与 **扭转码** 表达式。  
  - 描述 **自由 \(E\)‑线性码** 的 **双侧 symplectic hull** 生成矩阵，并分析 **两码和** 的 hull 结构。  
  - 提出 **两种“build‑up” 技术**，能够从 **短码 → 长码** 同时提升 **hull‑rank**，实现 **递归构造**。  
  - 探索 **置换等价** 与 **hull‑variation** 问题，进而对 **小长度自由 \(E\)‑线性最优码** 进行
