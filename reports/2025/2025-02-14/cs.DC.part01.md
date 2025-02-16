# 2025-02-14 · cs.DC · Part 1/1

> 论文数：11 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑02‑14 cs.DC（分布式计算）研究动态报告  
**数据来源**：本日 arXiv cs.DC（Distributed Computing）栏目共 11 篇论文的标题与摘要。  

---

## 一、热点方向概览

| 方向 | 代表性论文（题目） | 关键技术／方法 |
|------|-------------------|----------------|
| **1. 大语言模型（LLM）推理的弹性伸缩与调度** | \(\lambda\)Scale、Hybrid Offline‑online Scheduling、Anthemius、Janus（ViT 协同推理） | RDMA‑加速模型多播 + “execute‑while‑load”、混合整数规划 + 在线预取/解码调度、模型切分+ token‑pruning、块构造优化并行事务执行 |
| **2. 边缘‑云协同与AI加速** | Janus、SmartEdge、Seamless acceleration of Fortran intrinsics | 动态网络下的云‑端协同 Vision Transformer、IoMT 边缘‑云端糖尿病预测、利用 AMD AI Engines 加速 Fortran 基础运算 |
| **3. 区块链系统的性能建模、容量规划与并行执行** | “Mapping Interdisciplinarity in Research on DAOs”、Hyperledger Fabric 性能评估、Distributed Application Provisioning over Ethereum、Anthemius | 引文网络与主题建模、随机 Petri 网建模、可用性/容量/成本评估模型、块构造 + 并行执行算法 |
| **4. 异构/多核处理器在能耗与吞吐量上的调度优化** | Energy‑Aware Scheduling Strategies、Investigations of multi‑socket high core count RISC‑V、Hybrid Offline‑online Scheduling | 任务链流水线调度（FERTAC/2CATAC/HeRAD）、RISC‑V 64‑core多插槽伸缩、混合整数规划 + Lagrangian 预取策略 |
| **5. 可持续高性能计算（HPC）与新硬件** | Seamless acceleration of Fortran intrinsics、Investigations of multi‑socket high core count RISC‑V | 利用 AMD AI Engines (AI‑Engine dialect) 自动加速 Fortran，RISC‑V 高核数在HPC基准中的表现 |

> **总体趋势**：  
> 1. **从单体硬件向协同网络迁移**——LLM 与 Vision Transformer 等巨型模型不再只依赖单台 GPU，而是通过高速 RDMA、分布式推理管线或云‑边协同实现“边缘友好”与“弹性伸缩”。  
> 2. **调度智能化**——混合离线‑在线、贪心+动态规划、Lagrangian 预取等方法在提升硬件利用率（8%‑10%）和降低尾延迟（最高 5×）方面表现突出。  
> 3. **专用加速器的“零门槛”利用**——利用编译器/MLIR 框架把 Fortran、线性代数等传统 HPC 代码自动映射到 AMD AI Engines，凸显了“一键加速”理念。  
> 4. **区块链系统的系统层面建模**——通过 Petri 网、容量规划模型等手段将性能、成本与可用性可视化，为企业级部署提供决策支撑。  

下面逐篇展开，先对同一方向的共性进行梳理，再指出每篇工作的独特亮点。

---

## 二、方向 1：LLM/大模型推理的弹性伸缩与调度

### 1) 代表性工作概览

| 论文 | 目标场景 | 关键创新点 | 实验/评估 |
|------|----------|-----------|-----------|
| **\(\lambda\)Scale: Enabling Fast Scaling for Serverless Large Language Model Inference** | Serverless 云平台下的 LLM 推理，面对突发负载 | ①利用 RDMA 实现**模型多播**；②**execute‑while‑load** 异步传输‑执行管线；③自适应模型多播与分布式推理管线 **\(\lambda\)Pipe**；④跨 GPU/主机内存的模型管理层 | 在真实 LLM 推理工作负载上实现 **5×** 尾时延削减、**31.3%** 成本降低，优于现有 serverless 方案 |
| **Hybrid Offline‑online Scheduling Method for Large Language Model Inference Optimization** | LLM 推理服务的硬件利用率与吞吐量 | ①将调度问题抽象为 **混合整数规划 (MIP)**；②离线阶段通过 **最小化完工时间的装箱问题** 给出全局最优下限；③在线阶段使用 **排序 + 抢占调度**，并在每轮迭代利用 **拉格朗日方法** 评估 **prefill** 与 **decode** 的成本效率，动态决定抢占时机 | 在 LLaMA‑65B + GSM8K 场景下，硬件利用率从 **80.2% → 89.1%**，推理总时长 **201.0 → 190.58 s**；100 例实验平均提升 **8%** |
| **Janus: Collaborative Vision Transformer Under Dynamic Network Environment** | Vision Transformer 在资源受限边缘 + 不稳定网络环境下的推理 | ①融合 **Token Pruning** 与 **Fine‑to‑Coarse 模型切分**；② **非静态混合剪枝策略** 能在运行时根据网络带宽/延迟自适应剪枝程度与分割点；③实现云‑端协同推理，兼顾 **准确率、延迟、通信开销** | 在多任务基准上 **吞吐提升 5.15×**，在不同网络条件下 **延迟违规率下降 98.7%** 相比基线 |
| **Anthemius: Efficient & Modular Block Assembly for Concurrent Execution** | 区块链（以太坊）交易块的并行执行 | ①提出 **块构造算法**，在块生成阶段就将交易组织成可并行执行的子块；②通过 **模块化块装配**，减轻热点资源冲突导致的串行瓶颈 | 在多工作负载测试中，**并行执行引擎的吞吐提升超过 2×**（相当于顺序执行的 2 倍） |

### 2) 各工作间的差异与亮点

| 维度 | \(\lambda\)Scale | Hybrid Offline‑online | Janus | Anthemius |
|------|---------------------|------------------------|-------|-----------|
| **核心对象** | LLM 模型 (GPU) | LLM 推理任务调度 (GPU 集群) | Vision Transformer (模型 + token) | 区块链交易块 |
| **调度层级** | **网络层**（RDMA 多播）+ **执行层**（分布式 pipeline） | **系统层**（MIP + 在线抢占） | **模型层**（切分/剪枝）+ **网络层**（动态选择） | **块生成层**（并行化块装配） |
| **创新手段** | **execute‑while‑load**：模型在传输途中即开始推理；**\(\lambda\)Pipe** 自适应管线构建 | **混合整数规划 + Lagrangian 动态评估**；离线下界 + 在线抢占 | **Fine‑to‑Coarse 切分 + 非静态混合剪枝**，依据实时网络状态调节 | **块构造算法**：在生成阶段就最大化并行度，有效规避热点冲突 |
| **实验基准** | 实际 LLM 推理 trace（多模型、多负载） | LLaMA‑65B + GSM8K 推理任务 | 多种视觉任务（分类、检测等）+ fluctuating network | 以太坊工作负载的并行执行引擎 |
| **主要收益** | **5× 尾时延**、**31% 成本**降低 | **硬件利用率提升 8%**、**总时长下降 5%** | **吞吐提升 5.15×**、**延迟违规率下降 98.7%** | **吞吐提升 >2×**（相对顺序执行） |

> **解读**：  
> - **LLM 场景**的主要瓶颈从“模型加载慢”转向“调度与资源抢占”。\(\lambda\)Scale 通过网络层的 RDMA 多播把模型传输时间压到最低，而 Hybrid 方法则在调度层面精细化地决定何时插入 Prefill（前向）或 Decode（解码）任务，二者可视为“传输‑调度双驱动”。  
> - **视觉模型**的挑战在于 **网络波动** 与 **高算力需求**，Janus 通过 **动态 token 剪枝** 与 **模型切分** 把计算分散到云端与边端，实现了在不确定网络下的“稳定推理”。  
> - **区块链**的并行化不直接依赖硬件加速，而是 **块结构的优化**（Anthemius），显示了在分布式账本系统中 **软件层面的并行度提升** 与 LLM 场景的硬件/网络协同同样重要。

### 3) 对非专业读者的科普说明

- **LLM 推理**就像把一个巨大的语言模型装进一辆卡车，要送到不同的城市（GPU 节点）去工作。传统做法先把模型完整装车再出发，导致高峰期卡车排队。\(\lambda\)Scale 把模型像广播一样快速复制（RDMA），并让卡车在装载过程中就开始工作（execute‑while‑load），大幅缩短等待时间。  
- **Hybrid 调度**则像一位交通调度员，提前规划好哪些车辆（任务）该先走，哪些可以插队（prefill），并实时根据路况（硬件负载）抢占或重新安排，确保道路利用率最高。  
- **Janus**把一个大型视觉模型拆成两块：一块在云端跑，另一块在本地（边缘设备）跑，且可以随时“剪掉”不重要的部分（token pruning），确保即使网络慢也能保持流畅。  
- **Anthemius**类似于在火车站提前把乘客分批编组，使得同时上车的乘客不会在同一车厢争用同一条轨道，从而让火车（交易）更快完成。

---

## 三、方向 2：边缘‑云协同与AI硬件加速

| 论文 | 目标系统 | 关键技术 | 实验亮点 |
|------|----------|----------|----------|
| **Janus**（已在方向 1详述） | Vision Transformer 在动态网络的云‑边协同 | Token 剪枝 + 动态模型切分 + 非静态混合剪枝 | 吞吐提升 5.15×、延迟违规下降 98.7% |
| **SmartEdge: Smart Healthcare End-to-End Integrated Edge and Cloud Computing System for Diabetes Prediction** | IoMT 场景下的糖尿病预测 | **边缘‑云混合部署**、**集成学习 (Ensemble Voting)**、多因素风险模型 | 在多配置下 **预测准确率提升 5%** 相比单模型；同时评估 **延迟、响应时间**，证明边缘节点能满足实时需求 |
| **Seamless acceleration of Fortran intrinsics via AMD AI engines** | HPC 科学代码（Fortran）在 AMD AI Engine 上的自动加速 | **Flang + MLIR** 编译链 → 将 **Linear Algebra dialect** 降至 **AMD AIE dialect**；无代码改动 | 对适配工作负载，AI Engine 相比传统 CPU **显著提升性能**（具体数值未给出），实现“一键加速” |

### 共同点与差异

- **共同点**：三篇均聚焦 **“让高性能算力更易获取”**，通过软件层面的自动化或协同调度，降低用户（科研人员、医疗机构）对硬件细节的依赖。  
- **差异**：  
  - **Janus** 侧重 **视觉模型** 与 **网络波动** 的实时适配；  
  - **SmartEdge** 强调 **医疗数据的实时分析** 与 **集成学习** 的预测提升；  
  - **Fortran‑AIE** 则是 **传统 HPC 语言** 向 **新型 AI 加速器** 的迁移，重点在 **编译器技术**（Flang/MLIR）而非系统层面的部署。

### 非专业读者的科普

- **边缘计算**就像把“厨房”搬到离顾客更近的地方，**SmartEdge** 在医院现场的边缘设备上预处理患者数据，并只把必要的信息送往云端进行更复杂的机器学习，既保证了 **响应速度**（低延迟），也提升了 **预测准确度**（5%）。  
- **Fortran‑AIE** 则把传统的“老式厨具”（CPU）换成了 **新型 AI 炉灶**（AMD AI Engine），但厨师（程序员）不需要重新学习烹饪技巧——编译器自动把菜谱（代码）翻译成适合新炉灶的格式。

---

## 四、方向 3：区块链系统的性能建模、容量规划与并行执行

| 论文 | 研究问题 | 方法论 | 关键发现 |
|------|----------|--------|----------|
| **The Blind Men and the Elephant: Mapping Interdisciplinarity in Research on Decentralized Autonomous Organizations** | DAO 研究的跨学科成熟度 | **引用网络分析 + 主题建模 + 期刊/会议分析** | DAO 研究多为 **应用/案例驱动**，理论融合不足；业务/经济与计算机科学之间的 **知识流通** 仍显碎片化 |
| **A Comprehensive Hyperledger Fabric Performance Evaluation based on Resources Capacity Planning** | Hyperledger Fabric 参数对性能/成本的影响 | 构建 **随机 Petri Net** 模型，模拟区块大小、交易速率、资源容量等 | 发现 **块大小** 与 **到达率** 的组合会导致 **平均响应时间 1–25 s** 的大幅波动，提供调参指南 |
| **Distributed Application Provisioning over Ethereum based private and permissioned Blockchain: Availability modeling, capacity, and costs planning** | 评估私有/许可链在云环境下的可用性、容量与成本 | 构建 **可用性/容量模型**，针对 **Ethereum** 私链进行成本‑效益分析 | 结果可直接迁移至其他公链平台，提供 **容量‑成本规划** 框架 |
| **Anthemius**（已在方向 1介绍） | 区块并行执行的吞吐提升 | **块构造算法**，在块生成阶段即最大化并行度 | 并行执行引擎吞吐 **提升 >2×**，说明 **块结构** 对系统伸缩性至关重要 |

### 综合趋势

1. **从“性能评估”向“容量/成本可视化”进化**：Hyperledger 与 Ethereum 的工作通过 **Petri Net** 与 **可用性模型** 把系统的非功能属性（响应时间、成本）映射为可量化的指标，为企业级部署提供决策依据。  
2. **并行执行仍是提升吞吐的关键路径**：Anthemius 通过 **块级并行化** 打破传统顺序执行的天花板，展示了在交易冲突高的情境下仍可实现显著加速。  
3. **学科交叉仍不足**：DAO 研究的引用网络分析表明，技术实现和组织治理之间的 **理论融合** 仍待加强，这暗示未来会出现更多面向 **治理模型–技术实现协同** 的跨学科研究。

### 非专业读者的解释

- **区块链性能模型**就像为一条新建的高速公路做 **流量模拟**：通过 Petri 网（类似交通灯控制的数学模型）可以预测在不同车流（交易）与路宽（资源配置）下的行驶时间（响应时间）。  
- **Anthemius** 类似于在火车站把乘客按目的地提前分组，使得同一时间
