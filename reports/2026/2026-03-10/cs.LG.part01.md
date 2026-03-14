# 2026-03-10 · cs.LG · Part 1/1

> 论文数：107 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑03‑10 cs.LG 每日研究动态报告**  
（共 107 篇论文，全文按主题划分，力求覆盖每一篇的核心贡献、方法特点、任务场景以及实验验证。）

---

## 一、热点方向概览

| 序号 | 方向 | 代表性论文（题目） | 关键词 |
|------|------|--------------------|--------|
| 1 | **科学机器学习 & 分布式推理** | EPIC: *Two Teachers Better Than One*、*The Radio‑Frequency Transformer*、*Physics‑informed Neural Operator for Phase‑field* | 端侧编码‑中心解码、跨设备物理约束、低通信代价 |
| 2 | **LLM‑驱动的规划、推理与校准** | *SCALAR*、*Learning Adaptive LLM Decoding*、*Test‑Time Control*、*DCPO*、*In‑Context RLVR*、*MIPO* | LLM↔RL 互补、自动解码调度、奖励校准、对话式推理 |
| 3 | **强化学习理论与安全** | *Overcoming Valid Action Suppression*、*Reward‑Zero*、*Strategically Robust MARL*、*SPAARS*、*CLIPO*、*GAST* | 动作掩码、隐式奖励、风险敏感均衡、动作空间抽象 |
| 4 | **时间序列 / 预测与异常检测** | *Dynamic Multi‑period Experts*、*FreqCycle*、*Temporal‑Conditioned Normalizing Flows*、*Transductive OT Generalization*、*GNNs for Time Series Anomaly Detection* | 概念漂移、时频分解、最优传输分析 |
| 5 | **图神经网络 & 结构学习** | *$P^2$GNN*、*GIAT*、*TA‑GGAD*、*Graph‑Based Spectrum Demand Prediction*、*Learning Adaptive LLM Decoding*（注意力层） | 原型增强、地质先验、跨域异常、谱需求 |
| 6 | **模型压缩、适配与高效推理** | *Efficient Draft Adaptation*、*Compiler‑First State Space Duality*、*Mousse*、*Hardware‑Efficient Approximate Convolution*、*ES‑dLLM*、*Variational Mixture‑of‑Experts Routing* | 参数‑数据高效、XLA‑层面优化、稀疏卷积、变分路由 |
| 7 | **因果 / 解释性 & 结构化学习** | *Causally Sufficient and Necessary Feature Expansion*、*BrainHO*、*From Representation to Clusters*、*From Weighting to Modeling*、*Marginals Before Conditionals*、*From Data Statistics to Feature Geometry* | 因果特征扩展、层次注意、对比聚类、加权估计 |
| 8 **安全、可靠性与公平** | *Not All News Is Equal*、*No evaluation without fair representation*、*Proxy‑Guided Measurement Calibration*、*Learning Bayesian and Markov Networks with an Unreliable Oracle*、*Decoupling Reasoning and Confidence* | 金属价格情感、标签/选择偏差、测量校准、可信学习、校准恢复 |
| 9 **新颖优化与理论分析** | *Adam Convergence on Highly Degenerate Polynomials*、*A Gaussian Comparison Theorem for Training Dynamics*、*Upper Generalization Bounds for Neural Oscillators*、*A Nonparametric Estimator for Off‑Policy Evaluation*、*OptEMA*、*On the Width Scaling of Neural Optimizers*、*Large Spikes in SGD* | 收敛分析、宽度标度、方差降低、泛化界 |
| 10 **跨模态与多模态学习** | *Reward‑Zero*（语言embedding → RL）、*Hybrid Quantum‑Classical Volatility Forecast*、*SignalMC‑MED*、*Mousse*（结合 Shampoo）、*KernelSkill*（LLM ↔ GPU kernel） | 多模态奖励、量子‑经典混合、医学信号、显存‑算力协同 |
| 11 **数据去噪、合成与蒸馏** | *Wrong Code, Right Structure*、*Dataset Condensation for Clinical Models*、*CarbonBench*、*Discretization‑driven Diffusion*、*Mashup Learning*、*ReMix*、*Mousse* | 噪声 RTL、压缩数据、零样本碳流、生成漂移、检查点融合 |
| 12 **其他新颖思路** | *Exclusive Self‑Attention*、*Lost in the Middle at Birth*、*Routing without Forgetting*、*ELK*（未列出） | 自注意力改进、位置偏置、在线路由、架构新解释 |

> **总体趋势**  
> 1. **硬件‑物理协同**：从 EPIC、Radio‑Frequency Transformer 到 PF‑PINO，越来越多工作把 **物理模型** 直接编码进分布式/端侧学习，以降低通信、提升真实系统鲁棒性。  
> 2. **LLM↔RL 双向闭环**：SCALAR、Reward‑Zero、DCPO、In‑Context RLVR、MIPO 等致力于 **利用 LLM 生成规划/奖励，同时用 RL/强化学习把 LLM 批判式微调**，形成自我提升闭环。  
> 3. **自适应解码 & 计算预算感知**：Learning Adaptive LLM Decoding、Length‑Aware Attention Priors、ES‑dLLM、Variational Mixture‑of‑Experts Routing 等让模型在 **推理时动态分配采样/路由资源**，在保持精度的同时显著削减时延。  
> 4. **因果/结构化学习重新受到关注**：从 CIL 中的 **因果特征扩展** 到 **图网络的几何先验**（GIAT、TA‑GGAD），以及 **对抗性/安全强化学习**（Strategically Robust MARL），学界正把 **因果推理、可信度** 融入大模型训练。  
> 5. **高效硬件实现**：Compiler‑First State Space Duality、Mousse、Hardware‑Efficient Approximate Convolution、Variational Routing 等展示了 **从理论到芯片层面的完整闭环**，为 AI‑Edge 奠定基础。  

---

## 二、代表性工作深度解读

### 1. EPIC：硬件‑物理共导的分布式 SciML 框架  
- **任务**：全波形反演（Full‑Waveform Inversion, FWI）在现场实时勘探中的大规模部署。  
- **方法**：在终端设备上执行 **轻量级局部编码**（把原始波形压缩为低维潜在特征），中心节点进行 **物理感知解码** 并通过 **跨接收点的 cross‑attention** 捕获波场耦合。  
- **实验**：5 台终端 + 1 中心节点，10 个 OpenFWI 数据集。**通信延迟降低 8.9×，能耗降低 33.8×**，且在 8/10 数据集上 **重建精度提升**。  
- **意义**：首次在端侧‑中心协作中显式融合 **硬件约束 + 物理先验**，为大规模地球物理、天文等现场 AI 场景提供可复制方案。

### 2. SCALAR：LLM‑引导的符号规划 + 深度 RL 融合  
- **任务**：在 **Craftax**（基于 Minecraft 的离散动作游戏）中实现高效的 **技能学习与组合**。  
- **创新**：双向循环：LLM 生成 **带前置条件/后效应的技能** → RL 训练对应低层策略 → **关键轨迹分析**（Pivotal Trajectory Analysis）修正 LLM 规格 → 可选 **Frontier Checkpointing** 提升采样效率。  
- **结果**：钻石收集率 **88.2%（提升 1.9×）**，在 Gnomish Mines 任务中成功率提升至 **9.1%**（之前完全失败）。  
- **价值**：提供了 **LLM 与 RL 的细粒度协同循环**，为通用游戏 AI、机器人任务规划奠定框架。

### 3. Learning Adaptive LLM Decoding（自适应解码）  
- **核心**：把 **解码策略选择** 视为 **上下文带约束的强化学习**（序列层面的 contextual bandit + token 层面的 POMDP），用轻量 **解码适配器** 通过奖励信号（数学、代码任务的正确率）进行 RL 微调。  
- **性能**：在 MATH 基准上 **Pass@1** 提升 **10.2%**（token‑level），序列层面在固定并行采样预算下提升 **2‑3%**。  
- **启示**：不需要微调整个 LLM，即可在 **不同计算预算** 下实现 **最优抽样策略**，对部署在边缘或多租户平台的 LLM 极具价值。

### 4. Test‑Time Control (TTC) —— 将最优控制嵌入 LLM 推理  
- **思路**：在推理时在 **隐空间** 上执行 **有限时域 LQR 规划**，得到 **价值函数层**，把该层当作 **内嵌目标**，通过 **硬件友好 CUDA‑融合核** 实现并行。  
- **收益**：在 MATH‑500 上 **准确率提升 +27.8%**，在 AMC、AIME 上 **Pass@8 提升 2‑3 倍**。  
- **贡献**：把 **规划（控制理论）** 直接写入语言模型结构，突破了仅靠 **后训练（test‑time training）** 的传统方法。

### 5. Reward‑Zero：语言嵌入驱动的隐式奖励  
- **模型**：将任务描述的 **语言嵌入** 与 **行为轨迹嵌入** 进行相似度比较，得到 **连续、语义对齐的进度信号**。  
- **实验**：在多个复杂 RL 环境中（包括手工设计奖励难以定义的任务），相较 PPO + 手工奖励 **收敛更快、最终成功率更高**，并能解决原本手工奖励无法解决的问题。  
- **意义**：实现了 **“语言即奖励”** 的通用框架，降低 RL 任务的奖励工程成本。

### 6. DCPO：解耦推理与校准的 RLVR 框架  
- **问题**：RLVR 在提升 LLM 推理能力的同时导致 **过度自信**（校准失效），传统做法把两个目标混在一起导致梯度冲突。  
- **解法**：**Decoupled Calibration and Policy Optimization**（DCPO），分别最大化 **策略准确率** 与 **校准误差**，通过理论证明两者梯度是 **相互正交** 的。  
- **结果**：在多项数学与代码基准上 **保持 GRPO 级别的准确率**，且 **校准误差最小**，显著抑制了过confidence。

### 7. Overcoming Valid Action Suppression  
- **发现**：在 **未掩码** 的 RL 环境中，**无效动作的负梯度会通过共享网络参数在未访问状态抑制有效动作**，导致指数级的概率衰减。  
- **理论**：对 softmax 策略证明 **π(a|s\*) ≤ e^{‑K·t}**（t 为访问次数），并指出 **entropy 正则化** 在抑制 vs. 采样效率之间的权衡。  
- **实验**：Craftax、MiniHack 等验证 **特征对齐** 条件成立时会出现抑制；提出 **feasibility classification** 替代 masking。  

### 8. Strategic Robust Multi‑Agent RL (RQRE‑OVI)  
- **目标**：在 **一般和局部风险敏感** 的马尔可夫博弈中，计算 **Risk‑Sensitive Quantal Response Equilibrium (RQRE)**。  
- **算法**：**RQRE‑OVI**（Optimistic Value Iteration）配合 **线性函数逼近**，给出 **显式的样本复杂度随 rationality 与 risk‑sensitivity 参数的 trade‑off**。  
- **实验**：自玩和跨玩家（cross‑play）对比中 **鲁棒性显著提升**，在相同样本下接近 Nash 水平。

### 9. Dynamic Multi‑period Experts (DynaME)  
- **挑战**：在线时间序列预测中 **概念漂移** 既有 **循环出现**（Recurring）也有 **全新出现**（Emergent）。  
- **方案**：对循环漂移维护 **专家委员会**，动态挑选与当前模式相匹配的历史专家；对新漂移检测 **高不确定性** 时切换至 **稳健通用专家**。  
- **评测**：在多组基准数据集上明显优于 OTSF 现有方法，尤其在高频出现的季节性与突变场景中 **误差下降 15‑30%**。

### 10. Exclusive Self‑Attention (XSA)  
- **改动**：在 Self‑Attention 中 **去除与 query 本身相同的 value 方向**（即正交化），迫使注意力只聚焦 **上下文信息**。  
- **实验**：在标准语言建模（WikiText‑103等）上，各模型规模（≤2.7B） **相对 SA 提升 0.2‑0.6 ppl**，序列越长收益越显著。  

### 11. Variational Mixture‑of‑Experts Routing (VMoER)  
- **动机**：在 **MoE** 大模型中加入 **贝叶斯不确定性**，但不想增加显著计算。  
- **实现**：仅对 **专家选择路由层** 做变分推断（两种：amortised logits、温度采样），实现 **路由稳定性提升 38%**, **校准误差下降 94%**, **OOD AUROC 提升 12%**，且 **FLOPs 额外 <1%**。  

### 12. $P^2$GNN：双原型增强的 GNN  
- **核心**：为每个节点提供 **全局原型邻居**（全局上下文）与 **原型对齐的局部消息**（去噪）。  
- **实验**：在 18 个公开图数据集及内部电商推荐任务上 **显著领先**，在噪声图结构中尤为有效。  

### 13. GIAT：地质先验注意力 Transformer  
- **创新**：把 **地质相关性滤波（Category‑Wise Sequence Correlation）** 注入 Self‑Attention 作为 **注意力偏置**。  
- **结果**：岩性识别准确率最高 **95.4%**，在输入扰动下保持 **解释一致性**，为 **可解释科学 AI** 树立新标杆。  

### 14. Better Bounds for the Distributed Experts Problem  
- **理论**：在 **分布式专家** 场景下提供 **更紧的通信‑误差界**，实现 **R≈1/√T·polylog**，通信量随 **n/R² + s/R²** 线性增长。  

### 15. Latent‑DARM：离散扩散 ↔ 自回归模型的协同框架  
- **思路**：用 **离散扩散模型(DDLM) 负责全局规划**，用 **自回归模型(ARM) 执行细粒度操作**，两者通过 **潜在空间通信**（Latent‑DARM）连接。  
- **收益**：在 DART‑5、AIME2024 等基准上 **准确率提升 9‑14%**，且 **token 使用率 <2.2%**，逼近 SOTA 推理模型。

### 16. Sim2Act：稳健的仿真‑决策学习  
- **缺陷**：学习的仿真器在关键
