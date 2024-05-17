# 2024-05-13 · cs.LG · Part 1/1

> 论文数：67 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑05‑13 cs.LG 当日研究动态报告  

**数据来源**：本报告基于 arXiv 当天 (2024‑05‑13) cs.LG 类别下 67 篇论文的标题与摘要，严格遵循原文信息，未添加任何未出现的推断。  
**阅读对象**：机器学习研究者、工程师以及对 ML 前沿感兴趣的跨学科读者（不要求专业背景），报告在保持技术细节的同时做了科普化解释。  

---  

## 目 录
1. 热点概览  
2. 基座模型（Foundation / Large Language Model）的跨域应用  
3. 计算效率与可扩展训练技术  
4. 自监督、表征学习与多模态融合  
5. 强化学习、探索与安全优化  
6. 图结构、核方法与计数技术  
7. 时间序列、预测与异常检测的创新框架  
8. 隐私、攻击防御与贡献评估  
9. 领域专用预测模型（空气质量、流体、金融等）  
10. 自动机器学习（AutoML）与超参数重要性分析  
11. 多智能体协同学习与价值因式分解  
12. TinyML 与端侧在线学习  
13. 时空因果推断与空间干扰建模  
14. 新兴趋势与未来研究方向  

---  

## 1. 热点概览  

| 主题 | 代表性论文（编号） | 关键创新 | 主要应用/实验 |
|------|-------------------|----------|----------------|
| **Foundation Model 在细分行业的落地** | 4, 16, 31, 62, 67 | LLM 自解释、历史死亡原因编码、方程发现、酶设计、催化剂 LLM | 文本分类解释、医学编码、微分方程发现、蛋白结构生成、催化剂知识检索 |
| **高效训练 & 大模型并行** | 14, 26, 25, 36, 41, 58 | 模块化自适应训练 (MAT)、统一序列并行 (USP)、稀疏安全聚合 (CESAR)、任务信息局部化 (TALL‑masks) | 训练成本减半、长上下文 200k+、通信效率提升、模型压缩 8× |
| **自监督表征学习（表格、图像、医学）** | 2, 7, 11, 33, 57 | 基于 binning 的表格预任务、HONeYBEE 多模态肿瘤嵌入、增强图核、DirMixE 多专家、Galois 不变特征 | Tabular 分类、癌症生存预测、子图计数、长尾识别、分子属性回归 |
| **RL 探索机制与新奖励** | 8, 40, 41, 22, 24 | 基于自由能原理的 hidden‑state curiosity、GVFExplorer、约束 reSGLD、线性 MDP 汇总、双下降现象分析 | 迷宫导航、通用价值函数、受约束采样、理论解释 |
| **图/核方法与计数/采样** | 11, 33, 46, 57 | 图核计数子同构、DirMixE 多层次长尾、PAC 学习与图结构采样、轻量不变特征 | 计数复杂度、长尾鲁棒、样本复杂度、分子图学习 |
| **时间序列预测 & 异常检测** | 12, 28, 39, 30, 5 | RESTAD（Transformer+RBF）、DeepHYDRA（DBSCAN+深网）、Hyper‑Trees、CAGES 多保真 BO、OpenFOAM‑嵌入 DL | 多维监控、系统故障、ARIMA 参数学习、强化学习策略搜索 |
| **隐私攻击、贡献评估** | 17, 56, 42 | GLiRA 知识蒸馏攻击、Shapley 价值波动、样本选择偏差网络 | 图像分类、联邦学习奖励、医疗预测可靠性 |
| **端侧 TinyML 与联邦学习** | 18, 47, 60 | 在线元学习、Stable‑Diffusion 数据增广、能耗感知 MARL 双选 | 手写字符、音频关键字、AIoT 设备能耗 |
| **跨领域预测模型** | 1, 5, 6, 9, 15, 51, 52, 59, 61, 64 | 室内 PM2.5 预测、CFD 误差纠正、房价多头注意力、EHD 泵 KAN、个性化车道变更、船舶响应、战机轨迹、空间干扰因果、无线信道建模、肿瘤多组学生存 | 环境健康、流体力学、房地产、微流体、驾驶辅助、海事工程、空战仿真、气候因果、通信系统、癌症预后 |
| **AutoML 与少样本学习** | 22, 23, 24, 31, 48 | 多目标超参数重要性、低样本 AutoML vs 深度模型、双下降激活分析、方程发现 LLM、主动学习带区域查询 | 目标平衡、数据稀缺、模型容量、科学发现、标注成本 |

可以看到 **“大模型如何在资源受限或特定行业落地”** 与 **“提升训练/推理效率的系统层面方法”** 是本批次论文最集中的两大热点；其余主题虽数量较少，却在方法创新或应用深度上形成了明显的交叉与延伸。

---  

## 2. 基座模型（Foundation / Large Language Model）的跨域应用  

| 编号 | 题目 | 关键贡献 | 方法亮点 | 实验/评估 |
|------|------|----------|----------|-----------|
| 4 | *Can Language Models Explain Their Own Classification Behavior?* | 首次系统评估 LLM 能否用自然语言解释自身分类规则。构建 **ArticulateRules** 数据集（规则 + 文字解释）。对比 GPT‑3、GPT‑4、Finetuned 版本，发现 GPT‑4 在解释准确率上出现显著跳跃。 | 采用 few‑shot + finetune 双重评估，提供 “自解释” 基准。 | 7/10 规则被 GPT‑3 完全未能解释，GPT‑4 能解释 7 条。 |
| 16 | *Coding historical causes of death data with Large Language Models* | 探索 GPT‑3.5、GPT‑4、Llama 2 在 19 k 条 19‑世紀死亡记录上自动 ICD‑10 编码的可能性。 | 直接调用生成式 LLM 完成编码任务，对比传统机器学习上限 89% 准确率。 | GPT‑4 83% 正确，GPT‑3.5 69%，Llama 2 40%。 |
| 31 | *LLM4ED: Large Language Models for Automatic Equation Discovery* | 将 LLM 视为 **黑盒搜索器** 与 **进化算子**，在 ODE / PDE 数据上自动生成符合观测的数学方程。 | 两种交替策略：基于历史样本的自我改进、让 LLM 执行变异/交叉等演化操作。 | 在 323 条测试方程上超越 SOTA，提升 10.79%（结合约束的结合度）。 |
| 62 | *Generative Enzyme Design Guided by Functionally Important Sites and Small‑Molecule Substrates* | 首个跨功能族的 **EnzyGen**：使用注意力 + 邻域等变层，生成 **序列+3D 坐标**，并对接底物。 | 联合三种损失（序列、位置、酶‑底物相互作用），并在 3157 个酶族上训练的 **EnzyBench** 数据集。 | 在 323 测试族上提升 10.79%（同上），显示对底物亲和力的显著提升。 |
| 67 | *CataLM: Empowering Catalyst Design Through Large Language Models* | 首个专门针对 **电催化材料** 的 LLM，旨在实现 **人‑AI 协同** 的催化剂知识探索。 | 通过在开源 LLM 上微调，构建专属催化语料库。 | 实验展示在电催化任务中的潜在协助能力（未给出具体数值）。 |

**科普解读**  
- **自解释能力**：LLM 能否“说出”自己为何作出某个预测，是可解释 AI 的重要方向。实验显示，模型规模提升（GPT‑3 → GPT‑4）显著增强了自我解释的质量，但仍有不少规则难以解释。  
- **历史医学编码**：利用 LLM 直接将自然语言死因转换为标准 ICD‑10 编码，可大幅降低人工编码成本。不过在古老、词汇晦涩的记录上准确率仍不足，需要更细粒度微调。  
- **方程与酶设计**：LLM 已不再局限于文字生成，而能在 **科学发现**（微分方程、蛋白结构）中担任搜索或生成器，尤其在结合约束优化（如化学键合法）后表现出可用性。  

---  

## 3. 计算效率与可扩展训练技术  

| 编号 | 题目 | 方法核心 | 解决的瓶颈 | 实验效果 |
|------|------|----------|------------|----------|
| 14 | *Train Faster, Perform Better: Modular Adaptive Training in Over‑Parameterized Models* | 引入 **modular Neural Tangent Kernel (mNTK)**，度量每个子模块（如自注意力头）的可学习性 via 主特征值 λ_max。基于 λ_max 动态挑选需更新的模块，实现 **部分反向传播**。 | 训练成本高、冗余更新 | 训练时间约减半，精度优于基线。 |
| 26 | *USP: A Unified Sequence Parallelism Approach for Long Context Generative AI* | 将 **序列并行 (SP)** 与 **数据/张量/流水线并行** 融合，提供统一实现，兼容多种 Transformer 结构。对 LLAMA‑3‑8B 在 208k 长序列上实现 47% MFU。 | 长上下文训练显存/通信瓶颈 | 代码开源，显著提升大模型长序列吞吐。 |
| 25 | *Secure Aggregation Meets Sparsification in Decentralized Learning* | **CESAR**：兼容梯度稀疏化的安全聚合协议，确保掩码在不完整参数集合上仍可抵消。理论证明对诚实‑但‑好奇 adversary 稳健，支持 collusion 防护。 | 稀疏梯度导致的掩码不匹配 | 在 48 节点网络上 与 D‑PSGD 误差差距 <0.5%，通信开销 +11%。 |
| 36 | *Localizing Task Information for Improved Model Merging and Compression* | **TALL‑masks** 通过任务向量定位每个任务使用的权重子集；提出 **Consensus Merging** 去除“自私/灾难”权重，提升合并后模型的性能与压缩率。 | 多任务模型合并导致的性能跌落 | 将 57 GB 存储压缩至 8.2 GB，保留 99.7% 单任务精度。 |
| 41 | *Constrained Exploration via Reflected Replica Exchange Stochastic Gradient Langevin Dynamics* | 在 **reSGLD** 基础上加入 **反射边界**，在有约束的非凸采样空间内提升混合速率（二次渐进）。 | 高温链在尾部陷入停滞 | 在受约束多模态分布与物理系统辨识任务上实验验证加速。 |
| 58 | *Conformalized Physics‑Informed Neural Networks* | 将 **Conformal Prediction** 与 PINNs 结合，直接输出在任意置信水平下的 **分布自由** 区间，避免贝叶斯假设。 | PINN 只给点估计，缺不确定性 | 提供有限样本、分布无关的覆盖保证。 |
| 5 | *Reducing Spatial Discretization Error on Coarse CFD Simulations Using an OpenFOAM‑Embedded Deep Learning Framework* | 用前向网络取代 OpenFOAM 中的对流差分，学习从粗网格到细网格的 **速度映射**；实现 **端到端可微**，并通过 TensorFlow‑OpenFOAM 快速通信。 | 传统 CFD 在粗网格上误差高（120%） | 在方形圆柱流场上误差降至 25%（训练内），外分布降 50%。 |
| 13 | *PeRFlow: Piecewise Rectified Flow as Universal Plug‑and‑Play Accelerator* | 将 **扩散采样** 划分为若干时间窗口，在每段执行 **Reflow** 使轨迹线性化，实现 **
