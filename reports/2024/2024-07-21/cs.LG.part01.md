# 2024-07-21 · cs.LG · Part 1/1

> 论文数：23 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑07‑21 cs.LG 当日研究动态报告  
（共 23 篇论文）

---

## Ⅰ. 当日热点方向概览  

| 方向 | 关键议题 | 代表性论文 (编号) |
|------|----------|-------------------|
| **模型安全与后门攻击** | 语音/视觉/强化学习系统的后门植入、检测与红队评估 | 1、3、8、9 |
| **弱监督与可解释约束学习** | 部分标签学习 (Partial‑Label Learning)、层次多标签约束的自动发现 | 2、11 |
| **强化学习在高风险控制任务中的创新** | 火箭着陆、硬件容错、策略蒸馏、离线层次RL | 5、7、16、20 |
| **多模态/跨域鲁棒性** | 对抗式数据增强、时间序列领域的对抗扰动、图结构 OOD、跨域学习率调度 | 10、12、18、19 |
| **高效神经算子与编译** | 程序到神经网络的直接编译、DeepONet 线性扩展 | 4、23 |
| **多源信息融合 & 不确定性** | 多保真学习 (Multi‑fidelity)、联邦学习中的公平‑隐私‑效用三角、能量模型新训练框架 | 6、13、15 |
| **时间序列预测与解释** | 金融时间序列、影响函数贡献估计、时序模型在医学/工业中的应用 | 14、17、22 |
| **图神经网络理论分析** | 邻域聚合的统计信号处理视角、必要/充分子图提取 | 21、18 |

> **总体趋势**：  
> 1. **安全‑可解释并重**——从 LLM、VLM 到 RL，都在系统层面构建红队框架或检测机制，强调“可验证性”。  
> 2. **弱监督向可解释约束迁移**——通过错误检测规则或不对称共训练，让模型在缺乏完整标注的情况下仍能学习可靠的约束。  
> 3. **强化学习从模拟走向硬件**——利用引导政策、策略蒸馏、硬件容错等手段，使 RL 在真实系统（火箭、机器人）中达到实用水平。  
> 4. **跨模态/跨域鲁棒性提升**——对抗式数据增强、学习率调度新范式、图 OOD 方法共同推动模型在分布漂移条件下的稳健性。  
> 5. **算子学习与编译的高效化**——通过神经代理编译、可分离 DeepONet 等技术，显著降低高维 PDE 求解的计算开销。

下面分章节对每篇论文进行详细解读。

---

## Ⅱ. 代表性工作与核心贡献  

### 1. 模型安全与后门攻击  

| 编号 | 题目 | 核心贡献 | 方法特点 | 任务/实验 |
|------|------|----------|----------|-----------|
| **[1]** | *Trading Devil Final: Backdoor attack via Stock market and Bayesian Optimization* | 首次将**股票市场模型**与**贝叶斯优化**相结合，构造基于**声学数据投毒**的后门攻击 **MarketBackFinal 2.0**，针对依赖 LLM 的语音‑Transformer 系统展示潜在漏洞。 | - 使用股票行情预测模型生成“诱导”激励信号；<br>- 通过贝叶斯优化在高维声学特征空间搜寻最小可感知的投毒点。 | 在公开的语音识别基准上（如 LibriSpeech）演示攻击成功率显著提升，说明现有防御对跨模态（金融‑语音）后门缺乏感知。 |
| **[3]** | *Arondight: Red Teaming Large Vision Language Models with Auto‑generated Multi‑modal Jailbreak Prompts* | 建立**VLM 红队框架**Arondight，自动生成**视觉 + 文本**双模 jailbreak 提示；使用 RL agent 引入**熵奖励**和**新颖性奖励**提升攻击多样性。 | - 红队 VLM 负责生成视觉扰动图像；<br>- 红队 LLM 在 RL 引导下生成文本；<br>- 统计攻击成功率（平均 84.5 %）对 10 个最前沿 VLM（包括 GPT‑4）进行评估。 | 同时评估 **有毒图像生成**与 **跨模态对齐失效**，并提供安全等级划分和加固建议。 |
| **[8]** | *Adversarial Circuit Evaluation* | 对已有的**神经网络电路**（IOI、greater‑than、docstring）进行**对抗式评估**：通过最大化 KL 散度的输入寻找电路与全模型最不相符的情形。 | - 使用**重抽样消融**测算电路输出；<br>- 计算 KL 散度并挑选最差样本进行分析。 | 结果显示 IOI 与 docstring 电路在原始任务的**良性输入**上即出现显著偏差，提示当前电路解释在安全关键场景仍不可靠。 |
| **[9]** | *Mitigating Deep Reinforcement Learning Backdoors in the Neural Activation Space* | 提出**运行时后门检测**方法：在 DRL 策略网络的激活空间训练轻量分类器以识别**隐蔽触发器**（在 Atari Breakout 环境中实验）。 | - 统计激活向量分布差异；<br>- 使用二分类器区分“干净” vs “触发”状态；<br>- 与传统 **参数清洗** 方法对比，显示更高的召回率。 | 实验表明即便触发器视觉上与环境无差别，其激活模式仍可被捕获，开启**激活空间防御**的新方向。 |

**共性**：四篇均聚焦 **后门/安全漏洞**，从不同模态（语音、视觉、强化学习）和不同评估手段（红队、对抗电路、激活空间检测）展开，凸显 **跨模态安全评估体系**的迫切需求。

---

### 2. 弱监督与可解释约束学习  

| 编号 | 题目 | 核心贡献 | 方法特点 | 数据集/实验 |
|------|------|----------|----------|-------------|
| **[2]** | *AsyCo: An Asymmetric Dual‑task Co‑training Model for Partial‑label Learning* | 首创 **不对称双任务共训练** 框架：一个网络执行 **标签消歧任务**（自训练 PLL），另一网络接受 **噪声对偶相似标签**（监督学习），通过 **信息蒸馏** 与 **置信度细化** 抑制错误累计。 | - 两网络结构不同（disambiguation vs auxiliary）；<br>- 辅助网络利用从主网络得到的置信度构造的相似度图；<br>- 端到端训练，代码已公开。 | 在 **Uniform** 与 **Instance‑dependent** PLL 基准上（如 CIFAR‑10‑PLL、CUB‑PLL）显著提升准确率，尤其在噪声比例高达 70% 时仍保持稳健。 |
| **[11]** | *Error Detection and Constraint Recovery in Hierarchical Multi‑Label Classification without Prior Knowledge* | 通过 **错误检测规则 (EDR)** 学习可解释的错误模式，进而自动恢复层次标签约束，摆脱对先验约束的依赖。 | - 从错误样本中抽取规则（如 “当 A 不出现时 B 必须出现”）；<br>- 将规则回馈给 **神经符号模型** 形成约束；<br>- 支持噪声容忍和跨域迁移。 | 在公开的 **COCO‑MLC**、**ImageNet‑MLC** 以及新构建的 **军用车辆识别** 数据集上验证，可将错误率降低约 15%，并成功恢复 80% 以上的隐式层次约束。 |

**共性**：两篇均致力于 **在弱标注或缺失约束的情形下**，通过 **自监督信息**（标签置信度、错误规则）构建 **可解释的约束**，为 Neu­ro‑symbolic 系统提供了更自动化的约束生成途径。

---

### 3. 强化学习在高风险控制任务中的创新  

| 编号 | 题目 | 核心贡献 | 方法特点 | 任务/实验 |
|------|------|----------|----------|-----------|
| **[5]** | *Rocket Landing Control with Random Annealing Jump Start Reinforcement Learning* | 提出 **Random Annealing Jump Start (RAJS)**：利用已有的引导控制器 (guide policy) 在每个回合的前段进行“跳启动”，随后交给探索策略完成剩余阶段，显著提升火箭着陆成功率。 | - **Guide horizon** 随机采样并随训练进度 **退火**；<br>- 结合 **级联跳启动**、奖励平滑、终止条件改进；<br>- 硬件‑in‑the‑Loop 实验验证实时性。 | 在高保真火箭模型上成功率从 8% → 97%；在真实硬件测试（仿真平台）中实现 0.05 s 响应。 |
| **[7]** | *Proximal Policy Distillation* | 将 **学生‑驱动蒸馏** 与 **PPO** 融合，形成 **Proximal Policy Distillation (PPD)**，在蒸馏过程中保留学生采集的额外奖励，提升样本效率并增强对不完美示范的鲁棒性。 | - 学生策略在蒸馏阶段继续交互收集奖励；<br>- 采用 PPO 的 **clipping** 机制防止策略剧烈偏移；<br>- 开源库 **sb3‑distill** 支持多种网络规模。 | 在 **ATARI、Mujoco、Procgen** 任务上，对比 **student‑distill / teacher‑distill**，PPD 在相同样本量下提升 5‑12% 的最终得分。 |
| **[16]** | *Temporal Abstraction in Reinforcement Learning with Offline Data* | 首次在 **离线数据** 条件下学习 **层次选项（options）**，解决分布不匹配问题，实现 **离线层次 RL**。 | - 通过 **逆向强化学习** 从离线轨迹中抽取潜在子行为；<br>- 使用 **策略正则化** 抑制对未知行为的过度依赖；<br>- 在 **MuJoCo** 以及 **机器人抓取** 环境中验证。 | 在无在线交互的情况下，达到与在线层次 RL 相当的累计回报，且在 **目标条件迁移** 场景下保持 90% 以上性能。 |
| **[20]** | *Enhancing Hardware Fault Tolerance in Machines with Reinforcement Learning Policy Gradient Algorithms* | 探索 **PPO** 与 **SAC** 两种先进策略梯度算法在 **硬件故障容错** 场景中的适配性，提出 **continual‑learning** 迁移方案。 | - 对 **Ant‑v2** 与 **FetchReach‑v1** 环境注入 6 种硬件故障（关节卡滞、传感器噪声等）；<br>- 对比 **保持知识** 与 **抛弃知识** 两种迁移方式。 | PPO 在保留知识时最快适应（数分钟内恢复 >80% 绩效），SAC 在完全抛弃旧策略后表现最稳健。实验显示 RL 可实现 **快速、自动的故障恢复**。 |

**共性**：四篇均围绕 **真实控制系统的安全/可靠** 需求展开——从 **引导政策**、**蒸馏奖励**、**离线层次学习** 到 **硬件容错**，展示 **RL 从模拟走向实际工程** 的关键技术突破。

---

### 4. 多模态/跨域鲁棒性  

| 编号 | 题目 | 核心贡献 | 方法/技术细节 | 实验/评估 |
|------|------|----------|----------------|-----------|
| **[10]** | *TADA: Temporal Adversarial Data Augmentation for Time Series Data* | 为时间序列引入 **时间扭曲 (time warping)** 的对抗式数据增强，克服传统 ADA 只在幅值空间操作的局限。 | - 利用 **频域相位‑时域位移对应关系** 将非可微的时间扭曲转化为可微的相位调制；<br>- 与标准 ADA 共同训练形成更丰富的分布迁移。 | 在 **UCR**、**PhysioNet** 等基准上提升 2‑4% 的领域泛化准确率；可视化显示 TADA 产生的分布与真实时序漂移更为吻合。 |
| **[12]** | *HyperbolicLR: Epoch insensitive learning rate scheduler* | 提出 **HyperbolicLR** 与 **ExpHyperbolicLR** 两种基于双曲线收敛特性的学习率调度器，显著降低 **epoch 敏感** 带来的性能波动。 | - 通过 **超参数在少量 epoch 上预调**，固定后在任意 epoch 数下保持平滑衰减；<br>- 对比 **Cosine、Step、Linear** 调度器，在 **CIFAR‑10、ETT‑time series、PDE‑operator** 等任务上表现更稳。 | 在相同计算预算下，平均提升 1.2‑2.0% 的验证精度，且在 **训练时间受限** 场景中优势尤为明显。 |
| **[18]** | *Unifying Invariant and Variant Features for Graph Out‑of‑Distribution via Probability of Necessity and Sufficiency* | 引入 **PNS (Probability of Necessity and Sufficiency)** 作为理论工具，分别抽取 **必要且充分的子图**（不变）和 **域特异子图**（可变），并以**ensemble** 方式提升 OOD 泛化。 | - 对 **图生成过程** 建模，最小化上界得到不变子图；<br>- 将 **不变子图分类器** 与 **变域子图分类器** 线性组合；<br>- 实现 **SNIGL** 框架。 | 在 **OGB‑MolPCBA、TUDataset、ZINC** 等六个公开基准上显著超越 SOTA（平均提升 3‑5%），特别是在 **结构噪声** 严重的目标域。 |
| **[19]** | *Conformal Predictions under Markovian Data* | 对 **Markov 序列** 情形下的 **split Conformal Prediction** 进行理论分析，给出 **覆盖误差** 与 **混合时间** 的上界；提出 **K‑split CP** 通过**稀疏校准**降低相关性影响。 | - 证明误差上界为 \(\sqrt{t_{\text{mix}}\ln(n)/n}\)；<br>- K‑split CP 将校准集稀疏化，覆盖差距降至 \(\tfrac{t_{\text{mix}}}{n\ln(n)}\)。 | 在合成马尔可夫链、**金融时间序列** 以及 **温度传感器** 实际数据上验证，预测
