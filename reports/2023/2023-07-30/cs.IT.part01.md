# 2023-07-30 · cs.IT · Part 1/1

> 论文数：3 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑07‑30 cs.IT 研究动态报告**  
（共计 3 篇论文）  

---

## 一、全局概览与热点方向

| 方向 | 核心技术 | 关注点 | 本日代表性工作 |
|------|----------|--------|----------------|
| **可重构智能表面（RIS）** | 同时透射与反射的 **STAR‑RIS**、双面布局 **D‑STAR** | 360°全平面覆盖、上行/下行联合设计、干扰抑制、硬件量化、功率与天线规模的鲁棒性 | ① *D‑STAR: Dual Simultaneously Transmitting and Reflecting Reconfigurable Intelligent Surfaces for Joint Uplink/Downlink Transmission* |
| **高移动性调制方案** | **Affine Frequency Division Multiplexing (AFDM)**，基于离散仿射傅里叶变换 | 低 pilot 开销、全域时频多样性、低复杂度检测 | ② *A Message Passing Detection based Affine Frequency Division Multiplexing Communication System* |
| **通信‑感知融合（ISAC）** | **Cell‑Free Massive MIMO**，分布式多接入点（AP）协同波束成形 | 通信‑雷达性能权衡（C‑S 区域）、目标位置不确定性、分布式架构相对传统蜂窝的优势 | ③ *Communication‑Sensing Region for Cell‑Free Massive MIMO ISAC Systems* |

**总体趋势**：  
- **全双工、全平面覆盖**：从单一 RIS 向“双面” STAR‑RIS、再到“双星” D‑STAR 发展，目标是同时支撑基站（BS）与用户在同一时频资源下的上传、下载。  
- **低复杂度高可靠的检测算法**：在新调制 AFDM 中，研究者着力于利用信道稀疏性设计 **Message Passing (MP)** 检测，以克服传统 MMSE/MRC 在高 Doppler 环境下的性能瓶颈。  
- **通信‑感知协同的系统层面分析**：首次在 **Cell‑Free** 架构下引入 **C‑S 区域（Communication‑Sensing region）** 概念，系统性量化通信速率与雷达探测精度之间的三维 trade‑off。  

---

## 二、代表性工作详解

### 1. D‑STAR：双面 STAR‑RIS 的联合上/下行传输架构  
**论文**：《D‑STAR: Dual Simultaneously Transmitting and Reflecting Reconfigurable Intelligent Surfaces for Joint Uplink/Downlink Transmission》  

#### 研究背景  
- 传统 RIS 只能实现 **反射**（Reflecting）或 **透射**（Transmitting），无法同时服务位于同一平面两侧的用户。  
- 在 5G/6G 场景下，需要 **上行（UL）** 与 **下行（DL）** 同时进行的全双工通讯，尤其是 **360° 全平面覆盖** 成为关键需求。  

#### 关键概念  
- **STAR‑RIS**： simultaneously transmitting and reflecting RIS，能够将入射波一部分透射（Transmission），另一部分反射（Reflection）。  
- **D‑STAR**：在同一基站周围部署 **两个** STAR‑RIS，分别命名为 **STAR‑P（Primary）** 与 **STAR‑S（Secondary）**，形成 **Primary (P) 区**（BS 与用户同侧）与 **Secondary (S) 区**（用户位于 RIS 另一侧）。  

#### 核心贡献  
1. **系统模型**：提出 D‑STAR 支持的 **Joint Uplink/Downlink (JUD)** 设计，兼顾 P‑region 与 S‑region 的用户。  
2. **干扰划分**：  
   - **STAR‑P** 主要抑制 **P‑region** 的 **用户间干扰**、基站自干扰（Self‑Interference, SI）以及来自 **反射/折射 UL 用户** 对 DL 接收机的干扰。  
   - **STAR‑S** 则专注于 **S‑region** 的干扰抑制。  
3. **优化问题**：将 **非线性、非凸的速率最大化** 问题拆解为 **BS 波束成形** 与 **D‑STAR 的幅度/相位配置** 三个子问题，采用 **交替优化 (Alternating Optimization, AO)** 进行求解。  
4. **DBAP（D‑STAR Based Active‑Passive）优化方案**：  
   - **Lagrange dual + Dinkelbach 变换** 用于处理分式目标函数。  
   - **ADMM + Successive Convex Approximation (SCA)** 解决幅度/相位的耦合约束。  
   - **Penalty Convex‑Concave Procedure (PCCP)** 用于量化级数的离散化处理。  
5. **仿真验证**：在不同 **量化水平、基站发射功率、天线数、RIS 元件划分** 条件下，D‑STAR 超越 **单 RIS、单 STAR‑RIS、半双工网络**，且 **DBAP** 在所有比较基准中表现最佳。  

#### 实验要点（摘要层面）  
- 对比对象包括 **传统单 RIS**、**单 STAR‑RIS** 与 **半双工** 系统。  
- 评估维度涵盖 **量化位数、地理部署、发射功率、天线数、RIS 划分块数**。  

#### 对非专业读者的科普  
想象在一个圆形会议室里，天花板中间挂了两块“智能镜子”。一块面向讲台（Primary），另一块面向观众席（Secondary）。这些镜子可以 **同时反射和透射** 声音（电磁波），并且可以 **动态调节每个小块的反射/透射强度和相位**，从而把讲话者的声音精准送到每个人的耳朵，同时把观众的提问（上行）也顺利回到讲台。论文的创新就在于 **如何让这两块镜子协同工作，并通过数学方法找到最佳的调节参数**。  

---

### 2. 基于消息传递的 AFDM 检测算法  
**论文**：《A Message Passing Detection based Affine Frequency Division Multiplexing Communication System》  

#### 研究背景  
- 高速移动（如高速列车、无人机）下的 **时频双向扩展（Delay‑Doppler）** 会严重破坏传统 OFDM/OTFS 的信号完整性。  
- **OTFS** 已被提出以在延时‑多普勒域实现全域多样性，但其 **导频开销** 与 **多用户复用开销** 较大，限制了实际部署。  

#### 关键概念  
- **AFDM (Affine Frequency Division Multiplexing)**：基于 **离散仿射傅里叶变换 (Discrete Affine Fourier Transform, DAFVT)** 的调制方式，可通过 **参数调节** 与信道的延时‑多普勒特性精准匹配，从而实现 **全多样性**。  
- **Message Passing (MP) 检测**：一种在图模型上进行的迭代概率推断方法，能够在 **稀疏信道** 条件下实现 **低复杂度、协同干扰消除**。  

#### 核心贡献  
1. **提出 MP 检测框架**：针对 AFDM 的接收端，构建基于 **信道稀疏性** 的因子图，交替执行 **干扰消除** 与 **符号检测**。  
2. **复杂度分析**：相较于传统 **MMSE** 与 **MRC**，MP 检测的计算量显著降低，且不需要矩阵求逆等高阶运算。  
3. **性能验证**：仿真显示，在相同信噪比 (SNR) 条件下，**MP 检测** 的误码率 (BER) 明显优于 **MMSE** 与 **MRC**，接近理论极限。  

#### 实验要点（摘要层面）  
- 通过数值仿真比较 **MP**、**MMSE**、**MRC** 三种检测方法在 **AFDM** 系统中的表现。  
- 结果表明 **MP** 在 **全多样性** 条件下实现了更好的可靠性。  

#### 对非专业读者的科普  
把无线信号想象成一条在水面上随风起伏的波纹。高速移动的终端会让这些波纹变得扭曲、错位，传统方式需要大量的 “灯塔” (pilot) 来定位波纹的各个点。AFDM 通过 **特定的数学变换** 把波纹“扭转回正”，而 **消息传递检测** 则像是 **在水面上放置多个小探针**，让它们相互交流信息，快速判断每一点的真实状态，省去了大量的“灯塔”。  

---

### 3. Cell‑Free Massive MIMO ISAC 系统的通信‑感知 (C‑S) 区域  
**论文**：《Communication‑Sensing Region for Cell‑Free Massive MIMO ISAC Systems》  

#### 研究背景  
- **ISAC (Integrated Sensing and Communication)** 旨在同一硬件平台上实现无线通信与雷达感知的双重功能，已成为 6G 关键技术之一。  
- **Cell‑Free Massive MIMO** 打破传统蜂窝结构，采用大量分布式 **接入点 (AP)** 共同服务用户，理论上能提升覆盖均匀性与空间分辨率。  
- 现有研究多数关注 **单一性能指标**（如吞吐或检测精度），缺乏 **通信‑感知协同的系统层面度量**。  

#### 关键概念  
- **C‑S 区域 (Communication‑Sensing region)**：在 **三维空间**（通信速率、感知精度、系统资源）中描述 **通信‑感知的可实现组合**。  
- **目标位置不确定性**：在实际雷达任务中，目标的空间坐标往往是 **随机且未知的**，会导致信道估计误差。  

#### 核心贡献  
1. **系统模型**：构建 **Cell‑Free Massive MIMO ISAC** 的上行/下行信道模型，显式考虑 **目标位置不确定性** 对信道的影响。  
2. **误差统计闭式推导**：对 **MIMO 通道估计误差** 的主统计量（均值、协方差）给出 **闭式表达式**，为后续波束设计提供理论依据。  
3. **C‑S 区域定义与划分**：分别针对 **仅感知 (sensing‑only)**、**仅通信 (communication‑only)**、**联合 ISAC** 三种工作模式，给出对应的 **性能约束** 与 **可行域**。  
4. **波束成形优化**：  
   - 对三种模式分别采用 **拉格朗日对偶变换**、**二次分式变换** 将原始分式目标转化为可解的凸/准凸子问题。  
   - 采用 **块坐标下降 (Block Coordinate Descent, BCD)** 与 **递进凸近似 (Successive Convex Approximation, SCA)** 的组合求解。  
5. **数值结果**：绘制 **3‑维 C‑S 区域** 曲面，展示 **AP 数量** 对通信‑感知权衡的影响；与传统 **蜂窝** 系统相比，Cell‑Free 架构在雷达探测距离/分辨率上有显著提升。  
6. **方案有效性验证**：将所提出波束成形与 **Zero‑Forcing (ZF)**、**Maximum Ratio Transmission (MRT)** 进行对比，证明 **C‑S 区域** 更大且 **均衡性能** 更好。  

#### 实验要点（摘要层面）  
- 通过仿真展示 **AP 数量** 动态变化对 **通信速率** 与 **感知精度** 的折中曲线。  
- 与 **传统蜂窝**、**ZF**、**MRT** 的基准方案进行性能对照。  

#### 对非专业读者的科普  
可以把 **Cell‑Free Massive MIMO ISAC** 想成一张覆盖全城的“天线网”，每根天线既能给手机发信号，又能像雷达一样捕捉物体的位置。论文提出了一张 **三维坐标表**，告诉我们在给定的天线数量和功率下，**最快的下载速度** 与 **最精确的目标定位** 能同时达到的极限点在哪里。就像在做 **“速度‑精度”** 的平衡游戏，表格帮助工程师在不同需求之间找到最合适的配置。  

---

## 三、新颖方法的技术细节与创新点

| 方法 | 创新技术 | 解决的关键难题 | 关键数学工具 |
|------|----------|----------------|---------------|
| **DBAP（D‑STAR 基于主动‑被动波束成形）** | 交替优化 + 多层求解器（Lagrange‑dual + Dinkelbach、ADMM+SCA、PCCP） | 非线性非凸的 **上/下行速率最大化**，并兼顾 **幅度/相位量化** | 拉格朗日对偶、分式转化、交替方向乘子法、渐进凸近似、凸凹惩罚 |
| **MP（Message Passing）检测** | 利用 **信道稀疏图模型** 进行 **联合干扰消除 + 符号检测** | 高Doppler 场景下的 **pilot 与多用户开销** 问题 | 因子图、贝叶斯更新、迭代置信传播 |
| **Cell‑Free ISAC 波束成形** | **拉格朗日对偶变换** + **二次分式变换** + **BCD+SCA** 的混合求解 | 兼顾 **通信速率** 与 **雷达检测误差**，并处理 **目标位置随机性** 带来的信道不确定性 | 拉格朗日对偶、二次分式优化、块坐标下降、递进凸近似、误差统计闭式推导 |

**共性亮点**：  
- **交替迭代 + 凸近似** 成为解决 **非凸多目标**（速率、感知、功率）问题的主流思路。  
- **稀疏性利用**（AFDM MP）和 **结构化约束**（RIS 幅度/相位、量化）使得 **复杂度大幅下降**，更易于实际硬件实现。  
- **系统层面的度量**（C‑S 区域）从单一指标转向 **多维性能空间**，为未来 **标准化** 与 **网络规划** 提供理论依据。  

---

## 四、值得关注的趋势与未来研究方向

1. **全平面智慧表面（Full‑Plane RIS）**  
   - D‑STAR 通过 **双 STAR‑RIS** 实现 **360°** 服务，暗示未来网络将从“覆盖盲区”转向 **无死角、全向覆盖**。  
   - 关键挑战仍在 **硬件实现（相位/幅度量化）**、**协同控制协议** 与 **大
