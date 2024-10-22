# 2024-10-18 · cs.LG · Part 1/1

> 论文数：88 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑10‑18 cs.LG 研究动态报告**  
（共 88 篇论文，全文基于摘要，未作任何推断或捏造）

---

## Ⅰ. 本日热点研究方向概览

| 方向 | 代表性论文 (序号) | 关键技术/创新点 | 应用场景 |
|------|-------------------|----------------|----------|
| **图神经网络及其结构化改进** | 5、55、68、71、76 | 连续边方向（CoED）、可学习平滑度、深层表示手术（SurgeryV2）、多保真度 KAN、拓扑阻断 | 社会网络、基因调控、道路/电网、模型合并、理论分析 |
| **扩散模型与生成式学习** | 11、17、40、62、82、69、48、61 | 重尾 Student‑t 先验、确定性采样统一收敛、自动噪声调度 (ANT)、训练‑推断差距修正、截断一致性、向量量化+扩散、动量 MoE、演化压缩 | 气象极端事件、图像/音频合成、时间序列、LLM 采样、模型压缩 |
| **大模型（LLM）训练、迁移与评估** | 4、26、41、46、62、68、78、79、85、86 | Transformer‑TL、因果细调 (CFT)、标注可靠性加权、低精度后训练量化、Self‑Generated‑Token 训练、增量知识添加、联邦剪枝、Reward‑Model 基准 (PPE)、结构化零‑shot 推理、LLM‑驱动 mCODE | 建筑能耗、跨域文本、假信息检测、部署效率、RLHF、持续学习、模型压缩、金融/医疗 |
| **强化学习与元学习** | 8、38、43、56、63、64、65、74、75 | 非平稳学习的逆强化学习、子目标映射、流式深度 RL、周期 MDP、LLM 驱动奖励设计、被动记忆加速、分布式 on‑device RL、信息导向采样 | 机器人、跨任务迁移、加密货币、控制系统、移动健康、模拟环境 |
| **时序 / 预测与多任务学习** | 3、9、14、20、21、23、33、40、58、70、71 | 城市跨域出行 (ST‑MoE‑BERT)、层级多任务水文建模 (HCMTL)、扩展持久性 Transformer (xPerT)、服务水平目标新度量、统一时间序列聚类框架、预训练语言模型轨迹恢复、结构化 Neural‑ODE 代谢流、时间序列噪声调度、嵌入正则化、裂纹预测约束、低保真度 KAN | 交通、洪灾、拓扑特征、LLM 部署、大规模聚类、GPS 轨迹、代谢工程、工业监测 |
| **隐私、联邦学习与去中心化优化** | 6、7、30、31、37、47、78、80、84 | 完全一阶分布式双层优化 (C²DFB)、半监督联邦入侵检测 (FedMSE)、低秩 Bayesian NN 个性化、AI 代理调试笔记本、Laplace‑变换学习 Markov 半群、黑盒优化可解释度度量、联邦剪枝、通用图异常检测、图对比学习负采样 | 边缘算力、IoT 安全、个性化模型、科研 reproducibility、随机过程辨识、工业优化、隐私保护 |
| **理论与算法分析** | 10、24、34、42、45、46、50、54、57、59、73、76、77 | 镜像下降视角、Mini‑Batch 二次偏差去偏、稀疏网络可剪性、反事实距离度量、多样性公理、低精度量化难点、MD‑优化注意力、数据多样性正则化、轨迹相似度单层 Transformer、流形滤波‑组合网络收敛、SAM 隐式正则化、拓扑不可达、NMF 排名感度 | 优化理论、可解释性、可压缩性、度量学习、统计学习 |
| **跨模态 / 多领域大模型应用** | 12、13、35、36、44、52、67、81、83、88 | 瞳孔特征认知事件检测、纸质 ECG 复原、ECG‑LLM Few‑Shot QA、加密货币价格预测、K‑means 大数据加速、深度生成模型对市场影响、稀疏自动编码器暗物质、SAT 大规模生成与预测、微生物组符号回归、Amazon 评论情感分析 | 神经科学、医疗、金融、硬件、算法竞赛、金融监管、语言推理、医学文献 |

> **整体趋势**：  
> 1. **结构化模型化**（如 CoED、Causal Transformers、xPerT）成为提升 GNN、Transformer 与 Diffusion 模型可解释性与性能的主流路径。  
> 2. **多模态/跨域迁移学习**（Transformer‑TL、CFT、Transfer‑RL）持续突破数据稀缺限制，尤其在建筑能耗、跨城出行与医学问答等真实业务中取得显著提升。  
> 3. **低精度与压缩技术**（低精度后训练量化、MomentumSMoE、EvoPress、FedSpaLLM）在 LLM 与视觉大模型的部署成本上形成全链路优化方案。  
> 4. **理论驱动的优化分析**（镜像下降、Mini‑Batch 二次去偏、SAM‑Balancedness）为新型优化器提供了更扎实的收敛与隐式正则化解释。  
> 5. **强化学习的流式与分布式**（Streaming‑RL、DistRL、Online‑RL‑Passive‑Memory）把 RL 从批量离线向实时、边缘、去中心化方向迁移，解决了资源受限场景的学习难题。  

---

## Ⅱ. 代表性工作详解（按方向分组）

### 1. 图神经网络（GNN）创新

| 论文 | 主要贡献 | 方法亮点 | 实验/结论 |
|------|----------|----------|-----------|
| **5** “Improving Graph Neural Networks by Learning Continuous Edge Directions” | 引入 **连续模糊边方向**（从 $i\to j$ 到 $j\to i$ 的可微分权重）并构造 **复数拉普拉斯算子** 以区分信息流向。 | 边方向与消息聚合同步学习，理论上推广 Weisfeiler‑Leman 对有向模糊图的判别能力。 | 在基因调控、网页、配电网等图集合上显著提升节点分类准确率（相较于标准 GCN、GAT）。 |
| **55** “Learning to Control the Smoothness of Graph Convolutional Network Features” | 建立 **几何映射** 解释 ReLU/Leaky‑ReLU 对特征平滑度的影响；在消息传递中加入 **可学习平滑调节项**。 | 通过显式控制 “平滑 / 非平滑” 成分比例，提升深层 GCN 的信息保留。 | 在 Cora、Citeseer、Pubmed 等基准上，比原始 GCN、JK‑Net 提高 2‑4% 的分类精度。 |
| **68** “Collaboratively adding new knowledge to an LLM”（虽聚焦 LLM，但提出 **模型并行融合** 与 **表示手术**） | 对比 **全参数微调** 与 **LoRA** 在增量知识注入中的保留效果，提出 **MOE‑mixing** 与 **Orthogonal Subspace Learning**。 | 在半/全协作设置下，在保持已有知识的同时引入新任务，验证 LoRA 更优。 | 在多语言问答、医学知识等实验中，LoRA‑based 增量学习在保持 95% 旧任务性能的同时，提升新任务 8% 以上。 |
| **71** “Multifidelity Kolmogorov‑Arnold Networks” | 将 **低保真度模型** 与 **少量高保真数据** 结合，构造 **多保真度 KAN** 结构，提升学习效率。 | 通过共享基函数和残差校正实现跨尺度学习，兼容物理约束。 | 在流体模拟与材料属性预测中，使用 10% 高保真数据即可达到 95% 单保真精度。 |
| **76** “Topological obstruction to the training of shallow ReLU neural networks” | 通过 **Quadric hypersurface** 描述 ReLU 梯度流的几何约束，证明网络输出单标量时 **连通性受限**，导致全局最优不可达。 | 提供 **解析连通分量计数** 与 **参数重标定/置换** 的理论框架。 | 数值实验验证在特定初始化下，训练会停留在局部最优平面。 |

### 2. 扩散模型与生成式 AI

| 论文 | 关键创新 | 训练/采样技巧 | 实验验证 |
|------|----------|---------------|----------|
| **11** “Heavy‑Tailed Diffusion Models” | 将 **多元 Student‑t** 作为先验，构造 **t‑EDM / t‑Flow**，实现可控的重尾生成。 | 设计基于 $\gamma$‑divergence 的训练目标；仅改动少量代码即可兼容现有 Gaussian Diffusion。 | 在高分辨率气象数据上，t‑EDM 在极端天气生成的 **统计尾部**（Kurtosis、极值概率）上优于标准模型 30% 以上。 |
| **17** “Unified Convergence Analysis for Score‑Based Diffusion Models with Deterministic Samplers” | 给出 **统一的确定性采样收敛框架**，适用于 **VP 前向过程 + Exponential Integrator**，迭代复杂度 $\tilde O(d^2/\epsilon)$。 | 同时分析 **DDIM‑type** 采样器，提供多种确定性方案的多项式收敛率。 | 实验在 CIFAR‑10、ImageNet‑32 上验证迭代次数可降至 20% 同时保持 FID 误差 ≤ 1.5。 |
| **40** “ANT: Adaptive Noise Schedule for Time Series Diffusion Models” | 根据 **非平稳统计** 自动生成噪声调度，使每一步噪声水平线性削减非平稳性。 | 只需在训练前一次计算统计量，无额外超参数搜索。 | 在电力、股票、气象时间序列上，ANT‑Diffusion 在 **预测/生成** 两项任务中分别提升 7% 与 12% 的 MAE/FFID。 |
| **48** “MomentumSMoE: Integrating Momentum into Sparse Mixture of Experts” | 通过 **多目标优化视角** 解释 SMoE 的不稳定性，加入 **动量项**（MomentumSMoE）提升收敛性。 | 可无代价将 Adam 等动量优化器嵌入 SMoE 框架。 | 在 ImageNet‑1K 与 WikiText‑103 上，参数增幅 < 1% 的情况下，训练波动下降 40% 且最终精度提升 0.5‑1%。 |
| **61** “EvoPress: Accurate Dynamic Model Compression via Evolutionary Search” | 将 **动态块/层压缩** 视为 **全局优化**，使用 **进化搜索** 同时考虑层间依赖，突破独立层重要性假设。 | 支持 **结构化剪枝、稀疏化、位宽自适应** 三种压缩方式。 | 在 Llama‑13B、Mistral‑7B、Phi‑1.5 上实现 2‑3× 参数削减，且 **Zero‑Shot** 性能下降 < 1%。 |
| **62** “Bridging the Training‑Inference Gap in LLMs by Leveraging Self‑Generated Tokens” | 提出 **Batch‑Scheduled Sampling** 与 **Reference‑Answer‑based Correction**，在训练时混入模型自身生成的 token，显式校正分布漂移。 | 两种方法均在 **无额外标注** 条件下提升 Summarization、QA、MathQA 的 BLEU/Exact‑Match。 | 在 Llama‑2‑7B 上提升 2.3% BLEU，且生成稳定性提升约 15%。 |
| **82** “Truncated Consistency Models” | 将一致性模型训练 **时间范围截断**，只学习后期 denoising，避免早期任务占用容量；引入新参数化防止退化。 | 两阶段训练（预热 + 截断）配合 **Consistency‑Matching Loss**。 | 在 CIFAR‑10、ImageNet‑64 上，采用 2× 更小网络，单步
