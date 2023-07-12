# 2023-07-07 · cs.LG · Part 1/1

> 论文数：46 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑07‑07 cs.LG 研究动态报告  
**时间范围**：2023‑07‑07（cs.LG 第 1/1 部分，共 46 篇论文）  
**撰写者**：arXiv 学术舆情分析师  

> 本报告全部基于每篇论文的标题与摘要，未进行任何外部推断。文中专有名词、模型、数据集均保留原英文写法，以便读者检索原文。  

---

## 1 总体热点概览  

| 主题 | 涉及篇数 | 代表性论文（标题） |
|------|----------|-------------------|
| **自监督/少标签学习在多模态时间序列 / 可穿戴健康** | 1 | 1. *Personalized Prediction of Recurrent Stress Events Using Self‑Supervised Learning on Multimodal Time‑Series Data* |
| **跨域/跨任务模型压缩与蒸馏** | 2 | 2. *Distilling Universal and Joint Knowledge for Cross‑Domain Model Compression on Time Series Data*；6. *Distilled Pruning: Using Synthetic Data to Win the Lottery* |
| **算法稳定性与泛化理论** | 2 | 3. *Stability and Generalization of Stochastic Compositional Gradient Descent Algorithms*；33. *URL: A Representation Learning Benchmark for Transferable Uncertainty Estimates*（提供了不确定性评估的基准） |
| **日志、异常、故障检测** | 2 | 4. *CSCLog: A Component Subsequence Correlation‑Aware Log Anomaly Detection Method*；31. *DyEdgeGAT: Dynamic Edge via Graph Attention for Early Fault Detection in IIoT Systems* |
| **隐私、联邦学习、机器学习可忘记 (unlearning)** | 2 | 5. *Class‑wise Federated Unlearning: Harnessing Active Forgetting with Teacher‑Student Memory Generation*；15. *Incentive Allocation in Vertical Federated Learning Based on Bankruptcy Problem* |
| **稀疏化、梯度筛选、可微分稀疏正则** | 2 | 14. *DEFT: Exploiting Gradient Norm Difference between Model Layers for Scalable Gradient Sparsification*；17. *Smoothing the Edges: Smooth Optimization for Sparse Regularization using Hadamard Overparametrization* |
| **小模型算术学习、LLM 在图学习** | 2 | 8. *Teaching Arithmetic to Small Transformers*；9. *Exploring the Potential of Large Language Models (LLMs) in Learning on Graphs* |
| **离线/目标条件强化学习** | 2 | 10. *Goal‑Conditioned Predictive Coding for Offline Reinforcement Learning*；13. *Discovering Hierarchical Achievements in Reinforcement Learning via Contrastive Learning* |
| **图神经网络在时间序列/预测** | 2 | 21. *GEANN: Scalable Graph Augmentations for Multi‑Horizon Time Series Forecasting*；30. *A Survey on Graph Neural Networks for Time Series: Forecasting, Classification, Imputation, and Anomaly Detection* |
| **元学习、贝叶斯优化** | 2 | 16. *MALIBO: Meta‑learning for Likelihood‑free Bayesian Optimization*；22. *PAC bounds of continuous Linear Parameter‑Varying systems related to neural ODEs* |
| **模型量化/混合精度模拟** | 2 | 27. *INT‑FP‑QSim: Mixed Precision and Formats For Large Language Models and Vision Transformers*；28. *QIGen: Generating Efficient Kernels for Quantized Inference on Large Language Models* |
| **在线学习、Bandit、资源调度** | 2 | 20. *Weighted Sequential Bayesian Inference for Non‑Stationary Linear Contextual Bandits*；23. *Online Network Source Optimization with Graph‑Kernel MAB* |
| **可解释/可拆分黑箱模型** | 2 | 42. *Dividing and Conquering a BlackBox to a Mixture of Interpretable Models: Route, Interpret, Repeat*；44. *Estimating Deep Learning energy consumption based on model architecture and training environment*（侧重能源可解释性） |
| **其余独立创新** | 18 | 包括 7、11、12、18、19、24、25、29、32、34、35、36、37、38、39、40、41、45、46 等，涉及多任务学习扩展性、超图学习、跨视图聚类、Transformer 单层自注意力理论、可定制合成表格、Schrödinger 桥、系统发育推断、无线联邦用户选择、对抗鲁棒性子网、混沌控制、在线可学习性理论、可实现回归、交叉口冲突预测、维修规划RL综述、Transformer 记忆 vs 信用分配、动态模型选择、长COVID 预测、锂电极制造优化、键盘动力学身份识别等。

> **总体趋势**  
1. **少标签/自监督**：可穿戴健康监测（1）和跨域模型压缩（2）均采用自监督或知识蒸馏，以降低标注成本和跨域偏移。  
2. **模型压缩与稀疏化**：从“蒸馏 + 对抗学习”(2) 到“合成数据驱动的 Lottery Ticket”(6) 再到“梯度层差异分层选取”(14) 与 “光滑稀疏正则”(17)，呈现出对 **数据层面** 与 **梯度层面** 双向优化的并行发展。  
3. **隐私与可忘记**：联邦场景下的细粒度 class‑wise unlearning (5) 与经济学视角的激励机制 (15) 共同指向 **可审计、可撤销** 的联邦学习框架。  
4. **LLM 与图/结构数据的融合**：LLM 作为特征增强器或独立预测器 (9) 与图神经网络在时序预测、故障检测 (21、31) 的深度结合，暗示 **大模型向结构化任务迁移** 的新路径。  
5. **离线 RL 与层次目标**：GCPC (10) 与 achievement‑distillation (13) 体现离线 RL 正在探索 **目标条件表示** 与 **层次规划** 的高效学习。  
6. **系统层面可解释性 & 资源效率**：能耗估计 (44) 与量化仿真 (27、28) 关注 **绿色 AI**，而可解释模型拆解 (42) 与梯度稀疏化 (14) 关注 **可审计性**。  
7. **理论深化**：对 **算法稳定性** (3)、**Transformer 单层自注意力的学习机制** (18)、**在线可学习性组合维度** (35、36) 的数学分析，为后续方法提供了更坚实的理论基座。  

---

## 2 代表性工作细分解读  

下面按主题组织，对每篇论文的 **核心贡献**、**方法亮点**、**实验场景** 进行逐条概括。为方便阅读，已将相同主题的工作先归类后单独列出差异。

### 2.1 自监督 / 多模态时间序列健康预测  
**[1] Personalized Prediction of Recurrent Stress Events Using Self‑Supervised Learning on Multimodal Time‑Series Data**  
- **任务**：基于可穿戴设备的生理信号预测个体的应激复发。  
- **方法**：在每位受试者的多模态时间序列上先进行 **Self‑Supervised Learning (SSL)** 预训练，以捕获其生理基线；随后利用极少 (<5%) 的标注进行 **微调**。  
- **实验**：在公开 **WESAD** 数据集上验证，SSL 预训练的模型相比未使用 SSL 的模型在同等标注量下表现更好。  
- **意义**：展示了 **个性化、少标注** 的健康事件预测范式，可推广至其他生理或环境多模态事件。

### 2.2 跨域模型压缩与知识蒸馏  
**[2] Distilling Universal and Joint Knowledge for Cross‑Domain Model Compression on Time Series Data**  
- **任务**：在资源受限设备上部署时间序列模型，且训练/部署时存在 **domain shift**。  
- **方法**：提出 **UNI‑KD** 框架，分别通过 **特征层 discriminator**（对齐 teacher 与 student 的特征）和 **数据层 discriminator**（挑选跨域共享样本）实现 **universally transferable** 与 **joint logits** 的蒸馏。  
- **实验**：四个时间序列数据集上相比 SOTA 跨域压缩方法显著提升压缩后模型性能。  

**[6] Distilled Pruning: Using Synthetic Data to Win the Lottery**  
- **任务**：利用 **数据蒸馏**（distilled datasets）加速 **Lottery Ticket** 稀疏子网络的发现。  
- **方法**：先用蒸馏数据生成关键模式，再在此上进行 **Iterative Magnitude Pruning** 的替代流程，实现 **5×** 更快的稀疏网络搜索，且在 CIFAR‑10 上保持相当稀疏度与精度。  
- **意义**：把 **数据层面的压缩**（蒸馏）与 **结构层面的剪枝** 有机结合，为模型压缩提供了新思路。

### 2.3 算法稳定性与泛化理论  
**[3] Stability and Generalization of Stochastic Compositional Gradient Descent Algorithms**  
- **任务**：对 **Stochastic Compositional Optimization (SCO)**（如 RL、AUC 最大化、元学习）算法的 **泛化** 进行理论分析。  
- **贡献**：定义 **compositional uniform stability**，并证明两类主流算法 **SCGD** 与 **SCSC** 同时满足此稳定性，从而推导出 **维度无关的 excess risk bounds**。  
- **创新**：首次给出 **SCO** 级别的稳定性‑泛化关系，为此类嵌套期望优化提供理论保障。

### 2.4 日志与系统异常检测  
**[4] CSCLog: A Component Subsequence Correlation‑Aware Log Anomaly Detection Method**  
- **任务**：从系统日志中检测异常，克服仅关注序列依赖的局限。  
- **方法**：先基于 **component** 将日志划分为子序列，用 **LSTM** 捕获子序列内部时序，用 **Implicit Correlation Encoder** 与 **GCN** 捕捉子序列间的隐式相关，最后通过 **attention** 融合。  
- **实验**：四个公开日志数据集上 Macro F1 提升 **7.41%**（相对最佳基线）。  

**[31] DyEdgeGAT: Dynamic Edge via Graph Attention for Early Fault Detection in IIoT Systems**  
- **任务**：在工业物联网中实现 **早期** 故障检测，关注时空关系的动态演变。  
- **方法**：引入 **动态边** 机制的 **Graph Attention Network**，在图推断阶段随时间更新边权；并将 **运行工况上下文** 作为节点特征的额外输入。  
- **实验**：在合成数据及大型真实多相流测试平台上，尤其在 **低严重度早期故障** 场景显著优于基线。  

### 2.5 联邦学习、隐私 & 细粒度“忘记”  
**[5] Class‑wise Federated Unlearning: Harnessing Active Forgetting with Teacher‑Student Memory Generation**  
- **任务**：在 **Federated Learning** 环境中实现 **精细化（类级）** 的模型忘记。  
- **创新**：通过 **Teacher‑Student** 记忆生成机制产生新记忆覆盖旧记忆；再结合 **弹性权重巩固 (EWC)** 缓解对非目标类的灾难性遗忘。  
- **实验**：在多数据集上验证了对 **后门攻击** 的完整消除效果，且计算/存储开销均低于现有方法。  

**[15] Incentive Allocation in Vertical Federated Learning Based on Bankruptcy Problem**  
- **任务**：在 **Vertical Federated Learning (VFL)** 中为 **被动方** 分配公平激励。  
- **方法**：将激励分配建模为 **Bankruptcy Game**，采用 **Talmudic division rule**（解为 **Nucleolus**）实现公平、稳定的分配。  
- **实验**：在合成与真实数据上展示相较 **Shapley** 计算更高效且同样公平。  

### 2.6 梯度稀疏化与稀疏正则的光滑优化  
**[14] DEFT: Exploiting Gradient Norm Difference between Model Layers for Scalable Gradient Sparsification**  
- **任务**：在 **分布式训练** 中降低梯度通信开销。  
- **核心**：通过 **层梯度范数差异** 分配不同数量的梯度采样给各工作节点，使用 **bin‑packing** 保证负载均衡；每个 worker 仅在 **非交叉** 的梯度子集上做稀疏选择。  
- **结果**：在多机实验中显著提升梯度选择速度，同时保持收敛性能。  

**[17] Smoothing the Edges: Smooth Optimization for Sparse Regularization using Hadamard Overparametrization**  
- **任务**：统一的、可微的 **稀疏正则** 优化框架。  
- **技巧**：对待稀疏参数进行 **Hadamard 乘积** 的 over‑parameterization，将 **非光滑稀疏约束** 转为 **光滑 surrogate**，并证明全局/局部极小点保持等价。  
- **实验**：验证了在高维回归、稀疏神经网络等任务上与专用稀疏求解器相当甚至更好。  

### 2.7 小模型算术学习 & LLM 与图学习  
**[8] Teaching Arithmetic to Small Transformers**  
- **任务**：在 **未预训练、规模较小** 的 Transformer 中学习基本算术（加、乘、开方）。  
- **发现**：  
  - 数据格式对算术学习至关，简单的 **formatting** 改动可产生 **sharp phase transitions**。  
  - 使用 **Chain‑of‑Thought**（中间步骤）数据显著提升精度、样本复杂度与收敛速度。  
  - 对 **few‑shot prompting**、预训练与模型规模的交互也被系统性分析。  
- **意义**：提供了 **高质量指令式数据** 的设计
