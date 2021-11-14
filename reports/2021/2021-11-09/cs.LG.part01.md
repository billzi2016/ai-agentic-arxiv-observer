# 2021-11-09 · cs.LG · Part 1/1

> 论文数：49 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑11‑09 cs.LG 研究动态报告  
**（共 49 篇论文）**  

---

## 1. 本日热点方向概览  

| 方向 | 论文数量 | 关键技术/模型 | 主要应用场景 |
|------|----------|--------------|--------------|
| **主动学习 / 主动回归** | 2 | Lewis 权重采样、敏感度上界、Kronecker 积回归 | $\ell_p$ 回归、鲁棒子空间近似、低查询复杂度 |
| **安全/风险感知强化学习** | 3 | SPO‑LF（局部广义线性逼近）、不确定性引导的 CEM 规划、悲观离线 RL（PessORL） | 安全关键系统、模型不确定性规避、离线策略学习 |
| **多模态电子健康记录（EHR）** | 2 | 融合结构 + 自然语言文本、Flexible Multimodal Transformers | 疾病预测、ICU 多任务临床结果预测 |
| **长尾分布分类** | 1 | Label‑Aware Distribution Calibration（LADC） | 图像/文本长尾数据 |
| **交互式可解释/可视化工具** | 2 | Active‑Learning 可视化面板、DistIR（分布式 IR）| 主动学习过程解释、分布式训练调度 |
| **时间序列 / 时空预测** | 4 | DeepDGL（全局/局部 disentangle）、ARM3Dnet（动态图扩散+GMM）、COVID‑19 动态扩散网络、LSTM 股票行业预测 | 金融、疫情、气候、工业预测 |
| **大规模并行/分布式深度学习** | 2 | Parallel DL 框架对比（数据并行、模型并行、管道并行）、DistIR 中间表示 | 超大模型训练、硬件加速 |
| **图神经网络（GNN）压缩与鲁棒** | 2 | G‑CRD（对比表征蒸馏）、MixACM（Mixup+激活通道图） | 轻量 GNN、对抗鲁棒性转移 |
| **模型不确定性 & 失配** | 2 | Misspecified GP‑Bandit（EC‑GP‑UCB、Phased GP‑US）、Uncertainty‑guided CEM（风险敏感） | 黑箱优化、风险控制 |
| **生成模型 / 音频 / 数据压缩** | 3 | RAVE（两阶段 VAE + 对抗微调）、Bicephalous ConvAE（稀疏 3D 数据压缩）| 实时音频合成、科学实验数据压缩 |
| **网络爬虫特征预测** | 1 | Look‑Back‑Look‑Around（LBLA）+ NGBoost Poisson | 新外链发现、企业 Web 监控 |
| **对抗鲁棒性评估** | 1 | AutoLoss‑AR（自动搜索对抗风险 surrogate loss）| 评估 DNN 对抗风险 |
| **因果图结构学习** | 1 | 原子干预下的统一下界、CBSP 排序 | 实验设计、因果发现 |
| **后门攻击/防御** | 1 | Multi‑Level MMD Regularization（ML‑MMDR）| 隐蔽后门提升 |
| **隐式模型训练** | 1 | Phantom Gradient（阻尼展开 / Neumann 系列）| 深层等式/微分方程求解 |
| **公平/隐私联邦学习** | 2 | FMDA‑M（镜像下降+动量）在统一组公平、DP‑REC（相对熵编码+DP）| 组公平、通信压缩+差分隐私 |
| **元学习 / 少样本** | 2 | GP‑Meta Few‑Shot（LDA‑Laplace） 、Turing‑Universal Learner（理论极限）| 少样本分类、学习率极限研究 |
| **其他新颖理论** | 4 | Sub‑logarithmic Hint 在线线性优化、Universal Scaling‑Law Learner、Variational Multi‑Task Learning (Gumbel‑Softmax Prior)、Topological Data Analysis Classifier | 在线学习、学习率极限、任务关联、拓扑分类 |
| **工业/医学实际部署** | 3 | RapidRead（兽医放射 AI）、HARPO（行为广告对抗）、Urban Flood Nowcasting（ASTGCN）| 临床辅助、隐私保护、城市防洪 |
| **生物信息 / 基因组分析** | 1 | 最小化器 ↔ CNN 对比分析 | 基因序列特征提取 |

> **总体趋势**：本日稿件显示出 **安全、鲁棒、可解释、可扩展** 四大热点的交叉融合——从安全 RL 到联邦学习公平，从主动回归的理论突破到大规模分布式训练框架的实证评估；同时 **多模态、时空、图结构** 数据的深度学习方法持续增多，表明机器学习正深入真实行业系统的核心。

---

## 2. 代表性工作细分

### 2.1 主动采样与主动回归  
- **Active Linear Regression for $\ell_p$ Norms and Beyond**  
  - **核心贡献**：基于 **Lewis 权重** 的主动采样方案，实现对任意 $0<p<\infty$ 的 $\ell_p$ 回归仅需 $\tilde O(d/\epsilon^2)$（$p<1$）或 $\tilde O(d^{p/2}/\epsilon^p)$（$p>2$）次查询 $b$，在 $0<p<2$ 区间达到查询复杂度下界；首次给出 **总敏感度 $O(d^{\max\{1,p/2\}}\log^2 n)$** 上界，适用于 Tukey、Huber 等鲁棒损失。  
  - **实验/理论**：对 Kronecker 积回归、Orlicz 子空间嵌入、平滑 $p$‑norm 降维均给出子线性时间实现。  
  - **意义**：正式解决了 [CD21] 开放的 $\ell_p$ 主动回归样本复杂度问题，为高维鲁棒回归提供可行的查询方案。  

- **Practical, Provably‑Correct Interactive Learning in the Realizable Setting**  
  - **核心贡献**：在可实现（realizable）设置下，提出 **两阶段贪心算法**（基于 **Monte‑Carlo “hit‑and‑run”** 采样），在 **扩展教学维度/干草堆维度** 框架下匹配 minimax 下界（仅差 $\log$ 因子），且 **计算上可行**（不显式维护版本空间）。  
  - **亮点**：可无缝利用 **先验知识**，实验显示与 **Gaussian Process UCB** 竞争。  

### 2.2 安全与风险感知强化学习  
- **Safe Policy Optimization with Local Generalized Linear Function Approximations (SPO‑LF)**  
  - **方法**：在安全 RL 中采用 **局部传感特征** + **广义线性模型** 学习环境奖励/安全函数；提供 **安全性** 与 **次优性** 理论保证。  
  - **实验**：在大规模基准上表现出更低样本复杂度和计算成本，且安全性优于深度 RL 约束方法。  

- **Risk Sensitive Model‑Based RL using Uncertainty‑Guided Planning**  
  - **创新**：利用 **bootstrap 动力学模型** 估计 **epistemic 不确定性**，在 **交叉熵法（CEM）** 中加入方差惩罚，引导规划到 **低不确定** 区域。  
  - **结果**：实现 **风险–回报折中**：在保持安全的同时略牺牲收益。  

- **Dealing with the Unknown: Pessimistic Offline RL (PessORL)**  
  - **核心思路**：对 **OOD 状态** 施加 **悲观价值惩罚**，使学习的值函数在未见状态上形成 **下界**，缓解离线 RL 的分布迁移。  
  - **实验**：在多项离线基准上显著超越仅约束 OOD 动作的算法。  

### 2.3 多模态电子健康记录（EHR）  
- **Machine Learning for Multimodal EHR‑based Research**（综述）  
  - 综述 94 篇融合 **结构化（疾病编码、实验室）+ 非结构化（自由文本）** 的 ML/DL 方法，系统分类 **特征融合** 手段（early/late/跨模态注意力）并指出 **噪声、标注不一致** 为主要挑战。  

- **Multi‑Task Prediction of Clinical Outcomes in the ICU using Flexible Multimodal Transformers**  
  - **模型**：基于 **Transformer** 的 EHR 嵌入流水线，加入 **时间序列、文本、结构化数值** 的专属编码层；通过 **多任务 heads** 同时预测 7 项 ICU 结局（再入院、死亡等）。  
  - **表现**：在多时间跨度的预测上均优于传统 LSTM/GRU 基线，展示 **跨模态 Transformer** 在高风险医疗场景的可行性。  

### 2.4 长尾分布分类  
- **Label‑Aware Distribution Calibration for Long‑tailed Classification (LADC)**  
  - **思路**：从 **相似的头类** 迁移统计信息（均值、协方差）来 **校准** 尾类分布；随后 **从校准后分布采样** 进行再平衡。  
  - **实验**：在图像和文本长尾数据集上显著超越再采样、合成样本等传统方法，且可视化证明分布估计更精准。  

### 2.5 可解释/可视化交互工具  
- **An Interactive Visualization Tool for Understanding Active Learning**  
  - **功能**：交互式面板展示 **查询轮次**、单点预测变化、不同主动学习策略对比；帮助用户直观判断 **查询策略何时失效**。  
  - **实验**：在若干基准上验证该工具可快速定位 **策略瓶颈**。  

- **DistIR: An Intermediate Representation and Simulator for Efficient Neural Network Distribution**  
  - **贡献**：提出 **DistIR** 中间表示，可描述 **数据并行、模型并行、管道并行** 等任意组合；配套 **模拟器** 在不真实硬件上实现 **千级配置** 搜索，提升调优效率 10 倍以上。  

### 2.6 时间序列及时空预测  
| 论文 | 方法亮点 | 数据/任务 |
|------|----------|-----------|
| **Learning from Multiple Time Series: DeepDGL** | 双编码器（全局 VQ 编码 + 本地自适应参数生成），使用 **Contrastive Multi‑horizon Coding** 增强局部特征的互信息 | 多相关金融/业务时间序列，预测误差显著低于 SOTA |
| **ARM3Dnet (Auto‑regressive Mixed Density Dynamic Diffusion Network)** | 将 **动态有向图扩散** 与 **Gaussian Mixture Layer** 结合，捕获 **多模态非高斯** 疫情数据 | 美国内县级 COVID‑19 死亡/确诊预测，优于传统统计/深度模型 |
| **Identifying atmospheric drivers of drought and heat** | **平滑卷积网络** 对 6 类反气旋模式进行分类，利用 **多源大气变量** + **卷积平滑** 处理多模态混合分布 | 欧洲热旱极端事件驱动因素分析 |
| **Analysis of Sectoral Profitability of the Indian Stock Market Using an LSTM Regression Model** | 对 70 只 NSE 股票的 **LSTM** 预测进行 **买卖交易模拟**，并按行业累计利润进行比较 | 不同板块的长期盈利能力评估 |

### 2.7 大规模并行 / 分布式深度学习  
- **A Survey and Empirical Evaluation of Parallel Deep Learning Frameworks**  
  - 系统化 **数据并行、模型并行、管道并行** 的实现细节，对 **TensorFlow、PyTorch、MXNet、DeepSpeed** 等框架在 **ImageNet、BERT** 训练/推理上进行 **吞吐量、显存、统计效率** 对比，指出 **通信瓶颈、梯度同步策略** 为主要限制。  

- **DistIR**（已在 2.5 中介绍）进一步提供 **可组合、可模拟** 的抽象层，帮助研究者在 **不实际部署** 的情况下自动搜索最佳分布策略。  

### 2.8 图神经网络（GNN）蒸馏与鲁棒转移  
- **On Representation Knowledge Distillation for GNNs**  
  - 通过 **对比学习**（G‑CRD）在共享表示空间对齐 **学生/教师节点嵌入**，实现 **全局拓扑** 保留；在 4 大真实数据集上提升轻量 GNN **性能 + 稳健性**，优于仅保留局部结构的 LSP。  

- **MixACM: Mixup‑Based Robustness Transfer via Distillation of Activated Channel Maps**  
  - 先以 **Mixup** 增强输入多样性，再 **匹配激活通道图**（无需对抗扰动）实现 **鲁棒性蒸馏**；实验显示在多数据集上既保留自然精度又显著提升对抗鲁棒性。  

### 2.9 模型不确定性与失配（Bandit / Bayesian Optim）  
- **Misspecified Gaussian Process Bandit Optimization**  
  - 在 **$\epsilon$‑uniform 近似** 的 RKHS 设定下提出 **EC‑GP‑UCB**（需已知 $\epsilon$）与 **Phased GP‑US**（自适应）两种算法；给出 **累积 regret** 对 $\epsilon$ 的 **最优依赖**，在模型失配情形仍保持良好表现。  

- **Optimizing Bayesian acquisition functions in Gaussian Processes**  
  - 对 **Expected Improvement / Max Probability of Improvement** 等采集函数进行 **L‑BFGS、TNC** 优化器比较，分析 **初始点选择** 对收敛时间的影响，为 **Bayesian Optimization** 提供实证指南。  

### 2.10 音频生成与稀疏数据压缩  
- **RAVE: A variational autoencoder for fast and high‑quality neural audio synthesis**  
  - 两阶段训练（**表征学习 → 对抗微调**），使用 **多带分解** 实现 **48 kHz** 的实时音频合成，速度比实时快 20 倍，且在 **主观/客观** 评测中优于现有 VAE、GAN 系统；演示 **音色迁移、压缩** 应用。  

- **Efficient Data
