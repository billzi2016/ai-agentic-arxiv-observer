# 2024-04-30 · cs.LG · Part 1/1

> 论文数：54 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑04‑30 cs.LG 每日科研动态报告  

**文献总量**：54 篇  
**报告原则**  
- 仅依据摘要撰写，严禁臆测。  
- 保留所有专有名词、模型、数据集、方法原文（英文）不译。  
- 对同一研究方向的论文先归纳共性，再逐篇点出独特贡献与实验设置。  
- 内容面向非专业读者，附带科普解释，力求信息密度高、结构清晰。  

---

## Ⅰ. 当日热点研究方向概览  

| 方向 | 涉及论文（编号） | 关键问题 | 代表性技术/模型 |
|------|------------------|----------|----------------|
| **多模态/对比学习新表征** | 2、34、45 | 单点嵌入难以捕获实例间丰富相似度结构 | **Weighted Point Set Embedding**、**PAODING（数据无关剪枝）**、**Active‑Subspace‑based UQ** |
| **时序/图神经网络对非均匀采样的建模** | 19、36、38、42、48、49 | 传统方法假设规则采样，实际常见不规则、缺失、跨模态数据 | **Temporal Graph ODE (TG‑ODE)**、**BrainODE（ODE + 图）**、**Graph‑based semantic type detection**、**Dimension‑regularized graph embedding** |
| **强化学习/离线 RL 与多任务数据共享** | 9、14、52 | 数据覆盖不足导致离线 RL 性能受限；跨任务共享易产生分布偏移 | **Pessimistic Value Iteration (PVI) + MTDS**、**Continual Model‑based RL for wireless optimisation**、**Sub‑optimal Data Pre‑training (SDP)** |
| **安全、鲁棒与可信 AI** | 10、13、22、27、29、50、51 | 对抗样本、后门、概念漂移、模型可信度等威胁 | **Focused Backdoor (FB‑FTL)**、**AttackBench（公平对比框架）**、**URVFL（垂直联邦未检测攻击）**、**Provably Robust Conformal Prediction (RSCP+)**、**Harmonic LLMs**、**KD 低忠诚度机制** |
| **可解释性 / 解释生成** | 20、35、33、30 | 解释方法缺乏稳健性、可视化或拓扑视角 | **Robust Counterfactual Witnesses (RCW)**、**改进的 SHAP**、**Kolmogorov‑Arnold Networks (KAN)**、**神经网络的拓扑分类** |
| **训练动力学、优化理论** | 4、31、51、30、32 | 大模型训练行为（锐化、边缘稳定性、特征学习） | **Conservative sharpening & stochastic edge of stability**、**Lazy vs Rich regimes (μP)**、**局部Lyapunov 指标预测最终损失**、**Curvature‑Aligned FL (CurvFed)** |
| **物理信息融合的机器学习** | 21、23、41、45、47、48、49、54 | 纯数据驱动难以满足物理一致性或缺少高质量观测 | **PIML Survey**、**Data‑driven Invertible Neural Surrogates**、**PKINNs**、**GMC‑PINNs**、**基于头动参数的呼吸波形估计**、**卫星影像+网络性能预测**、**水表深度 ML** |
| **模型规模与计算成本** | 16、33、34、54 | 计算资源限制与模型性能的关系 | **More Compute Is What You Need**（统一 scaling law） 、**KAN**（无需线性权重的高效网络） 、**PAODING**（数据无关剪枝） |
| **应用层面：航空、交通、气象、医疗等** | 1、5、7、8、15、17、24、28、40、46、53 | 领域特化模型的精度提升、风险评估、实时预测 | **增强型 CNN‑LSTM 航迹预测**、**MAP‑Former 预测协方差**、**TFGNN（无需训练）**、**堆叠状态/无状态 LSTM/GRU 风速预测**、**EEG 功能连通性 + GCN**、**Kernel Exchange Algorithm**、**邻域效应选择偏差**、**量子控制微分方程**、**3D CNN + VAE 预测听力损失**、**CABA‑DA 跨块域适应**、**SPO 对齐 LLM** |

---

## Ⅱ. 代表性工作及核心贡献（按主题细分）

### 1. 多模态与对比学习的表征创新  
| 编号 | 题目 | 主要贡献 | 方法细节 | 实验验证 |
|------|------|----------|----------|----------|
| **[2]** | *Weighted Point Set Embedding for Multimodal Contrastive Learning Toward Optimal Similarity Metric* | 提出 **加权点集（weighted point sets）** 作为跨模态实例的表示，克服单点嵌入难以捕捉实例间相似结构的局限。 | 1）理论上证明 **对称 InfoNCE** 的最优相似度等价于点互信息（PMI）。 2）构建 **加权点集相似度** 并证明其能实现信息论意义上的最优相似度。 3）在 CLIP 类文本‑图像预训练上实现更优的下游分类性能。 | 在常用多模态基准（如 MS‑COCO、Flickr30K）上对比 CLIP，展示显著提升；提供上界风险分析证明理论优越性。 |
| **[34]** | *PAODING: A High‑fidelity Data‑free Pruning Toolkit for Debloating Pre‑trained Neural Networks* | 首个 **数据无关** 剪枝工具箱，通过 **迭代神经元删除影响评估** 自动找出对输出层影响最小的神经元。 | ① 动态度量每个神经元对输出的贡献；② 在不使用任何标注数据的前提下执行剪枝；③ 兼顾 **测试精度** 与 **对抗鲁棒性**。 | 在 CIFAR‑10/100、ImageNet 上对 ResNet、VGG 等模型实现 30%–50% 参数削减，保持或略提升精度；对 FGSM、PGD 对抗攻击的鲁棒性基本不降。 |
| **[45]** | *Leveraging Active Subspaces to Capture Epistemic Model Uncertainty in Deep Generative Models for Molecular Design* | 在 **JT‑VAE** 生成模型上构建 **低维主动子空间**，用以近似高维后验，从而评估 **认知不确定性**。 | ① 通过活跃子空间投影得到少量关键参数；② 对这些参数进行贝叶斯后验采样；③ 不改动原网络结构，直接在已训练模型上使用。 | 在 QM9、ZINC 数据集上展示不确定性估计能帮助分子优化过程避免陷入局部最优；与 Monte‑Carlo dropout 对比，计算成本下降约 80%。 |

### 2. 时序 / 图神经网络处理不规则采样  

| 编号 | 题目 | 贡献要点 | 关键技术 | 数据/实验 |
|------|------|----------|----------|----------|
| **[19]** | *Temporal Graph ODEs for Irregularly‑Sampled Time Series* | 首次将 **常微分方程 (ODE)** 与 **图神经网络** 融合，以连续时间的形式建模 **不规则图序列**。 | 采用 **Neural ODE** 框架学习时间导数；空间层用 **GNN** 捕获节点关系；支持任意采样间隔。 | 在 **Wikipedia‑IP、Reddit, 以及物理系统（Power Grid）** 上对比 TGN、JODIE，提升 3%–5% AUC。 |
| **[36]** | *BrainODE: Dynamic Brain Signal Analysis via Graph‑Aided Neural Ordinary Differential Equations* | 将 **ODE** 与 **图卷积** 结合，针对 **fMRI BOLD** 的缺失、非均匀采样与时间对齐问题，实现 **连续时间重建**。 | ① 学习初始隐状态；② 用 **Graph‑ODE** 直接对不规则时间点进行积分预测；③ 自动修复缺失采样。 | 在 **ABIDE、ADNI** 等大规模脑功能数据集上，显著提升时间序列预测 RMSE（约 15%）并改善诊断分类 AUC。 |
| **[42]** | *Bypassing Skip‑Gram Negative Sampling: Dimension Regularization as a More Efficient Alternative for Graph Embeddings* | 重新审视 **负采样 (SGNS)** 的几何本质，提出 **维度正则化 (dimension regularization)** 替代节点级负采样，实现 **更高效率、相同或更好性能**。 | 理论证明 SGNS 在接近崩塌时等价于对每个维度进行 **再中心化**；提出通用 **维度正则化框架**。 | 在线实现 **LINE、node2vec** 的改进版，GPU 内存降低 33%，训练时间缩短 23%；在 **link prediction**（AUC）上保持或提升 2%‑4%。 |
| **[48]** | *Machine Learning‑based Estimation of Respiratory Fluctuations … using BOLD fMRI and Head Motion Parameters* | 证明 **头动参数** 包含呼吸信息，使用 **CNN** 同时利用 **BOLD 信号 + 头动** 重建呼吸波形。 | ① 多通道输入（运动参数+BOLD）；② CNN 端到端回归；③ 对比单模态基线提升 12%‑18% 相关系数。 | 在 **Human Connectome Project** 938 受试者上测试，显示可在无呼吸仪情况下可靠估计呼吸波形。 |
| **[49]** | *Context‑Aware Mobile Network Performance Prediction Using Network & Remote Sensing Data* | 将 **卫星遥感影像** 与 **历史网络性能** 融合，用于 **冷启动** 场景下的网络 KPI 预测。 | 1）多模态特征提取（CNN + 时间序列） 2）空间‑时间图神经网络统一建模 3）跨地区通用性实验。 | 在美国东部与西部 3 种运营商数据上，RMSE 降低约 20%，在新建基站的首次 KPI 预测准确率 > 85%。 |

### 3. 强化学习、离线/多任务数据共享  

| 编号 | 题目 | 创新点 | 方法细节 | 实验/数据 |
|------|------|--------|----------|----------|
| **[9]** | *Pessimistic Value Iteration for Multi‑Task Data Sharing in Offline Reinforcement Learning* | **不择数据选择** 的多任务离线 RL，利用 **ensemble‑based 不确定性** 进行 **悲观价值迭代**，解决跨任务分布漂移。 | ① 共享全部数据集，构建 **统一 MD‑MDP**；② 用 **置信上界 (UCB)** 对价值进行悲观估计；③ 理论证明最优间隙仅随 **期望覆盖率** 相关。 | 发布 **MTDS benchmark**（三大域：MuJoCo、CARLA、Mini‑Grid），在 8/10 任务上超越 SOTA（CQL、ATAC）10%‑30% 贡献。 |
| **[14]** | *Continual Model‑based Reinforcement Learning for Data Efficient Wireless Network Optimisation* | 通过 **持续学习** 将 **控制策略** 快速迁移到新基站，显著缩短部署时间。 | 1）**模型‑基 RL** 使用 **state‑action‑reward** 预测吞吐率；2）**参数共享** + **增量微调**（两倍加速） 3）保持性能不下降。 | 在 **系统仿真**（4 种网络场景）中，部署时间 2× 缩短，收益与全新训练基线持平。 |
| **[52]** | *Leveraging Sub‑Optimal Data for Human‑in‑the‑Loop Reinforcement Learning* | 引入 **Sub‑optimal Data Pre‑training (SDP)**，利用 **无奖励、低质量轨迹** 进行 **奖励模型的预训练**，显著降低人类标注成本。 | ① 低质量轨迹全部标记为 **环境最小奖励**；② 先行预训练奖励网络，再进入人类偏好微调；③ 兼容标量 & 偏好两类 RL。 | 在 **Mujoco‑Walker、Robot‑Hand** 任务中，使用 SDP 后人类交互次数降低 40%‑60%，最终成功率提升 5%‑12%。 |

### 4. 安全、鲁棒与可信 AI  

| 编号 | 题目 | 关键安全问题 | 核心方法 | 主要实验结论 |
|------|------|--------------|----------|--------------|
| **[10]** | *Let's Focus: Focused Backdoor Attack against Federated Transfer Learning* | FTL 中 **特征学习已在服务器完成**，导致传统后门攻击失效。 | 结合 **可解释 AI（XAI）** 与 **数据蒸馏**：① 用 XAI 找到触发器的最佳局部位置；② 在 **分类层** 注入压缩的后门信息。 | 在 CIFAR‑10 上实现 **80%** 成功率，且对 **NormClip、Krum** 等防御仍有效。 |
