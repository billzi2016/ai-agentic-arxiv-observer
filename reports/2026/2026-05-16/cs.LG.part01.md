# 2026-05-16 · cs.LG · Part 1/1

> 论文数：57 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑05‑16 cs.LG 研究动态报告  

> **报告说明**  
> 本报告严格依据 57 篇论文的标题与摘要撰写，未进行任何捏造或推断。所有模型、数据集、方法名称均保留英文原词。报告分为 **热点方向、代表性工作、创新方法、值得关注的趋势** 四大板块，力求在科普层面使非专业读者也能把握每篇工作的核心贡献、技术要点、实验场景以及可能的影响。

---

## 一、热点方向概览  

| 序号 | 热点方向 | 涉及论文（标题） | 研究动机 / 关键问题 |
|------|----------|--------------------|----------------------|
| 1 | **大语言模型（LLM）安全、可控与隐私** | 4、48、30、25、15、43、44、45、41、40、24、53 | 如何在不牺牲性能的前提下，实现知识删除、拒绝、隐私泄漏防护、置信度校准、量化后保持可解释性和公平性。 |
| 2 | **LLM 高效推理与部署** | 5、44、38、39、45、26、23、41 | 手机/边缘设备的 DRAM 与 I/O 限制、KV‑Cache 大小、并行递归、动态光谱调节等导致的推理延迟与能耗问题。 |
| 3 | **强化学习（RL）与工具/多步推理** | 6、7、24、27、31、28、34、50 | 多步工具调用、稀疏奖励、策略鲁棒性、数据选择、难度自适应进化等在 LLM 推理、机器人与微流体导航中的应用。 |
| 4 | **跨模态、跨域与情感/教育任务** | 1、11、9、14、53、10、8、33、55 | 脑‑fMRI 与情感文本解码、学生协作满意度、跨域分子关系、情感层次化检索、图神经网络在教育/药物等多模态场景。 |
| 5 | **理论分析与结构学习** | 2、3、12、46、36、16、22、56、38、52 | 大上下文 Transformer 的统计极限、可微排列流、信息论驱动的图结构学习、投影头几何、KL‑方向与蒸馏、流匹配、扩散模型在流形上的收敛机制。 |
| 6 | **物理驱动时间序列与科学预测** | 8、17、19、37、56、20、47、41 | 非平稳时间序列、数字孪生血糖预测、极化率张量、机制学习、扩散模型在低维流形上、灾后 3D 点云分割。 |
| 7 | **自动化基准、工具链与平台** | 20、26、33、35、45、41、49 | 自动发现 SOTA、黑盒优化基准、AI 编码代理基准、HTTP 并发控制中间件、个人 AI 栈结构、稀有病诊断数据管道。 |

> **整体趋势**：2026 年 5 月的 cs.LG 论文表现出“**安全‑高效‑可解释‑物理先验**”四大驱动，并在理论与系统层面同步推进。下面对每个热点方向进行细分阐述。

---

## 二、代表性工作详细解读  

### 1. LLM 安全、可控与隐私  

| 编号 | 论文 | 核心贡献 | 方法要点 | 任务场景 / 实验 |
|------|------|----------|----------|-------------------|
| **4** | *Distinguishable Deletion* | 首次在潜在表示层面统一 **知识擦除（KD）** 与 **可区分拒绝（DR）**，提出 **D²** 框架。 | - 引入 **Energy Index** 量化知识存在度；<br>- **Energy‑based Unlearning Alignment (EUA)** 在训练时强制能量边界；<br>- 推理时用能量阈值实现可靠拒绝。 | 在多个 LLM 上对有害/敏感信息的删除与拒绝进行对比实验，EUA 在准确率、召回率及安全性上显著优于传统 KD 与 DR 方法。 |
| **48** | *ZeroUnlearn* | 将 **机器擦除** 看作 **模型编辑**，实现 **Few‑Shot** 知识删减。 | - 通过 **乘法参数更新** 与闭式解实现 **表示正交化**；<br>- 推导 **梯度‑基** 与 **闭式** 两种变体；<br>- 只需极少的示例即可定位并消除敏感记忆。 | 在公开的 LLM（如 LLaMA‑2）上对敏感句子进行“擦除”，保持原有任务性能的同时显著降低泄漏风险。 |
| **30** | *Privacy Policy Enforcement Guardrails for Data‑Sensitive RAG* | 针对 Retrieval‑Augmented Generation（RAG）系统的 **隐私泄漏**，构建 **双一类密度估计** 检测器。 | - 融合 **文本嵌入 + 1‑Class SVM/OCSVM**；<br>- 通过 **AB‑测试** 生成 3 种领域（医学、金融、法律）的合成数据；<br>- 引入 **校准的 abstain 区域** 处理 OOD 输入。 | 与传统 Gaussian Mixture、监督 MLP、LLM 判别器比较，T3+OCSVM 在 AUROC、误报率、毫秒级延迟上均有显著优势。 |
| **25** | *Ranking‑Aware Calibration (RAC)* | 对 **多模态 RL** 产生的策略进行 **置信度校准**，解决高置信错误问题。 | - **Ranking‑aware group loss**：同 prompt 中更好 rollout 应拥有更高置信度；<br>- **Clean‑Corrupted pairwise loss**：随视觉噪声退化置信度应下降；<br>- 与现有 **group‑RL** 兼容，无需额外标注。 | 在 Qwen2.5‑VL、InternVL‑3.5 等模型上，在 6 大多模态推理基准（干净/受损）中实现了 **准确率提升** 与 **校准误差降至最低**。 |
| **15** | *Confidence Geometry* | 仅凭 **token‑level 置信度轨迹** 即可区分推理正确与否。 | - 用 **低维投影**（PCA/UMAP）构建置信度几何；<br>- 通过 **Davies‑Bouldin 指数** 度量聚类分离度；<br>- 提出 **NeuralConf** 轻量评估器。 | 在 GSM8K、MATH、MMLU 三大推理数据集上，几何分离度与回答正确率的 AUC 高度相关，NeuralConf 能在固定预算下提升 *confidence‑weighted* 投票的最终得分。 |
| **43** | *Counterfactual‑Faithful Quantization (CFQ)* | 量化后 **保持算法反事实可追溯性**，解决低比特部署下的“recourse 失效”。 | - 引入 **Validity Drop (VD)** 与 **Counterfactual Recourse Gap (CRG)** 两项指标；<br>- 在 quantizer 参数与位宽分配上加入 **反事实约束**；<br>- 通过 **margin‑based** 分析证明确保跨阈值的反事实保持。 | 在 Adult、German Credit、COMPAS 三个信用/公平数据集上，CFQ 在相同位宽下显著降低 VD 与 CRG，而准确率几乎不变。 |
| **44** | *TriAxialKV* | **三轴 KV‑Cache 量化**，为 **Agentic LLM 推理**（多模态、长上下文、工具调用）提供 4.5× 缓存压缩与 30% 吞吐提升。 | - 为每个 token 打 **triaxial tag**（时间、模态、语义角色），学习 **敏感度校准**；<br>- 在 **INT2/INT4** 混合精度下进行 **预算约束** 的位宽分配；<br>- 实现 **Triton 软硬件融合解码**。 | 在 Qwen3‑VL‑32B‑Thinking 执行 OSWorld 任务时，保持与 SGLang‑BF16 相同的回答质量，同时实现显著的内存和速率优势。 |
| **45** | *OpenJarvis* | **个人 AI 栈** 的模块化拆解，提供 **本地‑云协同** 的规格搜索机制。 | - 将系统划分为 **Intelligence、Engine、Agents、Tools & Memory、Learning** 五大可独立调优模块；<br>- 通过 **LLM‑guided spec search** 在本地+云之间迭代改进；<br>- 只在推理阶段运行本地模型。 | 在 PinchBench、GAIA 等 8 项个人 AI 基准上，本地‑云协同的 spec 与云端最强基准相差 ≤ 3.2 pp，且降低 800× API 成本、4× 推理时延。 |

### 2. LLM 高效推理与部署  

| 编号 | 论文 | 关键创新 | 具体实现 | 实验效果 |
|------|------|----------|----------|----------|
| **5** | *Lever* | **Speculative Decoding + Flash‑Backed模型** 在手机端实现 2.93× 延迟缩减。 | - **Draft‑Model 树形 token 生成**（I/O、计算感知的 gain‑cost 优化）；<br>- **Verification‑Stage 早退预测** 剪枝低价值分支；<br>- **CPU‑NPU 协同映射** 实现硬件资源最大化。 | 在 6 部智能手机（Snapdragon 系列）上，对 LLaMA‑7B、Mistral‑7B 等模型进行基准，显著优于传统 flash‑offload 与服务器级 speculative 解码。 |
| **44** | 同上 | **TriAxialKV** 已在 LLM 推理层面实现 KV‑Cache 的细粒度压缩。 |
| **38** | *Parallel Recursive LSTM (PR‑LSTM)* | 将 **递归非线性状态组合** 替代线性左‑右递归，实现 **对数深度** 的并行化。 | - 将 token 初始映射为独立隐状态；<br>- 通过 **Gated Composition Block** 在平衡二叉树上递归合并；<br>- 采用 **parallel scan** 调度。 | 在 Formal‑Language 基准（Dyck、Copy 等）上，PR‑LSTM 能在更长序列上保持低误差，且计算复杂度从 O(L) 降至 O(log L)。 |
| **39** | *DynMuon* | **动态光谱调节**（p 从正到负）提升 Muon（极化更新）优化效率。 | - 基于 **局部曲率、噪声、训练阶段** 自动调节 p；<br>- 正 p 早期放大高曲率方向，负 p 后期强化低曲率。 | 在 多模型/多架构（Transformer、ViT）上实验，收敛至相同目标损失所需步数下降 10.6‑26.5%。 |
| **23** | *Extending Pretrained 10‑Second ECG Foundation Models to Longer Horizons* | **轻量 Plug‑in** 实现 ECG 长序列处理，无需重新预训练 backbone。 | - **结构兼容** 的序列切片 + **语义感知** 的时间聚合模块；<br>- 参数量仅数万，保持 backbone 不变。 | 在 多个长时长 ECG 任务（心律失常、心肌梗死）上，显著优于滑窗/池化基线，且参数开销极低。 |
| **26** | *BoLT* | 为 **LLM 优化任务** 构建 **黑盒优化基准**，提供真实的高维、多目标、噪声数据。 | - 通过 **轻量 surrogate**（基于数千次真实 LLM 实验）模拟真实耗时；<br>- 包含 **多保真度、多目标** 设定。 | 在 BO/BBO 方法评估中，部分 **Gaussian Process‑BO** 显著领先，揭示当前 BBO 方法在 LLM 场景的不足。 |
| **41** | *The Geometry of Projection Heads* | 通过 **Riemannian 度量视角** 解释
