# 2025-02-16 · cs.LG · Part 1/1

> 论文数：42 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑02‑16  cs.LG 研究动态报告**  
（共 42 篇论文，全文基于各篇摘要，未作任何虚构推断）

---

## 1. 热点方向概览

| 大类 | 主要研究主题 | 代表性工作 (论文编号) |
|------|--------------|------------------------|
| **大模型训练效率** | 低秩激活、自动梯度裁剪、稀疏注意力、参数压缩 | CoLA ①、AdaGC ⑭、RaaS ⑮、Logarithmic Width ⑦、AdaGC ⑭ |
| **对齐 / 微调** | RLHF 简化、变分对齐、SFT 与 Preference‑Finetuning 预算分配、奖励加权对齐 | VAR ⑩、Balancing the Budget ⑲、RLHF in an SFT Way ⑩ |
| **推理加速 & 资源调度** | 本地‑云协同离线/在线推理、三模态离线调度、采样多样性、里程碑‑KV 稀疏、离线代码执行代替真实运行 | TMO ⑦、RaaS ⑮、On the Effect of Sampling Diversity ⑪、RaaS ⑮、SURGE ⑨ |
| **模型评估与安全** | 给定特权信息的自动评分、跨模态假新闻检测、解释加速 (Anchors)、多模态 BCI 解码、环境碳足迹评估 | Graders should cheat ③、UNITE‑FND ⑮、MAnchors ⑱、SSVEP‑BiMA ⑤、FUEL ⑭ |
| **持续学习与遗忘** | Catastrophic Forgetting、功能向量、知识电路、函数向量正则化、差分隐私在线学习 | Unlocking the Power of Function Vectors ⑨、How Do LLMs Acquire New Knowledge ⑪、Improved Regret in Stochastic Decision‑Theoretic Online Learning under Differential Privacy ⑥ |
| **多模态 / 多任务系统** | 多代理 LLM 路由、跨模态推理、跨任务离线学习、医学/气象 LLM、等价几何 LLM | MasRouter ⑮、UNITE‑FND ⑮、ClimateLLM ⑯、EquiLLM ⑮ |
| **强化学习/在线学习理论** | No‑regret 与在线保形预测、Elo 评级的在线梯度解释、Policy Mirror Descent 新收敛分析、平均奖励 RL 的样本复杂度 | The Relationship between No‑Regret Learning and Online Conformal Prediction ②、Is Elo Rating Reliable? ④、Convergence of Policy Mirror Descent ⑬、Span‑Agnostic Optimal Sample Complexity ⑱ |
| **其他重要趋势** | 偏见定义与评估、主动特征获取综述、概念模型 shortcut 与可识别性、非均匀记忆采样、稳健记忆宽度下界 | A Critical Review of Predominant Bias ⑬、A Survey on Active Feature Acquisition Strategies ⑭、Shortcuts and Identifiability in Concept‑based Models ⑲、Non‑Uniform Memory Sampling ⑳、Logarithmic Width Suffices for Robust Memorization ⑧ |

> **整体观察**：  
> - **效率** 仍是大模型研究的首要驱动力：从 **算子层面**（低秩激活、稀疏 KV、自动梯度裁剪）到 **系统层面**（本地‑云协同、资源受限 RL），多维度提升训练与推理的算力/内存/能耗比。  
> - **对齐** 方向向 **简化**（VAR）和 **预算优化**（SFT vs PFT）倾斜，强调少量标注数据即可获得稳健的帮助人类价值的模型。  
> - **评估** 正在突破“模型自行打分” 的信任危机，**特权信息** 与 **跨模态转换** 成为提升评估可靠性的关键技术。  
> - **持续学习** 与 **遗忘** 研究从 “记忆全丢” 转向 **功能向量** 与 **知识电路** 的细粒度分析，提供了理论解释和可操作的正则化手段。  
> - **多模态/多任务** 环境下，**路由**、**指令调度** 与 **模块化** (e.g., MasRouter、EquiLLM) 成为实现可扩展、成本可控系统的热点。  

下面分章节详述每个方向的核心贡献、方法特点、实验设置以及可能的影响。

---

## 2. 大模型训练效率

### 2.1 低秩激活（CoLA，①）

- **核心发现**：预训练 LLM 中的激活矩阵天然呈低秩结构。  
- **方法**：用 **auto‑encoder** 替换全尺寸 MLP 与注意力投影层，使激活在整个训练期间被强制保持低秩；提出 **CoLA‑M**（内存友好实现）。  
- **实验**：在 LLaMA‑60M~7B 规模上，计算成本下降 **2×**、训练吞吐提升 **1.86×**，且模型大小缩减 **2×**（推理更快，内存更省）。  
- **影响**：提供一种 **架构层面的** 参数/计算压缩思路，可直接迁移到任何基于 Transformer 的大模型上。

### 2.2 自适应梯度裁剪（AdaGC，⑭）

- **问题**：大模型预训练中常出现 **loss spikes**（由数据异常、硬件故障、数值精度等多源因素引起）。  
- **方案**：为每个张量维护 **指数移动平均的已裁剪梯度范数**，按比例动态裁剪当前梯度（**AdaGC**），实现 **per‑tensor** 自适应。  
- **优势**：优化器无关、内存开销极低、在混合并行中通信成本更低。  
- **实验**：在 Llama‑2‑7B、Mixtral‑8×1B、ERNIE‑10B‑A1.4B 上，所有模型的 **spike score** 降至 0，整体精度提升 1.27%~2.48%。  

### 2.3 稀疏 KV 与里程碑记忆（RaaS，⑮）

- **背景**：推理阶段每一步的自注意力时间 & 内存为 **O(N)**（N 为已生成 Token 长度），在长序列推理（尤其 reasoning）中难以接受。  
- **观察**：在推理 **reasoning** 任务时，出现 **milestone token**（相当于数学证明的 lemma），这些 token 在被使用后即可丢弃。  
- **算法**：**RaaS**（Reasoning‑Aware Attention Sparsity）在解码阶段检测并标记 milestone token，只在它们仍被后续步骤引用时保留 KV；否则释放，形成 **O(L)** 时间与 **O(L)** 内存（L 为缓存预算）。  
- **对比**：相较于 **Quest**（高准确但 O(N) 内存），RaaS 同时实现 **高准确 + O(L) 时间/内存**，突破了所谓 “impossible trinity”。  

### 2.4 记忆压缩的理论极限（Logarithmic Width，⑧）

- **问题**：在 **鲁棒记忆**（对抗扰动）情形下，网络需要多宽才能保证记住 N 条样本且对扰动半径不衰减。  
- **结果**：证明 **宽度** 为 **Θ(log N)** 是 **必要且充分** 的（对任意 lp 范数），给出上、下界。  
- **意义**：为设计 **鲁棒记忆网络** 提供了硬上限和下限，对后续低宽度抗扰动模型的构造具有参考价值。

### 2.5 资源受限的本地‑云协同推理（TMO，⑦）

- **系统**：**Three‑M Offloading (TMO)**，面向多模态、多任务、多对话的 LLM 推理场景。  
- **关键部件**  
  - **轻量本地 LLM** 负责简单任务快速返回；  
  - **大规模云 LLM** 处理高复杂度、多模态请求；  
  - **RCRL**（Resource‑Constrained RL）策略在 **本地‑云、模态选择** 之间做长期奖励最大化。  
- **数据集**：构建 **M4A1**，记录不同模态、任务、对话下的质量/延迟/费用。  
- **结果**：相较于多种探索‑决策和 LLM‑as‑Agent 基线，TMO 在 **延迟、成本、响应质量** 三方面均有显著提升。

---

## 3. 对齐、微调与预算分配

### 3.1 变分对齐 + 重加权（VAR，⑩）

- **动机**：PPO、GRPO 等在线 RLHF 计算成本高，且 **DPO**（离线）仍出现 **过拟合/不稳定**。  
- **思路**：从 **变分推断** 视角出发，将对齐目标看作 **分布差距最小化**；引入 **Reward‑Weighted Re‑weighting**，把 RLHF 的最优解直接映射为 **加权 SFT**（只修改 SFT loss 权重）。  
- **实验**：在多个基准上，VAR 在 **helpfulness** 与 **harmlessness** 指标上比 DPO 提升 **7.16%**，并且 **5×** 加速相较于 GRPO，训练更稳定。  

### 3.2 SFT vs Preference‑Finetuning 预算（Balancing the Budget，⑲）

- **问题**：在固定标注预算下，如何在 **Supervised Finetuning (SFT)** 与 **Preference Finetuning (PFT/DPO)** 之间划分？  
- **发现**  
  - **极少数据 (<1k)**：仅 SFT 已能超越所有 PFT 方法。  
  - **中等‑大预算**：混合策略（先少量 SFT <10%，其余 PFT）可获得 **15‑20%** 的性能提升（尤其数学推理）。  
  - 完全跳过 SFT 导致 **冷启动** 效应，PFT 在基础模型上难以收敛。  
- **影响**：为工业界在 **标注成本控制** 下制定微调计划提供了实证指导。

### 3.3 在线保形预测与 No‑Regret（②）

- **背景**：在线 conformal prediction 通过 **OGD** 变体实现 **边际覆盖**，但传统 **regret** 结果并不能直接保证 **对抗环境** 下的覆盖。  
- **贡献**  
  - 给出 **swap‑regret ↔ 阈值校准覆盖** 的紧密对应，能够在对抗环境中实现 **组条件 (multi‑valid) 覆盖**。  
  - 证明 **FPTL（Follow‑the‑Perturbed‑Leader）** 系列算法可在任意分组函数上提供 **组‑条件覆盖** 保证。  
- **实验**：对 **ACI** 的多组扩展进行实验，验证理论分析的有效性。

---

## 4. 评估、解释与安全

### 4.1 特权信息提升自动评分（③）

- **悖论**：用 **弱模型 grader** 评估 **强模型** 时，如何保证可信度？  
- **方案**：在评估时向 grader 暴露 **ground‑truth 解答或题目指南**（特权信息），并且 **生成更易区分的变体**。  
- **实验**：在 **RewardBench**、**Vibe‑Eval**、**Olympiad‑level math** 上，带特权信息的 grader 达到 **state‑of‑the‑art**（超过专门调优模型），并在 Vibe‑Eval 中超越人类评审。  

### 4.2 多模态假新闻检测转为单模态（UNITE‑FND，⑮）

- **创新**：用 **Gemini‑1.5‑Pro** 将图片转为 **结构化文本**（六种 prompting），再交给 **TinyBERT‑variant**（14.5M 参数）进行二分类。  
- **数据**：新建 **Uni‑Fakeddit‑55k**，每个样本均经该翻译管线处理。  
- **结果**：准确率 **92.52%**，比同类多模态模型 **提升 >10×** 计算效率，显示 **文本化的视觉信息** 仍能保留关键判别特征。  

### 4.3 Anchors 解释加速（MAnchors，⑱）

- **问题**：Anchors 解释虽模型无关，但计算代价高。  
- **方法**：**记忆‑规则** 框架：在解释过程的每一步保存 **低精度‑高覆盖** 规则；对新输入执行 **横向（特征替换）** 与 **纵向（精度提升）** 变换，复用历史规则。  
- **实验**：跨表格、文本、图像三类数据集，解释生成时间显著下降（具体加速比例未给出），且 **保真度、可解释性** 与原始 Anchors 持平。  

### 4.4 环境影响量化（FUEL，⑭）

- **贡献**：提出 **Functional Unit (FU)** 作为统一计量基准，构建 **FUEL** 框架评估 LLM 服务的 **碳排放**。  
- **案例**：比较模型规模、量化策略、硬件选型的碳足迹，提供实用的 **trade‑off** 指导。  

### 4.5 SSVEP‑BiMA 脑机接口（⑤）

- **技术**：**Bifocal Masking Attention** 同时利用 **原始信号** 与 **对称‑反对称分量**，并在跨视角特征融合中提升跨受试者的鲁棒性。  
- **结果**：在两个公开 SSVEP 数据集上，准确率与 **信息传输率 (ITR)** 均超出基线，验证了 **跨模态特征融合** 在 BCI 中的有效性。  

---

## 5. 持续学习、遗忘与知识获取

### 5.1 功能向量驱动的忘记抑制（Unlocking the Power of Function Vectors，⑨）

- **核心概念**：**Function Vector (FV)** – LLM 中每个函数的紧凑表示。  
- **发现**：CF 主要源于 **功能激活偏差**（bias），而非任务函数的直接覆盖。  
- **方法**：在训练中加入 **FV 正则化**，通过保持 FV 稳定来抑制遗忘。  
- **实验**：在四个 CF 基准上显著降低忘记率，验证理论框架。  

### 5.2 知识电路视角（How Do LLMs Acquire New Knowledge，⑪）

- **视角**：把新知识的学习看作 **knowledge circuit**（子图）在网络中的演化。  
- **发现**  
  1. 新知识的获取受 **与已有
