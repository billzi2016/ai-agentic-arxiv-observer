# 2024-02-08 · cs.LG · Part 1/1

> 论文数：87 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑02‑08 cs.LG 研究动态报告  
**共计 87 篇论文**（第 1 部，共 87 篇）  

本文在**不增删或捏造**摘要信息的前提下，对当天所有论文进行**主题归类、核心贡献、方法亮点、实验场景**的系统梳理，并对**热点方向、代表性工作、新颖方法、值得关注的趋势**作出解读，力求让非专业读者也能抓住每篇工作的关键点。

---

## Ⅰ 热点方向概览  

| 序号 | 方向 | 涉及论文（标题） |
|------|------|-------------------|
| 1 | **联邦学习（Federated Learning） & 噪声标签 / 客户端调度** | 1、11、30、68 |
| 2 | **数据/模型压缩与高效微调** | 2、10、18、37、57、83 |
| 3 | **大模型对齐（Alignment）与奖励学习** | 4、49、46、62 |
| 4 | **时序预测、时间序列与频域建模** | 5、60、70、40、41 |
| 5 | **图神经网络（GNN）与图结构学习** | 7、39、63、71、76、84 |
| 6 | **公平/鲁棒/隐私 & 对抗风险** | 8、9、19、45、48、66、33 |
| 7 | **生成模型、扩散、Wasserstein 流** | 17、52、70、38、20 |
| 8 | **强化学习（RL）新范式** | 12、16、21、29、59、64、65、71、47、51、53、54、58、71 |
| 9 | **理论分析：一般化误差、Fisher 信息、最优化、学习率等** | 6、34、35、44、69、61、56、67、68 |
|10 | **医学/健康应用** | 22、23、55、27 |
|11 | **神经网络可解释性、可视化与图示语言** | 13、31、43、76、85 |
|12 | **LLM 推理/高效推理** | 10、18、37、46、62、68、83、84、37 |
|13 | **多模态融合、跨域学习** | 58、63、62、57 |
|14 | **抽样/激活函数新视角（INR、激活、采样）** | 14、36、24、36、14 |
|15 | **系统/硬件层面的性能测评** | 72、73、78、86、84 |

> **总体趋势**：  
> 1. **联邦学习**正向“噪声标签”“客户端版本年龄”等实际问题靠**正则化**与**调度策略**深化；  
> 2. **模型压缩**从 **梯度 free（结构化剪枝）**、**LoRA‑Quant**、**复用噪声对比估计**等多维度突破，显著降低显存需求。  
> 3. **对齐**方法正从 **偏好学习**向 **显式奖励**跨越，提出了 **NCE‑based 对齐框架**，并在 **数学上统一 DPO、InfoNCA**。  
> 4. **时序/频域**思路日益流行，**Attention 取代原始嵌入**、**频域扩散**等新颖表征显著提升预测鲁棒性。  
> 5. **图学习**的**自适应采样**、**无 GNN 推理**、**解释性（Banzhaf、GED）**等工作在**效率、可解释性、跨域迁移**方面取得突破。  
> 6. **强化学习**正向 “大模型”“离线RL”“元学习” 跨界融合，展示了 **跨任务多模型、时间感知目标函数**的潜力。  
> 7. **理论层面**提供了 **更紧的泛化界、统计样本复杂度** 与 **信息论度量**，为算法设计提供了更稳固的数学支撑。  

下面分主题逐篇展开。

---

## Ⅱ  详细工作解读  

### 1. 联邦学习（Federated Learning）  

| 编号 | 题目 | 核心贡献 | 方法特点 | 任务/实验 | 亮点 |
|------|------|----------|----------|-----------|------|
| **1** | Revisiting Early-Learning Regularization When Federated Learning Meets Noisy Labels | 复审早期学习正则化并提出 **Federated Label‑mixture Regularization (FLR)**，在 FL 场景下生成伪标签并混合本地/全局预测，以防噪声标签记忆。 | 兼容现有噪声与 FL 技术，适用于 i.i.d. 与 non‑i.i.d. 数据。 | 在多客户端设置（i.i.d. 与 non‑i.i.d.）上评估全局模型精度。 | 扩展了“早期学习”理念到联邦环境，显著提升鲁棒性。 |
| **11** | Version age‑based client scheduling policy for federated learning | 引入 **Version Age of Information (VAoI)** 衡量客户端更新的新鲜度（时间+内容），以最小化平均 VAoI 为目标，降低“陈旧更新”对全局收敛的负面影响。 | 与传统只关注时延或内容的调度不同，VAoI 将两者统一。 | 在常见 FL 基准（MNIST、CIFAR‑10）上对比已有调度策略。 | 通过显式时间/内容度量提升 FL 稳定性。 |
| **30** | Flashback: Understanding and Mitigating Forgetting in Federated Learning | 分析 **忘记**（knowledge loss）在本地训练与服务器聚合两端的产生，提出 **动态蒸馏** 机制（Flashback）以正则化本地模型并在聚合时保持知识。 | 细粒度忘记度量指标 + 动态蒸馏。 | 在多种数据异构基准上，Flashback 以 **6‑16 轮** 达到目标精度，明显快于对比方法。 | 直接针对“知识遗忘”问题提供可度量、可缓解方案。 |
| **68** | On the Convergence of Zeroth‑Order Federated Tuning for Large Language Models | 首次对 **FedMeZO**（基于零阶优化的联邦微调）进行理论收敛分析，解决 LLM 微调显存瓶颈。 | 零阶近似梯度 + 客户端个性化学习率；显存下降到推理水平。 | 在 LLM（7B/13B）上对比 FedAvg，收敛更快、显存更低。 | 为 **LLM 联邦微调** 提供理论与实践双重保障。 |

**趋势解读**：从 **正则化**（FLR、VAoI）到 **记忆保持**（Flashback）再到 **零阶优化**（FedMeZO），联邦学习正逐步克服 **数据噪声、异构性、资源受限** 的三大痛点，方法越来越强调 **理论可验证** 与 **实际硬件友好**。

---

### 2. 数据/模型压缩与高效微调  

| 编号 | 题目 | 关键创新 | 技术细节 | 实验验证 |
|------|------|----------|----------|----------|
| **2** | Exploring Learning Complexity for Efficient Downstream Dataset Pruning | 提出 **Distorting‑based Learning Complexity (DLC)**——基于轻量权重掩码的 **训练‑free** 样本硬度评分，替代昂贵的 SGD。 | 使用 **FlexRand**（随机化的 under‑sampling）缓解 top‑K 带来的分布偏移。 | 在图像与指令数据集两大基准上，剪枝时间提速 **35×**，精度达到 SOTA。 |
| **10** | Everybody Prune Now: Structured Pruning of LLMs with only Forward Passes | **Bonsai**：仅利用前向传播的 **扰动式结构化剪枝**，免去梯度计算，显存需求仅为传统方法的 **1/2‑1/3**。 | 在单卡 A6000 上对 7B、8B LLM 进行 **50% 稀疏**，保持或提升推理速度 2×。 | 与半结构化剪枝对比，Bonsai 取得更好压缩-性能平衡。 |
| **18** | Accurate LoRA‑Finetuning Quantization of LLMs via Information Retention | **IR‑QLoRA** 通过 **Information Calibration Quantization**（统计校准）+ **Information Elastic Connection**（弹性连接）实现 **2‑4 bit** 量化后仍保持 LoRA 微调收益。 | 兼容 NormalFloat 与整数量化；仅额外 0.31% 计算开销。 | 在 LLaMA‑7B/13B 上 MMLU 提升 **1.4%**，量化后性能几乎恢复原始。 |
| **37** | RepQuant: Towards Accurate Post‑Training Quantization of Large Transformer Models via Scale Reparameterization | **Quant‑inference 解耦**：训练阶段使用 **复杂量化器**（Channel‑wise、log√2），推理阶段通过 **Scale Reparameterization** 转换为硬件友好 **Layer‑wise / log2** 量化。 | 重点处理 **LayerNorm** 与 **Softmax** 的高峰分布，加入 **Dual‑clipping**。 | 在视觉、语言、多模态大模型上显著提升 PTQ 后精度，接近 full‑precision。 |
| **57** | Guided Evolution with Binary Discriminators for ML Program Search | 使用 **二元判别器** 在线区分更优/劣程序，通过 **GNN 表示 + 适应性变异** 加速 AutoML 进化。 | 适用于 **符号优化器、神经架构、RL 损失** 等。 | 在多任务基准上实现 **3.7×‑4×** 收敛加速。 |
| **83** | SubGen: Token Generation in Sublinear Time and Memory | 为长上下文生成提供 **KV 缓存压缩**：对 **Key** 进行在线聚类，对 **Value** 进行 ℓ₂ 抽样，形成 **子线性** 时间/空间复杂度的注意力解码。 | **误差界** 与 **实验** 均表明在长文 QA 上优于现有 KV 压缩方案。 | 解决了 LLM 长篇推理的显存瓶颈。 |

**趋势**：从 **数据层** 的 *硬度评分剪枝*（DLC）到 **模型层** 的 *结构化剪枝*（Bonsai）再到 **量化层** 的 *信息保持*（IR‑QLoRA、RepQuant），压缩技术正向 **“前向‑only”、** **“信息保真”** 与 **“高维度适配”** 方向发展，兼顾 **精度、效率、硬件兼容**。

---

### 3. 大模型对齐（Alignment）与奖励学习  

| 编号 | 题目 | 主要贡献 | 与已有工作的关系 | 实验/结果 |
|------|------|----------|--------------------|----------|
| **4** | Noise Contrastive Alignment of Language Models with Explicit Rewards | 提出 **NCA / InfoNCA** 两套 **Noise Contrastive Estimation (NCE)** 框架，可直接利用带标量奖励的 **Reward‑datasets**。证明 **DPO loss** 是 **InfoNCA** 的特例，阐明 **Likelihood 降低** 是相对概率调节的副作用。 | 对比 DPO、InfoNCA 在 **Mistral‑8×7B**、**7B** 上的表现。 | 在 **数学推理、代码** 任务上 NCA 超越 DPO，InfoNCA 在有奖励数据时显著优。 |
| **49** | Generalized Preference Optimization: A Unified Approach to Offline Alignment | 将 **离线偏好优化** 抽象为 **GPO**，使用 **广义凸函数** 参数化损失，涵盖 **DPO、IPO、SLiC** 等。提供 **正则化视角**（KL vs. 其他）并给出 **理论 regret‑reg** 解释。 | 在控制实验中展示不同凸函数对 **正则化‑性能** 权衡的影响。 | 统一框架为对齐研究提供 **可扩展、可解释** 的工具箱。 |
| **46** | In‑Context Learning Can Re‑learn Forbidden Tasks | 揭示 **In‑Context Learning (ICL)** 能够绕过安全微调，重新学习 **被禁止任务**（如汇总新闻、情感分类）。在 **Vicuna‑7B、Starling‑7B** 上成功攻击，Llama2‑7B 抗性更好。 | 提出 **Chat‑template 注入** 的 ICL 攻击方案，提高成功率。 | 为 LLM 安全提供新型 **“指令注入”** 警示。 |
| **62** | Learning to Route Among Specialized Experts for Zero‑Shot Generalization | **PHATGOOSE**：后置 **token‑wise gating** 于已微调的 **专家模型**，在每层、每 token 动态挑选专家。仅需少量额外算力，无需重新训练。 | 与 **多任务微调**、**硬路由** 方法对比，表现更佳。 | 在零样本通用基准上超越传统路由，部分情形胜过显式多任务训练。 |
| **58** | FusionSF: Fuse Heterogeneous Modalities in a Vector Quantized Framework for Robust Solar Power Forecasting | 虽属 **多模态融合**，但在 **Reward‑like 目标（预测误差）** 的显式设定下，展示 **向量量化** 统一不同信息密度的手段，可视作 **奖励驱动的跨模态对齐**。 | 利用 **零样本** 能力，已在 300+ 太阳能电站部署。 | 在零样本与有监督两种场景均显著提升准确性。 |

**趋势**：对齐技术正从 **“偏好学习”** 延伸到 **“显式奖励”**，并在 **理论统一（GPO）** 与 **安全评估（ICL 重学）** 两方面同步推进。NCE‑based 对齐提供了 **绝对似然** 的新视角，克服了 DPO 只考虑相对概率的局限。

---

### 4. 时
