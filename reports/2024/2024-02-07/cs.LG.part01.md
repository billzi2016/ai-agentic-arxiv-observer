# 2024-02-07 · cs.LG · Part 1/1

> 论文数：94 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑02‑07 **cs.LG** 当日研究动态报告  

> **说明**：下面的内容全部基于论文摘要撰写，未对摘要之外的信息进行任何推测或捏造。所有模型、数据集、算法名称均保留原英文形式，以便检索。报告按研究热点划分，每个热点先给出整体概览与代表性工作，随后逐篇列出 **核心贡献、技术要点、实验场景**，并在最后归纳本日出现的 **趋势与值得关注的方向**。  

---

## Ⅰ. 热点方向概览  

| 编号 | 主题 | 涉及篇数（约） |
|------|------|----------------|
| **1** | **联邦学习 / 联邦强化学习**（激励机制、个性化、区块链+FL） | 1, 52, 93, 88 |
| **2** | **隐私‑公平‑安全三重价值**（DP 产生偏差、模型安全脆弱性、校准、对抗性） | 2, 20, 66, 78 |
| **3** | **大规模 Transformer 及其在规划/推理中的应用**（棋类、时间序列、知识蒸馏、推理加速） | 3, 8, 34, 56, 57, 68, 79 |
| **4** | **图神经网络与图数据压缩**（图卷积、解释性、图切、图凝练、图完整性） | 14, 23, 24, 40, 46, 33, 30 |
| **5** | **强化学习与稀疏奖励 / 安全**（多样化策略、因果强化学习、策略梯度、约束 RL） | 9, 35, 62, 71, 74, 76, 79 |
| **6** | **模型效率：量化、稀疏、结构化剪枝、预训练/微调技巧** | 10, 25, 37, 50, 61, 63, 70 |
| **7** | **因果、对抗、解释、稳健学习**（反事实、集体解释、异常检测、分布鲁棒） | 11, 12, 22, 45, 53, 58, 64, 69 |
| **8** | **复杂度理论与可计算性**（梯度计算复杂度、Hopfield 限制、NTK 分析、可证明的泛化） | 4, 6, 27, 36, 67 |
| **9** | **数据合成、蒸馏与数据高效学习**（数据蒸馏、合成、少样本、元学习） | 22, 28, 31, 77, 78, 86 |
| **10**| **跨领域应用**（材料发现、医疗、交通、碳排放、航空防御、能源预测等） | 48, 65, 64, 92, 81, 84, 90 |

> 以上划分并非严格排斥关系，许多工作横跨多个主题（例如 **[10] Curvature‑Informed SGD** 同时涉及梯度信息与模型效率）。

---

## II. 代表性工作（每个热点挑选 2–3 篇，阐明其创新点）

### 1. 联邦学习中的激励兼容与自适应聚合  

* **[1] Incentivized Truthful Communication for Federated Bandits**  
  - 首次在 **联邦 Bandit** 场景下同时实现 **激励兼容 (truthful)** 与 **次线性 regret / 通信成本**。  
  - 关键设计：激励与客户端上报的成本 **独立**，使得唯一的最佳策略是报告真实成本。  
  - 实验表明在多客户端环境中，服务器支付显著下降且 regret 与传统激励机制持平。  

* **[52] Federated Learning Can Find Friends That Are Advantageous**  
  - 提出 **自适应聚合权重** 机制，动态评估每个客户端数据分布对当前学习目标的贡献度。  
  - 理论证明收敛上界不劣于仅使用同分布客户端的聚合。  
  - 实验覆盖图像分类、语言模型微调等任务，显示在数据异构环境下显著提升收敛速度与最终精度。  

* **[93] Personalized Federated Learning for Statistical Heterogeneity**  
  - 综述性文章，系统梳理了 **个性化联邦学习 (PFL)** 的最新方法，包括模型分层、元学习、知识蒸馏等。  
  - 对比了 **FedAvg、FedProx、pFedMe、APFL** 等代表算法的适用场景与局限，为后续研究提供了清晰的路线图。  

### 2. 隐私‑公平‑安全三重价值  

* **[2] De‑amplifying Bias from Differential Privacy in Language Model Fine‑tuning**  
  - 实证发现 **DP 机制在 LLM 微调时会放大性别、种族、宗教偏差**，归因于子群梯度收敛速度差异。  
  - 使用 **Counterfactual Data Augmentation (CDA)** 同时抑制 DP‑bias 与提升公平性，提出 DP + CDA 的联合微调框架。  

* **[20] Open‑Vocabulary Calibration for Fine‑tuned CLIP**  
  - 指出在 **prompt‑learning** 微调后，CLIP 的置信度严重失配，导致在开放词汇任务上可靠性下降。  
  - **Distance‑Aware Calibration (DAC)** 通过把文本标签与基类的语义距离映射到温度标度，实现了 7 种 prompt‑learning 方法在 11 个数据集上的显著校准提升，且不增加推理时延。  

* **[66] Assessing the Brittleness of Safety Alignment via Pruning and Low‑Rank Modifications**  
  - 通过 **稀疏剪枝 + 低秩微调** 定位出模型中仅占 **3% 参数 / 2.5% 秩** 的安全关键子网。删除这些子网会显著削弱安全防护而几乎不影响实用性能。  
  - 结果提示当前安全对齐极易受到少量参数的破坏，呼吁研发更鲁棒的对齐方法。  

### 3. 大规模 Transformer 在规划与推理中的突破  

* **[3] Amortized Planning with Large‑Scale Transformers: A Case Study on Chess**  
  - 构建 **ChessBench**（10M 棋局、15B 标注）并训练 **最高 270M 参数** 的 Transformer。  
  - 在仅**监督学习**的情况下，模型能预测动作价值并在 Lichess Blitz 赛制中获得 **Elo≈2895**（特级高手水平），实现了对 **Stockfish** 搜索策略的高质量蒸馏。  

* **[56] Hydragen: High‑Throughput LLM Inference with Shared Prefixes**  
  - 通过 **前缀‑分离注意力**（shared‑prefix attention）在硬件层面显著减少 KV‑cache 读取，提升 **CodeLlama‑13B** 推理吞吐最高 **32×**，并保持对 1K‑16K 长共享上下文的高效支持。  

* **[57] Hydra: Sequentially‑Dependent Draft Heads for Medusa Decoding**  
  - 为 **speculative decoding** 引入 **依赖式草稿头**，让每个草稿 token 能感知前置草稿信息，提升 **草稿准确率** 并在 **Medusa** 基础上实现 **1.31‑2.70×** 的解码加速。  

* **[68] Towards Understanding Inductive Bias in Transformers: A View From Infinity**  
  - 在 **无限宽高斯过程** 极限下分析 Transformer 的归纳偏置，证明其倾向于 **置换对称** 的函数，给出学习曲线的解析标度律，并用 **WikiText** 实证验证。  

### 4. 图神经网络、图压缩与解释  

* **[14] Feature Distribution on Graph Topology Mediates the Effect of Graph Convolution: Homophily Perspective**  
  - 通过 **特征‑拓扑 (A‑X) 依赖度** 的度量与随机图模型，理论证明 **低 A‑X 依赖** 可提升 GNN 节点分类性能，解释了 **特征洗牌** 现象。  

* **[23] Incorporating Retrieval‑based Causal Learning with Information Bottlenecks for Interpretable GNNs**  
  - 将 **Graph Information Bottleneck (GIB)** 与检索式因果学习相结合，生成可解释的子图并在解释任务上提升 **32.71%** 精度，且在下游任务中同样提升预测表现。  

* **[40] Two Trades is not Baffled: Condensing Graph via Crafting Rational Gradient Matching (CTRL)**  
  - 提出 **CTRL**：在 **起始点调优** 与 **合理化梯度匹配** 两方面改进图凝练，理论上抑制累计误差，实验在多个基准上显著提升压缩后 GNN 的精度。  

* **[46] Navigating Complexity: Toward Lossless Graph Condensation via Expanding Window Matching**  
  – 通过 **课程学习 + 扩展窗口匹配** 让凝练图在训练阶段获得更丰富的监督信号，实现了 **接近无损** 的图压缩，首次在大型图数据集上达到原图训练相同的性能。  

* **[30] E(3)‑Equivariant Mesh Neural Networks**  
  – 将 **EGNN** 的更新公式轻量化扩展到 **三角网格面** 信息，并加入层次化长程交互，得到 **EMNN**，在多项 3D Mesh 基准上超越更复杂的等变模型，且运行时显著更快。  

### 5. 强化学习、稀疏奖励与安全约束  

* **[9] Learning Diverse Policies with Soft Self‑Generated Guidance**  
  – 通过 **多样化历史轨迹作为软指导**（soft guidance），在稀疏/欺骗奖励环境下实现了更快收敛且避免局部最优。创新点是 **非模仿而是引导**，并引入 **多样性度量** 控制探索。  

* **[35] Learning by Doing: An Online Causal Reinforcement Learning Framework with Causal‑Aware Policy**  
  – 将 **因果图结构学习** 融入 RL，交替进行 **干预‑学习** 与 **因果‑指导的策略更新**，在自建的 **fault‑alarm** 环境中显著优于基准，提供了因果 RL 的实证路径。  

* **[62] FlowPG: Action‑constrained Policy Gradient with Normalizing Flows**  
  – 用 **Normalizing Flow** 将可行动作空间映射到高斯潜在空间，避免每步求解约束投影的二次规划，显著降低约束违规率并提升训练速度。  

* **[74] Convergence of Natural Policy Gradient for a Family of Infinite‑State Queueing MDPs**  
  – 对 **无限状态排队 MDP** 给出 **O(1/√T)** 的收敛速率（以 MaxWeight 初始策略为前提
