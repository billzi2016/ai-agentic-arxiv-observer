# 2026-02-01 · cs.LG · Part 1/1

> 论文数：94 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2026‑02‑01 cs.LG 研究动态报告  
**文献数量：94 篇**  
**报告目标**：在不捏造信息的前提下，围绕同一天出现的工作，提炼出研究热点、核心技术、代表性成果以及可以预见的潜在趋势。所有专有名词、模型/算法名称、数据集保持原文英文，全文使用中文表述，力求让非专业读者也能把握每篇工作的核心贡献。

---

### 一、整体概览  

| 序号 | 研究主题（热点） | 涉及篇数（≈） | 关键技术关键词 |
|------|----------------|---------------|-----------------|
| 1 | **大语言模型（LLM）效率与弹性部署** | 12 | SALAAD、SFMP、SNIP、Lotus、SimpleGPT、RAP、LRAgent、MarkovScale、Quantum‑Low‑Rank、Mixed‑Precision、KV‑Cache共享、Quantization、ADMM |
| 2 | **LLM 适配、微调与对齐（Fine‑tuning / Alignment）** | 11 | Optimal Budgeted Adaptation、PEAR、ESSAM、Tangent‑Space DPO、WinFLoRA、LASS‑ODE、Dynamic Prior Thompson Sampling、GRPO、GOPO、Self‑Generative Adversarial LLM (SGALM) |
| 3 | **低位宽 / 低精度训练与推理** | 9 | Spectral Flattening、SFMP、SNIP、Mixed‑Precision、Quantization‑aware ADMM、Fractional Bit‑Width、Row‑Column Reordering |
| 4 | **知识提取、可解释性与机器学习审计** | 9 | Probing the Knowledge Boundary、EDIS、SMI、PolySAE、Hidden Heroes & Gradient Bloats、Weight‑Space Expressivity、Mechanistic Interpretability of Brain‑to‑Speech、Statistical Membership Inference、BicKD |
| 5 | **推荐系统与探索‑利用平衡** | 2 | Dynamic Prior Thompson Sampling、Dynamic Prior Thompson Sampling |
| 6 | **联邦学习与隐私异构** | 3 | FLood、WinFLoRA、Gaussian‑Head OFL |
| 7 | **图神经网络安全与攻击** | 2 | Single‑Edge Graph Injection Attack (SEGIA)、Secure KV‑Cache (RAP)（与 KV‑Cache 再利用相关） |
| 8 | **科学机器学习（SciML）与多模态不确定性** | 5 | Mixture Density Networks (MDN)、Random Wavelet Features (RWF)、Multi‑Fidelity PINNs、Multi‑Scale Wavelet Transformers、Learnable Koopman‑Enhanced Transformers |
| 9 | **扩散模型、采样与安全** | 4 | SPIRIT、Gradient‑Aligned Calibration、Step‑Wise Refusal Dynamics、UltraBreak（视觉‑语言 jailbreak） |
|10| **因果发现与时序建模** | 3 | TRACE、DCD、MarkovScale（时序 scaling） |
|11| **强化学习（RL）与策略优化** | 5 | PolicyFlow、TQL、GRPO、GOPO、ActiveRL (sample‑efficient offline RL) |
|12| **优化动力学与训练理论** | 6 | Superposition Power‑Law、Rod Flow、SimpleGPT、OLion、Superposition、Phase‑Transition for Feature Learning |
|13| **多任务 / 多模态 + MoE** | 4 | LiME、MoW、LiME、LRAgent（多 LoRA）|
|14| **医学/公共卫生应用** | 1 | Predicting Anemia in Nepal |
|15| **数据删除、机器学习 “被忘记” 审计** | 1 | SMI |
| … | … | … | … |

> **注**：上述热点是对 94 篇论文的主题属性进行的高层次归类，部分工作跨多类，已在对应行中计数。

---

### 二、热点方向详细拆解  

#### 1. 大语言模型的资源弹性与高效推理  

| 论文 | 核心贡献 | 方法亮点 | 实验/应用 |
|------|----------|----------|-----------|
| **SALAAD**（1） | 在训练阶段同步学习 **稀疏** 与 **低秩** 结构，提供“弹性容量”控制；一次训练得到多种容量模型，可随需求在部署时直接裁剪。 | 采用 **ADMM**（交替方向乘子法）实现结构化权重学习；引入**自适应控制器**平衡训练损失与结构约束。 | 在多尺度 LLM（7B‑65B）上验证，显著降低显存且性能几乎不降；一次训练输出全容量谱。 |
| **SFMP**（16） | **搜索‑免费** 混合精度量化；提出**分数位宽**、**块级混合精度**、**行‑列重排**与统一 GEMM 内核，兼顾硬件友好与量化精度。 | 将位宽视作 **连续变量**（分数位宽），使离散搜索转化为可微优化；块级布局减少内存碎片。 | 与最先进 layer‑wise 混合精度方案对比，在同等显存下 **误差下降 10‑15%**，量化过程仅需一次前向校准。 |
| **SNIP**（67） | **子字节（sub‑byte）** 训练框架；通过 **ILP** 求解层级精度分配，使用 **前向损失散度** 与 **后向梯度散度** 两个度量，动态平衡精度与质量。 | 将 **整数线性规划** 嵌入训练循环，实现 **80% FLOPs** reduction，且在 1B‑70B Llama 系列上保持 **≤0.5%** 性能差距。 | 在 GPT‑like 与 Llama‑style 模型上验证，覆盖 **全参数预训练** 与 **下游微调** 两阶段。 |
| **Lotus**（45） | 改进 **GaLore** 的低秩梯度投影机制，提出 **梯度位移判别准则** 决定何时切换子空间，实现 **训练时间 30%**、显存 **40%** 的双重提升。 | 只修改 **投影过程**，不改变底层优化器；兼容 **Adam、AdamW、SGD**。 | 在 GPT‑NeoX 20B 与 LLaMA‑2 7B 上分别做 **大规模预训练** 与 **微调**，达到同等或更好的验证损失。 |
| **SimpleGPT**（42） | 提出 **SimpleNorm**，统一 **激活尺度** 与 **Hessian 谱范数**，理论上提升可使用的 **学习率上限** 3‑10 倍。 | 通过 **二阶几何**（Hessian）分析，证明 **激活归一化** 能降低 Hessian 谱上界，从而稳住大步长。 | 在 1B‑8B GPT 系列上对比 LLaMA2‑QKNorm，60K 步训练后 **Loss 下降 0.08**，收敛更快且更稳定。 |
| **RAP**（89） | 针对 **RoPE**（旋转位置编码） 特性，提出 **RoPE‑Aligned Pruning**，对 KV‑Cache 中的列对进行结构化裁剪，使其仍满足 2×2 旋转关系，从而 **真正** 吸收低秩近似。 | 仅裁剪 **RoPE‑对齐列**，避免重建全维度 KV；一次压缩即削减 **KV‑Cache、Attention 参数、FLOPs** 20‑30%。 | 在 LLaMA‑3‑8B 与 Mistral‑7B 上测试，**prefill latency** 下降至 83%，**decode latency** 下降至 77%。 |
| **LRAgent**（20） | 在 **多 LoRA** 跨 LLM 代理场景中实现 **KV‑Cache 共享**：将缓存拆分为共享的 “base‑component” 与 LoRA‑专属 “adapter‑component”，并设计 **Flash‑LoRA‑Attention** 直接在低秩空间上计算注意力。 | 共享 *基底* KV，降低内存 30%+；利用 **低秩** 直接进行注意力乘积，计算量几乎不变。 | 在多‑LLM 代理问答基准上，**吞吐量** 与 **首 token 延迟** 接近全共享缓存方案，精度基本不降。 |
| **MarkovScale**（25） | 将 **序列 scaling** 形式化为 **两状态马尔可夫过程**，推导出**闭式最优条件**（何时提升或降低模型规模）并给出 **上界 / 中性 / 下界**；实现 **MarkovScale** 系统自动在 **accuracy‑efficiency** 之间做最优权衡。 | 基于 **马尔可夫链**；提供 **可解释的理论阈值** 而非经验 heuristics。 | 在 3 种 LLM（7B‑30B）与 5 项基准上，整体性能普遍超越最先进的 **并行/序列 scaling** 方法。 |
| **Dynamic Prior Thompson Sampling**（2） | 通过闭式二次方程计算 **先验均值**，直接控制 **新 arm**（新项目）在 **Thompson Sampling** 中的竞争概率 𝜀，解决冷启动时的**过度探索**。 | 先验设计使 **探索强度可调**，且不破坏 **贝叶斯更新**。 | 在 thumbnail personalization 系统上数百万用户实验证明，探索精准可控且整体效率提升。 |
| **Optimal Budgeted Adaptation of LLMs**（3） | 把 **有监督微调** 建模为 **上下文 Stackelberg 博弈**，引入 **标签预算 B** 并给出 **$\tilde O(\sqrt{dB})$** 的 regret 上界；辅以 **Largest‑Latency‑First**（LLF）标签查询门控。 | 将**标签查询预算**直接嵌入学习目标；提出 **LLF** 采样策略实现预算感知的标签查询。 | 在文本分类与问答任务上显著降低所需标注量（约 30%）且保持相近精度。 |

**趋势解读**  

1. **“一次训练，多容量”** 逐渐成为可能。SALAAD 与 SFMP 展示了 **结构化稀疏/低秩** 与 **混合精度** 的统一框架，使得同一套权重可以在不同显存、算力约束下弹性裁剪。  
2. **硬件友好与搜索免费**：从 **SFMP** 的分数位宽到 **SNIP** 的 ILP 精度分配，研究正从 **离线搜索** 向 **可微/在线优化** 迁移。  
3. **KV‑Cache 共享与压缩**：LRAgent 与 RAP 把 **跨代理共享** 与 **RoPE‑兼容裁剪** 引入实际部署，实现长上下文推理的显存瓶颈突破。  
4. **理论驱动的 scaling 与预算感知**：MarkovScale、Dynamic Prior TS 与 Budgeted Adaptation 用 **马尔可夫、博弈论、闭式先验** 提供可解释的 **“何时加/减”** 决策规则，标志着 **LLM 规模控制** 正从经验走向数学严谨。  

---

#### 2. LLM 微调、对齐与偏好优化  

| 论文 | 关键贡献 | 方法核心 | 评估任务 |
|------|----------|----------|----------|
| **PEAR**（21） | 在 **SFT**（监督微调）阶段使用 **重要性采样** 重新加权 loss，使 SFT 更好适配后续 **RL** 优化；提供 **Token / Block / Sequence** 三层加权方案。 | 基于 **策略评估 (Policy Evaluation)** 的离线重加权；只需 **离线** 采样的 action‑probability，计算开销极低。 | 在 **AIME2025**、**Qwen 2.5/3**、**DeepSeek‑distilled** 上，RL 后的性能提升 **最高 +14.6%**（AIME）。 |
| **ESSAM**（11） | 将 **Evolution Strategies (ES)** 与 **Sharpness‑Aware Maximization (SAM)** 结合，实现 **内存友好** 的 LLM 数学推理微调。 | ES 提供 **零阶搜索**，SAM 提高 **广义化**；两者同步更新，显存使用 **降 10‑18×**。 | 在 **GSM8K**、6 项数学数据集上，准确率 **78.27%**，与 **PPO / GRPO** 相当或更佳；显存优势显著。 |
| **Tangent‑Space DPO (TS‑DPO)**（28） | 将 **Direct Preference Optimization (DPO)** 映射到 **切向空间**，学习 **每个偏好维度的方向向量**，可在推理时线性组合实现 **多偏好**（帮助度–冗长度）自定义。 | 采用 **线性化微调**（tangent‑space）+ **多目标 DPO**，使用 **CCA** 验证方向脱耦。 | 在 **HelpSteer** 与 **UltraFeedback** 的帮助度‑冗长度权衡实验中，实现 **更宽的 Pareto 前沿** 与更平滑的行为切换。 |
| **WinFLoRA**（27） | 在 **联邦 LoRA** 场景下，引入 **隐私异构感知的聚合激励**：根据 **DP 噪声水平** 估计的 “贡献质量” 赋予不同 **聚合权重**，鼓励低噪声的本地更新。 | 通过 **LoRA‑adapter** 估计噪声；聚合权重直接体现在全局模型的 **性能奖励**。 | 在多 LLM 与数据集上，实现 **全局准确率提升 52.58%**，客户端效用提升 **2.56×**。 |
| **Self‑Generative Adversarial LLM (SGALM)**（31） | 将对齐任务视作 **单模型生成‑判别对抗游戏**，无需外部 reward model；生成器与判别器共享同一 LLM，形成 **自监督对抗**。 | 采用 **GAN‑like** 目标，内部 **对抗梯度** 引导生成质量提升；提供理论收敛证明。 | 在多语言模型对齐基准上达到 **SOTA**，并证明对抗式自生成数据的质量优于传统 **self‑play**。 |
| **Good SFT Optimizes for SFT, Better SFT Prepares for RL**（21）同上 | **PEAR** 的扩展与细化。 |
| **GRPO 与 GOPO**（64, 93） | **GRPO**（Group Relative Policy Optimization）是 RLHF 中的 **相对奖励** 方法；**GOPO**（Group Ordinal PO）进一步只使用 **排名信息**，去除绝对奖励噪声，提升对不可验证奖励任务的学习效率。 | GOPO 将奖励 **排序** 而非 **数值** 直接作为优化目标
