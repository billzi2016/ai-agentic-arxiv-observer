# 2024-07-22 · cs.LG · Part 1/1

> 论文数：51 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑07‑22 cs.LG 每日研究动态报告  

**总览**：本日共收录 51 篇 cs.LG（机器学习）论文，涉及 **联邦学习安全与效率、模型压缩与大模型推理、解释性与可解释 AI、鲁棒性与分布迁移、图神经网络大规模训练、离散生成模型、强化学习在真实系统中的多目标优化** 等多个热点方向。以下按主题进行结构化梳理，先概括共性趋势，再逐篇概述核心贡献，并针对同一方向的多篇工作给出共性、差异与亮点。

---

## Ⅰ. 热点方向概览  

| 方向 | 代表性工作（题目） | 主要创新点 | 研究意义 |
|------|-------------------|-----------|----------|
| **联邦学习：安全、鲁棒、个性化 & 资源高效** | *Poisoning with A Pill*、*Tackling Selfish Clients*、*The Diversity Bonus*、*Resource‑Efficient Federated Multimodal Learning*、*A New Theoretical Perspective on Data Heterogeneity*、*Parallel Split Learning with Global Sampling* | - 通过“pill”子网提升攻击隐蔽性；<br>- 通过鲁棒统计恢复自私客户端的真实更新；<br>- 引入多样性驱动的正负吸引‑排斥机制；<br>- 层级/渐进式训练降低内存/通信；<br>- 提出“异质性驱动的伪‑Lipschitz”假设，削弱理论收敛上界的保守性；<br>- 采用全局抽样消除客户端数目对批大小的影响 | 为联邦学习在真实异构、资源受限环境中的落地提供 **安全防护、鲁棒聚合、资源节约** 三重保障，且理论‑实验结合更具说服力。 |
| **大模型推理/训练效率与压缩** | *Attention Is All You Need But You Don't Need All Of It For Inference*、*RazorAttention*、*Inverted Activations*、*Weights Shuffling for Improving DPSGD*、*Mini‑Sequence Transformer*、*Sparse High Rank Adapters (SHiRA)*、*Comprehensive Study on Model Compression* | - 只删减部分 Attention/MLP 层即可获得显著加速；<br>- KV‑Cache 只保留“检索头”并用补偿 token 恢复信息；<br>- 反向存储激活的输出而非输入，节约一半激活内存；<br>- 随机权重置（shuffling）提升 DPSGD 隐私‑效用；<br>- 将长序列切成 mini‑sequence 并配合激活重算，实现 12× 更长上下文；<br>- 只调 1‑2% 基模型权重的稀疏高秩适配器，兼容 LoRA；<br>- 系统性对量化、剪枝、低秩适配进行实验评估 | 针对 **LLM 推理与训练的“算力/显存瓶颈”** 进行多角度突破，体现了 **无需重新训练、即插即用** 的实用取向。 |
| **解释性 / 可解释 AI** | *LLMExplainer*、*AIDE*、*A Survey of XAI in Financial Time Series* | - 将大型语言模型（LLM）嵌入 GNN 解释网络，充当贝叶斯推断模块，缓解数据稀缺导致的学习偏差；<br>- 根据解释意图（正确/错误/模糊）提供对立/多样样本解释；<br>- 对金融时间序列的 XAI 方法进行系统分类与评估 | 把 **大语言模型、贝叶斯推断与可解释性需求** 融合，推动解释方法向 **更细粒度、意图驱动** 演进。 |
| **鲁棒性、缺失传感器、分布迁移** | *Increasing the Robustness of Model Predictions to Missing Sensors*、*Latent Adversarial Training*、*Model editing for distribution shifts in uranium oxide analysis*、*Reconstructing Training Data From Real World Models Trained with Transfer Learning* | - 两种针对多传感器缺失的鲁棒学习策略（输入传感器 dropout、集成不变模型）；<br>- 目标导向的 LAT 能在不显著增加计算成本的情况下提升对 jailbreak、后门等有害行为的防御；<br>- 通过模型编辑快速适应仪器或环境导致的分布漂移；<br>- 在特征嵌入空间对高分辨率图像模型进行逆向重建，揭示了转移学习的隐私泄露风险 | 为 **真实感知系统、工业检验** 以及 **大模型隐私风险** 提供了 **方法学与风险评估** 双重视角。 |
| **大规模图学习** | *GraphScale*、*LLMExplainer*（间接涉及图解释） | - 将 “数据存储工作者” 与 “训练计算工作者” 解耦，实现对十亿节点图的高效分布式训练；<br>- 通过异构节点/边抽样流水线，显著降低通信开销 | 解决了 **图神经网络的瓶颈（存取、通信）**，让 **十亿级别图** 成为可训练对象。 |
| **离散生成模型** | *Discrete Flow Matching* | - 首创离散流匹配框架，支持不同概率路径、提供噪声/去噪采样公式；<br>- 规模 up‑to 1.7B 参数模型在 HumanEval/MBPP 上取得接近自回归模型的性能 | 为 **代码、离散序列等非连续数据** 提供了 **非自回归、效率更高** 的生成方案。 |
| **强化学习：多目标、约束、真实业务** | *MODRL‑TA*、*Exterior Penalty Policy Optimization*、*LICORICE*、*Exploring and Addressing Reward Confusion*、*Comprehensive Overview of Reward Engineering* | - 多目标 Q‑学习 + 跨熵方法实现电商搜索流量分配；<br>- 使用外部罚函数 + 自适应 penalty 网络实现约束强化学习的收敛保证；<br>- 仅用少量概念标签实现可解释 RL；<br>- 通过偏好传递的传递性消解离线 RLHF 中的奖励混淆；<br>- 系统性梳理奖励工程技术并指出其在真实场景中的瓶颈 | 强调 **业务价值（流量、约束、解释）** 与 **算法安全/鲁棒** 的结合，突显 RL 正从理论向 **工业落地** 迁移。 |
| **理论新视角** | *Empirical Capacity Model for Self‑Attention*、*A New Theoretical Perspective on Data Heterogeneity*、*Revisiting Score Function Estimators for k‑Subset Sampling* | - 通过合成数据和常规训练算法给出 Transformer 的经验记忆容量模型；<br>- 用更弱的 “伪‑Lipschitz” 假设解释 FedAvg 在强异构下仍可收敛；<br>- 采用离散傅里叶变换高效计算 k‑subset 分布的 score function，并用控制变量降低方差 | 为 **大模型容量、联邦学习收敛、离散采样** 等核心概念提供 **可量化、可验证** 的新理论工具。 |
| **其他新颖应用** | *Fever Detection with Infrared Thermography*、*Planning in a recurrent neural network that plays Sokoban*、*Spatial‑Temporal Cross‑View Contrastive Pre‑training*、*Improving probabilistic forecasts of extreme wind speeds*、*Transformer‑based Capacity Prediction for Lithium‑ion Batteries* | - 将机器学习特征工程与红外热成像相结合，实现 0.2223 RMSE 的体温预测；<br>- 揭示 RNN 在 Sokoban 中的因果计划表示，并通过循环“踱步”提升长期规划；<br>- 跨视角对时空签到序列做对比学习，提取空间主题与时间意图；<br>- 使用加权 CRPS 训练后处理模型提升极端风速概率预报；<br>- 用 Transformer+扩增数据提升电池容量预测的鲁棒性 | 展示机器学习在 **公共卫生、游戏智能、位置服务、气象预报、能源管理** 等跨学科场景的最新突破。 |

---

## Ⅱ. 代表性工作深度解析  

### 1. 联邦学习安全与资源高效  

#### 1.1 *Poisoning with A Pill*  
- **核心问题**：联邦学习因为客户端模型更新的隐蔽性，常被恶意客户端通过 **模型毒化** 攻击。现有防御仅关注整体统计特征，容易被细粒度攻击绕过。  
- **创新方法**：提出 **三阶段“药丸”（pill）攻击**：①**pill construction**——构造一个结构新颖且参数量极小的子网；②**pill poisoning**——将已有毒化梯度注入该子网；③**pill injection**——在联邦训练中将该子网作为隐藏载体注入全局模型。  
- **实验表现**：在 IID 与非 IID、跨 Silo 与跨 Device 场景中，攻击成功率提升 **2–7 倍**（错误率），且 **规避所有主流防御**（如异常检测、聚合过滤）。  
- **意义**：揭示了现有防御对 **模型冗余** 的忽视，呼吁更细粒度的 **参数级防御** 与 **子网检测**。  

#### 1.2 *Tackling Selfish Clients in Federated Learning*  
- **核心问题**：部分客户端“自私”地只想让全局模型倾向于自己的本地数据分布，导致整体性能下降。  
- **方法概览**：提出 **RFL‑Self**：在每轮聚合前，用 **中位数范数（median of norms）** 估计自私客户端的真实更新；将该估计值恢复后再参与全局聚合。  
- **实验**：在 MNIST、CIFAR‑10 上，仅 2% 的自私客户端即可导致 **准确率下降 36%**；RFL‑Self 能把下降幅度降至可接受水平且不牺牲全局模型质量。  

#### 1.3 *The Diversity Bonus*  
- **核心假设**：在高度非 IID 场景下，传统的 **相似度加权聚合** 可能导致信息孤岛，因为只利用了相似客户端的知识。  
- **新机制**：**DiversiFed** 同时 **拉近相似模型、推开不相似模型**——通过一个基于 **模型相似度的自适应 loss** 实现。无需事先知道数据分布。  
- **结果**：在多个数据集上实现 **对不相似客户的知识迁移**，整体准确率 **显著超过** 现有 PFL 方法。  

#### 1.4 *Resource‑Efficient Federated Multimodal Learning via Layer‑wise and Progressive Training*  
- **挑战**：多模态联邦学习需为每种模态准备独立编码器，导致 **内存/通信开销巨大**。  
- **方案**：**LW‑FedMML** 将训练拆分为 **层级阶段**，每次只同步部分层，显著降低每轮的 **显存、FLOPs 与通信带宽**（分别最高 **2.7×、2.4×、2.3×**）。  
- **Prog‑FedMML**：在资源稍宽裕的情况下，采用 **渐进式** 训练以进一步提升性能。  

#### 1.5 *A New Theoretical Perspective on Data Heterogeneity in Federated Optimization*  
- **理论突破**：引入 **heterogeneity‑driven pseudo‑Lipschitz** 假设，代替传统的 **local Lipschitz**，使得对 **梯度散度** 与 **本地 Lipschitz** 的依赖显著减弱。  
- **收敛上界**：对 FedAvg 以及其变体，给出更紧的上界；在 **局部目标为二次函数** 时还能证明 **FedAvg 在极端梯度散度下仍优于 mini‑batch SGD**。  
- **实验**：在真实联邦数据集上验证理论预测与实际收敛趋势高度吻合。  

#### 1.6 *Parallel Split Learning with Global Sampling*  
- **痛点**：传统 Parallel Split Learning 中 **全局批大小** 随客户端数线性增长，导致 **梯度噪声下降、训练不稳定**。  
- **创新**：**GPSL** 采用 **服务器驱动的全局抽样**：保持批大小不变，且每个客户端根据全局比例表确定本地抽样量，彻底消除客户端数目对批大小的影响。  
- **效果**：在 CIFAR‑10/100、ResNet‑18/34 上实现 **中心化训练水平的准确率**，且 **训练时间显著缩短**（因不必等所有客户端耗尽数据）。  

---

### 2. 大模型推理与训练效率  

| 论文 | 关键技术 | 主要收益 | 适用场景 |
|------|----------|----------|----------|
| *Attention Is All You Need But You Don't Need All Of It For Inference of Large Language Models* | 通过 **层级/注意力删减**（Drop attention layers, drop MLP layers） | 在 Llama‑2‑13B 中删掉 33% 注意力层，仅 **1.8%** 性能下降，显著加速 | LLM 推理加速、边缘部署 |
| *RazorAttention* | 把 **检索头（retrieval heads）** 的 KV‑Cache 完整保留，**非检索头** 丢弃远程 token，加入 **补偿 token** | KV‑Cache 大小 **>70%** 减少，性能几乎无损，兼容 FlashAttention | 长上下文 LLM 推理，显存受限的服务器 |
| *Inverted Activations* | 前向保存 **激活输出** 而非输入，用 **逆函数近似** 进行反向传播 | 每层只保存 **1 个张量**，显存需求约减 **50%**，对 GPT/BERT/LLaMA 等 Transformer 有效 | 训练大模型、显存受限的 GPU/TPU 环境 |
| *Weights Shuffling for Improving DPSGD in Transformer‑based Models* | 在 **DPSGD** 中加入 **随机权重置（shuffle）**，利用梯度轨迹的额外随机性提升隐私/效用 | 在相同 DP 预算下实现 **更高精度**，并提供了 **近似隐私审计** 的理论/实验支持 | 隐私保护的大模型训练（如医疗、金融） |
| *Mini‑Sequence Transformer* | 将超长序列切割成 **mini‑sequence**，配合 **激活重算**，保持梯度完整性 | 对 Llama‑3‑8B 实现 **12×** 长上下文，训练吞吐量和收敛速度不下降 | 大语言模型的长文档理解、代码生成等需要极长上下文的任务 |
| *Sparse High Rank Adapters (SHiRA)* | 只在 **1‑2%** 基模型权重上进行高秩稀疏适配，保留原始权重不变，兼容 LoRA/DoRA | 在 LLM 与 LVM 上 **显著优于 LoRA**，且无推理开销 | 多任务/
