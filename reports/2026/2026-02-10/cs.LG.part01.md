# 2026-02-10 · cs.LG · Part 1/1

> 论文数：131 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑02‑10 cs.LG 研究动态报告  
（共 131 篇论文，按主题划分并逐篇概括核心贡献、方法要点、实验场景与主要发现）

---

## 一、当日热点研究方向概览  

| 序号 | 主题 | 主要研究趋势 |
|------|------|----------------|
| 1 | **合成数据、隐私与机器学习可忘记（Unlearning）** | 受监管行业驱动，聚焦 *synthetic data* 质量‑隐私权衡、差分隐私合成、统计粗糙度驱动的层级去噪以及基于影响函数的训练数据编辑。|
| 2 | **大语言模型（LLM）推理、奖励建模与自我改进** | 将 *Reward Modeling*、*RL*、*自监督* 与新颖的奖励机制（expectile、shortfall、OCE、动态优势估计）结合，系统化分析奖励设计对模型推理、一致性以及可信度的影响。|
| 3 | **模型压缩、加速与高效微调** | 通过 **MoE** 结构压缩、**Sharpness‑Aware** 采样、**Sparse SAM**、**Shampoo**、**MonoSoup**、**LoRA** 批量大小调优、**Sparse Layer SAM** 等方法，大幅降低算力需求并保持或提升精度。 |
| 4 | **生成模型、扩散与物理约束** | **Physics‑Informed Consistency Models**、**Spectral‑Space Diffusion**、**Blind‑Denoising Diffusion**、**Reward‑Guided Discrete Diffusion**、**Diffusion‑Guided Pretraining for Brain Graphs**，探索在不增加标注成本的前提下提升生成质量、稳定性和可解释性。|
| 5 | **联邦学习、隐私保护与公平** | 大规模 **海洋哺乳动物** 声学数据构建、**LUMOS**（LLM‑驱动的序列增强）、**SCIL**（增量类学习）、**PlugSI**（测试时图适配）、**Fed‑Explainable Trees**、**Federated Rashomon Sets**，关注跨设备数据不均、模型偏差与资源受限场景。|
| 6 | **图神经网络、稀疏表示与中心性** | **BRAVA‑GNN**（基于度质量的 betweenness 近似）、**Message‑Passing vs Spectral GNN** 统一视角、**Tripartite Modularity**、**Hyperbolic Magnetic Laplacian**（Mag‑Mamba）等，突显结构化特征的高效捕获与可扩展性。|
| 7 | **解释性、可验证性与安全** | **ECG‑IMN**（白盒心电诊断）、**Circuit Fingerprints**、**Linear‑Interpretability Theorem**、**Reward‑Guided Unlearning (T3‑Unlearning)**、**Poisoning‑Robust Certification**、**Bias‑Detection Pipeline**，深化对模型内部语义、鲁棒性与公平的理论与实证分析。|
| 8️⃣ | **时序预测、强化学习与控制** | **Streaming RL 表示学习**、**Optimistic World Models**、**Offline‑Oracle Contextual Bandits**、**Confounding‑Robust Continuous Control**、**Neural ODEs vs PINNs vs DP**，在样本稀缺、噪声高或有对抗扰动的环境中提升学习效率和稳健性。|
| 9️⃣ | **新型基准与评测方法** | **MacrOData**（4 万+ 数据集的离群检测基准）、**HybridRAG‑Bench**（检验检索‑增强模型真实检索能力）、**Vendi Novelty Score**（基于多样性度量的 OOD 检测）、**Signature‑Kernel 评估**（时间序列/尾事件预测），提供更具统计力量和任务针对性的评测平台。|
| 🔟 | **跨模态与多任务学习** | **Multimodal Alignment‑Uniformity Decoupling**、**LUMOS**（LLM‑驱动的联邦序列推荐）、**CoFEH**（LLM‑驱动的特征工程+贝叶斯 HPO）、**Multimodal Representation (M3‑AD)**、**Versor**（几何代数序列模型），强调语义对齐、知识迁移与可扩展的多任务架构。|

---

## 二、代表性工作深度分析  

### 1) 合成数据与隐私风险  
- **共性**：所有工作均尝试在 *高敏感*（金融、医疗）数据场景下兼顾 **数据质量**、**下游任务效用** 与 **隐私泄露风险**。采用 **GAN / AutoEncoder / Diffusion / Copula** 多模态合成器，并引入 **差分隐私**、**统计粗糙度**、**层级去噪** 等新机制来降低隐私泄露概率。  
- **差异**：  
  - **[1]** 重点是 **金融表格数据**（类别极度不平衡、混合类型），提出 **隐私‑保守的 GAN 与 AE** 实现，并在 **类平衡/不平衡** 两种输入下评估 **质量‑效用‑隐私** 三项指标。  
  - **[6]** 引入 **Statistical‑Roughness Adaptive Gradient Unlearning (SRAGU)**，利用 **WeightWatcher** 的重尾指数对层的**稳定性权重**进行自适应调节，解决大规模网络在 **大量/对抗删除** 场景下的忘记失效问题。  
  - **[14]**（MacrOData）提供 **4 万+** 表格离群检测基准，间接支撑合成数据评估的 **大规模、多样性** 需求。  
  - **[39]** 探讨 **Blind‑Denoising Diffusion** 在低维度内在结构下的 **自适应噪声调度**，为 **隐私噪声注入** 提供理论依据。  

### 2) LLM 推理、奖励建模与自我改进  
- **共性**：把 **奖励函数** 视为 **“推理对齐的核心架构”**，从 **expectile、shortfall、OCE** 到 **动态优势、分块优势**，系统化分析 **奖励设计** 对 **Hallucination**、**分布漂移**、**学习效率** 的影响。  
- **差异**：  
  - **[4]** 对三大风险度量（expectile、utility‑based shortfall、optimized certainty equivalent）推导 **风险‑敏感策略梯度**，并在 **finite‑horizon MDP** 上提供 **均方误差** 收敛率。  
  - **[7]** 提出 **Reasoning‑Aligned RL (RARL)** 框架，构建 **奖励范式分类**、**奖励‑破解**（reward hacking）分析，并提出 **“priority‑sweeping”** 进行敏感度分析。  
  - **[16]** **LaPha** 把 **AlphaZero‑style 轨迹** 投射到 **Poincaré** 潜在空间，利用 **负曲率** 的指数容量提升 **数学题解** 的搜索效率。  
  - **[68]** 形式化 **迭代自我改进（Self‑Improvement）** 为 **最大似然微调** 在 **奖励过滤分布** 上的过程，给出 **易‑难课程**（easy‑to‑hard curriculum）在有限样本下的收益上界。  
  - **[69]** **ADORA** 通过 **动态优势估计** 对训练样本进行 **优势‑划分**，在 **几何推理** 与 **数学任务** 中显著提升收敛速度。  

### 3) 模型压缩与高效微调  
- **共性**：在 **LLM／Transformer** 规模爆炸的背景下，各工作围绕 **参数稀疏、低秩、优化器改进** 三大维度，追求 **GPU/TPU 计算节约** 与 **推理时延降低**。  
- **差异**：  
  - **[9]** 通过 **Spectral Descent** 分析 **Shampoo** 与 **Muon** 的等价性，指出 **矩阵层结构** 对 **数据效率** 的根本贡献。  
  - **[10]** **RFID‑MoE** 利用 **Routing Frequency + Information Density** 进行 **分组专家** 的 **自适应秩分配** 与 **稀疏投影残差恢复**，在 **MoE‑LLM** 压缩上显著超越 **MoBE / D2‑MoE**。  
  - **[17]** **Sparse‑Layer SAM (SL‑SAM)** 将 **梯度上升/下降** 的层级选择建模为 **多臂老虎机**，在 **视觉、适中与大型语言模型** 上实现 **≈50%** 参数激活率下降，保持 **SOTA** 性能。  
  - **[42]** **MonoSoup** 只需 **单一检查点**，通过 **SVD** 的 **高能/低能** 方向加权实现 **ID‑OOD 平衡**，大幅降低 **模型集合** 的存储与训练成本。  
  - **
