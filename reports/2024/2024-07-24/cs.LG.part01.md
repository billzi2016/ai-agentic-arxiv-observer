# 2024-07-24 · cs.LG · Part 1/1

> 论文数：59 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑07‑24  cs.LG 每日研究动态报告  
（共 59 篇论文，按主题归类、核心贡献、方法要点、实验场景、值得关注的趋势撰写）

---

## Ⅰ. 热点方向概览  

| 方向 | 代表性论文 | 主要驱动因素 |
|------|------------|--------------|
| **跨域 / 持续适应** | 1、18、14、6、19、31 | ① **跨域策略**（多域行为克隆 + MMD）<br>② **无监督/持续域适应**（Continual Batch‑Norm、Curriculum Negative Mining）<br>③ **参数高效持续学习**（NTK‑CL） |
| **大模型高效微调 & 低精度训练** | 10、33、42、44、11、30 | ① **量化‑LoRA**（Q‑BLoRA、QA‑BLoRA）<br>② **尺度传播**（Scalify）<br>③ **单位‑最大更新参数化**（u‑μP）<br>④ **联邦分割微调**（SFPrompt） |
| **图神经网络·时空图学习** | 5、14、32、29、31 | ① **连续时间动态图**（CorDGT）<br>② **负样本课程学习**（CurNM）<br>③ **全局置信度注意力**（GCD‑GNN）<br>④ **时空位置编码**（Correlated ST‑PE） |
| **时间序列/时序建模** | 15、29、5、13、2、40 | ① **非对比学习**（DEAPS）<br>② **低秩适配**（C‑LoRA）<br>③ **多变量 RBF 插值**（MIM‑RBFNN / MIRNN‑CF） |
| **优化 & 梯度正则化** | 3、8、27、58 | ① **自适应梯度正则化**（AGR）<br>② **稀疏张量 PCA**（STPCA）<br>③ **光谱‑多阶段网络**（Spectrum‑Informed Multistage NN） |
| **可解释/安全/公平** | 24、23、37、39、41、36、44 | ① **医学 XAI**（IT‑SHAP）<br>② **鲁棒 Hawkes**（RDHP）<br>③ **水印 vs 会员推断**<br>④ **异常检测视角去偏** |
| **科学机器学习 / PDE 求解** | 25、27、48、49、57、56 | ① **DeepONet 逆算**（EIT）<br>② **谱‑多阶段 NN**（双精度逼近）<br>③ **物理‑感知 KAN**（PIKAN）<br>④ **低维预训练**（PreLowD） |
| **强化学习与控制** | 20、28、43、31、20 | ① **自行车路径‑稳定**<br>② **连续‑时间 LQ 低 regret**<br>③ **多目标 RL Pareto** |
| **新数据集 & 任务** | 2、40、41、46、45、54、55 | ① **GV‑Rep（基因变体）**<br>② **EuroCropsML（作物时序）**<br>③ **公平 LTR 隐蔽/推断**<br>④ **神经 sPOD**（运输分离） |
| **基础设施 & 库** | 11、38、45、51、33 | ① **Gymnasium（RL 标准接口）**<br>② **Nerva（稀疏 C++ 库）**<br>③ **SAfEPaTh（CNN 加速器功耗/热估计）** |

> **整体趋势**：  
> 1. **从“大模型–大算力”向“高效算子–低精度”转移**，量化 + LoRA、尺度传播、FP8 训练成为热点。  
> 2. **跨域/持续适应** 越来越多地结合 **对抗/对齐正则**（MMD、CBN）或 **课程学习**（CurNM），以解决数据分布漂移。  
> 3. **时空图与高阶近邻建模** 进入工业级大规模数据（交通、金融、医学），关注 **负样本质量** 与 **全局置信度**。  
> 4. **可解释/安全** 与 **公平** 严格对接法规需求：水印、XAI、异常检测、隐蔽属性推断等方法相继出现。  
> 5. **科学机器学习** 正在突破传统 “神经网络‑偏差” 的瓶颈，利用 **谱‑信息**、**低维预训练**、**DeepONet** 等手段实现 **双精度** 或 **跨尺度** 预测。

---

## Ⅱ. 代表性工作详细拆解  

### 1. 跨域 & 持续适应  

| 编号 | 标题 | 方法亮点 | 关键实验/结果 | 适用场景 |
|------|------|----------|--------------|----------|
| **1** | Cross‑Domain Policy Transfer by Representation Alignment via Multi‑Domain Behavioral Cloning | ① **共享潜在空间** + **多域行为克隆**；② **MMD** 正则而非对抗判别；③ 只训练 **单一多域策略** | 在 **形态** 与 **视角** 跨域机器人任务上显著超越 domain‑translation 基线；消融显示 MMD > 对抗匹配 | 机器人/自动驾驶的 **零样本迁移** |
| **6** | On the Parameter Identifiability of Partially Observed Linear Causal Models | 给出 **三类不可辨性**；提供 **图形充分/必要条件**；提出 **基于似然的估计** 解决 latent 方差不可辨 | 在合成和真实因果数据上验证理论，可在 **有限样本** 中恢复全部系数 | 因果推断、系统辨识 |
| **14** | Curriculum Negative Mining For Temporal Networks | **负样本池** 动态平衡 **随机/历史/硬负**；**时间感知负采样** 捕捉 “正向迁移” | 在 12 数据集 + 3 TGNN 框架上提升 5‑15%；鲁棒性实验表明对正向稀疏/正向漂移尤佳 | 动态社交、电子商务 **时序图** |
| **18** | EverAdapt: Continuous Adaptation for Dynamic Machine Fault Diagnosis Environments | **Continual Batch Normalization (CBN)** 记忆 source 统计；**类条件对齐** + **样本回放** | 在真实工业故障数据上保持 **0.9+** 精度，同时避免灾难遗忘 | 生产线、工业 IoT 故障诊断 |
| **19** | Parameter‑Efficient Fine‑Tuning for Continual Learning: A Neural Tangent Kernel Perspective | 用 **NTK** 分析 PEFT‑CL 泛化缺口；提出 **NTK‑CL**（特征三倍化、任务正交约束） | 在 CL 基准上 **+10%** 以上准确率；理论上证明 **generalisation gap** 缩小 3 倍 | 大模型持续学习、LLM 多任务微调 |
| **31** | MoveLight: Enhancing Traffic Signal Control through Movement‑Centric Deep Reinforcement Learning | **Lane‑level控制** + **FRAP**（Fast Reinforcement Adaptive Planning） | 在 Cologne / Hangzhou 实际流量数据上 **拥堵时间下降 20%**，队列长度下降 15% | 城市交通信号优化 |

#### 趋势解读  
- **从单一对齐到多维对齐**：MMD、CBN、Curriculum Negative Mining 共同展示 **“对齐+记忆”** 的设计思路。  
- **理论与实现并重**：6 与 19 分别提供 **可辨性理论** 与 **NTK 视角**，为跨域/持续学习提供了 **可解释的优化框架**。  
- **从离线到实时**：EverAdapt 与 MoveLight 将 **在线适配** 与 **实时控制** 紧密结合，预示跨域适应将在 **边缘/嵌入式** 场景落地。

---

### 2. 大模型高效微调 & 低精度训练  

| 编号 | 标题 | 核心贡献 | 关键实验 |
|------|------|----------|----------|
| **10** | Accurate and Efficient Fine‑Tuning of Quantized Large Language Models Through Optimal Balance | ① 揭示 **LoRA 输入/输出不匹配** 导致 under‑fitting；② **Q‑BLoRA**：简化 LoRA IO、提升 rank；③ **QA‑BLoRA**：量化感知 + 参数合并 | 在 Llama‑2 / Bloom 系列上 **保持 99%** 原始精度；低精度部署提升 **2×‑3×** 推理速度 |
| **33** | Scalify: scale propagation for efficient low‑precision LLM training | 将 **标量传播** 泛化为 **计算图层级**；支持 **float8** 矩阵乘、梯度、float16 optimizer state | 在 GPT‑3‑like 模型上实现 **float8** 训练，性能损失 < 0.2% |
| **42** | u‑μP: The Unit‑Scaled Maximal Update Parametrization | 结合 **μ‑P** 与 **Unit Scaling**，默认激活/梯度尺度 = 1，适配 **FP8** | 与 μ‑P 相比 **收敛更快**，在 FP8 训练中 **零调参** |
| **44** | SFPrompt: Communication‑Efficient Split Federated Fine‑Tuning for Large Pre‑Trained Models over Resource‑Limited Devices | **分割学习** + **软提示**；**数据修剪** + **本地 loss 更新** 降通信 **53%**，本地计算 **0.46%** | 在 GLUE、SQuAD 上几乎匹配全模型联邦微调 |
| **11** | Gymnasium: A Standard Interface for Reinforcement Learning Environments | **统一 API**、**自动化 reproducibility**、**丰富环境集合** | 通过 **CI 测试** 保证跨库兼容性，已被多篇 RL 论文采用 |
| **30** | A Novel Two‑Step Fine‑Tuning Pipeline for Cold‑Start Active Learning in Text Classification Tasks | **DoTCAL**：先用 **MLM** 做无标签领域适配，后用 **AL** 选标签微调 | 在 8 个文本分类基准上 **Macro‑F1 提升 33%**，标注成本减半 |

#### 趋势解读  
- **量化 + 低秩** 成为微调主流路径：Q‑BLoRA 与 QA‑BLoRA 展示了 **“低维适配 + 量化感知”** 的高效配合。  
- **硬件友好的参数化**（u‑μP、Scalify）为 **FP8/float8** 训练提供了 **开箱即用** 的方案，降低了参数搜索成本。  
- **联邦/隐私场景**：SFPrompt 把 **模型拆分** 与 **提示微调** 结合，摆脱全模型下载的高算力/通信壁垒，适配移动/边缘设备。  
- **平台标准化**（Gymnasium）继续强化 **实验复现**，对新出现的 RL 方法（如 MoveLight、Bicycle RL）提供统一基线。

---

### 3. 时空图与高阶邻接建模  

| 编号 | 标题 | 方法要点 | 数据/实验 |
|------|------|----------|-----------|
| **5** | Dynamic Graph Transformer with Correlated Spatial‑Temporal Positional Encoding | **Correlated ST‑PE**：参数无关的个人交互强度估计（Poisson 假设） + **CorDGT** Transformer | 7 小规模 + 2 大规模 CTDG 数据集，**显著优于** GAT、Temporal GNN |
| **14** | Curriculum Negative Mining | 已在跨域适应章节展开 | 同上 |
| **32** | Global Confidence Degree Based Graph Neural Network for Financial Fraud Detection | **GCD** 计算节点“典型度”，生成 **正/负注意力** | 两公开金融欺诈图，AUC 提升 3‑5% |
| **29** | Channel‑Aware Low‑Rank Adaptation in Time Series Forecasting | 将 **CI/CD** 并行，低秩适配 **C‑LoRA** 插件化 | 多种基线（Informer、Autoformer）上 **MAE / RMSE** 均下降 5‑12% |
| **31** | MoveLight (已在跨域章节出现) | 使用 **FRAP** 与 **lane‑level** 细粒度控制 | 同上 |

#### 趋势解读  
- **高阶时空关系的显式建模**（CorDGT、GCD‑GNN）正取代仅靠 **时间卷积/注意力** 的浅层方法。  
- **负样本质量** 与 **全局置信度** 成为提升 **稀疏图** 表示的关键技巧。  
- **可插拔低秩适配**（C‑LoRA）在 **多通道时间序列** 中表现出 **参数高效 + 迁移** 的双重优势。

---

### 4. 时间序列、时序学习与非对比自监督  

| 编号 | 标题 | 创新点 | 实验 |
|------|------|--------|------|
| **15** | Contrastive Learning Is Not Optimal for Quasiperiodic Time Series | 提出 **DEAPS**（非对比） + **Gradual Loss** 捕捉全记录变化 | 在 ECG 等准周期数据上 **+10%** F1，相比 SimCLR、TS‑2‑Vec |
| **29** | Channel‑Aware Low‑Rank Adaptation | 同上 | 同上 |
| **13** | Time Series Imputation with Multivariate Radial Basis Function Neural Network | **MIM‑RBFNN** 利用局部时间戳连续函数；扩展 **MIRNN‑CF** 用序列生成的连续函数 | 在两真实缺失模式数据集上 MAE 改进 12% |
| **2** | GV‑Rep: A Large‑Scale Dataset for Genetic Variant Representation Learning | **7M** 变体记录 + 17 k 基因敲除实验，为 **深度基因表征** 提供统一 benchmark | 对多种 GFMs 进行评估，表现远低于上限，突显提升空间 |

#### 趋势解读  
- **非对比自监督** 正在为 **准周期/医学** 序列提供更佳的表征学习路径。  
- **插值/稀疏基函数**（RBFNN）在 **缺失值插补** 场景表现出 **局部连续性** 的优势。  
- **大规模专业数据集**（GV‑Rep、EuroCropsML）为 **跨领域表征学习** 提供了新量级的实验平台。

---

### 5. 优化技术与梯度正则化  

| 编号 | 标题 | 方法概述 | 重要发现 |
|------|------|----------|----------|
| **3** | Adaptive Gradient Regularization (AGR) | **Sum‑Normalization** 作为系数，动态正则化梯度方向，等价于 **自适应梯度裁剪** | 在 ImageNet、CIFAR‑10
