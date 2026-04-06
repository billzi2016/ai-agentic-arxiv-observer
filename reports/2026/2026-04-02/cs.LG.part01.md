# 2026-04-02 · cs.LG · Part 1/1

> 论文数：80 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑04‑02  cs.LG（机器学习）当日研究动态报告**  
*共收录 80 篇论文（第 1/1 部分）*  

---  

## Ⅰ. 本日热点方向概览  

| 主流主题 | 涉及篇数（约） | 研究焦点 |
|---|---|---|
| **大型语言模型（LLM）后训练与对齐** | 10+ | Evolution Strategies (ES) vs. GRPO、Influence‑Guided PPO、Care‑Conditioned Neuromodulation、对抗性/自动化调度、混合 ICL‑IWL 训练、通用采样加速、混合专家路由、参数高效微调 (MiCA、FourierMoE)、自监督对话自治 |  
| **生成模型（尤其 Diffusion）加速与结构改进** | 8+ | ZEUS（二阶预测器无训练加速）、Expert‑Choice Routing for Diffusion LMs、Fast‑Softmax 替代（HCCS）、基于谱域的 MoE (FourierMoE)、轻量化 Transformer for晶体 (Crystalite) |  
| **图/网络结构学习与应用** | 12+ | 长尾再排序（REPAIR）、EEG 动态图 (IRENE)、跨模态多跳推理 (CRIT)、自监督图对比 (ASPECT)、多尺度频谱融合 (ASPECT‑S)、自监督图掩码自编码 (IRENE)、图神经算子边缘部署 (VIRSO) |  
| **不确定性、鲁棒性与安全** | 9+ | 双层不确定性 LSTM、EEG 认知能量建模、工业 UQ（Diffusion Sampler）、医学 AI 不确定性建模、鲁棒 TD 学习 (Pseudo‑Quantized Actor‑Critic) 、强化学习噪声抑制 (Sample‑Weight Decay) |  
| **时序 / 多变量异常检测** | 6+ | CANDI、IRENE、时间‑Warping RNN、Matrix Profile for Anomaly Detection、时序因果发现 (DDCD) |  
| **控制与物理驱动学习** | 7+ | Koopman‑基涡轮发动机控制、Physics‑Informed RL for 电网拓扑、模型‑基 RL 对时变动力学、MPC 与 Koopman、MIMO 通道估计、结构光学设计 (Neural Reflector) |  
| **自监督 / 表征学习新范式** | 8+ | DDCL（端到端原型学习）、Deep Dual Competitive Learning、Contrastive‑Context for ICL‑IWL、Self‑Directed Task Identification、Fast‑NF4 反量化、AdaHOP 低精度训练、AA‑SVD 大模型压缩 |  
| **理论分析与可解释性** | 7+ | Layer‑wise update geometry、RNN 深度表达性、Saddle‑Saddle‑Attractor 动力学、PAC‑Bayesian OWL、Entropy 控制对比、Sample‑Weighted RL、计算‑高效软最大近似 |  

整体来看，**LLM 训练与对齐**、**Diffusion 生成模型加速**、以及 **图/时序建模的结构化不确定性** 成为当日最活跃的子领域，且大量工作聚焦在 **“少参数、高效、可解释”** 的技术路线，体现了工业落地需求的加速趋势。

---  

##Ⅱ. 代表性工作详述（按主题分类）

### 1. 大语言模型后训练与对齐  

| 编号 | 题目 | 核心贡献 | 方法特点 | 任务/实验 | 关键发现 |
|---|---|---|---|---|---|
| **[1]** | *Matching Accuracy, Different Geometry: Evolution Strategies vs GRPO in LLM Post‑Training* | 首次系统比较 **进化策略 (ES)** 与 **GRPO**（梯度基 RL）在单任务与连续学习两种情境下的几何行为。 | 通过分析模型更新幅度、KL 漂移以及线性路径连通性，提出统一的 ES 理论解释。 | 四个 LLM 微调任务（包括单任务与序列任务） | ES 能在相同或更高精度下产生**更大、方向几乎正交**的参数更新，却在参数空间中与 GRPO 线性可连通，无额外损失屏障。 |
| **[9]** | *Learning from the Right Rollouts: Data Attribution for PPO‑based LLM Post‑Training* | 引入 **Influence‑Guided PPO (I‑PPO)**，在 PPO 训练中基于梯度近似的 **影响力分数** 剔除对齐度低的 rollout。 | 影响力评估 → 过滤 → 早停机制，显著降低不可信的 CoT 推理样本。 | 与 SFT、标准 PPO 比较的多任务语言微调 | 过滤后训练更快、生成更可信的 chain‑of‑thought，验证了“质量高于数量”在 RL‑post‑training 中的有效性。 |
| **[10]** | *Training In‑Context and In‑Weights Mixtures Via Contrastive Context Sampling* | 通过 **Contrastive‑Context** 采样实现 **ICL 与 IWL** 的平衡，防止单纯 ICL 退化为标签复制。 | 同时混合 **相似** 与 **随机** 示例，实现跨上下文相似度梯度；理论上分析最小模型。 | 四种 LLM、四类任务（推理、分类、翻译等） | 对比实验显示 **对比上下文** 能保持 ICL 能力且避免 IWL 主导，提供一种训练时即构建混合能力的思路。 |
| **[16]** | *Coupled Query‑Key Dynamics for Attention* | 在 **scaled dot‑product attention** 中引入 **耦合 Q‑K 动力学**（共享学习动力学）提升语言模型困惑度。 | 只增 0.11% 参数，使用 **Hamiltonian / Euler** 积分器。实验显示大幅 **6%‑7%** perplexity 降低，且对 **样本效率** 有显著提升。 | WikiText‑103、PubMed、WebText、GLUE | 对不同语料库表现差异显著，说明 **耦合机制** 对 **域一致性** 有依赖，提供实用的 **注意力改进** 框架。 |
| **[17]** | *MiCA Learns More Knowledge Than LoRA and Full Fine‑Tuning* | **Minor Component Adaptation (MiCA)**：利用 SVD 中 **最小奇异向量**（低信息子空间）进行参数高效微调。 | 与 LoRA、全参数微调相比，参数占比 6‑60% 仍可实现 **5.9×** 知识获取提升。 | 多语言模型微调任务（包括问答、推理） | 对 **低信息子空间** 进行适配可提升学习效率，开启“少量参数、强表征”新路线。 |
| **[22]** | *FourierMoE: Fourier Mixture‑of‑Experts Adaptation of Large Language Models* | 在 **频谱域** 进行 **MoE** 适配，利用 **IDFT** 实现频率‑aware 专家分配。 | 频率路由 + 共轭复数系数 → 保证 **lossless** 重构；参数占用更低。 | 28 项基准（单任务 & 多任务），多模型尺度 | 长任务下显著超越空间‑MoE，验证 **频谱‑MoE** 是 **多任务微调** 的高效途径。 |
| **[39]** | *Apriel‑1.5‑OpenReasoner: RL Post‑Training for General‑Purpose and Efficient Reasoning* | 多域 **RL‑VR** 微调方案，加入 **自适应域抽样** 与 **难度感知长度惩罚**，在 **16K** token 预算下实现 **32K** 推理。 | 使模型在数学、代码、指令、逻辑、函数调用五域均提升，推理步长 **30‑50%** 缩短。 | 15B 参数 LLM *Apriel‑Base* | 在 **推理效率/泛化** 之间取得更好 **Pareto**，展示 **可复现** 多域 RL 微调的实用价值。 |
| **[41]** | *Ouroboros: Dynamic Weight Generation for Recursive Transformers via Input‑Conditioned LoRA Modulation* | 在 **递归 Transformer** 上加入 **Controller Hypernetwork**，依据当前隐藏状态生成 **对角调制向量**，与 **SVD‑初始化 LoRA** 相结合。 | 只增 9.2M 参数，显著恢复递归层删除导致的性能缺口（+43.4% 训练损失下降）。 | Qwen2.5‑3B 递归拆分模型 | 证明 **输入感知 LoRA 调制** 能在 **参数共享** 与 **深层迭代** 之间提供灵活性，适合资源受限场景。 |
| **[53]** | *Unifying Group‑Relative and Self‑Distillation Policy Optimization via Sample Routing* | 合并 **GRPO** 与 **自蒸馏 (SDPO)** 的 **Sample‑Routed Policy Optimization (SRPO)**，针对 **正确** 与 **错误** 样本进行差分路由。 | 动态熵权重抑制高熵（不可靠）蒸馏目标，兼顾早期快速提升与后期稳定性。 | 五个基准，Qwen3‑8B 等模型 | 超越单独 GRPO/SDPO，提升 **3.4%**（平均）性能并降低 **17.2%** 推理计算量。 |
| **[56]** | *Batched Contextual Reinforcement: A Task‑Scaling Law for Efficient Reasoning* | 将 **多问题并行** 作为推理的隐式预算，提出 **Task‑Scaling Law**：增加并行问题数 N，单题 token 用量单调下降且准确率降幅温和。 | 在 1.5B/4B LLM 上 token 使用降低 **15.8%‑62.6%**，仍保持或提升准确率。 | 五大数学基准 | 证明 **结构性批处理** 能在不显式长度惩罚的情况下实现 **“免费午餐”**，为 LLM 推理效率提供新范式。 |
| **[58]** | *Self‑Directed Task Identification* | 零样本 **任务辨识** 框架（SDTI），仅凭少量标准网络组件即可自动判断数据集对应的目标变量。 | 通过 **任务表征 + 目标预测** 的二阶段结构实现。 | 多任务合成基准 | 在目标辨识 F1 上比基线提升 **14%**，展示 **自动任务发现** 的可行性。 |

> **综合点评**：本方向正从“单一目标微调”向“多任务、结构化、少参数、可解释”转变。关键技术趋势包括 **梯度/影响力过滤、对比上下文、频谱/少信息子空间路由、输入感知权重生成**，以及 **任务自适应调度**（如批量推理、动态域抽样）。这些方法在保持或提升 **任务性能** 的同时，显著降低 **计算/参数开销**，为大模型在实际生产中的可部署化提供技术支撑。

---

### 2. Diffusion 生成模型加速 & 结构改进  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验对象 | 关键结果 |
|---|---|---|---|---|---|
| **[4]** | *ZEUS: Accelerating Diffusion Models with Only Second‑Order Predictor* | 仅使用 **二阶预测器**（无额外特征缓存）实现 **训练‑free 加速**，配合 **交错跳步** 防止连续外推错误累计。 | 零开销、兼容任意 backbone 与求解器。 | 图像 & 视频生成 | 在多基准上实现 **最高 3.2×** 端到端加速且保持感知质量。 |
| **[12]** | *Expert‑Choice Routing Enables Adaptive Computation in Diffusion Language Models* | 将 **Expert‑Choice (EC) Routing** 引入 **Diffusion LMs**，提供 **确定性负载均衡** 与 **时步‑可调专家容量**。 | 低遮罩率步分配更多容量 → 学习效率提升数十倍。 | 多语言 Diffusion LM（已有 TC‑路由 pretrained） | 替换 router 即可提升收敛速度 & 准确率，展示 **计算即策略** 的新思路。 |
| **[54]** | *Taming the Exponential: A Fast Softmax Surrogate for Integer‑Native Edge Inference* | 提出 **Head‑Calibrated Clipped‑Linear Softmax (HCCS)**，使用 **int8 MAC** 直接实现软最大近似，适配 AMD Versal AI Engines。 | 通过 **head‑级别标定** 保持 logits 排序与概率分布特性。 | 小/低精度 Transformer MHA | 相比官方实现 **2.0‑2.2×** kernel 加速，端到端提升 **1.5×**，实现 **Edge‑Inference** 的首个整数‑softmax 替代。 |
| **[71]** | *Fast NF4 Dequantization Kernels for Large Language Model Inference* | 针对 **NF4 4‑bit** 量化的 **反量化** 进行 **共享内存优化**，显著降低显存带宽瓶颈。 | 只占 64 B 共享内存/线程块，指令数大幅删减。 | Gemma‑27B、Qwen3‑32B、Llama3.3‑70B | **2.0‑2.2×** kernel 加速，整体推理 **1.54×** 提升，兼容 HuggingFace 生态。 |
| **[55]** | *go‑mHC: Direct Parameterization of Manifold‑Constrained Hyper‑Connections via Generalized Orthostochastic Matrices* | 为 **Manifold‑Constrained Hyper‑Connections (mHC)** 提供 **exact, O(d³)** 参数化，能在 **Birkhoff 多面体** 与高效边界间平滑插值。 | 在 30M GPT‑style 模型上实现近 **Birkhoff** 完全表达。 | GPT‑style 30M 语言模型 | 收敛更快（10×），在流混合任务上取得理论最小 loss。 |
| **[52]** | *Crystalite: A Lightweight Transformer for Efficient Crystal Modeling* | 将 **Subatomic Tokenization** 与 **Geometry Enhancement Module (GEM)** 融入标准 Transformer，专为 **晶体结构** 生成。 | 采用 **周期性几何偏置** 保持相位信息，显著提升采样速度。 | 多晶体结构预测 & 生成基准 | 在 S.U.N. 发现分数上最高，采样速度显著快于传统几何‑heavy 方法。 |

> **趋势**：**训练‑Free 加速** 与 **硬件原生优化** 成为主流，二阶预测、专家‑Choice、整数‑softmax、NF4 反量化等技术通过 **最小改动** 实现 **显著推理速率提升**，满足 **边缘部署** 与 **大模型推理成本控制** 的双重需求。

---

### 3. 图/网络结构学习及跨模态推理  

| 编号 | 题目 | 核心贡献 | 方法要点 | 实验数据集 | 成果亮点 |
|---|---|---|---|---|---|
| **[2]** | *Beyond Logit Adjustment: A Residual Decomposition Framework for Long‑Tailed Reranking* | 提出 **残差分解**（类‑常数 + 输入相关对偶）解释 **长尾重排** 的可行性。 | 轻量后置模型 **REPAIR**：类‑常数收缩 + 线性对偶修正。 | 5 大长尾基准（图像、物种、场景、罕见疾病） | 明确指出 **何时对偶校正有效**，显著提升 mAP/Acc。 |
| **[8]** | *Optimizing EEG Graph Structure for Seizure Detection: An Information Bottleneck and Self‑Supervised Learning Approach
