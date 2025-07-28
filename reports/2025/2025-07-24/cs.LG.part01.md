# 2025-07-24 · cs.LG · Part 1/1

> 论文数：52 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑07‑24 cs.LG 每日研究动态报告**  
（共 52 篇论文，按主题聚合，兼顾非专业读者的可读性）

---

## Ⅰ 整体概览

本日的 **机器学习（cs.LG）** 版块呈现出四大热点：

| 热点方向 | 代表性子议题 | 关键技术/概念 |
|----------|--------------|---------------|
| **大语言模型（LLM）微调与强化学习** | GRPO / GSPO 训练效率、前缀置信度自提升、LLM‑驱动对抗攻击 | 训练动态预测、序列重要性比、奖励迭代、Prefix‑Confidence |
| **模型压缩与不确定性** | 超低比特量化、混合精度、Fisher 近似、LoRA‑驱动的知识蒸馏 | Squeeze10‑LLM、GPTQ‑Babai、Squisher、Evidential Distillation |
| **科学计算/物理驱动机器学习** | 神经算子、低秩 HyperDeepONet、可缩放网格粗化、尺度一致学习 | 神经 PDE 代理、PI‑LoRA‑HyperDeepONet、Scale‑Consistent Neural Operators |
| **图神经网络（GNN）与图学习安全** | 类别不平衡+噪声、迭代记忆、半异步联邦、比特翻转鲁棒聚合 | GraphALP、ChronoSelect、FedSA‑GCL、GLANCE、Ralts |

此外，**隐私保护、持续学习安全、数据增强与自监督、领域特化应用（海洋、能源、金融、医疗等）** 也在本日的论文中形成若干支流。

下面按照上述热点，对每篇论文的核心贡献、方法特点、实验场景以及亮点进行系统梳理。

---

## Ⅱ 热点方向详细解读

### 1️⃣ LLM‑强化学习（RL）微调及其安全/效率改进  

| # | 论文标题 | 主要贡献 | 方法要点 | 实验/数据 | 关键结果 |
|---|----------|----------|----------|-----------|----------|
| **1** | *Predictive Scaling Laws for Efficient GRPO Training of Large Reasoning Models* | 提出 **预测性缩放律** 来建模 **GRPO**（Group Relative Policy Optimization）训练曲线，实现提前停训。 | 经验公式依赖 **模型规模、初始性能、训练进度**；识别 **慢启动‑快速提升‑平台期** 三阶段。 | Llama / Qwen (3B‑8B) 推理任务微调。 | 停在平台期前可省约 **30‑40%** 计算，性能几乎不降。 |
| **3** | *Group Sequence Policy Optimization* | 引入 **GSPO**：以 **序列整体 likelihood** 计算重要性比、进行 **序列级 clipping**，提升训练稳定性。 | 与 GRPO 对比，改用 **token‑level → sequence‑level** 重要性比。 | Qwen3 系列模型的 RL 微调实验。 | 训练效率提升 **≈25%**，Mixture‑of‑Experts (MoE) RL 训练更稳。 |
| **8** | *Policy Disruption in Reinforcement Learning: Adversarial Attack with Large Language Models and Critical State Identification* | 首次利用 **LLM 生成对抗奖励**，在不改环境的前提下诱导目标策略产生次优行为。 | 两阶段：① **奖励迭代优化**（LLM 生成恶意奖励），② **关键状态识别**（找出最脆弱的状态）。 | 多种离线 RL 环境对比基线。 | 攻击成功率显著高于传统环境/策略修改方法。 |
| **9** | *Maximizing Prefix‑Confidence at Test‑Time Efficiently Improves Mathematical Reasoning* | 通过 **前缀置信度**（前 32 token 的模型自信）挑选最有前景的尝试，仅继续该尝试。 | 与多数投票、BoN（best‑of‑N）比较；亦测试 **test‑time training**。 | GSM8K、MATH500、AMC23/24/25 等 5 大数学推理数据集。 | Prefix‑Confidence 在 **计算‑精度** 权衡上优于多数投票，且对长度偏置更鲁棒。 |
| **26** | *Revisiting Bisimulation Metric for Robust Representations in Reinforcement Learning* | 对经典 **bisimulation metric** 进行两大改进：更精准的 **reward gap** 定义 + **自适应系数** 更新。 | 引入 **状态‑动作对度量** 以及理论收敛证明。 | DeepMind Control、Meta‑World 基准。 | 表现优于原始 bisimulation，特别在训练后期的表示区分度提升。 |
| **30** | *The Geometry of LLM Quantization: GPTQ as Babai's Nearest Plane Algorithm* | 证明 **GPTQ**（后训练量化）等价于 **Babai 最近平面算法**，从而获得 **误差上界**。 | 逆向从 **后向执行** 解析几何视角；利用上界设计 **无剪枝量化**。 | LLaMA 系列模型 6 种任务。 | 新量化在保持精度的同时比原 GPTQ 快 1.6×。 |

**非专业解释**：  
- **GRPO / GSPO** 是让大语言模型在“思考”时通过奖励信号学习的技术，类似让模型玩游戏并从得分中改进。  
- **前缀置信度** 把模型自己算出的“这段话有多靠谱”作为挑选答案的依据，省去盲目穷举。  
- **GPTQ 与 Babai 算法** 的对应关系把一个看似“黑盒”量化过程解释成几何学中的投影问题，帮助我们把误差控制在可预测范围。

### 2️⃣ 模型压缩、量化与不确定性估计  

| # | 论文标题 | 主要贡献 | 方法要点 | 实验/数据 | 关键结果 |
|---|----------|----------|----------|-----------|----------|
| **5** | *Squeeze10‑LLM: Squeezing LLMs' Weights by 10 Times via a Staged Mixed‑Precision Quantization Method* | 通过 **1‑bit/4‑bit混合**（80%×1bit, 20%×4bit）实现 **平均 1.6bit/权重** 的极端压缩。 | **PBAR**：权重重要性度量考虑激活影响；**FIAS**：保留完整激活信息防止层间误差累积。 | LLaMA / LLaMA‑2 六个零‑shot 分类任务。 | 零‑shot准确率从 43%→56%（显著超越同等 PTQ）。 |
| **30** | 同上（几何解释） | 见上表 |  |  |  |
| **45** | *Fishers for Free? Approximating the Fisher Information Matrix by Recycling the Squared Gradient Accumulator* | **Squisher**：直接复用 Adam/AdamW 里的 **梯度平方累加器** 近似 **Fisher 对角**，几乎不额外开销。 | 对比传统采样、EMA 近似；五类实际任务验证。 | 5 大应用场景（迁移学习、剪枝、RL 等） | 近似误差与真 Fisher 相当，且计算时间下降 70%+。 |
| **31** | *Neural Tangent Kernels and Fisher Information Matrices for Simple ReLU Networks with Random Hidden Weights* | 给出 **2‑层 ReLU 随机权重网络** 的 **NTK** 与 **Fisher** 的显式谱分解公式。 | 分析两者的线性变换关系并给出特征函数。 | 理论推导 + 小规模实验验证。 | 为理解大模型训练动态提供解析工具。 |
| **23** | *Efficient Uncertainty in LLMs through Evidential Knowledge Distillation* | 将 **多次前向采样**（教师）蒸馏至单次前向的学生模型，实现 **即时不确定性估计**。 | 两种蒸馏：① 传统 softmax；② **Dirichlet** 输出 + **Evidential学习**。 | 多分类基准（GLUE‑like） | 学生模型在 **预测** 与 **不确定性** 质量上接近教师，且仅一次前向。 |
| **45**（再次） | 同上 |  |  |  |  |

**非专业解释**：  
- **量化** 把模型权重从 16‑bit（甚至 32‑bit）压缩到 1‑bit/4‑bit，显著减小存储和算力需求。  
- **PBAR / FIAS** 把每个权重对于激活的影响量化，使得极端压缩仍能保持大模型的“思考”。  
- **Fisher 信息** 衡量每个参数对模型输出“不确定度”的敏感度，传统上计算昂贵，Squisher 把已算好的 Adam 梯度直接回收，等于“免费”得到它。

### 3️⃣ 科学计算与物理驱动机器学习  

| # | 论文标题 | 主要贡献 | 方法要点 | 实验/数据 | 关键结果 |
|---|----------|----------|----------|-----------|----------|
| **2** | *Multiscale Neural PDE Surrogates for Prediction and Downscaling: Application to Ocean Currents* | 建立 **神经算子 + 多尺度下采样** 框架，既能求解 PDE，又能把 **Copernicus 海流** 卫星数据 **任意分辨率** 重建。 | (a) 监督学习的神经算子（类似 DeepONet）， (b) **下采样模型** 用于高分辨率预测。 | 实际 Copernicus 海流 + 合成 Navier‑Stokes 数据。 | 能在不增加输入分辨率的情况下生成细粒度海流图，显著提升海岸管理精度。 |
| **18** | *Self‑Supervised Coarsening of Unstructured Grid with Automatic Differentiation* | 用 **k‑means + 自动微分** 对 **非结构化网格** 进行自监督粗化，误差通过 **梯度** 直接优化。 | 在 **线性抛物方程** 与 **波动方程** 上测试，网格点数最高压缩 **10×**，关键区域误差 < 2%。 | 2 种 PDE 基准 | 证明了基于 **可微物理** 的网格压缩可保持关键动力学。 |
| **22** | *Low‑rank adaptive physics‑informed HyperDeepONets for solving differential equations* | 将 **HyperDeepONet** 与 **LoRA**（低秩适配）结合，显著降低 **超网络** 参数量。 | **PI‑LoRA‑HyperDeepONet**：在物理约束下训练，使用低秩矩阵代替完整超网络权重。 | 常微分方程 & 偏微分方程（Navier‑Stokes, Helmholtz 等） | 参数量下降 **70%**，同时 **误差下降 5‑10%**。 |
| **48** | *Scale‑Consistent Learning for Partial Differential Equations* | 利用 **PDE 的尺度一致性** 设计 **数据增强 + 损失**，实现跨尺度的 **神经算子** 泛化。 | 通过 **子域‑全域一致性** 损失，让模型在 **Re=1000** 上训练后能在 **Re=250‑10000** 泛化。 | Burgers, Darcy, Helmholtz, Navier‑Stokes 数据 | 平均误差比基线下降 **34%**，展示了真正的跨尺度学习。 |
| **32** | *Beyond Internal Data: Constructing Complete Datasets for Fairness Testing* | **合成完整数据集**（含人口属性）以在缺乏真实公平测试数据时评估模型偏差。 | 使用 **交叉重叠数据源** 生成符合原始特征‑属性关系的合成数据。 | 多个真实数据集对比验证 | 合成数据的公平性指标与真实数据高度一致，提供了 **“数据‑free”公平测试** 方案。 |

**非专业解释**：  
- **神经算子** 把直接求解微分方程的过程视为一个“大函数”，输入是 PDE 的系数或初始条件，输出是整个解场。  
- **自监督网格粗化** 像是在高精度网格上“跑步”，然后让网络学习如何用更少的“步点”跑出相同的轨迹。  
- **尺度一致性** 指同一个物理方程在不同空间尺度上只是一种比例变换，这种数学特性被用来训练更“通用”的模型。

### 4️⃣ 图神经网络（GNN） 与图学习的安全、效率、联邦化
