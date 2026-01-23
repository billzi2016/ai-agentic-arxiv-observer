# 2026-01-18 · cs.LG · Part 1/1

> 论文数：34 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑01‑18 cs.LG 研究动态报告**  
（共 34 篇论文，全文基于摘要内容撰写，未加入任何猜测或未出现的信息）

---

## 一、热点概览

| 主题 | 关键趋势 |
|------|----------|
| **大语言模型（LLM）推理加速与对齐** | 用 **强化学习** 动态调节推理树结构、在 **Hilbert 空间** 中实现正交投影、以及 **多样性激励** 的 RL‑Fine‑Tuning 正在突破传统采样与 KL‑约束的瓶颈。 |
| **多模态健康与生物信号建模** | 趋向 **跨模态基础模型**（PPG + EHR）以及 **时频感知的自监督预训练**，以捕获从微观波形到全局节律的多尺度信息。 |
| **时序预测与概率建模** | **单次前向推断** 的混合分布（GMM、Patch‑Token）以及 **自监督时序表征** 正在提升长序列预测的效率与精度。 |
| **可解释性、可靠性与不确定性** | 将 **统计先验** 与 **神经注意力** 融合、引入 **神经符号约束**、以及 **SHAP** 等解释工具，使模型在医学、工业等高风险领域更易监管。 |
| **自动机器学习 & 超参数搜索** | **LLM‑驱动的语义先验** 与 **贝叶斯优化** 的协同搜索、以及 **MLaaS 场景化基准** 正在降低 AutoML 的使用门槛。 |
| **强化学习 & 多智能体协同** | 在 **通信受限** 环境下的 **基准策略预测**、以及 **多样性保持** 的 RL‑Fine‑Tuning，正在提升分布外鲁棒性。 |
| **物理科学机器学习** | **拉格朗日神经网络的稳定化**、**半定规划量子通道学习**以及 **矩阵对数行列式的矩迹估计**，展示了机器学习在基础科学中的算法创新。 |
| **面向真实世界的跨域应用** | **气候灾害预测**、**电动汽车充电调度**、**牙科风险评估**、**中风功能预后**、**生物标志物流量预测** 等，体现了机器学习向复杂、多模态、实时系统的渗透。 |

---

## 二、核心方向深度综述

### 1. 大语言模型（LLM）推理加速与对齐  

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验/效果 |
|------|----------|----------|----------|-----------|
| **[1]** | **Speculative Sampling with Reinforcement Learning** | 首个基于 **强化学习（RL）** 的 **Speculative Sampling（SpS）** 超参数自适应框架 **Re‑SpS**。 | - 采用 LLM 隐状态作为 **高效状态表示**；<br> - 引入 **多步动作持久**（action persistence）以捕获上下文长期依赖；<br> - 动态调节树形草稿（draft tree）结构的宽度/深度。 | 在 5 大基准上相较 **EAGLE‑3** 提升 **最高 5.45×**（相对于原始 LLM）和 **1.12×**（相对于 EAGLE‑3），且生成质量保持不变。 |
| **[18]** | **Orthogonalized Policy Optimization**（OPO） | 将 **LLM 对齐** 的策略更新从概率单纯形映射到 **Hilbert L²(πₖ) 空间**，实现 **正交投影** 的闭式更新公式。 | - 将 KL 约束转化为 **线性正交约束** `<v,1>_{πₖ}=0`；<br> - 通过 **化学势**（均值剔除）实现概率守恒；<br> - 兼容 **欧几里得镜像下降** 与 **线性响应** 视角。 | 在 **MATH** 基准上避免梯度饱和，实现更高的长期奖励及 OOD（分布外）泛化，优于常见 **KL‑clip** 基线。 |
| **[16]** | **Beyond the Dirac Delta: Mitigating Diversity Collapse in Reinforcement Fine‑Tuning for Versatile Image Generation**（DRIFT） | 解决 RL‑Fine‑Tuning 中 **多样性崩塌**（policy收敛至 Dirac δ）的问题，提出 **三路激励**：采样过滤、随机 Prompt、奖励形状多样性。 | - **采样层**：只保留奖励集中子集，防止异常奖励拉低多样性；<br> - **Prompt 层**：对条件词进行随机扰动，扩展条件空间；<br> - **优化层**：基于潜在奖励的 **potential‑based shaping**，显式提升 intra‑group 多样性。 | 在多项视觉任务上实现 **9.08%–43.46%** 的多样性提升和 **59.65%–65.86%** 的对齐提升，形成 **Pareto‑dominant** 曲线。 |

**共性与趋势**  
- 传统的 **采样/KL 约束** 已被 **RL 动态调节** 与 **正交投影** 等更具理论保障的方式取代。  
- 目标不再是单纯加速，而是 **在保持或提升生成质量的前提下** 同时 **保证模型多样性** 与 **对齐安全性**。  
- 未来可能出现 **统一的 RL‑based 对齐框架**，既负责推理速度，也负责分布外鲁棒性与安全约束。

---

### 2. 多模态健康与生物信号基础模型  

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验/效果 |
|------|----------|----------|----------|-----------|
| **[3]** | **Wavelet‑Driven Masked Multiscale Reconstruction for PPG Foundation Models** | 首个 **时频多尺度自监督** 预训练任务 **MMR**，针对 **PPG**（光电容积脉搏波）信号的 **多分辨率** 特征进行掩码重构。 | - 用 **离散小波变换** 将 10 s PPG 切分为多尺度系数；<br> - 随机遮盖系数后让 **Transformer** 重建；<br> - 强制模型跨尺度信息融合。 | 在 17/19 健康任务上 **优于或匹配** 现有公开的 PPG、时间序列以及通用自监督模型，且**波形形态**与**节律**特征均得到显著提升。 |
| **[4]** | **Learning Longitudinal Health Representations from EHR and Wearable Data** | 提出 **跨模态连续时间潜在过程** 框架（分别的 **模态编码器 + 共享时间骨干**），实现 **EHR 与可穿戴信号** 的统一表征。 | - **自监督** + **跨模态对齐** 目标；<br> - 对齐的时间轴保证 **长期一致性**；<br> - 可在缺失数据情况下仍保持鲁棒性。 | 在 **生理预测** 与 **风险建模** 多任务上，较仅用 EHR 或仅用可穿戴的基线 **显著提升**，尤其在 **长预测视距** 与 **缺失数据** 场景表现突出。 |
| **[5]** | **Wavelet‑Aware Anomaly Detection in Multi‑Channel User Logs via Deviation Modulation and Resolution‑Adaptive Attention** | 为企业 **内部日志** 构建 **多分辨率波束** 异常检测框架。 | - **偏差调制** 抑制常规行为、放大异常；<br> - **DWT** 生成多尺度特征；<br> - **分辨率自适应注意力** 自动聚焦最具辨识力的频段。 | 在 **CERT r4.2** 基准上在 **Precision/Recall/F1** 各维度均超越现有方法，且在不同时间粒度下保持稳健。 |
| **[19]** | **Graph Attention Networks with Physical Constraints for Anomaly Detection** | 将 **水分配系统的水动力学守恒律** 融入 **图注意力网络**，实现对 **网络级别异常** 的高精度检测。 | - 将 **质量、能量守恒残差** 作为节点特征；<br> - **双向 LSTM** 捕获时空演化；<br> - **多尺度聚合** 从节点到全网。 | 在 **BATADAL** 数据集上得到 **F1 = 0.979**，比最优基线提升 **3.3 pp**，且对 **15% 参数噪声** 具高度鲁棒。 |

**共性与趋势**  
- **时频/多尺度** 处理（小波、图信号）成为从**噪声繁杂**的生理/日志数据中提取诊断特征的核心手段。  
- **跨模态统一时序表示**（EHR+Wearable）揭示了**连续时间潜在过程**在提升预测可靠性方面的潜力。  
- 未来的健康基础模型将更加注重 **物理约束** 与 **自监督多尺度任务** 的结合，以实现 **跨设备、跨场景的可迁移表示**。

---

### 3. 时序预测与概率建模  

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验/效果 |
|------|----------|----------|----------|-----------|
| **[6]** | **TimeGMM: Single‑Pass Probabilistic Forecasting via Adaptive Gaussian Mixture Models with Reversible Normalization** | 首个 **单前向** 完成 **高阶概率预测** 的 **GMM** 框架。 | - **GRIN**（GMM‑adapted Reversible Instance Normalization）动态适配时间‑概率漂移；<br> - **Temporal Encoder** 捕获时序依赖；<br> - **Conditional Temporal‑Probabilistic Decoder** 同时输出 **混合权重、均值、方差**。 | 在多项基准上 **CRPS 提升 22.48%**，**NMAE 提升 21.23%**，显著超越基于采样的 SOTA 方法。 |
| **[21]** | **Patch‑Level Tokenization with CNN Encoders and Attention for Improved Transformer Time‑Series Forecasting** | 将 **局部 CNN** 产生的 **时间片段（patch）** 作为 **Token**，再交给 **Transformer** 捕捉跨片段依赖。 | - 两阶段：**CNN → Patch Token** → **Self‑Attention** → **Transformer Encoder**；<br> - 在 **更长序列**、**更高维度** 时保持 **计算可扩展性**。 | 在合成多变量数据上，较纯 CNN 基线在 **长上下文** 场景下表现更佳，且与最新 **Patch‑Transformer** 相竞争。 |
| **[12]** | **Time‑Continuous Modeling for Temporal Affective Pattern Recognition in LLMs** | 为 **LLM** 引入 **连续时间情感序列** 数据集与 **物理驱动神经网络**（Physics‑Informed NN）框架，探索 **时间动态情感** 的建模。 | - 将
