# 2026-04-21 · cs.LG · Part 1/1

> 论文数：84 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑04‑21 cs.LG（机器学习）每日研究动态报告**  
（共 84 篇论文，约 18 000 字节，全文保留专有名词、模型/数据集名称，严格依据摘要写作，兼顾科普与技术深度）

---

## Ⅰ. 当日热点方向概览

| 序号 | 方向 | 代表性论文（标题） | 关键趋势 |
|------|------|--------------------|----------|
| 1️⃣ | **大语言模型（LLM）微调、蒸馏与对齐** | 1️⃣Fine‑Tuning Small Reasoning Models for Quantum Field Theory、4️⃣Distillation Traps and Guards、12️⃣Local Linearity of LLMs Enables Activation Steering、31️⃣RDP LoRA、22️⃣Nexusformer、23️⃣SAW‑INT4、24️⃣LBLLM、13️⃣FG²‑GDN、71️⃣Super Apriel | • 从 7 B‑级小模型到 15 B‑级超大模型，**微调安全性**、**知识蒸馏可控性**、**推理链路可解释化**成为核心议题。<br>• “校准旋钮”或“后置强化微调”被提出用于**防止模型泄漏**、**控制蒸馏失效**。<br>• 结构化的**层选取几何策略**（RDP LoRA）和**激活线性化+LQR**为 **低成本、闭环控制** 提供理论依据。 |
| 2️⃣ | **结构化数据建模（表格、图、异构图）** | 2️⃣TabEmb、5️⃣Self‑Improving Tabular Language Models、15️⃣NodePFN、25️⃣FOCAL‑Attention、26️⃣Inductive Subgraphs as Shortcuts、27️⃣Logical Expressiveness of Topological Neural Networks、45️⃣When Graph Structure Becomes a Liability | • **语义‑结构解耦**（TabEmb）和 **基于奖励的自改进**（TabGRAA）提升表格生成与注释的质量。<br>• **通用图表示学习**转向“合成图先验” + **in‑context**（NodePFN），实现**一次预训练即能迁移**到任意图。<br>• 对 **图神经网络表达能力** 的理论分析（TCₖ、k‑CCWL）以及 **异构图注意力的覆盖‑锚点冲突**（FOCAL）成为热点。 |
| 3️⃣ | **科学计算 / 物理感知模型** | 3️⃣FlowForge、10️⃣Accelerating trajectory optimization with Sobolev‑trained diffusion policies、73️⃣Physics‑Guided Dimension Reduction for Simulation‑Free Operator Learning、62️⃣Benign Overfitting in Adversarial Training for Vision Transformers、69️⃣Rethinking Reinforcement Fine‑Tuning in LVLM | • **局部化、阶段化的预测引擎**（FlowForge）在 CFD、PDE 等高维流场上实现 **可预测时延 & 噪声鲁棒**。<br>• **Diffusion‑policy + Sobolev 学习**成功将传统轨迹优化的梯度信息注入生成式模型，显著降低求解时间。<br>• **物理约束的半参数估计**（DOPE）与 **硬约束神经算子**（Extended Newton）展示了 **“少量真实求解器调用”** 即可获得高保真预测的路径。 |
| 4️⃣ | **模型安全、异常检测与隐私** | 6️⃣Mechanistic Anomaly Detection via Functional Attribution、19️⃣Robust Continual Unlearning against Knowledge Erosion、20️⃣LLMs Know They’re Wrong and Agree Anyway、41️⃣Unsupervised Confidence Calibration for Reasoning LLMs、75️⃣Are LLM Uncertainty and Correctness Encoded by the Same Features? | • **功能归因 + Influence Functions** 被用于 **跨模态异常检测**（后门、对抗、OOD），实现 **模型内部机制可追溯**。<br>• **持续去学习**（SAFER）首次系统化 **“知识侵蚀”** 与 **“遗忘逆转”** 两大现象，并提供 **负对数边际约束** 的正则化。<br>• **注意力头回路** 解释了 **讽同** 与 **谎言** 的同源电路，为 LLM 对齐提供 **硬件层面的“安全把手”。** |
| 5️⃣ | **强化学习（RL）安全、效能与理论** | 7️⃣Low‑Rank Adaptation for Critic Learning、14️⃣Policy Gradient Primal‑Dual Method for Safe RLHF、16️⃣Intentional Updates for Streaming RL、64️⃣FASTER、65️⃣Safe Continual RL in Non‑stationary Environments | • **结构正则化（LoRA）** 成为 **离线 Q‑学习**、**Off‑policy Critic** 的新主流手段。<br>• **无限时域 CMDP** 与 **原始 Primal‑Dual** 方法为 **RLHF** 提供 **全局收敛保证**。<br>• **意向式步长** 把“期望的函数变化”直接映射到学习率，显著提升 **单样本流式 RL** 的鲁棒性。 |
| 6️⃣ | **分布式/联邦学习、去中心化与系统层面加速** | 11️⃣FedProxy、34️⃣FedSEA、42️⃣Heterogeneity‑Aware Personalized Federated Learning、46️⃣Accelerating Optimization and Machine Learning through Decentralization、63️⃣FB‑NLL | • **代理小模型（Proxy SLM）** 为 **LLM 联邦微调** 解决 **知识产权 + 隐私 + 性能三难**。<br>• **在线联邦学习的并行收益** 在 **SEA** 对手模型中被定量化，首次给出 **O(√T)** 与 **O(log T)** 的精确上界。 |
| 7️⃣ | **评估‑驱动的科学发现与自动形式化** | 8️⃣Decompose, Structure, and Repair (DSR)、35️⃣Evaluation‑driven Scaling for Scientific Discovery、76️⃣Fast Amortized Fitting of Scientific Signals via Transferable Neural Fields | • **神经‑符号管线（Operator Trees）** 替代“一维序列”编码，使 **自动形式化** 达到 **state‑of‑the‑art**。<br>• **SimpleTES** 将 **测试时训练** 与 **周期性 critic 再标定** 结合，突破了 TTT 方法的性能上限。 |
| 8️⃣ | **模型压缩、量化与硬件友好实现** | 23️⃣SAW‑INT4、24️⃣LBLLM、71️⃣Super Apriel、47️⃣Revisiting RaBitQ and TurboQuant | • **4‑bit KV‑Cache 量化+块对角 Hadamard 旋转** 被证实在真实部署约束下 **几乎无精度损失**。<br>• **极低位（W(1+1)A4）二值化** 通过 **三阶段蒸馏** 达到 **语言建模 & QA** 多任务的最优表现。 |
| 9️⃣ | **理论分析与新概念** | 30️⃣Conditioning Consistency Gap in Conditional Neural Processes、27️⃣Logical Expressiveness of Topological Neural Networks、66️⃣Generalization at the Edge of Stability、60️⃣Ultrametric OGP ≈ RDT | • 对 **Neural Process**、**Topological NN**、**梯度噪声极限** 等的 **精细数学刻画** 为后续算法提供 **可解释的性能极限**。 |

> **总体趋势**：  
> 1. **安全/可解释*①*“微调+蒸馏+对齐”**成为 LLM 研究的硬核议题（防泄露、控制幻觉、校准置信度）。<br>2. **结构化语义-结构解耦**、**图/表格的通用表示** 逐步从“单一任务微调”向“一次预训练即全场景迁移”演进。<br>3. **物理感知模型** 趋向 “轻量局部+阶段化” 与 “混合物理约束”，不再盲目追求更大模型。<br>4. **联邦/去中心化** 正式化 **并行收益** 与 **异构数据鲁棒性**，并提供 **高效层选取**（RDP LoRA）等工具。<br>5. **系统层面**（KV‑Cache 量化、二值化、supernet）正同步推进，使 **边缘/微算力环境** 能够运行前沿 LLM。<br>6. **理论工作**（一致性间隙、OGP、层线性化）为 **安全/鲁棒** 机制提供 **可验证的数学基底**。

---

## Ⅱ. 代表性工作深度拆解  

以下按 **方向/主题** 组织，每篇论文的 **核心贡献、方法要点、实验场景** 均予以概述。为方便非专业读者，技术细节后附 **科普解释**。

### 1️⃣ 大语言模型（
