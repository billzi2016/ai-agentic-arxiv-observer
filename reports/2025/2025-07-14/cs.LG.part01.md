# 2025-07-14 · cs.LG · Part 1/1

> 论文数：85 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑07‑14 cs.LG 研究动态报告**  
（共 85 篇论文，全部基于公开摘要撰写，未作任何推断）

---

## Ⅰ. 当日热点方向概览  

| 序号 | 主题 | 代表性论文（标题） | 关键技术/模型 |
|------|------|-------------------|--------------|
| 1 | **大规模预训练与任务感知** | 1. *A Pre‑training Framework for Relational Data…*；4. *Task Priors: Enhancing Model Evaluation…* | Task Vector Estimation (TVE)、Task Priors、信息论视角 |
| 2 | **大语言模型（LLM）工程** | 2. *Rethinking Prompt Optimization…*；3. *Through the River: Schedule‑Free Methods…*；11. *Mechanistic Interpretability of LoRA‑Adapted LLMs…*；12. *Memorization Sinks…*；65. *GHPO: Adaptive Guidance for Stable and Efficient LLM RL*；84. *LaCache: Ladder‑Shaped KV Caching* | 自动 Prompt 优化、Schedule‑Free 训练、LoRA 细粒度解释、记忆体隔离、RL 训练 Curriculum、KV 缓存压缩 |
| 3 | **自监督/ foundation model 在专业领域的落地** | 5. *AdaBrain‑Bench*（BCI）；6. *TolerantECG*（心电）；22. *Towards Applying LLMs to Complement Single‑Cell Foundation Models*；45. *Operator Learning for Consolidation*；60. *Graph World Model* | 大规模 EEG/ECG 预训练、跨模态 LLM‑single‑cell 融合、DeepONet、图结构世界模型 |
| 4 | **时序/时空模型的新范式** | 7. *NeuTSFlow*（连续函数视角的时间序列）；21. *Forecasting Valley Fever*（GNN+时空）；27. *Wavelet‑Enhanced Neural ODE*（能源预测）；31. *Play Style Identification…*（微观 RTS）；32. *T‑GRAB*（Temporal Graph Benchmark）；44. *TAT*（Peak‑Demand 预测）；67. *GeoHopNet*（UAV 选址） | Neural Operator/Flow、时空图神经网络、Wavelet+ODE、稀疏空间注意力 |
| 5 | **联邦学习、隐私与模型异构** | 28. *MTF‑Grasp*、29. *Domain Borders Are There to Be Crossed*、39. *Convergence of Agnostic Federated Averaging*、43. *Feature Distillation for Model‑Heterogeneous FL*、56. *Split Happens* | 多层级联邦、持续少样本适配、agnostic FedAvg、特征蒸馏、函数秘密共享 |
| 6 | **可解释性、理论分析与安全** | 11. LoRA‑interpretability；12. Memorization Sinks；34. *A Graph Sufficiency Perspective*；63. *Flows and Diffusions on the Neural Manifold*；71. *Group‑Theoretic Analysis of Base Addition* | 统计充分性、记忆体隔离、神经流动、对称学习分析 |
| 7 | **高效模型压缩 / 计算节能** | 14. *Iceberg*（合成数据预训练 HLS）；24. *Compression Method for Deep Diagonal State Space Model*；49. *Energy Efficiency in AI for 5G*；66. *RFF‑GP‑HSMM*；84. *LaCache* | 合成数据增广、$H^2$‑降阶、知识蒸馏、随机傅里叶特征、KV 缓存压缩 |
| 8 | **生成式 AI 与化学药物发现** | 36. *Conditional Chemical Language Models…*（SAFE‑T） | 条件化学语言模型、片段特征归因 |
| 9 | **强化学习、离线 RL 与分布鲁棒** | 26. *Variance‑Reduced Cubic‑Regularized Newton*；78. *Multi‑Armed Sampling*；82. *Offline RL with Wasserstein Regularization* | 二阶策略优化、采样理论、Wasserstein 正则化 |
| 10 | **跨模态、工具编排与多模型融合** | 46. *Leveraging RAG‑LLMs for Urban Mobility*；61. *FusionFactory*；80. *Semantic Context for Tool Orchestration* | RAG、LLM‑日志融合、语义上下文带宽优化 |

> **整体趋势**：  
> - **任务感知预训练** 正在从单一目标转向 **任务空间建模**（TVE、Task Priors）。  
> - **LLM 训练/推理效率** 通过 **schedule‑free、KV 缓存压缩、梯度方差削减** 等手段实现大幅加速。  
> - **自监督 foundation model** 正广泛渗透 **医疗、脑机接口、材料化学** 等专业领域，并配套 **标准化基准**（AdaBrain‑Bench、TolerantECG）。  
> - **时空图/连续函数** 成为解决 **多尺度、长时依赖** 的新方向（NeuTSFlow、T‑GRAB）。  
> - **联邦学习** 正从“同构模型 + 同构数据”转向 **模型异构、非 IID、持续迁移**。  
> - **可解释性/安全性** 与 **压缩/节能** 并行发展，推动 **AI 在安全关键行业**（核能、医疗）落地。  

---

## Ⅱ. 代表性工作深度解读  

### 1️⃣ 任务感知预训练：**Task Vector Estimation (TVE)**  
- **核心贡献**：首次在 **关系型数据库** 场景中，引入 **任务向量** 作为预训练监督信号。通过在 **schema traversal graph** 上进行集合聚合，显式建模“下一窗口”的关系动态，并在信息论框架下证明 **任务引导的表示** 能保留更多与标签生成分布相关的信号。  
- **实验**：在 **RelBench** 基准上，TVE 超越所有传统预训练（如 GraphSAGE、GNN‑based）并显著提升下游 **SQL 推断、时序预测** 等任务。  
- **意义**：为 **异构任务空间**（Schema、时序、SQL 逻辑）提供统一的预训练目标，开启“任务先验”在数据库智能化的可能性。  

### 2️⃣ LLM Prompt 优化：**正负强化 + 迁移 (CPO)**  
- **技术亮点**：将 **文本梯度** 视为负强化，并引入 **正强化**（保留成功 Prompt 的有效片段）。采用 **反馈多样化**：聚合多次模型反馈，过滤离群噪声。  
- **迁移**：提出 **Continual Prompt Optimization (CPO)**，在不同 LLM 版本或 API 之间迁移 Prompt，避免直接迁移导致的性能退化。  
- **实验**：在 **GLUE、SuperGLUE** 等标准任务以及实际的模型切换场景中，CPO 在准确率、收敛速度、算力消耗上均超过多种强基线。  

### 3️⃣ Schedule‑Free (SF) 训练：**SF‑AdamW**  
- **理论**：通过 **隐式权重平均**（无需显式存储）解释 SF‑AdamW 能在无衰减阶段稳定收敛。  
- **改进**：提出 **Momentum‑Robust SF‑AdamW**，提升在大批次（> 8K）训练中的鲁棒性。  
- **实验**：在 **GPT‑3‑scale** 语言模型预训练任务上，与传统 cosine schedule 相比，SF‑AdamW 在相同计算预算下提升 **perplexity** 约 1.2% 并显著节约学习率调参成本。  

### 4️⃣ Task Priors：**全空间下游任务评估框架**  
- **创新**：把 **任务分布** 明确定义为概率转移过程，提出 **Task Priors**，可以在 **任务空间** 上计算模型的 **期望性能** 与 **方差**。  
- **价值**：为 **自监督学习（SSL）** 的评估提供理论上完整的 “全任务” 测度，突破传统只使用固定 benchmark 的局限。  

### 5️⃣ 脑‑机接口基准：**AdaBrain‑Bench**  
- **组成**：收录 **7 大类 13 项** 非侵入式 BCI 解码任务（如运动意图、情感分类），提供 **跨主体、跨实验、少样本** 三大迁移设置。  
- **工具链**：统一的 **task adaptation pipeline**（包含微调、线性探针、Adapter）以及 **多维评估指标**（准确率、跨域稳健性、计算成本）。  
- **影响**：首次提供 **公开、可复现、可扩展** 的 BCI 基准，为 **脑部 foundation model** 的比较与选型提供统一准则。  

### 6️⃣ ECG 基础模型：**TolerantECG**  
- **训练目标**：联合 **对比学习** 与 **自监督**，在 **噪声 ECG** 与 **缺失导联** 场景下学习 **共嵌入空间**，并使用 **知识检索文本报告** 进行跨模态对齐。  
- **成绩**：在 **PTB‑XL** 各种噪声水平和 **MIT‑BIH** 上均居前 1‑2 位，演示在 **缺导联** 情形下仍保持高诊断精度。  

### 7️⃣ 连续函数视角的时间序列：**NeuTSFlow**  
- **概念**：把离散观测看作 **噪声采样的连续函数族**，使用 **Neural Operator** 参数化 **函数族间的流 (flow)**，直接在 **函数空间** 学习历史 → 未来的转移。  
- **优势**：克服传统离散依赖的 **局部信息瓶颈**，在 **多变季节性、电力负荷** 等数据集上取得 **MAE/SMAPE** 均优于最新的 **Transformer、N‑BEATS**。  

### 8️⃣ 单细胞 RNA 聚类：**scSGC**  
- **创新点**：构建 **软图 (soft graph)**，边权采用 **非二值** 连续相似度，结合 **ZINB 自动编码器**、**双通道 cut‑inform** 嵌入以及 **最优传输聚类优化**。  
- **实验**：在 **10** 公开 scRNA‑seq 数据集上，击败 **13** 种 SOTA（包括 **Seurat、Scanpy、graphSAGE‑based）**，在 **ARI、NMI** 上提升 5‑10%。  

### 9️⃣ 记忆体隔离方法：**MemSinks**  
- **问题**：LLM 在大规模预训练后会 **不可分离地记忆** 敏感序列，难以后处理删除。  
- **方案**：为每条重复序列分配唯一 **记忆体 neuron 子集**（通过 **sequence identifier**），在训练/忘记阶段引导 **记忆体归聚**，实现 **记忆与通用能力的解耦**。  
- **结果**：在 **Billion‑parameter** LLM 上，能够在不显著削弱语言能力的前提下，删除目标序列的记忆，首次在真实数据上演示 **记忆体隔离** 可行。  

### 10️⃣ 联邦学习新范式  
- **MTF‑Grasp**（多层级 FL）：先挑选 **数据质量/数量较好** 的 “top‑level” 机器人训练种子模型，再下发至 **low‑level** 机器人，显著缓解 **非 IID、样本稀缺**。在 **Cornell、Jacquard** 数据集上提升 **8%**。  
- **Domain Borders Are There to Be Crossed**（FedAcross+）：冻结 **Backbone+Classifier**，仅在 **客户端** 训练 **Domain Adaptive Linear Layer**，实现 **少量目标样本** 的快速适配并支持 **流式** 更新。  
- **Agnostic FedAvg**：在 **随机客户端可用性**（非均匀、未知）下给出 **收敛率 $O(1/\sqrt{T})$** 的理论保障，并实证显示 **agnostic** 聚合优于加权聚合。  
- **Feature Distillation (FedFD)**：用 **正交投影层** 对不同结构客户端的 **特征空间** 进行对齐，克服仅用 **logit 蒸馏** 带来的 **知识偏差**，在异构模型聚合上超过所有现有 SOTA。  

---

## III. 按研究方向的系统梳理  

### A. 预训练、任务感知与评估  

| 论文 | 共同点 | 差异化亮点 |
|------|--------|-----------|
| 1、4、5、6、22、45、60 | 均聚
