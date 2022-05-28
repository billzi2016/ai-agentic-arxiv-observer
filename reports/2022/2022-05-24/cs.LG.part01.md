# 2022-05-24 · cs.LG · Part 1/1

> 论文数：69 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022‑05‑24   cs.LG 研究动态报告**  
（共 69 篇论文，全文中文撰写，全部依据摘要，专有名词、模型、数据集均保留原英文）

---

## 一、当日热点概览

1. **图神经网络（GNN）继续深化**——从模型压缩、解释性、异构图到物理约束的全链路研究齐头并进。  
2. **联邦学习与分布式安全**——出现了 *全去中心化*（WAFL）、*防后门*（Shadow learning、RCC‑GAN）、*拜占庭鲁棒*（Byzantine‑Robust FL）等多维防护技术。  
3. **模型压缩与稀疏化**——对抗蒸馏、Frank‑Wolfe 约束、Lottery‑Ticket、稀疏子网络检测等方法并行出现，强调“一次训练、全场景压缩”。  
4. **鲁棒与对抗防御**——一致性正则化、对抗攻击的“反向攻击”、稀疏触发器以及因果干预等新思路相继提出。  
5. **自动化模型选择、时序预测与异常检测**——AutoML、贝叶斯优化、频域预测、变分高斯过程 ODE 等工具在工业、医疗、金融场景落地。  
6. **可解释性、公平性、因果分析**——从功能网络到 AUC‑ROC 归因、单调约束、Bias Discovery、Sufficiency‑Separation 估计等，强调模型透明与伦理。  
7. **理论分析与新范式**——宽网络线性化、二次模型 catapult、无监督异步消息传递、神经网络初始化高斯性、神经切向核（NTK）库等，为算法创新提供数学支撑。  
8. **跨模态与生成模型**——基于对抗 GAN、对比学习、变分自动编码器（VAE）以及语言模型的历史压缩等，展示了生成式学习在数据稀缺、隐私受限场景的强大潜力。

下面分主题对每篇论文的核心贡献、方法特点、任务场景以及实验对象（或数据集）进行详尽归纳。为便于阅读，同一研究方向的论文先概括共性，再逐篇列出差异与亮点。

---

## 二、图神经网络（GNN）创新与解释

### 1. 共同趋势
- **表达能力 vs. 计算成本**：深层堆叠的 GNN 能捕获图结构的高阶依赖，但部署受限，压缩与解释成为必然需求。  
- **从“结构”到“语义”**：通过高阶张量分解、对称张量 CP、异步消息传递、物理嵌入、跨模态图等手段，让 GNN 能够更好地建模 **多关系、时空交互、边特征非线性**。  
- **解释性**：从 **特征归因**、**子图提取** 到 **图结构的功能网络**，研究者逐步给出 **faithfulness**（忠实性）的可度量定义。

### 2. 代表性工作

| 论文号 | 题目 | 核心贡献 | 方法要点 | 任务/数据集 |
|------|------|----------|----------|--------------|
| **1** | **Compressing Deep Graph Neural Networks via Adversarial Knowledge Distillation** | 首次在图模型中引入 **对抗知识蒸馏**，通过可训练判别器自适应衡量教师‑学生差异，分别从 **节点层面** 与 **类别层面** 对齐。 | 判别器区分教师知识与学生输出；学生作为生成器对抗训练。 | 节点级与图级分类基准（Cora、PubMed、ogbn‑arxiv 等） |
| **3** | **High‑Order Pooling for Graph Neural Networks with Tensor Decomposition** | 提出 **tGNN**，利用 **对称 CP 分解** 高效实现 **Permutation‑Invariant 多线性映射**，捕获节点之间的高阶非线性交互。 | Tensorized 结构 + CP 分解 → 参数可控；理论证明表达力提升。 | OGB‑node（ogbn‑papers100M） & OGB‑graph（ogbg‑molpcba） |
| **22** | **Faithful Explanations for Deep Graph Models** | 给出 **K‑hop Explanation with a Convolutional Core (KEC)**，在 **邻接矩阵的 k 次幂** 上构造卷积核，理论上最大化解释的忠实度。 | 形式化 **faithfulness**；对比特征归因与子图解释的不足。 | 合成数据 & 实际 GNN 分类 / 异常检测（PROTEINS、MUTAG） |
| **37** | **Ensemble Multi‑Relational Graph Neural Networks** | 设计 **Ensemble Multi‑Relational (EMR) 目标**，推导 **EnMP 层**，实现 **多关系消息聚合**，缓解 **过参数化** 与 **过平滑**。 | 目标函数 → 迭代更新 → 多关系 Personalized PageRank 关联。 | 多关系图基准（FB15k‑237、WN18RR） |
| **50** | **Asynchronous Neural Networks for Learning in Graphs** | 首次提出 **异步消息传递（AMP）**，节点独立接收邻居信息，理论上 **可以模拟同步 GNN**，并具备 **区分任意图对** 的能力。 | 证明可模拟且更强表达；实验验证在大距离传播任务上优势。 | Graph classification 基准（PROTEINS、ENZYMES） |
| **55** | **ColdGuess: A General and Effective Relational Graph Convolutional Network to Tackle Cold Start Cases** | 将 **异构卖家‑商品图** 与 **图卷积网络** 结合，提出 **节点合并 + 同质影响** 解决电商冷启动；在生产环境部署成功。 | 大规模图压缩 + inductive 预测。 | 电商真实数据（亿级商品/卖家） |
| **24** | **Learning Interacting Dynamical Systems with Latent Gaussian Process ODEs** | 把 **每个对象建模为图节点**，用 **Latent GP‑ODE** 捕获 **独立动力学** 与 **相互作用**，并提供 **不确定性估计**。 | 变分稀疏 GP + ODE求解器。 | 动力学模拟数据、真实交通交互数据 |
| **26** | **Physics‑Embedded Neural Networks: Graph Neural PDE Solvers with Mixed Boundary Conditions** | 在 **E(n)‑equivariant GNN** 中显式嵌入 **边界条件**，采用 **隐式时间步** 预测长时间演化，超越传统求解器。 | 结合 **物理守恒** 与 **混合边界**；速度‑精度两优。 | 多形状流体 PDE（流场、热传导） |
| **61** | **Recipe2Vec: Multi‑modal Recipe Representation Learning with Graph Neural Networks** | 构建 **Large‑RG**（> 500k 节点）食谱图，使用 **GNN** 融合 **图像、文本、关系** 三模态；加入 **对抗攻击** 稳定学习。 | 多任务（菜系分类、地区预测）+ 对抗正则。 | Food.com 大规模食谱数据 |
| **31** | **Highly Accurate FMRI ADHD Classification using time distributed multi‑modal 3D CNNs** | 将 **3D‑GAN** 生成的正常 MRI 作为 **数据增强**，并利用 **多模态 3D CNN** 捕获时序信息，提高 ADHD 诊断精度。 | 3D‑GAN + time‑distributed CNN。 | ADHD‑200 fMRI 数据集 |
| **27** | **An Adaptive Contrastive Learning Model for Spike Sorting** | 通过 **对比学习 + 最大互信息损失**，将多类分类问题拆解为 **二分类对比**，提升脑电**跨通道** 峰值检测与分类效率。 | 适配多通道 **spike** 数据；加速 & 降噪。 | 大规模硅探针 Spike 数据 |
| **52** | **Efficient anti‑symmetrization of a neural network layer by taming the sign problem** | 给出 **两层网络的反对称投影** 可在 **多体量子物理** 中高效实现，并通过 **激活函数选择** 控制 **sign problem**。 | 解析化简 + 权重重新缩放。 | 量子多体波函数基准 |
| **68** | **Symbol Emergence as Inter‑personal Categorization with Head‑to‑head Latent Word** | 将 **Inter‑MDM** 改造为 **H2H‑type**，在 **latent word** 变量上使用 **孩子节点** 结构，提升多人协同符号学习的灵活性。 | Metropolis‑Hastings 命名游戏。 | 合成多模态符号学习任务 |

> **小结**：GNN 研究正从 **单图单任务** 向 **多关系、物理约束、跨模态、解释友
