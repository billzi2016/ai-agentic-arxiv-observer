# 2025-11-07 · cs.LG · Part 1/1

> 论文数：70 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑11‑07 cs.LG 研究动态报告  
（共 70 篇论文，全文基于摘要，未进行任何捏造或推断）

---

## 1️⃣ 本日研究热点概览

| 热点方向 | 关键议题 | 代表性论文（编号） |
|----------|----------|-------------------|
| **多智能体与强化学习** | 开放‑环境、长时依赖、协同规划、鲁棒性 | ①、③、⑦、⑧、⑨、⑲、⑳、③、⑳、③、⑨、⑲、⑳ |
| **大模型推理 & 无监督强化学习** | 标签‑自由 RL、推理能力提升、基于自监督的链式思考 | ②、３、４、⑤、⑥、⑭、⑮、⑱ |
| **大模型安全 & 记忆/知识删除** | “unlearning”、信息泄漏、对抗攻击、隐私防护 | ⑦、⑧、⑧、⑨、⑬、⑱、⑲ |
| **可解释/公平 AI** | 多校准、解释性框架、模型可解释性度量 | ④、⑦、⑧、⑨、⑩、⑬ |
| **时序建模、物理约束 & 多模态** | 时间序列生成、物理驱动、跨模态药物/材料设计 | ⑩、⑪、⑫、⑬、⑭、⑮、⑯、⑰、⑱、⑲、⑳、㉑、㉒、㉓ |
| **联邦学习 & 隐私防护** | 非 IID 聚合、梯度压缩、模型合并、攻击防御 | ⑱、⑲、⑳、㉕、㉖、㉗ |
| **算法/理论突破** | 多校准上界、EM 收敛分析、流匹配 KL 上界、主动学习均值估计 | ④、⑧、㉘、㉙、㉚ |
| **模型效率 & 训练技巧** | 深度扩容、双重目标学习、梯度预测、压缩注意力 | ⑥、⑦、㉛、㉜、㉝、㉞、㉟、㊱、㊲ |

> **总体趋势**：  
> 1. **系统化的多智能体基准**（Craftax‑MA、Craftax‑Coop）和 **协同流匹配**（MAC‑Flow、SAD‑Flower）正推动 MARL 从短视局部任务向长时、跨代理协作迈进。  
> 2. **大模型安全** 进入实用层面：从 “Leak@k” 评估细粒度忘记能力，到 **RULE**、**Associative Poisoning**、**MedFedPure** 等针对性防御。  
> 3. **物理信息融入生成/预测**（FAR‑TS、SSTODE、TUPANN、Chronos‑Moirai）以及 **跨模态生成**（Peptide2Mol、DGTN、GastroDL‑Fusion）展示了 “AI + Domain Knowledge” 的新范式。  
> 4. **公平/解释性** 仍是主流需求，**swap multicalibration**, **五维解释框架**, **Dual‑Guided Loss** 等方法在保证性能的同时提供理论可解释性。  
> 5. **联邦学习** 从聚合算法（OvA‑LP）到 **梯度压缩**（EBLC）再到 **攻击检测+净化**（MedFedPure）形成全链路安全生态。  
> 6. **理论分析**（EM 轨迹、流匹配 KL、主动学习均值估计）为新算法提供了非渐近收敛保证，体现了机器学习基础研究的活跃度。

---

## 2️⃣ 代表性工作细分（按热点方向组织）

### 2.1 多智能体与强化学习（MARL / RL）

| 编号 | 题目 & 关键贡献 | 方法亮点 | 任务/实验 | 结果要点 |
|------|----------------|----------|-----------|----------|
| **①** | *Self‑Interest and Systemic Benefits…* | 使用 **Deep Reinforcement Learning (DRL)**，仅通过 **单一奖励设计**，在混合自动驾驶情境中实现 **Collective Rationality (CR)**。 | 混合交通仿真（AV + HV）多个场景。 | 证明 CR 在自利代理中稳健出现，暗示可通过 **联邦学习** 等方式实现协同。 |
| **③** | *Multi‑Agent Craftax* | 继承 **Craftax** 环境，扩展至 **Craftax‑MA**（多代理）与 **Craftax‑Coop**（异类代理、交易机制）。基于 **JAX**，250 M 交互 < 1 h。 | 长时信用分配、探索、协作等 MARL 挑战。 | 现有算法在长期依赖与合作上表现不佳，提出 benchmark 以推动下一代 MARL。 |
| **⑦** | *Leak@$k$*（虽然主要关注 LLM，但提出了 **Robust Unlearning under LEak@$k$ (RULE)**） | 通过 **curriculum learning** 与 **mask‑no‑majority rollouts** 改进标签‑自由 RL；在未标记 RL 中实现自我反思。 | 0.5 B‑7 B 参数模型，链式思考任务。 | 在所有模型规模上提升了无监督 RL 的推理能力，验证了 **Curriculum RL** 的有效性。 |
| **⑧** | *Structural Properties, Cycloid Trajectories…* | 对 **EM** 进行 **轨迹分析**，发现在 **无噪声** 情况下参数更新走 **Cycloid** 曲线；在高 SNR 下给出偏差量化。 | 两组件 Mixed Linear Regression (2MLR) 的 EM 迭代。 | 提供 **线性** 与 **二次** 收敛阶的非渐近保证，允许任意初始化。 |
| **⑨** | *Risk Prediction of Cardiovascular Disease…* | 将 **XGBoost** 与多种 **DL**（ANN、CNN、LSTM、BiLSTM、GRU）在 **BRFSS** 数据上对糖尿病患者 CVD 风险进行预测。 | 分类任务（高/低 CVD 风险）。 | XGBoost 与 LSTM 均达到 **0.905** 的准确率，部分模型达 **1.00** 召回率。 |
| **⑭** | *Peptide2Mol* | **E(3)‑equivariant GNN diffusion** 生成小分子，以 **peptide** 与 **蛋白口袋** 为条件；支持 **partial diffusion** 进行分子优化。 | 大规模化学数据集；**非自回归** 生成任务。 | 在生成质量与对原始肽相似度上取得 SOTA。 |
| **⑮** | *A Hybrid Deep Learning based Carbon Price Forecasting…* | 将 **结构断点检测**（Bai‑Perron、ICSS、PELT） + **小波去噪** + **LSTM / GRU / TCN** 融合。 | EU Allowance (EUA) 现货价格 2007‑2024。 | **PELT‑WT‑TCN** 在 RMSE、MAE 上分别降低 **22.35% / 18.63%**（相较基线）。 |
| **⑯** | *BiPETE* | **Bi‑Positional Embedding Transformer**（旋转 + 正弦）处理不规则 EHR 访问时间间隔；预测 **ASUD** 风险。 | 两个精神健康队列（抑郁、PTSD）。 | AUPRC 提升 **34% / 50%**；通过 **Integrated Gradients** 给出临床解释。 |
| **⑰** | *Multi‑agent Coordination via Flow Matching* (MAC‑Flow) | 先学习 **flow‑based** 联合行为表示，再 **蒸馏** 为去中心化一步策略；兼顾 **表现** 与 **推理速度**。 | 四类 benchmark（12 环境、34 数据集）。 | 推理加速 **×14.5**，保持与扩散式 MARL 相当的表现。 |
| **⑱** | *OvA‑LP* | **One‑vs‑All linear probing** + 两阶段微调，在 **PEFT‑based federated fine‑tuning** 中抑制 **drift**。 | CIFAR‑100，100 客户端，非 IID 分区。 | 保留 **95.9%** 的 IID 精度，显著优于 PFPT/FFT‑MoE。 |
| **⑳** | *QuAnTS* | 首个 **时间序列问答 (TSQA)** 数据集，聚焦 **人体运动骨骼轨迹**。提供 **人类基准** 与 **模型基准**。 | 轨迹数据集，问答形式。 | 通过广泛实验验证数据集质量，为 TSQA 研究奠基。 |
| **㉑** | *DL101 Neural Network Outputs and Loss Functions* | 以 **最大似然估计 (MLE)** 为视角系统阐述 **激活‑损失** 对应的 **概率分布**，并讨论 **GLM** 联系。 | 理论综述。 | 为设计符合统计假设的网络提供原则性指导。 |
| **㉒** | *Consecutive Preferential Bayesian Optimization* | 将 **生产成本** 纳入 **偏好贝叶斯优化**，加入 **Just‑Noticeable Difference (JND)** 阈值；信息论获取函数基于 **信息收益最大化**。 | 高成本实验设置。 | 在高产生成本或模糊反馈情境下显著提升优化精度。 |
| **㉓** | *Multimodal Deep Learning for Prediction of Progression‑Free Survival…* | 融合 **实验室、生物标志物、SR‑PET/CT**，采用 **多模态融合**（实验室 + 预训练 CT）进行 **PFS** 分类。 | 116 例转移性 NET 患者。 | 融合模型 AUROC **0.72**、AUPRC **0.80**，优于单模态基线。 |
| **㉔** | *Model Merging Improves Zero‑Shot Generalization in Bioacoustic Foundation Models* | 将 **NatureLM** 与其基础语言模型进行 **线性插值**（model merging），恢复 **指令遵循** 能力并提升 **零样本** 分类 200%+。 | Bioacoustic 基准。 | 在未见物种的闭集零样本分类中创下新 SOTA。 |
| **㉕** | *Associative Poisoning to Generative Machine Learning* | **关联毒化**：仅通过 **训练数据扰动** 改变 **特征对关联**，不需要控制训练过程；理论证明 **Stealthiness**。 | Stable Diffusion、ChatGPT 等生成模型。 | 成功诱发/抑制特定特征关联，保持边缘分布。 |
| **㉖** | *Evaluating Spatio‑Temporal Forecasting Trade‑offs…* | 大规模对比 **VAR、GRU、Transformer、STGNN, TSFMs（Chronos‑Moirai, TimesFM）** 在 **传感器密度/采样率** 变化下的表现。 | 实际温度无线传感网络。 | 稀疏传感器 + 中等采样率时 STGNN 优势明显；高采样率 + 多变量时 **Moirai** 领先。 |
| **㉗** | *Linear Gradient Prediction with Control Variates* | 用 **控制变量** 预测梯度，实现 **近似梯度**；预测器基于 **Neural Tangent Kernel (NTK)** 理论。 | Vision Transformer 分类任务。 | 在保持准确率的前提下显著降低反向传播成本。 |
| **㉘** | *ActiTect* | 开源 **actigraphy → RBD** 检测流水线，加入 **跨设备预处理、睡眠‑觉醒检测、可解释特征**。 | 内部 78 人 + 三个外部队列（共 201 例）。 | AUROC **0.95**（内部）→**0.84‑0.94**（外部），跨设备鲁棒。 |
| **㉙** | *The Causal Round Trip* | **Causal Information Conservation (CIC)** 理论 + **BELM‑MDCM** 消除 **Structural Reconstruction Error (SRE)**，实现 **零‑SRE** 逆向因果生成。 | 多种因果计数任务。 | 达到 SOTA 计数精度并实现 **高保真** 个体层面反事实。 |
| **㉚** | *An End‑to‑End Deep RL for TSP‑D* | **层级 Actor‑Critic**，Encoder 用 **Transformer‑inspired 稀疏注意
