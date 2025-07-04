# 2025-06-29 · cs.LG · Part 1/1

> 论文数：30 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑06‑29 cs.LG 研究动态报告  

**报告编写原则**  
- 完全依据摘要内容，未出现的细节不作推断。  
- 所有专有名词、模型、数据集、方法均保留英文原形。  
- 结构化呈现：热点方向 → 代表性工作 → 新颖方法细节 → 值得关注的趋势。  
- 兼顾科研专业性与科普可读性，力求让非专业读者也能把握核心贡献。  

---  

## 一、热点方向概览  

1. **大模型跨域对齐与可解释性**  
   - 通过心理测量问卷评估 LLM 对人类心理概念的内部表征（Paper 3）。  
   - 将 LLM 与化学约束相结合，提升分子设计的化学可行性（Paper 20）。  
   - 探索 LLM 自我改进的训练动力学（Paper 28），以及 LLM 与离散算法的耦合（Paper 24）。  
   - 为推理型 LLM 引入实时进度预测，使其过程透明（Paper 16）。  

2. **生成式模型的质量控制与加速**  
   - 在时空图数据上加入 ODE 先验的双扩散模型（Double‑Diffusion，Paper 2）。  
   - 针对无线感知任务提出 Synthetic‑Data 质量评估与利用框架 SynCheck（Paper 9）。  
   - 对单图像缺失像素的估计提供统一核方法并给出严格的不确定性保证（SGKI，Paper 13）。  
   - 通过噪声‑去噪扩散实现带未观测中介变量的因果发现（BiDD，Paper 23）。  

3. **模型压缩、加速与高效推理**  
   - 基于 Mutual‑Information 的 ViT 微调以提升知识蒸馏效果（ReMem，Paper 1）。  
   - 引入 Masked Gated Linear Unit（MGLU）和硬件友好实现 FlashMGLU，大幅降低内存访问并提升推理速度（Paper 14）。  
   - Sub‑MoE 通过子空间专家合并实现对 MoE‑LLM 的高压缩率（Paper 15）。  

4. **强化学习的鲁棒性、长程记忆与元因果学习**  
   - Mirror‑Descent‑Policy‑Optimisation 为鲁棒约束 MDP 提供样本效率的收敛保证（Paper 7）。  
   - Fractional Policy Gradients 引入分数阶导数，捕获长期时序依赖并降低梯度方差（Paper 27）。  
   - Meta‑Causal Graph 与 Causality‑Seeking Agent 通过好奇心驱动的干预学习可变因果结构（Paper 4）。  

5. **联邦学习、隐私保护与机器忘记**  
   - FedRef 在服务器端引入参考模型实现贝叶斯式微调，显著抑制灾难性遗忘并降低客户端计算（Paper 12）。  
   - Forget‑MI 通过专门的损失与扰动机制实现多模态医疗数据的机器忘记，同时保持模型性能（Paper 5）。  
   - Federated Timeline Synthesis（FTS）将 EHR 序列化为 Patient Health Timelines，在多机构间安全训练生成模型（Paper 22）。  

6. **时序预测与自适应模型**  
   - M2oE2 利用外部数据作为元知识，通过 Hypernetworks 与 Mixture‑of‑Experts 动态调节负荷预测模型（Paper 11）。  
   - PETSA 在测试时仅更新低秩适配器实现高效的时间序列自适应（Paper 26）。  
   - “语言的时间”（Paper 29）从语言模型视角解释时间序列基础模型的表示学习机制。  

7. **数据质量、数据价值评估与基准构建**  
   - DValCards 提出数据估值透明化框架，揭示常用估值指标在预处理、抽样等方面的偏差（Paper 21）。  
   - BenchMake 用非负矩阵分解自动生成可复现的科学数据基准（Paper 25）。  
   - SynCheck 对无线合成数据的 affinity 与 diversity 进行度量，提升合成数据在下游任务中的使用价值（Paper 9）。  

8. **应用层面的新工具与实验**  
   - maneuverRecognition 为车辆遥测提供完整的时间序列分类与 LSTM 基线实现（Paper 6）。  
   - HDTree 用层次化潜在空间与量化扩散建模细胞谱系，提升单细胞谱系推断的稳定性（Paper 19）。  
   - Online Meal Detection 通过 CGM 动态模态检测餐后血糖波动，实现更可靠的饮食监测（Paper 30）。  

---  

## 二、代表性工作细分（按主题）  

### 1️⃣ 大模型对齐、可解释与自我改进  

| 编号 | 关键贡献 | 方法亮点 | 任务/实验 | 备注 |
|------|----------|----------|-----------|------|
| **Paper 3** | 首次构建量化框架评估 LLM 对 43 份标准心理问卷的概念内部化程度。 | 用 **pairwise similarity** + **层次聚类** 评估模型对问卷条目重建的准确性；比较 GPT‑4、GPT‑3.5、BERT。 | 分类准确率 66.2%（GPT‑4）显著高于基线；关联语义相似度与人类问卷的 Pearson 相关系数。 | 为 LLM 可解释性提供心理学视角的度量。 |
| **Paper 20** | **VALID‑Mol** 框架将化学验证（synthetic feasibility, property constraints）嵌入 LLM 分子生成流程。 | 系统化 **prompt 优化 + 自动化化学校验 + 领域微调**，将有效分子比例从 3% 提升至 83%。 | 在多个药物靶标上预测 17‑倍结合亲和力提升，同时保持结构可合成性。 | 为 LLM 在高风险科学领域的可靠部署提供路径。 |
| **Paper 28** | 给出 **solver‑verifier gap** 的理论模型，以解释 LLM 自我改进训练曲线。 | 将自我改进视为 **solver** 与 **verifier** 能力差距的动态演化；对实验数据进行曲线拟合，预测性能上限。 | 在多模型、多数据集上验证模型，进一步分析外部数据在有限 regime 下的作用。 | 为自我监督训练提供数学解释，指明外部数据的边际价值。 |
| **Paper 24** | **Neurosymbolic** 融合：在 LLM 基础上接入 **Prolog** 逻辑推理模块。 | 将 **first‑order logic** 与 LLM 生成的自然语言分解相结合，实现多步骤任务的可验证子任务。 | DABStep 基准上提升 **precision、coverage、system documentation**。 | 示范了把离散算法嵌入 LLM 的可行路径。 |
| **Paper 16** | 探索 **实时进度预测**（0‑100%）在链式思考推理模型中的可行性。 | 通过 **线性探针** 检测隐藏状态是否编码进度信息；随后微调模型直接输出进度估计。 | 在数学推理数据集上 MAE 0.161，优于基于位置的基线。 | 为用户提供推理过程可视化、风险控制的技术手段。 |

### 2️⃣ 生成式模型的质量控制与加速  

| 编号 | 关键贡献 | 方法亮点 | 任务/实验 | 备注 |
|------|----------|----------|-----------|------|
| **Paper 2** | **Double‑Diffusion** 将 **无参数图 ODE** 作为结构先验嵌入 **diffusion** 生成过程。 | 前向过程引入 **Resfusion**（ODE 预测残差），逆向过程以 ODE 预测为条件；提出 **Factored Spectral Denoiser**（时序自注意 + 跨通道 + 图傅立叶卷积）。 | 四个传感网络数据集（北京、雅典空气质量；PEMS08/04 交通流）实现 **CRPS** 最佳、推理时间 **3.8×** 加速。 |
| **Paper 9** | 设计 **GAMA**，为正样本唯一的 **autoregressive generative** 模型提供 **归因** 方法。 | 基于 **Integrated Gradients** 计算生成过程的特征贡献；在合成数据上验证统计行为；在抗体‑抗原实验数据上展示生物学特征恢复。 | 解决了生成式序列模型缺乏解释性的难题。 |
| **Paper 13** | **SGKI** 在 **RKHS**（尤其是 **Paley‑Wiener**）假设下，实现像素缺失估计 **并提供全局置信区间**。 | 通过 **Schur complement** 高效计算非渐近置信带；支持向量值函数的推广。 | 在合成与基准图像数据上显示高质量插值与不确定性可视化。 |
| **Paper 23** | **BiDD** 通过 **噪声‑去噪扩散** 在 **双变量** 设定下实现因果方向判别，尤其是存在 **未观测中介** 时。 | 在噪声生成阶段对另一变量进行条件化，将 **预测噪声独立性** 作为检验统计量；证明 **渐近一致性**。 | 合成与真实数据实验表明在隐藏中介情形下仍优于传统 ANM 方法。 |

### 3️⃣ 模型压缩与高效推理  

| 编号 | 关键贡献 | 方法亮点 | 任务/实验 | 备注 |
|------|----------|----------|-----------|------|
| **Paper 1** | **ReMem**：使用 **mutual information‑aware** 目标在 **Vision Transformers** 上微调，以提升知识蒸馏效果。 | 通过 **MI‑aware 优化** 与 **MLP‑block 重加权**（针对信息损失最大的 top‑MLP）缓解大规模预训练模型向小模型迁移的效能下降。 | 在小/高度不平衡下游数据集上验证学生模型收益显著。 |
| **Paper 14** | **Masked Gated Linear Unit (MGLU)**：在单矩阵上实现 **gate/value** 共享，配合 **Mixture of Element‑wise Gating** 与 **FlashMGLU** 硬件 kernel。 | 相比原生 GLU，内存读取减半；在 RTX 5090 上 **19.7×** 推理加速，内存占用降低 **47%**。 | 在 LLM 任务中 **SwiMGLU** 达到或超越 **SwiGLU** 的下游表现。 |
| **Paper 15** | **Sub‑MoE**：通过 **子空间专家合并** 解决 MoE‑LLM 的冲突参数问题。 | (1) **Adaptive Expert Clustering**（K‑means 基于输出余弦相似度），(2) **Experts Union Decomposition**（统一 U‑矩阵）+ **Frequency‑based V‑merge**。 | 在 Mixtral、DeepSeek、Qwen‑1.5‑3 MoE 上实现 **96% / 86%** 原性能保留，专家数削减 **25% / 50%**。 |
| **Paper 7** | **Mirror Descent Policy Optimisation** 为 **Robust Constrained MDP** 提供 **（\~O(1/T^{1/3})）** 收敛率。 | 将 **policy** 视为 **maximiser**、**transition kernel** 视为 **adversarial minimiser**，在 **Lagrangian** 上同步镜像下降。 | 实验显示在约束/非约束任务以及鲁棒性测试中均优于基线。 |
| **Paper 27** | **Fractional Policy Gradients (FPG)** 用 **Caputo 分数阶导数** 捕获长期时序相关性。 | 递归计算 **fractional TD‑error**，时间/空间复杂度恒定；方差降低 **O(t^{-α})**。 | 在多个 RL 基准上提升 **35‑68%** 采样效率、方差下降 **24‑52%**。 |

### 4️⃣ 联邦学习与隐私保护  

| 编号 | 关键贡献 | 方法亮点 | 任务/实验 | 备注 |
|------|----------|----------|-----------|------|
| **Paper 12** | **FedRef**：在服务器端利用 **参考模型** 对全局更新进行 **MAP 正则化**，降低灾难性遗忘。 | 仅在服务器端执行 **Bayesian fine‑tuning**，保持客户端计算负荷低；对 **FEMNIST、CINIC‑10、FeTS2022** 均实现更快收敛、↑性能。 |
| **Paper 5** | **Forget‑MI**：针对 **多模态医疗** 数据的 **机器忘记** 方法。 | 设计 **loss + perturbation** 同时从 **单模态** 与 **联合表示** 两方面去除指定样本；评估使用 **MIA**、AUC、F1。 | 与传统方法相比，MIA 降低 **0.202**，忘记集 AUC/F1 均下降约 **0.22/0.31**，且测试集性能等同于重新训练模型。 |
| **Paper 22** | **Federated Timeline Synthesis (FTS)**：在多机构 **EHR** 上训练 **autoregressive transformer**，生成 **Patient Health Timelines (PHTs)**。 | 每机构仅共享模型权重；中心服务器合成大规模 **synthetic** 轨迹再训练 **Global Generator**，实现 **zero‑shot** 预测。 | 在 MIMIC‑IV 上五项预测任务表现与真实数据训练模型相当，且提供强隐私保证。 |
