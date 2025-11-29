# 2025-11-25 · cs.LG · Part 1/1

> 论文数：105 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑11‑25  cs.LG（机器学习）每日研究动态报告**  
（共 105 篇论文，约 7 k 字，信息密度高，兼顾科研深度与科普可读性）

---  

## Ⅰ. 本日热点方向概览  

| 序号 | 热点主题 | 代表性论文（篇号） | 研究动机与核心贡献（概括） |
|------|----------|-------------------|-----------------------------|
| 1 | **可解释性与模型归因** | ①、5、7、13、43、45、100 | 从 **数据归因**（①）到 **图相似度**（5）再到 **决策几何**（45、100），提出了只需前向计算、子结构解耦、空间一致性、以及隐空间动力学的解释方法。 |
| 2 | **大模型压缩、适配与高效微调** | 4、10、33、44、77、88、92 | **稀疏Mixture‑of‑Experts 剪枝**（4）、**Propagation‑Aware 剪枝**（10）、**信息流散度剪枝**（33）以及 **全维自适应优化器**（44、77）等，均在保持原始性能的前提下显著降低参数/计算量。 |
| 3 | **联邦学习与分布式优化** | 8、16、17、18、38、39、56、58、71、97 | **混合 Split‑&‑Federated**（8），“并行块坐标”联邦学习（16）、**不确定感知蒸馏**（17）以及 **通信‑计算并行**（38）等，围绕 **通信成本、异构设备、延迟容忍** 展开。 |
| 4 | **图神经网络与图结构学习** | 5、20、26、39、53、59、71、92 | 关注 **GED‑consistent 对齐**（5）、**扩散距离‑Guided MPNN**（20）、**多模态图聚类**（26）以及 **图压缩（Condensation）**（39）等，突破了传统消息传递的局部性与噪声累积问题。 |
| 5 | **时序与跨域基础模型** | 6、24、65、82、87、104 | **Cisco 时间序列模型**（6）展示了 **多分辨率解码器**；**Sundial 零‑Shot 叶面积指数预测**（24）证明了 **Foundation Model 零次迁移** 的潜力；**MSTN**（65）提供了轻量级的 **多尺度时间序列** 网络；**TFM 综述**（82）与 **Solar‑Wind SFNO**（87）预示时空基础模型将更广泛地渗透到科学与工业领域。 |
| 6 | **LLM 安全、偏差与对齐** | 13、15、30、31、47、62、70、79 | **差分平滑**（13）理论上解决了 RL‑FT 后的 **多样性崩塌**；**Prompt Fairness**（15）提出 **信息论度量** 来量化子群差异；**Emergent Misalignment**（30）验证了 **格式约束** 对对齐的破坏性；**SAPO**（47）与 **SORL**（79）则提供了 **软裁剪**、**离线策略** 的新范式。 |
| 7 | **强化学习在特定任务中的创新** | 12、14、28、32、81、101 | **MR‑Fingerprinting 反向强化学习**（12）生成非周期的 **Flip‑Angle** 序列；**FCW 低延迟注意力+风险阈值**（14）兼顾 **实时性** 与 **可靠性**；**SOMBRL**（28）以 **乐观探索** 取得 **子线性 regret**；**ClimateAgent**（32）实现 **多智能体协同** 完整气候数据工作流；**安全情景生成**（81）结合 **CVAE+LLM**；**安全电动公交充电的层级约束 DRL**（101）展示了 **安全 CMDP** 的实践。 |
| 8 | **科学计算与算子学习** | 19、63、69、104 | **CHONKNORIS**（19）把 **Newton‑Kantorovich** 迭代嵌入神经算子，实现 **机器精度**；**UFNO‑FiLM**（63）通过 **特征调制** 解决标量输入的冗余；**Latent Diffusion 隐空间记忆**（69）解析了 **维度不均匀记忆**；**CarBench**（104）为 **3D 航空动力学** 提供了首个大规模基准。 |

> **总体趋势**  
> 1. **“推理‑可解释‑安全”三位一体**：可解释性不再是单独的研究线，而与 **模型对齐、公平、鲁棒** 紧密耦合；  
> 2. **大模型压缩+高效微调** 成为工业落地的必备技术，出现了 **前向‑只‑归因**、**传播感知掩码**、**信息流散度** 等新型剪枝准则；  
> 3. **分布式学习从“通信‑效率”向“异构‑容错”演进**，尤其在 **异步 Federated Learning** 与 **卫星/边缘** 场景。  
> 4. **基础模型跨域迁移**（时序、空间、物理）已从 **预训练‑微调** 逐步走向 **“零‑Shot + 元学习”**；  
> 5. **LLM 对齐安全** 从 **经验 heuristics** 向 **理论驱动（差分平滑、Prompt Fairness、误差校正）** 转变。  

下面分主题详细阐述每篇论文的核心贡献、方法与实验亮点。

---  

## Ⅱ. 代表性工作详细解读  

### 1️⃣ 可解释性与模型归因  

| 编号 | 题目 | 方法要点 | 任务场景 & 数据 | 实验/结果亮点 |
|------|------|----------|-------------------|----------------|
| **①** | *Scalable Data Attribution via Forward‑Only Test‑Time Inference* | 将 **影响函数** 的一阶反事实目标通过 **短视梯度传播** 在训练阶段模拟，推断阶段仅用 **前向** 计算得到归因分数。 | 大规模预训练模型（如 LLM）对外部数据贡献进行审计、补偿。 | 在 MLP 基准上 **匹配或超越 TRAK**，且 **推理成本降低数量级**。 |
| **5** | *GED‑Consistent Disentanglement of Aligned and Unaligned Substructures for Graph Similarity Learning* | 采用 **图层级匹配** 与 **子结构编辑费用**，直接在 **图级** 而非节点级计算相似度；实现 **对齐/未对齐子结构的解耦**。 | 近似 **Graph Edit Distance**（GED）场景，四大公开数据集。 | 取得 **SOTA**，并通过可解释子结构验证 **语义一致性**。 |
| **7** | *SX‑GeoTree: Self‑explaining Geospatial Regression Tree* | 三目标递归划分：<br>① MSE impurity<br>② **Moran’s I**（空间残差控制）<br>③ **模块度**（SHAP+GWR 解释相似性）<br>把 **局部 Lipschitz** 重构为 **社区保留**。 | 区域 GDP、房价等 **空间回归**（福建省 83 条、Seattle 21 k 条）。 | 预测误差仅比普通树差 **0.01 R²**，空间残差显著平滑，解释一致性 **提升 2×**。 |
| **13** | *Differential Smoothing Mitigates Sharpening and Improves LLM Reasoning* | 理论证明 **RL‑FT** 产生的 **选择‑强化偏差** 导致 **多样性坍塌**；提出 **差分平滑**：只在 **正确轨迹** 上加入噪声，兼顾 **正确性+多样性**。 | 1B‑7B 参数 LLM 在 **数学推理、计数** 等任务。 | 在 **AIME24** 上 **Pass@1 / Pass@k** 提升 **最高 6.7%**，同时提升 **多样性度量**。 |
| **43** | *Beyond Components: Singular Vector‑Based Interpretability of Transformer Circuits* | 将 **Attention/MLP** 投影到 **正交奇异方向**，发现单个 Head / MLP 内部存在 **多子功能**（如 Name‑Mover 头），并用 **低秩激活** 解释。 | 标准语言任务（IOI、Gender‑Pronoun、Greater‑Than）。 | 证明 **“组件=子空间”**，为更细粒度的 **电路解释** 提供新工具。 |
| **45** | *Geometry of Decision Making in Language Models* | 通过 **Intrinsic Dimension (ID)** 估计 LLM 多层隐藏空间几何，展示 **低‑维 → 扩张 → 再压缩** 的决策流形。 | 28 种开放权重 Transformer，对 **多选题** (MCQA) 进行层级 ID 测量。 | 发现 **决策层** 收敛到 **极低维**，提供 **几何视角** 解释 LLM 泛化。 |
| **100** | *Dynamical Properties of Tokens in Self‑Attention and Effects of Positional Encoding* | 将 **自注意力** 连续极限写成 **微分系统**，分析 **收敛/发散** 条件；对 **绝对/旋转位置编码** 给出 **收敛抑制** 方案。 | 预训练 Transformer（语言、视觉） | 实验证明 **收敛态** 会导致 **性能退化**；提出的 **改进** 改善 **GLUE / ImageNet** 表现。 |

> **技术共性**：均在 **“从局部到全局的解释”** 上做了结构化设计——要么通过 **梯度/影响函数**（①），要么通过 **子结构分解**（5、7），要么通过 **低秩/奇异子空间**（43、45），或 **动力系统分析**（100）。  
> **区别亮点**：① 侧重 **归因效率**（前向）；5、7 将 **空间依赖** 融入解释；13、15 则从 **生成多样性** 视角切入；45、100 用 **几何/动力学** 把解释升到 **隐空间结构** 层面。

---

### 2️⃣ 大模型压缩、适配与高效微调  

| 编号 | 题目 | 关键创新 | 适用模型/任务 | 实验关键点 |
|------|------|----------|----------------|-------------|
| **4** | *Mosaic Pruning: A Hierarchical Framework for Generalizable Pruning of Mixture‑of‑Experts Models* | **Cluster‑then‑Select**：先依据 **跨域相似度** 对专家进行功能聚类，再用 **Activation Variability Score** 选代表；生成 **马赛克** 结构的专家子集。 | SMoE LLM（数十亿参数） | 在通用任务上 **+7.24%**，数学/代码任务 **+8.92%**，显著提升 **跨域鲁棒性**。 |
| **10** | *EfficientXpert: Efficient Domain Adaptation for Large Language Models via Propagation‑Aware Pruning* | **ForeSight Mask**（无需反向传播的权重筛选）+ **Partial Brain Surgeon**（闭式低秩适配器更新）。 | 法律、医疗、金融等 **领域微调** | 40% 稀疏度下保持 **98%** dense 性能，只需 **LoRA** 级别的微调成本。 |
| **33** | *IDAP++: Advancing Divergence‑Based Pruning via Filter‑Level and Layer‑Level Optimization* | 基于 **Tensor Flow Divergence** 量化 **信息流**，两阶段 **过滤‑层级** 冗余裁剪。 | CNN、Transformer、Hybrid | 在多种网络上实现 **全局参数削减**，且 **精度超越 SOTA**。 |
| **44** | *HVAdam: A Full‑Dimension Adaptive Optimizer*（实际标题为 *Anon*） | 引入 **可调适应度** 参数，可在 **SGD‑like ↔ Adam‑like** 之间无缝切换；配合 **Incremental Delay Update (IDU)** 替代 AMSGrad。 | 图像分类、扩散、语言模型 | 在 ImageNet、Stable Diffusion、GPT‑类训练上均 **显著提升收敛速度/泛化**。 |
| **77** | *ROOT: Robust Orthogonalized Optimizer for Neural Network Training* | **维度稳健的正交化**（自适应 Newton 迭代） + **近端鲁棒化**，解决 **高维噪声** 与 **异常梯度**。 | 大规模 LLM、CNN、Transformer | 在噪声和非凸任务中 **收敛更快**，对比 **Muon、Adam** 更**稳健**。 |
| **88** | *Primal: A Unified Deterministic Framework for Quasi‑Orthogonal Hashing and Manifold Learning* | 利用 **素数平方根的 4‑wise 独立性** 构造 ** deterministic, quasi‑orthogonal** 投影；统一 **哈希** 与 **流形学习**。 | 各类高维特征（图像、文本） | 在 **Bloom filter、LSH、Random Fourier** 等基准上表现 **更低互相关**、**更高保真**。 |
| **92** | *Probabilistic Hash Embeddings for Online Learning of Categorical Features* | 将 **HashEmbedding** 视为 **随机变量**，采用 **贝叶斯在线更新**，实现 **顺序不敏感、无忘记** 的稀疏表示。 | 在线推荐、CTR 预估 | 在动词表随时间增长的在线任务上 **显著降低记忆占用**（2‑4×）且 **提升 AUC**。 |

**共性**：  
- **剪枝准
