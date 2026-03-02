# 2026-02-25 · cs.NE · Part 1/1

> 论文数：4 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑02‑25 cs.NE（神经与进化计算）每日研究动态报告  

## 一、当日热点概览  
1. **元启发式在医疗运筹中的落地** – 首篇论文展示了 **Genetic Algorithm (GA)** 在多中心门诊预约排程的全流程自动化，并实现了约束 100% 满足、患者等待时间显著下降。  
2. **不可逆信息流下的神经计算** – “**Stream Neural Networks (StNN)**” 提出 **epoch‑free**（无周期）学习范式，核心是保持 **persistent temporal state** 的 **stream neuron**，并在理论上证明了状态收敛与稳定性。  
3. **连续时间序列的内部振荡机制** – “**Pulse‑Driven Neural Architecture (PDNA)**” 在 **Closed‑form Continuous‑time (CfC)** 网络中加入可学习的正弦脉冲，显著提升了模型对输入缺失的鲁棒性（gap robustness）。  
4. **基于局部 Hebbian 学习的 Reservoir 读出** – “**RECAP**” 将 **Hebbian Co‑Activation Prototypes** 与未训练的 **Reservoir Computing** 结合，实现了无需误差反向传播的图像分类，并在 **MNIST‑C** 的腐蚀测试中表现出强鲁棒性。  

这四篇工作共同凸显了 **“生物启发 + 本地/在线学习”** 与 **“面向真实流式/调度任务的元算法”** 两大趋势：一方面，研究者正尝试把大脑的局部学习机制移植到机器学习模型，以获得更好的适应性与稳健性；另一方面，针对 **不可重放、实时约束** 的实际场景（如医院调度、数据流处理），正在探索摆脱传统批量/epoch 训练的全新计算范式。

---

## 二、代表性工作概览  

| 编号 | 论文题目 | 关键技术 / 方法 | 目标任务 | 实验对象 / 数据集 | 主要结论 |
|------|----------|----------------|----------|-------------------|----------|
| 1 | **Outpatient Appointment Scheduling Optimization with a Genetic Algorithm Approach** | 两种 **GA** 变体（Pre‑Ordered 与 Unordered） | 多中心门诊预约排程（兼顾临床安全与患者物流） | 合成 50 项医疗行为、4 家医院的数据集 | **100 % 约束满足**；Idle Time Ratio (ITR) < 0.4；显著优于 FCFS 与 Random（p < 0.001） |
| 2 | **Stream Neural Networks: Epoch‑Free Learning with Persistent Temporal State** | **StNN** 框架、**Stream Network Algorithm (SNA)**、**stream neuron**（持续状态） | 对 **不可逆** 输入流的长期依赖学习 | 理论分析 + “phase‑space” 实验 | 证明了（1）无状态映射无法捕捉时序；（2）状态有界；（3）若 λ < 1 则收敛（收缩映射） |
| 3 | **Pulse‑Driven Neural Architecture: Learnable Oscillatory Dynamics for Robust Continuous‑Time Sequence Processing** | **PDNA**：脉冲模块（可学习正弦振荡）+ 自注意力模块 | 连续时间序列（sMNIST）在 **输入缺失** 情形下的稳健性 | sMNIST（5 组随机种子） | 脉冲版在 **multi‑gap** 测试中提升 **4.62 pp**（Cohen d = 0.87，p = 0.041）；自注意力版提升 **2.78 pp** |
| 4 | **RECAP: Local Hebbian Prototype Learning as a Self‑Organizing Readout for Reservoir Dynamics** | **Hebbian Co‑Activation Prototypes**、**prototype‑matching** 读取层 | 图像分类（无误差反向传播、在线更新） | MNIST‑C（多种腐蚀） | 在未见腐蚀样本的情况下保持高准确率，展示了 **局部 plasticity** 的天然鲁棒性 |

---

## 三、逐篇深度解读  

### 1. Outpatient Appointment Scheduling Optimization with a Genetic Algorithm Approach  

**背景**  
多中心医院的门诊预约需要同时满足 **临床安全协议**（如不同检查之间的相互禁忌）与 **患者物流**（最小化跨医院往返）。传统的 **First‑Come, First‑Served (FCFS)** 或 **随机选择** 只能在单一维度上做出妥协，导致大量时间冲突与患者不满。  

**方法**  
- 设计了两种 **Genetic Algorithm** 变体：  
  - **Pre‑Ordered GA**：在染色体编码阶段预先对医疗行为进行拓扑排序，保证初始种群已部分满足前后依赖。  
  - **Unordered GA**：不进行预排序，完全依赖遗传算子（交叉、变异）在进化过程中自行发现可行解。  
- 适应度函数同时衡量 **约束满足率** 与 **Idle Time Ratio (ITR)**（空闲时间占比），并加入 **跨中心出行次数** 作为惩罚项。  

**实验**  
- 使用了 **50 项医疗行为**（检查、手术、咨询等）在 **4 家医院** 的合成数据。  
- 与 **FCFS** 与 **Random Choice** 两个基线进行对比，评估指标包括约束违反率、ITR、跨中心旅行次数。  

**结果**  
- 两个 GA 变体均实现 **100 % 约束满足**，而 FCFS 在 **60 %**、Random 在 **40 %** 的情形下出现冲突。  
- ITR 常低于 **0.4**（显著优于基线），并且跨中心出行次数显著下降。  
- 两种 GA 在 **第 100 代** 前收敛至相近的全局最优解；Ordered 变体因搜索空间更集中，收敛速率略快。  

**意义**  
- 证明 **元启发式**（GA）能够在高维、约束繁复的真实运营场景中自动生成可执行的排程，取代传统需要人工干预的经验调度。  
- 为医院信息系统提供了 **可直接落地** 的算法模块，降低了运营成本并提升患者体验。  

---

### 2. Stream Neural Networks: Epoch‑Free Learning with Persistent Temporal State  

**背景**  
绝大多数深度学习模型假设训练数据可以多次遍历（epoch），并且输入可以随时回放。但在 **实时监控、传感器流、金融交易** 等场景中，数据是 **不可逆、一次性** 的——过去的样本不再可得，传统的 **批处理 + 反向传播** 并不适用。  

**方法**  
- 引入 **Stream Neural Network (StNN)** 框架，核心是 **stream neuron**：每个神经元内部拥有 **persistent temporal state**，该状态随每一次输入持续演化。  
- 提出 **Stream Network Algorithm (SNA)**：在每个时间步，仅依据当前输入与神经元内部状态执行前向更新，无需保存历史样本。  
- 给出三条 **结构性保证**：  
  1. **无状态映射** 在不可逆流下会退化为纯粹的瞬时过滤器，无法编码时序依赖。  
  2. 在 **激活函数满足轻度有界** 条件下，状态变化保持有界。  
  3. 当 **λ < 1**（映射的收缩系数）时，状态转移算子是 **contractive**，保证长期执行的 **稳定性**。  

**实验**  
- 通过 **相空间（phase‑space）分析** 展示状态随时间的轨迹收敛趋势。  
- 在 **连续追踪任务** 中（如一维信号预测），验证了状态的有界性与收敛性，且误差随时间不增长。  

**意义**  
- 为 **不可回放流** 场景提供了 **最小化计算模型**：只需存储每个神经元的一个标量/向量状态，而不必保存整个批次的激活。  
- 为未来 **边缘计算** 与 **嵌入式 AI**（受限存储、实时约束）奠定了理论与实现基础。  

---

### 3. Pulse‑Driven Neural Architecture: Learnable Oscillatory Dynamics for Robust Continuous‑Time Sequence Processing  

**背景**  
连续时间递归网络（如 **CfC**）在处理高频、非均匀采样的时间序列时，往往过度依赖外部输入的连续性。真实信号经常出现 **片段缺失（gap）** 或 **噪声突发**，导致模型在测试时性能大幅下降。  

**方法**  
- 在 **CfC** 网络基础上加入 **pulse module**：生成 **结构化正弦波** $A\sin(\omega t + \varphi(h))$，其中振幅 $A$、频率 $\omega$、相位偏移 $\varphi$ 均可学习，且相位依赖于当前隐藏状态 $h$。  
- 添加 **self‑attend module**：对隐藏状态执行 **循环自注意力**，增强内部信息的相互作用。  
- 两个新模块分别构成 **pulse variant** 与 **self‑attend variant**，与 **baseline CfC** 进行对比。  

**实验**  
- 使用 **sequential MNIST (sMNIST)**，在 **5 个随机种子** 下进行 **多 gap** 测试：在测试阶段随机删除输入序列的若干连续片段。  
- 评估指标为 **multi‑gap accuracy** 增益（相较于 baseline 的提升）。  

**结果**  
- **pulse variant** 在多 gap 场景中提升 **4.62 pp**，效应量 **Cohen’s d = 0.87**（大效应），统计显著 (p = 0.041)。  
- **self‑attend variant** 也取得 **2.78 pp** 的提升，虽略逊于 pulse 但仍统计显著。  
- 对照实验使用 **随机噪声扰动**（等幅度）未带来提升，说明提升源自 **结构性振荡** 而非单纯的动力学噪声。  

**意义**  
- 通过 **内部可学习振荡**，模型获得了一种“内部时钟”，即使外部输入中断，也能维持状态的连续演化，从而实现 **gap robustness**。  
- 为 **生物神经系统的节律性**（如脑波）提供了可工程化的实现路径，开启了 **可解释的时间感知** 研究方向。  

---

### 4. RECAP: Local Hebbian Prototype Learning as a Self‑Organizing Readout for Reservoir Dynamics  

**背景**  
现代视觉模型几乎全部依赖 **误差反向传播** 与全局梯度优化，这在 **在线学习、硬件受限** 或 **生物可解释性** 场景下并不理想。相反，生物大脑利用 **高维群体活动 + 局部 Hebbian 可塑性** 来实现稳健感知。  

**方法**  
- 把 **Reservoir Computing**（未训练的高维递归网络）作为特征提取器，保持其 **随机、固定权重**。  
- 设计 **Hebbian Co‑Activation Prototypes**：对每个类别维护一个 **prototype 矩阵**，通过 **局部共激活掩码**（对每对 reservoir 单元的激活乘积）进行 **Hebbian‑like potentiation‑decay** 更新。  
- 推理时，将当前 **time‑averaged reservoir响应** 与各类别 prototype 进行 **overlap‑based 匹配**，得到分类结果。  
- 该读出层不依赖误差梯度，可 **在线增量更新**。  

**实验**  
- 在 **MNIST‑C**（包含噪声、模糊、几何变形等 15 种腐蚀）的 **无腐蚀训练** 条件下评估鲁棒性。  
- 与传统端到端 CNN 对比，RECAP 在多数腐蚀类型上保持 **高准确率**（具体数值未在摘要中提供），显示出对未知噪声的天然免疫力。  

**意义**  
- 证明 **局部 Hebbian 机制 + Reservoir 动力学** 能够形成 **自组织的记忆原型**，即使在 **未见噪声** 环境中也能保持辨识能力。  
- 为 **边缘 AI**、**可解释 AI** 以及 **神经形态硬件**（如 Loihi）提供了兼容 **本地学习规则** 的架构方案。  

---

## 四、方向内对比与亮点提炼  

### （1）生物启发的内部动力学：PDNA vs. RECAP  
| 项目 | PDNA | RECAP |
|------|------|-------|
| **核心灵感** | 可学习正弦振荡（类似神经节律） | Hebbian 共激活（局部塑性） |
| **模型主体** | **CfC** 连续时间递归网络 + 脉冲/自注意力模块 | **Reservoir**（随机递归） + Hebbian prototype 读取层 |
| **目标** | 提升 **输入缺失** 情形下的连续时间序列稳健性 | 提升 **图像腐蚀** 环境下的分类稳健性 |
| **学习方式** | 端到端误差反向传播（仍使用梯度） | 完全 **无误差反向传播**，仅局部 Hebbian 更新 |
| **实验场景** | sMNIST 多 gap 测试 | MNIST‑C 多种腐蚀测试 |
| **关键结果** | 脉冲模块 +4.62 pp 边缘提升（大效应） | 在未见腐蚀样本时保持高准确率，展示“天然鲁棒”。 |
| **创新点** | **结构化内部振荡** 能在输入缺失时自行维持时序信息 | **原型读出** 将高维随机动力学转化为可解释的类原型，兼容在线学习 |  

*共同点*：都通过 **内部动力学**（振荡或共激活原型）来抵御外部噪声/缺失，实现 **robustness**。  
*差异*：PDNA 仍依赖全局梯度优化，侧重 **时间序列**；RECAP 完全摆脱梯度，侧重 **图像感知** 与 **本地塑性**。  

### （2）流式学习范式：StNN 与传统 epoch‑based 方法的根本区别  

| 维度 | 传统 epoch‑based 网络 | Stream Neural Networks (StNN) |
|------|----------------------|-------------------------------|
| **数据假设** | 多轮可回放、批量取样 | 单次不可回放、连续流 |
| **学习循环** | 前向 →
