# 2024-04-02 · cs.LG · Part 1/1

> 论文数：57 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑04‑02 cs.LG（机器学习）每日研究动态报告  

**总览**  
本日共收录 57 篇论文，涵盖 **基础模型评价与适配、图神经网络与图学习、跨模态对齐与表示、强化学习与控制、安全与可靠性、优化与资源高效化、隐私与协同学习、基准与数据集构建** 等八大热点方向。下面按照主题对研究进展进行系统梳理，先给出每一方向的共性概括，再对各篇论文的核心贡献、方法细节、实验场景和创新亮点逐一展开说明，最后点出值得关注的趋势与未来可能的研究脉络。

---

## 1️⃣ 基础模型评价、对齐与高效适配  

| 论文 | 主要贡献 | 方法要点 | 任务/实验 | 创新亮点 |
|------|----------|----------|-----------|----------|
| **[1] Predicting the Performance of Foundation Models via Agreement‑on‑the‑Line** | 提出在 **轻微微调** 的大模型上构造 **多样化集合** 以恢复 *agreement‑on‑the‑line*（AOTL）现象，从而在 **无标签 OOD** 场景下高精度预测模型性能。 | 1️⃣ 随机化线性头初始化是唯一在微调后保持 AOTL 的因素；2️⃣ 通过在同一任务上微调 **不同预训练数据** 的基础模型实现跨模型 AOTL。 | 在视觉（ImageNet‑C、DomainNet）与语言（GLUE、SuperGLUE）基准上验证预测误差在 0.02 以内。 | 揭示 **微调后集合多样性来源**（头初始化）对 AOTL 的决定性作用，为大模型部署前的安全评估提供可操作方案。 |
| **[10] Test‑Time Model Adaptation with Only Forward Passes** (FOA) | 首次在 **纯前向**（无反向传播）条件下实现 **测试时自适应**，适用于 **量化 8‑bit ViT** 等资源受限硬件。 | - 引入 **Covariance Matrix Adaptation Evolution Strategy (CMA‑ES)** 只学习 **prompt 向量**；<br>- 设计 **统计差异 + 预测熵** 双目标适配函数；<br>- **激活平移** 使测试特征对齐训练分布。 | 在 ImageNet‑C 上对比 TENT (梯度方式) 与原始模型，FOA 在 8‑bit ViT 上 **提升 24 倍记忆节省**，且精度略优。 | 彻底摆脱 **反向传播** 需求，打开大模型在 **FPGA / ASIC** 上的在线适配新局面。 |
| **[16] Asymptotics of Language Model Alignment** | 对 **KL‑约束 RL 对齐** 与 **Best‑of‑N** 两大对齐范式进行 **闭式解析**，并在 **信息论层面** 给出渐近等价性。 | - 假设 **记忆无模型** 与 **线性奖励**，得到 **最优 KL‑RL 解的闭式**；<br>- 通过 **大偏差原理** 与 **Renyi 交叉熵** 描述奖励增长率；<br>- 证明 **Best‑of‑N** 与 **KL‑RL** 在期望奖励上渐近相同。 | 理论分析，配合小规模实验验证两种方法在奖励-KL 权衡上几乎不可区分。 | 为 **对齐理论** 提供首个 **信息论极限** 视角，暗示未来改进可聚焦 **奖励模型质量** 而非搜索策略本身。 |
| **[23] Accelerating Transformer Pre‑training with 2:4 Sparsity** | 在 **NVIDIA Ampere** GPU 的 **2:4 稀疏乘法** 上系统化 **FFN 稀疏化** 训练，保持收敛同时实现 **显著加速**。 | - 定义 **flip‑rate** 监测稀疏训练稳定性；<br>- 三项改进：① **掩码衰减** 直通估计；② **warm‑up 衰减因子** 选取；③ **后期密集微调**；<br>- **卷积生成 2:4 掩码** 与 **降低 L2 cache miss** 的激活加速。 | 在 BERT、GPT‑2、T5 等多任务预训练上，保持 **BLEU / GLUE** 等指标不降，实际加速 1.3‑1.7×。 | 为 **稀疏硬件** 与 **大模型预训练** 搭建 **实用工具链**，推动硬件‑算法协同设计。 |
| **[49] Mixture‑of‑Depths: Dynamically allocating compute in transformer‑based language models** | 提出 **静态计算图** 下的 **动态 token‑级 FLOPs 分配**：每层仅对 **Top‑k** token 进行 self‑attention 与 MLP，整体 FLOPs 受预算控制。 | - 预先设定 **k**；<br>- **Top‑k 路由** 决定参与计算的 token，路由参数随训练学习；<br>- 训练/推理均保持 **固定张量形状**，易于硬件实现。 | 在 Wiki‑103、C4 等大规模语言建模任务上，对比基准模型在 **相同 FLOPs** 下性能持平；推理时 **FLOPs 减少 30‑50%**，速度提升约 **50%**。 | 为 **条件计算** 在大模型推理阶段提供 **可预测、硬件友好** 的实现路径，兼顾 **计算效率** 与 **模型精度**。 |
| **[56] Enhancing Inference Efficiency of Large Language Models: Investigating Optimization Strategies and Architectural Innovations** | 实验发现 **跳过后置注意力子层**（即删除部分 Transformer 层的注意力）在 **Llama‑2‑7B** 上可实现 **21% 生成速率提升**，且 **无显著性能下降**。 | - 在训练后直接 **剪枝注意力子层**；<br>- 对比 **层级重要性** 与 **计算占比**，发现下层注意力贡献更大。 | 在 **Llama‑2‑7B** 单 token 生成基准上，对多个公开任务（MMLU、TruthfulQA）进行评估。 | 给出 **大模型推理层级冗余** 的实证证据，为 **后期结构剪枝** 提供新的简易手段。 |

### 趋势分析  
1. **集合多样性与前向适配**：从 **[1]** 到 **[10]**，研究者正尝试通过 **随机化**（头初始化、数据子集）或 **前向‑only 学习**（CMA‑ES）在 **资源受限** 环境中恢复或提升模型性能。  
2. **理论深化**：**[16]** 为对齐方法提供信息论极限，暗示未来的改进将围绕 **奖励模型的校准** 而非搜索策略本身。  
3. **硬件‑感知稀疏化 & 动态计算**：**[23]**、**[49]**、**[56]** 表明 **稀疏算子、可变 FLOPs、层级剪枝** 已从“探索技术”迈向 **可部署、可预测** 的工业化方案。  
4. **面向安全的 OOD 预测**：**[1]** 将 **agreement‑on‑line** 与 **少量微调** 结合，为 **大模型上线前的风险评估** 指明了可操作路径。

---

## 2️⃣ 图学习、图神经网络与图数据基准  

| 论文 | 贡献 | 方法 | 实验/数据 | 亮点 |
|------|------|------|-----------|------|
| **[2] GLEMOS: Benchmark for Instantaneous Graph Learning Model Selection** | 首个 **即时 GL 模型选型** 基准，收录 **366 种模型** 在 **457 张图** 上的 **Link Prediction / Node Classification** 表现。 | - 多种 **模型选择技术**（基于元学习、超参数预测等）在 **不同评估设置**（单图、跨图、无标注）下对比；<br>- 可扩展的 **代码/数据** 开源。 | 统一评测显示 **现有模型选择** 在跨图情形仍表现不佳，指向更强的 **跨域迁移** 需求。 | 为 **图学习自动化** 提供统一评估平台，推动 **模型选型算法** 的快速迭代。 |
| **[12] HeMeNet: Heterogeneous Multichannel Equivariant Network for Protein Multitask Learning** | 建立 **Protein‑MT** 多任务基准（6 任务、4 数据源），提出 **E(3) 等变** GNN **HeMeNet** 能处理 **异构原子通道**。 | - **多通道** 设计捕获不同原子类型之间的关系；<br>- **任务感知 readout** 让同一网络输出 **affinity、属性等** 多任务。 | 在 6 项任务上整体 **超越 SOTA**（如 AlphaFold‑lite、Geometric GNN） 5‑10% ，验证 **多任务学习** 的有效性。 | 首次将 **等变 GNN** 与 **跨任务协同** 结合，展示生物信息学中 **数据稀疏** 场景的潜力。 |
| **[18] Unifying Qualitative and Quantitative Safety Verification of DNN‑Controlled Systems** | 将 **定性安全（可达性）** 与 **定量安全（概率界）** 统一为 **神经屏障证书（NBC）** 合成问题。 | - 引入 **k‑inductive NBC** 与 **仿真引导训练**；<br>- 实现 **UniQQ** 工具，自动化证书搜索。 | 在 **CartPole、MountainCar、Acrobot、InvertedPendulum** 四个 DNN‑控制系统中获得 **几乎必然安全** 与 **严格概率上界**。 | 为 **安全关键 RL/控制系统** 提供 **一次性、可扩展** 的验证框架，兼顾 **确定性** 与 **随机性** 场景。 |
| **[33] DSGNN: A Dual‑View Supergrid‑Aware Graph Neural Network for Regional Air Quality Estimation** | 提出 **双视图超网格**（AOD 与气象）结构，使 GNN 能捕获 **远距离** 空间依赖。 | - **参数化超网格生成**；<br>- **隐式相关编码** 与 **双视图消息传递** 融合；<br>- 与 2D CNN 对比。 | 在 **北京、洛杉矶** 两套真实空气质量数据上 **MAE 提升 19.6%**，
