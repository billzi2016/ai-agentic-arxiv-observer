# 2024-06-01 · cs.LG · Part 1/1

> 论文数：54 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑06‑01 cs.LG 研究动态报告  
（共 54 篇论文）

## Ⅰ. 研究热点速览  

| 方向 | 代表性论文 (编号) | 主要关注的问题 |
|------|-------------------|----------------|
| **大语言模型（LLM）安全、隐私与公平** | ① Exploring Vulnerabilities and Protections in Large Language Models; 40 LIDAO | Prompt Injection／Jailbreak、对抗攻击、数据中毒、后门、偏见消除；提出系统化的威胁模型与防御框架。 |
| **元学习隐私泄漏** | ② Privacy Challenges in Meta‑Learning | 在 Model‑Agnostic Meta‑Learning (MAML) 中通过梯度共享进行成员推断攻击，并用噪声注入对抗。 |
| **对比学习与等变性** | ③ Contrastive Learning Via Equivariant Representation; 18 Dual‑perspective Cross Contrastive Learning in Graph Transformers | 引入等变约束、双视角（数据+模型）增强，提升训练效率、鲁棒性并实现 SOTA。 |
| **表格数据的跨表预训练与语义标注** | 5 XTFormer; 10 KGLink; 21 InterpreTabNet | 通过“元函数空间”实现跨表预训练；融合知识图谱与大型语言模型进行列类型标注；用 Gumbel‑Softmax 让 TabNet 注意力稀疏且可解释。 |
| **可持续锂离子电池全生命周期管理** | 4 Machine Learning‑Assisted Sustainable Remanufacturing… | 物理感知的质量控制、生成式残值评估、联邦学习实现材料分拣、统一诊断‑预测框架。 |
| **多目标神经网络架构搜索** | 7 Multi‑Objective Neural Architecture Search by Learning Search Space Partitions | 通过 LaMOO 学习搜索空间划分，实现 200% 以上样本效率提升。 |
| **联邦学习（异构模型、稀疏、异步）** | 9 FedAST; 22 SpaFL; 29 FedMRL; 45 ShapFed; 40 LIDAO（在 LLM 层面） | 异步缓冲+多任务、结构化稀疏、Matryoshka 表示、Shapley 贡献评估、信息论式公平‑流畅性权衡。 |
| **图神经网络的对比学习、平滑、解释与系统实现** | 18 DC‑GCL; 19 Posterior Label Smoothing; 20 GATE; 42 GNN Training Systems; 48 GNN for Brain Graph Learning (Survey) | 双视角增强、基于邻居标签的平滑、过度聚合防止、全图 vs Mini‑batch 性能对比。 |
| **概率/优化理论创新** | 6 Neural Optimal Transport with Lagrangian Costs; 30 Efficient Sign‑Based Optimization; 31 Activation‑Descent Regularization; 32 Conformal Transformation of Kernels; 33 Empirical Influence Functions; 34 Learning Causal Abstractions; 37 Causal Contrastive Learning; 50 CoNO; 53 RobustKD | 发展 Lagrangian OT、方差缩减的 signSGD、激活模式正则化、核函数共形变换、影响函数、线性因果抽象、时序因果对比学习、复数神经算子、通过特征方差实现鲁棒蒸馏。 |
| **时空动态建模与生成** | 14 Learning Spatiotemporal Dynamical Systems from Point Process Observations; 43 Learning to Approximate Particle Smoothing Trajectories via Diffusion Generative Models; 50 CoNO | 点过程‑神经微分方程、粒子滤波‑扩散模型、复数神经算子在 PDE 上的高精度。 |
| **不确定性与可解释 AI** | 12 A Structured Review of Literature on Uncertainty; 38 CONFINE; 47 VOICE; 15 Alternative Methods to SHAP; 24 Towards a Unified Framework of Clustering‑based Anomaly Detection | 系统化不确定性划分、基于共形预测的置信集合、解释不确定性可视化、SHAP 替代核方法、聚类‑表示联合异常检测理论。 |
| **其他新兴应用** | 11 Do’s and Don’ts (Instruction‑Video Skill Discovery); 13 Benchmarking for Deep Uplift Modeling; 25 Mix‑of‑Granularity for RAG; 27 Hierarchical World Models; 28 Optimistic Rates for Learning from Label Proportions; 41 Strategic Linear Contextual Bandits; 44 Unsupervised Periodic Source Detection; 51 Foundation Models for Heuristic Functions; 52 Data Quality in Edge ML (Survey) | 多模态技能学习、营销 uplift 基准、可变粒度检索、层次化模型‑强化学习、弱监督比例学习、机制设计‑Bandit、无标签周期检测、跨域启发式函数、边缘数据质量全景。 |

> **总体趋势**  
1. **安全‑公平‑隐私** 成为 LLM 与元学习的核心议题，出现了系统化的 threat‑model、信息论‑公平‑流畅性权衡以及针对梯度/提示的攻击/防御新方法。  
2. **跨域表格学习** 通过“元函数空间”与知识图谱融合，显著提升了异构表格的迁移与解释能力。  
3. **高效联邦学习** 正向异构、稀疏、异步、贡献评估等方向快速进化，理论上实现了 O(1/T) 收敛并在实际系统中显著降低通信。  
4. **对比学习的等变/双视角演进** 打破单一数据增强的局限，提升了图/图像任务的鲁棒性与收敛速度。  
5. **可解释性与不确定性** 正在从单一后处理手段向 **统计保障**（如 CONFINE、Conformal kernel）迁移，强调可信度量的可验证性。  
6. **物理感知与生成模型**（Neural OT、CoNO、Diffusion‐Particle‑Smoothing）融合了微分方程、复数分析与生成式学习，为科学机器学习提供了更强的泛化与噪声鲁棒性。  

---

## Ⅱ. 代表性工作深度解读  

### 1. 大语言模型安全与公平  
- **① Exploring Vulnerabilities and Protections in Large Language Models**  
  - **贡献**：系统化划分 **Prompt Hacking**（Prompt Injection、Jailbreaking） 与 **Adversarial Attacks**（Data Poisoning、Backdoor），并对应给出防御框架。  
  - **方法特色**：通过案例分析和防御机制（如输入过滤、模型蒸馏）阐明漏洞与防护的因果关系。  
- **40 LIDAO: Towards Limited Interventions for Debiasing (Large) Language Models**  
  - **贡献**：首次从信息论角度给出 **“公平‑流畅性下界”**，证明现有消偏方法在信息损失上过度保守。提出 **LIDAO** 框架，以最小信息削减实现更高流畅度。  
  - **实验**：在 0.7B–7B 参数模型上对比三类bias指标，实现 **>10%** 流畅性提升且不降低生成质量。  

### 2. 元学习隐私泄漏  
- **② Privacy Challenges in Meta‑Learning**  
  - **核心**：针对 **MAML** 的梯度共享，构造 **membership inference attack**，证明即使只传递梯度也能恢复支持集/查询集的隐私信息。  
  - **防御**：系统评估 **Gaussian/Laplace 噪声注入**、梯度剪枝等手段，实验显示在合理噪声尺度下攻击成功率下降至 **<5%**。  

### 3. 对比学习的等变与双视角创新  
- **③ Contrastive Learning Via Equivariant Representation (CLeVER)**  
  - **新颖**：在 CL 体系中显式建模 **等变特征**（旋转/平移），兼容任意复杂增强。通过 **特征解耦** 与 **等变投影**，在 ImageNet‑100、CIFAR‑10 上实现 **+1.3%** 精度提升。  
- **18 Dual‑perspective Cross Contrastive Learning in Graph Transformers (DC‑GCL)**  
  - **创新**：融合 **数据视角**（轻微结构扰动）与 **模型视角**（剪枝‑Transformer），生成更可靠、更多样的正样本。实验在 **OGB‑GNN** 基准上整体提升 **2–4%**。  

### 4. 异构表格跨表预训练与列注释  
- **5 XTFormer**  
  - **思路**：预训练阶段把每张表映射到 **“meta‑function”** 空间，学习所有可能的 **特征‑目标映射**；下游通过 **坐标定位** 抽取匹配函数。  
  - **成绩**：在 **190** 项下游预测任务中击败 XGBoost、CatBoost（分别 72% 与 85%），并优于 FT‑Transformer、XTab。  
- **10 KGLink**  
  - **方法**：将 **WikiData KG** 实体链接与 **预训练语言模型** 融合，实现 **列类型注释** 的 **粒度自适应** 与 **上下文补全**。在 **Maus‑Tab** 与 **OpenML** 两大基准上 F1 提升 **≈12%**。  
- **21 InterpreTabNet**  
  - **亮点**：利用 **Gumbel‑Softmax** 将 TabNet 的注意力 mask 视为潜在变量，加入 **KL 稀疏正则**，并通过 **GPT‑4 Prompt** 把 mask 转化为自然语言解释。实验显示 **解释一致性提升 30%**，预测性能不降。  

### 5. 可持续锂电池全流程 AI 框架  
- **4 Machine Learning‑Assisted Sustainable Remanufacturing…**  
  - **模块**：① 物理感知质量控制模型预测长周期衰减；② 基于生成学习的残值评估；③ **联邦学习** 实现阴极材料分类的隐私保护；④ **相关对齐** 的统一诊断‑预测框架（SOH、SOC、RUL）跨测试协议自适应。  
  - **意义**：第一次在 **电池全生命周期** 中系统性结合 **物理模型 + 多任务自适应 + 隐私协同**。  

### 6. 多目标神经架构搜索（NAS）  
- **7 Multi‑Objective Neural Architecture Search by Learning Search Space Partitions**  
  - **核心**：使用 **LaMOO**（Learning‑augmented Multi‑objective Optimizer）在搜索样本上学习 **搜索空间划分**，只在潜在 Pareto 区域采样。  
  - **结果**：相较于 **qEHVI**，在 **NasBench‑201** 上样本效率提升 **225%**；在 CIFAR‑10、ImageNet 上仅 **600** 与 **522M FLOPs** 的搜索样本即可得到 **97.36% / 80.4%** 的精度。  

### 7. 联邦学习的异构、稀疏、贡献评估  
| 论文 | 关键技术 | 实验亮点 |
|------|----------|----------|
| **9 FedAST** | 缓冲异步聚合 + 资源自适应调度 | 同时训练 **3** 个模型，训练时间比同步方案缩短 **46%**。 |
| **22 SpaFL** | 结构化稀疏 + 阈值只在服务器传递 | 与 **FedAvg** 相比通信量下降 **≈70%**，精度略升 **1.2%**。 |
| **29 FedMRL** | **Matryoshka** 表示层 + 同步/异构特征投影 | 在 **EMNIST** 与 **CIFAR‑100** 上提升 **8.48%** 与 **24.94%** 的准确率。 |
| **45 ShapFed / Sh
