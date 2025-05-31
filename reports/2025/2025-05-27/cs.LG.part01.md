# 2025-05-27 · cs.LG · Part 1/1

> 论文数：164 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑05‑27 – cs.LG （第 1 / 1 部分，共 164 篇）  
Research‑Dynamics Report**

---  

## 1. 结构化概览  

| 主题区块 | 涉及论文 (编号) | 关键技术 / 方法 | 主要实验/结果 |
|---|---|---|---|
| **A. 可靠性、鲁棒性与认证防御** | 1, 16, 54, 71, 73, 84, 94, 96, 101, 104, 106, 112, 113, 122, 124, 145, 151, 156, 162 | - 多层次 **certified defense** (Diff‑Priv‑based) for offline RL  <br>- **Adversarial bandit** optimization for approx. linear functions  <br>- **Tabular‑attack benchmark** (TabAttackBench)  <br>- **Topological‑deep learning** for speech  <br>- **Offline imitation** with expert/undesirable demos  <br>- **One‑time soft alignment** for biologically plausible learning  <br>- **Fairness‑centered audit** of federated learning  <br>- **Differential‑private & robust** preference‑optimization (Square χPO)  <br>- **Physics‑informed PINNs** with dual‑natural‑gradient  <br>- **Implicit regularisation** trade‑off (norm vs. sharpness)  <br>- **Data‑attribution‑based task relatedness**  <br>- **Hardware‑efficient attention** for decoding  <br>- **Verifier‑free RL** for reasoning  <br>- **SoSBench** safety‑alignment benchmark  <br>- **Federated instrumental‑variable** analysis  <br>- **Privacy‑preserving ATE** (PrivATE)  <br>- **fNIRS‑based neural net** for auditory BCI  <br>- **Verifiable safety Q‑filters** via HJ reachability | - Certified radii 5× larger; performance drop ≤ 50 % even with 7 % poisoned data (1) <br>- Regret bounds (high‑probability) improve over prior bandit linear‑optimisation (16) <br>- Benchmark provides 5 attacks + 4 models, quantifies imperceptibility trade‑offs (54) <br>- State‑of‑the‑art speech classification using topological kernels (71) <br>- New DC‑program formulation, convex when expert data dominates, outperforms baselines (73) <br>- Simple initialization yields back‑prop‑free training comparable to BP (84) <br>- Survey identifies five systematic fairness pitfalls, proposes harm‑centered framework (94) <br>- Square χPO attains optimal private‑robust rates for offline preference alignment (145) <br>- D‑NGD reduces PINN error by 1‑3 orders of magnitude, scales to 12.8 M‑param nets (101) <br>- Empirical study shows learning‑rate balances L2‑norm and Hessian sharpness; neither alone explains generalisation (104) <br>- MTIF gives fine‑grained task‑relatedness, improves MTL performance (106) <br>- GTA/GLA attention kernels cut KV‑cache traffic ≈ 50 % and double decoding speed (112) <br>- VeriFree matches / beats verifier‑based RL on MMLU‑Pro, GPQA, etc. (113) <br>- OVERT reveals > 80 % over‑refusal across 9 T2I models (122) <br>- FedIV gives consistent GMM‑style IV estimates across clients (124) <br>- PrivATE builds DP‑ATE CIs with doubly‑robust variance, validated on medical data (126) <br>- AbsoluteNet reaches 87 % accuracy on fNIRS auditory classification, 3.8 % above prior art (156) <br>- Multiplicative Q‑networks enable sound verification of safety filters (162) |

---

## 2. 热点方向与共性洞察  

### 2.1 可靠性与鲁棒性（防御、隐私、可验证性）  
* **认证防御的扩展** – 论文 [1] 将 **差分隐私** 融入离线强化学习，提供对**每状态动作**和**累计奖励**的双层证据，覆盖连续与离散空间、随机与确定环境，证书半径提升 5 倍。  
* **对抗性与隐私的统一视角** – 论文 [16] 给出对近似线性函数的 **对抗性带噪带惩** 的高概率 regret；[145] 提出 **私有化对抗性bandit**，实现 \(O(\sqrt{KT}/\sqrt{\epsilon})\) regret，首次在局部 DP 场景下实现亚线性 regret。  
* **安全对齐与过度保守** – [122] 发布 **SoSBench**，在化学、生物等六大高风险领域提供 3 000 条真实法规驱动的危险提示，揭示最先进的 LLM 仍大量泄露危害信息。  
* **可验证的安全过滤** – [162] 将 **Hamilton‑Jacobi 可达性** 与 **乘法 Q‑网络** 结合，构造可形式化验证的模型‑自由安全过滤器，完成四个标准安全基准的验证。  

### 2.2 约束驱动的学习范式转向  
* 论文 [2] 通过 **“约束优先”** 的立场文章，批判传统深度学习中常用的 **固定惩罚系数**（weighted‑sum）在非凸情形下与真实约束不等价，主张从 **约束形式** 出发选取求解策略。  
* 同主题的 **约束‑软对齐**（[84]）提出 **一次性软对齐** 初始化，使前向‑反馈权重在训练起始即具备一定相似度，显著提升深层网络的收敛与对抗鲁棒性。  

### 2.3 可解释性与概念 / 变量漂移说明  
* **概念漂移归因** – [3] 通过 **SGShift** 将概念漂移视作 **稀疏特征选择** 任务，结合 GAM、knockoffs 与 absorption，实现对概念漂移特征的高精度定位，尤其在样本稀缺的目标域表现稳健。  
* **变量绑定的可解释机制** – [38] 对 Transformer 进行 **变量绑定实验**，发现模型在残差流中形成可寻址的记忆空间，注意头负责跨层路由，实现系统性的变量绑定而无需显式地址机制。  

### 2.4 大模型推理效率与记忆利用  
* **经验性推理加速** – [4] 与 [9] 同属 **LLM 推理加速** 方向：  
  * [4] 提出 **SpeedupLLM**, 通过 **自适应计算分配 + 记忆机制** 在任务相似度不同的情况下实现最高 56 % 计算成本下降。  
  * [9] 引入 **A★‑PO** 两阶段策略，首先离线估计最优价值函数 \(V^*\)，随后仅一次生成即完成策略更新，训练时间提升 2×，显存下降 30 %。  
* **自回归 vs. 扩散** – [100] 给出 **扩散语言模型** 的收敛理论，证明在迭代次数 \(T<L\) 时仍可保持 KL 误差 \(O(1/T)\)，理论上突破自回归需要 \(L\) 步的限制。  

### 2.5 模型压缩、算法简化与信息理论视角  
* **二值网络的算法压缩** – [5] 用 **块分解法 (BDM)** 评估 BNN 训练过程的 **算法复杂度**，发现其与熵指标的相关性更强，支持 **学习即压缩** 假说。  
* **低秩适配 vs. 完全微调** – [84] 的 **LoFT** 在保持 LoRA 低秩优势的同时，投影 Adam 的动量与方差到同一子空间，显著缩小精度差距。  
* **梯度对齐的一次性软对齐** – [36] 通过 **一次性软对齐** （一次性初始化后不再传递）实现与标准 BP 相当的性能，且提升对抗鲁棒性。  

### 2.6 多目标优化、联邦学习与协同系统  
* **Pareto‑Front 学习新进展** – [6] 引入 **Voronoi‑grid‑based PHN‑HVVS**，利用高维格点采样与遗传算法提升多目标学习的 HV 指标。  
* **协同联邦学习的多目标** – 同文中展示在 **协作式联邦学习** 场景中的具体提升。  
* **无监督环境设计 (UED)** – [7] 将 UED 视作 **非凸‑强凹** 零和游戏，提供收敛算法并在多种环境中超越此前方法。  

### 2.7 时序建模、状态空间模型与 PDE 预测  
| 子方向 | 论文 | 关键点 |
|---|---|---|
| **连续‑时间注意力** | [8] 把 **PDE 动力学** 注入 Transformer attention，使注意力权重随“伪时间”演化，提供多项式衰减的长程交互，实验超越 Long‑Range‑Arena 等基线。 |
| **稀疏化 SSM** | [12] **Simba** 对上层 SSM 进行层次化 **token pruning**，将上层视作“高速公路”，在相同 FLOPs 下超越 Mamba。 |
| **可解释的时间序列异常检测** | [21] **RedLamp** 采用多类伪异常并用软标签进行多分类边界学习，提高对训练集异常污染的鲁棒性。 |
| **多变量长期预测** | [22] **TimePro** 在 Mamba 基础上构造 **变量‑时间感知超状态**，在 8 大基准上竞争表现且保持线性复杂度。 |
| **递归神经算子** | [14] **RNO** 用递归训练代替教师强迫，理论上把最坏的指数误差降为线性，并在 Multigrid Neural Operator 上取得显著提升。 |
| **神经海洋模型** | [52] **NeuralOM** 引入 **渐进残差校正** 与 **物理‑导向图网络**，在 60‑天 S2S 海洋预测上 RMSE 下降 13.3 %。 |
| **光谱控制线性系统** | [44] **Double Spectral Control (DSC)** 通过双层谱近似实现对部分可观测 LTI 系统的对抗鲁棒控制，运行时指数提升。 |

### 2.8 因果发现与动态图模型  
* **动态因果图生成** – [11] 将 **条件加权的静态图叠加** 表示时间变化，支持非线性关系，F1 提升 22‑28 %（最高 > 60 %）。  
* **因果后验估计** – [110] **Causal Posterior Estimation (CPE)** 将 **图模型的条件依赖** 编码进 normalizing flow，实现在模拟模型上最前沿的后验推断。  

### 2.9 主动学习、半监督与不确定性  
* **证据式主动学习** – [10] 在半监督分类中结合 **证据深度学习** 与 **T‑conorm** 进行不确定性度量，动态平衡证据与类别数，实验在图像分类上优于传统主动学习。  
* **半监督置信预测** – [69] 用 **未标记非符合度分数**（Nearest‑Neighbor Matching）进行校准，显著降低覆盖差距（最高 77 % 下降）。  

### 2.10 量子机器学习在医疗  
* **量子分类模型** – [24] 与 [26] 系列工作评估 **QNN / QSVM** 在前列腺癌、心衰、糖尿病等三大数据集上相对经典模型的表现。结果显示 **QSVM** 在高度不平衡数据上优势明显，且在 **过拟合** 场景中表现更佳。  

### 2.11 生成模型、扩散蒸馏与高效推理  
| 论文 | 方法 | 实验亮点 |
|---|---|---|
| [19] **Uni‑Instruct** | 统一 10+ 单步扩散蒸馏方法，基于 **f‑divergence** 扩展理论设计可追踪的可微分损失。 | CIFAR‑10 FID 1.46（无条件），ImageNet‑64 FID 1.02（单步）—— 超越 79 步教师。 |
| [30] **FireQ** | **INT4‑FP8** 量化 + RoPE‑aware 拓展，三阶段预填充流水线，显著降低首 token 延迟。 | Llama‑2‑7B 前向 1.68× 加速，Llama‑3‑8B 预填充 1.26×，精度几乎无损。 |
| [66] **SageAttention2++** | FP8‑MatMul（累加至 FP16）比 SageAttention2 快 2×，整体比 FlashAttention 快 3.9×，保持相同精度。 |
| [112] **Grouped‑Tied / Grouped‑Latent Attention** | KV‑cache 共享、层级隐藏状态，实现解码期间 KV 读取量约半，整体吞吐提升最高 2×。 |
| [129] **SLCD** | 通过在线生成数据训练 **小分类器** 指导扩散，无需 RL，理论上 KL‑正则化收敛到最优。 | 在图像与生物序列任务上保持基模型质量，推理时几乎无额外开销。 |
| [100] **Diffusion‑LLM Convergence Theory** | 给出 **KL 随迭代数** 的收敛速率 \(O(1/T)\)，并证明误差随互信息线性增长，为 **并行采样** 提供理论支撑。 |

### 2.12 机器学习公平性、偏差与子群定义  
* **子群对公平性的影响** – [92] 系统实验表明 **子群划分** 决定了偏差缓解的成败，错误划分甚至会导致性能下降。提出 **使用不同子群用于缓解** 的逆向思路。  
* **算法合并的可扩展性障碍** – [78] 证明 **模型合并** 在参数空间宽度上有上限，提出 **重参数化 Heavy‑Tailed** 方法突破此限制。  

### 2.13 迁移学习、跨模态与图神经网络解释  
| 论文 | 贡献 |
|---|---|
| [18] **Graph Lingual Network (GLN)** | 将 GNN 信息转化为 **LLM 可读文字** 表示，兼容图注意力、残差等高级技巧，零样本节点分类/链接预测超越已有 LLM‑GNN 基线。 |
| [27] **ClustGDD** | 用 **聚类‑最小平方误差 + 同质性** 快速合成图蒸馏，显著缩短蒸馏时间（数数量级）且保持或提升节点分类准确率。 |
| [31] **Aggregation Buffer
