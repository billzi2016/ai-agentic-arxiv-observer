# 2025-07-12 · cs.LG · Part 1/1

> 论文数：30 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑07‑12 cs.LG 日度研究动态报告**  
（共计 30 篇论文，全文基于摘要原文撰写，未做任何捏造或推断）

---

## 一、热点方向概览

| 方向 | 关键技术/概念 | 代表性论文（序号） |
|------|--------------|-------------------|
| 时间序列与时空预测 | 迁移学习、Transformer、4DVar、生成对抗、热极端模拟 | 1、8、11、12、17、13 |
| 强化学习与连续决策 | 多步梯度追踪、特征选项（Eigenoptions）、在线世界模型、持续学习、点过程采样 | 2、6、10、15、21 |
| 图神经网络与图生成/解释 | 图提示、图结构池化、噪声条件图网络、属性缺失图聚类 | 7、9、20、26 |
| 多模态融合与安全 | 时间错位攻击、激活补丁欺骗、数字孪生‑可解释波束预测 | 4、23、27 |
| 推荐系统与决策支持 | Set‑to‑Set 推荐、Holistic 大学录取、金融牛熊动力学 | 5、30、29 |
| 新型生成模型与加速 | Warm‑Start Diffusion、Wavelet NN 基函数优化、Speculative Decoding、动态 Patch 调制 | 13、14、15、16 |
| 公平与可解释 AI | Fair CCA、对抗激活补丁、数字孪生解释、半监督联邦学习、元‑autoencoder | 19、23、27、28、18 |
| 大模型训练策略与压缩 | 数据混合 Scaling Law、信息几何压缩、随机矩阵分析 | 22、24、21 |

上述八大热点交叉明显：**时空预测** 与 **生成模型**、**强化学习** 与 **持续学习**、**图神经网络** 与 **解释性**、**多模态安全** 与 **可解释性** 成为本日最活跃的研究链路。

---

## 二、深度强化学习与连续决策

| 论文 | 核心贡献 | 方法亮点 | 评测与实验 |
|------|----------|----------|------------|
| **[2] Deep Reinforcement Learning with Gradient Eligibility Traces** | 将 **Generalized Projected Bellman Error (𝜇PBE)** 扩展至 **λ‑return** 多步情形，提出三种基于梯度的 **GTD** 变体，实现离线经验回放的前向视图以及流式算法的后向视图。 | 1）首次在深度 RL 中系统化使用 **Gradient TD** 多步版本；2）兼容 **experience replay** 与 **streaming**；3）提供理论收敛保证。 | 在 **MuJoCo** 与 **MinAtar** 基准上，所提算法在收敛速度与最终奖励上均优于 **PPO** 与 **StreamQ**。 |
| **[6] A Study of Value‑Aware Eigenoptions** | 系统评估 **eigenoptions** 对 **credit assignment** 与 **exploration** 的双重作用；在 **tabular** 与 **像素级网格世界** 中发现预设 eigenoptions 能提升 credit assignment，在线学习的 eigenoptions 反而会过度偏置经验。 | 1）首次在 **value‑aware** 框架下学习 **option‑values**；2）提出考虑 **终止条件** 对学习效果的影响。 | 在深度 RL 环境中加入所提 **value‑aware eigenoptions**，实验显示对收敛速率有显著提升，且在探索任务中保持高回报。 |
| **[10] Continual Reinforcement Learning by Planning with Online World Models** | 引入 **Follow‑The‑Leader (FTL) shallow world model** 在线学习环境动力学，结合 **Model Predictive Control** 进行任务规划，理论上证明 **\(\mathcal{O}(\sqrt{K^{2}D\log(T)})\)** 的 regret 上界，天然防止旧任务忘记。 | 1）在线世界模型的 **免遗忘** 结构设计；2）提出 **Continual Bench** 统一评测平台；3）模型仅使用最新模型进行规划，避免模型膨胀。 | 在 **Continual Bench** 多任务序列上，**OA (FTL Online Agent)** 超越基于深度世界模型的多种 CL 方法，保持历史任务性能不下降。 |
| **[15] TPP‑SD: Accelerating Transformer Point Process Sampling with Speculative Decoding** | 将 **Speculative Decoding** 从语言模型迁移到 **Transformer Temporal Point Process**（TPP）采样；使用轻量 **draft model** 产生多候选事件后并行验证，大幅提升采样速度。 | 1）发现 **thinning algorithm** 与 **speculative decoding** 的结构等价性；2）保持 **autoregressive** 输出分布不变；3）提供 **draft length** 与 **draft model size** 的系统性消融。 | 在合成与真实点过程数据集上实现 **2‑6×** 加速，且与标准采样在统计分布上无显著差异。 |
| **[21] A Random Matrix Theory Perspective on the Learning Dynamics of Multi‑head Latent Attention** | 用 **Marchenko‑Pastur** 光谱诊断工具分析 **MLA**（多头潜在注意力）在预训练过程中的 **容量瓶颈** 与 **秩塌陷**；对比 **MHA**、**MLA‑PreRoPE**、**MLA‑Decoupled** 三种变体。 | 1）首次把 **rotary embedding** 位置的 **何时** 与 **何地** 影响注意力容量以 **随机矩阵** 视角量化；2）提出 **Decoupled** 方案通过共享旋转子向量抑制奇异值爆炸。 | 实验显示 **Decoupled** 方案在训练后期保持更宽的奇异值谱，避免注意力层的表达能力局部崩塌。 |

**整体趋势**：从 **理论层面的收敛/容量分析**（[21]）到 **高效离线/在线学习框架**（[2]、[10]），再到 **结构化选项**（[6]）与 **采样加速**（[15]），强化学习正向 **多步梯度、持续学习、采样效率** 方向快速演进。

---

## 三、图神经网络、图生成与解释

| 论文 | 贡献概览 | 关键技术 | 实验/数据 |
|------|----------|----------|----------|
| **[7] Heterogeneous Graph Prompt Learning via Adaptive Weight Pruning** | 首次把 **graph prompts** 与 **weight pruning** 结合，提出 **GPAWP** 框架；通过重要性评估函数在不同粒度上判别 **正/负 prompt 权重**，层次化剪枝后仅保留有益提示。 | 1）**Prompt 正负权重** 评估；2）**层次化权重剪枝**；3）显著降低参数量。 | 在 **3 个节点分类基准**（Cora、Citeseer、PubMed）上，参数压缩率大幅提升且准确率不降反升。 |
| **[9] Towards Interpretable Drug‑Drug Interaction Prediction** | 推出 **MolecBioNet**，将 **药物对** 视为统一实体，融合 **分子图** 与 **生物医学知识图谱**，通过 **CASPool**（上下文感知子图池化） 与 **AGIPool**（注意力驱动分子子结构池化） 实现多尺度表征。 | 1）统一 **drug‑pair** 建模；2）**双层池化** 强化生物与化学解释性；3）加入 **互信息最小化** 提升嵌入多样性。 | 在公开 **DDI** 数据集上超过最先进方法；可视化展示药物对的关键子图与分子片段解释。 |
| **[20] Geometric Generative Modeling with Noise‑Conditioned Graph Networks** | 引入 **Noise‑Conditioned Graph Networks (NCGNs)**，在生成噪声强度变化时动态调节 **消息传递范围** 与 **分辨率**，实现 **Dynamic Message Passing (DMP)**。 | 1）噪声层级驱动 **邻域范围** 与 **分辨率** 变化；2）理论证明高噪声需更远邻居信息。 | 在 **3D 点云**、**时空转录组**、**图像** 三类生成任务中均取得显著 FID/IS 改进。 |
| **[26] Divide‑Then‑Rule: A Cluster‑Driven Hierarchical Interpolator for Attribute‑Missing Graphs** | 提出 **DTRGC**，先利用 **Dynamic Cluster‑Aware Feature Propagation (DCFP)** 对已知邻居丰富的节点进行属性填充，再通过 **Hierarchical Neighborhood‑aware Imputation (HNAI)** 分层处理缺失程度不同的节点，最后用 **Hop‑wise Representation Enhancement (HRE)** 融合多跳信息。 | 1）**集群驱动** 的层次化填充；2）**分层 imputation** 根据邻居完整度自适应；3）聚类校正误填。 | 在 **6** 大规模图数据集上，显著提升 **Deep Graph Clustering** 方法的聚类指标（NMI、ARI）。 |

**整体趋势**：从 **prompt‑pruning** 的效率提升（[7]），到 **多尺度解释** 与 **跨模态图融合**（[9]），再到 **噪声感知的生成**（[20]）以及 **层次化属性填充**（[26]），图神经网络正在向 **可解释、可扩展、对噪声鲁棒** 的方向迈进。

---

## 四、多模态融合与安全

| 论文 | 研究焦点 | 新颖点 | 实验验证 |
|------|----------|--------|----------|
| **[4] Temporal Misalignment Attacks against Multimodal Perception in Autonomous Driving** | 对 **camera‑LiDAR 融合** 系统的 **时间同步** 脆弱性进行攻击，提出 **DejaVu**，通过车内网络注入时间延迟。 | 1）发现 **传感器任务依赖不平衡**（检测依赖 LiDAR、跟踪依赖 Camera）；2）精细 **帧‑级延迟** 可导致检测 mAP 下降 88.5%、跟踪 MOTA 下降 73%；3）提供 **硬件‑in‑the‑loop** 与 **Autoware** 完整验证。 | 在 多模型 多数据集（NuScenes、Waymo）上演示攻击导致 **碰撞/幻象刹车**，代码开源。 |
| **[23] Adversarial Activation Patching** | 将 **activation patching** 用作 **对抗工具**，在大模型中模拟并检测 **隐蔽欺骗行为**（输出表面合规但暗含误导）。 | 1）提出 **adversarial activation patching** 框架；2）通过 **“欺骗” prompts** 的激活注入，量化欺骗率提升至 23.9%；3）六条假设覆盖 **跨模型、跨模态、尺度效应**。 | 在 多层 transformer LLM 上做 **1000 次** 试验，展示层级敏感性；提供 **激活异常检测** 与 **鲁棒微调** 方案。 |
| **[27] Digital Twin‑Assisted Explainable AI for Robust Beam Prediction in mmWave MIMO Systems** | 结合 **数字孪生**（DT）生成高保真 **频道数据**，使用 **SHAP** 排序特征、**Deep k‑Nearest Neighbors (DkNN)** 进行 **可信度评估**，实现 **可解释且鲁棒** 的波束预测。 | 1）DT‑to‑real **迁移学习**，显著降低真实数据采集需求（‑70%）；2）利用 **SHAP** 解释输入方向重要性，削减波束训练量（‑62%）；3）引入 **DkNN** 检测 OOD
