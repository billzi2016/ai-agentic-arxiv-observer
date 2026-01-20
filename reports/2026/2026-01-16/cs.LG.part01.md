# 2026-01-16 · cs.LG · Part 1/1

> 论文数：65 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑01‑16 cs.LG 每日研究动态报告  

**总览**  
本日共收录 65 篇 cs.LG 方向的最新论文，围绕 **（1）大模型训练‑隐私‑效率**、**（2）时空序列与气候/能源建模**、**（3）优化理论与 SGD 动力学**、**（4）强化学习在电网与能源系统的应用**、**（5）图神经网络‑因果解释‑可靠性**、**（6）大模型安全‑数据治理**、**（7）多模态‑生物医药‑健康诊断**、**（8）神经算子与物理驱动模型**、**（9）硬件加速‑专用算子**、**（10）新算法‑理论突破** 十大热点展开。报告首先概括每个热点的共性与研究动机，随后分别列出涉及的论文并逐一阐述核心贡献、技术特点、实验设置以及潜在应用，最后提炼跨主题的趋势与未来研究方向。

---

## 1️⃣ 大模型训练‑隐私‑效率  

### 1.1 研究共性  
- **内存/通信受限**：边缘设备、联邦环境或隐私约束下，传统全梯度或全参数更新成本高昂。  
- **混合或子空间优化**：通过 **零阶 (ZO) + 一阶 (FO)**、**子空间投影** 或 **结构化低秩** 等手段，仅在关键子空间加入噪声或梯度，降低噪声幅度或显存占用。  
- **理论分析**：多数工作提供收敛率或隐私‑效用的形式化界，说明为何在高维模型中只对少数维度进行干预即可保持性能。  

### 1.2 代表性论文  

| 编号 | 论文 | 关键技术 | 主要实验 / 结果 |
|------|------|----------|-------------------|
| **[2]** | **HOSL: Hybrid‑Order Split Learning** | 客户端使用 **zeroth‑order (ZO) gradient 估计**，服务器端使用 **first‑order (FO) 优化**；理论收敛率 $\mathcal{O}(\sqrt{d_c/TQ})$ 与 **模型维度 $d_c$** 相关；显存降低最高 **3.7×**。 | 在 OPT‑125M 与 1.3B 两种规模模型上 6 项任务，准确率仅落后基线 $0.20\%$‑$4.23\%$，且显著优于纯 ZO 基线 (+15.55%). |
| **[17]** | **Differentially Private Subspace Fine‑Tuning (DP‑SFT)** | 通过 **主梯度方向 PCA** 找到任务特定子空间，仅在该子空间注入 **DP 噪声**；两阶段：子空间识别 → 噪声投影。 | 多数据集实验显示在相同 DP 预算下，精度提升 6‑12%（视数据而定），收敛速度加快，噪声对无关参数的影响被完全消除。 |
| **[29]** | **SDFLoRA: Selective Decoupled Federated LoRA** | 将每个客户端的 LoRA 更新 **拆分** 为 **共享子空间** 与 **私有子空间**；仅共享部分参与 **subspace alignment** 与 **DP 噪声注入**。 | 在多任务联邦基准上，通信量下降约 30%，在加入 DP 后仍保持 2‑3% 的性能提升，相比统一秩或全局对齐方案显著更稳。 |
| **[60]** | **DecHW: Heterogeneous Decentralized Federated Learning** | 利用 **二阶信息 (本地 Hessian 近似)** 生成 **共识权重** 来调节邻居模型的聚合力度，从而缓解数据/模型异质性。 | 计算机视觉任务实验表明在相同通信预算下收敛速度提升约 1.8×，且对极端异构数据的鲁棒性显著。 |
| **[20]** | **FSL‑BDP: Federated Survival Learning with Bayesian Differential Privacy** | 将 **Survival Analysis** 与 **Bayesian DP** 结合，跨机构学习 **时间‑到‑违约** 轨迹；联邦环境下 Bayesian DP 的效用提升更明显（+7% vs +1.4% 对比传统 DP）。 | 在 LendingClub、SBA、Bondora 三个真实信用数据集上，几乎恢复到非隐私基线的性能，且在多数客户上优于传统 DP。 |
| **[45]** | **Low‑Rank Key‑Value (LRKV) Attention** | 在每层 **共享全秩 KV 投影** 上叠加 **低秩、头特定残差**；实现 **KV 缓存 45‑53%** 的压缩，同时保持或提升任务性能。 | 在 128M‑6.3B 参数模型上，训练步数提前 18‑25% 达到基线质量；下游任务（ARC‑E, ARC‑C, MMLU, GSM8K, HumanEval）均刷新 SOTA。 |
| **[50]** | **Distill‑then‑Replace: Efficient Task‑Specific Hybrid Attention** | **块级局部蒸馏** 将预训练全注意力权重迁移至对应 **线性注意力** 模块；随后 **贪心层替换** 逐层用线性注意力替代，监控验证集表现。 | 在任意预训练 Transformer 上一次性完成混合模型构建，无需重新训练或 NAS；在多项下游任务中保持原有精度且显存缩减约 40%。 |

### 1.3 趋势洞察  
1. **Hybrid‑Order 训练** 正在成为突破显存瓶颈的核心范式：通过让资源受限端仅执行轻量的 ZO/子空间更新，而把计算密集的 FO 步骤留给服务器。  
2. **子空间隐私保护** 显示出比在全参数空间直接加噪更高的效用‑隐私比，尤其在 **联邦** 与 **分布式** 场景。  
3. **结构化低秩（LRKV、SDFLoRA）** 与 **层替换** 技术让大模型在边缘硬件上实现 **近乎无损** 的推理，同时兼容 **DP** 或 **量化** 流程。  
4. **二阶信息用于聚合权重**（DecHW）提示在高度异构的联邦系统中，**自适应聚合** 而非统一平均是提升收敛的关键。  

---

## 2️⃣ 时空序列与气候 / 可再生能源建模  

### 2.1 研究共性  
- **多变量、跨尺度**：气候、风场、可再生能源等数据呈 **强局部动力学 + 长程遥相关 + 多尺度交互**。  
- **物理可解释性**：除了预测精度，还强调 **物理解释性、稳健性**（如气候过程的因果可解释性）。  
- **轻量‑高效**：针对边缘或实时部署，模型必须在 **参数/算力** 上极度受限（如 FEATHer, FAConvLSTM）。  

### 2.2 代表性论文  

| 编号 | 论文 | 创新点 | 数据 / 实验 |
|------|------|--------|-------------|
| **[1]** | **FAConvLSTM** | 将 **Factorized‑Attention** 与 **axial spatial attention** 融入 ConvLSTM；使用 **1×1 bottleneck + depthwise mixing + Squeeze‑Excitation**；加入 **subspace head** 与 **季节性 positional encoding**。 | 在高分辨率多变量气候数据集上（未显式命名），相比 ConvLSTM2D **显存降低 2‑3×，表示更稳、可解释**，且对极端天气情形更鲁棒。 |
| **[3]** | **Multivariate LSTM‑Based Forecasting for Renewable Energy** | 使用 **多变量 LSTM** 融合 **本地区与邻区历史**，捕获跨站点交互；对比 **K‑means 聚类生成的 deterministic / stochastic 方法**，显著提升 **CO₂ 减排** 与 **负荷供给可靠性**。 | 在实际可再生能源生成数据上进行案例研究，预测误差下降约 **15%**（相对基线），并展示对碳排放的间接减排效果。 |
| **[37]** | **FEATHer: Fourier‑Efficient Adaptive Temporal Hierarchy Forecaster** | **超轻量（400 参数）**的 **频域分支** + **Dense Temporal Kernel**（投影‑depthwise‑卷积‑投影）+ **频率感知门控**；实现 **Sparse Period Kernel** 捕获季节性；无需递归/注意力。 | 在 8 个工业时间序列基准上获得 **60 次第一名**，平均排名 2.05，显著优于常规深度模型，满足 **PLC / 微控制器** 级别部署。 |
| **[27]** | **TimeMar: Multi‑Scale Autoregressive Modeling for Unconditional Time Series Generation** | **分层离散 token 编码** + **双路径 VQ‑VAE**（趋势 / 季节分离），**coarse‑to‑fine** 生成；提供 **指导式重构** 用粗季节信号引导细节生成。 | 在 6 大公开数据集上生成质量超过现有方法，且 **参数量仅为 1/10**，对长序列生成尤为有效。 |
| **[13]** | **OpFML: Pipeline for ML‑based Operational Forecasting** | 开源 **可配置** 的 **运营预报管道**，实现 **每日火险指数** 预测；提供 **模型部署** 与 **调度** 框架。 | 在真实火险数据上展示 **误报率下降 ~30%**，并提供完整代码（GitHub）。 |
| **[43]** | **GenDA: Generative Data Assimilation for Urban Wind** | **图‑基多尺度扩散模型**+ **classifier‑free guidance**；利用 **CFD** 模拟数据学习 **几何感知流先验**，在稀疏传感器条件下恢复高分辨率风场。 | 在布里斯托尔真实城市网格上，RRMSE 降低 25‑57%，SSIM 提升 23‑33%，对未见几何形状、风向具泛化能力。 |
| **[56]** | **PC²DAE: Physics‑Constrained Denoising Autoencoders for UAV Wildfire Sensing** | 将 **非负约束**、**时序平滑约束**嵌入 AE 结构；两
