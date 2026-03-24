# 2026-03-20 · cs.LG · Part 1/1

> 论文数：98 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑03‑20 cs.LG 每日研究动态报告**  
（共 98 篇论文，约 7 千字）  

> **报告撰写原则**  
> - 完全基于摘要，未出现的内容不做推测。  
> - 专有名词、模型、数据集、方法名称全部保留英文原形。  
> - 对每篇论文给出 **核心贡献、技术要点、任务场景、实验对象/数据集**，并在同一研究方向下先给出共性再区分亮点。  
> - 结构化呈现：热点方向 → 代表性工作 → 新颖方法 → 发展趋势 → 科普解读。  

---

## 1. 本日热点方向概览  

| 方向 | 关键关键词 | 代表性论文（题目） |
|------|------------|-------------------|
| **跨设施联邦学习 & 大模型** | Federated Learning, HPC, APPFL, DOE supercomputers | 1、7、20、21 |
| **可解释性、鲁棒性与不确定性** | Neural Uncertainty Principle, KV cache redundancy, ConjMask, LogitReg, Dual‑Path Attribution, KV‑Direct, NUP | 3、14、22、23、24、38 |
| **多模态长时序 & 可穿戴健康** | Wearable Foundation Models, Eye‑gaze trajectory prediction, Long‑context reasoning, Memori, Melaguard | 4、26、46、34、68 |
| **结构化张量 / 图 / 时序生成** | Tensor kernel, GDEGAN, Graph2TS, SLE‑FNO, SetFlow, Quantile‑Graph VAE | 2、27、35、66、98 |
| **自监督 & 生成模型新视角** | JEPA, Var‑JEPA, Diffusion phase transition, Out‑of‑Equilibrium, VK‑Cache theory | 55、49、44、45、14 |
| **强化学习 / 推理突破** | FIPO, SCRL, Future‑KL, RLHF, Multi‑source preference regret, Test‑time RL | 28、32、70、71、48 |
| **图神经网络与因果 / 化学 / 医疗** | GDEGAN, KaCGM, Ontology‑based AQI, Graph backdoor (TAGBD), Drug‑binding | 27、53、17、58、11 |
| **资源受限 / 大规模优化** | SuperKMeans, RMNP, KV‑Cache compression, Hyper‑dimensional computing, FedRG, Load‑Reserve Wasserstein | 38、77、63、42、20、15 |
| **理论 / 统计学习新框架** | Two‑time‑scale dynamics, Heavy‑tailed SA, Sleeping Competing Bandits, Neural Uncertainty Principle, Y‑Combinator for LLMs | 12、18、25、3、46 |

> **总体趋势**：从 “大模型在单机上训练” 向 “跨中心、跨设施、跨设备的协同学习” 迁移；对 **不确定性、可解释性** 的需求急速增长；**自监督** 与 **生成模型** 正在向 **结构化、离散、物理感知** 融合； **强化学习** 不再局限于单一奖励，而是结合 **多源偏好、长期推理、层次抽象**。  

---

## 2. 代表性工作（按方向归类）

### 2.1 跨设施联邦学习（Federated Learning on HPC / Personalized FL）

| 论文 | 核心贡献 | 方法要点 | 任务/数据 | 亮点 |
|------|----------|----------|-----------|------|
| **[1] Scalable Cross‑Facility Federated Learning for Scientific Foundation Models on Multiple Supercomputers** | 第一次在 **4 台 DOE 领军超算** 上完整部署 FL 框架，证明跨 HPC 可行 | 基于 **APPFL** + **Globus Compute & Transfer**；对调度器感知的算法设计 | 大语言模型在 **化学指令数据集** 上微调 | 揭示 **调度器异构性** 是性能瓶颈，提出 “scheduler‑aware” 设计算法 |
| **[7] On Performance Guarantees for Federated Learning with Personalized Constraints** | 设定 **个体约束**（每台机器有私有可行集合） 的 FL 问题，提出 **PC‑FedAvg** | 每个客户端维护 **跨客户端变量估计**，仅对自己块罚约束 | MNIST / CIFAR‑10 实验验证收敛率 | 取得 **O(ε⁻²)** 子最优率、 **O(ε⁻¹)** 不可行率，无需共享约束信息 |
| **[20] FedRG** | 从 **表征几何** 角度检测 **噪声标签**，提出 **vMF‑Mixture** 进行噪声样本划分 | 自监督构造 **无标签球面嵌入** → 通过 **vMF** 捕捉语义簇 → **噪声吸收矩阵** | 含噪声客户端的 FL 实验 | 首次证明 **“表征几何优先”** 能显著提升噪声鲁棒性 |
| **[21] FedPDPO** | 将 **Direct Preference Optimization (DPO)** 与 **联邦个性化** 融合，用于 **LLM 对齐** | **LoRA** 适配器 + **全局 LoRA + 本地 Head** 结构；**个性化 DPO**、显式奖励头 | 多偏好数据集（跨域）实验 | 在 **非 IID** 环境下实现 **4.8%** 平均精度提升 |
| **[5] ARMOR** | 解决 **持续联邦学习 (CFL)** 场景下的 **模型投毒** 问题（室内定位） | **状态空间模型** 预测全局模型权重演化，检测并抑制异常更新 | 实际移动设备采集的 **室内定位** 数据 | 在真实环境中 **8×** 平均误差降低，展示 **时序预测 + 投毒检测** 的协同作用 |

**共性**：均聚焦 **异构资源/约束** 与 **安全性**（噪声、投毒），通过 **调度感知/表征几何/跨变量估计** 实现 **通信高效** 与 **鲁棒学习**。  

**差异**：① **[1]** 侧重**大模型**、HPC 调度；② **[7]** 与 **[20]** 关注**个体约束/几何**；③ **[21]** 将 **LLM 对齐** 融入 FL；④ **[5]** 专注 **时序预测 + 投毒检测**。  

---

### 2.2 可解释性、鲁棒性与不确定性（Uncertainty, KV‑Cache, Attribution）

| 论文 | 核心贡献 | 方法要点 | 任务/数据 | 亮点 |
|------|----------|----------|-----------|------|
| **[3] Neural Uncertainty Principle (NUP)** | 提出 **输入‑梯度共轭不确定性界**，统一解释 **对抗脆弱性** 与 **LLM 幻觉** | 定义 **输入‑梯度相关通道**，设计 **ConjMask**（遮蔽高耦合输入） + **LogitReg**（logit 正则） | 视觉对抗实验、LLM 生成前‑检测 | 无需对抗训练即可提升稳健性，提供 **统一理论** |
| **[14] The Residual Stream Is All You Need** | 证明 **KV Cache** 完全冗余，键/值是 **残差流的确定性投影** | 对 6 种模型 (135M‑4B) 逐层 **残差打补**；构建 **KV‑Direct** 只缓存残差 | GPT‑类模型、Greedy 解码 | **内存降低 70%**，推理 **5×** 更快，且 **100%** token 一致性 |
| **[22] Dual Path Attribution (DPA)** | 只用 **一次前向 + 一次反向** 即可对 **SwiGLU‑Transformer** 完成 **稠密层级归因** | 将计算图线性化为 **两条路径**，沿目标向量传播 | 解释基准（Attribution）实验 | **O(1)** 复杂度相对层数，提升 **10‑100×** 效率 |
| **[23] Load–Reserve Wasserstein Propagation** | 为 **Isotropic Diffusion Samplers** 引入 **径向负载/保留** 证书，细化 **drift 可靠性** | 编译 **低径向上界 → 仿射尾部运输成本**，结合 **Hardy capacity** | 采样误差理论分析 | 通过 **径向几何** 精准评估 **传播成本**，对 **score‑based** 采样更友好 |
| **[38] SuperKMeans** | 提出 **SuperKMeans**，在 **高维向量嵌入** 上实现 **7× CPU / 4× GPU** 加速 | 动态 **维度剪枝** + **Early Termination by Recall** | FAISS、Scikit‑Learn、cuVS 基准 | 保持检索质量的同时大幅加速聚类 |
| **[63] KV Cache Optimization Strategies**（综述） | 系统梳理 **KV‑Cache** 的 **压缩、淘汰、混合存储、注意力改造** 四大类方法 | 对 **5 类部署场景** 给出 **选型指南** | 多种 LLM、硬件平台 | 为后续 **KV‑Direct** 提供框架性参考 |
| **[45] Spectral Alignment in FB Representations** | 通过 **Temporal Abstraction** 抑制高频谱，解决 **FB 低秩瓶颈** | 证明 **抽象 = 低通滤波**，给出 **误差上界** | 连续控制任务 | 为 **长时序 SR 学习** 提供理论支撑 |
| **[24] Quantifying Gate Contribution in Quantum Feature Maps** | 引入 **gate significance index** 评估量子电路中每门对 **特征映射** 的贡献 | 通过 **fidelity/entanglement/sensitivity** 计算；阈值剔除 | 量子机器学习基准（PegasosQSVM、QNN） | 在 **噪声/硬件** 双重约束下实现 **电路压缩+精度保** |

**共性**：均围绕 **“信息冗余”** 与 **“不确定性分配”** 进行理论和系统性改进，目的在 **降低资源、提升稳健**。  
**亮点**：**NUP** 为对抗/幻觉提供统一视角；**KV‑Direct** 与 **KV‑Cache 系统综述** 打通 **内存‑算力** 双壁垒；**DPA** 与 **SuperKMeans** 给出 **极低时间复杂度** 的可解释/聚类工具。

---

### 2.3 多模态长时序 & 可穿戴健康

| 论文 | 核心贡献 | 方法要点 | 任务/数据 | 亮点 |
|------|----------|----------|-----------|------|
| **[4] Wearable Foundation Models Should Go Beyond Static Encoders** | 论证 **WFMs** 必须从 **短窗口预测** 转向 **长期、情境感知、前瞻性** 推理 | 提出 ① **结构化长期轨迹数据** ② **长上下文、多模态建模** ③ **Agentic 推理系统** | 可穿戴传感器的 **活动/心血管** 监测 | 为 **慢性疾病** 预测设立 **三大必要转变** |
| **[26] Eye Gaze‑Informed Pedestrian Trajectory Prediction** | 通过 **VR 实验** 捕获 **眼动+头姿**，评估其在 **自动驾驶** 场景的预测价值 | 多模态编码器 + **模态消融**；比较 **全局/相对** 编码 | NTU‑60/120 等数据集 + 新收集的 **VR 行人‑车共享** 场景 | 发现 **眼动在急角度交互** 中提供独特信息，提升 **FDE** 8.5% |
| **[34] Memori** | 提出 **LLM‑agnostic 持久记忆层**，把对话转化为 **语义三元组+摘要**，显著压缩 token 使用 | **Advanced Augmentation** pipeline → **结构化记忆**；低成本检索 | LoCoMo 对话推理基准 | **81.95%** 准确率，仅 **5%** 完整上下文 token，提升 **20×** 成本效益 |
| **[46] The Y‑Combinator for LLMs** | 用 **λ‑演算** 形式化 **递归 LLM**，替代开放 REPL，提供 **终止性、成本上界** | **预验证组合子库** + **叶子子问题** 只用神经推理 | 四类长上下文推理任务（9 大模型）
