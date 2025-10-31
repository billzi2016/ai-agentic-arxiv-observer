# 2025-10-26 · cs.LG · Part 1/1

> 论文数：54 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑10‑26 cs.LG 日度研究动态报告  

**报告撰写原则**  
- 完全依据摘要内容，严禁捏造信息。  
- 所有模型、数据集、方法名称保持原文（英文）不翻译。  
- 对专业术语进行科普式解释，帮助非专业读者把握核心贡献。  
- 结构化呈现：热点方向 → 代表性工作 → 新颖方法 → 值得关注的趋势。  

---  

## 1. 当日热点方向概览  

| 方向 | 涉及篇数 | 关键词（技术/任务） |
|------|----------|---------------------|
| **大模型训练·推理·安全** | 7 | GradLite、TALE、SeeDNorm、FastVLM、ELBO‑KTO、Feature‑Guided SAE Steering、TELL‑TALE |
| **图结构检索·学习·鲁棒性** | 7 | CORGII、RSNN、IsoNet++、RIDGE、RS‑Pool、If you want to be robust、Random Search Neural Networks |
| **离散/文本扩散模型** | 3 | CANDI、E2D2、ELBO‑KTO |
| **强化学习价值学习·安全** | 5 | Transitive RL、FlowCritic、Guardian、FAPO、Flawed‑Aware Policy Optimization |
| **可控 3‑D 生成 & 材料发现** | 3 | LAMP、LLEMA、LLEMA (进化搜索) |
| **在线学习·约束优化·元学习** | 7 | Optimal Anytime OCO、UCB‑type Expert Learning、Distributionally Robust Optimization (D‑DRO)、Last‑Iterate FTRL、Prediction‑Powered SSL、UCB‑type Budget‑Constrained Expert Learning、Distributed Multi‑Agent Bandits |
| **时序预测·异常检测** | 5 | CLEANet、Air Quality (LOESS‑ARIMA + CNN‑BiLSTM)、Long‑Term PM2.5 (DTW‑CNN‑GRU)、Traffic Flow Forecasting (STL+LSTM+ARIMA+XGBoost)、Clustering by Denoising (single‑cell) |
| **跨模态/系统/应用创新** | 8 | WebATLAS、Partitioned Human Supervision、Quantum Image Classification、Quanvolutional NN for Pneumonia、ST‑ViWT（CO₂ 重建）、Optimize Any Topology、Curvature Survey、S‑Chain（医学 VLM） |
| **理论综述/新概念** | 2 | A Theory of the Mechanics of Information、A Roadmap for Curvature‑Based Geometric Data Analysis |

从数量看，**大模型的记忆/计算优化**、**图检索与鲁棒学习**以及 **强化学习价值估计的生成视角** 是本日最活跃的三个子方向；而 **离散扩散模型**、**时序预测**、**跨模态应用** 亦出现多篇有竞争力的工作，显示出机器学习正向“高效/安全/可解释”与“跨领域落地”双轮驱动的趋势。

---  

## 2. 代表性工作细分  

下面按热点方向逐一展开，先概括共性，再对每篇论文的核心贡献、实验设置与创新点进行详细说明。  

### 2.1 大模型训练、推理与安全  

| 论文 | 核心贡献 | 方法特点 | 任务/基准 | 关键实验结果 |
|------|----------|----------|-----------|--------------|
| **[1] GradLite** | 首个**对优化器本身进行近似**的记忆友好训练框架，使 LLM 在激进丢弃激活的情况下仍可收敛。 | 两大技术：① 低秩 Jacobian 近似降低反向梯度维度；② 误差反馈校正累计近似误差，保持无偏且方差受控。理论证明收敛速率与 Adam 相同。 | 全参数微调（Full‑Fine‑Tuning）任务：MMLU、GSM8K、以及多语言/对话基准。 | 与 LoMo、GaLore、激活检查点等基线相比，优化器状态与激活内存削减 **最高 50%**，下游性能 **持平或更佳**。 |
| **[31] TELL‑TALE** | 在 **推理阶段** 通过 **任务感知层删减**（Task‑Aware Layer Elimination）实现 LLM 计算加速并提升性能。 | 通过少量任务特定搜索找到对该任务无贡献或有负面影响的层，直接在推理时删除，**无需重新训练**。 | 9 种下游任务、5 类模型（LLaMA、Mistral、Falcon 等），零‑shot与少样本均评估。 | 在保持或超越基线准确率的同时，计算成本下降 **约 15–30%**；与微调结合可再提升 **~5%**。 |
| **[32] SeeDNorm** | 为 Transformer 引入 **自适应动态归一化**，保留前向输入范数并对缩放系数做实时调节。 | 动态计算缩放系数 γ(输入) → 兼顾 RMSNorm 的梯度调节与输入幅度信息；提供梯度不稳定性的理论分析与缓解方案。 | 大模型预训练、视觉任务（ImageNet）以及 NLP 任务（GLUE）等多场景。 | 相比 RMSNorm 与 LayerNorm，整体 **精度提升 0.3–0.8%**，训练/推理无显著开销。 |
| **[19] FastVLM** | 首个 **自猜测解码（Self‑Speculative Decoding）** 通过 **轻量草稿模型** 与 **全模型非自回归校验** 的 imitation‑learning 框架。 | 草稿模型生成候选 token，完整模型一次性验证整个序列；利用 imitation network 把深入的全模型信息灌输给草稿模型。 | 多模态 VLM（如 BLIP‑2、Flamingo）在 VQA、图文检索等任务。 | 推理速度 **提升 1.55–1.85×**，性能下降 < 1%（BLEU、Accuracy 等指标）。 |
| **[46] ELBO‑KTO** | 为 **Diffusion LLM** 引入 **无配对偏好优化**：ELBO 近似 + Kahneman‑Tversky 目标（KTO）。 | 用 ELBO 替代不可得的 diffusion 对数似然；KTO 只需单向偏好（不成对），降低标注成本；加入方差‑减小技巧确保训练稳定。 | 在 LLaDA‑8B‑Instruct 上评估；基准偏好数据集 kto‑mix‑14k、UltraFeedback‑Binary。 | 调优后 **win‑rate 65.9% / 62.3%**（相对基线），在 GSM8K、MMLU 等推理任务上 **不劣于** 基线。 |
| **[54] Feature‑Guided SAE Steering** | 通过 **稀疏自编码器（Sparse AutoEncoder）** 的特征选择与对比提示，实现在 **不改权重** 前提下的安全性提升。 | 使用 AI‑Generated Prompts 数据集进行特征对比筛选；在 Llama‑3‑8B 上调节特征强度，兼顾安全与实用性。 | 安全测试采用 **Air Bench**、效用评估采用 **OpenHermes‑2.5** 数据集。 | 安全提升 **18.9%**，实用性提升 **11.1%**，展示 **安全‑实用** 可在同一次推理中双向优化。 |
| **[4] Towards Scalable Oversight via Partitioned Human Supervision**（不直接涉及模型训练，但提供 **监督标签弱信号** 的新框架） | 通过 **补充标签（complementary label）**——只说明“错误选项”而非正确答案，构建 **无真值监督** 的评价与训练方法。 | 推导无偏 top‑1 准确率估计；提出 **两种混合估计器**（普通+补充）并给出有限样本偏差界。 | 在大语言模型（GPT‑4‑style）上评估无需真值；并演示 **自改进 agentic AI**。 | 只需补充标签即可得到与真实标签同等方差的估计；实验表明可在 **不提供真值** 的情况下评估 LLM。 |

**共同趋势**：  
- **记忆/计算友好**：GradLite、SeeDNorm、FastVLM、E2D2（后文）等均围绕“在保持性能的前提下降低显存/算力”。  
- **任务感知裁剪**：TALE 与 TELL‑TALE 展示 **层级/结构可裁剪性**，为 LLM 部署提供灵活的资源‑性能平衡。  
- **安全‑效用共进**：Feature‑Guided SAE Steering 与 Partitioned Supervision 把 **安全约束** 融入模型使用流程，避免传统的“微调‑安全”高成本方案。  

---

### 2.2 图结构检索、表示学习与鲁棒性  

| 论文 | 核心贡献 | 方法亮点 | 实验/数据集 | 结果要点 |
|------|----------|----------|-------------|----------|
| **[2] CORGII** | 首个 **稠密图表示 → 稀疏离散 token** 的倒排索引框架，实现 **图检索** 的高效向量‑布尔混合打分。 | 1) 上下文密集图表征 → 可微离散化得到二进制码；2) **可训练 token 权重**（替代 TF‑IDF/BM25）；3) 支持 **token 扩展 + 多探测**（smooth trade‑off）。 | 与多向量图检索基线在 **Subgraph Isomorphism** 任务上比较。 | 在准确率‑效率上 **全面优于** 传统基线，尤其在大规模图库的 **查询延迟下降 30%+**。 |
| **[10] Random Search Neural Networks (RSNN)** | 用 **随机搜索 (random search)** 替代 **随机游走 (random walk)**，保证 **全节点覆盖**，大幅降低采样复杂度。 | 理论证明稀疏图只需 **O(log |V|)** 次搜索即可覆盖全部边；配合通用序列模型实现 **全同构不变**。 | 分子图、蛋白质网络基准；与 RWNN 对比。 | 在相同或更少（最高 16×）采样序列下，性能 **显著提升**（ROC‑AUC、PR‑AUC）。 |
| **[11] IsoNet++** | 将 **早期交互** 引入子图匹配，采用 **跨图消息传递** 与 **节点‑对伙伴交互** 实现多轮对齐迭代。 | 1) **Injective alignment** 引导跨图消息；2) **惰性更新** 跨轮次；3) 考虑 **边是否存在** 的 pair‑wise 交互信号。 | 多图检索数据集（包括场景图、分子指纹）。 | 与 IsoNet（晚交互）相比，检索准确率提升 **约 8–12%**，并证实三大创新均贡献显著。 |
| **[8] RIDGE** | 将 **图信息瓶颈 (GIB)** 拓展至 **输入‑目标双重去噪**，构建 **Joint Denoising** 的鲁棒 SGNN 框架。 | 采用可重参数化 + 变分近似实现 **输入 & 监督目标** 同时清洗；理论上能够在噪声层面保持信息瓶颈。 | 4 大签名图数据集（正负链接），多噪声水平。 | 在各种噪声下，**鲁棒性提升 10–18%**（相对基线），且可直接嵌入现有 SGNN。 |
| **[20] RS‑Pool** | 通过 **主奇异向量**（dominant singular vector）对节点嵌入矩阵进行 **池化**，提升图分类的对抗鲁棒性。 | 理论上推导 **flat pooling**（sum/avg/max）的上界，指出其在特定攻击下的脆弱性；RS‑Pool 通过 **奇异向量** 捕获全局结构。 | GCN 基线，攻击包括 Nettack、Meta‑attack、PGD。 | 在攻击下指标下降 **低于 5%**，而干净集上 **竞争或略优**。 |
| **[22] If You Want to Be Robust, Be Wary of Initialization** | 揭示 **权重初始化** 与 **训练轮数** 对 GNN（及更广义 DNN）对抗鲁棒性的决定性影响，提供 **上界** 与 **经验性验证**。 | 建立理论框架，证明 **初始化方差/偏置** 与 **攻击成功率** 成正相关；实验覆盖多模型、多数据集。 | Cora、Pubmed、Reddit、OGB‑MolPCBA 等。 | 选对初始化可在同等干净精度下 **提升
