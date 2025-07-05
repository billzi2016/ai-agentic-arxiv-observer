# 2025-07-01 · cs.LG · Part 1/1

> 论文数：73 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑07‑01 cs.LG 研究动态报告（第 1/1 部分，共 73 篇）**  

> 本报告严格依据各篇摘要撰写，所有专有名词、模型/数据集名称均保留原文（不译），力求在科普化的同时不遗漏任何技术细节。  
> 为方便阅读，全文按研究热点划分章节，每章节先概述共性，再逐篇列出核心贡献、方法要点、实验场景以及与同方向其他工作的差异亮点。  

---

## 1️⃣ 强化学习（RL）及其安全、可解释、效率新进展  

### 1.1 适应性探索与子线性后悔界  
| 论文 | 核心贡献 | 方法特点 | 任务/实验 |
|------|----------|----------|-----------|
| **[1] Data‑Driven Exploration for a Class of Continuous‑Time Indefinite Linear–Quadratic Reinforcement Learning Problems** | 在连续时间随机 LQ 控制问题（状态为标量、方差随状态/控制而变）上提出 **自适应、数据驱动的探索机制**。 | • 通过 critic 调整 **entropy 正则化**；<br>• 通过 actor 调整 **策略方差**；<br>• 只需极少调参，实时利用学习进度。 | 与已有的 **固定探索调度**（huang2024sublinear）对比，数值实验显示收敛更快、累计 regret 更低；理论上仍可获得 **子线性 regret** 与最优模型‑自由上界匹配。 |

### 1.2 大动作空间的高效采样  
| 论文 | 核心贡献 | 方法特点 | 任务/实验 |
|------|----------|----------|-----------|
| **[14] Exploring Large Action Sets with Hyperspherical Embeddings using von Mises‑Fisher Sampling** | 将大规模离散动作映射到 **超球面嵌入**，提出 **vMF‑exp** 采样策略，以 **近似 Boltzmann 探索** 的概率分布。 | • 先从 von Mises‑Fisher 分布抽取状态嵌入，随后探索其最近邻集合；<br>• 只需 **O(log |A|)** 的计算，避免对每个动作做 softmax。 | 在模拟数据、真实公共数据以及全球音乐流媒体的推荐系统上验证，保持与 Boltzmann 探索相同的探索概率，显著提升可扩展性。 |

### 1.3 安全 RL 与后门攻击  
| 论文 | 核心贡献 | 方法特点 | 任务/实验 |
|------|----------|----------|-----------|
| **[13] PNAct: Crafting Backdoor Attacks in Safe Reinforcement Learning** | 首次在 **Safe RL** 场景（同时考虑 reward 与 cost）中定义 **后门攻击** 框架。 | • 引入 **Positive / Negative Action 样本**（PNAct）来植入后门；<br>• 通过理论分析阐明攻击属性，并给出对应攻击算法。 | 在多个安全 RL 环境中实验，验证后门能够让智能体在触发时执行危险动作，凸显 Safe RL 的潜在风险。 |
| **[17] Residual Reward Models for Preference‑based Reinforcement Learning** | 针对 **PbRL**（通过人类偏好学习奖励）提出 **Residual Reward Model (RRM)**，将已知的 “先验奖励’’ 与通过偏好学习得到的 “残差奖励’’ 线性相加。 | • 支持 **状态‑基** 与 **图像‑基** 两种 RRM 形式；<br>• 在 Meta‑World 任务和真实机械臂（Franka Panda）实验中显著加速收敛。 | 对比仅使用偏好学习或仅使用先验奖励，RRM 在多种先验奖励（代理、IRL、负向代理）下均提升成功率。 |

### 1.4 奖励‑导向的扩散模型微调（跨模态、生物分子）  
| 论文 | 核心贡献 | 方法特点 | 任务/实验 |
|------|----------|----------|-----------|
| **[7] Iterative Distillation for Reward‑Guided Fine‑Tuning of Diffusion Models in Biomolecular Design** | 将 **扩散模型** 的微调视作 **策略蒸馏**：收集离线 roll‑in 数据 → 用奖励‑驱动的软最优策略生成 roll‑out → 最小化 **KL 散度**。 | • 完全 **离策略**（off‑policy），提升样本效率；<br>• 兼容任意不可微分奖励（物理模拟、化学知识）。 | 在 **蛋白质、 小分子、 调控 DNA** 设计任务上均实现比传统 RL 方法更稳健、更高的奖励得分。 |
| **[23] Diffusion Classifier Guidance for Non‑robust Classifiers** | 将 **分类器引导** 的技术从 **鲁棒分类器**（需在噪声下训练）推广至 **普通非鲁棒分类器**。 | • 使用一步去噪图像预测 + **指数移动平均** 稳定梯度；<br>• 在 CelebA‑HQ 等高维数据集上证明能保持生成多样性与视觉质量。 | 对比传统噪声‑鲁棒分类器，引导在非鲁棒模型上同样可用，降低对专门训练分类器的依赖。 |

### 1.5 其他 RL 方向  
| 论文 | 亮点 |
|------|------|
| **[9] Best Agent Identification for General Game Playing** | 将多游戏的 **最佳算法识别** 建模为 **多臂强盗** 的 **最佳臂识别**，提出 **乐观选择** 机制，在 GVGAI 与 Ludii 两大平台上实现显著降低 **simple regret** 与 **错误概率**。 |
| **[31] Leveraging Genetic Algorithms for Efficient Demonstration Generation in Real‑World Reinforcement Learning Environments** | 使用 **遗传算法** 产生高质量示例，分别注入 DQN replay‑buffer 与 PPO warm‑start，显著提升工业排序任务的学习效率。 |
| **[29] Evaluating LLMs and Prompting Strategies for Automated Hardware Diagnosis from Textual User‑Reports** | 通过 **Zero‑Shot、Few‑Shot、CoT、CoT+FS** 四类提示，对 27 种开源 LLM 与 2 种商业 LLM 进行硬件故障诊断评估，发现 **mistral‑small‑24b‑instruct** 等中等规模模型在 **VRAM** 与 **性能** 之间取得最佳平衡。 |
| **[30] A Probabilistic Approach to Wildfire Spread Prediction Using a Denoising Diffusion Surrogate Model** | 首个利用 **去噪扩散模型** 生成 **火灾蔓延的概率分布**，提供多样化的预测场景，适用于风控决策。 |
| **[54] On Design Principles for Private Adaptive Optimizers** | 对 **DP‑Adam/DP‑AdaGrad** 等私有自适应优化器进行系统化理论与实验比较，提出 **Scale‑then‑Privatize**（先缩放后加噪）在实际语言模型训练中超越所有已有变体。 |

> **趋势解读**：2025 年 RL 研究正从“更快探索” → “安全防护” → “跨模态/生物分子奖励微调”三级路径演进；自适应探索、离策略蒸馏、以及对安全威胁的系统化攻击/防御成为热点。  

---

## 2️⃣ 大模型压缩、并行与高效训练  

### 2.1 Mixture‑of‑Experts (MoE) 与结构化剪枝  
| 论文 | 核心贡献 | 方法亮点 |
|------|----------|----------|
| **[2] MoNE: Replacing Redundant Experts with Lightweight Novices for Structured Pruning of MoE** | 提出 **MoNE**：在 **MoE** 中用 **轻量 Novice** 替代 **冗余 Expert**，通过 **访问频率** 与 **输出方差** 两个指标评估冗余度。 | • 只需微小的 **Novice** 参数即可近似被剪掉 Expert 的输出，显著降低显存占用；<br>• 在 9 项下游任务、25% 剪枝率下，平均 **Zero‑Shot** 准确度下降仅 0.14（Qwen2‑57B‑A14B），优于所有基线最高 2.72。 |
| **[3] HelixPipe: Efficient Distributed Training of Long Sequence Transformers with Attention Parallel Pipeline Parallelism** | 为 **长序列 Transformer**（如 128k）设计 **Attention Parallel Partition** 与 **两端先进先出（FIFO）微批调度**，并结合 **无注意力重计算** 与 **块状 MLP**，显著降低流水线气泡。 | 在 7B 模型、64 GPU（H20）上相较基线提升 **26%** 吞吐；对不同模型/集群规模均表现出更佳可伸缩性。 |
| **[45] ZeCO: Zero Communication Overhead Sequence Parallelism for Linear Attention** | 对 **线性注意力** 模型提出 **Zero‑Communication‑Overhead (ZeCO)** 的 **All‑Scan** 集体通信原语，实现 **序列并行** 时几乎 **无通信开销**。 | 在 64 GPU、1 M 序列训练时与 16k 单卡训练耗时相当；在 256 GPU、8 M 序列上比 SOTA 提速 **60%**。 |
| **[10] Recurrent Memory‑Augmented Transformers with Chunked Attention for Long‑Context Language Modeling** | 通过 **Chunked Local Attention** + **Gated FIFO Memory** + **Rotary Positional Encoding** 构建轻量化长上下文 Transformer，代码全手写 PyTorch，利于透明实验。 | 适用于对话、代码补全、文档理解等需要 **数千至上万** token 长度的任务。 |
| **[44] Description of the Training Process of Neural Networks via Ergodic Theorem : Ghost nodes** | 引入 **Ghost nodes**（额外输出维度）在 SGD 初期提供 “横向通道” 以快速跨越窄梯度峡谷；随后 Ghost 维度自动收敛，保持最终模型不变。 | 在理论上证明 **Lyapunov 指数** 可区分真收敛与鞍点停留；实验表明可加速早期可训练性。 |

### 2.2 高效序列并行与注意力变种
| 论文 | 亮点 |
|------|------|
| **[45] ZeCO**（已列） |
| **[53] A Neural Operator based on Dynamic Mode Decomposition** | 将 **DMD** 与深度学习结合，提出 **神经算子** 用于求解 PDE，计算量比 DeepONet/FNO 更低。 |
| **[55] Tensor Decomposition Networks for Fast Machine Learning Interatomic Potential Computations** | 用 **CP 分解** 近似 **SO(3)‑CG 张量乘积**，将计算复杂度从 **O(L⁶)** 降至 **O(L⁴)**，在 PubChemQCR 等大规模数据集上保持竞争精度并实现数十倍加速。 |
| **[58] Diffusion Explorer: Interactive Exploration of Diffusion Models** | 浏览器端 2‑D 扩散模型可视化工具，帮助科研人员直观理解扩散过程的几何演化。 |

> **趋势解读**：  
> 1. **结构化剪枝 + 轻量替代**（MoNE）正成为削减 MoE 显存的主流思路。  
> 2. **流水线并行 + 零通信**（HelixPipe、ZeCO）在 **千‑万 token** 长度的 Transformer 训练中实现了 **GPU/TPU 规模的线性加速**。  
> 3. **张量分解、DMD‑算子** 等数学降维手段被广泛用于 **物理/分子模拟** 的高效推理。  

---

## 3️⃣ Diffusion Model 系列创新  

| 论文 | 场景 | 创新点 |
|------|------|--------|
| **[4] Diffusion Disambiguation Models for Partial Label Learning** | **Partial‑Label Learning（PLL）**：从候选标签集合中恢复真实标签 | 将标签视为 **生成过程**，利用 **Diffusion 逆噪声** 逐步 “去模糊”。引入 **pseudo‑clean 标签** 与 **transition‑aware matrix** 动态更新，提升 PLL 精度。 |
| **[7] Iterative Distillation …**（已在 RL 小节） | 生物分子设计的 **奖励‑导向生成** | 离策略 KL 蒸馏，提升样本效率与训练稳定性。 |
| **[23] Diffusion Classifier Guidance for Non‑robust Classifiers**（已列） | 使用 **非鲁棒分类器** 进行条件采样 | 通过
