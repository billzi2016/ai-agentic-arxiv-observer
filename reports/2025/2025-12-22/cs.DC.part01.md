# 2025-12-22 · cs.DC · Part 1/1

> 论文数：9 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑12‑22  cs.DC（分布式计算） 研究动态报告**  
（共 9 篇论文，覆盖去中心化学习、LLM 推理调度、图模型仿真、推荐系统、网络安全观测平台、专家并行通信、GPU 计算抽象及 CFD 加速等方向）

---

## 一、热点方向概览

| 方向 | 关键技术/概念 | 代表性需求 | 近期突破 |
|------|--------------|------------|----------|
| **去中心化/个性化机器学习** | Evidential deep learning、信任感知聚合、专家并行通信的可移植实现 | 边缘设备数据异构、隐私保护、跨节点协同 | ① Murmura 用 **Dirichlet‑evidential 不确定性** 判别节点兼容性，实现“只跟好伙伴合作”。<br>② UCCL‑EP 将 **GPU‑CPU 控制通道 + GPUDirect RDMA** 迁移到多平台，提升 MoE 工作负载的可移植性。 |
| **大语言模型（LLM）推理服务的系统调度** | 长度感知调度、流水线分组、跨 SM 软流水线、megakernel 化 | 超长上下文（>128 K token）导致显存/算力利用失衡、尾时延高 | CascadeInfer 通过 **动态规划** 将请求划分为长度专属组，降低延迟 67%·尾时延 69%。<br>MPK 把多 GPU 推理融合为 **单个 mega‑kernel**，再利用 **SM‑level 任务图** 实现 1.7× 延迟提升。 |
| **分布式 HPC / 科学计算抽象** | 自适应 stencil 框架、统一内存池、跨节点弹性伸缩、GPU‑ONLY CFD 求解 | 传统 Python HPC 只能单机，难以在超算上弹性扩展 | CharmTyles‑驱动的 **adaptive stencil abstraction** 让 NumPy 代码几乎零迁移即可在多 GPU 上跑；SPUMA 采用 **统一内存 + memory‑pool** 将 OPENFOAM 完整移植 GPU，强删式加速达 65% 强伸缩、能耗降低 82%。 |
| **分布式系统平台 & 理论模型** | 分布式望远镜/诱捕平台、Node‑Capacitated Clique 与 Sublinear MPC 的仿真关系 | 大规模互联网攻击监测、理论模型可比性 | Holoscope 提供 **K3s+WireGuard** 的轻量化部署框架，实现跨洲监测；论文 3 给出 **强子线性 MPC 与 NCC** 在 **S = C = n^δ** 区间的 **正向/负向仿真** 边界。 |

> **总体趋势**：在“**异构、超大规模、低时延**”的驱动下，研究者正从 **算法层面的不确定性/可信度**（Murmura）转向 **系统层面的弹性与调度**（CascadeInfer、MPK、BLS alltoallv），并同步探索 **跨平台可移植性**（UCCL‑EP、SPUMA）与 **易用的高层抽象**（CharmTyles stencil、Holoscope）。这些工作共同指向“一站式、自动化、硬件感知”的分布式计算新范式。

---

## 二、代表性工作深度解读

### 1️⃣ Evidential Trust‑Aware Model Personalization in Decentralized Federated Learning for Wearable IoT  
**核心贡献**  
- 引入 **Evidence‑based Deep Learning（Dirichlet 分布）** 来量化 **epistemic uncertainty**，把模型对本地验证样本的“不确定度”直接解释为 **peer compatibility**。  
- 设计 **trust‑aware aggregation**：在每轮本地训练后，节点用本地验证集交叉评估其它节点模型，得到兼容性分数；只将可信度高的节点贡献纳入聚合，并使用自适应阈值实现 **personalized**（本地专属）模型。  

**方法亮点**  
- 与传统 DFL 中的全局模型或基于经验的节点筛选不同，Murmura 的不确定性度量是 **可解释且可微** 的，能够在训练过程中自动调节。  
- 采用 **跨节点交叉评估 + Dirichlet‑evidential loss**，避免了额外的通信开销，仅用本地验证样本即可完成兼容性计算。  

**实验场景**  
- 三个 **可穿戴 IoT** 数据集（UCI HAR、PAMAP2、PPG‑DaLiA）均为 **高度非 IID**（传感器位置、用户活动差异大）。  
- 与基线相比：在非 IID 条件下 **性能下降 0.9% vs 19.3%**，收敛速度提升 **7.4×**，对超参数（学习率、阈值）鲁棒性好。  

**科普解释**  
> 想象每个智能手环都是一个“学生”，他们各自学到的知识（模型）可能不完全相同。Murmura 让手环在共享答案前先判断对方的答案是否“可信”，如果不可信就不抄作业，既保留个人的学习风格，又能从好伙伴那里快速进步。

---

### 2️⃣ CascadeInfer: Length‑Aware Scheduling of LLM Serving with Low Latency and Load Balancing  
**核心贡献**  
- 通过 **请求长度感知** 将同一 LLM 的多实例划分为 **Length‑Specialized Groups**，形成 **pipeline**，让短请求与长请求在不同阶段并行，显著提升 GPU 利用率。  
- 提出 **动态规划算法** 在运行时寻找最优 **stage partition**（每组请求长度区间），并配合 **runtime range refinement** 与 **decentralized load (re)balance**，实现跨组与组内的负载平衡。  

**方法亮点**  
- 首次将 **length heterogeneity** 视为调度维度，而非仅靠 batch size 或 token‑padding 处理。  
- 采用 **分层调度**（全局分组 → 组内细粒度再平衡），实现 **端到端 QoE（质量体验）** 优化。  

**实验结果**  
- 在同等硬件配置下：**端到端延迟** 降低 **最高 67%**，**尾时延** 降 **最高 69%**，**系统吞吐量** 提升 **2.89×**，显著优于现有多实例调度系统（如 vLLM、AirScheduler 等）。  

**科普解释**  
> 把 GPU 想成一条高速公路，传统调度让各种大小的车辆（请求）混在一起，导致长车拖慢短车。CascadeInfer 把道路划分成专门给“大卡车”或“小汽车”走的车道，形成流水线，让每类车辆都跑得更快。

---

### 3️⃣ Simulations between Strongly Sublinear MPC and Node‑Capacitated Clique  
**核心贡献**  
- 在 **强子线性 MPC**（每机器内存 \(S=n^{\delta}\)）与 **Node‑Capacitated Clique (NCC)**（每节点带宽 \(C=n^{\delta}\)）两类 **图分布式模型** 之间，给出 **正向、负向仿真** 的完整理论框架。  

**技术要点**  
- **正向仿真**：在满足总内存/带宽相等 \(SM=nC\) 的前提下，构造 **输入表示、机器/节点映射**，实现 **常数因子开销** 的轮次保持。  
- **负向结果**：通过 **通信瓶颈** 与 **局部存储限制** 证明在某些 **问题族（如全局聚合、最短路）** 与 **图类**（稀疏 vs 稠密）下，两模型不可相互模拟。  

**价值**  
- 为跨模型 **算法移植** 提供准则：当算法在 MPC 中已知复杂度时，可判断其在 NCC 中是否可直接实现，反之亦然。  
- 为 **下一代分布式图处理系统**（如 **Spark + NCC**）的设计提供理论上限与瓶颈指引。  

**科普解释**  
> 想象两种不同的“厨房”：一种是把所有厨具放在很多小柜子里（MPC），另一种是每个厨师只有少量工具但可以快速传递（NCC）。这篇工作告诉我们，在什么情况下可以把一道菜的做法从一种厨房搬到另一种厨房而不变慢，或者根本搬不过去。

---

### 4️⃣ Faster Distributed Inference‑Only Recommender Systems via Bounded Lag Synchronous Collectives  
**核心贡献**  
- 在 **全同步 all‑to‑allv**（不规则的稀疏特征查询）上引入 **Bounded Lag Synchronous (BLS)** 机制：允许 **慢节点** 在 **若干迭代** 内“落后”，而不阻塞快节点的计算。  

**实现细节**  
- **BLS 参数**（最大滞后轮数）由运行时监控 **进度差** 自动调节。  
- 在 **PyTorch Distributed** 后端实现 **BLS alltoallv**，保持 **推理精度** 完全不变（因为 DLRM 推理对偶然的特征延迟不敏感）。  

**实验发现**  
- 对 **均衡、同质访问** 场景（embedding 表访问分布均匀）收益有限。  
- 对 **不均衡、强不规则** 场景（如热点热点特征、节点间网络抖动）可显著 **降低尾时延、提升吞吐**；在最佳案例中几乎完全掩盖进程间的延迟差异。  

**科普解释**  
> 想象一场多人接力赛，传统做法要求所有人同时起跑、同步交棒，最慢的那个人拖慢全队。BLS 允许慢选手在前面落后几棒，等到快选手跑完后再补上，整体时间更短，且比赛结果不受影响（推荐精度保持不变）。

---

### 5️⃣ Holoscope: Open and Lightweight Distributed Telescope & Honeypot Platform  
**核心贡献**  
- 构建 **轻量化、云原生** 的 **分布式攻击观测平台**，支持 **被动（telescope）** 与 **主动（honeypot）** 两种感知方式。  

**系统设计**  
- 基于 **K3s（轻量化 Kubernetes）** 与 **WireGuard** 实现 **安全、跨域节点互联**，并通过 **Infrastructure‑as‑Code** 自动化 **节点注册、传感器编排、故障恢复**。  
- 模块化插件框架允许快速集成 **流量捕获、恶意代码分析、可视化 Dashboard** 等功能。  

**部署成果**  
- 在 **欧洲多所大学** 与 **巴西数个云运营商** 成功跑通，形成统一的 **攻击视图**，为跨地域的 **大规模网络攻击趋势** 研究提供基础设施。  

**科普解释**  
> 想象全球有很多“望远镜”和“诱捕器”，它们分别观察和吸引黑客。Holoscope 像一套自动化的“天文台”，把这些设备连成一张安全的网，让研究者能实时看到黑客的“星系”分布。

---

### 6️⃣ UCCL‑EP: Portable Expert‑Parallel Communication  
**核心贡献**  
- 将 **Mixture‑of‑Experts（MoE）** 中的 **expert parallelism (EP)** 通信从 **GPU‑direct RDMA**（依赖特定 GPU‑NIC 紧耦合）迁移到 **GPU‑CPU 控制通道 + 多线程 CPU 代理** 的可移植实现。  

**技术实现**  
- **紧凑的 token‑routing 命令** 通过 **PCIe** 送至 CPU，CPU 代理再使用 **GPUDirect RDMA** 替代 GPU 直接发起。  
- 通过 **RDMA immediate data** 模拟 **ordering semantics**，兼容 **不支持顺序保证的 NIC**（如 AWS EFA）。  

**性能表现**  
- 在 **AWS EFA** 上的 **dispatch** 与 **combine** 吞吐提升 **最高 2.1×**。  
- 在 **NVIDIA‑only** 环境保持与 **DeepEP** **相当**。  
- 对 **SGLang** 令牌吞吐提升 **40%**，并在 **AMD + Broadcom** 环境上使 **DeepSeek‑V3** 训练吞吐提升 **45%**（16 节点）。  

**科普解释**  
> 传统的 MoE 通信像是两辆车只能在专用高速路上直接换零件，受道路（硬件）限制很大。UCCL‑EP 把零件先送到“调度中心”（CPU），再由中心统一指挥换装，让任何道路（GPU + NIC 组合）都能高效工作。

---

### 7️⃣ An Adaptive Distributed Stencil Abstraction for GPUs  
**核心贡献**  
- 在 **Python** 生态中提供 **自适应、分布式** 的 **stencil（模板）计算** 抽象，使科研代码从 **单节点 NumPy** 迁移到 **多节点 GPU** 时几乎无需改写。  

**实现要点**  
- 基于 **CharmTyles**（Charm++ 的 Python 包装）实现 **adaptive runtime**：运行时可 **动态增删节点**，并自动重分配数据块。  
- 采用 **类 NumPy** 的 API（如 `arr = stencil(arr)`），降低学习成本。  
- 对比 **专用 stencil DSL** 与 **通用 NumPy 替代品**，在多 GPU 环境下分别实现 **显著加速**（实验细节见论文）。  

**弹性展示**  
- 在一次运行中通过 **runtime rescaling** 将进程数从 8 节点平滑扩展到 16 节点，记录的 **重新分配开销** 仅为总运行时间的 <5%。  

**科普解释**  
> “Stencil” 类似于在网格上做一次局部的数学运算（比如热传导）。过去需要手写 C++ 或专用语言才能跑在超级计算机上。这个框架让你像写普通的 NumPy 代码一样写科研程序，系统会在后台自动把工作分配到多台 GPU 上，并且还能在运行时随时增减机器。

---

### 8️⃣ SPUMA: a minimally invasive approach to the GPU porting of OPENFOAM  
**核心贡献**  
- 将 **OPENFOAM** 整个求解器 **直接移植到 GPU**，采用 **portable programming model + unified memory pool**，实现 **最小侵入式**（代码改动最少）加速。  

**技术细节**  
- **Unified Memory**（UM）让 CPU 与 GPU 共享同一地址空间，省去显式内存拷贝；**memory pool manager** 负责在 UM 上做 **高效块分配/回收**，降低碎片。  
- 兼容 **NVIDIA（A100）** 与 **AMD（MI250X）** 两大主流加速器，使用同一代码基线。  

**实验结果**  
- 在 **LUMI (AMD MI250X)** 与 **Leonardo (NVIDIA A100)** 两座 **pre‑exascale** 集群上运行 **DrivAer** 工业基准（≈8 M cells/GPU）：  
  - **强伸缩**：8 M cells/GPU 时 **65%** 效率，接近线性放大。  
  - **弱伸缩**：20 GPU 时 **75%–85%** 效率；使用 **NVIDIA AmgX** 线性求解器时效率 **≥90%**
