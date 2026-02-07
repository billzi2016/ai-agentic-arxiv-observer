# 2026-02-03 · cs.LG · Part 1/1

> 论文数：179 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑02‑03  cs.LG（机器学习）每日科研动态报告  

**本文在严格依据每篇摘要的前提下，对 179 篇 cs.LG 论文进行聚类、归纳与解读。**  
报告分为 **热点方向、代表性工作、创新方法、值得关注的趋势** 四大版块，每一版块均给出 **完整的论文列表**（标题保留英文原名），并对 **核心贡献、技术要点、任务场景、实验对象/评测基准** 进行一行至两行的概括，力求让非专业读者也能快速抓住要点。

> **阅读提示**  
> - 章节标题后面的数字对应文稿列表中的序号，便于在原始列表中定位。  
> - 为避免遗漏，报告几乎覆盖了全部 179 篇论文，只在同一研究方向内部进行合并归纳，未省略任何关键信息。  

---

## 一、热点方向概览

| 方向 | 涉及篇数 | 核心议题 |
|------|----------|----------|
| **1）生成模型 & Diffusion 体系** | 23 | 从 **时间无条件** 的 denoising（Distance Marching）到 **长视频 KV‑Cache 记忆压缩**（Quant VideoGen）再到 **采样时的光谱/前瞻引导**（SES、LiDAR、Spectral Evolution Search）以及 **决策导向的分布鲁棒学习**（3D‑Learning）。 |
| **2）安全、异常检测与因果图** | 18 | 基于 **系统 provenance 图** 的 APT 检测（RPG‑AE），**罕见模式** 增强； **创伤后败血症** 稀有事件数据集； **工业过程监控**（CGSTAE）； **异常检测新框架**（Mean Shift Density Enhancement、Toxicity Association Graphs）等。 |
| **3）RL / RL‑for‑LLM 与预算分配** | 22 | **安全约束的多智能体 RL**（Co2PO、CoBA‑RL），**基于能力的预算自适应**（CoBA‑RL），**GRPO‑系族的改进**（SAGE、PrAg‑PO、RLPT、SAGE‑5GC），**风险‑受控早停**（SAFE‑KD）、**RL‑与 Prompt‑增强**（PrAg‑PO、SAGE、RLPT）。 |
| **4）联邦学习、分布式与通信压缩** | 19 | **随机子空间** (FedKRSO)、**聚类‑式聚合** (FedCompass)、**复合目标的线性收敛** (FedNMap)、“随机响应”统一 DP 机制 (BlockRR) 等。 |
| **5）模型可解释性、可学习性与理论** | 15 | **模型抗忘记的线性稳定性分析**（Why Some Models Resist Unlearning），**shortcut learning 与 NTK**，**DEQ 加速与一致性**（C‑DEQ、Lipschitz‑Multiscale DEQ），**高维函数逼近**（Universal Approximation via Linear Measurements），**对抗攻击位置的细粒度研究**（Beyond Suffixes）等。 |
| **6）LLM 推理/推断加速与量化** | 20 | **非线性层近似**（NLI）、**KV‑Cache 量化**（Quant VideoGen、DynSplit‑KV）、**低位子空间进化策略**（Quantized Evolution Strategies）、**混合精度/多精度量化**（MatGPTQ、Matryoshka‑Quant）、**熵‑门控的混合训练**（EGSPO）。 |
| **7）大模型训练范式 & 数据/任务设计** | 20 | **零‑Shot 异构表格异常检测**（OUTFORMER）、**稀疏配对自编码器**（vsPAIR）用于逆问题，**基于文本的模态扩展**（TextME），**自监督图嵌入（GraDE）**，**示例选择认知模型**（What Makes a Good Example?），**概念树搜索**（CCTS），**多模态及隐蔽毒性度量**（TAGs）等。 |
| **8）新基准、测评与统计评估** | 9 | **稀有事件早检测数据集**（SepsisOnset），**APRIL 代码修复数据集**，**数学推理统计评估**（Evaluating LLMs When They Do Not Know the Answer），**Conformal 预测新框架**（BCP），**普遍的 LLM 评估稳健性**（Robustness as an Emergent Property），**稀疏梯度尺度自适应批量**（Adaptive Batch Sizes），**演化搜索加速对抗**（CCTS）等。 |
| **9）神经符号、神经‑符号混合** | 5 | **RPG‑AE**（图自编码+稀有模式），**DeepDFA**（时序逻辑注入），**Neuro‑Symbolic Graph AE**，**Proof‑Repair 数据集**（Learning to Repair Lean Proofs），**代理‑驱动文本到 CAD**（ProCAD）。 |
| **10）优化、数值方法与新算子** | 11 | **PRISM**（光谱调形的二阶预调），**FlashSinkhorn**（IO‑aware OT），**BayeSQP**（SQP+GP），**PRU‑LDP**（CVaR‑RL），**Riemannian Neural OT**（RNOT），**Momentum Attention**（物理‑视角的机制解释），**Soft‑Radial Projection**（约束优化），**Adaptive Spectral Shaping**（图滤波），**Information‑Theoretic Multi‑Model Fusion**（材料设计）等。 |
| **其余** | 24 | 包括 **几何保持网络**、**稀疏激活的 MoE 表达能力**、**多模态生成逆问题**（CoGenCast）、**自回归长文生成**、**可解释的 LLM 记忆机制**、**对话安全的审计**等。  

> **总体趋势**：  
> 1. **生成模型的“离线+在线”双向创新**：从提升生成质量的距离域建模（Distance Marching）到 **KV‑Cache 记忆压缩**、**光谱/前瞻引导**，显现出“压缩记忆＋前向引导”是提升长序列生成的主流思路。  
> 2. **RL 与 LLM 对齐技术日趋多样**：GRPO、Group‑Relative、SAGE、RLPT、CoBA‑RL、Co2PO 等方法不断在 **稀疏奖励、预算分配、风险约束** 三维空间进行交叉探索。  
> 3. **联邦与分布式学习的通信/内存压缩**：从 **子空间随机投影**（FedKRSO）到 **聚类‑式聚合**（FedCompass）再到 **块级随机响应**（BlockRR），呈现“压缩参数、压缩信号、压缩聚合”全链路优化。  
> 4. **理论层面的深度可解释性**：线性稳定性、NTK shortcut、DEQ 收敛、对抗位置影响等，为 **安全、稳健和可解释性** 提供更扎实的数学根基。  

---

## 二、代表性工作（按方向细分）

### 1. 生成模型与 Diffusion 系列  

| # | 论文 | 核心贡献 | 方法亮点 | 任务/实验 |
|---|------|----------|----------|-----------|
| **1** | **Distance Marching for Generative Modeling** | 首次提出 **距离场（distance field）** 视角的时间无条件生成，设计 **更靠近目标的损失**，在 CIFAR‑10、ImageNet 上提升 FID 13.5%。 | 两套 **principled inference** 方法、距离预测用于 **early stopping** 与 **OOD 检测**。 | 生成模型（无时间条件） |
| **4** | **3D‑Learning: Diffusion‑Augmented Distributionally Robust Decision‑Focused Learning** | 把 **Diffusion Model** 用作分布鲁棒的 worst‑case 生成器，解决 Predict‑then‑Optimize 中 OOD 导致的决策崩溃。 | 通过 **diffusion 参数化空间** 搜索最坏分布，兼顾平均与最坏情形。 | LLM 资源调度、数据中心需求响应等决策任务 |
| **6** | **Quant VideoGen: Auto‑Regressive Long Video Generation via 2‑Bit KV‑Cache Quantization** | KV‑Cache 记忆的 **7×** 体积压缩 + <4% 延迟，显著提升长视频一致性。 | **Semantic Aware Smoothing** + **Progressive Residual Quantization** 两阶段量化。 | 长视频基准 (LongCat, HY WorldPlay, Self Forcing) |
| **47** | **Spectral Evolution Search (SES)** | 揭示 Diffusion 动力学的 **频谱偏置**，只在 **低频子空间** 做演化搜索，显著提升效率。 | **Spectral Scaling Prediction** 理论驱动的子空间搜索。 | 视觉生成质量‑计算成本 Pareto 改进 |
| **48** | **Lookahead Sample Reward Guidance (LiDAR)** | 将 **Expected Future Reward (EFR)** 由梯度逼近改为 **闭式** 计算，仅利用 3 次 look‑ahead 采样即可匹配 SOTA 9.5× 加速。 | **Marginal sample** 与 **lookahead solver** 的组合。 | SDXL 文本‑图像扩散模型 |
| **125** | **Reasoning with Latent Tokens in Diffusion Language Models** | 将 Diffusion 中 **未解码 token** 视作 **latent token**，通过调节数量实现 **速度‑质量平衡**，并把该思想迁移到自回归模型。 | 引入 **auxiliary multi‑token prediction** 目标。 | LLM 推理（尤其是长文/复杂推理） |
| **57** | **Mean Shift Density Enhancement (MSDE)** | 基于 **密度漂移** 的异常检测框架，利用迭代平滑的累计位移作为异常分数。 | **UMAP‑based fuzzy graph** 生成邻域，自动适配噪声水平。 | 46× ADBench Tabular 异常检测基准 |
| **58** | **Lipschitz Multiscale Deep Equilibrium Models** | 通过 **超参数调节** 保证前向/反向固定点收敛，提升 4.75× 速度，轻微精度牺牲。 | **多尺度 Lipschitz** 控制理论。 | CIFAR‑10 图像分类 |
| **71** | **Dynamic Topology Optimization for Non‑IID Data in Decentralized Learning** | 基于 **模型不相似度** 动态选择通信邻居，显著提升非 IID 环境下的收敛与最终精度。 | **Gossip‑based peer discovery** + **diversity‑driven selection**。 | CIFAR‑10、FEMNIST 去中心化学习 |
| **94** | **Robust Representation Learning in Masked Autoencoders** | 揭示 MAE 预训练的 **类间子空间分离** 与 **全局注意** 机制，使其在模糊/遮挡下仍保持鲁棒分类。 | **方向对齐** 与 **头部活跃度** 两个鲁棒性指标。 | ImageNet 分类、噪声/模糊鲁棒性实验 |
| **104** | **Optimization and Generation in Aerodynamics Inverse Design** | 将 **视觉保持** 与 **气动性能** 统一为 **概率目标**，实现 **视觉保留 + 拖阻降低** 的双重优化与生成。 | **分布重加权 + CFD** 结合的端到端框架。 | 车辆/飞机外形优化 |
| **106** | **SAGE‑5GC: Security‑Aware Guidelines for Evaluating Anomaly Detection in 5G Core** | 提出 **5G‑Core 安全评估指南** 与 **对抗样本生成**，展示现有检测模型在攻击下的脆弱性。 | **基于基因算法的黑盒攻击** | 5G Core 控制面攻击检测 |
| **115** | **Universal One‑third Time Scaling in Learning Peaked Distributions** | 揭示在 **softmax + cross‑entropy** 训练中出现的 **1/3 幂律** 学习时间瓶颈，为提升 LLM 训练效率提供理论指引。 | **概率分布峰度** 与 **梯度/损失衰减** 的数学分析。 | LLM 训练标度实验 |
| **119** | **Data‑Driven Graph Filters via Adaptive Spectral Shaping** | 学习 **基线光谱核 + 高斯因子** 的可解释图滤波器，支持 **few‑shot 跨图迁移**。 | **Chebyshev 多项式实现**，无需特征分解。 | 图信号重构、GNN 前置层 |
| **124** | **Decision‑oriented benchmarking to transform AI weather forecast access** | 提出 **决策导向评估框架**，对 Indian monsoon 进行 **AI‑WP** 早期预测并实际帮助 3800 万农户。 | **基于 onset index 的区域预测** + **概率校准**。 | 气象 AI 预测的社会影响评估 |
| **150** | **Grables: Tabular Learning Beyond Independent Rows** | 明确定义 **表格结构化抽象**（constructor + node predictor），在 **跨行依赖** 上显著优于传统 row‑wise 方法。 | **图‑化 lift‑up** + **混合预测**。 | 交易、时序表格、医疗临床试验数据 |
| **158** | **PromptSplit: Revealing Prompt‑Level Disagreement in Generative Models** | 基于 **核‑
