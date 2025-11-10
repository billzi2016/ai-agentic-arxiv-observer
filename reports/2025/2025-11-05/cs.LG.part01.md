# 2025-11-05 · cs.LG · Part 1/1

> 论文数：77 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑11‑05  cs.LG 每日研究动态报告**  
（共 77 篇论文，全文基于标题与摘要，未作任何编造）  

---

## 一、今日热点概览

| 研究方向 | 代表性论文（序号） | 关键创新点 |
|----------|-------------------|------------|
| 稀有/异常信号检测 | 1、8、9、25 | 稀疏自组织核（SparKer）+局部核；自适应分位数重标定（AQR）；基于时间序列基础模型的异常预测（F2A）；图‑时序联合异常检测（Graph‑Temporal） |
| 多智能体协同与环境共设计 | 2、11、23、30 | 扩散‑驱动的共设计框架 DiCoDe；周期技能发现（PSD）赋予机器人周期行为；微服务 API 速率控制的深度 RL；适应式 HER 与 AlphaZero 结合（Adaptable HER） |
| 低碳、轻量化与模型压缩 | 3、4、15、38、71 | 经过改进的 TF‑IDF（CTF‑IDF）+IRLBA；无反向传播梯度估计；量化感知训练 vs. 后训练量化的系统评估；基于 DCT 的激活函数与剪枝；自适应稀疏量化+误差反馈（FedSparQ） |
| 基础模型物理约束 / 跨模态学习 | 5、13、20、42、45、68 | 通过 Fokker‑Planck 方程约束的抗体生成（FP‑AbDiff）；变分 Copula 跨模态对齐（CMCM）；图 Prompt‑Expert Mixture（GMoPE）；约束投影学习（CPL）保证 PDE 解的守恒性；Lean‑4 形式化 RL 收敛证明；深度‑NTK 的深度诱导结构 |
| 对比学习理论与自监督 | 6、21、53 | 增广重叠理论（Aug‑Overlap）解释正样本聚类；自洽解耦熵最小化（AdaDEM）；基于 Stein 收缩的 RL‑VR 基线（shrinkage baselines） |
| 强化学习 / 模仿学习新框架 | 11、32、36、40、44、51、62、64、70 | 循环潜在空间的周期技能发现（PSD）；对称感知核 RL（Invariant LSVI）；无 Critic 的 GRPO 系列评估；模仿学习全景综述；隐式模仿 RL（DIIQN、HA‑DIIQN）；行为自适应 Q‑Learning（BAQ）；动态约束松弛（DARE）；后继状态预测提升 DQN（SADQ）；并发‑部分 rollout 增速 RL（CoPRIS） |
| 动态因果发现 | 10、63 | 动态因果图（UnCLe）使用 Uncoupler/Recoupler 网络；高阶因果结构学习（Hyper‑CAM） |
| 时间序列、预测与 Lead‑Lag 任务 | 9、12、65、70、74 | TSFM‑驱动的异常预测（F2A）；基于熵等价的线性注意力（Linear Entropy Attention）；Lead‑Lag 公开基准（arXiv / GitHub）; 预测维护的 FNO‑DAE‑GNN‑PPO 框架 |
| 大语言模型 & 扩散模型 | 7、22、55、56、59 | LLM‑驱动的自适应对抗文本（StaDec/DyDec）；扩散语言模型在数据受限时的“超级学习者”表现；跨图像场景推理幻觉基准（Common‑O）；VLM 数据泄露检测（MM‑Perturb）；推理难度预测实现模型路由 |
| 测试时适应 & 长上下文推理 | 8、33、34、41、43、60 | Adaptive Quantile Recalibration（AQR）对 BN/ GN / LN 通用；ContextPilot 通过上下文复用降低预填时延；NAPS 融合异构生理信号；TabGemma 通过数值归一化+检索实现表格 ICL；Tensor‑Efficient Q‑Learning（TEQL）利用低秩张量；DEBA 架构感知的自适应批大小调度 |
| 联邦学习 & 鲁棒聚合 | 37、71、73 | 可学习聚合权重的拜占庭鲁棒 FL；FedSparQ 自适应稀疏量化；ProjFL / ProjFL+EF 将本地梯度投影到历史下降方向实现通讯压缩 |
| 可解释性 / 公平性 / 数据治理 | 17、28、35、58 | 反馈控制数据收集（FCDC）实现闭环数据采集；无数据意图识别管线（DMTC）仅用 LLM 合成语料；“少即是多”数据策划理论；概念漂移下的自适应 SHAP（信用评分） |
| 物理‑信息神经网络 & 逆问题 | 14、18、42、77 | 概率 U‑Net 用于气候下采样；统一物理感知生成算子（IGNO）处理点/算子测量；约束投影 PDE 求解（CPL）；XPINN 动态子域划分解决 Buckley‑Leverett 双相流 |

> **总体趋势**：  
> 1. **从“规模”向“物理一致性、效率与鲁棒性”迁移**，大量工作将物理方程（Fokker‑Planck、约束投影、NTK）或系统约束直接嵌入模型训练；  
> 2. **数据中心化（Data‑centric）思路崛起**，包括主动数据收集、少量高质量数据策划、特征层面差分隐私等；  
> 3. **LLM 与 Diffusion 的交叉渗透**，从生成式文本对抗到多模态幻觉检测，再到使用扩散模型提升搜索/方程发现；  
> 4. **自监督理论深化**（增广重叠、熵最小化分解）为实际算法（如对比学习、RL‑VR）提供更坚实的数学解释；  
> 5. **多智能体协同、动态因果、长期预测**等宏观系统建模任务出现统一框架（DiCoDe、UnCLe、F2A、Lead‑Lag 基准），表明机器学习正向“系统科学”迈进。

---

## 二、方向拆解与代表性工作细节  

下面按照上述热点顺序，对每篇论文的核心贡献、方法特征、实验场景与主要发现作简要归纳（保持原始信息完整性）。

### 1. 稀有/异常信号检测  

| 序号 | 论文标题 | 方法核心 | 任务/实验 | 关键结果 |
|------|----------|----------|-----------|----------|
| **1** | **Sparse, self-organizing ensembles of local kernels detect rare statistical anomalies** | **SparKer**：稀疏高斯核集合 + Neyman‑Pearson 半监督框架；遵循**稀疏性·局部性·竞争性**三大结构原则，实现自组织局部核在高维表示空间中划分异常区域。 | 科学发现、开放世界新颖体检、入侵检测、生成模型验证等 4 大实际场景（维度数千）。 | 只用少量（十余）核即可在千维空间定位异常，兼具可解释性、计算效率与可扩展性。 |
| **8** | **Test Time Adaptation Using Adaptive Quantile Recalibration** | **AQR**：在前置激活层对每通道分位数进行对齐；配备 **鲁棒尾部标定** 解决小批量估计不稳。 | CIFAR‑10‑C / CIFAR‑100‑C / ImageNet‑C 多种噪声/失真基准；兼容 BatchNorm、GroupNorm、LayerNorm。 | 在所有基准上超越现有 TTA 方法，提升 1‑3% 甚至更多的准确率；无需再训练。 |
| **9** | **Forecast2Anomaly (F2A): Adapting Multivariate Time Series Foundation Models for Anomaly Prediction** | 两阶段：① **联合预测‑异常损失** 对 TSFM 进行微调，使其在异常点仍能准确预测；② **检索增强生成（RAG）** 在推理时检索历史相似片段进行条件预测。 | 16 个真实工业、医疗、金融等多变量时间序列数据集；对比多种 SOTA 异常检测/预测基线。 | 在所有数据集上实现 **显著提升**（平均提升 7‑12%），并展示在推理时无需再更新模型即可适应概念漂移。 |
| **25** | **Graph Neural AI with Temporal Dynamics for Comprehensive Anomaly Detection in Microservices** | 将微服务调用链抽象为有向图；**GNN** 捕获结构依赖；**GRU** 捕获时间演化；并在节点/路径层给出异常评分。 | 合成微服务流量 + 真实生产微服务数据；评价指标 AUC、ACC、Recall、F1；在拓扑变化、噪声干扰下保持稳健。 | 与传统基线（Isolation Forest、基于统计的异常检测等）相比 **提升 5‑10%**，且可追溯异常传播路径。 |

### 2. 多智能体协同与环境共设计  

| 序号 | 论文标题 | 方法核心 | 任务/实验 | 关键结果 |
|------|----------|----------|-----------|----------|
| **2** | **Scaling Multi-Agent Environment Co-Design with Diffusion Models** | **DiCoDe**：① **Projected Universal Guidance (PUG)** 让扩散模型在满足空间约束（障碍分离）下采样奖励最大化的环境；② **Critic Distillation** 将 RL Critic 的 dense 信号蒸馏进扩散采样。 | 仓库自动化、多人路径寻找、风电场布局三大共设计基准。 | 在仓库任务中 **奖励提升 39%**、采样量 **下降 66%**；整体突破共设计的高维、样本低效瓶颈。 |
| **11** | **Periodic Skill Discovery** | 将状态映射到 **圆形潜在空间**（自然编码周期性），通过 **Temporal Distance** 损失学习多尺度周期技能；支持像素观测。 | 机器人陆地行走、跨障碍跑酷、跳栏等任务；下游 **Hurdling** 任务表现验证。 | 发现多样周期技能后，Hurdling 成功率 **提升 >20%**；与现有非周期性技能发现方法相比，行为多样性显著增强。 |
| **23** | **Multi-Objective Adaptive Rate Limiting in Microservices Using Deep Reinforcement Learning** | 将 **DQN**（Hybrid DQN + A3C）视为 MDP，实时调节 API Rate Limiting；目标兼顾吞吐量与 P99 延迟。 | 在 Kubernetes 集群中模拟 500 M/天请求；对比 Token‑Bucket、Sliding‑Window。 | **吞吐提升 23.7%**、**延迟下降 31.4%**；90 天线上部署验证 **服务降级次数下降 82%**
