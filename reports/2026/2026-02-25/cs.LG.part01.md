# 2026-02-25 · cs.LG · Part 1/1

> 论文数：97 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑02‑25 cs.LG 每日研究动态报告**  
（共 97 篇论文，全文基于标题+摘要，未进行任何推断或捏造）

---

## 一、热点方向概览  

| 方向 | 关键问题 | 代表性工作 | 近期趋势 |
|------|----------|------------|----------|
| **高效/低算力训练** | 如何在数据稀缺、实时或边缘环境下保持模型性能？ | ① **Fixed‑Pole RNN**（[1]）<br>② **Muon+**（[11]）<br>③ **Excitation**（[32]）<br>④ **SigmaQuant**（[51]）<br>⑤ **Compact Circulant Layers**（[42]） | ① 固定动态（如 ESN、固定‑pole RNN）代替端到端学习<br>② 通过额外的规范化/正交化提升已有 optimizer 的收敛速度<br>③ 针对稀疏 / MoE 结构的专用更新规则<br>④ 在硬件感知约束下的层级异构量化 |
| **大模型后训练与对齐** | RLHF、RL‑based 微调、策略适配的鲁棒性与可解释性 | ① **GradAlign**（[7]）<br>② **Strategic Risk Aversion**（[10]）<br>③ **RLHF Generalisation Theory**（[30]）<br>④ **Provable OPD for Safe RLHF**（[52]）<br>⑤ **Duel‑Evolve**（[16]） | ① 使用梯度对齐实现自适应 curriculum<br>② 引入“战略风险规避”概念提升协作策略的通用性<br>③ 从理论层面给出 reward‑shift 与 KL‑clipping 对泛化的影响<br>④ 通过贝叶斯后验或演化方式实现**无需外部 reward**的测试时优化 |
| **多模态‑离散扩散模型** | 跨模态统一建模、Scaling Law、采样效率 | ① **Tri‑Modal Masked Diffusion**（[6]）<br>② **DocDjinn**（[33]）<br>③ **OmniZip**（[71]）<br>④ **WaterVIB**（[9]） | ① 从单模到三模的完整预训练，系统化分析 scaling law 与 batch‑size 再参数化<br>② 结合 VLM + 手写 diffusion，生成高质量注释文档<br>③ 同时支持图像、文本、音频、表格、基因序列的无损压缩 |
| **科学机器学习 / 逆问题** | 高维物理状态的后验采样、跨尺度仿真、可解释 PDE 求解 | ① **D‑Flow SGLD**（[5]）<br>② **ABM‑UDE**（[17]）<br>③ **Gaussian Particle Representation**（[14]）<br>④ **Critical Heat Flux UQ**（[26]）<br>⑤ **Physics‑Informed KAN**（[46]） | ① “训练‑无关”条件生成 + source‑space SGLD<br>② 将 Agent‑Based 模型蒸馏为 UDE 以实现秒级预测<br>③ 通过 Gaussian basis实现网格‑不相关、近线性复杂度的 PDE 算子 |
| **时间序列与不规则采样** | 处理不规则时间戳、跨尺度依赖、多模态因果信息 | ① **ReIMTS**（[8]）<br>② **TiMi**（[25]）<br>③ **DualWeaver**（[47]）<br>④ **WaveSSM**（[60]）<br>⑤ **FORESEE**（[29]） | ① 递归分解避免重采样，保持原始时间戳信息<br>② 通过 LLM‑generated 文本因果推理引入外部因子<br>③ 使用对称 surrogate 让单变量 TSFMs 直接支撑多变量预测 |
| **结构化世界模型 & 几何先验** | 让模型内部具备可解释的转移结构、群论约束 | ① **Geometric Priors via VSA**（[4]）<br>② **Spherical Kernel Operator (SKO)**（[95]）<br>③ **GraphRiverCast**（[74]） | ① 通过 Fourier‑Holographic Reduced Representation（FHRR）实现复数向量的群结构<br>② 把“注意力”替换为球面核，直接在几何上逼近转移算子<br>③ 用拓扑感知的神经算子实现全球河流的 Cold‑Start 预测 |
| **模型稳健性 & 安全** | 对抗性弱点、概念漂移、信息泄露 | ① **Manifold of Failure**（[73]）<br>② **Self‑Incrimination**（[79]）<br>③ **CSI Watermark Attack**（[18]）<br>④ **Energy‑Constrained Representation Learning**（[75]） | ① 用 MAP‑Elites 绘制 LLM 行为吸引盆地<br>② 让模型主动报告潜在不当行为<br>③ LLM‑驱动的语义注入攻击突破语义水印的假设 |
| **可解释与公平** | Counterfactual 稀疏化、无偏学习、跨模态解释 | ① **xai‑cola**（[35]）<br>② **C²TC**（[27]）<br>③ **Fair‑PaperRec**（[89]）<br>④ **Sysurv**（[53]） | ① 通过后处理稀疏化 Counterfactual，削减冗余特征<br>② 训练‑免费、类‑自适应的 Tabular Condensation<br>③ 在学术评审阶段加入交叉属性公平正则 |
| **神经符号、规则与 JEPA** | 将离散符号规则软化为可微分能量 | ① **Neuro‑Symbolic JEPA**（[96]） | 将硬规则映射到能量约束，实现连续规则发现及生成 |

---

## 二、代表性工作细分（按照主题归类）

### 1. 高效/低算力训练  

| 论文 | 核心贡献 | 方法亮点 | 实验场景 |
|------|----------|----------|----------|
| **[1] When Learning Hurts: Fixed‑Pole RNN** | 通过固定循环极点（即不学习 recurrent poles）在数据‑稀缺、实时在线学习场景中实现更快、更稳收敛。 | - 解析证明学习极点导致高度非凸；<br>- 实证显示在复数数据上梯度下降出现长时间停滞。 | 对比可学习‑pole RNN 与 Echo State Network (ESN) 在实时任务上的性能与训练样本需求。 |
| **[11] MUON+** | 发现 Muon 正交化后会产生**后极化更新不平衡**，并提出只加一行归一化即可恢复平衡。 | - 细致的二阶块式下降分析；<br>- 插入一次“norm”操作，无额外状态。 | GPT 与 LLaMA 系列（60 M–7 B）在标准预训练设置下，训练/验证 perplexity 均得到显著提升。 |
| **[32] Excitation** | 为稀疏 MoE（Mixture‑of‑Experts）网络设计的“激励”更新规则，使高利用专家的梯度放大、低利用专家被抑制，解决 **结构混淆** 问题。 | - 基于 batch‑level expert utilization 动态调节学习率；<br>- 零额外参数、无额外 optimizer state。 | 多语言、视觉任务的 MoE 基线上，收敛速度提升且最终精度提升。 |
| **[51] SigmaQuant** | 在边缘设备上实现**硬件感知的层级异构量化**，不依赖全局搜索，直接根据目标硬件约束（内存/能耗/延迟）自适应分配位宽。 | - 采用层级重要性先验 + 多保真度搜索；<br>- 实时调整量化方案避免暴力遍历。 | 在常见 Edge DNN（ResNet、MobileNet）上对比 uniform‑quant 与自动化搜索的效果。 |
| **[42] Compact Circulant Layers** | 通过在频域直接建模卷积核（FFT‑diagonal），并在复数空间施加 **高斯先验 + 低秩+对角变分后验**，实现极致参数压缩与可证 Lipschitz 常数。 | - 频谱先验等价于 stationary GP kernel；<br>- 变分推断提供不确定性。 | 在 MNIST→Fashion‑MNIST、CIFAR‑10、Tiny‑ImageNet 上，参数数目大幅下降且保持或提升鲁棒性。 |
| **[30] Generalisation of RLHF under Reward Shift** | 给出 **Reward Shift** 与 **KL‑Clipping** 两大误差来源的显式上界，提供最优 KL‑clip 阈值与 prompt/rollout 预算分配的理论指导。 | - 使用概率论与采样误差分解；<br>- 对 Ornstein‑Uhlenbeck SGD 过程的特殊分析。 | 通过仿真验证在不同奖励漂移程度下的泛化误差趋势。 |
| **[52] Provable Last‑Iterate Convergence for Multi‑Objective Safe RLHF** | 在多目标安全约束下提出 **Optimistic Primal‑Dual (OPD)**，并证明 **最后一次迭代** 收敛（而非平均迭代）。 | - 预测式 primal/dual 更新；<br>- 逼近真实 saddle‑point 的误差受近似误差与模型偏差控制。 | 与传统 PPO‑based RLHF 对比，在安全约束下的对齐效果更稳定。 |

### 2. 多模态离散扩散模型  

| 论文 | 核心贡献 | 方法亮点 | 实验 |
|------|----------|----------|------|
| **[6] The Design Space of Tri‑Modal Masked Diffusion Models** | 首个从 **零开始** 预训练的 **文本‑图像‑音频** 三模态离散扩散模型，系统化分析 **Scaling Law、噪声调度、Batch‑size 重参数化**。 | - 引入 SDE‑based batch‑size 重参，使物理 batch 与逻辑 batch 解耦；<br>- 3B 参数、6.4 T token 规模的首次公开训练。 | 在文本生成、text‑to‑image、text‑to‑speech 三项任务上达到强竞争表现。 |
| **[33] DocDjinn** | 用 Vision‑Language Model (VLM) + 手写 diffusion 生成 **可控、隐私安全的合成文档**，仅 100 条真实样本即可达到 87% 的完整数据集性能。 | - 基于聚类的 seed 选取 + 参数化采样；<br>- 手写 diffusion 增强文档视觉真实性。 | 在 11 项信息抽取、文档分类等基准上，性能接近使用全量真实标注的数据。 |
| **[71] OmniZip** | 首个 **统一、轻量、无损** 多模态压缩框架，兼容图像/文本/语音/触觉/表格/基因序列等六大模态。 | - **Modality‑unified tokenizer** 将所有原始数据映射为统一 token 序列；<br>- **Modality‑routing** 机制实现跨模态上下文建模。 | 在 CLIC‑M、Touch‑and‑Go、enwik9、LibriSpeech、WikiSQL 各模态上压缩率均显著优于 gzip。 |
| **[9] WaterVIB** | 通过 **Variational Information Bottleneck** 重定义 watermark 编码器，使之仅学习 **最小充分统计（Minimal Sufficient Statistic）**，从而对 **生成式 AIGC 重写** 具备强鲁棒性。 | - 信息瓶颈约束过滤高频纹理；<br>- 证明该约束是对抗分布漂移的必要条件。 | 实验显示在未知 diffusion‑based 编辑攻击下，WaterVIB 的零‑shot 抗攻击成功率领先现有方法。 |

### 3. 科学机器学习与逆问题  

| 论文 | 核心贡献 | 方法亮点 | 实验 |
|------|----------|----------|------|
| **[5] D‑Flow SGLD** | 在 **Flow Matching (FM)** 先验下，提出 **源空间 SGLD
