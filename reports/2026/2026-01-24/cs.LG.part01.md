# 2026-01-24 · cs.LG · Part 1/1

> 论文数：42 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑01‑24 机器学习（cs.LG）日度研究动态报告**  
*共计 42 篇论文，覆盖 Transformer 优化、对齐与偏好学习、低内存微调、图学习、时序/物理建模、隐私与泄露、理论框架、持续学习、运行时安全、临床生成模型等多个热点方向。以下报告在严格依据摘要内容的前提下，对每篇工作进行归类、核心贡献、方法亮点以及实验场景的完整描述，并在每个子方向后给出总体趋势与值得关注的未来研究线索。*

---

## 1.  **Transformer 结构与约束优化的新范式**  

| 编号 | 论文标题 | 关键贡献与方法 | 实验任务 | 主要发现 |
|------|----------|----------------|----------|----------|
| **[1]** | *A Constrained Optimization Perspective of Unrolled Transformers* | 将 Transformer 训练视为带约束的优化过程；在每层强制 **层级下降约束**（loss 单调递减），并用 **原始‑对偶（primal‑dual）** 方案取代传统的经验风险最小化（ERM）。 | 视频去噪、文本分类 | 在保持原有分布内性能的前提下，显著提升对扰动的鲁棒性和 OOD 泛化能力。 |
| **[4]** | *Unrolled Neural Networks for Constrained Optimization* | 通过 **约束双向展开（Constrained Dual Unrolling, CDU）** 构建两层耦合网络：① 近似求解拉格朗日函数的原始网络；② 生成对偶乘子的递进轨迹。训练被表述为 **嵌套优化**，并提出交替更新策略以缓解对乘子分布的未知性。 | 混合整数二次规划（MIQP）与无线网络功率分配 | 产生近最优、近可行解，并表现出强 OOD 泛化。 |
| **[12]** | *Power-based Partial Attention: Bridging Linear‑Complexity and Full Attention* | 引入 **Power‑based Partial Attention (PPA)**，通过参数 \(p\in[0,1]\) 将注意力复杂度控制在 \(O(L^{1+p})\) 之间；\(p=0\) 为线性滑窗，\(p=1\) 为全注意力。系统性探索注意力规模与模型性能的 **S‑curve** 关系。 | 多种 Transformer 基准（未具体列出） | 发现存在一个 **0 < p < 1** 的区间，在该区间内的子二次复杂度即可匹配全注意力的性能。 |
| **[31]** | *Understanding Transformer Encoder‑Decoder Representations through Bernoulli Dropout* | 在 Encoder‑Decoder 之间加入 **Bernoulli Dropout**，控制保留概率 \(p\)，并理论证明在一定稀疏度下 Top‑1 预测保持不变；实验证明在 **Binary Erasure Channel** 形式的模型上，准确率与 BLEU 随 \(p\) 下降出现阈值性崩溃。 | 英法机器翻译 | 揭示 Transformer 过参数化的“冗余子空间”，对模型压缩与稳健性分析提供了量化工具。 |

### 综合分析
- **共性**：四篇工作均把 **约束或稀疏** 视为提升 Transformer 可解释性、鲁棒性或计算效率的关键手段，均通过在 **层级/层间** 引入额外结构（约束、稀疏化、注意力子集）来实现。
- **差异**：[1] 与 [4] 侧重 **优化理论**（primal‑dual、dual ascent），前者直接在原始 Transformer 参数上加入约束，后者通过 **双网络展开** 解决更一般的约束优化问题；[12] 则从 **注意力复杂度** 角度提出连续可调机制；[31] 则关注 **信息保留率** 与模型退化的阈值行为。
- **趋势**：随着大模型规模继续膨胀，**“在模型内部施加结构化约束”** 已成为削减推理成本、提升 OOD 稳健性的主流思路。未来可能出现 **约束自适应学习**（在训练期间自动调节约束强度）以及 **约束‑可解释性可视化** 的工具链。

---

## 2.  **对齐、偏好优化与鲁棒性**  

| 编号 | 论文标题 | 关键贡献 | 实验重点 | 重要结论 |
|------|----------|----------|----------|----------|
| **[2]** | *The Viscosity of Logic: Phase Transitions and Hysteresis in DPO Alignment* | 将 **Direct Preference Optimization (DPO)** 中的对齐强度参数 \(\beta\) 看作控制变量；对三个 7B 开源模型（Mistral、Llama、Qwen）进行 **密集 \(\beta\) 扫描**，揭示 **非单调、模型依赖的相变** 与 **滞后效应**。 | 逻辑推理 probes、整体基准 | \(\beta\) 在某窄区间内才提升逻辑能力；高 \(\beta\) 的训练路径会导致永久性能力退化；偏好边际与推理能力可能出现强负相关（Llama Pearson r = –0.91）。 |
| **[10]** | *Conformal Feedback Alignment: Quantifying Answer‑Level Reliability for Robust LLM Alignment* | 将 **Conformal Prediction (CP)** 的置信集机制用于 **答案可靠性** 评估；基于答案置信度为 DPO / PPO 的 **偏好权重** 进行加权训练。 | 多数据集实验（未列明） | 引入答案层面的不确定性显著提升对齐的鲁棒性与数据效率，证明 **答案‑侧不确定性** 与传统 **偏好‑侧权重** 可以互补。 |
| **[41]** | *Dynamic Adversarial Reinforcement Learning for Robust Multimodal Large Language Models* | 构建 **AOT‑SFT** 大规模对抗数据集；提出 **Adversarial Opponent Training (AOT)** 框架：攻击者（图像编辑）与防御者（多模态 LLM）在 **自我对抗循环** 中共同进化，实现感知鲁棒性提升。 | 多模态视觉/语言基准 | 对抗式自我进化显著降低模型幻觉率，提升对复杂视觉场景的稳健性。 |

### 综合分析
- **共性**：三篇工作均聚焦 **对齐过程中的不确定性度量**（[2] 的 \(\beta\) 相变、[10] 的 CP 置信集、[41] 的自适应对抗）以及 **训练路径对最终能力的长期影响**。  
- **差异**：[2] 通过 **系统性参数扫射** 揭示对齐过程的“相变”现象，属于 **诊断性研究**；[10] 将 **统计置信理论** 直接嵌入训练权重，提供 **可解释的权重机制**；[41] 则尝试 **生成式对抗训练**，从数据层面制造更具挑战性的样本。  
- **趋势**：对齐已从单纯的 **偏好最大化** 向 **多层次不确定性建模** 与 **动态对抗生成** 迁移。可预见的方向包括：① 对齐参数的 **自适应调度**（根据实时评估的答案可靠性动态调整 \(\beta\)）；② **跨模态对齐**（多模态 LLM 同时考虑视觉、文本偏好）；③ **对齐安全性验证**（利用 CP、Robust‑Privacy 等技术提供形式化保证）。

---

## 3.  **低内存 LLM 微调、强化学习与决策强化**  

| 编号 | 论文标题 | 创新方法 | 任务/数据 | 实验结论 |
|------|----------|----------|----------|----------|
| **[3]** | *AGZO: Activation‑Guided Zeroth‑Order Optimization for LLM Fine‑Tuning* | 观察到 **线性层梯度** 局限于 **输入激活子空间**，因此在 **Zeroth‑Order (ZO)** 采样时仅在该低秩子空间内进行 **激活引导噪声**；理论上证明子空间平滑目标提升与真实梯度的余弦相似度。 | Qwen3、Pangu 系列模型微调（多任务基准） | 在相同显存占用下显著超越最先进 ZO 基线，接近一阶微调的性能。 |
| **[5]** | *Latent‑Space Contrastive Reinforcement Learning for Stable and Efficient LLM Reasoning* | 将 RL 的 **采样成本** 从离散 token 空间搬到 **连续潜在空间**；引入 **轻量助理模型** 负责生成 K 条潜在推理链；双重奖励（正确性 + 格式）过滤后送入 **冻结主模型** 单次解码；使用 **对比学习** 保持多样性并防止 **灾难性遗忘**（因为主模型参数不更新）。 | 多步推理基准（未细化） | 在相同 GPU 预算下，收敛更稳定、支持更长推理链、实现持续推理能力的累积提升。 |
| **[9]** | *PAR: Plausibility‑aware Amortized Recourse Generation* | 将 **算法回溯（recourse）** 表述为 **约束 MAP 推断**；使用 **可直接评估似然的概率模型** 进行 **快速、可微** 的似然估计；通过 **邻域条件化** 实现对每条实例的定制化回溯。 | 常用回溯数据集 | 生成的回溯在 **可行性、稀疏性、真实度** 上均优于现有 SOTA。 |
| **[14]** | *Robust Privacy: Inference‑Time Privacy through Certified Robustness* | 将 **Certified Robustness** 的半径 \(R\) 解释为 **隐私半径**；提出 **Attribute Privacy Enhancement (APE)** 将输入不变性映射到 **属性层面的隐私保护**；在推荐任务中验证可显著扩大敏感属性的可推断区间，且有效抵御 **模型逆向攻击 (MIA)**。 | 推荐系统（属性为敏感） | 在 \(\sigma=0.1\) 噪声下，攻击成功率从 73% 降到 4%（轻度性能下降）；在更宽松设置下几乎无性能损失。 |
| **[21]** | *Harnessing Reasoning Trajectories for Hallucination Detection via Answer‑agreement Representation Shaping* | 通过 **对答案一致性进行干预**（在 latent 中微小扰动），生成 **答一致/答冲突** 的对比对；学习 **Answer‑agreement Representation Shaping (ARS)** 将两类嵌入分别拉近/拉远，从而在不需要标注的情况下捕捉 **潜在幻觉** 信号。 | LLM 推理任务（未细化） | 与强基线相比显著提升幻觉检测准确率，且可直接作为 plug‑and‑play 前置模块。 |
| **[30]** | *Quantum‑Inspired Episode Selection for Monte Carlo Reinforcement Learning via QUBO Optimization* | 将 **episode 采样** 编码为 **QUBO**，用 **Simulated Quantum Annealing / Simulated Bifurcation** 进行子集选择，以最大化累计奖励并提升状态空间覆盖度。 | GridWorld（有限时域） | 与普通 MC 相比，加速收敛并提升最终政策质量，展示 **量子启发式组合优化** 在 RL 采样层面的潜力。 |

### 综合分析
- **共性**：这些工作均针对 **大模型训练/推理的资源瓶颈**（显存、计算、样本效率）提出 **结构化或概率化的降维/约束** 方法：  
  - **子空间约束**（AGZO）  
  - **潜在空间 RL**（DLR）  
  - **答案/轨迹一致性** 作为 **无标注信号**（ARS、PAR）  
  - **对抗式自适应采样**（MC+QUBO）  
- **差异**：  
  - **AGZO** 仍然是 **优化层面**（zeroth‑order）；  
  - **DLR** 与 **ARS** 属于 **强化学习/对抗检测**，但 DLR 将主模型冻结，ARS 则在隐空间中对答案进行对比学习；  
  - **PAR** 侧重 **可解释性与可行性** 的“算法回溯”，与前几者的“效率”目标不同；  
  - **Robust Privacy** 将 **鲁棒性概念** 延伸到 **隐私保护**，属于安全/隐私层面的新视角。  
- **趋势**：  
  1. **激活或子空间信息的显式利用**（AGZO）将成为低显存微调的标准做法。  
  2. **潜在空间的强化学习** 与 **对比学习** 正在解决 “离散 token 采样成本高、梯度方差大” 的根本瓶颈。  
  3. **答案一致性** 与 **置信集** 正被用作 **无监督安全信号**（幻觉检测、回溯生成），预示未来会出现 **统一的信号层** 为多任务提供共享监督。  

---

## 4.  **图学习、图异常检测与跨域通用表示**  

| 编号 | 论文标题 | 主要思路 | 数据/任务 | 成果概览 |
|------|----------|----------|-----------|----------|
| **[6]** | *Tabular Foundation Models are Strong Graph Anomaly Detectors* | 将 **Tabular Foundation Models (TFMs)** 迁移到图异常检测；通过 **图展平 + 拉普拉斯嵌入 + 局部/全局结构特征** 构造增强表格，利用 TFMs 的 **in‑context learning** 完成 **“一模型通用”** 异常检测。 | 多图 GAD 数据集，使用不同 TFM 背景（如 TabPFN 等） | 在无需重新训练的情况下，显著超越专门训练的 GAD 方法。 |
| **[8]** | *Weighted Graph Clustering via Scale Contraction and Graph Structure Learning* | 联合 **图收缩（scale contraction）** 与 **边权注意力**：① 通过 **cluster‑oriented contraction** 保留关键节点；② 用 **edge‑weight‑aware attention** 削
