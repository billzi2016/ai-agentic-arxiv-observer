# 2026-02-27 · cs.LG · Part 1/1

> 论文数：88 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑02‑27  cs.LG 日度研究动态报告  

**数据来源**：本报告汇总了 2026 年 2 月 27 日在 arXiv cs.LG 类别下发布的 **88 篇** 论文的标题与摘要。所有阐述均严格基于原文摘要，未进行任何捏造或超出摘要的推断。  

---  

## Ⅰ. 本日研究概览  

| 方向 | 论文数量 | 主要技术/模型 | 典型应用 |
|------|----------|----------------|----------|
| 多模态与医疗 AI | 4 | 多模态融合、EHR + CXR、知识蒸馏、知识迁移 | 临床预测、疾病筛查 |
| 图结构生成与 GNN 训练 | 6 | Flow‑matching、graphettes、归一化/初始化、子空间对齐、结构先验、图‑Transformer | 分子生成、区块链异常检测、路径规划 |
| 联邦学习 & 参数高效微调 (LoRA) | 6 | 联邦 LoRA、旋转对齐、Nesterov‑SAM、FedRot‑LoRA、FedTreeLoRA、FedNSAM | 大语言模型微调、AML、跨设备协同学习 |
| 强化学习、离线 RL 与生成模型 | 7 | Diffusion Schrödinger Bridge、Multi‑scale autoregressive、MAGE、BDGxRL、MINT、TradeFM、OPTIAGENT | 跨域策略迁移、轨迹生成、金融微观结构 |
| 大语言模型 (LLM) 内容安全 & 适应性 | 5 | FlexBench、FlexGuard、LK‑losses、RewardUQ、Brittlebench | 内容审查、风险打分、接受率优化、鲁棒性评估 |
| 优化器动态、训练轨迹分析 | 2 | AdamW‑低维漂移、优化器状态低秩近似 | Transformer 训练几何、内存高效优化 |
| 超参数/超参优化与 HPO | 3 | BTTackler、SSAID、迁移学习的单循环双层优化 | 训练诊断、单循环 Bilevel 收敛 |
| 时间序列、异常检测、预测 | 6 | SDMixer、Selective Denoising Diffusion、MoST、ULW‑SleepNet、Chronos‑2 基准、Chunk‑wise Attention Transducer | 交通、医疗、睡眠、语音、金融 |
| 其它新颖方向 | 11 | 解释性 AI、概念嵌入、随机图迁移、路径签名、对比学习理论、神经网络非经典统计、RNN 记忆缓存等 | 可解释性、图分类、序列特征、基础理论 |

> **总体趋势**：  
> 1. **跨模态学习在医疗领域的落地**（EHR + 影像、知识迁移）渐成热点，论文关注 **多模态融合的收益、缺失模态鲁棒性和公平性**。  
> 2. **结构先验与流式生成**在图/分子生成中继续发力，**Flow‑matching + graphettes** 的组合表现尤为突出。  
> 3. **联邦学习中的低秩微调 (LoRA)** 正在解决 **“旋转错位”“层次异构”** 等细节问题，提升跨设备协同的收敛与性能。  
> 4. **离线强化学习与生成式轨迹建模** 采用 **多尺度自回归**、**Diffusion‑Bridge** 等方法，显著改善稀疏奖赏长时序任务。  
> 5. **LLM 内容安全与适应性** 仍是高关注点，**严格度自适应、连续风险评分**等新评测基准和训练目标相继出现。  
> 6. **优化器内部动力学**（低维漂移、低秩动量）被系统性分析，为大模型训练的内存/算力优化提供理论依据。  

---  

## Ⅱ. 重点热点方向与代表性工作  

### 1. 多模态学习在医疗中的价值与局限  

| 论文 | 核心贡献 | 方法特点 | 任务/数据 | 关键实验结论 |
|------|----------|----------|-----------|--------------|
| **When Does Multimodal Learning Help in Healthcare?** | 系统化基准评测 **EHR + CXR** 融合的四大核心问题：何时提升、融合策略、缺失模态鲁棒性、算法公平性。 | 对比 **早期融合、深层交叉、协同注意力** 等多种融合策略；同时引入 **缺失感知机制** 与 **公平性评估**。 | MIMIC‑IV / MIMIC‑CXR 大规模真实临床数据。 | 1) 完整模态时多模态显著提升；2) 跨模态不平衡导致单模态仍占优势；3) 缺失模态时性能快速退化，需显式缺失处理；4) 多模态未必改善算法公平性，差距源于人群敏感度。 |
| **MINT: Multimodal Imaging‑to‑Speech Knowledge Transfer for Early Alzheimer’s Screening** | 将 **MRI** 的结构化知识迁移到 **语音** 编码器，使得仅使用语音即可完成早期认知障碍筛查。 | 1) **MRI Teacher** 预训练获得紧凑的识别嵌入空间；2) **残差投影头** 对齐 **Speech** 表示；3) **几何损失 + 自监督** 双目标。 | ADNI‑4 脑部 MRI 与语言采样。 | 在无需影像输入的情况下，Speech‑only 模型达到 **AUC 0.720**（接近 MRI‑only 0.711），证实跨模态知识迁移的可行性。 |
| **OptiAgent: A Physics‑Driven Agentic Framework for Automated Optical Design** | 首次将 **LLM** 与 **光学设计** 任务结合，构建 **OptiDesignQA** 多源数据集并引入 **DrGRPO** 与 **光学词典奖励** 完成端到端光学系统设计。 | 1) **Hybrid Objective**（全系统合成 + 镜头补全）；2) **Group Relative Policy Optimization Done Right**（物理约束强化学习）；3) 与传统光学优化器联动微调。 | 经典光学教材 + 自动化设计样本 | 在所有对标方法上取得 **显著精度提升**，展示 LLM 能够在高度专业化的物理设计中发挥作用。 |
| **ULW‑SleepNet: An Ultra‑Lightweight Network for Multimodal Sleep Stage Scoring** | 提出仅 **13.3 K 参数**、 **7.89 M FLOPs** 的 **Dual‑Stream Separable Convolution** 网络，融合 **EEG、EOG、EMG** 多模态睡眠信号，实现轻量化且高效的睡眠分期。 | 1) **Depthwise 可分离卷积** + **通道共享**；2) **全局平均池化** 进一步压缩；3) 端到端训练。 | Sleep‑EDF‑20 / Sleep‑EDF‑78 | 在两套数据集上分别达到 **86.9 % / 81.4 %** 的准确率，参数压缩率高达 **98.6 %**，适用于可穿戴/IoT 端部署。 |

> **科普解释**：  
> - **多模态学习**指把不同来源的信息（如文字、图像、声音）一起喂给模型，让模型学会在不同视角间相互补充。  
> - 本日的研究表明，当所有模态都可用时，模型的诊断能力会明显提升；但如果某些模态缺失，传统的“把所有信息直接拼接”方式往往失效，需要专门的 **缺失感知** 或 **跨模态推理** 机制。  
> - 通过 **知识迁移**（如把 MRI 学到的结构信息迁移到语音），可以在成本更低的模态上复用了高成本影像的诊断能力，为大规模筛查提供了可行路径。  

### 2. 图结构生成、图神经网络 (GNN) 与结构先验  

| 论文 | 核心贡献 | 方法亮点 | 数据 / 任务 | 实验关键结论 |
|------|----------|----------|--------------|--------------|
| **Flowette: Flow Matching with Graphette Priors for Graph Generation** | 将 **flow‑matching** 与 **graphette**（受图‑on‑的结构先验）相结合，实现对具有频繁子图（ring、star、tree）模式的图生成。 | 1) **图神经网络‑Transformer** 学习速度场；2) **Optimal‑Transport** 进行拓扑对齐；3) **Graphette** 先验通过受控结构编辑实现。 | 合成图、分子库（QM9 等） | 在多项指标上取得 **SOTA**，特别是结构一致性和多样性指标。 |
| **Normalisation and Initialisation Strategies for Graph Neural Networks in Blockchain Anomaly Detection** | 系统性研究 **GNN**（GCN、GAT、GraphSAGE） 在 **Elliptic Bitcoin** 数据集上的 **权重初始化** 与 **归一化** 对 AML 检测的影响。 | ① **Xavier** 初始化对 GraphSAGE 最佳；② **GraphNorm + Xavier** 对 GAT 最佳；③ GCN 对此不敏感。 | 区块链交易图（反洗钱） | 给出 **架构‑特定** 的调参指南，显著提升不平衡数据下的检测效果。 |
| **UPath: Universal Planner Across Topological Heterogeneity For Grid‑Based Pathfinding** | **一次训练** 的启发式预测模型，能够跨不同地图库（城市、室内、游戏） **通用** 预测 A* 启发式，缩减搜索节点数 2.0‑2.2×。 | 使用 **深度卷积网络** 直接学习代价函数；在 **未见** 地图上仍保持 **≤3 %** 的最优偏差。 | 各类网格地图 | 首次实现 **跨域** 学习式启发式，突破了以往“同分布”限制。 |
| **A Theory of Random Graph Shift in Truncated‑Spectrum vRKHS** | 提出 **随机图生成模型 (RGM)** 的 **Domain‑Shift** 理论框架，给出 **谱‑几何** 与 **振幅** 两项的 **泛化界**。 | 将 **vRKHS** 与 **truncated spectrum** 结合，系统化分析图分布漂移。 | 合成与真实图数据 | 实验证明 **域差异** 可以通过 **谱几何** 项量化，对图自适应学习提供理论依据。 |
| **COVE: Leveraging Non‑linear Dimension Reduction and Random Walk Co‑occurrence for Node Embedding** | 将 **非线性降维** 与 **随机游走共现** 结合，得到 **高维可解释** 节点嵌入；在 UMAP 降维后仍优于 Louvain 社区检测。 | 通过 **自适应降维** 打破传统 **低维嵌入** 限制，提升 **聚类/链接预测** 表现。 | 多种网络基准 | 表明高维嵌入在保留结构信息方面比传统低维更有优势。 |
| **Provable Subspace Identification of Nonlinear Multi‑view CCA** | 对 **非线性多视图 CCA** 进行 **子空间可辨识** 的理论分析，给出 **谱分离** 与 **先验** 条件下的 **误差界**。 | 通过 **基于视图的正交子空间** 恢复共享潜在因素；提供 **有限样本一致性** 证明。 | 合成图像、渲染图像 | 实验证实在 **≥3** 视图时可排除视图特有噪声，提升跨视图关联学习。 |

> **科普解释**：  
> - **图生成**类似于让计算机学会“画”符合特定规律的网络（如化学分子结构），**Flowette** 用连续的“流动”把随机噪声转化为结构化图，并通过 **graphette** 先验把常见的小子图直接嵌入生成过程，显著提升了生成质量。  
> - **GNN** 在金融、区块链等欺诈检测中依赖 **节点特征 + 交易图结构**，但模型的 **初始权重** 与 **归一化层** 对于 **严重不平衡** 的数据有决定性影响，本文提供了经验规则。  
> - **跨域启发式规划**（UPath）让 AI 能够在从未见过的地图上快速估算最短路径，显著降低搜索成本，这在游戏 AI、机器人导航等场景具有直接价值。  

### 3. 联邦学习、LoRA 与跨设备模型对齐  

| 论文 | 核心贡献 | 方法亮点 | 数据/场景 | 实验结论 |
|------|----------|----------|-----------|----------|
| **FedRot‑LoRA** | 发现 LoRA 客户端更新在 **旋转不变性** 上的错位问题，并通过 **正交对齐** 预处理消除误差。 | **因子对齐** 前的 **正交矩阵** 变换；提供 **收敛误差上界**；不增加通信成本。 | NLU 与生成任务（多语言、GPT‑style） | 在多种异构数据上 **稳健提升**（相对提升 2‑10%），显著降低聚合误差。 |
| **FedNSAM** | 为联邦学习引入 **全局 Nesterov 动量**，解决 **本地平坦性 ≠ 全局平坦性** 的问题。 | 定义 **平坦距离**，在本地 SAM 上加入 **全局动量**；理论证明更紧的收敛上界。 | CNN / Transformer 在 CIFAR‑10/ ImageNet 子集上 | 在 **高异构** 环境下超越 **FedSAM**，训练速度更快，模型精度提升 1‑3%。 |
| **FedTreeLoRA** | 通过 **树形层级聚合** 同时处理 **统计异构**（数据分布）与 **功能异构**（层级差异），实现 **层级化 LoRA 参数共享**。 | 动态构建聚合层级；浅层共享、深层专化。 | NLU（GLUE）与 NLG（OpenAI‑Codex） | 在多语言/多任务场景下 **显著提升**（BLEU / Accuracy 约 3‑6%）并保持隐私。 |
| **FedRot‑LoRA**（已列） | 同上 | 同上 | 同上 | 同上 |
| **FedNSAM**（已列） | 同上 | 同上 | 同上 | 同上 |
| **FedTreeLoRA**（已列） | 同上 | 同上 | 同上 | 同上 |
| **An Efficient Unsupervised Federated Learning Approach for Anomaly Detection in Heterogeneous IoT Networks** | 采用 **共享特征 + 互补数据** 进行无监督联邦异常检测，并使用 **SHAP** 解释模型关键特征。 | 两数据集共享特征；局部模型使用 **自动编码器**；解释性 **SHAP**。 | IoT 传感/设备识别数据 | 与传统 FL 方法比 **显著提升** 检测准确率（+12%），验证共享特征的有效性。 |

> **科普解释**：  
> - **LoRA** 是一种“低秩适配”技术，让大模型在微调时只更新一小块参数，降低通信量。  
> - 由于 **低秩因子的旋
