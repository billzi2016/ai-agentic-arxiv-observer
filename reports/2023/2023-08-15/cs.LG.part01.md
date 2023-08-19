# 2023-08-15 · cs.LG · Part 1/1

> 论文数：35 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑08‑15 cs.LG 当日研究动态报告  

**报告目标**  
- 依据 35 篇论文的标题与摘要，完整呈现每篇工作的核心贡献、使用的方法、实验场景与主要结果。  
- 按研究主题进行归类，先概括同一方向的共性趋势，再逐篇点出差异与亮点。  
- 用通俗语言解释技术要点，帮助非专业读者理解。  
- 保留所有专有名词、模型、数据集、方法的英文原文（不翻译），确保信息真实、完整。  

---  

## 一、热点方向概览  

| 方向 | 代表性论文（编号） | 关键技术 | 应用/实验领域 |
|------|-------------------|----------|----------------|
| **大语言模型（LLM）与生成式模型的任务扩展** | 1、10、11、12 | Prompt‑engineering、Extractors、Gradient‑based PTQ、Selective Synaptic Dampening | HPC 程序分析、Transformer 加速、模型压缩、机器忘却 |
| **模型压缩‑高效推理** | 9、10、11 | Ternary SVD、Extractors、Gradient‑based PTQ | ConvNext、BERT、OPT、ViT 等大模型 |
| **鲁棒性与安全（对抗攻击、数据中毒）** | 4、21、29 | Differential Privacy + Sampled Gaussian、Partial Graph Attack、Adversarial Optimism | 训练数据投毒、图神经网络、贷款决策公平性 |
| **图神经网络（GNN）及其新任务** | 16、21、24、32 | LCPool/LCUnpool、Partial Attack, TGN, Knowledge‑aware Multi‑Faceted | 异常检测、贸易额预测、零样本节点分类 |
| **联邦学习与分布式在线学习** | 14、17、28、30 | 嵌套模型 (NeFL)、Transient Cost of Learning, Multi‑agent Bandit lower bounds, Consistent Oracle | 移动端协同训练、队列系统学习、分布式带约束的在线学习 |
| **自动化特征工程/AutoML** | 3、25、34 | Correlation‑based pooling (FeatGeNN)、Tabular基准、自然启发式特征选择 | Tabular 数据分类、时间序列基准、教育数据分析 |
| **知识蒸馏 / 模块化学习** | 2、13、15 | 传统 SINR 优化→NN、Domain‑Aware Fine‑Tuning、Mutual‑Information maximization | 无线通信系统、跨域迁移、局部学习框架 |
| **半监督学习与缺失标签** | 5 | Multiple Imputation + De‑biased Imputation (SSL‑DI) | MAR/MCAR/MNAR 场景的分类任务 |
| **强化学习在工业/医疗设计中的应用** | 7、18、22 | Multi‑modal GAIL、深度RL综述、Dyadic RL | 游戏角色生成、化工流程、移动健康干预 |
| **物理信息神经网络（PINN）** | 27、33 | 重力‑信息 PINN (GRINN)、Gaussian‑process+Physics‑informed (桥梁荷载) | 天体流体、桥梁动力荷载重建 |
| **领域专用深度学习** | 8、19、35 | MLP‑基于遮挡时间预测、混合模型 + 放电松弛曲线、LSTM‑Autoencoder + 合成数据 | 住宅日照评估、锂电池老化、网络欺凌检测 |
| **方法学、可复现性与挑战赛** | 20、26 | REFORMS 报告标准、正则表达式推断 (REI) 挑战 | 学术规范、程序/语言建模新基准 |
| **统计/理论学习** | 6、23、31 | 在线‑to‑批高概率风险界、情感嵌入跨模态、动态GNN 处理延迟反馈 | 分布估计、情感分析、广告转化率预测 |

> **总体趋势**  
1. **LLM 与生成式模型正从语言任务向系统分析、压缩、以及安全检测等跨域应用扩展**（论文 1、10、11、12）。  
2. **模型压缩技术趋向离散化（TSVD）与自适应量化，以在保持精度的前提实现显著推理加速**（9、10、11）。  
3. **对抗防御从经验性防御转向​“可认证”(Certified) 机制，结合差分隐私提供可证明的鲁棒性**（4、21、29）。  
4. **GNN 研究正从节点分类拓展至** **边回归、异常检测、零样本学习**，并注重可解释且无参数的池化方法**（16、24、32）。  
5. **联邦学习与在线学习的系统异构、延迟反馈、以及理论下界正成为关注焦点**（14、17、28、30）。  
6. **AutoFE 与轻量化特征抽取更强调对表格数据结构的适配，出现基于相关性的池化等新思路**（3、25、34）。  

下面进入**细分章节**，逐篇阐述每篇论文的贡献与实验细节。

---  

## 二、细分方向与论文解析  

### 1️⃣ 大语言模型（LLM）与生成式模型在新任务中的应用  

| 编号 | 论文标题 | 核心贡献 | 方法要点 | 实验/结果 |
|------|----------|----------|----------|-----------|
| **[1]** | **Data Race Detection Using Large Language Models** | 首次将 LLM 用于并行程序的数据竞争检测，构建专属数据集 **DRB‑ML** 并评估多种 LLM（包括开放源模型）在检测竞争对的可行性。 | 通过 **Prompt Engineering** 把程序源码转化为自然语言描述，再使用 **Fine‑tuning** 在 DRB‑ML 上学习细粒度标签（竞争对、变量、行号、读/写信息）。 | 实验表明 LLM 能发现多数竞争，但在提供完整变量对信息上仍不及传统工具；强调 LLM 为“可行的备选方案”。 |
| **[10]** | **Attention Is Not All You Need Anymore** | 提出 **Extractors** 系列（SHE、HE、WE、ME）作为 **Self‑Attention** 的直接替代，兼顾性能与计算/内存效率。 | 设计四种 **Extractors**：从“超高性能”(SHE)到“极简”(ME)，在结构上去除注意力矩阵，仅保留更短路径的线性变换。 | 在多个 NLP 与 CV 基准上，SHE 超越原始 Transformer，HE/WE/ME 在保持或轻微提升精度的同时显著降低 FLOPs 与显存。 |
| **[11]** | **Gradient‑Based Post‑Training Quantization: Challenging the Status Quo** | 细致分析 **GPTQ**（Gradient‑based PTQ）中的关键设计，提供 **Best‑Practice** 指南并提出 **Importance‑based Mixed‑Precision** 方案。 | 通过 **梯度优化** 学习每层的四舍五入方式；实验对 **Loss**、**自由度**、**非均匀量化** 等因素进行消融；提出 **重要性驱动的混合精度**（对重要权重更高比特）。 | 在 ViT‑B/4‑bit 量化上提升 **+6.819** 点；对多种 SOTA GPTQ 方法均有显著改进，展示了在 LLM 规模量化中的可行性。 |
| **[12]** | **Fast Machine Unlearning Without Retraining Through Selective Synaptic Dampening** | 首次提出 **SSD**（Selective Synaptic Dampening），实现 **无再训练** 的机器“忘记”，仅依赖 **Fisher 信息矩阵** 计算重要参数。 | 两步：① 用 Fisher 矩阵找对待忘记数据极为重要的参数；② 按相对重要度**衰减**这些参数。 | 在 ResNet‑18 与 Vision Transformer 上对比多种现有忘记方法，SSD 在保留原模型性能的同时，计算成本仅为再训练的 **1/10** 左右。 |

> **非专业解释**  
- **LLM** 本质是能够把代码当作文字来理解的“大脑”。在[1]中，把并行程序的代码转成自然语言让模型判断哪些行会产生竞争。  
- **Extractors** 其实是把 Transformer 中最耗时的“注意力”环节换成更简单的算子，让模型跑得更快却不掉分。  
- **GPTQ** 通过梯度学习把每个权重的四舍五入方式调得更聪明，类似于在量化前先“微调”。  
- **SSD** 用统计学的 Fisher 信息找出哪些权重对要忘记的数据最关键，然后轻轻削弱它们，达到“忘记”而不必重新训练整个网络。

---  

### 2️⃣ 模型压缩与高效推理  

| 编号 | 论文标题 | 核心贡献 | 方法要点 | 实验/结果 |
|------|----------|----------|----------|-----------|
| **[9]** | **Ternary Singular Value Decomposition as a Better Parameterized Form in Linear Mapping** | **TSVD** 将 SVD 的 **U、V** 矩阵限定为 **{-1,0,+1}**（三值），实现乘法 → 加法的计算替换，显著降低硬件成本。 | 提出 **直接转移**（Post‑Training Quantization）与 **训练感知**（Quantization‑Aware Training）两套算法；理论上证明收敛性。 | 在 ConvNext、Swim、BERT、OPT 等基准上，压缩率达到 **>80%**，且在 CIFAR‑10/100、GLUE 等任务上精度下降 ≤ 1%。 |
| **[10]**（已在 LLM 小节出现） | **Attention Is Not All You Need Anymore** | 同上，提供替代 Self‑Attention 的 **Extractors**，兼具高效推理。 | 同上 | 同上 |
| **[11]**（已在 LLM 小节出现） | **Gradient‑Based PTQ** | 同上，提供高质量**后训练量化**，在保持精度的同时大幅降低位宽。 | 同上 | 同上 |

> **非专业解释**  
- **TSVD** 把矩阵分解中的实数矩阵强行变成只有 **-1、0、+1** 三种取值，这样在硬件上加法比乘法更快、更省电。  
- **Extractors** 与 **GPTQ** 都是让模型跑得更快、更省显存，但思路不同：前者改模型结构，后者改权重量化方式。

---  

### 3️⃣ 鲁棒性、对抗攻击与公平性  

| 编号 | 论文标题 | 核心贡献 | 方法要点 | 实验/结果 |
|------|----------|----------|----------|-----------|
| **[4]** | **Enhancing the Antidote: Improved Pointwise Certifications against Poisoning Attacks** | 通过 **差分隐私 + Sampled Gaussian Mechanism** 为每个测试样本提供 **点式认证**（在有限数量被投毒的训练样本下的鲁棒保证），认证半径是以前的 **2 倍**。 | 将 DP 的噪声注入训练过程，利用高斯采样来估计最坏情况；证明预测不随 ≤ k 条被投毒样本而变化。 | 在 CIFAR‑10、SVHN 等数据集上，认证范围提升 > 100%，且模型精度基本保持。 |
| **[21]** | **Simple and Efficient Partial Graph Adversarial Attack: A New Perspective** | 首创 **Partial Graph Attack (PGA)**：只针对 **易受攻击的节点** 投放资源，提出 **层级目标选择** 与 **成本效益锚点** 策略。 | 1）层级选择：先评估每个节点的鲁棒度；2）锚点挑选：挑选对攻击最有“杠杆”作用的节点；3）迭代贪心攻击。 | 在 Cora、PubMed、Ogbn‑Arxiv 等图数据上，攻击成功率提升 15‑30%，且计算成本降低约 40%。 |
| **[29]** | **Unbiased Decisions Reduce Regret: Adversarial Domain Adaptation for the Bank Loan Problem** | 提出 **AdOpt**（Adversarial Optimism），在 **二元贷款批准** 场景中使用 **对抗域适应** 消除因只观察正例（批准后才知道是否违约）产生的数据偏差。 | 通过生成 **无偏表示**（adversarially align accepted与全体数据分布），并在此基础上进行分类；同时加入 **乐观探索** 机制。 | 在多个公开信用数据集（e.g., UCI Credit Card）上，误接受率下降 12%，整体召回率提升 8%；实验显示公平性指标（Demographic Parity）也有所改善。 |

> **非专业解释**  
- **点式认证** 类似于给每个预测装上“保险”，只要攻击者改动的训练样本不超过一定数量，模型的输出就不会改变。  
- **Partial Graph Attack** 把攻击资源集中在“容易被撬动的门”，而不浪费在“铁门”。  
- **AdOpt** 用对抗学习让模型学习到“所有人都在这里”的特征，而不是只看已经批准的人的数据，从而避免“自我强化的偏差”。  

---  

### 4️⃣ 图神经网络（GNN）新任务与模块化  

| 编号 | 论文标题 | 核
