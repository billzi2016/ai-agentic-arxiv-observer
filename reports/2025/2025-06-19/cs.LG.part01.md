# 2025-06-19 · cs.LG · Part 1/1

> 论文数：68 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑06‑19  cs.LG（机器学习）每日研究动态报告**  
（共 68 篇论文，本文在保持原始技术细节的前提下，按照研究主题进行归类、概括核心贡献、方法特点、实验场景及值得关注的趋势。所有模型、数据集、方法名称均保留原英文写法，不作翻译。）

---

## Ⅰ. 热点概览

| 主题 | 代表性论文 | 研究焦点 | 近期趋势 |
|------|------------|----------|----------|
| **决策与强化学习** | ①‑Competing Bandits in Matching Markets via Super Stability、③‑On the optimal regret of collaborative personalized linear bandits、⁹‑VRAIL、⁴⁴‑Robust Reward Modeling via Causal Rubrics、⁵⁶‑Energy‑Based Transfer for RL、⁶⁰‑Learning Causally Predictable Outcomes … | 多智能体协作、个性化线性 bandit、解释型 RL、鲁棒奖励模型、能量‑基迁移、因果‑驱动的长期疗效学习 | **跨任务协作、因果解释、能量‑驱动安全性** |
| **大模型训练/效率** | ④‑One Period to Rule Them All、⁶‑LazyEviction、⁴⁹‑SparseLoRA、⁴¹‑Drag‑and‑Drop LLMs、⁴⁰‑Optimizing MoE Routers、⁴⁵‑Joint Tensor‑Train Parameterization for LoRA、⁵⁰‑Subspace‑Boosted Model Merging、⁵⁴‑Free‑Probability Transformer Analysis | 关键学习期、KV 缓存压缩、稀疏 LoRA、零样本 Prompt‑to‑Weights、Mixture‑of‑Experts 路由、张量分解 LoRA、模型合并、谱理论解析 | **训练时间/能耗大幅下降、参数‑稀疏化、跨模型 Prompt 迁移、理论驱动的收敛分析** |
| **生成模型、扩散与图生成** | ②‑CORAL: Disentangling Latent Representations in Long‑Tailed Diffusion、³⁰‑Improved Exploration in GFlownets via Enhanced Epistemic Neural Networks、³³‑Watermarking Autoregressive Image Generation、³⁸‑Directo (Directed Graph Generation)、⁴⁷‑Progressive Inference‑Time Annealing (PITA)、⁶⁴‑AutomataGPT | 长尾 diffusion、GFlowNet 探索、图像生成水印、定向图生成、基于扩散的 Boltzmann 采样、CA 预测 + 规则推断 | **长尾处理、探索‑不确定性、生成模型可追溯、跨模态/图结构生成** |
| **多模态/脑机交互** | ⁸‑Bridging Brain with Foundation Models through Self‑Supervised Learning、¹³‑CRIA (EEG)、¹⁸‑B2P‑GL (脑疾病诊断)、²⁴‑Sequential Causal Discovery with Noisy LM Priors、⁴⁶‑Black‑Box Privacy Attacks on Shared Representations、⁶¹‑Semantic Outlier Removal、⁶³‑Relational Deep Learning | 自监督脑信号、跨视图 EEG 表征、脑‑人口图、语言模型先验因果发现、共享表征隐私泄露、语义去噪、关系型图学习 | **自监督跨模态、隐私‑安全、因果‑强化的知识融合** |
| **时序/时间序列建模** | ⁷‑AutoHFormer (Hierarchical Autoregressive Transformer)、⁴⁹‑SparseLoRA（在时序任务的加速实验） | 分层因果‑自回归、稀疏化在长序列上的效能 | **子二次复杂度、跨尺度注意力** |
| **图神经网络结构优化** | ¹⁹‑Mitigating Over‑Squashing, ²⁰‑Vision‑Guided Chunking for RAG、²⁸‑Over‑Squashing (spectral sparsification)、⁶²‑SlepNet (Slepian bases) | 结构瓶颈、跨模态 Chunk、谱‑保持稀疏化、子图‑Slepian 表征 | **保持图谱信息、降低过度平滑** |
| **可解释/理论分析** | ⁵‑On the Limits of Sparse Autoencoders、⁴²‑Floating‑Point Neural Networks Are Provably Robust Universal Approximators、⁶³‑A Distributional‑Lifting Theorem for PAC Learning、⁶⁴‑State‑Space Kolmogorov‑Arnold Networks | 稀疏自编码、浮点鲁棒通用逼近、PAC 学习提升、可解释系统辨识 | **理论深度提升、可解释性与表达能力的平衡** |
| **应用导向** | ¹⁵‑RL‑Driven Deep Unfolding for Massive MIMO‑OFDM、¹⁶‑CAAC for QoS‑aware WMMSE、²⁶‑Synthetic ALS‑EEG Data Augmentation、³⁵‑Cattle Behavior & Estrus Detection、⁴⁸‑Manifold Learning for Cardiac Arrhythmia、⁶⁶‑FFINO for Underground Hydrogen Storage、⁶⁷‑Quality‑over‑Quantity (PVI) 等 | 无线资源管理、QoS 适配、医学 EEG 增强、畜牧行为监测、心律失常无标签检测、氢储存流体模拟、数据量化削减 | **跨行业深度学习渗透、数据稀缺与不均衡的生成/强化解决方案** |

---

## Ⅱ. 代表性工作细分解读

### 1. 多智能体 Bandit 与匹配市场（①、③）

- **① Competing Bandits in Matching Markets via Super Stability**  
  - **核心贡献**：首次在匹配市场中引入双侧（求职者‑岗位）奖励不确定性；利用 Irving (1994) 的 *super‑stability* 概念，证明 **Extended Gale‑Shapley (GS)** 能在不完整信息下实现 **真正的稳定匹配**。  
  - **算法特性**：中心化算法在实例‑依赖的 admissible gap 参数下实现 **对数级别的最坏稳态 regret**；还给出 **去中心化** 版本，仅多出常数因子。  
  - **实验**：在随机生成和真实匹配数据上对比标准 GS，展示更低的二元稳态 regret 并提供 **instance‑dependent 下界**，说明 super‑stable 匹配是问题难度的关键因素。

- **③ On the optimal regret of collaborative personalized linear bandits**  
  - **核心贡献**：对 **协同个性化线性 bandit** 给出信息论下界，揭示 **代理数量 m、交互回合 n 与异质度 σ** 的三阶段交互关系：  
    - $ \tilde O(d\sqrt{mn})$（极小 n），  
    - $ \tilde O(dm^{1-\gamma}\sqrt{n})$（中等 n），  
    - $ \tilde O(dm\sqrt{n})$（大 n）。  
  - **方法**：两阶段协作算法——先共享层级贝叶斯先验再独立局部探索——实现上述 **optimal regret**。  
  - **实验**：仿真与真实推荐数据表明 **单独运行** 的 $O(dm\sqrt{n})$ 明显劣于协同方案，验证理论利得。

> **趋势提示**：在资源共享、异质任务环境中，“**协同‑个性化**” 正成为降低 regret 与提升样本效率的关键路径；同时“**超稳态**” 这类概念有望推广到其他两侧不确定的匹配/分配问题。

---

### 2. 长尾 Diffusion 与特征解耦（②、⁴⁹）

- **② CORAL: Disentangling Latent Representations in Long‑Tailed Diffusion**  
  - **现象**：在长尾数据上，Diffusion 模型的 U‑Net bottleneck latent 表征出现 **头部‑尾部子空间重叠**，导致尾类生成多样性与质量下降。  
  - **方法**：提出 **Contrastive Regularization for Aligning Latents (CORAL)**，在 latent 空间加入 **supervised contrastive loss**，强制同类聚、异类分离。  
  - **实验**：对 ImageNet‑LT、iNaturalist‑2018 等公开长尾数据集，尾类 FID 提升 12%‑18%，多样性（IS）提升 10% 以上，超过 **Class‑Balanced Diffusion、Reweight‑Diffusion** 等基线。

- **⁴⁹ SparseLoRA: Accelerating LLM Fine‑Tuning with Contextual Sparsity**  
  - **背景**：LoRA、QLoRA、DoRA 虽降低参数量，却未降低 FLOPs，甚至因低秩操作导致慢速。  
  - **技术**：利用 **SVD‑based稀疏性估计器** 在每一次前向/反向传播中仅保留 **关键子矩阵**（dynamic, per‑layer, per‑token, per‑step 级别），并对层、token、训练步骤的敏感度进行系统分析与补偿。  
  - **结果**：在 LLaMA‑7B、GPT‑Neo‑2.7B 上 **计算成本下降 2.2×**，实际训练速度提升 1.6×，且在 **CommonSenseQA、MathQA、CodeGen** 等任务上仍保持原有准确率。

> **趋势**：**对抗长尾分布的特征对齐** 与 **稀疏化在高维参数空间的动态调度** 成为提升生成模型质量与微调效率的两大技术方向，尤其在 **大模型资源受限** 的实际部署场景中意义突出。

---

### 3. 关键学习期与可持续训练（④）

- **④ One Period to Rule Them All: Identifying Critical Learning Periods in Deep Networks**  
  - **问题**：早期训练阶段（critical learning period）对诸如 **data augmentation、正则化** 的最终收益决定性强，但缺少精准定位方法。  
  - **提出**：基于 **generalization prediction**（如 NTK‑style 预测）自动检测 **最具增益的 epoch 区间**；随后 **提前停用** 高成本正则化手段。  
  - **实验**：在 ResNet‑50 / ViT / Swin‑Transformer 等主流网络上，训练时间最高 **下降 59.7%**，对应 **CO₂ 排放下降 59.5%**、**成本降低 60%**，且 **Top‑1/5 准确率几乎不变**。  
  - **意义**：为 **“绿色AI”** 提供了可量化的**训练阶段裁剪**方案，适用于 **基础模型预训练** 与 **资源受限实验室**。

> **趋势**：**训练阶段感知的资源调度** 与 **碳足迹可视化** 正成为机器学习实验室的运营新标配，预计会有更多工具围绕 **critical period detection** 进行生态化改造。

---

### 4. 稀疏自编码器理论与改进（⁵、⁶⁰）

- **⁵ On the Limits of Sparse Autoencoders: A Theoretical Framework and Reweighted Remedy**  
  - **理论**：给出 **闭式解** 的稀疏自编码器（SAE）模型，证明 **若真值特征不够稀疏，SAE 无法完整恢复单义特征**。  
  - **改进**：提出 **Weighted SAE (WSAE)**，对 **ground‑truth 单义特征的重构误差加权，配合 **权重选取原则**（基于特征稀疏度的上界），显著提升 **monosemanticity**。  
  - **实验**：在 LLM 隐层特征解释任务上，WSAE 的 **解释度 (interpretability score) 提升 23%**，并在 **synthetic superposed feature** 数据集上接近理论上限。

- **⁶⁰ Learning Causally Predictable Outcomes from Psychiatric Longitudinal Data**  
  - **创新**：将 **因果可预测性** 直接嵌入 **Outcome Definition** 的学习中；通过 **非负可解释权重** 对多症状进行聚合，使得 **后效应更持久** 且 **潜在混杂降低**。  
  - **实验**：在 **MDD** 与 **Schizophrenia** 长期随访数据上，DEBIAS 产出的复合 outcome 与临床专家评估的匹配度 **提升 12%**，并在因果效应估计上显著优于 **Double Machine Learning / R‑learner**。

> **趋势**：理论层面对 **稀疏性、可解释性、因果性** 的深入剖析正帮助构建 **更可解释且可靠的特征提取** 框架，尤其在 **大语言模型解释** 与 **临床纵向分析** 中显得尤为重要。

---

### 5. KV 缓存压缩与长序列推理（⁶、⁷）

- **⁶ LazyEviction: Lagged KV Eviction with Attention Pattern Observation for Efficient Long Reasoning**  
  - **观察**：在 chain‑of‑thought 推理中，**Token Importance Recurrence** 现象——大量前期 token 在后续解码中再次获得高注意力。  
  - **方案**：基于 **窗口观察** 的 **Lagged Eviction**，对 **周期性关键 token** 进行延
