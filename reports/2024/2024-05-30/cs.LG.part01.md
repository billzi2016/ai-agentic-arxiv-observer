# 2024-05-30 · cs.LG · Part 1/1

> 论文数：104 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑05‑30 cs.LG 研究动态报告  

**总览**  
本日共收录 104 篇 cs.LG （机器学习）论文，涵盖 **大模型理论与实用、参数高效微调、图/时序建模、离线强化学习、联邦与分布式学习、公平/鲁棒性、可解释性与不确定性、以及跨学科应用** 等多个热点方向。下面按研究主题进行归类、共性概括，并在每一主题下逐篇列出核心贡献、技术要点和实验场景，帮助非专业读者快速把握当前发展脉络。

---  

## 1️⃣ 热点方向概述

| 方向 | 关键研究趋势 | 代表性创新点 |
|------|--------------|--------------|
| **大模型与提示学习（LLM）** | - 解释 **In‑Context Learning (ICL)** 行为差异；<br>- 计数、推理与长度泛化的系统性评估；<br>- LLM 在自动化决策、Web Agent 与自我提升中的应用。 | “Why Larger Language Models Do In‑context Learning Differently?”（论文 2）提供理论闭式解；“From Words to Actions” （31）给出 LLM‑Planner 的贝叶斯模仿视角；“Language Models Need Inductive Biases to Count Inductively” （55）与“Contextual Counting” （102）系统分析计数能力；“Large Language Models Can Self‑Improve At Web Agent Tasks” （66）展示自生成数据的性能提升。 |
| **参数高效微调（PEFT）与模型压缩** | - 通过 **奇异向量、低秩、稀疏、频域** 等结构实现千分之一参数量的可比全微调效果；<br>- 关注 **鲁棒性、计算/内存效率** 与 **跨模态/多任务** 迁移。 | SVFT （3）用 **奇异向量稀疏组合**；ET​HER （62）通过 **超平面反射** 实现 10‑100× 参数压缩；FlexiDrop （45）把 **dropout 率当作可学习正则**；Fourier Controller （32）把 **频域插值** 用于实时机器人控制；Occam Gradient Descent （58）将 **梯度+剪枝** 融合为统一优化框架。 |
| **图学习与自监督** | - **光谱增强** 与 **简单边缘扰动** 的效率对比；<br>- **PPR‑基嵌入** 的可解释性分析；<br>- **异构/异质图** 中的 PU 学习、异质性度量与不确定性建模。 | “Rethinking Spectral Augmentation…” （4）指出 **随机边缘扰动** 已足够；“Towards Deeper Understanding of PPR‑based Embedding…” （6）提供拓扑恢复实验；GPL （38）在 **异质图 PU 学习** 中加入 **双层优化**；FlexiDrop （45）与 **Cauchy‑Schwarz Divergence** （43）分别从正则化与分布匹配层面提升 GNN。 |
| **时序/时空预测与可靠性** | - **Faithful / Robust** 时间序列模型（FTS、MGCP、S3）<br>- **卫星+气象** 多源融合用于城市污染、空气质量<br>- **轨迹推断** 与 **水文/物流** 应用的几何方法。 | FTS （5）提出 **Faithful TimeSieve** 框架，显著提升鲁棒性；MGCP （9）结合 **Adaptive Fourier Neural Operators** 与 **图卷积** 捕获多粒度相关性；S3 （52）通过 **分段‑洗牌‑拼接** 改善表示学习；WaveCastNet （90）在 **地震波场** 预测上实现 **低参数、实时**。 |
| **离线强化学习与扩散模型** | - 将 **扩散模型** 作为 **策略/世界模型**；<br>- **保守微调**、**信任域**、**优势导向正则化** 等新颖安全手段。 | BRAID （11）提出 **保守奖励** 以防离线过度优化；DTQL （13）引入 **双策略 + 信任域损失** 消除迭代采样；A2PR （37）用 **VAE‑生成的高优势动作** 替代纯行为约束；Importance‑Sampled Diffusion （30）实现 **闭环策略评估‑模型自适应**。 |
| **联邦学习与分布式优化** | - **子模型生成**、**稀疏压缩** 适配异构设备；<br>- **多任务/多模态** 跨客户端协同；<br>- **通信压缩** 与 **误差反馈** 的理论突破。 | subMFL （46）在 **稀疏子模型** 上提升低算力设备参与率；MoTEF （54）将 **动量追踪 + 错误反馈** 与 **压缩通信** 相结合；FedDB （21）通过 **平均预测概率** 消除 **标签先验偏差**；FedNautilus （29）比较 **中心化 vs 联邦** 的 AIS 船舶轨迹预测。 |
| **公平性、OOD 与鲁棒评估** | - **Domain Generalization** 评价指标的重新审视；<br>- **Reject‑option / 阈值独立** 的公平匹配；<br>- **后验预测** 与 **信噪比** 低问题的诊断。 | “Towards a Better Evaluation of Out‑of‑Domain Generalization” （14）提出 **worst+gap** 评估；ODROP （28）在 **健康数据 OOD** 环境下使用 **变分自编码器** 检测异常；Threshold‑Independent Fair Matching （51）用 **Wasserstein barycenter** 校准匹配分数；Posterior Predictive Evaluation （17）通过 **重要抽样** 改善 SNR。 |
| **可解释性、模型不确定性与理论分析** | - **核语言熵 (KLE)**、**信息论度量**、**图结构不确定性**；<br>- **参数对称性**、**拓扑表达** 的实验探索；<br>- **极限学习率**、**最小化 regret** 的新界。 | KLE （44）将 **核函数 + von‑Neumann 熵** 用于 LLM 不确定性量化；FlexiDrop （45）提供 **Rademacher‑复杂度** 分析；Parameter‑Symmetry （60）实验验证 **线性模式连通性** 与 **贝叶斯训练** 的加速效应；Adaptive Learning Rate for FTRL （47）实现 **1‑投影 OCO** 同时适配 **强凸、指数凹** 三类函数。 |
| **跨学科应用** | - **化学/药物** 结构生成（FoldFlow‑2）<br>- **海事风险**、**河流洪水** 预测<br>- **城市空气** 与 **地震** 预警<br>- **医学/药物** 推荐与 **抗生素** 管理<br>- **能源系统** 代理（SysCaps）等。 | FoldFlow‑2 （67）是 **SE(3)‑Flow Matching** 的大规模蛋白质生成模型；River‑Network GNN （27）发现 **拓扑信息** 在洪水预报中并不总有帮助；SysCaps （8）把 **自然语言描述** 作为 **仿真代理** 的接口；Medication Recommendation （70）融合 **2D/3D 分子图** 与 **多步强化
