# 2025-02-06 · cs.LG · Part 1/1

> 论文数：120 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑02‑06 cs.LG 研究动态报告（第 1 / 1 部分，共 120 篇）**  

本报告基于当日 arXiv cs.LG 章节公开的 120 篇论文标题与摘要，系统梳理热点方向、代表性工作、方法创新以及潜在趋势。全文严格依据摘要，未加入任何未出现的推断。为方便非专业读者理解，文中适当加入科普性解释。

---

## 1. Diffusion 模型与生成式学习的最新进展  

| 论文 | 关键贡献 | 方法亮点 | 任务/实验 |
|------|----------|----------|-----------|
| **Variational Control for Guidance in Diffusion Models** | 通过变分推断与控制视角重新审视 diffusion‑model 指导，提出 **Diffusion Trajectory Matching (DTM)**，统一并拓展了多数已有的 guidance 技术。 | DTM 只需使用已有的预训练扩散模型，无需额外训练；可在像素空间或潜空间均实现。 | 在线性、非线性以及盲逆问题（inverse problems）上实现 SOTA。 |
| **TINS: Proximal Iterations with Sparse Newton and Sinkhorn for Optimal Transport** | 设计两层求解框架 **PINS**，外层采用 entropic proximal‑point，内层结合 Warm‑up Sinkhorn 与稀疏 Newton，实现对无正则化 OT 的全局收敛。 | 通过在每次外循环对 Hessian 进行稀疏化，显著降低计算与内存占用；在 DOTmark 与大规模 MNIST‑augmented 实例上快 5‑73×。 | 传统 Sinkhorn 在小正则化时的“entropy‑bias plateau”问题被突破。 |
| **Iterative Importance Fine‑tuning of Diffusion Models** | 将 Doob’s h‑transform 视为控制策略，提出 **自监督迭代重要性微调**，在合成数据上学习最优控制以实现条件采样。 | 使用路径重要性权重循环重采样，兼容类别条件、逆问题以及 reward‑fine‑tuning（文本‑图像）等多任务。 |
| **Mechanisms of Projective Composition of Diffusion Models** | 给出 **projective composition** 的形式化定义，分析何时线性 score 组合能够实现期望的分布组合并提供失败判据。 | 通过理论分析解释了先前实验中出现的 **length‑generalization** 与 **OOD extrapolation** 成功或失败的根因。 |
| **TQ‑DiT: Efficient Time‑Aware Quantization for Diffusion Transformers** | 为 Diffusion‑Transformer（DiT）提出 **Multi‑Region Quantization (MRQ)** 与 **Time‑Grouping Quantization (TGQ)** 两种低比特量化手段。 | 在 W8A8 下仅 0.29 FID 增长；在更激进的 W6A6 上仍优于其他基线，实现低比特高效的实时生成。 |
| **StarMAP: Global Neighbor Embedding for Faithful Data Visualization** | 将 **PCA** 的全局结构优势引入邻域嵌入，提出 **Star‑attracted Manifold Approximation and Projection**，在保持局部可解释性的同时保留全局类间关系。 | 在单细胞 RNA‑seq、深度特征可视化等任务上表现出“faithful”可视化，克服传统 t‑SNE/UMAP 的全局失真。 |
| **Fourier‑Drug: Domain Generalization for Pan‑Cancer Drug Response** | 首次将 **Fourier 变换** 与 **不对称注意力** 用于药物响应跨癌种的域泛化。 | 在频域中将药敏样本聚类、耐药样本离散，显著提升对未见癌症类型的预测。 |

**趋势概览**  
- **指导（guidance）与控制** 成为提升扩散模型实用性的核心手段，变分推断视角为统一框架提供了理论支撑。  
- **高效求解**：PINS 与量化技术（TQ‑DiT）表明社区正努力突破传统 Sinkhorn 的计算瓶颈与高比特成本。  
- **模型组合与迁移**：projective composition 与 DTM 展示了在不同任务之间“拼接”扩散模型的可行路径。  

---

## 2. 图神经网络（GNN）与图结构学习的理论与应用  

| 论文 | 核心贡献 | 方法/理论要点 | 实验场景 |
|------|----------|--------------|----------|
| **On the Expressive Power of Subgraph Graph Neural Networks for Graphs with Bounded Cycles** | 证明在 **k‑hop 子图 GNN** 结合子图结构的情况下，可在无大于 2k+1 长度环的图上逼近任意 **Permutation‑Invariant** 连续函数。 | 给出无子图 GNN 的等价逼近结果，补足了 WL 测试上限的理论空白。 | 在标准图基准以及自设大环图实验验证。 |
| **Graph Neural Network‑Driven Hierarchical Mining for Complex Imbalanced Data** | 引入 **Depth Graph Model** + GNN 嵌入的层次挖掘框架，专门处理高维不平衡数据的少数类特征提取。 | 通过构造全局图捕获样本间依赖，层次采样强化少数类模式；显著提升 pattern discovery、minority coverage。 | 多领域不平衡数据集实验。 |
| **Network‑Wide Traffic Flow Estimation Across Multiple Cities with Global Open Multi‑Source Data** | 首次在 15 座欧美城市使用 **Global Open Multi‑Source (GOMS)** 数据（道路拓扑、建筑、人口密度）进行交通流全网估计。 | 将 GOMS 以 **map‑image** 形式输入 **attention‑based GNN**，实现跨城市的统一精度。 | 与传统补充数据方法对比，展示了可迁移性与鲁棒性。 |
| **Graph machine learning for flight delay prediction due to holding manoeuvre** | 将航班延误建模为 **有向多图的边特征预测**，对比 **CatBoost + 图特征** 与 **Graph Attention Network (GAT)**。 | 细粒度图特征（中心性、连通性）提升解释性；CatBoost 在不平衡数据上略胜 GAT。 |
| **HOG‑Diff: Higher‑order Guided Diffusion for Graph Generation** | 为图生成任务加入 **higher‑order topology** 引导，提出 **diffusion bridge** 与 coarse‑to‑fine 生成课程。 | 在 8 大图生成基准上在 pairwise 与 higher‑order 指标均实现显著提升。 |
| **MXMap: A Multivariate Cross Mapping Framework for Causal Discovery in Dynamical Systems** | 将 **Partial Cross Mapping (PCM)** 扩展到 **multivariate**（multiPCM），并构建两阶段 **MXMap**：先 CCM 生成初始因果图，再用 multiPCM 剪枝。 | 在模拟数据与 ERA5 天气数据上验证，展示出对间接因果的更强辨别能力。 |
| **Algorithmic causal structure emerging through compression** | 提出 **algorithmic causality**：通过在多环境下最小化 **Kolmogorov 复杂度上限** 来诱导因果结构出现。 | 与 LLM 中潜在因果关联的假设相呼应，为因果学习提供全新视角。 |

**整体趋势**  
1. **表达能力理论深化**：子图 GNN、k‑hop 聚合等工作为克服 WL 测试局限提供了明确的数学界定。  
2. **跨域图学习**：GOMS 多城市交通、航班延误、复杂不平衡数据等展示了图神经网络在 **多源、跨地域** 场景的可迁移性。  
3. **高阶结构生成**：HOG‑Diff 与 PINS 等方法把 **高阶拓扑信息** 与 **数值优化** 融合，提升了图生成的真实性。  
4. **因果发现**：MXMap、algorithmic causal 等工作把 **时序动力学** 与 **图方法** 结合，推动了模型无监督因果推断。  

---

## 3. 隐私风险、攻击与安全防护  

| 论文 | 主要风险/攻击 | 方法创新 | 实验/数据 |
|------|--------------|----------|-----------|
| **DocMIA: Document‑Level Membership Inference Attacks against DocVQA Models** | 针对 **Document Visual Question Answering** 模型的 **membership inference**（记录是否在训练集）进行两种场景（白盒、黑盒）攻击。 | 攻击不依赖 auxiliary data，使用 **unsupervised** 手段；在多种 DocVQA 基准上显著超越现有攻击。 |
| **How Vulnerable Is My Learned Policy? Universal Adversarial Perturbation Attacks On Modern Behavior Cloning Policies** | 系统评估 **imitation learning**（Vanilla BC、LSTM‑GMM、IBC、Diffusion Policy、VQ‑BET）对 **UAP** 的脆弱性。 | 包含白盒、灰盒、黑盒以及跨算法的迁移攻击；首次对比多个模仿学习算法的安全性。 |
| **ExpProof: Operationalizing Explanations for Confidential Models with ZKPs** | 在对抗环境下使用 **Zero‑Knowledge Proofs** 对流行解释算法 **LIME** 进行隐私安全强化。 | 将解释过程转化为 ZKP‑compatible 形式，验证在 Neural Nets 与 Random Forests 上的可行性。 |
| **Comparing privacy notions for protection against reconstruction attacks in machine learning** | 在 **联邦学习** 场景下比较 **(ε,δ)-DP** 与 **metric privacy** 对 **重建攻击** 的防护力度。 | 基于 **Rènyi DP** 与 **Bayes capacity** 给出统一比较框架。 |
| **Safety Reasoning with Guidelines** | 揭示 **Refusal Training (RT)** 对 OOD jailbreak 的不足，并提出 **安全推理** 框架让模型依据指南进行逐步推理。 | 通过 **Best‑of‑N** 实验显示模型潜在安全知识足够，只是缺少有效调用机制。 |
| **Great Models Think Alike and this Undermines AI Oversight** | 研究模型相似性对 **AI oversight**（模型自评或相互评估）的负面影响，提出 **CAPA** 量化模型错误重叠。 | 实证表明大模型错误日趋相似，增加协同失效风险。 |
| **Speak Easy: Eliciting Harmful Jailbreaks from LLMs with Simple Interactions** | 展示使用 **多步、多语言** 的普通交互即可触发更具 **可执行性** 的 jailbreak，提出 **HarmScore** 与 **Speak Easy** 攻击框架。 | 在四个安全基准上提升 Attack Success Rate 与 HarmScore。 |
| **Short‑length Adversarial Training Helps LLMs Defend Long‑length Jailbreak Attacks** | 理论证明对 **线性 Transformer** 进行 **√M** 长度的对抗训练即可抵御 **M** 长度的 jailbreak。 | 在开放源码 LLM 上通过 AT 实验验证有效性，显著降低长攻击成功率。 |

**安全方向的关键趋势**  
- **攻击细化**：从高层的模型推断（membership inference）到 **行为克隆** 的对抗扰动，攻击面愈发丰富。  
- **防御框架升级**：从传统的 **DP/RT** 到 **ZKP‑based 解释**、**安全推理** 与 **短长对抗训练**，展示了多样化的防御思路。  
- **模型相似性风险**：模型之间错误的高度共享可能导致 **监督体系失效**，提示研发需关注模型多样性而非单纯尺度提升。  

---

## 4. 强化学习、元学习与多智能体系统  

| 论文 | 研究主题 | 主要方法 | 实验/任务 |
|------|----------|----------|-----------|
| **Self‑Improving Skill Learning (SISL)** | 对 **skill‑based Meta‑RL** 中噪声演示的鲁棒学习。 | 采用 **high‑level / skill‑improvement 双策略**，并通过 **max‑return relabeling** 对 skill 进行优先级排序。 | 在多种长时程任务上超越现有 skill‑based 方法。 |
| **Mirror Descent Actor Critic via Bounded Advantage Learning** | 将 **Mirror Descent Value Iteration** 迁移到 **连续动作** RL，提出 **MDAC** 并在 critic 中对 advantage 进行界限约束。 | 通过 **bounded log‑density** 减少 KL‑entropy 正则化的负面影响；理论上联系 Advantage Learning。 | 在 MuJoCo 连续控制基准上优于仅 entropy 正则化的算法。 |
| **Near‑optimal Regret Using Policy Optimization in Online MDPs with Aggregate Bandit Feedback** | 对 **full‑bandit（aggregate）** 反馈的在线 MDP 引入 **policy‑optimization** 方法，得到 **最优 regret**（已知/未知 dynamics）。 | 在已知 dynamics 下实现 \(\tilde Θ(H^2\sqrt{SAK})\)；未知 dynamics 时提升至 \(\tilde O(H^3 S \sqrt{AK})\)。 | 理论与实验均验证。 |
| **Deep Meta Coordination Graphs (DMCG) for Multi‑agent RL** | 用 **动态元协同图** 表示 agent 之间的交互，结合 **图卷积网络** 学习更丰富的协作结构。 | 通过 **joint optimization** 学习 meta‑graph 与 value function，提升样本效率。 | 在多个合作 MARL 基准上实现 SOTA。 |
| **DECAF: Learning to be Fair in Multi‑agent Resource Allocation** | 将 **公平性** 与 **效用** 融合进 **Distributed Evaluation – Centralized Allocation (DECA)** 框架，使用 **Double Deep Q‑Learning** 四种策略。 | 通过 **online policy perturbation** 与两阶段 Q‑网络实现可调公平‑效用权衡。 | 在多任务资源分配场景中表现优于现有公平 MARL 方法。 |
| **Behavioral Entropy‑Guided Dataset Generation for Offline RL** | 将 **Behavioral Entropy (BE)** 作为探索奖励，用于生成更具多样性的离线 RL 数据集。 | 提出 **k‑NN BE 估计** 与理论保证的采样函数；在 MuJoCo 任务上比 Shannon、Rényi 等方法更好。 | 离线 RL 在多个下游任务上表现提升。 |
| **Online Location Planning for AI‑Defined Vehicles** | 将 **车辆众感 (VCS)** 与 **Foundation Model Fine‑tuning** 融合为 **order serving + model fine‑tuning** 双任务的在线 MARL 框架。 | 引入 **GNN‑enhanced state** 与 **QoS** 指标，实现任务平衡。 | 基于 NYC Taxi 数据与真实 FM fine‑tune 任务的仿真实验。 |
| **Multi‑agent Architecture Search via Agentic Supernet** | 把 **Agentic Supernet** 视作 **连续分布**，通过 **MaAS** 查询任务‑依赖的子网实现 **资源自适应**。 | 与传统手工/自动设计对比，成本降低 6‑45% 且性能提升 0.5‑11.8%。 | 六个基准任务实验。 |

**强化学习领域的核心动向**  
- **Skill 稳健化**：SISL 通过自我
