# 2025-09-05 · cs.LG · Part 1/1

> 论文数：55 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑09‑05 cs.LG 研究动态报告  

**报告撰写原则**  
- 依据摘要原文，仅提炼已出现的信息，杜绝捏造或推断。  
- 所有专有名词、模型、数据集、方法均保留原英文写法。  
- 结构化呈现：热点方向 → 代表性工作 → 细分论文贡献（覆盖每篇）。  
- 对非专业读者提供简要科普解释，帮助理解技术要点。  

---

## 一、热点方向概览  

| 序号 | 热点方向 | 涉及论文（≈） |
|------|----------|----------------|
| 1 | **优化与训练效率**（第一阶优化、初始化、记忆压缩、分布式、低批量/大批量、能耗） | [1] NSF、[17] Depth‑Aware Init、[24] KVCompose、[42] MambaLite‑Micro、[32] SpikingBrain、[15] SAR / SAR²、[50] Large‑Batch FL、[28] FedSub、[27] RapidGNN、[4] VARMAformer、[33] Dual‑Branch Forgery、[41] Embedding Density |
| 2 | **表示学习与度量选择**（KL 之外的散度、混淆矩阵归一化、嵌入密度） | [3] Beyond I‑Con、[12] 矩阵归一化、[41] Embedding Density |
| 3 | **图神经网络的隐私与安全**（节点撤销、拓扑推断、防御） | [5] Graph Unlearning、[36] Topology Inference Attacks / PGR、[54] Pre‑Forgettable Prompt、[48] SG‑LoRA（涉及隐私零样本适配） |
| 4 | **时间序列与预测**（VARMA‑Transformer、混沌预训练、周期感知、神经算子） | [4] VARMAformer、[8] Scaling Law on Chaotic TS、[39] PLanTS、[20] HyPINO、[29] Amine Emission Monitoring |
| 5 | **物理信息网络（PINN / 神经算子）** | [13] NeuSA、[20] HyPINO |
| 6 | **强化学习、持续学习与能耗** | [6] ACED‑DQN、[26] Shift‑Before‑You‑Learn、[31] Greener DRL、[35] DRL‑PUT（广告推荐）、[46] FinXplore |
| 7 | **大模型长上下文与高效推理**（KV 压缩、稀疏、激活、位置编码） | [24] KVCompose、[32] SpikingBrain、[47] PoPE、[45] DASG‑MoE、[44] DreamPRM‑1.5、[48] SG‑LoRA、[54] Pre‑Forgettable |
| 8 | **多模态医学与临床数据**（生存分析、临床语义、EEG、癫痫、血清/脑电） | [18] ModalSurv、[10] Ontology‑Aligned Embeddings、[11] Blink Detection EEG、[25] CNN Pruning for Seizure、[51] DualAlign、[40] STL‑BNN |
| 9 | **安全与可解释检测**（网络攻击、图像伪造、网络入侵） | [30] KAN for AGC attacks、[33] Dual‑Branch Forgery、[9] TrailGate（入侵检测） |
| 10| **自监督 / 对比学习 / 迁移** | [2] CoVeR、[23] Foundations & FL survey、[34] Learning‑Accelerated ADMM、[38] Contextual‑Bandit Calibrated Recs、[43] Self‑Aligned Reward、[21] Fine‑grained vs Coarse Labels、[22] Adaptive Adversaries |
| 11| **硬件/系统层面**（卫星协同学习、LLM 硬件设计、微控制器部署） | [7] LLM vs EDA debate、[52] Federated Learning over LEO satellites、[42] MambaLite‑Micro、[32] SpikingBrain（非 NVIDIA 硬件） |
| 12| **其它创新**（软件并行化检测、结构化稀疏、化学/生物） | [55] 软件并行化点检测、[49] Group‑Valued RBM、[16] Proteins via BO in Embedding Space、[46] FinXplore、[14] Topology‑Aware Graph RL for Routing |

> **核心趋势**  
1. **把优化视为“频谱控制”或“信息融合”**（NSF、VARMA‑former、SAR、KVCompose），说明研究者正从传统的学习率/动量调度转向更细粒度的频域或结构域调节。  
2. **大模型的可部署性**（SpikingBrain、MambaLite‑Micro、KVCompose、PoPE）得到持续关注，重点在**内存压缩、稀疏化、硬件友好实现**。  
3. **隐私与可删除性**（Graph Unlearning、Topology‑Inference Attacks、Pre‑Forgettable）成为图神经网络与大模型的必答题，出现**Prompt‑based**、**Bi‑level**防御等新思路。  
4. **跨模态与医学数据**（ModalSurv、Ontology‑Aligned Embeddings、DualAlign）正从“多模态融合”转向“可解释、可迁移、可合成”三大方向。  
5. **能耗与可持续 AI**（Greener DRL、Test‑time Entropy Minimization、Energy‑aware ADMM、Large‑Batch FL）表明 **绿色 AI** 已进入主流评估指标。  

---

## 二、代表性工作详解  

### 1. 优化与训练效率  

| 论文 | 关键创新 | 任务/实验 | 结果亮点 |
|------|----------|-----------|----------|
| **[1] Natural Spectral Fusion (NSF)** | 将 **p‑exponent**（正/负指数）加入二阶矩项，实现 **频谱周期调度**；把优化器视为“频谱控制器”。 | 多个视觉/语言基准（CIFAR‑10/100、ImageNet、GLUE 等） | 同等学习率、固定超参下，测试误差普遍下降；在部分任务上 **只用 ¼ 训练成本** 即匹配基线。 |
| **[17] Depth‑Aware Initialization** | 将每层深度信息映射到可调方差，突破传统浅层/深层统一方差假设。 | CNN、Transformer 深层网络训练 | 在 20+ 网络上提升收敛速度，深层 (>100 层) 训练更稳定。 |
| **[24] KVCompose** | **Attention‑guided、层适配的复合 Token** 方式压缩 KV 缓存；保持统一张量布局，兼容现有推理引擎。 | LLaMA‑2‑13B 长上下文推理 | 记忆占用 **降低 55%‑70%**，精度保持 ≤ 0.2% 下降。 |
| **[32] SpikingBrain** | **线性/混合线性注意力 + 自适应脉冲神经元**；在 MetaX GPU 上实现 **非 NVIDIA** 大模型训练。 | 7B/76B 模型预训练（150B tokens） | 长序列 **100M‑4M** token 时 **Time‑to‑First‑Token** 加速 >100×；稀疏度 69.15%。 |
| **[15] SAR / SAR²** | **Sharpness‑aware Entropy Minimization** + **冗余/不公平正则**，解决 TTA 在小批量、混合分布下的崩溃。 | ImageNet‑C、DomainNet、CIFAR‑10‑C | 在 “wild” 场景下 **收敛更稳**，无显著计算开销。 |
| **[50] Large‑Batch FL** | **大批量同步** + **小批量/大批量混合调度**；在 ResNet‑50、VGG‑11 上实现显著泛化提升。 | ImageNet federated 训练 | 同等迭代次数下测试精度提升 **32.33%（ResNet） / 3.74%（VGG）**。 |
| **[28] FedSub** | **子空间投影 + 低维双变量**，降低通信、计算、内存消耗；理论收敛分析。 | CIFAR‑100、EMNIST 联邦实验 | 通信量减少 60%+，收敛速度提升 1.8×。 |
| **[27] RapidGNN** | **确定性采样 + 预取缓存**，显著降低远程特征拉取次数。 | OGB‑Products、Reddit‑Link | 训练吞吐提升 **2.46‑3.00×**，通信次数下降 **9.7‑15.4×**。 |
| **[4] VARMAformer** | 将 **VARMA**（AR+MA）特征提取器嵌入 **Cross‑Attention‑only Transformer**。 | 多个公开时间序列基准（ETTh1/2、Traffic） | 在多数数据集上 **超越 SOTA**（如 TimesNet、Informer）5%‑10% 的 MSE 改进。 |
| **[33] Dual‑Branch Forgery Detection** | 空间‑频率双路卷积 + Siamese 融合，兼顾计算与检测性能。 | CASIA‑2.0 | **77.9%** 精度，优于传统统计方法，且部署成本低。 |
| **[41] Embedding Density** | 在 **embedding space** 计算样本与训练分布的距离，得到 **无监督置信度**。 | ImageNet‑O、CIFAR‑10‑C | 过滤低密度样本后，整体准确率提升 **2‑4%**；对 OOD 检测友好。 |

> **科普解读**  
- **频谱视角**：传统优化器只调“步长”，NSF 让优化器在训练过程中主动 **强化/抑制低频或高频信息**，就像在音乐混音中调低或提升某一频段的音量。  
- **KV 缓存**：自回归大模型每生成一个 token，都要把前面所有层的 **key/value** 向量保存下来，长度随上下文线性增长。KVCompose 通过 **聚合低重要度 token** 成为 **复合 token**，在不改变模型结构的前提下大幅削减内存。  
- **大批量联邦**：在分布式学习里，一次“全局聚合”往往只用几百个样本（小批量），导致通信频繁。大批量把每轮本地计算的样本数提升至几千甚至上万，显著提升 **泛化**（因为梯度噪声更小），但需要防止 “大批量灾难”。文中提出的 **混合调度** 有效兼顾两者。  

---

### 2. 表示学习与度量选择  

| 论文 | 核心贡献 | 实验/数据集 | 关键发现 |
|------|----------|------------|----------|
| **[3] Beyond I‑Con** | 系统化探索 **KL 以外** 的统计散度（TV、JSD、bounded f‑divergence）在对比学习中的作用。 | DINO‑ViT 聚类、Supervised Contrastive、SNE 降维 | TV 距离 + PMI 取得 **聚类 SOTA**；JSD 替代 KL 可提升 **监督对比学习**；有界散度在 **SNE** 中提升可解释性。 |
| **[12] 矩阵归一化** | 使用 **Iterative Proportional Fitting** 实现 **双随机（bistochastic）归一化**，分离 “类别相似度” 与 “分布偏差”。 | CIFAR‑10、ImageNet、合成不均衡数据 | 归一化后可更直观地诊断模型错误来源，且与内部特征空间有几何对应关系。 |
| **[41] Embedding Density** | **训练集嵌入密度** 估计，直接用于 **置信度预测** 与 OOD 检测。 | 多种视觉数据集 | 与最先进的 OOD 方法相比，计算成本更低，且不需重新训练模型。 |

> **科普解读**  
- **KL 散度** 对称性差、无限大，容易导致优化不稳定。本文通过 **TV**、**JSD** 等更“友好”的度量，让模型在学习相似性时更稳健。  
- **双随机归一化** 通过反复对行列做比例校正，使得混淆矩阵每行每列之和均为 1，等价于在 **概率空间** 中对 “错误” 进行分解，帮助研究者看清是“类别相似导致误判”还是“数据分布不均”。  

---

### 3. 图神经网络的隐私安全  

| 论文 | 主要技术 | 场景/实验 | 结果 |
|------|----------|----------|------|
| **[5] Graph Unlearning** | 三种 **节点撤销** 方法：Class‑based Label Replacement、Topology‑guided Neighbor Mean Posterior、Class‑consistent Neighbor Filtering。 | Cora、Citeseer、PubMed | 在 **模型效用**、**撤销效用**、**效率** 三方面均优于现有方法，撤销单节点时间 < 0.1 s。 |
| **[36] Topology Inference Attacks & PGR** | 通过黑盒查询重建整体图结构；提出 **Private Graph Reconstruction (PGR)** 进行 **双层优化**，生成合成图对抗攻击。 | 多种 GNN（GCN、GraphSAGE） | PGR 减少拓扑泄漏 **≈ 80%**，模型精度下降 ≤ 1%。 |
| **[54] Pre‑Forgettable Models** | **Prompt‑based** 统一知识获取与删除；通过 **删除对应 Prompt Token** 完成即时忘记，避免权重改动。 | CLIP‑style 多模态模型 | 删除
