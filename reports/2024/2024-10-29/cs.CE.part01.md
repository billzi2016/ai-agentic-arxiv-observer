# 2024-10-29 · cs.CE · Part 1/1

> 论文数：8 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑10‑29  cs.CE（计算与工程）研究动态报告  

## 一、当天热点方向概览  

| 方向 | 关键技术/方法 | 代表论文（序号） | 应用场景 |
|------|---------------|------------------|----------|
| **高效数值优化与拓扑优化** | 自适应加速松弛算法（AARE）、加速共轭梯度（Acc‑CG）、基于 Python 的拓扑优化框架（PyTOPress） | ①、⑤ | 分子反应路径搜索、结构/流体耦合设计 |
| **加速物理仿真模型** | 喷雾冷却热‑有限元模型、具可再激发性的 eikonal 心脏电生理模型、独立结构 T‑Matrix 组合特征模分析 | ②、Ⅶ、Ⅷ | 电机功率密度提升、实时心律失常预测、复杂天线/散射结构分析 |
| **性能提升的流体/空气动力学与噪声控制** | 前缘突起（leading‑edge protuberance）改型、深度学习预测心理声学烦扰（Psychoacoustic Annoyance） | ③、Ⅵ | 高攻角翼型提升、城市环境下无人机噪声评估 |
| **区块链系统工程** | 多稳币原生交易费机制（MStableChain）、多货币 RPC、基于预言机的 gas 费用调节、链上投票管理 | ④ | 交易费价格稳定、提升公链用户体验与可扩展性 |

> **简要解读**  
> - **算法层面**：从传统的共轭梯度到专为势能面（PES）设计的自适应加速松弛，引入了更快的收敛与更少的能量/力计算次数。  
> - **仿真层面**：通过“准三维”热‑FE 以及“可再激发 eikonal”模型，实现了在保持关键物理特征的前提下，大幅降低计算时间，满足实时或近实时需求。  
> - **工程设计层面**：小幅结构改动（前缘突起）即可显著提升升力与效率；利用深度学习模型把客观噪声数据映射到主观烦扰感受，为噪声治理提供了量化依据。  
> - **系统层面**：在区块链上引入多种稳定币作为交易费支付手段，解决了传统链上交易费波动大的痛点，同时保持对以太坊虚拟机（EVM）的兼容性。

---

## 二、代表性工作深入分析  

### 2.1 高效数值优化与拓扑优化  

#### 1) **Accelerated Relaxation Engines for Optimizing to Minimum Energy Path**（①）  
- **核心贡献**：提出两种新型优化算法  
  * **AARE（Adaptively Accelerated Relaxation Engine）**：在分子动力学（MD）框架内加入自适应加速度项，使系统在寻找势能面最低点时更快收敛。  
  * **Acc‑CG（Accelerated Conjugate Gradient）**：在传统共轭梯度（CG）基础上加入动能加速策略，提高大尺度优化的收敛速度。  
- **实验验证**：  
  * 在二维、四维测试函数上均比常用的 **FIRE（Fast Inertial Relaxation Engine）** 收敛更快。  
  * 对两种经验势（LEPS‑I、LEPS‑II）以及真实的 **HCN/CNH 同分异构化反应** 的最小能量路径（MEP）进行弹性带（elastic band）优化，均取得更少的力/能量计算次数。  
- **意义**：在量子化学或密度泛函（DFT）等高成本的 **ab‑initio** 计算中，优化算法的加速直接决定了可处理体系的规模与研究效率。  

#### 2) **PyTOPress: Python code for topology optimization with design‑dependent pressure loads**（⑤）  
- **核心贡献**：发布 **PyTOPress**，一套完整的 Python 实现，用于 **design‑dependent pressure loads**（即压力分布随结构形状变化）的拓扑优化。  
  * 基于 **NumPy** 与 **SciPy**，实现了 **Darcy 法** 计算多孔介质内部压力场，并通过 **adjoint‑variable method** 高效求取负载灵敏度。  
  * 采用 **Method of Moving Asymptotes (MMA)** 更新设计变量，实现材料体积分数约束下的刚度最小化（即 compliance minimization）。  
- **实验展示**：在若干典型的压力载荷支撑结构（如渗流支架、薄膜阀门）上完成优化，展示了 **体积分数 30%~50%** 的材料节约同时满足强度要求。  
- **开放性**：代码已在 **GitHub** 公布，意在降低学生与小团队的入门门槛，推动 **MATLAB → Python** 的开源转型。  

**共性总结**  
- 两篇工作均聚焦 **加速** 与 **降低计算成本**：① 通过改进数值求解器直接减少能量/力评估次数；⑤ 通过 Python 开源生态和高效灵敏度求导降低实现难度与运行时间。  
- **差异亮点**：① 针对 **势能面搜索**（分子/化学）设计；⑤ 针对 **结构‑液体耦合**（拓扑设计）提供完整工具链。  

---

### 2.2 加速物理仿真模型  

#### 1) **Thermal Finite‑Element Model of an Electric Machine Cooled by a Spray**（②）  
- **模型创新**：构建 **quasi‑3D** 热‑FE 模型——在二维横截面上进行网格划分后沿绕组方向 **extrude**，得到近似三维的热传导描述。  
- **喷雾冷却实现**：把喷雾的复杂热交换过程抽象为 **impedance 边界条件**（热流密度），直接作用于绕组悬挑表面。  
- **关键结果**：仿真显示在相同体积与功率下，喷雾冷却能比传统风冷/水冷 **提升约 10 倍的功率密度**，为高功率密度电机设计提供了可信的热设计依据。  

#### 2) **An eikonal model with re‑excitability for fast simulations in cardiac electrophysiology**（Ⅶ）  
- **模型背景**：完整的 **monodomain** 或 **bidomain** 心脏模型需要求解偏微分方程组，计算代价极高，无法满足临床实时仿真。  
- **创新点**：在传统 **eikonal**（只描述电波到达时间）模型中加入 **tissue re‑excitability**（组织再激励能力），使模型能够再现 **re‑entry**（旋转波）等关键致心律失常的动力学。  
- **实现方式**：再激励参数从高保真 monodomain 仿真中预先学习得到；模型同时支持 **anis向性** 与 **异质性**（不同区域导电性差异）。  
- **验证**：在 **左/右心房** 与 **心室** 多种几何与纤维取向下，与 monodomain 结果在波前形状、再入路径上保持定性一致，且实现 **实时（ms 级）** 计算。  

#### 3) **Synthesis Method for Obtaining Characteristic Modes of Multi‑Structure Systems via independent Structure T‑Matrix**（Ⅷ）  
- **技术要点**：利用 **vector spherical wavefunctions**（VSWFs）的 **translation** 与 **rotation** 矩阵，将每个子结构的 **T‑Matrix**（散射算子）独立求解后，以 **旋转 → z‑轴平移 → 逆旋转** 的三步合成得到整体系统的 **characteristic modes**。  
- **优势**：  
  * 大幅降低了 **全局特征模** 计算的复杂度（原本需要对整个复合结构进行一次大规模求解）。  
  * 可在不重新计算的情况下 **快速评估结构相对姿态**（orientation）对模态的影响，适用于天线阵列、复合散射体等多体耦合情形。  
- **数值实验**：通过若干金属球、立方体与螺旋天线组合验证，误差 < 2%，计算时间缩短 **1‑2 个数量级**。  

**共性总结**  
- **目标统一**：在保证关键物理特征（热传导、波前到达、散射特性）的前提下，大幅提升仿真速度，满足 **设计迭代** 与 **临床/现场决策** 的实时需求。  
- **技术分层**：② 采用 **近似三维 FE** 与 **边界条件抽象**；Ⅶ 在解析模型中加入 **生理可再激励** 参数；Ⅷ 通过 **矩阵分解与合成** 的数学技巧实现 **多体耦合** 的高效求解。  

---

### 2.3 空气动力学与噪声控制的设计改进  

#### 1) **Aerodynamic Study of Leading‑Edge Protuberance to Improve the Performance of NACA 0009 Blade**（③）  
- **研究背景**：对称 NACA 00xx 系列翼型在高攻角（Angle of Attack, AOA）时易发生 **突发失速**（stall），导致升力骤降、效率降低。  
- **改进手段**：在翼型前缘添加 **sinusoidal protuberance（前缘突起）**，其形状由 **Pitch（波长）** 与 **Amplitude（振幅）** 两个参数决定。  
- **参数扫描**：将 **Pitch/Amplitude ratio** 从 **PAR1** 到 **PAR26**（共 27 种）逐一仿真，选定 **PAR6** 为最佳。  
- **关键结果**（Re = 5×10⁴）：  
  * 在基准失速 AOA = 13.6° 时，PAR6 提升 **升力 39.6%**，**效率 27.3%**。  
  * 在宽范围的后失速角度上均表现出显著的升力与效率提升，说明该改型可延伸翼型的工作攻角范围。  
- **实际意义**：对低速风力机、无人机机翼以及高攻角航空器的前缘设计提供了低成本、易加工的性能提升方案。  

#### 2) **Drone Acoustic Analysis for Predicting Psychoacoustic Annoyance via Artificial Neural Networks**（Ⅵ）  
- **问题定位**：无人机（UAV）在城市或居民区的噪声被视为 **psychoacoustic annoyance**（心理声学烦扰），直接影响公众接受度。  
- **数据构建**：在实验室与真实场景中对多款无人机进行 **多麦克风声压测量**，同步记录飞行姿态、机体结构、螺旋桨转速、气象条件等 **多维特征**。  
- **模型开发**：构建 **Deep Neural Networks（DNN）**、**Convolutional Neural Networks（CNN）** 与 **Recurrent Neural Networks（RNN）** 三类模型，对上述特征进行学习，输出 **烦扰指数（Annoyance Index）**。  
- **实验结果**：最佳模型（CNN+RNN 混合）在 **均方根误差（RMSE）** 上比传统声压级（SPL）预测下降约 **30%**，能够更精准地捕捉人耳对不同频谱与时间变化的感知差异。  
- **应用前景**：为无人机制造商提供 **噪声优化设计** 的量化依据，也可用于城市规划部门制定 **噪声管控标准**。  

**共性与差异**  
- 两篇工作都通过 **结构微调**（前缘突起、螺旋桨/机身设计）实现 **性能提升**：③ 侧重 **气动效率**，Ⅵ 侧重 **噪声感知**。  
- **方法论区别**：③ 采用 **经典 CFD（计算流体力学）** 参数扫描；Ⅵ 则使用 **机器学习** 将实验声学数据映射到主观指数。  

---

### 2.4 区块链系统工程的创新  

#### **MStableChain: Towards Multi‑Native Stablecoins in EVM‑Compatible Blockchain for Stable Fee and Mass Adoption**（④）  
- **核心痛点**：在以太坊等公链上，交易手续费只能用 **单一波动型加密货币（如 ETH）** 支付，导致 **gas 费随币价波动**，用户支付成本不稳定。  
- **系统设计**  
  * **多币种原生代币**：在链上同时部署多种 **stablecoin（USDT、USDC、DAI 等）** 作为支付手段。  
  * **Multi‑currency Units & Multi‑type RPC**：在不改动 **Ethereum Virtual Machine (EVM)** 的前提下，引入 **多单位计价** 与 **多类型 RPC 接口**，让现有智能合约与前端无需改写即可识别并接受任意稳定币。  
  * **Oracle‑Based Gas Fee Adjustment**：通过 **预言机（oracle）** 实时获取不同稳定币的汇率，将其转换为统一的 **gas 价格**，实现 **跨币种等价费用**。  
  * **链上投票管理**：为稳定币的
