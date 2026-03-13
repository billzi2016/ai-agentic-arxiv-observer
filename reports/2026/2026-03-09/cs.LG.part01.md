# 2026-03-09 · cs.LG · Part 1/1

> 论文数：100 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**cs.LG 2026‑03‑09 日研究动态报告**  
（共 100 篇预印本，依主题归类并给出每篇论文的核心贡献、方法要点、实验任务与主要结果，随后对热点趋势作综合评述）

---

## 1️⃣ 本日热点方向概览  

| 主题 | 关联论文 | 主要趋势 |
|------|----------|----------|
| **生成模型 & 逆问题** | 1、29、30（对 LTSF 评估的批判）、31、46、58 | 趋向 **稀疏 / 轻量化的后置引导**（Sparse Scheduled Diffusion Guidance、Control‑CFG）以及 **结构化注意力**（Walsh‑Hadamard、Neural‑Operator）以提升计算‑内存效率。 |
| **模型校准 / 不确定性** | 2、6、55、59、70、95 | 多模态、贝叶斯、后训练校准方法层出不穷；**睡眠‑式 replay**、**Bayesian Transformer**、**数据驱动先验** 被用于提升置信度可靠性。 |
| **LLM 推理、对齐与安全** | 3、27、38、42、44、62、71、73、84、91、94、95、96、97、99、100 | 采用 **粒子过滤 / SMC**、**风险约束解码**、**层级信任分配**（FiberPO、DARC、DARC）以及 **安全隐写微调** 等新思路，对大模型的 **可解释性、鲁棒性和安全性** 进行系统化分析。 |
| **决策理论 + AI 预报** | 4、39、41、65、67、68、78、83、86 | 将 **决策‑理论框架、贝叶斯/神经过程、在线风险证书** 与 **气象/医疗/导航** 业务深度耦合，形成“预报‑决策闭环”。 |
| **LLM‑驱动 AutoML / 特征工程** | 5、32、45、57、72、80、82、89、92、98 | **LLM 代理** 与 **检索增强生成 (RAG)**、**多代理辩论系统**在端到端特征抽取、模型微调、数据合成方面取得突破。 |
| **高效推理：量化、稀疏、混合专家** | 7、13、33、46、49、66、88、100 | **动态量化**（DyQ‑VLA）、**支持函数学习的 MIPS**、**低位误差重建**（SERQ）以及 **MoE 预取** 等技术显著压缩算力/内存。 |
| **图/时序/空间‑物理建模** | 16、18、24、26、31、34、36、40、43、47、48、51、54、57、61、71、73、76、81、85、90、93、94、102 | **多模态时序预测**、**图神经网络的同配/异常检测**、**物理‑结构化网络 (PSTNet、PolyFormer、MUSA‑PINN)**、**联邦学习与 LoRA**等方向交叉融合。 |
| **新基准与评测** | 11、30、35、77、80、84、90、96 | 对 **长时序、专业任务、分布外检测** 的评估体系进行升级，强调 **多维度指标**（统计、结构、决策效用）而非单一误差。 |
| **跨模态 / 多任务学习** | 12、14、18、31、44、63、70、79、86、95、99 | 通过 **强化学习的条件约束**、**贝叶斯注意力**、**混合专家的层次化**等方式提升 **任务通用性** 与 **鲁棒性**。 |

> **总体结论**：2026‑03‑09 日的论文呈现出四大宏观动向  
> 1️⃣ **计算‑效率驱动的结构化建模**（稀疏、物理约束、低位量化）  
> 2️⃣ **可信 AI（校准、风险、隐私）** 在生成、预测、对齐全链路中被系统化  
> 3️⃣ **LLM 生态化**：从特征工程、自动调参到对齐安全形成闭环  
> 4️⃣ **决策‑导向的 AI**：把**预测**转化为**可操作的决策建议**（农业、医疗、导航等）

下面按主题对每篇论文进行**详细概述**，确保不遗漏任何工作。

---

## 2️⃣ 代表性工作详细拆解  

### 2.1 生成模型与逆问题（Diffusion、CFG、结构化注意力）

| # | 论文 | 核心贡献 | 方法亮点 | 任务/数据 | 实验关键结果 |
|---|------|----------|----------|-----------|---------------|
| **1** | *Sparse Scheduled Diffusion Guidance for Inverse Problems* (Spin) | 首次在**逆问题**中引入 **稀疏调度的后验采样**：从中间时间点 t\* 开始采样并只在少数预定步做数据一致性校正。 | ① Warm‑start 从 **posterior time‑marginal** 采样；② **轻量像素空间优化** 取代对 denoiser 的反向传播；③ 兼容 **latent diffusion** 与 **pixel‑space** 模型。 | 线性/非线性逆问题（如图像去噪、CT 重建）在 **FFHQ、ImageNet** 上测试。 | 重建质量与全程引导相当，**运行速度提升 2×（像素模型）至 50×（latent diffusion）**，显著降低显存占用。 |
| **29** | *C²FG: Control Classifier‑Free Guidance via Score Discrepancy Analysis* | 提供 **Classifer‑Free Guidance** 的 **时变理论上界**，解释固定权重的不足。 | 基于 **score discrepancy** 上界构造 **指数衰减控制函数**，实现 **plug‑in、无需再训练**。 | 多种 **条件扩散** 任务（图像编辑、文本‑图像生成）。 | 在 ImageNet‑100 与 COCO‑Caption 上实现 **与手工调参的 CFG 性能持平**，且对不同噪声尺度均表现稳定。 |
| **46** | *Rethinking Attention Output Projection: Structured Hadamard Transforms* | 用 **Walsh‑Hadamard Transform + 对角仿射** 替代密集的注意力投影，削减约 **25% 参数**。 | 通过 **正交、范数保持** 的结构化变换保留跨 head 信息；在 **大模型、长序列** 上提升 **FLOPs‑loss 效率**。 | 语言模型与图像‑文本混合任务（BERT‑style、ViT‑style）。 | 在相同训练 FLOPs 下取得 **更陡的验证损失下降曲线**，推理时 **内存/吞吐率随模型规模单调提升**。 |
| **58** | *Amortizing Maximum Inner Product Search with Learned Support Functions* | 将 **MIPS** 视作 **support function**，提出 **SupportNet**（输入‑凸网络）与 **KeyNet**（直接键回归）两种学习方案，实现 **查询分布‑特化的近似搜索**。 | ① 同时最小化 **值回归** 与 **梯度匹配**；② 引入 **1‑homogenization wrapper** 保证函数同质性；③ 对 **KeyNet** 用 **欧拉定理** 设计 **score consistency loss**。 | 大规模向量库（10⁶‑10⁸ 维）及固定查询分布。 | 在 **Netflix、Deep1B** 上达到 **>90% 匹配率**，查询时间比传统 **IVF‑PQ** 快 2‑3×，且可压缩数据库。 |
| **30** | *Are We Winning the Wrong Game? Revisiting Evaluation Practices for Long‑Term Time Series Forecasting* | 质疑当前 LTSF 评价仅靠 **MSE/MAE** 的单维度排行榜，提出 **结构保真、趋势鲁棒、决策效用** 三维评估框架。 | 通过 **多尺度谱分析**、**季节性保真度** 与 **下游决策模拟** 三类指标重新评估 10+ 基准。 | 典型 LTSF 数据集（ETTh, ETTm, Traffic, Electricity）。 | 发现 **Transformer‑based** 方法在 MSE 上领先但在 **趋势保持** 与 **决策收益** 上常被 **领先模型**（如 **DeepAR**）超越。对后续工作提出 **多目标评测** 要求。 |

---

### 2.2 模型校准、贝叶斯不确定性

| # | 论文 | 关键贡献 | 方法要点 | 实验场景 | 结果亮点 |
|---|------|----------|----------|----------|-----------|
| **2** | *Slumbering to Precision: Enhancing Artificial Neural Network Calibration Through Sleep‑like Processes* (SRC) | **睡眠‑式 Replay Consolidation (SRC)**：后训练阶段通过内部表征的 **随机 replay** 改进置信度校准，无需监督微调。 | 1）采用 **无标签 replay buffer**；2）仅更新 **少量权重**（学习率调低）；3）与 **temperature scaling** 兼容。 | AlexNet、VGG19 在 ImageNet‑val 上的 **Brier Score & Entropy**。 | 与仅 **temperature scaling** 相比 **Brier 降低 6%**，与两者组合 **误差‑熵折衷** 达到最佳；训练时间仅额外 **5%**。 |
| **6** | *Bayesian Transformer for Probabilistic Load Forecasting in Smart Grids* | 首次在 **负荷预测** 中把 **Monte Carlo Dropout**、**变分前馈层 (log‑uniform prior)** 与 **随机 Attention 噪声** 三种贝叶斯机制融合。 | - **PatchTST** 作为特征提取骨干；- **多层次多分位数 Pinball‑Loss** + **后训练等距回归**；- **1‑hour / 24‑hour / 168‑hour** 多时段评估。 | PJM、ERCOT、ENTSO‑E (德国、法国、英国) + NOAA 气象协变量。 | CRPS **0.0289**（比 Deep Ensembles 低 7.4%），**90.4% PICP**（接近名义 90%），在极端气候（热浪/寒潮）下 **PICP ≥ 89%**，显著优于 deterministic LSTM。 |
| **55** | *Data‑Driven Priors for Uncertainty‑Aware Deterioration Risk Prediction with Multimodal Data* (MedCertAIn) | 提出 **基于跨模态相似性的先验**（自监督表示 + 模式特异性噪声）用于 **贝叶斯神经网络**，在 ICU 预测中实现 **可靠不确定度**。 | 1）利用 **MIMIC‑IV** 与 **MIMIC‑CXR** 的 **自监督嵌入** 构造 **协同先验**；2）在 **GRU‑VAE** 上加入 **层级先验**；3）提供 **不确定度校准曲线**。 | 预测 **mortality、ICU readmission** 等多任务。 | 与 **Deep Ensembles、MC‑Dropout** 相比 **AUC ↑ 2.3%**，**Calibration Error ↓ 40%**，在少数样本（≤100）场景仍保持稳健。 |
| **59** | *Efficient Credal Prediction through Decalibration* | 将 **credal集合**（概率区间）生成成本降至 **单模型**，通过 **decalibration** 技术在每类上预测上下界。 | 受 **相对似然** 启发的 **interval校准**；对 **TabPFN、CLIP** 等基座模型直接输出 **可信区间**。 | 分类、图像检索、表格回归的 **覆盖率/效率** 评估。 | 在 **AdvBench** 上实现 **>95% 覆盖率** 且 **推理时间仅比单模型多 8%**；显著降低 **可信集合构建的计算壁垒**。 |
| **95** | *Revisiting Sharpness‑Aware Minimization: A More Faithful and Effective Implementation* (XSAM) | 分析 **SAM** 的单步/多步梯度近似误差，提出 **eXplicit Sharpness‑Aware Minimization (XSAM)**，显式估计局部最大点方向。 | ① 直接 **梯度显式预测上升点**；② 设计 **多步搜索空间** 配合 **显式梯度**；③ 计算开销几乎不变。 | CIFAR‑10/100、ImageNet‑1K 的 **正规化/泛化** 评测。 | 与原始 **SAM** 相比 **Top‑1 提升 0.5‑1.2%**，在 **大模型 (ViT‑B/16)** 上保持 **收敛速度不变**，且在 **低学习率** 场景更稳健。 |

---

### 2.3 LLM 推理、对齐与安全  

| # | 论文 | 关键创新 | 核心技术 | 评价场景 | 主要发现 |
|---|------|----------|----------|----------|-----------|
| **3** | *Reject, Resample, Repeat: Understanding Parallel Reasoning in Language Model Inference* | 将 **多样本采样+剪枝** 视作 **Sequential Monte Carlo (SMC)**，给出 **非渐近采样误差界** 与 **采样次数‑奖励评估**。 | 1）**Process Reward Model** 估计终端奖励；2）理论上 **非渐近误差** 与 **采样评估** 成正比；3）提出 **SMC 改进**（自适应重采样）。 | 生成式 QA、代码生成的 **多样本** 设定。 | 实验证明 **SMC 条件** 能解释 **采样误差**，但对 **最终准确率** 影响有限，暗示单纯采样理论不足，需要 **答案质量评估**。 |
| **27** | *DARC: Disagreement‑Aware Alignment via Risk‑Constrained Decoding* | **推理时** 通过 **分布式鲁棒 (KL‑robust) 目标** 对 **人类偏好分歧** 进行风险约束，**无需再
