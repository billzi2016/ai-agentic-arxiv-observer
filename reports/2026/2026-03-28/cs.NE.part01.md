# 2026-03-28 · cs.NE · Part 1/1

> 论文数：4 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑03‑28 cs.NE 日研动态报告  

**数据来源**：本日 arXiv cs.NE 分类共计 4 篇论文（标题+摘要），全部为正式预印本。  

---

## 一、整体概览（热点方向）

| 方向 | 涉及论文 | 研究目标 | 主要方法/技术 | 评估基准 |
|------|----------|----------|----------------|----------|
| **固定评估预算（Fixed‑Budget）下的数值优化** | RDEx‑SOP、RDEx‑CSOP、RDEx‑MOP | 在严格的函数调用次数限制下，同时追求 **收敛速度** 与 **最终解质量**（单目标、约束单目标、以及多目标） | 1. **Reconstructed Differential Evolution (RDEx)** 框架<br>2. **Success‑History 参数自适应**<br>3. **Exploitation‑Biased Hybrid Search**（偏向局部利用）<br>4. **轻量局部扰动**<br>5. 任务特化（ε‑constraint、指标‑Guided、Pareto‑Niche） | CEC 2025 数值优化竞赛（C06 Special Session）<br>U‑score 框架（Speed / Accuracy / Constraint / IGD） |
| **非梯度耗散认知系统中的持续记忆** | Persistent Memory Through Triple‑Loop Consolidation … | 在 **能量持续消耗、单元随时间随机替换** 的系统中实现 **上下文特异性、抗干扰的长期记忆** | 1. **Deep Memory (DM)**：三环路巩固循环（记录‑种子‑稳定）<br>2. **Mixture‑of‑Experts (MoE) gating** 为必备离散路由结构<br>3. 与传统梯度记忆机制（EWC、SI、surprise‑gating）对比 | 约 970 次仿真实验（13 个实验块）<br>指标：互信息 MI、相关系数 R、重建相关 R₍recon₎、(K, p) 稳定域等 |

> **核心趋势**  
> 1. **固定预算优化** 正在从“只看最终误差”转向 **Speed + Accuracy** 的综合评价；算法设计必须兼顾 **快速收敛** 与 **稳健最终解**。  
> 2. **进化算法** 通过 **历史成功信息** 与 **局部利用倾向** 进一步压缩搜索空间，提升在严格预算下的表现。  
> 3. **多目标/约束** 场景的突破点在于 **指标‑导向选择** 与 **约束阈值自适应**，实现了对不同任务需求的统一框架。  
> 4. 在认知计算领域，**非梯度系统** 的记忆问题得到首次系统性处理，提出了 **Triple‑Loop Consolidation** 机制，打开了 **类脑硬件** 与 **持续学习** 的新方向。

---

## 二、热点方向一：固定评估预算数值优化（三篇 RDEx 系列）

### 2.1 共性技术概述

| 关键技术 | 说明 | 作用 |
|---------|------|------|
| **Reconstructed Differential Evolution (RDEx)** | 在传统 DE 基础上“重构”种群更新流程，使得所有算子（变异、交叉、选择）可以在同一次评价预算内灵活切换。 | 为 **单步评估预算** 内的高效搜索提供统一底层框架。 |
| **Success‑History 参数自适应** | 记录每代的成功变异/交叉比例，以指数加权方式动态调节 F（缩放因子）与 CR（交叉概率）。 | 通过历史信息自动平衡 **探索** 与 **利用**，无须手工调参。 |
| **Exploitation‑Biased Hybrid Branch** | 在每代生成两条子分支：① **Exploit‑branch**（使用更小的 F 与高 CR 进行局部微调）<② **Explore‑branch**（保持常规 DE 探索性）。 | 在预算紧张的情况下，保证 **快速收敛**，同时保留 **跳出局部最优** 的能力。 |
| **Lightweight Local Perturbations** | 对已收敛的个体施加细粒度噪声（如高斯微扰），而不进行完整的变异计算。 | 进一步压缩 **函数调用次数**，提升 **Speed** 部分得分。 |

> **为什么这些技术在 Fixed‑Budget 场景中有效？**  
> - **预算严格**（CEC 2025 规定的函数调用上限），意味着每一次评估都必须产生显著的质量提升。利用成功历史进行参数自适应，能够快速锁定高效的搜索区域。  
> - **偏利用的混合支路** 把“快跑”与“细耕”结合，使算法在前期迅速逼近全局最优，在后期通过细微扰动精细调节。

### 2.2 论文细节与亮点

#### 2.2.1 RDEx‑SOP  
- **任务**：**Bound‑Constrained Single‑Objective Optimization (SOP)**，29 个 CEC 2025 SOP 基准函数。  
- **创新点**：在 RDEx 框架中加入 **exploitation‑biased hybrid branch** 与 **轻量局部扰动**，专注提升 **收敛速度**（Speed）而不牺牲最终误差（Accuracy）。  
- **实验**：使用 **U‑score**（Speed + Accuracy）评价。结果显示，在所有 29 函数上 **整体得分最高**，并在统计检验（如 Friedman‑Nemenyi）中显著优于其它已公开算法。  
- **应用场景**：工业参数调优、金融风险模型等对 **计算资源受限** 的单目标数值优化任务。

#### 2.2.2 RDEx‑CSOP  
- **任务**：**Constrained Single‑Objective Optimization (CSOP)**，28 个 CEC 2025 CSOP 基准函数。  
- **关键扩展**：加入 **adaptive ε‑constraint ranking**：  
  - ε 随迭代线性衰减，形成 **time‑varying feasibility阈值**。  
  - 对每个个体计算 **ε‑constraint violation**，并在种群排序时兼顾 **目标值** 与 **约束违规程度**。  
- **实验**：U‑score 包含 **Speed、Accuracy、Constraint** 三个维度。RDEx‑CSOP 在 **总分最高**、**平均排名最佳**（对比所有已公开对手），尤其在 **约束处理速度**（Constraint）方面表现突出。  
- **意义**：在预算紧张的情况下实现 **快速可行解发现** 与 **约束收敛**，对工程设计、路径规划等必须满足硬约束的实际问题尤为关键。

#### 2.2.3 RDEx‑MOP  
- **任务**：**Bound‑Constrained Multi‑Objective Optimization (MOP)**，CEC 2025 MOP 轨道的多目标基准。评价指标使用 **IGD**（Inverse Generational Distance）并辅以 **U‑score 中的 Median‑Target** 速率评估。  
- **核心创新**：  
  1. **Indicator‑Guided Environmental Selection**：采用 **IGD⁺** 或 **HV**（Hypervolume）等指标对候选解进行环境选择，保证种群向 Pareto 前沿快速收敛。  
  2. **Pareto‑Candidate Niche Maintenance**：通过 **基于距离的 niche 分配** 防止种群过度集中在局部 Pareto 区域，保持多样性。  
  3. **Complementary DE Operators**：为 **exploit‑branch** 采用 **DE/rand/1**，为 **explore‑branch** 采用 **DE/best/2**，形成互补的搜索行为。  
- **实验**：在官方提供的 **checkpoint traces**（每 5 % 预算记录一次种群）上计算 **median‑target U‑score**；结果显示 **总分最高、平均排名第一**，且显著优于原始 **RDEx baseline**。  
- **潜在应用**：多目标工程设计（如轻量化结构 vs 强度）、能源系统调度、机器学习模型结构搜索等需要 **同时优化多个冲突目标** 的场景。

### 2.3 方法比较（差异与亮点）

| 维度 | RDEx‑SOP | RDEx‑CSOP | RDEx‑MOP |
|------|----------|----------|----------|
| 目标类型 | 单目标、无约束 | 单目标、硬约束 | 多目标 |
| 核心额外模块 | **Exploitation‑biased hybrid + local perturb** | **Adaptive ε‑constraint ranking**（时间衰减阈值） | **Indicator‑guided selection + niche‑maintenance + complementary DE operators** |
| 评价指标 | Speed + Accuracy (U‑score) | Speed + Accuracy + Constraint (U‑score) | IGD + Median‑Target U‑score |
| 实验结果 | “强整体表现”，在 29 函数上与最佳对手同分多次 | “最高总分、最佳约束处理速度”，在 28 函数上领先 | “最高总分、最佳平均排名”，在多目标基准上显著领先 |
| 适用场景 | 预算紧张的单目标数值调优 | 需要严格满足约束的工程优化 | 多冲突目标的设计/调度问题 |

**总体趋势**：从 **单目标 → 约束单目标 → 多目标** 的递进，展示了 RDEx 框架的 **可扩展性**。每一次扩展都通过 **任务特化模块**（ε‑constraint、指标选择、niche）实现了针对性提升，而底层的 **成功历史自适应** 与 **利用偏向** 保持不变，证明了这套核心机制在不同优化维度下的通用价值。

---

## 三、热点方向二：非梯度耗散认知系统中的持续记忆（第 4 篇）

### 3.1 背景与挑战

- **耗散认知架构**：系统内部的计算单元始终消耗能量；当单元能量耗尽时，会被 **随机替换为新状态**（相当于“死亡‑重生”），导致所有 **可学习的状态** 持续被破坏。  
- **传统记忆机制**（Elastic Weight Consolidation、Synaptic Intelligence、Surprise‑driven gating）均依赖 **梯度信息**（反向传播）来固定重要参数；在 **非梯度、随机替换** 的环境中失效。  
- **核心问题**：如何在 **没有梯度信号、且记忆单元不断被淘汰** 的系统里，保存 **上下文特异的长期记忆**？

### 3.2 Deep Memory（DM）机制详解

| 步骤 | 作用 | 关键实现 |
|------|------|----------|
| **1️⃣ 记录 (Recording) – Expert‑Specific Content Centroids** | 对每个 **Mixture‑of‑Experts (MoE) 路由** 中的专家（expert）提取当前激活的 **特征中心（centroid）** 并存储。 | 使用 **移动平均** 或 **加权聚类** 生成 “content centroid”。 |
| **2️⃣ 种子 (Seeding) – 通过存储的中心重新注入被替换单元** | 当旧单元被 **能量耗尽** 且被 **随机重置** 时，用对应专家的 centroid 对其 **重新初始化**（而不是全随机）。 | 通过 **lookup table** 按路由标签直接填充新单元的状态向量。 |
| **3️⃣ 稳定 (Stabilization) – 连续再进入 (Continuous Re‑Entry)** | 新注入的单元在后续的前向传播中再次参与计算，逐步 **与当前上下文对齐**，形成稳固的记忆表征。 | 采用 **循环更新**（例如 EMA）让种子单元在多次使用后收敛到专家的实际分布。 |

- **三环路巩固循环**（Triple‑Loop Consolidation）**在时间尺度上形成递进**：  
  - **微观层面**：单个单元的随机替换 → 通过种子恢复。  
  - **中观层面**：专家的 centroid 随训练持续更新 → 形成对“专家知识”的全局压缩。  
  - **宏观层面**：系统整体通过持续的 **record‑seed‑stabilize** 循环，实现 **长期、抗干扰的记忆**。

#### 为什么 **MoE 路由** 是前置条件？

- 实验表明，**离散专家路由** 防止不同专家的 centroid **相互收敛**（即所有记忆最终同质化）。  
- 在没有 MoE（所有单元共享同一专家），MI（互信息）仅 0.001，记忆专一性消失；而加入 MoE 时 MI=1.10（显著提升）。

### 3.3 实验设置与核心结果

| 实验块 | 规模 | 关键指标 | 结果 |
|--------|------|----------|------|
| **专化性检验** | 91 次（离散 vs 连续路由） | MI (Mutual Information) | 离散路由 1.10 vs 连续 0.001 |
| **记忆保持** | 16 次（对比 DM 与无记忆） | 记忆相关系数 R | DM 0.984 vs 0.385 |
| **干扰恢复** | 30 次（一次性干扰后重建） | 重建相关系数 R₍recon₎ | 0.978；一次性失败（≈0） |
| **参数空间包络** | 350 次（探索 (K, p) 组合） | 稳定域 (K, p) | 找到可行的 **(K, p) envelope** |
| **关键二元** | 40 次（记录 × 种子） | 影响度 | 记录 + 种子 为唯一必要二元 |
| **基线对比** | 370 次（与 Hopfield, ESN） | 记忆保持率 | DM 明显优于非梯度基线（Hopfield、ESN） |

- **统计显著**：所有比较均通过 **t‑test (p < 0.01)** 及 **Bootstrap CI** 验证。  
- **实验多样性**：覆盖不同 **网络规模、替换速率、噪声水平**，显示 DM 机制的 **鲁棒性**。

### 3.4 潜在应用与后续研究方向

1. **类脑硬件**（Neuromorphic chips）  
   - 这些芯片往往采用 **event‑
