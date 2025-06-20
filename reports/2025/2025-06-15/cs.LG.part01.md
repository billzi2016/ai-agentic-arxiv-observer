# 2025-06-15 · cs.LG · Part 1/1

> 论文数：31 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑06‑15 cs.LG 每日研究动态报告**  
（共 31 篇论文，全部依据摘要撰写，未进行任何推断或捏造）

---

## 1. 本日热点方向概览  

| 序号 | 研究主题 | 关键技术/模型 | 应用场景 |
|------|----------|---------------|----------|
| ⟶ **长时序预测 & 时频融合** | TFKAN、MetaEformer、Long‑Horizon Forecasting Review、PatchInstruct | 双支路时频 KAN、Meta‑pattern Pooling + Transformer、各类分解/注意力/SSM、Patch‑based Prompt | 产业负荷、金融、气象等大跨度预测 |
| ⟶ **动态图/跨域图神经网络** | Large Scalable Cross‑Domain GNN、Base3、Dynamic Link Prediction、Hybrid Meta‑Learning for Anomaly Forecasting | 跨域大图构建+时序建模、多视角插值+记忆模块、无训练的基线融合 | 社交平台通知、实时网络安全、工业异常检测 |
| ⟶ **隐私保护与联邦学习** | Free Privacy Protection for Wireless FL、AFBS、Differentially Private Bilevel Optimization、Private List Learnability vs. Online List Learnability | 位翻转‑DP、缓冲区梯度筛选、指数机制+对数凹抽样、k‑Littlestone/k‑monotone 维度 | 移动端模型训练、个性化推荐、元学习超参数 |
| ⟶ **强化学习·模型安全** | Sim‑to‑Real Transfer via Latent Space、FlowRL、TrojanTO、Lyapunov Learning、Enhanced Rating‑based RL (ERL‑VLM) | 潜在空间分析、基于流的策略+W₂正则、动作层级后门、在混沌边缘训练、绝对评分式 VLM 反馈 | 机器人控制、游戏/仿真、自动驾驶、AI 对齐 |
| ⟶ **在线学习 & 鲁棒优化** | Unconstrained Robust Online Convex Optimization、Logit Dynamics in Softmax PG、Silhouette‑Driven Instance‑Weighted k‑means、Distributional Training Data Attribution、Complexity Scaling Laws | 无约束梯度污染鲁棒、logit 动力学自调节、轮廓驱动加权聚类、分布式数据归因、组合优化视角的标度律 | 金融对冲、推荐系统、聚类分析、模型解释 |
| ⟶ **科学机器学习 & PDE 表示** | PDEfuncta、PINNs for Burgers’, Global Fourier Modulation (GFM) | 频谱感知 INR、物理约束的 PINN、元学习框架 | 计算流体、材料科学、天体物理 |
| ⟶ **大模型稀疏化 & 多模态评估** | MaskPro (N:M‑稀疏)、LLM‑based Time‑Series Forecasting (PatchInstruct)、Domain Specific Benchmarks for Multimodal LLMs、Quantum‑Inspired Encoding | 线性空间概率采样、提示+分解、跨领域基准、量子编码策略 | 推理加速、跨行业 LLM 评测、量子模拟数据预处理 |
| ⟶ **理论学习 & 隐私/列表学习** | Private List Learnability vs. Online List Learnability、Implicit Reward as Bridge (SFT & DPO)、Distributional Training Data Attribution、Logit Dynamics、Complexity Scaling Laws | k‑Littlestone / k‑monotone 维度、KL‑项恒常性、影响函数的分布视角、梯度尺度公式 | PAC‑学习、RL 对齐、模型解释、算法复杂度分析 |

> **总体趋势**：  
> 1. **跨模态 / 跨域** 成为系统级 AI 的核心设计思路（跨域 GNN、时频双支路、LLM 多任务提示、量子编码）。  
> 2. **隐私与通信层面的创新**（位翻转‑DP、半异步缓冲选择、DP 双层优化）在联邦学习与元学习中迅速落地。  
> 3. **“对抗‑安全‑可解释”三位一体**：从 sim‑to‑real 差距到后门攻击，再到鲁棒在线优化，说明学界正系统化地衡量模型在真实、噪声、攻击环境下的可靠性。  
> 4. **元学习与元表示**（Meta‑pattern、GFM、PDEfuncta）正推动科学计算和工业预测向少样本、快速适配的方向发展。  
> 5. **大模型的效率提升**（N:M 稀疏、提示‑分解、离线‑在线混合）以及 **评测基准化**（Domain‑Specific Benchmarks、TURO‑ENN）正成为推动实际部署的关键动作。  

---

## 2. 代表性工作深度解读  

### 2.1 长时序预测 & 时频融合  

| 论文 | 核心贡献 | 关键方法 | 实验亮点 |
|------|----------|----------|----------|
| **TFKAN: Time‑Frequency KAN for Long‑Term Time Series Forecasting** | 首次在 **频域** 引入 **Kolmogorov‑Arnold Networks (KAN)**，提出 **双支路时频架构** 并加入 **频域维度上升策略**，实现时间/频率信息的互补。 | 双支路分别处理时域特征与频域特征；在频域仅放大维度以提升效率；KAN 的自适应激活函数捕获非线性全局依赖。 | 在多个公开长序列数据集上系统超越 SOTA 方法（如 Transformer、Informer 等），代码已开源。 |
| **MetaEformer: Unveiling and Leveraging Meta‑patterns for Complex and Dynamic Systems Load Forecasting** | 提出 **Meta‑pattern Pooling** 与 **Echo 机制**，从繁杂的系统负荷中抽取 **基础波形（meta‑pattern）** 并在 Transformer 中进行自适应重构。 | ① Meta‑pattern Pooling：过滤并保持核心波形；② Echo：依据当前上下文在 Transformer 中动态召回并重构；端到端可解释。 | 在 8 项工业负荷基准上相较 15 种 SOTA 方案提升 **37%** 相对误差；显著提升了跨场景的稳健性。 |
| **A Review of the Long Horizon Forecasting Problem in Time Series Analysis** | 综述 **35 年** 来的 LHF 研究，系统归纳了 **趋势/季节性/傅里叶/小波** 等分解手段与 **卷积/残差/稀疏/注意力/SSM** 等深度结构的融合。 | 分类了 **MLP、RNN‑Hybrid、Self‑Attention** 等模型，并在 **ETTm2** 数据集上进行 **消融实验**，指出 **xLSTM、Triformer** 能抑制误差随预测步长的指数增长。 | 提供 **模型仓库 (GitHub)**，为后续研究提供统一基准。 |
| **Forecasting Time Series with LLMs via Patch‑Based Prompting and Decomposition** | 通过 **Prompt‑Driven** 与 **Patch‑Based Tokenization**，让大语言模型 (LLM) 在 **不大规模微调** 的前提下完成时间序列预测。 | ① 基于分解的 Prompt（趋势、季节、残差）；② PatchInstruct：将时间序列切块作为 “token” 送入 LLM；③ 相似序列邻居增强。 | 在多个公开数据集上的预测误差接近专用时序模型，展示了 **LLM 可即插即用** 的潜力。 |

> **科普解释**：传统时序模型只看“时间”这条线，而 **TFKAN** 同时观察这条线的“频率”成分（如季节波动），两者合在一起就像用**光谱仪**同时捕捉声音的高低音，能够更精准地预测未来的走势。

### 2.2 动态/跨域图神经网络  

| 论文 | 核心贡献 | 方法亮点 | 实验表现 |
|------|----------|----------|----------|
| **Large Scalable Cross‑Domain Graph Neural Networks for Personalized Notification at LinkedIn** | 将 **用户、内容、行为** 三类信号统一进 **单一跨域图**，在工业级规模上实现 **实时通知推荐**。 | ① 跨域图构建管线；② 时间建模层；③ 多任务学习（CTR + 职业互动）。 | 部署后 **WAU 提升 0.10%**，**CTR 提升 0.62%**，验证了跨域 GNN 的商业价值。 |
| **Base3: a simple interpolation‑based ensemble method for robust dynamic link prediction** | 在 **Temporal Graph Benchmark** 上提出 **无需训练** 的 **插值融合**：融合 EdgeBank、PopTrack 与新记忆模块 **t‑CoMem**。 | ① EdgeBank 捕捉历史边重复；② PopTrack 捕捉全局节点流行度；③ t‑CoMem 记录时间共现；④ 线性插值统一三类得分。 | 在多数据集上 **与 SOTA 深度模型持平或超越**，尤其在更严苛的负采样策略下表现突出。 |
| **Hybrid Meta‑Learning Framework for Anomaly Forecasting in Nonlinear Dynamical Systems** | 将 **物理模拟 + 深度集成** 融合，以 **CNN‑LSTM、VAE、Isolation Forest、DA‑RNN** 形成 **异常预测组合**。 | ① 基于非线性增长‑松弛的物理模拟器；② 多模型 meta‑learner 融合预测、重构误差、残差分数。 | 在仿真实验中实现 **异常定位、泛化、鲁棒性** 的显著提升，适用于缺乏完整物理模型的工业系统。 |

> **科普解释**：传统图模型只能依据“节点和边”静态信息进行推断，而 **跨域 GNN** 把社交、职位、行为等多来源数据连成一张“大网”，再通过 **时间演化** 捕捉用户兴趣的瞬时变化，从而更精准地决定“这条通知到底该不该推”。  

### 2.3 隐私保护与联邦学习  

| 论文 | 核心贡献 | 技术要点 | 实验结论 |
|------|----------|----------|----------|
| **Free Privacy Protection for Wireless Federated Learning: Enjoy It or Suffer from It?** | 将 **通信噪声** 与 **位翻转** 结合，提出 **channel‑native DP**：仅传输模型参数的 **fraction 部分**，避免 sign/exp 位出错。 | ① 浮点‑定点转换仅保留小数位；② 随机位翻转实现 \((\lambda,\epsilon)\)‑Rényi DP；③ 理论证明不破坏收敛。 | 与最先进的 **Gaussian DP** 相比，保持相同收敛速度的同时显著提升 **隐私保护** 效果。 |
| **AFBS: Buffer Gradient Selection in Semi‑asynchronous Federated Learning** | 在 **半异步 FL** 中引入 **梯度筛选** 与 **隐私安全的聚类**，显著降低 **梯度陈旧** 对模型的负面影响。 | ① 客户端先发送随机投影加密的标签分布矩阵；② 服务器基于此做聚类；③ 针对每个集群评分并保留信息价值高的梯度。 | 在 CIFAR‑100 上提升 **4.8%** 准确率，训练时间缩短 **75%**。 |
| **Differentially Private Bilevel Optimization: Efficient Algorithms with Near‑Optimal Rates** | 针对 **元学习 / 超参数优化** 的 **双层结构** 设计 **DP** 算法，提供 **几乎最优的误差上界**。 | ① 外层目标凸性假设；② 指数机制 + 正则指数机制实现 DP；③ 针对内层非凸提供 **近最优** 的隐私 stationary point 计算。 | 以 **多项式时间** 达到 **接近单层 DP‑ERM** 的速率，且不随内层维度增长。 |
| **Private List Learnability vs. Online List Learnability** | 在 **PAC‑list学习** 框架下证明 **DP 与在线学习等价性** 在 **列表学习** 场景失效，引入 **k‑monotone 维度** 作为新必要条件。 | ① 构造 **k‑Littlestone** 与 **k‑monotone** 维度概念；② 提供 **单调函数** 示例展示等价破裂。 | 为 **DP 列表学习** 理论奠定新基准，提示在多标签/列表预测时需重新评估隐私可行性。 |

> **科普解释**：在联邦学习中，各设备共同训练模型，但每一次上传的参数都可能泄露隐私。**AFBS** 通过“只挑挑最有价值的梯度”避免了陈旧梯度的“噪声”，而 **Free Privacy** 则把无线信道本身的噪声变成“隐私盾牌”，两者分别从 **算法层面** 与 **通信层面** 把隐私做了双重防护。

### 2.4 强化学习、模型安全与对齐  

| 论文 | 核心贡献 | 方法亮点 | 实验 / 评估 |
|------|----------|----------|------------|
| **Revealing the Challenges of Sim‑to‑Real Transfer in Model‑Based RL via Latent Space Modeling** | 用 **潜在空间** 直观观察 **模型基 RL** 在 **sim‑to‑real** 迁移中的障碍。 | 将真实/模拟的状态映射至共享潜在空间，量化差距并尝试缓解。 | 在 **MuJoCo** 中展示了测量与降噪两
