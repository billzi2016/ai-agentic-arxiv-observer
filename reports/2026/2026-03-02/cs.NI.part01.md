# 2026-03-02 · cs.NI · Part 1/1

> 论文数：10 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑03‑02  cs.NI（网络与互联网）研究动态报告**

---

## 一、当日热点方向概览

| 序号 | 方向 | 涉及篇数 | 关键技术/概念 |
|------|------|----------|--------------|
| 1️⃣ | **AI‑驱动的网络自组织与管理** | 4（[3]、[5]、[7]、[8]） | Intent‑based networking、Contract‑theoretic semantics、Federated Agentic AI、Large Language Model（LLM）推理代理 |
| 2️⃣ | **无人机/卫星网络的高效资源调度** | 3（[1]、[4]、[9]） | 免费空间光学（FSO）卫星下行、预测重要抽样（PIS）+ LSTM‑MDN、RFSoC全连接 MIMO Mesh |
| 3️⃣ | **语义通信与隐蔽传输** | 2（[2]、[4]的语义层面） | 合约模型、Prospect Theory、正则化扩散‑Soft Actor‑Critic（RDSAC） |
| 4️⃣ | **网络安全与抗攻击机制** | 2（[6]、[10]） | 混沌频率跳频（C‑FHSS）、链路自适应功率（LAQPC）、SDN‑SYN PoW、非交互式 Proof‑of‑Work |
| 5️⃣ | **面向 6G 的轻量化大模型** | 1（[7]） | 参数规模‑性能‑效率三维评估、Edge Score、6G‑Bench 基准套件 |

> **总体趋势**：AI/ML 正向网络层层渗透——从宏观的意图抽取、合约设计到微观的端侧推理、联邦学习；同时，**能耗、可靠性、保密性**依旧是卫星与 UAV 体系的重要制约因素，驱动了光学链路、重要抽样、混沌频谱等跨层方案的出现。  

---

## 二、代表性工作详解（按方向归类）

### 1. AI‑驱动的网络自组织与管理

| 编号 | 论文 | 任务场景 | 关键贡献 | 方法亮点 | 实验对象/数据 |
|------|------|-----------|----------|----------|---------------|
| **[3]** | *Contract-based Agentic Intent Framework for Network Slicing in O‑RAN* | O‑RAN 无线接入网的网络切片（Network Slicing） | 提出 **CAIF**（Contract‑based Agentic Intent Framework），在意图抽取与策略执行之间加入**闭环合约审计**，提供**确定性安全保证**。 | - 将 **意图抽取**（概率化）与 **策略执行**（硬约束）解耦<br>‑ 引入“合约”概念，形式化描述 RAN 约束<br>‑ 在 O‑RAN 测试平台上实现并验证 | O‑RAN 实验床；对比基线 “直接执行”方案；指标：切片 KPI 违规率、系统吞吐 |
| **[5]** | *Federated Agentic AI for Wireless Networks* | 低空无线网络（LAWNs）等资源受限、数据异构的无线系统 | 系统化 **Federated Agentic AI（FAI）**框架，阐释 **FL** 与 **Agentic AI** 各环节的对应关系，展示 **FRL**（Federated Reinforcement Learning）在 **动作决策** 上的提升。 | - 梳理 **Agentic AI** 循环（感知‑决策‑执行‑学习）对应的 **FL** 类型（水平、垂直、跨域等）<br>‑ 案例使用 **FRL** 改进低空网络的 **决策延迟** 与 **任务完成率** | LAWNs 场景仿真；对比集中式 RL、单机 FL；指标：决策延迟、成功任务比例、通信开销 |
| **[7]** | *How Small Can 6G Reason? Scaling Tiny Language Models for AI‑Native Networks* | 6G 标准化对 **网络级语义推理** 的需求 | 首次提供 **参数规模‑性能‑资源** 三维评估，推出 **Edge Score**（把准确率正规化至延迟与内存），指明 **1.5‑3B** 参数区间的模型最具 **边缘部署价值**。 | - 建立 **6G‑Bench**（30 任务、5 类能力）<br>‑ 系统评测从 **135M** 到 **7B** 参数模型<br>‑ 发现 **非单调** 的规模‑效益关系，提出 **稳定性转折点**（1‑1.5B） | 开源代码/结果 GitHub；在同一硬件平台（CPU‑GPU）上做 **单查询** 推理，记录 **Latency、Memory**，算出 Edge Score |
| **[8]** | *Large Language Models as Bidding Agents in Repeated HetNet Auction* | 异构网络（HetNet）中的 **频谱拍卖**，UE 需在预算约束下长期竞争 | 将 **LLM**（如 GPT‑4、Claude‑1）包装成 **智能 bidding agent**，能够 **回顾历史、预测竞争** 并在**多轮**拍卖中自适应出价，显著提升 **渠道获取率** 与 **预算利用率**。 | - 将 **LLM** 迁移至边缘，采用 **轻量化 prompts** 与 **few‑shot** 学习<br>‑ 与传统 **myopic/greedy** 策略对比，展示 **长期收益** 优势<br>‑ 通过 **预算约束** 强化学习实现 **行为约束** | HetNet 仿真平台；10‑30 个 UE 参与 1000 轮拍卖；指标：渠道访问频次、预算消耗、总效用 | 

> **科普解释**：这些工作本质上是在让网络“会思考”。传统网络只能按照预先写好的规则走，而现在的系统会先“听”运营商的意图或市场规则，再“签约”“学习”“推理”，在不违反安全或法律的前提下自行做出最优决策。

---

### 2. 无人机 / 卫星网络的高效资源调度

| 编号 | 论文 | 任务场景 | 关键贡献 | 方法亮点 | 实验对象/数据 |
|------|------|-----------|----------|----------|---------------|
| **[1]** | *Energy Efficient Traffic Scheduling For Optical LEO Satellite Downlinks* | LEO 星座（如 Starlink）下行光学链路，服务 **地球观测 / 远程 IoT**（非实时） | 在 **能耗受限** 的卫星上设计 **静态/自适应调度**，兼顾 **交付率（delivery ratio）** 与 **能源效率**。提出 **阈值方案、启发式排序、强化学习（RL）** 三大类。 | - **阈值方案**：基于云层覆盖率设定最低功率阈值<br>‑ **启发式排序**：对数据包按优先级/天气置信度排序<br>‑ **RL**：在线学习在多变天气下的最优功耗‑交付权衡 | 使用 **历史气象数据**（云覆盖分布） + 多种 **数据量** 场景进行仿真；对比 **静态** 与 **自适应** 的交付率与能耗 |
| **[4]** | *Predictive Importance Sampling Based Coverage Verification for Multi‑UAV Trajectory Planning* | 多 UAV 为 **URLLC**（超可靠低时延）用户提供 **毫米波** 视距覆盖 | 通过 **预测重要抽样（PIS）** 将覆盖验证的采样聚焦到**可能失效区域**，显著降低计算复杂度；随后嵌入 **MADDPG**（多智能体 DDPG）进行协同轨迹规划。 | - **LSTM‑MDN** 捕捉用户轨迹的多模态分布<br>‑ **Defensive Mixture Sampling** 抗预测误差<br>‑ 证明 **无偏**、**低方差** 的 PIS 估计<br>‑ 与 **多目标奖励**（吞吐、覆盖、公平、能耗）结合 | 仿真对标三种最新方法；指标：覆盖率、吞吐量、验证时延；显著降低采样量（>80%） |
| **[9]** | *Demonstration of a 1.2 Gbps Always‑on Fully‑Connected Mesh Network with RFSoC SDRs* | 四架 UAV 之间的 **全连接（完全图）** MIMO Mesh，实时 **4K 视频** 传输 | 基于 **AMD/Xilinx Zynq UltraScale+ RFSoC (ZCU111)** 实现 **12 条 2×2 MIMO** 链路，整体吞吐约 **1.2 Gbps**，首次展示 **全双工 FDD**、**数字自适应均衡** 与 **相邻频段滤波** 的协同。 | - 完全自行设计 **PHY** 与 **MAC**（自适应均衡、LDPC 编码）<br>‑ 所有链路 **常驻**，无需按需建立<br>‑ GUI 实时监控 **EVM、SINR、BER** 并支持动态参数调节 | 实验室无人机测试平台；4K 未压缩视频（30 fps）实时流；指标：每链路速率、端到端延迟、误码率 | 

> **科普解释**：这些研究在解答“怎样在有限的能源、频谱、硬件资源下，把尽可能多的数据送到地面或空中终端”。卫星使用光学链路能提供 Tb 级速率，但受天气影响大；无人机则利用 **预测模型** 把“可能掉线”的位置提前规避；而 RFSoC 则在硬件层面把 **全连接网状拓扑** 做到了实时、低时延。

---

### 3. 语义通信与隐蔽传输

| 编号 | 论文 | 场景 | 关键贡献 | 方法亮点 |
|------|------|------|----------|----------|
| **[2]** | *Regularized Diffusion‑based Contract Model for Covert Semantic Entropy Control in LAENets* | 低空经济网络（LAENets）中 **UAV** 进行 **低探测概率（Low‑POD）** 任务传输 | 提出 **激励感知的语义熵控制框架**，通过 **合同模型** 与 **Prospect Theory (PT)** 捕捉 **基站对语义服务的主观效用**，并用 **RDSAC**（Regularized Diffusion‑based Soft Actor‑Critic）求解最优合约。 | - 合约形式化 UAV 的 **抽象层级 ↔ 传输成本**<br>‑ **扩散熵正则化** 与 **动作熵正则化** 同时约束学习过程，提升收敛与鲁棒性 |
| **[4]**（语义层面） | 同上（在 URLLC 场景中通过 **PIS** 进行**预测覆盖**） | - | - | - | 

> **科普解释**：在需要“隐形”传输的场合，传统的比特级通信浪费大量能量。这里的研究通过 **控制语义抽象程度**（即把“信息”浓缩成更少的概念），并用 **合同理论** 把“服务质量”和“付费”对接，最终实现 **低功率、低探测** 的可靠传输。

---

### 4. 网络安全与抗攻击机制

| 编号 | 论文 | 场景 | 关键贡献 | 方法亮点 |
|------|------|------|----------|----------|
| **[6]** | *Resilient Chaotic Cross‑Layer Routing for Smart Grid IoT Networks* | 智能电网 / 工业 IoT，面对 **jamming** 与 **异构流量**（监测 VS 关键故障） | 设计 **DAMCR**（Distributed Adaptive Multi‑Radio Cross‑Layer Routing），融合 **Chaotic FHSS**（C‑FHSS）提升物理层抗干扰，和 **Link‑Adaptive Quality Power Control (LAQPC)** 实现能耗自适应，支持 **优先级消息分类**。 | - 多无线技术（LoRa、Wi‑Fi、双频）协同路由<br>‑ **混沌** 频谱跳变提升对抗 **有意干扰** 的能力<br>‑ 在 **MATLAB** 多衰落模型下 **PDR>95%**、**端到端延迟 17‑23 ms** |
| **[10]** | *SDN‑SYN PoW: Adaptive Ingress‑Aware Defense with Non‑Interactive PoW Against Volumetric SYN Floods* | 大规模 **TCP SYN Flood** 攻击的边缘防护（SDN 环境） | 将 **非交互式 PoW** 与 **SDN 控制器** 结合，实现 **入口感知** 的难度动态调节；提出 **Difficulty Discovery Protocol** 仅在成功三次握手后才提升难度，降低误伤。 | - **Ingress‑wide** 与 **Prefix‑level** 两级细粒度防御<br>‑ **PoW** 难度随流量突增自动上调<br>‑ 实验显示 ** benign 客户端吞吐提升 11.7%**、误判率 < 0.8% |

> **科普解释**：传统的 SYN‑Cookie 等防御只在服务端做“过滤”，而 **SDN‑SYN PoW** 把“难题”前置到网络入口，让攻击者在连接建立前就要付出计算成本，且只对真正的攻击流量加码，几乎不影响正常用户。**DAMCR** 则在物理层使用 **混沌跳频**（类似随机换频道）来躲避有目的的干扰。

---

### 5. 面向 6G 的轻量化大模型

| 编号 | 论文 | 任务 | 关键发现 |
|------|------|------|----------|
| **[7]** | 同上 | 6G‑Bench 中 **30** 任务（网络切片决策、路由规划、资源调度等） | - **Deterministic accuracy** 从 0.224（135 M）提升至 0.707（7 B）<br>‑ **非线性** 的规模效益：1‑1.5 B 区间出现 **稳定性跃迁**（Δ₅ 从 0.356 ↓ 0.138）<br>‑ **Edge Score** 表明 **1.5‑3 B** 参数模型在 **延迟 × 内存** 限制下性价比最高 | 

> **科普解释**：人们常以为“大模型就一定好”。这篇工作用 **6G‑Bench** 进行系统测评，发现 **中等规模（≈2 B）** 的模型在 **准确率** 与 **边缘算力**（CPU、内存）之间取得最佳平衡，提示 6G 网络的 AI 推理可以使用 **“小而精”的模型**。

---

## 三、新颖方法与技术细节

| 方法 | 所属论文 | 关键创新点 |
|------|----------|------------|
| **阈值调度 + 启发式排序 + RL** | [1] | 结合天气概率阈值、数据包优先级排序以及在线强化学习，分别在**静态**与**自适应**两条路径上提升卫星下行能效。 |
| **RDS
