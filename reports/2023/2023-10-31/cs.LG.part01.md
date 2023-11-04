# 2023-10-31 · cs.LG · Part 1/1

> 论文数：65 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑10‑31 cs.LG 研究动态报告**  
（共 65 篇论文，按主题聚类并逐篇概括核心贡献）

---

## 1. 热点方向概览

| 方向 | 代表性论文（题目） | 研究动机 | 主要突破 |
|------|------------------|----------|----------|
| **生成模型与扩散模型** | ① *The Missing U for Efficient Diffusion Models*；⑳ *Score Normalization for a Faster Diffusion Exponential Integrator Sampler* | 传统扩散模型在逆过程计算量大、收敛慢。 | ① 用连续动力系统设计更轻量的去噪网络，仅 ¼ 参数、≈30% FLOPs；② 通过分数归一化（DEIS‑SN）显著降低低 NFE 下的 FID。 |
| **强化学习（RL）与安全/样本效率** | ③ *Contrastive Difference Predictive Coding*、⑧ *Sample‑Efficient and Safe Deep Reinforcement Learning via Reset Deep Ensemble Agents*、⑳ *Unleashing the Power of Pre‑trained Language Models for Offline RL*、⑳‑① *Autonomous Robotic Reinforcement Learning with Asynchronous Human Feedback*、⑳‑② *Vanishing Gradients in Reinforcement Finetuning of Language Models*、⑳‑③ *Closed Drafting as a Case Study for First‑Principle Interpretability…*、⑳‑④ *Balancing Act: Constraining Disparate Impact in Sparse Models* | RL 在高维、稀疏奖励、真实机器人等场景仍受“样本稀缺”“初始偏置”“安全”限制。 | ③ 引入时间差对比预测编码，实现 2× 成功率提升、极佳的样本效率；⑧ 结合深度集成与周期性 Reset，缓解 Primacy Bias 并提升安全性；⑳‑① 将 LLM 迁移至离线 RL，利用 LoRA 与语言预测辅 loss，显著提升稀疏奖励任务；⑳‑② 发现奖励方差小会导致梯度消失，提出仅 1% 数据的 SFT 预热即可克服；⑳‑③ 在 DQN 上实现可解释、记忆与泛化分析。 |
| **贝叶斯优化与鲁棒/不确定性建模** | ④ *Efficient Robust Bayesian Optimization for Arbitrary Uncertain Inputs*、⑮ *Advancing Bayesian Optimization via Learning Correlated Latent Space*、⑳‑⑤ *Unexpected Improvements to Expected Improvement for Bayesian Optimization*、⑳‑⑥ *A Tractable Inference Perspective of Offline RL*（使用 TPM 提升离线 RL） | 传统 BO 假设输入确定，或在离散/结构空间缺乏有效潜在表示。 | ④ 引入 MMD‑GP 与 Nystrom 加速，实现对任意输入噪声的鲁棒最优；⑮ 通过 Lipschitz 正则化让潜在空间距离与目标函数距离高度相关；⑳‑⑤ 通过对数化的 EI（LogEI）消除数值病灶，提升全局搜索性能。 |
| **时序/预测模型（Transformer、Meta‑Learning、跨域）** | ⑬ *A Systematic Review for Transformer‑based Long‑term Series Forecasting*、⑭ *STDA‑Meta: A Meta‑Learning Framework for Few‑Shot Traffic Prediction*、⑳‑⑦ *AutoMixer for Improved Multivariate Time‑Series Forecasting on Business and IT Observability Data*、⑳‑⑧ *BasisFormer: Attention‑based Time Series Forecasting with Learnable and Interpretable Basis*、⑳‑⑨ *Raising the ClaSS of Streaming Time Series Segmentation* | 长序列、跨域、稀缺传感器导致传统时序模型难以捕获长期依赖或跨城市迁移。 | ⑬ 给出 Transformer 系列的全景图并指明训练技巧；⑭ 使用对抗式元学习 + MAML，显著提升少样本交通预测 7%；⑳‑⑦ 通过 AutoEncoder‑压缩通道 + TSMixer，提升 Biz‑KPI 预测 11‑15%；⑳‑⑧ 引入自监督学习得到可解释基函数，整体提升 11‑16%；⑳‑⑨ ClaSS 将自监督分类与统计 CP 检测结合，实现毫秒级流式分段。 |
| **联邦学习、隐私与去中心化** | ⑧ *FedRec+*、⑳‑⑩ *Privacy‑preserving design of graph neural networks with applications to vertical federated learning*、⑳‑⑪ *Compression with Exact Error Distribution for Federated Learning*、⑳‑⑫ *Verification of Neural Networks Local Differential Classification Privacy*、⑳‑⑬ *Balancing Act: Constraining Disparate Impact in Sparse Models*、⑳‑⑭ *A Comprehensive Study on Model Initialization Techniques Ensuring Efficient Federated Learning* | 隐私泄漏、异构数据、通信瓶颈是联邦学习的核心痛点。 | ⑧ 通过特征相似子集生成虚拟评分、Wasserstein 估计异构度，实现 SOTA 推荐；⑳‑⑩ 提出 PMP（Perturbed Message Passing）实现 GNN 的可微分、可控隐私；⑳‑⑪ 通过分层量化得到精确误差分布，可直接用作差分隐私的“免费压缩”；⑳‑⑫ 通过 KDE 抽象网络参数，实现 LDCP 验证，仅 7% 训练网络即可 93% 准确率；⑳‑⑬ 用约束优化直接限制稀疏模型对各子群体的性能下降；⑳‑⑭ 对 FL 初始化策略进行系统性评估，指出不同初始化对收敛、通信与隐私的影响。 |
| **模型压缩、剪枝与重要性估计** | ⑨ *Importance Estimation with Random Gradient for Neural Network Pruning*、⑳‑⑮ *Balancing Act: Constraining Disparate Impact in Sparse Models*（亦属此） | 传统剪枝依赖激活/梯度，需要大量标注数据；剪枝后公平性下降。 | ⑨ 通过随机梯度传播并归一化最后层梯度，免标签即可估计重要性，且可融合现有方法提升效果；⑳‑⑮ 通过子群体约束的稀疏优化直接控制公平性衰减。 |
| **可解释性、冲突与公平** | ⑲ *Hidden Conflicts in Neural Networks and Their Implications for Explainability*、⑳‑⑯ *EXTRACT: Explainable Transparent Control of Bias in Embeddings*、⑳‑⑰ *FairWASP: Fast and Optimal Fair Wasserstein Pre‑processing* | 对模型内部冲突、嵌入偏差、算法公平性的系统化分析不足。 | ⑲ 给出冲突理论并推出 CAFE 解释方法；⑳‑⑯ 用 CCA 与线性分解控制 KG 嵌入中的属性泄露；⑳‑⑰ 将公平预处理形式化为整数规划，提供最优权重或复制/删除样本的解。 |
| **新颖的学习范式 & 其它** | ② *Robust Learning for Smoothed Online Convex Optimization with Feedback Delay*、⑦ *Self‑Supervised Pre‑Training for Precipitation Post‑Processor*、⑧‑⑧ *Learning to Discover Skills through Guidance*、⑩‑⑨ *General‑Purpose Retrieval‑Enhanced Medical Prediction Model Using Near‑Infinite History*、⑩‑⑪ *Network Contention‑Aware Cluster Scheduling with Reinforcement Learning*、⑩‑⑫ *Mathematical Introduction to Deep Learning*、⑩‑⑭ *Requirement falsification for cyber‑physical systems using generative models*、⑩‑⑮ *Sample‑Efficient and Safe Deep Reinforcement Learning via Reset Deep Ensemble Agents*、⑩‑⑯ *Bandit‑Driven Batch Selection for Robust Learning under Label Noise*、⑩‑⑰ *Latent Field Discovery In Interacting Dynamical Systems With Neural Fields*、⑩‑⑱ *Accelerating Non‑Conjugate Gaussian Processes By Trading Off Computation For Uncertainty* 等。 | 涉及 **在线凸优化+延迟反馈**、**自监督气象后处理**、**技能发现 Guiding**、**无限历史检索‑增强医学预测**、**GPU 集群网络争用感知调度**、**理论 DL 入门**、**生成模型用于 CPS 需求反驳**、**标签噪声下的组合带宽选择**、**神经场发现隐式物理场**、**非共轭 GP 高效推断**等。 | ② 研发 RCL，实现 (1+λ) 竞争因子并在电池管理案例中验证；⑦ 采用自监督掩码重建预训练大幅提升降水分割；⑧ 提出 DISCO‑DANCE 通过“guide skill”驱动探索，显著超越 USD 基线；⑩ 通过检索‑增强结构实现近乎无限 EHR 输入，省去手工特征挑选；⑩‑⑪ 用 RL 学到网络争用感知调度策略，将平均 JCT 降至‑18.2%；⑩‑⑭ 通过 OGAN 生成对抗模型实现 CPS 需求快速 falsification；⑩‑⑰ 通过自动场神经网络区分局部相对与全局场效应，实现对重力、交通等系统的场发现。 |

> **整体趋势**：  
> 1. **效率‑可解释‑安全三位一体**——从生成模型的轻量化、RL 的安全/样本效率，到模型压缩的公平约束，研究者正将 **计算效率、可解释性与隐私/公平性** 同时纳入设计考量。  
> 2. **跨模态检索与大规模记忆**——REMed、Large‑scale Retrieval‑Enhanced 医疗模型、DEIS‑SN、PFN‑驱动学习曲线外推等，展示了 **“无限历史/大规模记忆”** 正成为提升下游任务的关键。  
> 3. **自监督与元学习的深度融合**——在时序预测、气象后处理、技能发现等任务中，自监督预训练+元学习（MAML、对抗元学习）已成为 **少样本、跨域** 的标准套路。  
> 4. **数学严谨与理论保障并重**——从 **RCL 的竞争因子证明**、**离线 RL 的可追踪性分析**、**信息论信任域优化**、到 **Algorithmic Stability 对 D‑SGDA 的普适性分析**，理论工作仍是推动方法稳健性的核心驱动力。  

---

## 2. 代表性工作深度解读

### 2.1 生成模型的结构革命  
**论文 1**（The Missing U for Efficient Diffusion Models）  
- **核心贡献**：用连续动力系统设计的去噪网络（约 ¼ 参数、≈30% FLOPs），在 DDPM 逆过程上实现 **更快收敛 + 更强噪声鲁棒性**。  
- **技术亮点**：  
  - 把 **U‑Net** 替换为 **ODE‑驱动的轻量网络**，在相同的逆扩散步骤数下提供更高质量采样。  
  - 通过 **数学直观** 解释逆过程加速（梯度更陡峭的能量函数）。  
  - 与 **classifier‑free guidance、梯度噪声调度** 等现有加速技术兼容。  
- **实验**：在 CIFAR‑10、ImageNet‑32 上的 **FID** 与 **采样速度** 均优于基线；在公平比较（相同显存、相同步长）下仍领先。

**论文 20**（Score Normalization for a Faster Diffusion Exponential Integrator Sampler）  
- **核心贡献**：在 DEIS 采样器的 **score re‑parameterisation** 处加入 **历史均值归一化**（DEIS‑SN），显著降低 **低 NFE** 下的采样误差。  
- **实验**：CIFAR‑10 NFE=10 时 FID 从 6.44 → 5.57，LSUN‑Church 64×64 同比提升约 16%。  

> **意义**：这两篇工作表明，**通过对逆扩散过程的数学结构重构**，即可以在不牺牲生成质量的前提下大幅降低计算成本，为 **实时生成** 与 **边缘部署** 打下基础。

### 2.2 强化学习的安全与样本效率  
**论文 3**（Contrastive Difference Predictive Coding）  
- **贡献**：将 **Temporal Difference** 融入 **Contrastive Predictive Coding**，在子序列拼接后学习长程依赖；在 **Goal‑Conditioned RL** 中实现 2× 中位成功率、在表格环境下 20×‑1500× 采样效率提升。  

**论文 8**（Sample‑Efficient and Safe Deep Reinforcement Learning via Reset Deep Ensemble Agents）  
- **贡献**：结合 **深度集成** 与 **周期性 Reset**（保留 replay buffer），在 **安全 RL** 场景中避免 Reset 后的性能崩塌；实验覆盖 **Mujoco**、**Safety‑Gym**，显示 **样本需求下降 30%+**。  

**论文 41**（Unleashing the Power of Pre‑trained Language Models for Offline RL）  
- **贡献**：将 **Decision Transformers** 与 **大规模语言模型**（LLM）对齐，通过 **LoRA** 微调、非线性 MLP 嵌入、语言预测 auxiliary loss**，在稀疏奖励任务上逼近 value‑based离线 RL；在 **D4RL** 数据集上取得 **SOTA**。  

**论文 50**（Vanishing Gradients in Reinforcement Finetuning of Language Models）  
- **发现**：在 **RL‑Finetune**（RFT）阶段，若奖励的 **标准差** 很小，则 **期望梯度消失**，导致学习停滞；实验表明仅 **1%** 的输入样本进行 **SFT** 预训练即可显著恢复学习动力。  

> **趋势**：**样本效率 + 安全性** 双线并进。研究者不再单纯追求更大的模型，而是 **利用对比学习、集成、元学习、语言模型的结构信息** 来提升在稀疏、风险环境下的学习速度和鲁棒性。

### 2.3 贝叶斯优化的鲁棒与潜在空间对齐  
**论文 4**（Efficient Robust Bayesian Optimization for Arbitrary Uncertain Inputs）  
- **技术**：将 **Maximum Mean Discrepancy (MMD)** 融入 **Gaussian Process**，直接建模 **任意分布的输入噪声**；使用 **Nystrom** 近似提升后验推断速度；给出 **基于 MMD 估计误差的 regret 上界**。  

**论文 15**（Advancing Bayesian Optimization via Learning Correlated Latent Space）  
- **技术**：在 **VAE/GAN** 潜在空间加
