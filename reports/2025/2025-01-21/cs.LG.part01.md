# 2025-01-21 · cs.LG · Part 1/1

> 论文数：74 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑01‑21 cs.LG 每日研究动态报告**  
（共 74 篇论文，按照主题归类、共性概括后逐篇阐释核心贡献，兼顾科普说明）

---

## Ⅰ 热点方向概览  

| 方向 | 论文数量（约） | 关键技术关键词 | 代表性任务/应用 |
|------|----------------|----------------|----------------|
| 图与网络学习（包括有向图、动态图、图‑无记忆、图异常、图隐私） | 12 | Magnetic Laplacian、Node Influence Maximization、Community‑aware Temporal Walks、Edge‑centric GNN、图‑无记忆 (GU) | 社交网络结构建模、金融欺诈、气候因果、动态图链接预测 |
| 大模型解释性、可控性与安全（XAI、模型血缘、水印、PII） | 9 | PXGen、ShadowGenes、Bipolar Watermark、Adaptive PII Mitigation、LLM‑+‑XAI | 生成式AI透明度、模型版权追踪、隐私合规 |
| 参数高效、稀疏与 PEFT（LoRA、DoRA、低秩适配、量化） | 7 | EDoRA、EDoRA、SplitQuant、Sparse MoE Scaling、Sparse Pre‑training | 大模型微调成本下降、推理加速 |
| 联邦学习 / 去中心化协同学习 | 7 | CEPAM、Heterogeneous FL、MHHFL、CYCle、MyDigiTwin | 医疗时间序列预测、能源预测、跨机构协同 |
| 强化学习与多智能体协同（GARL、World‑Model、Safety MARL 等） | 6 | Group‑Agent RL、GLAM、Barrier‑Function, Experience‑Replay Dynamics | Atari、StarCraft、机器人任务规划 |
| LLM 提示/检索/推理的优化（Prompt‑Control、RAG、CoT、自适应微调） | 6 | Linear‑feedback 控制、ALoFTRAG、CDW‑CoT、Automatic Local Fine‑Tuning| 多语言问答、检索增强生成、复杂推理 |
| 物理‑信息与混合建模（Hybrid‑Adaptive、Operator‑Learning、PINNs、流体/热传导） | 5 | MeshONet、Hybrid Adaptive Modeling、Multi‑head PINNs、TB‑net PINN | 工程仿真、材料设计、流体/热预测 |
| 多模态融合与假新闻检测 | 4 | Cross‑Modal Tri‑Transformer、Modality‑Interactive MoE、MMCL | 社交媒体可信度、情感分析 |
| 专业领域深度学习应用（电路设计、医学预后、生物结构、气候因果） | 8 | Transformer‑for‑Cushing、Survival Transfer Learning、Quantum‑Circuit SER、CaDRe | 医疗诊断、药物合成、气候预测 |
| 其它新颖方法（自监督评估、损失函数替代、搜索‑并行工具调用等） | 6 | SSME、HEM loss、Divide‑Then‑Aggregate, Test‑time Regression | 模型评估、鲁棒性提升、工具调用效率 |

> **科普提示**：上述方向均围绕“**如何让机器学习模型更好、更快、更安全、更易于合作**”。从图结构的细粒度学习，到大模型的解释与隐私，再到跨机构的联合训练，形成了当日最活跃的研究生态。

---

## Ⅱ 图学习与图相关技术  

### 2.1 有向图表示学习 – “MagDG + MAP/​MAP++”  
- **论文**：*Toward Effective Digraph Representation Learning: A Magnetic Adaptive Propagation based Approach*  
- **核心贡献**：在 **q‑parameterized magnetic Laplacian** 基础上，引入 **MAGnetic Adaptive Propagation (MAP)** 作为可插拔的复数域信息传播优化器；进一步提出 **MAP++**，实现 **edge‑wise** 传播与 **node‑wise** 聚合的自适应学习。  
- **实验**：12 个大规模数据集，MAP 在所有基准上提升效能，MAP++ 在 4 项下游任务上实现 SOTA。  

### 2.2 图无记忆（Graph Unlearning） – “NIM + SGU”  
- **论文**：*Toward Scalable Graph Unlearning: A Node Influence Maximization based Approach*  
- **核心思路**：将图无记忆映射到 **社交影响最大化**，提出 **Node Influence Maximization (NIM)** 通过**解耦传播模型**精准定位受请求删除节点影响的子图；基于 NIM 搭建 **Scalable Graph Unlearning (SGU)** 框架，实现 **忘记能力** 与 **推理能力** 的平衡。  
- **实验**：在 14 个包括 **ogbn‑papers100M** 的大规模图上，NIM 提升多数无记忆方法的忘记率，SGU 获得整体 SOTA。  

### 2.3 动态图表征 – “CTWalks”  
- **论文**：*Community‑aware Temporal Walks: Parameter‑Free Representation Learning on Continuous‑Time Dynamic Graphs*  
- **创新**：**社区感知时间步行** 采用 **无参采样 + 社区标签匿名化**；使用 **ODE** 建模连续时间动态，从而克服传统随机游走的局部偏置。  
- **结果**：在时间链路预测基准上超过所有已有方法，表现出更强的鲁棒性与解释性。  

### 2.4 不完整多视图聚类 – “RISE”  
- **论文**：*Highly Efficient Rotation‑Invariant Spectral Embedding for Scalable Incomplete Multi‑View Clustering*  
- **亮点**：提出 **旋转不变光谱嵌入 (RISE)**，在 **不完整双向图** 上学习视图‑特定嵌入并通过二阶旋转不变约束恢复统一共识表示；优化采用线性复杂度交替算法。  
- **实验**：在多数据集上证明相较于最先进方法，RISE 在 **效率、可扩展性** 以及 **聚类质量** 上均有显著提升。  

### 2.5 边‑中心任务的 GNN – “Hybrid Supervised‑Self‑Supervised GNN”  
- **论文**：*A Hybrid Supervised and Self‑Supervised Graph Neural Network for Edge‑Centric Applications*  
- **方法**：结合 **监督学习**（利用已标注边）和 **自监督学习**（无标签边的对比学习），并加入 **注意力机制** 融合节点与边特征；在 **蛋白质‑相互作用** 与 **基因本体预测** 上取得 **与最优基线持平或更佳** 的表现。  

### 2.6 欺诈检测 – “SCFCRC”  
- **论文**：*SCFCRC: Simultaneously Counteract Feature Camouflage and Relation Camouflage for Fraud Detection*  
- **技术**：采用 **Transformer** 框架，分别设计 **特征伪装过滤器** 与 **关系伪装细化器**；过滤器使用 **标签传播+对比学习**，细化器引入 **Mixture‑of‑Experts** 对多关系子图进行分解。实验在两大欺诈数据集上实现 **SOTA**。  

### 2.7 气候因果发现 – “CaDRe”  
- **论文**：*Learning General Causal Structures with Hidden Dynamic Process for Climate Analysis*  
- **贡献**：统一 **观测变量因果** 与 **潜在动态驱动** 的辨识；在非参数设定下给出 **可辨识性条件**；实现 **CaDRe**（Causal Discovery & Representation learning）生成 **可解释的因果图**，在真实气候数据上兼具 **预测精度** 与 **领域专家一致性**。  

### 2.8 模型血缘 – “ShadowGenes”  
- **论文**：*ShadowGenes: Leveraging Recurring Patterns within Computational Graphs for Model Genealogy*  
- **思路**：构建模型的 **计算图**（不依赖序列化格式），提取 **重复操作模式** 形成 **签名**；在 1,400 多模型上实现 **97.5 %** 的真阳率、**99.5 %** 的精准率，为模型溯源、后门检测提供实用工具。  

> **小结**：图学习在**有向图、动态图、缺失视图、边‑中心任务**等细分场景均出现**自适应传播/解耦影响 / 旋转不变光谱 / 多模态签名**等新技巧，且**可扩展性**（从千级到亿级节点）是当前最热技术需求。

---

## III 大模型解释性、可控性与安全  

| 论文 | 关键贡献 | 任务/实验 | 备注 |
|------|----------|-----------|------|
| PXGen | **后置解释框架**：构造 **Anchor set** + **内部/外部标准**，基于 **k‑dispersion / k‑center** 进行示例解释 | 生成模型（如 Stable Diffusion）解释 | 兼容用户自定义解释需求 |
| ShadowGenes | 通过 **计算图签名** 定位模型族 | 模型血缘、后门检测 | 100 %+ 精度 |
| Bipolar Watermark (BiMarker) | 将文本划分为 **正负极**，提升水印检测 **无需额外计算/提示** | LLM 生成文本鉴别 | 与现有 **kgw** 相比检测率提升显著 |
| Adaptive PII Mitigation | 动态适配 **GDPR / CCPA** 等合规框架，使用 **上下文感知掩码** | PII 过滤，F1 = 0.95（护照号） | 与 Microsoft Presidio、Amazon Comprehend 对比显著优 |
| Explainable AI for Mental Health Emergency Returns | 将 **LLM** 与 **SHAP** 融合，自动生成 **临床解释** | 30 天 ED 再访预测，提高 AUC 0.02 | 证明 LLM 能提升可解释性 |
| CDW‑CoT | 基于 **聚类+距离加权** 的 **Prompt 自动化**，为每条样本动态生成 CoT | LLaMA2/3 复杂推理 | 对比手工 CoT 提升 25% / 16% 准确率 |

> **科普点**：XAI（可解释 AI）正从“解释模型内部权重”转向“提供人类可读的案例、血缘信息或安全水印”，并且逐渐与 **隐私合规**、**法规** 紧密结合。

---

## IV 参数高效、稀疏和 PEFT  

| 论文 | 方法亮点 | 主要实验 |
|------|----------|----------|
| **EDoRA** | **Weight‑Decomposed Low‑Rank Adaptation**：将权重分解为 **大小（ magnitude）** 与 **方向（direction）**，冻结低秩矩阵并利用 **SVD** 初始化，极大压缩可训练参数 | GLUE 基准，最高 **30×** 参数压缩，性能媲美 LoRA/DoRA |
| **Efficient Weight‑Decomposed Low‑Rank Adaptation (EDoRA)** – 同上 | - | - |
| **SplitQuant** | **层分裂** 让每层拆为 **下‑中‑上** 三个等价子层，各自使用不同 **scale**；保留异常值，提升低比特量化精度 | BERT‑Tiny INT2 量化提升 **3.3%p** / **2.1%p** |
| **Parameters vs FLOPs: Scaling Laws for Optimal Sparsity for MoE LMs** | 探索 **稀疏度 vs 参数/FLOPs** 的 **最优稀疏比例**；发现不同计算约束下有 **“最佳稀疏度”** | 大规模 MoE 预训练 + 少样本下游 |
| **The Journey Matters** | 对 **稀疏预训练** 进行系统性调度（25%‑75% 训练阶段剪枝），提出 **平均参数计数** 的新 scaling law，统一稀疏/密集模型 | 80 种剪枝计划实验，验证新 scaling law |
| **Demons in the Detail** | 将 **Load‑Balancing Loss** 计算改为 **global‑batch**（跨微批）以提升 **专家专精**；在 **42.8B
