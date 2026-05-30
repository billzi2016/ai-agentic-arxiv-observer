# 2026-05-26 · cs.IT · Part 1/1

> 论文数：7 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑05‑26 cs.IT 研究动态报告  

**总体概览**  
本日 cs.IT（信息技术）板块共收录 7 篇论文，核心围绕 **“智能化、AI‑驱动的无线感知/通信系统”** 与 **“代数编码理论的结构解析** 两大热点展开。  
- 在**定位/姿态感知**、**多用户解码**、**反射/散射 MIMO**、**可重构智能表面（RIS/Pass/TIS）**四个方向上，均出现了利用 **深度学习/Transformer、扩散模型、结构化优化** 等前沿方法，以实现更高精度、更低时延和更强鲁棒性的系统设计。  
- 另一方面，**Berman 码及其关联 Abelian 码的自同构群** 研究为二进制 erasure 通道容量达成提供了代数层面的严格证明，也给高效译码算法的构造奠定了理论基础。  

以下按照**热点方向 → 代表性工作 → 新颖方法 → 值得关注的趋势**的结构，对每篇论文的核心贡献、技术要点、实验验证与潜在应用进行详尽阐述。报告兼具科普说明，力求非专业读者也能把握要点。

---

## Ⅰ. 热点方向一：智慧定位与姿态感知  

### 1. 代表性工作  
- **[1] Joint Localization and Orientation with Triple‑Beam Fingerprints in Massive MIMO‑OFDM**  
- **[6] Satellite Navigation: A Transmitting Intelligent Surface (TIS)‑aided Indoor System**  

两篇论文均聚焦 **“在复杂环境中实现高精度定位并获取运动方向/姿态”**，但分别从 **基站侧的大规模天线阵列** 与 **室内信号增强的智能表面** 两条技术路径展开。

### 2. 共同技术趋势  
| 关键点 | 论文 1 | 论文 6 |
|---|---|---|
| **信号源** | Massive MIMO‑OFDM 基站发射的多子载波波形 | 卫星 GNSS 信号经 TIS 转发 |
| **利用的额外维度** | **多普勒（Doppler）** 信息 → 运动状态 | **TIS 可变方向** → 构造室内 LOS 链路 |
| **核心算法** | **Transformer‑Based LOA‑Net**（MaskDETR‑Reg + Fusion‑TDC） | **三阶段 TSIPA**（利用 TIS 位置与 AoA） |
| **评价指标** | 位置误差（m）/方向分类准确率 | TIS Position Dilution of Precision (TPDoP) / RMSE |

两者均通过 **“将原本仅含位置信息的指纹/信号”** 扩展为 **包含运动或方向信息的高维特征**，并借助 **深度学习的结构化建模**（Transformer）或 **几何推导（TPDoP）** 提升鲁棒性。

### 3. 论文细节  

#### 1) **Triple‑Beam Fingerprint (TBF) 与 LOA‑Net**  
- **指纹构造**：在传统的 angle‑delay 域指纹上加入 **Doppler 维度**（即“Triple‑Beam”），形成 **稀疏且小体积** 的指纹矩阵。作者通过 **相关性与共线性分析** 证明 TBF 能有效捕获多径信息且不易冗余。  
- **网络结构**：  
  - **Mask‑augmented Detection Transformer for Regression (MaskDETR‑Reg)**：在 Transformer 的检测头上加入掩码机制，专注于回归用户的 **3‑D 位置**。  
  - **Fusion‑enhanced Transformer for Direction Classification (Fusion‑TDC)**：并行处理 **angle‑delay** 与 **Doppler** 两块特征，实现 **运动方向分类**（如前进、后退、左转、右转）。  
- **实验**：基于 3GPP 38.901 室内场景仿真，LOA‑Net 在定位误差上比 **Weighted K‑Nearest Neighbors (WKNN)**、**2D/3D CNN** 均有 **>30%** 的提升，并在方向识别上达到 **≈93%** 的准确率。  

#### 2) **TIS‑aided Satellite Indoor Positioning Algorithm (TSIPA)**  
- **系统概念**：传统 GNSS 在室内因视线阻挡失效，文中引入 **Transmitting Intelligent Surface (TIS)**——可主动 **重新定向并放大卫星信号**，形成 **人工 LOS**。  
- **三阶段定位流程**：  
  1. **TIS‑阵列定位**：利用预先布置的 TIS 位置（可通过测距或部署图确定）。  
  2. **角度到达（AoA）测量**：用户侧的天线阵列捕获经 TIS 转发的信号相位差，估计入射角。  
  3. **几何融合**：将 TIS 位置、AoA 与已知卫星星座信息联合求解用户坐标。  
- **定位质量度量**：提出 **TIS Position Dilution of Precision (TPDoP)**，类似 GNSS 的 PDOP，用于评估 **TIS 布局的几何强度**；并用 **RMSE** 量化最终定位误差。  
- **实验**：在典型办公楼模拟环境中，TPDoP ≤ 2 时，RMSE 可低至 **0.6 m**，显著优于仅使用单一 TIS（RMSE ≈ 1.8 m）。  

### 4. 值得关注的趋势  
- **指纹稀疏化 + 多维特征**：将运动信息、频偏或相位信息并入指纹，配合稀疏化技术，可在 **大规模天线系统** 中实现 **低存储、快速匹配**。  
- **Transformer 在无线感知中的迁移**：MaskDETR‑Reg、Fusion‑TDC 展示了 **检测式 Transformer** 在回归与分类任务的双重适用性，预示未来 **统一感知模型**（位置+姿态）将成为趋势。  
- **智能表面作为信号“桥梁”**：TIS 与 RIS 的概念在定位、通信两端逐渐融合，尤其在 **室内/地下** 等 GNSS 难覆盖场景的创新应用值得关注。  

---

## Ⅱ. 热点方向二：AI‑驱动的多用户联合解码  

### 代表性工作  
- **[2] Structured Masked Diffusion for Joint Multiuser Decoding**  

该方向唯一论文聚焦 **在同一时间、同一频段上多用户并发传输的接收端解码**，对比传统 **Successive Interference Cancellation (SIC)**、**Joint Belief Propagation (JBP)** 以及 **List Recovery**，引入 **扩散模型（Diffusion）** 与 **结构化掩码** 进行高速软判决。

### 3. 论文细节  

#### CIDER：Learned Multiuser Decoder  
- **基本思路**：把 **多用户混叠的接收向量** 看作 **噪声聚合的高维图像**，使用 **Masked Diffusion** 进行 **逐步去噪**，得到每个用户的软信息。  
- **关键技术**：  
  - **Demixing Mask**：防止“duplicate‑row collapse”——即在扩散的迭代过程中不同用户的符号被错误压成同一行。  
  - **Parity‑Aware Propagation**：将 **纠错码的校验约束** 直接嵌入扩散过程，形成 **软约束传播**，提升纠错能力。  
  - **Quality‑Guided Remasking**：在高负载（用户数接近码字长度上限）时，针对 **低置信度序列** 进行再掩码、二次解码，显著提升可靠性。  
- **性能对比**：在常用的 **LDPC / Polar / Turbo** 码下，CIDER 在 **符号错误率 (SER)** 上与 **FFT‑accelerated JBP** 持平或略优，同时 **解码时延** 提升 **6× – 100×**（随码长增大加速幅度更大）。  

### 4. 值得关注的趋势  
- **扩散模型跨界到通信**：原本用于生成式任务的扩散模型正在被改造成 **高效的软判决迭代**，可能成为 **下一代联合解码器** 的核心框架。  
- **结构化掩码 + 软约束**：通过在网络结构中显式引入 **码的代数约束**，实现 **端到端可训练又兼顾理论可靠性** 的系统。  

---

## Ⅲ. 热点方向三：反射/散射 MIMO 与可调波束对准  

### 1. 代表性工作  
- **[3] Reliability‑Constrained Blind Beam Alignment for Backscatter‑MIMO mounted Target**  
- **[4] Amplitude‑Tunable Pinching Antenna Systems: Single‑Mode Phase‑Mismatch Radiation and Multiuser Beamforming**  

两篇论文共同关注 **在强杂波或 NLoS 条件下的波束对准与波束形成**，但分别从 **目标端主动背散射（Backscatter‑MIMO）** 与 **基站端可调天线硬件（PASS）** 两个层面进行创新。

### 2. 共同技术趋势  
| 关键点 | 论文 3 | 论文 4 |
|---|---|---|
| **场景** | 目标装载 Backscatter‑MIMO，存在强 clutter 与 NLoS 多径 | 多用户下行链路，采用 Pinching Antenna System (PASS) 实现模拟波束形成 |
| **核心挑战** | **盲**（无 CSI、无同步）对准；可靠性受多径/时延影响 | **幅度可调** 的波束权值缺失，传统 PASS 只能通过几何调节实现 |
| **创新点** | **双端空间锁定** + **分段相位调制波形**（quadratic phase spoiling） | **单模相位失配** 使每根天线拥有独立复数权重，实现 **幅度‑可调** 的模拟波束 |
| **理论贡献** | 推导 **端到端成功概率** 解析式；给出 **最优波束宽度** 区域 | 提出 **物理硬件模型** 与 **混合数字/模拟预编码** 优化框架 |
| **实验验证** | 在强 clutter、严重 NLoS、有限相干时间下提升 **可靠性‑门控链路** 性能 | 在干扰受限场景、有限天线数目下提升 **系统 sum‑rate**，尤其在 **权重调优** 情形下表现显著 |

### 3. 论文细节  

#### (3) 盲双端对准协议  
- **背散射原理**：目标端装有 **Backscatter‑MIMO**，通过调制反射信号（不产生主动发射），实现 **波形层面的回波分离**（区别于环境杂波的未调制分量）。  
- **双端锁定**：下行基站先发送触发波形，目标端利用 **retro‑directional passive beamforming** 将调制回波指向基站；基站再依据接收到的 **tagged echo** 直接搜索 **BS 与 Backscatter‑MIMO 码字索引**，整个过程 **无需导频、CSI 反馈或同步**。  
- **波形设计**：提出 **clutter‑aware remodulation waveform**，对 **分数时延偏移** 具鲁棒性；通过 **quadratic phase spoiling** 生成 **可调宽度的码本**，兼顾发现与对准两个阶段的相位竞争。  
- **可靠性分析**：基于 **相干时间平均** 推导成功概率闭式解，指出在 **NLoS 主导** 区域 **扩大阵列孔径并不一定提升成功率**，反而需对 **波束宽度** 进行精准调节。仿真验证了在 **强杂波、严重 NLoS、有限相干时间** 场景下的显著提升。  

#### (4) 可幅度调节的 Pinching Antenna System  
- **PINNING 背景**：PASS 通过 **机械收缩/伸展** 改变天线间距，实现 **方向性聚焦**，但传统实现只能控制 **相位或几何位置**，无法直接设定 **复数辐射权重**。  
- **单模相位失配机制**：在 **耦合模理论（Coupled‑Mode Theory）** 框架下，调整 **guided wave 的传播常数**（即微调波导内的相位速度），实现 **每根天线的复数幅度/相位独立控制**。  
- **硬件模型**：建立统一的 **physics‑based model**，兼容传统 **等功率辐射** 与 **幅度‑可调 PASS** 两种模式，确保已部署系统可平滑迁移。  
- **系统级优化**：在 **多用户下行系统** 中，将 PASS 视为 **模拟前端**，与数字预编码共同构成 **混合预编码**。通过 **交替优化**：① **加权最小均方误差 (WMMSE)** 负责数字层；② **遗传算法 (GA)** 对 PASS 参数（相位失配、天线可移动度、离散激活）进行全局搜索。  
- **实验结果**：在 **干扰受限**（用户数 ≥ 天线数）情形下，幅度‑可调 PASS 相较于 **传统阵列** 与 **固定‑功率 PASS** 提升 **sum‑rate 约 12%–18%**，且在 **天线数仅 2–4 根** 的严苛硬件约束下仍保持优势。  

### 4. 值得关注的趋势  
- **盲波束对准 + 目标主动背散射**：将 **目标侧的主动调制** 与 **基站侧的盲搜索** 结合，开启无需同步的 **低功耗定位/追踪** 新路径。  
- **模拟硬件可调幅度**：通过 **相位失配** 直接赋予天线 **复数权重**，为 **全模拟波束形成**（全模拟 RF 前端）提供了理论与实验依据，预示在 **低功耗、低成本的 Massive MIMO** 场景中可大幅削减数字预编码开销。  

---

## Ⅳ. 热点方向四：可重构智能表面（RIS/Pass/TIS）在网络可靠性与回程中的应用  

### 代表性工作  
- **[5] RIS‑Assisted Survivable Backhaul Recovery in Small‑Cell Systems**  

本方向的唯一论文聚焦 **小区后退链路的容错恢复**，通过 **RIS** 将现有的 **光纤/铜缆失效** 场景转化为 **无线备份**，实现 **业务持续性**。

### 5. 论文细节  

#### RIS‑驱动的备
