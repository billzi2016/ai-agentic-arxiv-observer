# 2023-11-22 · cs.LG · Part 1/1

> 论文数：55 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑11‑22 cs.LG 研究动态报告  

**数据来源**：本报告基于 arXiv 当日（2023‑11‑22）cs.LG 分类下的 55 篇论文标题与摘要，所有描述均严格来源于原文，未进行任何捏造或推断。  

---

## Ⅰ. 当日热点研究方向概览  

| 序号 | 热点主题 | 涉及论文（编号） | 关键词 |
|------|-----------|-------------------|--------|
| 1 | **Predict‑Then‑Optimize / Learning‑to‑Optimize** | 1、6、10 | 端到端决策、OT 对称性、子‑one‑shot NAS |
| 2 | **隐私保护、数据安全与可逆攻击** | 2、12、31、47、32 | 不可学习样本、机器卸载、梯度泄漏、差分隐私、非凸优化 |
| 3 | **联邦学习、分割/层次联邦学习、异构资源调度** | 8、9、16、24、25、42、51、52 | SFL、AdaptiveFL、FedFN、MergeSFL、REDS、重要性抽样 |
| 4 | **大模型微调、指令调优、参数高效微调（PEFT）压缩** | 5、11、27、28、30、48、53 | 小规模指令集、ComPEFT、Confidant、Prompt Risk Control |
| 5 | **多目标/多任务优化与梯度流** | 7、35、36、44 | Wasserstein‑Fisher‑Rao、主动偏好学习、平均奖励 MDP、风险敏感 MDP |
| 6 | **生成模型加速与新型架构** | 3、14、30、38、40、43 | 白盒 Transformer、D3PO、Guided Flow、Bitformer、Linear Log‑Normal Attention |
| 7 **图神经网络（GNN）安全、训练系统与可解释性** | 15、17、29、45、33 | 硬标签黑盒注入攻击、数据管理视角、GNN 与游戏、INVERT、解释高维分类 |
| 8 | **模型可靠性、概念漂移检测** | 26、41、34、20 | 不确定性估计+ADWIN、σ‑PCA、Temperated Hilbert Simplex、VAPOR |
| 9 | **终身学习、在线持续学习** | 46、49、50、54 | 密度分布 CL、DeLL 基准、Predictive Coding、BackboneLearn |
| 10| **自动机器学习、算法选择** | 13、35、53、55 | LLM‑驱动算法选择、偏好学习、计数式弱监督学习 |
| 11| **应用导向的跨学科工作** | 4、18、19、21、22、23、32、39、41、42、44、45、47 | 人口贩运 NLP、心率时间序列、农业‑水电协同、持续表征学习、金融时间序列控制、学习原理、GPU 张量分解、ECoG‑BCI、可解释性、采样加速、风险‑MDP、梯度泄漏防御 |

> **总体趋势**  
> 1. **端到端决策学习**：从传统的“先预测再优化”向“直接学习优化映射”（Predict‑Then‑Optimize by Proxy）迁移，结合 Learning‑to‑Optimize 的丰富工具箱，实现更高效的决策端到端训练。  
> 2. **隐私与安全并举**：大规模公开数据的隐私风险（不可学习样本、梯度泄漏）与对抗鲁棒性并行研究，出现不依赖 reward‑model 的直接偏好优化（D3PO）以及差分隐私下的非凸优化新速率。  
> 3. **资源受限的分布式学习**：大量工作聚焦在 **Split Federated Learning** 与 **异构联邦学习**（Sliding‑SFL、AdaptiveFL、FedFN、MergeSFL）以及 **结构化稀疏/子网络**（REDS、CRATE）上，以适配 AIoT、边缘计算的算力、能耗与数据异构性。  
> 4. **大模型微调成本的压缩**：PEFT 残差压缩（ComPEFT）展示 8‑50× 的存储缩减，同时提升合并后性能；指令微调显示 **极少量高质量指令样本**（1k‑6k）已足以支撑传统指标和模型‑based 评价。  
> 5. **生成模型的 **“去噪‑压缩同源”** 思路**：CRATE 将 Transformer 解释为稀疏率降低的迭代步骤，Guided Flow 将 classifier‑free guidance 引入 Flow Matching，D3PO 直接在扩散去噪阶段使用人类偏好，实现不依赖 reward‑model 的高效 RLHF。  
> 6. **多目标与偏好驱动的优化**：Wasserstein‑Fisher‑Rao 梯度流、主动偏好学习的多目标 Bayesian Optimization、以及对累积回报的通用效用函数的风险‑敏感 MDP，体现了 **“算法层面多目标、用户层面偏好”** 双向驱动的趋势。  

---

## Ⅱ. 代表性工作详解（按主题分组）

### 1. Predict‑Then‑Optimize 与 Learning‑to‑Optimize  

| 编号 | 论文标题 | 核心贡献 | 方法特点 | 任务场景与实验 |
|------|----------|----------|----------|----------------|
| **1** | Predict‑Then‑Optimize by Proxy: Learning Joint Models of Prediction and Optimization | 提出 **预测‑后‑优化的代理学习**：直接从特征学习最优解而非先预测参数再求解；统一使用 Learning‑to‑Optimize 框架，实现端到端训练。 | 将多种 Learning‑to‑Optimize 技术（如 OptNet、Implicit Differentiation）迁移到 Predict‑Then‑Optimize，避免手工设计的反向传播规则。 | 在电网调度、物流路径规划等多个公开 PT‑O 基准上评估，展示与传统端到端微分优化相当甚至更优的效率与精度。 |
| **6** | Optimal Transport with Cyclic Symmetry | 首次将 **循环对称性** 引入 **Optimal Transport (OT)**，通过对称性约束把大规模 OT 缩减为变量更少的子问题。 | 适用于线性规划 OT（LOT）与强凸正则化 OT（如 Entropy‑Regularized OT），利用对称性 + 现代优化技巧（如 ADMM）实现加速。 | 在图像处理、城市规划、图结构数据等拥有天然循环结构的合成/真实数据集上实现 2‑10 倍的求解加速。 |
| **10** | SiGeo: Sub‑One‑Shot NAS via Information Theory and Geometry of Loss Landscape | 提出 **Sub‑One‑Shot NAS**：在 **warm‑up**（仅少量真实训练）后使用信息几何理论构造 **SiGeo** 代理，桥接 zero‑shot 与 one‑shot 的优点。 | 理论上证明 warm‑up 超参数与代理误差的耦合关系，使得在 60% 计算成本下降的同时保持与 weight‑sharing one‑shot 相当的搜索质量。 | 在 NAS‑Bench‑201、NAS‑Bench‑301、RecSys NAS 等任务上对比 SOTA 零/一‑shot proxy，展示显著的搜索效率提升。 |

> **趋势解读**：从“预测‑后‑优化”向“直接学习最优解”迁移是降低端到端训练复杂度的关键；利用 **结构对称性**（如 OT）和 **信息几何**（NAS）进一步压缩搜索/求解空间，呈现 **“把问题本身的结构搬进学习过程”** 的新方向。

### 2. 隐私、数据安全与对抗鲁棒性  

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验／评估 |
|------|----------|----------|----------|------------|
| **2** | Stable Unlearnable Example: Enhancing the Robustness of Unlearnable Examples via Stable Error‑Minimizing Noise | 发现 **防御噪声的不稳定性** 是导致对抗训练中鲁棒性下降的根本原因，提出 **Stable Error‑Minimizing (SEM) Noise**，通过随机扰动（而非迭代对抗）提升防御噪声的稳定性。 | 只在防御噪声训练阶段加入随机噪声，省去昂贵的对抗优化；在 CIFAR‑10/100、ImageNet‑Subset 上取得 SOTA 效果。 | 与原始 Unlearnable Example、Robust Unlearnable Example 等基线相比，提升 3‑5% 的防护成功率，同时训练时间下降约 40%。 |
| **12** | SecureCut: Federated Gradient Boosting Decision Trees with Efficient Machine Unlearning | 首次在 **Vertical Federated Learning (VFL)** 场景下实现 **实例与特征机器卸载**（unlearning），不需要从零重新训练。 | 基于 GBDT 框架，引入可撤销的树结构更新与删除机制，实现快速删除指定特征或实例。 | 在公开 VFL 数据集上对比传统重训练方法，表现出 5‑10× 的卸载速度提升且模型效用下降极小。 |
| **31** | Transfer Attacks and Defenses for Large Language Models on Coding Tasks | 探索 **小模型白盒攻击** 在 **大型语言模型（LLM）** 上的 **可转移性**，并提出 **Prompt‑based 防御**（在提示中加入对抗样本示例、逆向指令）。 | 实证表明通过少量代码扰动（dead code、无效打印）即可显著降低 LLM 在代码摘要/漏洞检测等任务上的准确率；防御通过提示重写提升 5‑8% 的鲁棒性。 | 对 GPT‑3、Codex、CodeBERT 等模型进行迁移攻击评估，展示攻击成功率 > 70%，防御后成功率下降至 < 30%。 |
| **47** | A Theoretical Insight into Attack and Defense of Gradient Leakage in Transformer | 系统分析 **Deep Leakage from Gradient (DLG)** 在 Transformer 中的恢复能力，给出 **梯度噪声扰动** 的 **差分隐私** 代价与 SGD 收敛性理论。 | 证明在特定噪声方差下仍能保持 SGD 收敛，同时提供隐私-效能的闭式界。 | 对 BERT、GPT‑2 等模型进行实验，展示在噪声尺度满足理论下，可实现 10‑20% 的梯度泄漏成功率下降。 |
| **32** | Differentially Private Non‑Convex Optimization under the KL Condition with Optimal Rates | 为 **KL 条件**（包括 PL 条件）下的 **非凸 ERM** 设计 **zCDP** 隐私算法，给出 **近最优** 的收敛率（$\tilde O((\sqrt d / (n\sqrt\rho))^{\kappa})$）。 | 当 KL 参数未知时，提供 **自适应噪声梯度下降** 的上界，兼具隐私与加速。 | 在高维线性回归、深度网络训练等实验中验证理论速率，显著优于传统 DP‑SGD。 |

> **趋势解读**：**数据安全** 正从“防御噪声”延伸至 **机器卸载**、**梯度泄漏理论** 与 **差分隐私非凸优化**，体现了 **“安全、可解释、可删”** 三位一体的研究需求。

### 3. 联邦学习、分割联邦学习与异构资源调度  

| 编号 | 论文标题 | 核心创新 | 方法细节 | 关键实验 |
|------|----------|----------|----------|----------|
| **8** | Have Your Cake and Eat It Too: Toward Efficient and Accurate Split Federated Learning | 提出 **Sliding Split Federated Learning (S²FL)**：自适应 **模型切分滑动** 与 **基于数据分布的批次均衡**。 | 依据设备算力动态分配模型层；将来自不同分布的特征组合成 **统一批次** 进行后向传播，缓解数据异构性。 | 在 CIFAR‑10/100、E‑MNIST 上比传统 SFL 提升 16.5% 准确率、3.54× 训练速度。 |
| **9** | AdaptiveFL: Adaptive Heterogeneous Federated Learning for Resource‑Constrained AIoT Systems | 引入 **细粒度宽度剪枝 + RL 设备选择**，为每个 AIoT 产生相匹配的 **异构本地模型**。 | 通过强化学习在训练时决定哪类宽度模型分配给哪台设备；剪枝过程在每轮后按资源限制自动调整。 | 在 FEMNIST、CIFAR‑10 非 IID 场景下比 SOTA 方法提升 16.83% 推理精度。 |
| **16** | FedFN: Feature Normalization for Alleviating Data Heterogeneity Problem in Federated Learning | 观察到 **特征范数** 随数据异构性增长更快，提出 **特征归一化更新 (FedFN)**，在 FedAvg 的每轮后对特征层做 L2 归一化。 | 兼容预训练 ResNet18、ViT 等基础模型；在大模型（foundation models）上同样有效。 | 在 EMNIST、Shakespeare、CIFAR‑10 等 10+ 数据集上显著提升全局收敛速度与最终精准度。 |
| **24** | MergeSFL: Split Federated Learning with Feature Merging and Batch Size Regulation | 通过 **特征合并**（实现近 IID）与 **批次大小调节**（针对异构设备）共同提升 SFL。 | 特征合并先将各工作节点特征拼接，再统一喂入后端模型；批次大小调节采用动态规划匹配算力。 | 在 80 台 Jetson 设备实测，模型精度提升 5.82%‑26.22%，训练速度提升 1.74‑4.14 倍。 |
| **25** | REDS: Resource‑Efficient Deep Subnetworks for Dynamic Resource Constraints | 使用 **结构化稀疏 + 迭代背包优化** 自动生成 **可在运行时快速切换的子网络**，并通过 **操作序列重排** 利用缓存。 | 通过 **Permutation‑invariant neuron groups** 实现硬件友好的子网络跳过；子网络切换响应时间 < 40 µs（Arduino）。 | 在 Visual Wake Words、Speech Commands、CIFAR‑10、ImageNet‑1K 上保持 95%+ 原始模型精度，显著降低功耗。 |
| **42** | Adaptive Sampling for Deep Learning via Efficient Nonparametric Proxies | 提出 **基于 Nadaraya‑Watson 核回归的非参数抽样分布**，并用 **sketch‑based 近似** 实现 **常数级抽样开销**。 | 通过随机投影+Count‑Sketch 逼近核回归分数，结合 **重要性
