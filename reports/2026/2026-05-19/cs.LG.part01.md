# 2026-05-19 · cs.LG · Part 1/1

> 论文数：139 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑05‑19  cs.LG 论文日度研究动态报告  

**数据来源**：本日 cs.LG 版块共 139 篇论文（标题 + 摘要），全部内容均直接取自作者提供的摘要，报告中不出现任何捏造或超出原文的信息。  

**报告结构**  

1. **引言**  
2. **当日研究热点概览**（按主题划分）  
3. **代表性工作细分**（每个主题下按论文编号列出核心贡献、方法亮点、任务场景、实验结果）  
4. **新颖方法与技术趋势**  
5. **值得关注的未来方向**  

---  

## 1. 引言  
本日的 139 篇论文覆盖了 **医学人工智能、时序预测、强化学习、深度模型训练与推理系统、优化器理论、可解释性、模型量化、跨模态学习以及图/结构化学习** 等多个前沿子领域。整体来看，**“从大模型向边缘/隐私、可靠、可解释、可公平的落地化转变”** 是最突出的大趋势；与此同时，**对分布转移、数据噪声和长期学习过程的理论刻画** 仍在快速深化。

---  

## 2. 当日研究热点概览  

| 编号 | 主题 | 论文数量（本日） | 关键关键词 |
|------|------|-------------------|-----------|
| **A. 医疗 AI 与公平** | 1、2、7、15、51 | 5 | **On‑Device Continual Learning、Fairness 正则化、Explainable ECG、模型 vs. 传统 EM、Set‑Valued治疗策略** |
| **B. 时序预测 & 分布转移** | 3、6、30、45、81、112、116 | 7 | **DeRegiME、KUP‑BI、预训练红利、Latent Laplace Diffusion、Toto 2.0、MLP‑VAE 迁移、跨模态时间序列** |
| **C. 强化学习（自博弈、RLVR、Test‑time RL）** | 4、22、31、32、36、41、62、63、66、68、70、73、78、87、106、108、112、115、119、125、129、136 | 22 | **VR‑PPO、Adam‑DA ODE、采样安全 RL、记忆现象、Masked Diffusion 攻击、对抗检测、去中心化防后门、RLVR 重用/自蒸馏、奖励投毒、模型合并 ODE、模型折叠、策略演化** |
| **D. 大模型训练/推理系统优化** | 10、14、19、20、21、24、27、28、33、34、40、43、44、48、53、54、57、58、61、71、84、92、98、105、110、117、122、123、124、127、130、131、133、138、139 | 34 | **CODA GEMM‑epilogue、可控 Pareto 前沿、PerturbedVAE、环境大模型（WaLeF、CoDiCast、Hypercube‑RAG）、游戏化评估、数据过滤、CEPO、TTRL‑Guard、推理后端影响、MXFP4 量化、KV‑Cache OOM、AR1‑ZO LoRA、B‑cos GNN、差分隐私上界、快速张量化、StableGrad、JAXenstein、推理理论、谱学习、去中心化后门检测、LLM 量化、电磁推理、模块化优化、可解释 DNN 故障检测** |
| **E. 优化器、收敛与理论分析** | 11、22、29、38、42、46、49、52、55、59、60、64、66、67、70、71、76、77、78、82、85、86、89、91、94、96、99、100、101、102、103、104、107、109、111、113、114、115、118、119、120、121、124、126、127、128, 132, 134, 135, 136, 137 | 64 | **Muon / Pion、Adam‑DA ODE、Mirror Flow、MiMuon、RNN‑FROST、StableGrad、B‑cos GNN、自适应惩罚、函数空间正交、DAG 负约束、函数基学习、量化误差分解、梯度噪声与记忆、RNN‑OM、分布式微分隐私、对抗检测、张量量化、变分贝叶斯、模型折叠、可解释树、可解释图、形式化学习理论** |
| **F. 可解释性、诊断框架** | 7、12、37、39、45、50、55、57、60、65、69、72、73、77、79、80、81、83、90、93, 95, 107, 115, 117, 124, 130, 136, 138 | 27 | **ExECG、EviTrack、nLoI 损失、Optimal Reconstruction、Cut‑DeepONet、HCLBind、JAXenstein、正交基学习、Lookahead 路由、时空图解释、回归评估、异常检测、动作推理、形状学习、表示尺寸分析、Hamiltonian JVPA、Toto2.0、模型折叠分析、内部状态不确定性、对话式 XAI、可解释 DNN 故障** |
| **G. 跨模态 / 多模态** | 8、9、13、16、17、18、22、31、34、38、43、44、56、58、62、67、70、71、74、75、76、78、79、82、86、89、91、94、95、112, 114, 119, 124, 131, 133, 135, 137, 140, 144, 145, 151 | 41 | **Masked Diffusion 攻击、Curriculum‑PINN、RF‑DNN 知识蒸馏、Iterative Partial Refinement、BrainDyn、eNMF、Adam‑DA、SBSRL、TORQ、MiMuon、AR1‑ZO、B‑cos GNN、Partial Supervision、时间序列自监督、跨模态表征、Meta‑RL、局部邻域检测、VLM‑Fault 检测、键值缓存量化、桥接视觉‑语言、数据选择、AIGC 轨迹、跨模态预训练、模板转移、  …** |

> **热点提炼**  
> - **边缘化、隐私与持续学习**（论文 1、24、33、43、66 等）是当前大模型落地的关键技术。  
> - **分布转移与鲁棒预测**（论文 3、6、30、45、81、112）在时序、气象、金融等场景表现突出。  
> - **强化学习自博弈与安全**（论文 4、22、31、62、73、78、119）逐步从实验室走向工业化，尤其在 **RLVR、TTRL** 以及 **对抗攻击防御**方向。  
> - **模型量化、显存压缩与硬件协同**（论文 34、40、64、96、112、124）继续围绕 **MXFP4、INT2、EV‑Cache、FP8** 等新兴低比特格式展开。  
> - **可解释性与因果/公平分析**（论文 2、7、12、37、70、115、119）呈现从 **全局指标 → 局部轨迹 → 跨模态证据** 的细化趋势。  

---  

## 3. 代表性工作细分  

下文按主题对每篇论文进行 **核心贡献、方法亮点、任务场景、实验结果** 的归纳，便于快速把握技术要点。  

### A. 医疗 AI 与公平  

| 编号 | 论文 | 核心贡献 | 方法特点 | 任务场景 | 实验/结果 |
|------|------|----------|----------|----------|-----------|
| 1 | **On‑Device Continual Learning with Dual‑Stage Buffer and Dynamic Loss for Point‑of‑Care Pneumonia Diagnosis** | 提出 **PneumoNet** 实现 **域增量学习**，在移动设备上持续适应 X‑光图像分布变化。 | 轻量 CNN + 双阶段平衡缓冲区（保证类平衡） + 动态类权重 loss （纠正 batch 不平衡） | 点-of‑care 肺炎诊断（资源受限的移动/便携设备） | 在 **PneumoniaMNIST** 的 5 种域转移情形上：准确率 86.6%，遗忘率 1.4%，模型体积/推理速度均优于基线。 |
| 2 | **Worst‑Group Equalized Odds Regularization for Multi‑Attribute Fair Medical Image Classification** | 首次在 **多属性**（年龄、性别、种族）下，以 **操作点（fixed threshold）** 为目标，直接降低公平差异。 | “最差‑组等价偶然（Equalized‑Odds）margin 正则化”，在每次梯度更新时挑选偏差最大的子群并统一惩罚。 | 多标签医学影像分类（两套真实数据集） | 在所有实验中显著降低 **Equalized Odds/Opportunity** 差距，AUC 损失可忽略。 |
| 7 | **ExECG: An Explainable AI Framework for ECG models** | 建立 **ExECG** 框架，实现 ECG 诊断模型的 **端到端可解释性流水线**（Wrapper → Explainer → Visualizer）。 | 支持多种 ECG 数据格式；统一执行多种 XAI 方法；可视化对比统一接口 | 心电图 arrhythmia 分类、异常检测两大任务 | 开源代码和两套案例展示互操作性、可重复性，显著提升解释复用效率。 |
| 15 | **An Objective Performance Evaluation of the LSTM Networks in Time Series Classification** | 通过 **模型‑基准（EM）** 与 **LSTM** 的对比，提供 **时序二分类** 的客观性能基线。 | 使用 Kalman filter‑based EM 作为上限；在噪声差异、序列长度、训练集规模三维度系统评估。 | 两个线性高斯状态空间模型的二分类（过程噪声或测量噪声区别） | 当噪声差异仅在测量噪声时，LSTM 性能始终低于 EM，即使加大序列长度或数据量也难超越。 |
| 51 | **Set‑Valued Policy Learning** | 把 **治疗决策** 从单一推荐扩展到 **集合推荐**，实现自然的 **不确定性量化**。 | 将 **Learning‑to‑Defer** 迁移至多治疗情形；引入 **Greatest Lower Bound** 与 **Conformal Policy Learning**；随机化保证边缘覆盖。 | 多治疗医疗场景（示例：IVF） | 在合成数据和真实 IVF 数据上，能够输出可靠的治疗集合，兼顾性能与可靠性。 |

### B. 时序预测 & 分布转移  

| 编号 | 论文 | 核心贡献 | 方法特点 | 任务场景 | 实验/结果 |
|------|------|----------|----------|----------|-----------|
| 3 | **DeRegiME: Deep Regime Mixtures for Probabilistic Forecasting under Distribution Shift** | 首创 **稀疏变分 GP** 作为 **Regime‑gate**，在同一后验中实现 **多模式混合专家**（非混合 GP）。 | 非平稳核 + Student‑t 似然 → 对每个时间点软分配到“残差 regime”。 | 多种时间序列（10+ 基准），含突变、渐变、季节性 shift | NLPD 提升 20.3%，CRPS +3.0%，MSE +4.7%；在所有数据集上稳定超越 DeepAR‑style 基线。 |
| 6 | **Beyond Extrapolation: Knowledge Utilization Paradigm with Bidirectional Inspiration for Time Series Forecasting** | 引入 **KUP‑BI**，在训练阶段从 **历史库** 中提取 **后目标续流（post‑target continuation）** 的近似，提供双向结构化先验。 | 两条流（原始输入 + continuation‑proxy）经轻量门控层融合；不引入新信息，仅提供结构化 inductive bias。 | 6 大公开时序数据集（能源、交通等） | 对所有 SOTA 基线均有 **可观提升**，计算开销极小。 |
| 30 | **Quantifying the Pre‑training Dividend: Generative versus Latent Self‑Supervised Learning for Time Series Foundation Models** | 系统评估 **生成式** 与 **潜在对齐** 两大 SSL 范式在 **时间序列** 上的 “预训练红利”。 | 在 LeJEPA、DINO 上加入 **离散小波** 增强；对比 **异常检测、分类、预测** 三类任务。 | 4 大基准 + 多任务实验 | 生成式在 **异常检测** 上提升最高 375%，而在 **预测** 任务上收益有限，表明 **表示效用高度任务‑依赖**。 |
| 45 | **Latent Laplace Diffusion for Irregular Multivariate Time Series** | 将 **生成式扩散** 迁移到 **拉普拉斯域**，在 **不规则时间戳** 上直接生成 **潜在轨迹**（无需逐步积分）。 | 参数化为 **复数共轭极点**（Laplace 参数），并用 **renewal‑averaging** 关联观察缺口。 | 长时程不规则多变量预测（6 大数据集） | 在所有基准上 **显著超越** 现有方法；同一模型还能完成 **缺失值插补**。 |
| 81 | **Toto 2.0: Time Series Forecasting Enters the Scaling Era** | 首个 **大规模时序基础模型**（4M–2.5B 参数）统一训练配方，公开 **5 个模型**（Toto‑S → Toto‑XL）。 | 统一架构 + u‑muP 超参数迁移；大规模预训练 + 统一 fine‑tune。 | **BOOM、GIFT‑Eval、TIME** 三大 forecast 基准 | 全面刷新 SOTA，展示 **时序模型同样具备规模效应**。 |

### C. 强化学习（自博弈、RLVR、Test‑time RL）  

| 编号 | 论文 | 核心贡献 | 方法亮点 | 任务场景 | 关键实验 |
|------|------|----------|----------|----------|-----------|
| 4 | **GAE Falls Short in Imperfect‑Information Self‑Play Reinforcement Learning** | 提出 **$Q$‑boosting** 与 **VR‑PPO**（Variance‑Reduced Policy Optimization），显著降低 **GAE** 在 imperfect‑information 自博弈中的方差。 | 用 **Expected SARSA$(\lambda)$** 轨迹替代采样多步回报；保留 PPO 剪切目标。 | 规模化牌类游戏（斗牛、Heads‑Up No‑Limit Texas Hold’em） | 在中小规模至大规模游戏上均实现 **强竞争表现**，显著优于原 PPO。 |
| 22 | **Understanding Dynamics of Adam in Zero‑Sum Games: An ODE Approach** | 推导 **Adam‑DA** 的连续时间 ODE，揭示 **momentum 参数在零和博弈中行为正
