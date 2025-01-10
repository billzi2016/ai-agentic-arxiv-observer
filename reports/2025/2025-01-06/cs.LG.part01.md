# 2025-01-06 · cs.LG · Part 1/1

> 论文数：49 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑01‑06 cs.LG 每日研究动态报告  

**信息来源**：本报告基于 arXiv 当日（2025‑01‑06）在机器学习（cs.LG）分类下的 49 篇论文标题与摘要，严格遵循原文信息，未进行任何捏造或推断。  

---

## Ⅰ. 当日热点方向概览  

| 方向 | 涉及篇数 | 主要研发动机 |
|------|----------|--------------|
| **模型产权保护 & 版权水印** | 1 | 评估并恢复基于后门的 DNN 水印在微调过程中的持久性。 |
| **模型压缩 & 知识蒸馏** | 2 | 提出 KD‑AIF 自适应影响权重的蒸馏框架；以及基于后门水印的恢复方法。 |
| **强化学习新范式** | 2 | “Horizon Generalization” 关注目标距离的泛化；FLEXplore 为 PAMDP 提供灵活的探索模型。 |
| **图神经网络 (GNN) 隐私/可解释/可靠** | 7 | 包括 Graph Unlearning 基准 OpenGU、Rank‑based Conformal 训练、低通‑高通对比学习 LOHA、子图采样 HyMN、可信度提升 RCP‑GNN、图谱去噪 DarkFarseer、图不确定性分析。 |
| **联邦学习公平性 & 通信效率** | 3 | AFed 系列在无中心数据的情况下实现组公平；OTA‑FFL 通过空中计算实现公平多目标聚合；从拓扑推断角度审视去中心化 FL 的隐私泄露。 |
| **时间序列与时序预测** | 7 | 包括 Sequence Complementor、ERKG、Skillful 高分辨率降水预报、TabPFN‑TS、Sensorformer、从稀疏到稠密的事件响应以及基于 Diffusion 的条件互信息采样。 |
| **大模型推理/解释/极限评估** | 5 | 随机抽样语言推理任务、ChronoSense 时间间隔基准、MIUB‑驱动的 LoRA 缩放律、Self‑Attention 类别论、Diffusion Posterior Sampling。 |
| **经典理论与结构约束** | 3 | ReLU 网络凸性判定、Convex Neural Networks 超出 ICNN 边界、Stable Matching 在两边市场的不确定学习。 |
| **向量量化 & 检索** | 1 | QINCo2 通过改进隐式神经码本提升大规模向量压缩与搜索。 |
| **模型压缩的可微剪枝** | 1 | Solution‑Path Pruning (SPP) 通过微分包含实现任意稀疏度的单次剪枝。 |
| **新训练范式** | 2 | Scalable Forward‑Forward (FF) 替代 B​P 进行层级独立训练；Deep‑Relative‑Trust‑based Diffusion (DRT) 用输出相似度代替参数平均实现去中心化学习。 |
| **多模态与跨域应用** | 4 | 多模态视频会议体验预测、决策型异构图注意力用于多类假新闻、FedMME 融合视觉‑LLM 进行一次性联邦学习、Mixture‑of‑Experts Graph Transformer 为粒子碰撞提供可解释预测。 |
| **其他** | 5 | 包括离线→在线超参数迁移（Bandits）、低秩 SVAR、分布式 Experts 问题通信下界、低维流场重建的不确定性量化、SALT 企业表格自动补全数据集。 |

---

## Ⅱ. 代表性工作深度拆解  

### 1. 模型产权与水印持久性  
**论文**：*Persistence of Backdoor‑based Watermarks for Neural Networks*  
- **核心贡献**：首次系统评估基于后门的水印在 **微调**（Fine‑tuning）后的存活情况，并提出**仅使用微调后训练数据**即可恢复水印的 **数据驱动恢复策略**。  
- **方法要点**：在不公开触发集的前提下，向模型再注入少量微调数据；通过 **损失景观可视化** 解释恢复原理；实验显示在模型参数变动不大的情况下，触发准确率可恢复至 **100%**。  
- **实验规模**：覆盖主流 CIFAR、ImageNet 以及真实世界的迁移模型，针对不同触发样本类型对比恢复效果。  

### 2. 知识蒸馏与训练数据影响度量  
**论文**：*Knowledge Distillation with Adaptive Influence Weight (KD‑AIF)*  
- **核心贡献**：将 **影响函数（Influence Functions）** 引入蒸馏过程，对每条训练样本赋予 **可解释的权重**（四大 SAFE 原则：Sustainability, Accuracy, Fairness, Explainability），实现 **学生模型** 的学习效率和泛化显著提升。  
- **实验成果**：在 **CIFAR‑100、CIFAR‑10‑4k、SVHN‑1k** 以及 **GLUE** 基准上，KD‑AIF 超越所有已知蒸馏方法；同时在 **半监督学习** 场景也展现出竞争优势。  

### 3. Horizon Generalization：RL 的新泛化视角  
**论文**：*Horizon Generalization in Reinforcement Learning*  
- **理论创新**：提出 **“规划不变性（Planning Invariance）”** 与 **“视野广义化（Horizon Generalization）”** 的等价关系，并在 **目标条件 RL** 框架下给出形式化证明。  
- **实验验证**：利用多种经典迷宫与连续控制任务，展示在仅训练 **近距离目标** 时，策略能够自然而然地完成 **远距离目标**，证实了理论预测。  

### 4. FLEXplore：参数化动作 MDP 的高效探索  
**论文**：*Learn A Flexible Exploration Model for Parameterized Action Markov Decision Processes*  
- **方法亮点**：基于 **模型‑基RL**，学习 **参数化动作条件动力学模型**，并在 **Model Predictive Path Integral (MPPI)** 控制中加入 **变分互信息最大化** 与 **Wasserstein 正则化**，显著提升复杂 PAMDP 的学习效率与最终性能。  

### 5. OpenGU：图机器学习的 **Unlearning** 基准  
**论文**：*OpenGU: A Comprehensive Benchmark for Graph Unlearning*  
- **贡献**：首次提供 **统一、可扩展的图消除基准**，集成 **16 种 SOTA GU 算法**、**37 个多域数据集**、**13 种 GNN 骨干** 和 **13 种下游任务**（节点分类、链接预测等）。  
- **实验发现**：对 8 条关键结论进行系统归纳，揭示现有方法在 **复杂 unlearning 请求** 与 **高维图结构** 下的局限，为后续算法设计提供方向。  

### 6. RCP‑GNN：基于秩的 **Conformal Prediction** 训练框架  
**论文**：*Enhancing Trustworthiness of Graph Neural Networks with Rank‑Based Conformal Training*  
- **创新点**：在 **训练阶段** 引入 **秩‑基符合损失**，直接对 GNN 输出的 **预测集合** 进行优化，使得 **覆盖率（coverage）** 达到用户预设水平的同时，显著降低 **效率损失（inefficiency）**。  
- **实验**：在多种真实图数据上实现 **任意预设覆盖率**，并显著优于现有 CP‑GNN 方法。  

### 7. LOHA：低通‑高通视角的 **谱对比学习**  
**论文**：*LOHA: Direct Graph Spectral Contrastive Learning Between Low‑pass and High‑pass Views*  
- **技术要点**：构造 **光谱信号趋势（spectral signal trend）** 作为低通/高通视图的 **复合特征**，实现 **多样性与和谐并存** 的对比学习；在 9 个不同同质性（homophily）数据集上提升 **2.8%** 的平均性能，甚至在部分数据集上超过 **全监督基线**。  

### 8. AFed 系列：联邦学习中的公平性  
**论文**：*AFed: Algorithmic Fair Federated Learning*  
- **两种实现**：  
  - **AFed‑G**：在服务器端训练 **条件生成器**，生成全局分布的合成样本。  
  - **AFed‑GAN**：在客户端端训练 **条件 GAN**，进一步提升生成样本质量。  
- **理论贡献**：提供 **公平性保证的误差上界**；  
- **实验**：在多个真实世界数据集（银行信用、医学数据等）上显著提升 **组公平指标**（如差异公平度）相较于传统 FL 基线。  

### 9. OTA‑FFL：空中计算实现 **公平多目标** 联邦学习  
**论文**：*Over-the‑Air Fair Federated Learning via Multi‑Objective Optimization*  
- **核心思路**：将 FL 目标建模为 **多目标最小化**，采用 **改进 Chebyshev 方法** 动态调节梯度聚合权重；利用 **空中计算（Over‑the‑Air）** 统一求解发送标量与解噪标量。  
- **优势**：在低带宽环境下实现 **公平性与鲁棒性** 双提升。  

### 10. 时间序列 forecasting：从 **稀疏到稠密** 的新范式  
| 论文 | 核心创新 | 任务 & 数据 | 关键实验结论 |
|------|----------|------------|--------------|
| *Sequence Complementor* | 引入 **可学习序列（learnable sequences）** 作为注意力的补充信息；通过 **多样化损失** 提升序列熵，理论上信息熵与 MSE 线性负相关 | 长/短期时间序列预测（电力、天气） | 超越 SOTA Transformer 系列，在多个基准上 MAE、RMSE 均有显著提升 |
| *ERKG* | 将 **事件‑响应稀疏知识** 融入住宅负荷预测；通过 **电器状态估计** 与 **知识引导机制** 实现 Plug‑in 增强 | 住宅负荷（RLF） | 在基准模型上 MAE 降低 **>8%** |
| *Skillful High‑Resolution Ensemble Precipitation Forecasting* | 结合 **3D Swin‑Transformer** 与 **潜空间条件扩散**，实现 0.05°×0.05° 超高分辨率降水 ensemble，提供 **可靠性检验（rank histogram）** | ERA5/CMPA 高分辨率降水 | 对重现极端降水（华南）准确度显著优于 ERA5；5‑天 CSI 分数提升 |
| *TabPFN‑TS* | 将 **TabPFN‑v2**（表格基础模型）视作 **时序回归** 前端，搭配轻量化时间特征，零预训练即可实现 **零样本** 时序预测 | 多变量 & 单变量基准（GIFT‑Eval、fev‑bench） | 在协变量丰富的任务上达到 SOTA；在单变量上亦保持竞争力 |
| *Sensorformer* | **全局‑Patch 压缩** + **跨变量/跨时间双注意力**；复杂因果滞后通过 **压缩后特征** 捕获，计算复杂度降至 **O(D²·Patch·d_model)** | 9 大真实多元时序基准 | 在 MSE、MAE 等指标上普遍领先；代码已公开 |

### 11. 大模型推理极限评估  
| 论文 | 研究焦点 | 发现 |
|------|----------|------|
| *Randomly Sampled Language Reasoning Problems* | 构造 **极简语言语法**（随机抽样的语法规则），检测 **在‑上下文学习（ICL）** 中对 **全新问题** 的表现 | LLMs 在此任务上均**低于 n‑gram** 基线，说明对 **真实世界新颖性** 的推理仍不足 |
| *ChronoSense* | 以 **Allen 时间区间关系** 为核心，构建 16 项时间推理任务（关系判定 + 算术） | 7 大最新 LLM 在大多数子任务上表现 **远低于人类**，尤其在 **对称关系** 上表现不一致，暗示模型仍依赖记忆而非推理 |
| *The Scaling Law for LoRA* | 基于 **互信息上界（MIUB）** 构建内部度量，解释 LoRA 微调中的 **知识依赖关系** 与 **模型规模、数据复杂度** 的标度 | MIUB 与实际性能的对齐度**高于** 交叉熵、困惑度，提供更稳健的 LoRA 规模律评估方式 |
| *Self‑Attention as a Parametric Endofunctor* | 用 **范畴论** 描述 Self‑Attention 的 **线性部分**，证明其对应 **自由单子（free monad）**；对位置编码提供 **单体（monoid）作用** 解释 | 为解释器可解释性、等变性提供理论框架，奠定未来 **代数化 Transformer 分析** 基础 |
| *Conditional Mutual Information‑Based Diffusion Posterior Sampling* | 在扩散模型解逆问题时，最大化 **条件互信息 I(x₀; y | x_t)**，从而在每一步保持对观测 y 的信息量 | 与最新逆问题扩散方案结合后，显著提升 **图像去噪、去模糊** 的质量（定性+定量） |

### 12. 经典理论与结构约束  
| 论文 | 关键贡献 | 实际意义 |
|------|----------|----------|
| *Convexity in ReLU Neural Networks* | 给出 **ReLU 网络凸性** 的 **必要充分条件**（基于权重乘积与激活路径）；证明 1‑层网络的凸实现等价于 ICNN；多层网络则不再等价。 | 为 **凸优化驱动的深度模型**（如图像复原、OT）提供可检验的结构指引 |
| *Probably Correct Optimal Stable Matching* | 将 **稳定婚姻** 问题转化为 **Bandit 反馈** 的 **纯探索**，提出若干 **高效算法** 并给出 **样本复杂度上界** | 为 **两边市场** 中的 **不确定偏好学习** 提供理论支撑 |
| *SpinSVAR* | 在 SVAR 中假设 **稀疏 Laplacian 输入**，得到基于 **最小绝对误差回归** 的 **MLE**，并在 GPU 上实现 **千节点** 规模。 | 在金融、宏观计量模型中提供 **更鲁棒且可并行**
