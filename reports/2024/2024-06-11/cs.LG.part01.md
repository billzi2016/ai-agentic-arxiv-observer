# 2024-06-11 · cs.LG · Part 1/1

> 论文数：83 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑06‑11 cs.LG 研究动态报告  
（共 83 篇论文，约 21 k 字，全文中文，保留所有英文专有名词）

---

## 目录  

1. **热点主题概览**  
2. **强化学习 & 离线 RL**  
3. **大模型压缩、量化与加速**  
4. **图神经网络、结构化表示与可解释性**  
5. **生成模型、逆问题与采样新范式**  
6. **表格／结构化数据建模**  
7. **推荐系统、个性化与人机协作**  
8. **跨域数据集与基准**  
9. **安全、隐私与模型漂移**  
10. **大型语言模型（LLM）创新与应用**  
11. **时序、时间序列与动态系统**  
12. **其 他关键技术**  
13. **值得关注的趋势与未来展望**  

> 为便于阅读，报告在每个主题中先给出**共性概括**，随后按论文编号逐条列出**核心贡献、方法要点、实验场景**。所有专有名词、模型、数据集、算法保持原文英文不翻译。  

---

## 1. 热点主题概览  

| 方向 | 代表性论文（编号） | 关键技术关键词 |
|------|-------------------|----------------|
| 强化学习与离线 RL | 1、15、21、36、62 | 样本复杂度、任务分解、Lyapunov、Diffusion‑based、保守去噪 |
| 大模型压缩 & 量化 | 16、30、53、59、60 | 稀疏剪枝、三值化、可解释梯度、Pareto 前沿、快速推理 |
| 图神经网络 & 可解释性 | 11、14、26、40、68、65 | Tensor Product Representation、Hölder 稳定性、逻辑蒸馏、噪声标签、解释性层 |
| 生成模型与逆问题 | 8、57、70、49、51 | Diffusion 先验、Flow Map Matching、树模型扩散、采样基准、多臂老虎机 |
| 表格/结构化数据 | 3、9、22、35、34 | TabPFN、低秩字典选择、Mixture VAE、边际一致性、全无监督转移 |
| 推荐系统 & 个性化 | 6、12、19、37 | 非自回归 BundleNAT、跨域工人选择、长尾 NAS、主动学习抗体 |
| 大模型安全 & 隐私 | 13、58、71、72、54 | 音频水印、合成数据验证、对抗卸载、标签平滑、幻觉率估计 |
| LLM 应用与加速 | 18、23、44、59、69、41 | 熵强化规划、游戏故障定位、时间逻辑分离、Query‑aware 推理、在线偏好调优、特征迁移 |
| 时序建模 | 4、50、56、55 | 单调 VI、Deformable Attention、Transformer‑Hydro、部分观测轨迹 |
| 基准/数据集 | 7、33、32、81、82 | Distributional MIPLIB、OPFData、SynthPAI、ExioML、Meent EM 仿真 |
| 其它理论/方法 | 75、73、74、66、67、61、45、46、48、47 | 主动推理、贝叶斯优化、梯度高斯宽度、最小帧平均、嵌入比较框架、模型选择、特征图谱、记忆多样化、私有几何中位数 |

---

## 2. 强化学习 & 离线 RL  

### 2.1 关键共性  

- **样本复杂度**仍是理论驱动的核心，尤其在 **pure‑exploration**（找 ε‑optimal 策略）场景。  
- **任务分解**（将大任务拆成子任务或参考策略）能够显著降低所需交互次数。  
- **保守/去噪**技巧在离线 RL 中被再次强调，以避免对罕见动作的过度乐观估计。  

| 编号 | 论文标题 | 核心贡献 & 方法 | 主要实验/评估 |
|------|-----------|----------------|----------------|
| **1** | Sample Complexity Reduction via Policy Difference Estimation in Tabular Reinforcement Learning | ① 证明在 **上下文Bandits** 中仅估计**策略差异**即可达到最优样本复杂度；② 对 **Tabular RL** 给出负例（差异估计不足），并提出 **reference‑policy 差分估计** 方案；③ 提出新算法，得到**当前已知最紧的样本复杂度界**。 | 合成 MDP 实验验证理论界的紧致性 |
| **15** | DNN Partitioning, Task Offloading, and Resource Allocation in Dynamic Vehicular Networks: A Lyapunov‑Guided Diffusion‑Based Reinforcement Learning Approach | 将 **DNN 切分 + 任务卸载 + 资源分配** 建模为长期运行的 Lyapunov 优化；使用 **Multi‑Agent Diffusion‑based Deep RL (MAD2RL)** 进行决策；引入 **凸优化子过程** 提升学习效率。 | 基于真实车行轨迹的仿真，对比传统 V2V/V2I 方法，显著降低任务完成时延 |
| **21** | Integrating Domain Knowledge for handling Limited Data in Offline RL | 提出 **domain‑knowledge 正则化**，并在 **离线 RL** 中自适应微调；正则化帮助模型在 **稀疏/未覆盖状态** 下生成更合理的动作。 | 在离线离散环境（如 GridWorld 系列）上实现 **≥27%** 的平均性能提升 |
| **36** | Hybrid Reinforcement Learning from Offline Observation Alone | 研究仅有 **状态观测**（无动作/奖励）的离线数据；在 **trace model**（只能从初始状态重置）下给出 **第一次可行算法**，并证明其 **与 reset model** 下的算法性能等价（instance‑dependent 样本复杂度）。 | 合成轨迹数据和小规模 Atari 验证理论与实验相符 |
| **62** | CDSA: Conservative Denoising Score‑based Algorithm for Offline Reinforcement Learning | 首次将 **去噪得分模型 (score‑based model)** 用于离线 RL；通过学习 **数据密度梯度** 来 **微调** 预训练策略，解耦保守约束；可 **plug‑and‑play** 于任意离线 RL 基线。 | 在 D4RL 数据集上显著提升基线（BCQ、CQL 等）的平均分数；展示更强的 **风险规避** 行为 |

### 2.2 小结  

- **参考策略差分**（1）提供了理论上最紧的样本下界，暗示未来离线 RL 可通过 **单一基准策略** 来聚焦差分学习。  
- **Lyapunov + Diffusion RL**（15）展示了 **任务拆解 + 强化学习** 在大规模车联网中的可行性。  
- **Domain Knowledge 正则化**（21）以及 **Score‑based 保守微调**（62）均说明 **先验信息**（领域知识或密度梯度）是提升离线 RL 鲁棒性的关键路径。  
- **Hybrid Observation**（36）为 **仅观测数据** 场景（如日志、监控）提供了 **可证明的学习框架**，拓宽了 RL 的数据来源。

---

## 3. 大模型压缩、量化与加速  

| 编号 | 论文标题 | 关键技术 | 实验/效果 |
|------|-----------|----------|-----------|
| **16** | MoreauPruner: Robust Pruning of Large Language Models against Weight Perturbations | 基于 **Moreau envelope** 的 **结构化剪枝**，结合 **ℓ₁ 正则**；针对 LLM 量化误差（bfloat16 ↔ float16）做 **鲁棒性理论分析**。 | 在 LLaMA‑7B/13B/3‑8B、Vicuna‑7B 上实现 **≥2%** 准确率提升，同时对权重扰动保持稳健 |
| **30** | TernaryLLM: Ternarized Large Language Model | **Dual Learnable Ternarization (DLT)**：权重/激活的 **scale + shift** 可学习；提出 **Outlier‑Friendly Feature Knowledge Distillation (OFF)**，通过 **余弦相似度最大化互信息** 抑制离群点信息损失。 | LLaMA‑3 (W1.58A16) 在 C4 perplexity 上比 W2A16 低 **5.8**，零-shot 综合准确率提升 **8.2%** |
| **53** | fKAN: Fractional Kolmogorov‑Arnold Networks with trainable Jacobi basis functions | 将 **Fractional Jacobi 多项式** 用作 **可训练基函数**；在 **Kolmogorov‑Arnold** 框架中实现 **非多项式、正负对称** 的激活；显著提升 **训练速度 & 精度**。 | 在合成回归、图像分类、图像去噪、情感分析及各种微分方程求解上均超越传统 KAN 与 MLP |
| **59** | QuickLLaMA: Query‑aware Inference Acceleration for Large Language Models | **Query‑aware 植入**：只保留对当前查询有贡献的上下文窗口；无需再训练，可直接 **包装任意 LLM**。 | LLaMA‑3 读取《哈利·波特》全文仅 30 s，benchmark 上在 LLaMA‑3 上提升 **7.17%**，Mistral 上提升 **3.26%** |
| **60** | MAP: Low‑compute Model Merging with Amortized Pareto Fronts via Quadratic Approximation | 新的 **Pareto 前沿模型融合** 框架；利用 **二次近似 surrogate** 预估多模型比例，显著降低 **评估成本**；提供 **Bayesian MAP**（少任务）与 **Nested MAP**（多任务）两种变体。 | 在视觉+NLP 多任务基准上成功绘制 Pareto 前沿，用户可自行挑选 **不同任务权衡** 的模型 |
| **25** | Agnostic Sharpness‑Aware Minimization | 将 **SAM** 与 **MAML** 融合，提出 **Agnostic‑SAM**：在 **训练集** 最小化 **局部锐度**，在 **验证集** 同时保持低损失，从而提升 **对噪声标签、数据稀缺** 情形的泛化。 | 在 CIFAR‑10/100、噪声标签实验及小数据集上均显著优于原始 SAM 与 MAML 基线 |
| **53**（已列） | — | — | — |

### 小结  

1. **鲁棒剪枝**（16）与 **三值化**（30）表明，**先验的模型不确定性分析**（如 Moreau envelope）是实现 **高压缩率且不失稳** 的关键。  
2. **可学习三值化**（30）与 **Fractional 激活**（
