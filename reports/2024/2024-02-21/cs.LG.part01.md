# 2024-02-21 · cs.LG · Part 1/1

> 论文数：82 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑02‑21 cs.LG 论文每日研报  
（共 82 篇）

## 📋 目录
1. 【热点方向总览】本日研究的主流主题  
2. 【压缩与高效推理】模型体积、推理速度与资源占用的最新进展  
3. 【子模信息度量 & 主动学习】利用 Submodular Mutual Information（SMI）提升数据选择与标注效率  
4. 【大语言模型（LLM）安全】数据投毒、后门与防御新方法  
5. 【并行解码 & 采样加速】提升 LLM 推理吞吐的创新框架  
6. 【Transformer 理论与高效变体】自注意力的数学等价、线性 Transformer 与高效 Transformer 的局限性  
7. 【激活稀疏性】在 LLM 中引入 ReLU‑style 稀疏激活的实用方案  
8. 【图神经网络（GNN）与异构图】结构化建模、鲁棒防御、持续学习的最新方法  
9. 【半监督学习、长尾分布 & 真实世界预测】从 EV 充电负荷到金融时间序列的概率建模  
10. 【机器学习安全、稳健性与纠错】MAB、协同学习、纠正性机器“忘记”  
11. 【隐私与差分隐私】线性回归的私有梯度下降新界限  
12. 【数据质量与可信 AI】医学数据质量评估框架 METRIC  
13. 【超参数优化与边缘 AI】FlexHB、MatchNAS 等自动化端侧部署技术  
14. 【神经网络结构新探索】稀疏 Hopfield、Neural Collapse、Algorithmic Reasoning 等  
15. 【生成模型与离线策略学习】深度生成模型在离线 RL/IL 中的系统综述  
16. 【时间序列、控制与物理约束】从气候模型到机器人控制的基于物理的学习  
17. 【可解释性与评估】Spot Check Equivalence、Explainable GNN、CloudNine 等  
18. 【其他值得关注的创新】如 GAN 下采样、混合精度量化、模型不确定性等  
19. 【结论与趋势展望】

---

## 1️⃣ 热点方向总览
| 方向 | 代表性论文 | 关键技术点 |
|------|------------|-----------|
| **模型压缩 & 高效推理** | PaCKD、ProPD、ProSparse、APTQ、FinGPT‑HPC、NeuroFlux、FlexHB、MatchNAS | Pattern‑Clustered Knowledge Distillation、动态 token‑tree 剪枝、激活稀疏正则、注意力感知混合精度、低秩线性层、局部自适应学习 |
| **子模信息度量 & 主动学习** | Submodular Mutual Information 相关（SMI）系列、STENCIL、Spot Check Equivalence、Inductive Graph Alignment Prompt | SMI 理论界限、弱监督+冷启动、等价度量统一、光谱 Prompt 桥接 |
| **LLM 安全** | Learning to Poison LLMs、Coercing LLMs to do and reveal (almost) anything、Stealthy Attacks on MAB、Corrective Machine Unlearning | Gradient‑Guided Backdoor Trigger Learning、语义诱骗、隐蔽奖励投毒、纠正性未学习 |
| **并行/加速解码** | ProPD、Recursive Speculative Decoding、Do Efficient Transformers Really Save Computation? | 动态 token‑tree 修剪、无放回抽样构建草稿树、DP 表达能力分析 |
| **Transformer 理论** | From Self‑Attention to Markov Models、Linear Transformers are Versatile In‑Context Learners、Do Efficient Transformers Really Save Computation?、AlgoFormer | Self‑Attention ↔ 条件马尔可夫链、线性 Transformer 进行隐式梯度下降、算法式 Transformer 框架 |
| **激活稀疏性** | ProSparse | ReLU 逐层稀疏正则、阶段性稀疏因子 |
| **异构 GNN** | HetTree、UniGraph、VN Network、NoisyGNN、AttackGNN、DSLR、IGAP | 语义树、文本属性图基础模型、虚拟邻居、噪声注入防御、红队攻击、覆盖多样性与结构学习、光谱 Prompt |
| **半监督 & 长尾** | SimPro、DiffPLF、AI‑Powered Load Forecasting、FinGPT‑HPC、E2USD | 概率框架、条件扩散、任务感知微调、FFT‑压缩的流式检测 |
| **稳健性与纠错** | Stealthy Attacks on MAB、On the Conflict of Robustness and Learning in CML、Corrective Machine Unlearning | 隐蔽奖励投毒、鲁棒聚合冲突、纠正性删除 |
| **差分隐私** | Private Gradient Descent for Linear Regression | 分布分析、线性样本复杂度、实例特定不确定性估计 |
| **数据质量/可信 AI** | METRIC‑framework | 15 维度医学数据质量评估 |
| **超参数优化 / 边缘 AI** | FlexHB、MatchNAS | 多级 Successive Halving 细粒度保真、自动化硬件感知网络搜索 |
| **结构化网络探索** | Sparse and Structured Hopfield Networks、Average Gradient Outer Product as a mechanism for Deep Neural Collapse、Reasoning Algorithmically in GNNs、AlgoFormer | 稀疏 Hopfield‑Fenchel‑Young 能量、AGOP 引发的 Neural Collapse、神经算法推理 |
| **生成模型 & 离线策略学习** | Deep Generative Models for Offline Policy Learning (Survey) | VAE / GAN / Flow / Transformer / Diffusion 在离线 RL/IL 中的系统化整理 |
| **时间序列 & 物理约束** | DiffPLF、Motion Code、E2USD、A Temporal Stochastic Bias Correction、NeuroFlux、CloudNine、FLD、Stability‑Aware Training of MLFF | 条件扩散、连续时间随机过程、FFT‑压缩、注意力‑驱动 BC、自动微分 MD 估计 |
| **可解释性** | Spot Check Equivalence、Opening the Black‑Box (Explainable AI in Remote Sensing)、DeiSAM、CloudNine、Explainable Transformer for Phishing | 同质化度量、XAI 评估框架、逻辑推理式分割、图神经可解释性 |
| **其他** | APTQ、FinGPT‑HPC、Finite‑Precision Quantization、GAN 下采样、Neural Collapse、Learning to Poison LLMs、Coercing LLMs | 量化、低秩、混合精度、下采样、模型攻击/防御 |

> **总体趋势**：  
> 1) **压缩与高效推理** 成为硬件受限场景（边缘/移动、GPU 显存）首要需求，知识蒸馏、激活稀疏、低秩分解、混合精度等手段在同一篇论文中多次组合出现。  
> 2) **安全与鲁棒** 关注点从“对抗样本”扩展到“数据投毒后修复”“撤回学习”以及“协同学习的聚合冲突”。  
> 3) **子模信息度量** 与 **主动学习** 正在形成统一理论（SMI）与实践（STENCIL、Spot Check Equivalence）两条线。  
> 4) **Transformer 解释** 越来越多数学化（Markov、DP、梯度下降视角），说明社区正从“经验好用”向“可解释可证明”转型。  
> 5) **跨模态/图‑语言桥接**（UniGraph、VN Network）尝试用文本统一不同图结构，开启“图基础模型”新篇章。  

---

## 2️⃣ 压缩与高效推理

| 论文 | 关键贡献 | 方法亮点 | 实验/指标 |
|------|----------|----------|-----------|
| **PaCKD** (Pattern‑Clustered Knowledge Distillation) | 首次将 **记忆访问预测**（MAP）任务的**模式聚类**与知识蒸馏结合，实现 **>500×** 参数压缩，仅 1.92% F1 下降。 | 1️⃣ 对原始访问序列进行模式聚类；2️⃣ 为每个聚类训练专属大教师模型；3️⃣ 用所有教师知识蒸馏到单一轻量学生。 | 5.406M → 10k 参数；F1 0.4626 → 0.4538；比普通 KD 提升 8.70%。 |
| **ProPD** (Dynamic Token Tree Pruning and Generation) | 通过 **动态 token‑tree 剪枝** 与 **实时树生成** 实现 LLM 并行解码 **1.1‑3.2×** 加速。 | ① 早期剪枝剔除低概率分支；② 动态调节树宽度平衡验证计算；③ 兼容不同 batch、序列长度。 | 在 Medusa‑style 基准上，所有公开 LLM 皆显著提升；详细加速随 batch 大小和任务变化呈线性。 |
| **ProSparse** | 在 LLM 中通过 **ReLU 替换 + 正弦曲线稀疏正则** 达到 **≈89% 激活稀疏度**，同时保持与原 Swish‑激活模型相近的性能。 | 稀疏因子随训练阶段采用 **多阶段 sine 曲线** 平滑提升，避免激活分布剧变。 | LLaMA2‑7B/13B、MiniCPM‑1B 稀疏度分别 89.32% / 88.80% / 87.89%；推理速率提升 **最高 4.52×**。 |
| **APTQ** (Attention‑aware Post‑Training Mixed‑Precision Quantization) | 首次在 **注意力层输出** 上加入二阶 **Hessian‑trace 敏感度**，实现 **3.8‑bit** 混合精度，保持 **68‑70%** 零样本准确率。 | ① 全模型二阶信息 + 注意力输出非线性影响；② 直接后训练量化，无额外微调。 | 在 LLaMA‑7B/13B 上，以 4 bit 平均位宽实现 5.22 perplexity（接近全精度）。 |
| **FinGPT‑HPC** | 通过 **低秩双层线性层** + 8‑/4‑bit 量化，将 LLM 参数压缩 **2.64×**，预训练加速 **1.3×**，显存减至 **0.59 GB**，实现 **手机端推理**。 | ① 用两层窄线性层取代单层宽线性层；② 低秩重构 + 低位量化。 | 在金融任务上 finetune 提升 **6.3%（通用）/24%（金融）**，显存降低 **6.3×**。 |
| **FlexHB** | 在 **多保真度 Bayesian Optimisation** 中引入 **Fine‑grained Fidelity** 与 **FlexBand**（自适应 Successive Halving）实现 **6.9‑11.1×** 加速。 | ① 细粒度资源分配；② 动态 SH bracket 与全局排名；③ 与 BO 紧耦合。 | 多个 HPO 基准（CNN/LSTM/Transformer）相较 MFES‑HB / BOHB 均显著领先。 |
| **MatchNAS** | 自动化 **云→端模型移植**：在**标记稀疏**情境下，同时优化 **大网络族**（带标签+无标签）并搜索硬件‑感知子模型。 | ① 统一多任务大网络；② 使用 **无标签数据** 辅助学习；③ 自动 NAS 选取适配硬件的子网。 | 在移动端多硬件平台（Android、iOS、嵌入式）均达到同等或更好精度，搜索时间显著缩短。 |
| **NeuroFlux** | 通过 **自适应局部学习**（每块配备可变滤波数的辅助网络）以及 **块级自适应 batch size**，在显存受限环境下实现 **2.3‑6.1×** 训练加速并将参数量削减 **10.9‑29.4×**。 | ① 动态 auxiliary network 降低激活存储；② 局部学习打断跨层依赖；③ 只对已训练块缓存激活。 | 在 ResNet、MobileNet、EfficientNet 等多模型上均验证。 |

**综合解读**  
- **压缩思路多元化**：从 **模式聚类+蒸馏**（PaCKD）到 **激活稀疏 + 正则**（ProSparse），再到 **低秩线性 + 量化**（FinGPT‑HPC、APTQ），显示出社区对不同层次（结构、激活、权重）稀疏化的系统化探索。  
- **并行解码的“树”思路**已从 **静态 token‑tree**（Medusa）进化为 **动态剪枝 + 实时树生成**（ProPD）以及 **无放回抽样树**（Recursive Speculative Decoding），说明下一代 LLM 推理将更多采用 **自适应搜索空间** 而非单
