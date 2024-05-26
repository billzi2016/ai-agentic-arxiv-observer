# 2024-05-22 · cs.LG · Part 1/1

> 论文数：115 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑05‑22 cs.LG 每日研究动态报告  

**文献规模**：115篇（cs.LG 第 1 / 1 部分）  
**报告原则**  

* 严格依据摘要内容，禁止杜撰或猜测。  
* 所有专有名词、模型、数据集、方法名均保留原英文，且不作翻译。  
* 采用层次化结构：热点方向 → 代表性工作 → 细分论文亮点。  
* 在每个小节中加入面向非专业读者的科普解释，使报告在保持信息密度的同时易于理解。  

---

## 1. 本日热点方向概览  

| 序号 | 热点方向 | 涉及论文数（约） | 关键技术关键词 |
|------|----------|-------------------|----------------|
| ① | **可解释人工智能（XAI）与热图分析** | 2 | heatmap, part‑based quantitative analysis, XAI failure typology |
| ② | **时序预测（长短期）与频域/谱域建模** | 9 | FAITH, PatchMLP, NFCL, Neural Fourier Transform, IATSF, Memristor‑based ESN, Patch‑based MLP, continuous‑time hybrids |
| ③ | **联邦学习、通信压缩与隐私** | 7 | clipped uniform quantization, FedCache 2.0, FedCache 2.0, Adaptive data analysis, BSR, CG‑FedLLM, Knowledge distillation, client selection, DDP‑aware recommender |
| ④ | **对抗鲁棒性、知识蒸馏与自适应训练** | 3 | AT‑AKA, adversarial training via adaptive knowledge amalgamation, Sharpness‑aware decentralised learning (SADDLe) |
| ⑤ | **图神经网络（GNN）及其扩展** | 9 | Ada‑HGNN, Virtual‑node oversquashing, Graph condensation (CGC), WaveGC, Heterogeneous‑graph Mamba, Graph‑based transformer (LOGIN), Node‑time conditional prompts, Graph‑spectral wavelet, Graph‑based diffusion |
| ⑥ | **Transformer 结构改进与注意力理论** | 8 | Evaluator Adjuster Unit (EAU) + Gated Residual Connections, SLALOM surrogate, Attention‑as‑RNN (Aaren), Next‑token capacity bounds, Parameter‑efficient Gradient Projection (PEGP), Spectral Adapter, Dynamic Context Adaptation, Transformer variant for water‑level forecasting |
| ⑦ | **强化学习、元学习与理论分析** | 6 | Meta‑RL generalisation & convergence, Reinforcement learning for search‑advertising, NCMDP → MDP mapping, MaxEnt RL via Energy‑Based Normalising Flow, Offline RL via Feature‑Occupancy Gradient Ascent, Theory of stochastic gradient under gradient domination |
| ⑧ | **在线学习、可伸缩预测与保守预测** | 5 | Stochastic online conformal prediction with semi‑bandit feedback, Adaptive data analysis on growing data, Online‑to‑Batch conversion for dependent data, Sub‑modular client selection, Online‑to‑batch for generalisation |
| ⑨ | **大语言模型（LLM）在因果发现、表格分类与数据估值** | 4 | LLMs as priors for causal graph discovery, TabPFN fine‑tuning (TabForest), Influence‑function scaling (LoGra), LLM‑scale data valuation (What is Your Data Worth to GPT?) |
| ⑩ | **数据高效与压缩（Dataset condensation / distillation）** | 4 | Koopa‑Con (Koopman‑based dataset condensation), FedCache 2.0 (knowledge caching), CG‑FedLLM (gradient compression), Graph condensation (CGC) |
| ⑪ | **差分隐私、隐私‑安全学习** | 3 | User‑level DP mean estimation via Huber loss, Banded Square‑Root matrix factorisation (BSR) for DP training, Naturally private recommendations with DPPs |
| ⑫ | **其他新颖方向** | 9 | Bond‑graph‑informed neural operators, Physics‑guided video generation (MotionCraft), Energy‑based latent prior diffusion, Physics‑AI hybrid weather forecast (WeatherGFT), Hyper‑parameter scaling of AdamW, Universal approximation via ridgelet transform, etc. |

> **科普提示**：  
> * **XAI** 旨在让黑盒模型的决策过程对人类可解释；**热图** 是将模型对输入每个像素的关注度可视化。  
> * **时序预测** 常涉及对“趋势”(trend) 与“季节性”(seasonal) 的分解，频域/谱域方法则在 **傅里叶变换** 后捕获全局周期信息。  
> * **联邦学习** 让多个边缘设备在不共享原始数据的前提下共同训练模型，核心挑战是 **通信开销** 与 **隐私泄露**。  
> * **对抗鲁棒性** 关注模型在恶意扰动下的安全性，**知识蒸馏** 是把大模型的“知识”迁移到小模型的技术。  
> * **图神经网络** 处理节点和边的关系；**超图** 能一次连接多个节点；**虚拟节点** 能缓解信息过度压缩（oversquashing）的问题。  
> * **Transformer** 本质是自注意力（self‑attention），但在解释性、长序列建模、对抗安全等方面仍有改进空间。  

下面按热点方向展开，先概括共性，再对每篇论文给出核心贡献、方法要点以及实验/应用场景。

---

## 2. 详细方向分析与代表性工作  

### 2.1 可解释人工智能（XAI）与热图分析  

| 编号 | 论文标题 | 核心贡献与方法 | 实验/评估 |
|------|----------|----------------|-----------|
| **[1]** | *Part‑based Quantitative Analysis for Heatmaps* | 提出 **部件（part‑based）** 量化评估框架，用于把热图的解释质量从主观经验转为 **自动、可扩展的数值指标**；强调在细粒度层面（每个局部区域）评估热图信息丰富度。 | 通过在多个任务/数据集上对比传统热图（Grad‑CAM、SmoothGrad 等）展示新指标更稳定、与人类评价更相关。 |
| **[24]** | *Why do explanations fail? A typology and discussion on failures in XAI* | 系统化 **XAI 失效的类型学**：划分为 **系统层面**（模型/方法局限）与 **用户层面**（误解、认知偏差）。提供 **研究路线图**，指明未来需在评估、交互、可解释性指标上进行统一。 | 综述大量文献，未提供新实验，但通过案例阐释新 typology 对实际系统设计的价值。 |

**共性**：两篇均关注 *评估* 与 *可靠性*，前者给出可量化指标，后者提供解释失败的结构化视角。均体现 XAI 正在从“可视化”向“可度量、可验证”转型。

---

### 2.2 时序预测（长/短期）及频域/谱域建模  

| 编号 | 论文标题 | 关键技术/模型 | 任务/数据集 | 主要实验发现 |
|------|----------|----------------|-------------|---------------|
| **[5]** | *FAITH: Frequency‑domain Attention In Two Horizons* | **Frequency‑Channel Feature Extraction** + **Frequency‑Temporal Feature Extraction**；采用 **multi‑scale adaptive decomposition** 将序列分解为 trend 与 seasonal；**线性复杂度**的时‑频变换。 | 长期（6个长预测基准）&短期（3个短预测基准）时间序列预测。 | 在电力、天气、交通等领域多数基准上 **显著超越** 现有深度学习模型；尤其在捕获全局频率信息方面优势明显。 |
| **[32]** | *Unlocking the Power of Patch: Patch‑Based MLP for Long‑Term Time Series Forecasting* | 纯 **Patch‑based MLP**（PatchMLP），不使用 Transformer；通过 **移动平均 + 残差** 提取平滑与噪声；**跨变量交互** 通过通道混合实现。 | 多个 LTSF 基准数据集（包括电力、天气等）。 | 在多数基准上 **state‑of‑the‑art**，表明 **复杂的自注意力** 并非长序列预测的唯一途径。 |
| **[69]** | *Interpretable Multivariate Time Series Forecasting Using Neural Fourier Transform* | **Neural Fourier Transform (NFT)**：将 **多维离散傅里叶变换** 与 **Temporal Convolutional Network** 融合，实现可解释频域特征。 | 14 公开多变量数据集，覆盖金融、气象、医疗等。 | 同时在 **预测精度** 与 **解释性**（频域谱图）上优势；提供直接可视化的频谱解释。 |
| **[68]** | *Leveraging 2D Information for Long‑term Time Series Forecasting with Vanilla Transformers* | **GridTST**：将时间序列视为二维网格（时间 × 变量），引入 **水平（time）** 与 **垂直（variates）** 双向注意力；结合 **Patch** 切分保留局部语义。 | 多个真实世界多变量时间序列基准。 | 达到 **SOTA**，并在解释性层面展示时间与变量维度的交互可视化。 |
| **[74]** | *Scaling‑laws for Large Time‑series Models* | 大规模 **decoder‑only Transformer** 进行时间序列建模；系统性测量 **参数量、数据规模、计算量** 对性能的幂律关系。 | 综合约 5 个数量级的时间序列数据集（总量 > TB）。 | 证实 **LLM‑类 scaling law** 同样适用于时间序列；为未来“大模型”在该领域提供训练指南。 |
| **[66]** | *Generalizing Weather Forecast to Fine‑grained Temporal Scales via Physics‑AI Hybrid Modeling* | **WeatherGFT**：基于 **PDE kernel** 的物理演化 + 并行 **Neural Network** 路由器；**Lead‑time‑aware** 训练框架支持 **300 s** 细粒度预报。 | 天气预报（小时数据）测试在 **30 min** 细粒度上。 | 在细粒度时段显著优于纯数据驱动模型，证明 **物理‑AI 融合** 能突破数据分辨率限制。 |
| **[67]** | *A General Graph Spectral Wavelet Convolution via Chebyshev Order Decomposition* | **WaveGC**：多分辨率 **spectral wavelet** + **矩阵‑valued filter kernel**；利用 **奇偶 Chebyshev** 系数实现 **wavelet admissibility**。 | 图‑级别短/长范围任务（节点分类、图分类）。 | 在 **短程/长程** 信息捕获上均优于传统图波束网络；提供对 **频域图卷积** 的新视角。 |
| **[7]** | *Time‑Series Forecasting and Sequence Learning Using Memristor‑based Reservoir System* | **Memristor‑based Echo State Network (ESN)** 硬件加速器，支持 **原位在线学习**；评估 **能耗‑延迟积 (EDP)** 与 **故障容忍度**。 | 负载能耗、天气预测等真实时间序列。 | 与软件等价实现相比，仅 **247×** 能耗下降；硬件实现展示了 **边缘端** 时间序列学习的可行性。 |
| **[43]** | *NFCL: Simply interpretable neural networks for a short‑term multivariate forecasting* | **Neural Forecasting Layer (NFCL)**：并行 **独立子网络** 贡献，避免交叉干扰，实现 **透明的预测解释**。 | 15 开放多变量数据集（短期）。 | 在 9 个基线模型中 **表现最优**，且能够追踪每个子网络的输入贡献。 |

**共性与趋势**  

1. **频域/谱域的重新崛起**：FAITH、NFT、PatchMLP、FAITH 在频率特征提取方面取得显著提升，说明 **全局周期信息** 对长短期预测尤为关键。  
2. **结构简化 vs. Transformer**：PatchMLP、NFCL、GridTST 展示 **简化模型（MLP、线性层）** 与 **轻量化注意力** 能够匹配或超越复杂 Transformer，推动“**高效可解释**”的设计哲学。  
3. **物理‑AI 融合**：WeatherGFT、Bond‑graph‑informed NN（[34]）等通过 **微分方程/kernel** 注入物理先验，提升细粒度时空预测的可靠性。  
4. **硬件实现**：Memristor‑ESN 与 **能耗‑延迟** 优化展示了 **边缘端时序学习** 的硬件路线。  

---

### 2.3 联邦学习、通信压缩与隐私  

| 编号 | 论文标题 | 关键技术 | 目标/场景 | 实验亮点 |
|------|----------|----------|-----------|----------|
| **[9]** | *Communication‑Efficient Federated Learning via Clipped Uniform Quantization* | **Clipped Uniform Quantization** + **client‑specific adaptive clipping**；基于 **逆均方误差加权** 的模型聚合。 | 减少 FL 中 **上行/下行带宽**；兼顾精度。 | 在多任务（图像、文本）上 **接近全精度**，通信量大幅下降；不需要向服务器公开客户端样本量，提升隐私。 |
| **[12]** | *FedCache 2.0: Federated Edge Learning with Knowledge Caching and Dataset Distillation* | **知识缓存** + **Dataset Distillation**；设备‑中心 **Cache‑sampling**；支持 **异构模型、跨模态**。 | 边缘设备受限通信、模型个性化。 | 在 5 大数据集（图像、音频、传感器）上 **相较 SOTA** 有 **≥28.6×** 通信效率提升，且保持高精度。 |
| **[57]** | *CG‑FedLLM: How to Compress Gradients in Federated Fine‑tuning for Large Language Models* | **梯度压缩 AutoEncoder**（Encoder‑Client / Decoder‑Server），**Temporal‑ensemble Gradient‑Aware Pre‑training (TGAP)** + **Federated AutoEncoder‑Involved Fine‑tuning (FAF)**。 | 大模型（LLM）在 FL 环境中的 **通信瓶颈**。 | 在 LLaMA‑C‑Eval 上 **提升 3 分**，压缩率高且保留关键梯度特征。 |
| **[33]** | *Emulating Full Participation: An Effective and Fair Client Selection Strategy for Federated Learning* | **Lyapunov‑based long‑term optimization**，
