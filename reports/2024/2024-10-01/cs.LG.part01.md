# 2024-10-01 · cs.LG · Part 1/1

> 论文数：66 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑10‑01 cs.LG 每日研究动态报告  
**数据来源**：本日 arXiv cs.LG 类别下 66 篇论文（标题 + 摘要）。  
**撰写原则**：严格依据摘要内容；不做臆测；保留所有专有名词、模型、数据集名称；面向非专业读者提供科普式解释；信息密度高、结构清晰。

---  

## Ⅰ. 热点方向概览  

| 方向 | 代表性论文（标题） | 关键技术/创新点 |
|------|-------------------|----------------|
| **1️⃣ 安全‑隐私与可信机器学习** | VLMGuard、Timber、DP‑AL、DP‑SGD 收敛分析、ReM、R‑GD、Re‑EDL、UniAdapt | 利用未标记数据检测恶意 Prompt、白盒树毒化攻击、差分隐私激活、隐私‑活跃学习、残差‑到‑边缘 (ReM) 重建、代理‑增强扩散、证据深度学习设置优化、通用知识校准适配器 |
| **2️⃣ 基础模型高效适配与伸缩** | Mixture of Shards (MoS)、UniAdapt、SQFT、nGPT、Duo‑LLM、Low‑precision Sparse Fine‑tuning、Mixture of Experts 图生成 (交通 OOD) | 参数共享与分片、路由‑式适配、低位稀疏微调、全向量归一化 Transformer、动态算力路由、低精度稀疏 + 低秩适配、MoE‑式图生成 |
| **3️⃣ 可解释性与模型透明度** | Re‑EDL、Deep Model Interpretation with Coreset、Explainable Diagnosis (LNN)、Extreme Heatwave Interpretability、“Show Me What’s Wrong!”、Fine‑Grained Gradient Restriction (FGGR) | 重新审视证据学习的非必要设置、抽样子集（Coreset）加速解释、逻辑神经网络融合规则、ScatNet 与 CNN 的解释性比较、细粒度梯度约束防忘记 |
| **4️⃣ 生成模型在科学/工程中的新进展** | EnzymeFlow、WassDiff、Sub‑GFlowNet + Entropy、R‑GD、Pseudo‑Nonlinear Data Augmentation、Enzyme‑specific catalytic pocket generation、Robust Guided Diffusion、SMC‑aware GFlowNet | Flow Matching + 共进化生成酶口袋、Wasserstein 正则的扩散下采样、熵‑增强 GFlowNet、代理‑增强扩散、能量‑约束数据增广、离散‑连续混合的生成策略 |
| **5️⃣ 运营、控制与优化理论** | A Taxonomy of Loss Functions for Stochastic Optimal Control、Neural Scaling Laws of Deep ReLU/DeepONet、Tight Rates for Bandit Control Beyond Quadratics、Beyond Minimax GDRO、Self‑concordance in Exponential Families | 损失函数梯度方差分类、算子网络标度理论、带强凸平滑成本的带宽控制、稀疏组分布鲁棒优化、指数族自调谐性 |
| **6️⃣ 时空预测与交通** | Robust Traffic Forecasting against Spatial Shift, STGformer, Mixture of Experts for Graph Generators, STGformer, Traffic OOD Benchmarks | 空间分布迁移下的图生成器、单层高效 ST‑Transformer、Mixture‑of‑Experts 图生成、显著的速度/内存提升 |
| **7️⃣ 多任务/转移学习与分层优化** | Scalable Multi‑Task Transfer Learning for Molecular Property Prediction、Best Practices for Multi‑Fidelity Bayesian Optimization、Multi‑Fidelity BO, Transfer Ratio Optimization | 双层优化自动学习迁移比例、实用 Multi‑Fidelity BO 指南、在化学/材料领域的实验验证 |
| **8️⃣ 算子学习与偏微分方程 (PDE)** | Structure‑Preserving Operator Learning (SPON)、M²M: Multi‑Scale Multi‑Expert Neural Operators、On the Geometry and Optimization of Polynomial Convolutional Networks、Neural Scaling Laws of DeepONet | 有限元离散保持结构、可控多专家路由、代数几何视角的卷积网络、算子学习的误差尺度理论 |
| **9️⃣ 强化学习的新抽象与改进** | Contrastive Abstraction for RL、Enhancing Solution Efficiency in RL (Sub‑GFlowNet) | 对状态进行对比聚类 + Hopfield 固定点抽象、熵‑加权 GFlowNet 生成多样高奖励轨迹 |
| **🔟 其它值得关注的趋势** | Fairness & Privacy for Non‑binary Attributes、Hardness‑Based Synthetic Tabular Data、Blockchain GNN Review、Causal Information Bottleneck、Kernel ε‑Machines, etc. | 数据公平化多属性、基于硬度的合成数据、区块链图网络全景、因果信息瓶颈、核 ε‑机器的因果结构估计 |

---  

## Ⅱ. 代表性工作深度解读  

### 1️⃣ 安全‑隐私与可信机器学习  

| 编号 | 论文 | 任务场景 | 方法核心 | 实验/数据 |
|------|------|----------|-----------|----------|
| 1 | **VLMGuard: Defending VLMs against Malicious Prompts via Unlabeled Data** | 检测在开放环境下对 Vision‑Language Model (VLM) 的恶意 Prompt | 1）利用实际部署中收集的 *未标记* Prompt；2）提出“恶意度估计分数”对混合数据进行自监督二分类；3）无需人工标注即可训练 Prompt 分类器 | 在真实 VLM 交互日志上显著超越 SOTA 检测方法（报告了大幅提升的精度/召回率） |
| 36 | **Timber! Poisoning Decision Trees** | 对决策树模型进行白盒数据投毒 | 贪心子树重新训练评估每条样本的破坏力；通过 **树注释** 将样本排序，实现逐步、成本可控的投毒；延伸到随机森林 | 在公开数据集上毒化效果优于已有基线；两种防御（如数据清洗、鲁棒树）虽有缓解但未能根除 |
| 20 | **Differentially Private Active Learning** | 在标准监督学习中融合差分隐私 (DP) 与主动学习 | 提出 **step amplification**：利用批采样概率提升每条样本的训练步数；系统评估常用 acquisition function 在 DP 预算下的不可用性 | 在视觉与 NLP 基准上显示 DP‑AL 能在特定数据集实现 modest 的精度提升，但也揭示了隐私‑效能的根本权衡 |
| 52 | **Convergent Privacy Loss of Noisy‑SGD without Convexity and Smoothness** | 分析 Noisy‑SGD 的 Rènyi DP 收敛性 | 通过 **Hölder 连续梯度** 假设，推导非凸、非平滑损失下的收敛 DP 绑定；相较于先前针对光滑强凸的界还有提升 | 理论工作，提供了更宽松的 DP 保障前提，可直接用于深度学习的隐私训练 |
| 54 | **Efficient and Private Marginal Reconstruction with Local Non‑Negativity** (ReM / GReM‑LNN) | 在 DP 查询释放后通过后处理恢复边缘分布 | 基于 **残差‑到‑边缘** (Residuals‑to‑Marginals) 的线性逆算；GReM‑LNN 引入局部非负约束和高斯残差，提高一致性并降低误差 | 与现有私有查询机制配合，显著降低重建误差，提升高维统计查询的实用性 |
| 43 | **Robust Guided Diffusion for Offline Black‑Box Optimization** (RGD) | 在离线设计任务中通过 **diffusion** 生成高质量候选 | 1）引入 **proxy‑enhanced sampling**：用已有代理模型提供显式梯度指导；2）**diffusion‑based proxy refinement**：将扩散生成的样本回馈给代理更新 | 在 Design‑Bench 系列基准上刷新 SOTA，证明在 OOD 区域仍能保持鲁棒性 |

> **科普小结**：这些工作共同表明，随着大模型被广泛部署，**检测、阻止与量化攻击的能力**成为必要的防线；而 **差分隐私** 正在从理论走向实际系统，尤其是与主动学习、后处理重建等技术的深度融合，为 **隐私‑效能平衡** 提供了新思路。

### 2️⃣ 基础模型高效适配与伸缩  

| 编号 | 论文 | 目标/场景 | 创新技术 | 实验亮点 |
|------|------|-----------|----------|----------|
| 41 | **MoS: Unleashing Parameter Efficiency of Low‑Rank Adaptation with Mixture of Shards** | LoRA 参数共享的高效化 | 引入 **Mixture‑of‑Shards**：全局分片池 + MoE‑式路由；四种“几乎零成本”差分策略（子集选择、配对分离、向量切分、分片私有化） | 在标准 LoRA 任务上实现约 **8× 参数压缩**，仍保持或提升性能；消融实验验证每一策略的贡献 |
| 14 | **UniAdapt: A Universal Adapter for Knowledge Calibration** | LLM 知识编辑的 **终身学习** 与局部性保持 | **向量‑辅助路由器** + 多 shard 检索；混合 **Mixture‑of‑Experts** 与 **Retrieval‑Augmented Generation** 的思路 | 在多种模型编辑基准上超越现有编辑器，在 **冲突最小化** 与 **保持原有知识** 方面表现最佳 |
| 63 | **SQFT: Low‑cost Model Adaptation in Low‑precision Sparse Foundation Models** | 在资源受限设备上对 LPM 进行 **稀疏 + 低精度** 微调 | 1）稀疏权重 + 低秩适配器合并不损失稀疏性；2）支持 **不同数值精度**（量化）之间的融合 | 在多模型、多稀疏比例实验中证明 **精度保持 + 参数/算力下降**，适用于边缘部署 |
| 59 | **nGPT: Normalized Transformer with Representation Learning on the Hypersphere** | 将 **向量归一化** 融入 Transformer 以提升收敛速度 | 所有嵌入、MLP、注意力矩阵均在 **单位球面** 上归一化；视为在球面上做位移学习 | 实验显示在不同序列长度下训练步数缩短 **4‑20 倍**，表明归一化对梯度流动的积极影响 |
| 65 | **Duo‑LLM: A Framework for Studying Adaptive Computation in Large Language Models** | 让 LLM 根据 **Token 难度** 动态分配算力 | 在每层 Feed‑Forward 中嵌入 **小/大模块** 与 **跳层** 选项；使用 **oracle 路由** 与 **trained router** 对比，揭示实际路由的劣势 | 发现只在 **单层激活大模块** 已能显著超越全层大模型，提示 **动态计算** 的潜在价值 |
| 30 | **Robust Traffic Forecasting against Spatial Shift over Years** | 交通预测面临 **空间分布漂移**（新道路/城市扩张） | 采用 **Mixture of Experts** 学习若干 **graphon**（潜在图生成器），在测试时组合生成新图；同样思路延伸至 Transformer | 在新提出的 **Traffic‑OOD 基准** 上，基线模型性能急剧下降，MOE‑框架显著恢复甚至提升 10%+ 精度 |
| 9  | **STGformer: Efficient Spatiotemporal Graph Transformer for Traffic Forecasting** | 同样聚焦交通预测的 **计算/内存瓶颈** | **单层 STG‑Attention** 捕获高阶时空交互；相较于多层注意力实现 **100× 速度提升** 与 **99.8% GPU 内存节省** | 在 **LargeST** 基准上超过 PDFormer、STAEformer 等 SOTA，同时保持或提高预测误差 |

> **科普小结**：随着模型规模不断膨胀，“**参数/算力共享**” 和 **动态算力分配** 成为关键技术。上述工作展示了从 **
