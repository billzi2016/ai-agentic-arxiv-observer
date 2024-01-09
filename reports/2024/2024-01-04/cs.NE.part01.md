# 2024-01-04 · cs.NE · Part 1/1

> 论文数：5 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑01‑04 计算机科学 · 神经与学习（cs.NE）每日研究动态报告  

---

## 一、当日热点方向概览  

| 热点方向 | 涉及论文 | 主要技术驱动 | 关键应用/任务 |
|----------|----------|--------------|--------------|
| **神经形态计算与能效提升** | ① *Spikformer V2* | 将 **self‑attention** 引入 **Spiking Neural Network (SNN)**，采用 **Spiking Self‑Attention (SSA)** 与 **Spiking Convolutional Stem (SCS)**，并首次在 SNN 上使用 **Self‑Supervised Learning (SSL)** 进行大规模预训练。 | 高精度 **ImageNet** 图像分类（单步 1 time‑step 甚至可达 81 %） |
| **大语言模型驱动的自动化算法设计** | ② *Evolution of Heuristics (EoH)* | 将 **Large Language Models (LLM)** 与 **Evolutionary Computation (EC)** 结合，使用自然语言表达的 **thoughts** → LLM 生成可执行代码，双层进化（思想+代码）实现 **Automatic Heuristic Design (AHD)**。 | 组合优化基准（在线 Bin Packing、Vehicle Routing 等）中自动生成高效启发式算法 |
| **结构化神经网络组合（集成+专家化）** | ③ *kWTA‑Ensemble Neural Network (kWTA‑ENN)* | 使用 **k‑Winners‑Take‑All (kWTA)** 作为子网络输出的组合机制，实现“赢者保留、输者抑制”，使子网络既共享知识又保持专长；并在训练阶段 **并行协同** 而非独立。 | 多种视觉/表格基准（MNIST、Fashion‑MNIST、KMNIST、WDBC）分类任务 |
| **人机交互式多目标强化学习** | ④ *Human‑in‑the‑Loop Preference‑Based MORL* | **Human‑in‑the‑Loop** 框架主动学习决策者（DM）的偏好，无需先验偏好模型；基于偏好信息迭代引导 **policy optimization**，实现针对性、少量高价值策略的生成。 | 机器人控制与智能电网管理场景的 **Multi‑Objective Reinforcement Learning (MORL)** |
| **生物启发的元启发式特征选择** | ⑤ *MBO‑NB* | 将 **Migrating Birds Optimization (MBO)** 与 **Naive Bayes (NB)** 融合，用 **Information Gain** 预处理将特征维度从 ~62k 降至 ~2k，再用 MBO 进行全局搜索挑选子集。 | 文本分类（四组实验）特征降维与精度提升 |

> **总体趋势**：当日投稿显示出“**生物/能效灵感 ↔ 现代深度学习技术**”的强烈交叉——从神经形态硬件友好的 SNN 到利用 LLM 自动生成启发式代码；同时，**人机协同**与**高效特征压缩**在实际任务中的落地力度显著提升。

---

## 二、代表性工作深度解读  

### 1. Spikformer V2（论文①）  

- **核心贡献**  
  1. **Spiking Self‑Attention (SSA)**：在 SNN 中实现 Query、Key、Value 的 **spike‑based** 表示，摆脱 Softmax 与乘法运算，实现稀疏、乘法‑free 计算。  
  2. **Spiking Convolutional Stem (SCS)**：在 Transformer 前端加入若干卷积层，以提升局部特征提取能力。  
  3. **首个针对 SNN 的 Self‑Supervised Learning**：采用 **Mask‑and‑Reconstruction**（类比 Vision Transformer 的 MAE）进行大规模预训练，再在 ImageNet 上微调。  
- **实验与结果**  
  - 8‑层 Spikformer V2（4 time‑steps）= **80.38 %** Top‑1 准确率。  
  - 16‑层、参数量 172 M、仅 **1 time‑step**，经 SSL 训练后达 **81.10 %**。  
  - 超越所有已公开的 **surrogate‑training** 与 **ANN2SNN** 转换方法，首次在 SNN 上突破 **80 %** 大关。  
- **科普说明**  
  - 传统神经网络需要在每一次前向传播中进行大量乘法运算，耗能高。SNN 只在 **“脉冲”** 出现时进行计算，天然省电。该工作把 Transformer 中的“关注机制”搬进了 SNN，并用 **不需要 Softmax 的稀疏计算** 进一步降低能耗，且通过自监督让网络在“看不见标签”的情况下学到有用的视觉特征。  

### 2. Evolution of Heuristics (EoH)（论文②）  

- **核心贡献**  
  1. **思想‑代码双层进化**：把启发式的 “想法” 用自然语言描述（**thoughts**），LLM 把它们翻译成可执行代码；随后在进化框架中对 **thoughts** 与 **代码** 同时进行变异、交叉、选择。  
  2. **低查询成本**：实验显示，仅用极少次数向 LLM 发起查询，就能得到显著优于人手工启发式的算法。  
- **实验与结果**  
  - 在 **三类组合优化基准**（包括在线 Bin Packing）上，EoH 超过了常用手工启发式与近期的 AHD 方法 **FunSearch**。  
  - 对在线 Bin Packing，EoH 在低查询预算下仍取得显著的性能提升。  
- **科普说明**  
  - 设想我们让机器“思考”如何解决背包、路径等难题，然后让大模型把这些想法写成代码；再让进化算法把好想法保留下来，坏想法淘汰。这样既利用了 **LLM 的语言理解与代码生成能力**，又保留了 **进化算法的全局搜索优势**，实现了“机器自行发明启发式”。  

### 3. kWTA‑Ensemble Neural Network (kWTA‑ENN)（论文③）  

- **核心贡献**  
  1. **k‑Winners‑Take‑All (kWTA) 组合层**：在每个子网络的输出上执行 kWTA，使只有 **k** 个最强神经元保留，其余被抑制。  
  2. **协同训练**：所有子网络在同一批次中同步更新，促进它们在 **共享** 与 **专长** 之间取得平衡。  
  3. 对比 **Cooperative Ensemble** 与 **Mixture‑of‑Experts**，展示了更高的测试准确率。  
- **实验与结果**（使用相同的 100‑神经元单隐藏层子网络）  
  - MNIST 98.34 %  
  - Fashion‑MNIST 88.06 %  
  - KMNIST 91.56 %  
  - WDBC 95.97 %  
- **科普说明**  
  - 传统的模型集成要么把所有子模型的输出平均，要么让一个 **门控网络** 决定使用哪一个专家。kWTA‑ENN 采用 “只保留最活跃的 k 个神经元” 的原则，让不同子模型在同一次前向传播中形成 **竞争与合作**，既能避免信息冗余，又能让每个子模型专注于自己擅长的特征。  

### 4. Human‑in‑the‑Loop Preference‑Based MORL（论文④）  

- **核心贡献**  
  1. **主动学习决策者偏好**：系统在每轮交互中推断 DM（决策者）对多目标的隐式偏好，无需预先给出权重或偏好函数。  
  2. **基于偏好的渐进式策略优化**：将学到的偏好信息反馈到 MORL 的优化目标，逐步收敛到 DM 感兴趣的 Pareto 前沿子集。  
- **实验与结果**  
  - 在 **机器人控制** 与 **智能电网管理** 两个 MORL 环境中，分别对比 **3 类传统 MORL**（不考虑偏好）和 **4 类最新的偏好‑based MORL**，本方法在 **收敛速度、最终收益、所需政策数量** 等指标上均表现最优。  
- **科普说明**  
  - 多目标强化学习会产生一大堆“折中”策略，供决策者挑选。该工作让系统 **边学习边询问**，主动捕捉使用者对“速度 vs. 能耗”“成本 vs. 稳定性”等的倾向，然后只去搜索符合这些倾向的少量政策，显著降低了决策者的工作负担。  

### 5. MBO‑NB：基于迁徙鸟优化的文本特征选择（论文⑤）  

- **核心贡献**  
  1. **两阶段特征压缩**：先用 **Information Gain** 将特征数从 ~62 k 降至 ~2 k；再用 **Migrating Birds Optimization (MBO)** 在压缩后的空间中搜索最优子集。  
  2. **内部分类器为 Naive Bayes**：在每一次 MBO 评估中使用 **NB** 计算子集的分类效果，形成闭环优化。  
- **实验与结果**  
  - 与 **Particle Swarm Optimization (PSO)** 对照，MBO‑NB 在四组实验中平均提升 **6.9 %** 的分类准确率。  
  - 与其他特征选择技术相比，显著降低了特征维度且提升了最终分类性能。  
- **科普说明**  
  - 文本分类常常面临 **上万维特征**（每个单词/词组算一个特征），计算代价巨大。MBO‑NB 先用信息增益筛掉噪声特征，再模拟鸟群迁徙的协同搜索行为，在剩余特征中挑出最能帮助 **Naive Bayes** 分类的子集，实现了 **高效降维 + 精度提升**。  

---

## 三、同向多篇论文对比与差异  

### 1. **神经网络结构创新**——Spikformer V2 vs. kWTA‑ENN  

| 维度 | Spikformer V2 | kWTA‑ENN |
|------|----------------|----------|
| **技术核心** | **Spiking Self‑Attention**（稀疏查询/键/值） + **Self‑Supervised** 预训练 | **k‑Winners‑Take‑All** 组合层 + **协同训练** |
| **是否采用生物脉冲** | 完全基于 **SNN** 脉冲，强调能效 | 传统 **ANN**（前馈）子网络，无脉冲机制 |
| **目标任务** | 大规模 **ImageNet** 图像分类（单步 1‑time‑step） | 多种小规模视觉/表格数据分类 |
| **实验规模** | 8‑层至 16‑层、参数 172 M，使用完整 ImageNet | 100‑神经元单隐藏层子网络，四个公开基准 |
| **创新点侧重点** | 将 **Transformer** 的注意力搬到 **Neuromorphic** 硬件上，兼顾 **能耗** 与 **精度** | 用稀疏竞争机制提升 **ensemble** 的专长共享，提升 **小模型** 的表现 |
| **局限性（从摘要看）** | 需在 **SNN** 训练框架中实现 SSL，仍依赖 surrogate 训练 | 仅在相对小规模数据集验证，未探索大规模视觉任务 |

**共同点**：两者均通过 **稀疏/竞争** 机制（SSA 的 spike‑based 稀疏、kWTA 的神经元竞争）来提升模型效率。  

**差异**：Spikformer V2 关注 **硬件能耗** 与 **大规模数据**，kWTA‑ENN 更侧重 **模型集成的协同学习** 与 **小模型提升**。  

---

### 2. **元启发式搜索与自动化设计**——EoH vs. MBO‑NB  

| 维度 | Evolution of Heuristics (EoH) | MBO‑NB |
|------|------------------------------|--------|
| **搜索对象** | **启发式算法的思路 & 代码**（高层次） | **文本特征子集**（低层次） |
| **核心元启发式** | **Large Language Model** + **Evolutionary Computation**（思想‑代码共进化） | **Migrating Birds Optimization**（模拟鸟群迁徙） |
| **评估函数** | 组合优化问题的目标函数（如 Bin Packing） | **Naive Bayes** 分类准确率 |
| **查询资源** | LLM **API 调用次数**（强调低查询成本） | 无外部语言模型调用，仅内部优化 |
| **实验场景** | 三类组合优化基准（在线 Bin Packing、等） | 四组文本分类任务 |
| **创新点** | 把 **自然语言** 作为搜索空间，利用 LLM 将“想法”直接转化为可执行代码 | 将 **信息增益** 与 **生物启发的全局搜索** 结合，实现大规模特征降维 |

**共同点**：均采用 **生物启发的全局搜索**（EC、MBO）来解决高维/复杂空间的优化问题。  

**差异**：EoH 关注 **算法层面的自动化生成**，借助 LLM 的语言能力；MBO‑NB 关注 **特征层面的压缩**，侧重 **纯数值搜索** 与 **内部分类器** 的紧耦合。  

---

## 四、新颖方法与技术细节剖析  

1. **Spiking Self‑Attention (SSA)**  
   - 使用 **spike‑based Query/Key/Value**，即在离散时间步内通过脉冲的出现与否来编码注意力权重，省去 Softmax 的除法运算。  
   - 通过 **稀疏激活**（仅少数 spike）实现乘法‑free 计算，兼容 SNN 的 **事件驱动** 特性
