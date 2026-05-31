# 2026-05-27 · cs.LG · Part 1/1

> 论文数：148 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑05‑27 cs.LG（机器学习）每日研究动态报告  

**数据来源**：本报告依据当日 arXiv 公开的 148 篇 cs.LG 论文的标题与摘要撰写，所有描述严格基于原文，未进行任何捏造或推断。  

---

## 1. 本日热点研究方向概览  

| 方向 | 论文数量（占比） | 主要研究议题 |
|------|----------------|--------------|
| **安全 & 隐私**（同态加密、差分隐私、后门攻击防御） | 4 | FHE 下的训练收敛与 DP、低密度后门触发、密度感知后门、差分隐私的高效实现 |
| **大模型压缩与结构优化**（深度剪枝、稀疏自编码器、混合注意力、低秩矩阵） | 7 | LLM 深度冗余剪枝、残差化稀疏自编码器、Sign‑Aware Gated SAE、Residualized SAE、Parameter‑Efficient 生成模型、Meta‑Attention 路由、Parallax 线性注意力 |
| **强化学习与工具使用**（工具调度、RL 训练动态、在线/离线 RL、信息瓶颈） | 9 | 何时调用工具的 credit assignment、Agent RL 中的熵循环、GRPO‑style RL 的效率改进、信息瓶颈驱动的树形策略、对抗式离线 RL、RL 在拍卖、代码 RL、持续学习等 |
| **神经符号 / 多模态解码**（EEG→文本、神经符号正则化） | 2 | SYNAPSE 对 EEG 文本生成的符号过滤、神经符号框架提升鲁棒性 |
| **解释性与可解释学习**（解释可信度、稀疏自编码器匹配、语义距离） | 5 | CAREF 中的校准‑稀疏正则、SAE 跨层特征匹配、Semantic‑Optimal Transport、Sign‑Aware Gated SAE、Semantic‑Optimal Transport for SAE 匹配 |
| **分布式 & 联邦学习**（去中心化在线学习、联邦 EHR 合成、分布式鲁棒聚合） | 5 | DECO‑EF 参数‑自由在线学习、FedEHR‑Gen 联邦时间序列生成、PDR 加速鲁棒聚合、FedQHD 函数空间联邦 RL、FedEHR‑Gen 对异构医院的对齐 |
| **图神经网络与图学习**（药物相互作用、噪声标签学习、动态图） | 4 | 跨注意力 GNN 预测 DDI 类型、CANE 对 LLM 标注的噪声估计、T‑GINEE 多层张量图、HERMIT 超曲率时序 GNN |
| **生成模型与扩散**（后验采样、跨模态流、稀疏生成） | 5 | Geometry‑Correct Diffusion Posterior Sampling、Spectral Guidance、Measure‑to‑Measure 回归、随机过程流匹配、Latent Diffusion for Missing Data |
| **持续学习 / 记忆遗忘**（Hopfield 网络、现代 Hopfield、信息瓶颈） | 2 | Hopfield 能量驱动的忘却分析、Neural Interaction Law 资源利用 |
| **理论与基础分析**（学习率无关在线学习、测试时适应可学习性、SGD 稳定性、SVRG 泛化） | 5 | DECO‑EF 的对手‑投注分析、TTA 恢复复杂度、SVRG 稳定性、SGDM 稳定性、学习率‑自由在线学习 |
| **其他**（序列建模、结构化分类、时间序列、对抗防御、微分方程求解等） | 18 | 包括 ① CARL、② BPPO、③ AOE、④ BPPO、⑤ IRDS、⑥ SEAL、⑦ IE‑B‑TTA、⑧ Pine、⑨ LORE、⑩ CR‑RL…等  |

> **总体趋势**：  
> 1. **安全与隐私**继续深化，尤其是**同态加密 + 差分隐私**的理论收敛证明（[1]）以及基于**数据分布密度**的后门攻防新思路（[5]）。  
> 2. **大模型压缩**从“剪枝”扩展到“稀疏自编码器跨层干预”（[6]、[34]）以及**注意力路由**的贝叶斯化（[64]）等方向，显著提升推理效率且保持解释性。  
> 3. **强化学习**在**工具使用**、**熵动态**、**信息瓶颈**等细粒度学习信号的设计上取得突破，为小模型（3B）带来更大的收益（[3]、[14]、[28]）。  
> 4. **联邦与去中心化学习**出现**参数‑自由**与**压缩通信**的理论突破（[7]、[59]），实现了在高维稀疏 EHR 数据上的可扩展合成（[12]）。  
> 5. **解释性方法**开始融合**标定**、**稀疏性**和**语义距离**，形成统一的解释可信度框架（[9]、[80]、[34]）。  
> 6. **理论层面**对 **在线学习、优化器稳定性、测试时适应** 等核心概念给出更细致的复杂度与收敛界，推动了算法设计的可验证化（[7]、[24]、[75]）。

---

## 2. 代表性工作细分（按研究主题逐篇阐述）

下面按照主题对全部 148 篇论文进行归类，**每篇均给出核心贡献、方法要点、实验任务/数据集**。为保持可读性，篇幅控制在每篇 2‑3 句。

### 2.1 安全与隐私  
| # | 标题 | 核心贡献 | 方法亮点 | 任务/实验 |
|---|------|----------|----------|-----------|
| **[1]** | Revisiting ML Training under Fully Homomorphic Encryption: Convergence Guarantees, Differential Privacy, and Efficient Algorithms | 首次给出 **FHE 环境下的梯度下降收敛理论**，并将 **差分隐私** 与 FHE 训练耦合，实现比传统 DP‑GD 更高的计算效率。 | 使用多项式近似激活/损失函数以兼容 FHE，提出无需 per‑sample 梯度裁剪的 DP 机制；提供数据无关的超参数选取准则。 | 在标准回归/分类基准上比较 FHE‑DP‑GD 与普通 DP‑GD 的收敛速度与效用。 |
| **[5]** | Density-aware Sample-specific Attack | 通过 **贝叶斯最优后门模型** 推导 **触发样本应落于低密度区域** 的准则，显著提升后门在细粒度 fine‑tuning 与剪枝防御下的存活率。 | 双层优化：利用条件时间‑score matching 估计密度比；在混合模型目标上放置触发样本。 | 在 MNIST、CIFAR‑10、GTSRB、TinyImageNet 上测量攻击成功率（>99%）与防御后保留的 ASR（50‑85%）。 |
| **[10]** | SYNAPSE: Neuro‑Symbolic Visual Thought‑to‑Text Decoding via Topological Semantic Denoising | 解决 **EEG→文本** 生成过程中的生物噪声导致的大语言模型幻觉问题。 | 在推理阶段加入 **符号正则化**：利用常识图和潜在示例对 EEG 推导的语义候选进行 **拓扑去噪**。 | 在公开 EEG 解码基准上对比无约束 Prompt、Fine‑tuned LLM，显示相近性能且大幅提升鲁棒性。 |
| **[13]** | Where LLM Annotators Fail: Label‑Free Learning on Graphs with LLMs | 揭示 LLM 为图节点生成标签时的 **区域‑条件噪声**（同类内部噪声随特征簇变化），并提出 **CANE** 框架估计簇条件可靠性。 | 通过无监督聚类估计噪声，决定保留或纠正伪标签；不需任何真实标签。 | 在多种图基准（Cora、PubMed、ogbn‑arxiv 等）与 GNN 骨架上验证显著提升，尤其在噪声强的图上。 |
| **[19]** | CAREF: Calibration‑Aware Regularization for Explanation Faithfulness Without Rationale Supervision | 首次将 **校准（entropy）** 与 **稀疏性** 融合成单一正则 **LSCED**，在不使用人工 rationale 的情况下提升解释可信度。 | 仅 6.43% 参数可训练即可在 Flan‑T5 上取得最高平均准确率 89.04 与解释对齐 81.00 nBERT。 | 四项 NLE（自然语言解释）基准（COS‑E、ECQA、ComVE、e‑SNLI）实验。 |
| **[31]** | Reward Transfer from Inverse Reinforcement Learning: A Coupled Minimax Approach | 将 **IRL 学得的奖励** 从源环境迁移至目标环境，提出 **耦合最小‑最大** 方法同时求解两环境的贝尔曼方程。 | 与传统两步法相比，耦合求解去除源 Bellman 残差的一阶影响，给出软‑Q 函数误差界。 | 在 **sepsis 模拟器** 上对比两种方法的软‑控制策略的 regret 与采样效率。 |
| **[41]** | AOE: Exhaustive Out‑of‑Distribution Detection via Recalibrating Outlier Labels | 分析 **均匀标签** 在 OE 中导致的 **over‑softening** 效应，提出 **自适应温度标定** 产生 **软目标**，保持 OOD 与 ID 类别的语义关系。 | 通过温度学习让 OOD 软目标在不失高熵的前提下保留类别相似性。 | 在多套 OOD 基准（CIFAR‑10‑C、ImageNet‑O、SVHN 等）上显著提升检测 AUC 与 FPR95。 |
| **[47]** | SPARD: Defending Harmful Fine‑Tuning Attack via Safety Projection with Relevance‑Diversity Data Selection | 通过 **安全投影 (SPAG)** 与 **相关‑多样性 DPP** 选取安全数据，防止对齐破坏的有害微调攻击。 | Alternating 优化在实用数据上进行安全约束投影；DPP 确保挑选数据既有关联性又覆盖多样性。 | 在 GSM8K、OpenBookQA 上四种有害微调攻击实验，SPARD 在攻击成功率上领先 20%+，且任务准确率不降。 |
| **[58]** | Learning the Error Patterns of Language Models | 通过 **prefix filters** 捕捉 LLM 在不同领域的系统性错误模式，并提出 **Palla** 学习算法高效抽取过滤器。 | 在 TypeScript、C、Python 等跨语言场景中显著提升编译成功率（+60%），并可用于约束采样。 | 对比基线模型在不同语言生成任务上的错误率，展示过滤器的可解释性与有效性。 |
| **[70]** | Bilinear Coordinate Alignment for Training‑Free Task‑Vector Transfer | 将 **任务向量** 视为 **激活‑梯度双线性交互**，利用 **正交 Procrustes** 对输入侧激活与输出梯度空间进行双向对齐，实现跨模型（宽度/深度/预训练差异）任务向量迁移。 | 只需一次前向‑后向通过小校准集即可完成，无需任何微调。 | 在图像分类与自然语言处理多任务上超越现有迁移方法。 |
| **[92]** | Augmenting Attention with Exponentially Decaying Memory Improves Query‑Aware KV Sparsity | 将 **RAT+**（递归衰减记忆）加入现有 **query‑aware稀疏注意力**（Quest、MoBA、SnapKV），提升稀疏推理的准确率。 | 记忆模块通过指数衰减捕获长程上下文，提高稀疏查询的覆盖率。 | 在 8 项 Needle‑in‑a‑Haystack 检索任务中获得显著提升。 |
| **[100]** | Self‑Consistency via Marginal Sharpening | 将 **自洽推理** 视为对 **答案边缘分布** 的 **幂‑采样**（marginal sharpening），提供一种 **并行自回归采样** 的近似算法，显著加速而不牺牲准确度。 | 只对答案分布进行幂‑采样，避免对完整生成序列进行多数投票。 | 在数学与
