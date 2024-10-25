# 2024-10-21 · cs.LG · Part 1/1

> 论文数：101 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑10‑21 cs.LG 每日研究动态报告**  
*共 101 篇论文（第 1 页/共 101 篇）*  

---

## 一、热点方向概览

| 方向 | 代表性论文（篇号） | 研究动机/核心问题 | 近期进展亮点 |
|------|--------------------|-------------------|--------------|
| **1. 分布式与多智能体学习 / 贝叶斯优化** | ①、②、⑤、⁶、⁵³、⁵⁴ | 多智能体协同、有限通信、非平稳环境下的优化效率 | ①提出 **分布式 Thompson Sampling**，在图约束通信网络上给出平均 regret 与 simple regret 的图结构依赖界；⑤推出 **Exact Pareto Front** 的几何结构与局部搜索算法；⁵³针对 **非平稳核化带宽** 设计了近最优的 **R‑PERP**；⁵⁴在 **Mixture‑of‑Experts** 中通过 **Cartesian Product Routing** 改善专家间知识共享。 |
| **2. 强化学习（RL）与 RLHF** | ②、¹³、¹⁸、²⁰、²⁴、³⁰、³⁸、⁴⁴、⁴⁶、⁴⁸、⁵⁰、⁵⁴、⁶⁰、⁶⁴、⁷¹、⁸⁰、⁸⁴、⁸⁹、⁹⁴ | 高效实时 RL、离线 RL、从人类反馈对 LLM 对齐、RL 的理论收敛 | ②推出 **CRL2E**：插件式、实时、物理先验的强化学习，针对不稳定双翼平台实现 14–66× 追踪提升；¹³ 给出 **In‑Trajectory IRL** 的在线双层优化，提供 $O(\log T)$ 级局部 regret；⁴⁴ 通过 **Agent‑System Interface** 与 **AutoGuide** 在 10 次迭代内超越 OpenTuner 3.8×；⁴⁶ 用 **PMI‑加权模仿学习** 恢复多样策略；⁸⁴ 通过 **层级 Sharpness** 解释 **RFT** 在 CLIP 中的 OOD 性能；⁸⁹ 针对 **梯度逆向攻击** 提出 **ST‑GIA+** 与自适应扰动防御。 |
| **3. 大模型压缩、稀疏与高效推理** | ⁷、⁸、⁹、⁶¹、⁶⁴、⁶⁹、⁸³、⁸⁸、⁹⁰、⁹⁴、⁹⁹ | 参数规模爆炸导致部署瓶颈；稀疏模式、量化、后剪枝 | ⁷ 通过 **层级后训练剪枝 (APT)** 在一次剪枝后实现 LLM 高精度无微调；⁸ 引入 **Generalized Probabilistic Attention (GPAM)**，兼容负注意力分数，理论上克服 rank‑collapse 与梯度消失；⁹ 发现 LLM 在算术上更像 **贪婪的符号学习者**，提供 **Subgroup‑Induction** 框架；⁶¹ 系统化 **V:N:M 稀疏**（如 64:2:5），配合 **channel permutation** 与 **三阶段 LoRA**，在 DeiT‑small/LLama2‑7B 上实现 “lossless” 精度；⁸³ 用 **KV‑Cache Residual Vector Quantization** 达到 5.5× 压缩；⁹⁹ 将 **Subset Pretraining** 证明可在 10% 训练时间内逼近全量训练。 |
| **4. 图神经网络 (GNN) 可编辑性、可解释性与结构创新** | ⁴、ⁱ⁸、³⁹、⁶²、⁶⁴、⁶⁹、⁷⁹ | 传统 GNN 难以局部编辑、过平滑、表达能力受限 | ⁴ 提出 **Gradient Rewiring (GRE)**：保存锚点梯度并对目标节点梯度进行重连，避免编辑时对邻居的负面影响；ⁱ⁸ 通过 **DeepGAT** 的层间注意力保持不平滑，构造 15 层深 GAT 仍保持 2‑层性能；⁶² 证明 **Line‑Graph 转换** 能提升 WL 测试在 CFI、SRG 上的区分能力；⁶⁴ 用 **Modified Isolation Kernel (MIK)** 改进 t‑SNE 结构保持；⁶⁹ 通过 **GSAN** 采用 **MHMSA + S3M** 实现对动态图的选择性关注，显著提升 Cora、Citeseer 等基准的 F1。 |
| **5. 多目标 / 多任务 / 多模态学习** | ⑤、⁵⁵、⁵⁸、⁶⁰、⁶⁴、⁶⁸、⁷³、⁸⁰、⁸⁹、⁹⁴、¹⁰⁰、¹⁰¹ | 目标冲突、任务间不对称共享、跨模态对齐、知识转移 | ⑤ 通过 **Pareto Front 边界在凸多面体** 的几何性质，将全局搜索降为相邻 deterministic policy 的局部搜索；⁵⁵ 用 **扩展混整数规划** 学习 **Dynamic Bayesian Networks**；⁸⁰ 在 **Multi‑Objective Federated Learning** 中采用 **单聚合梯度** 解决通信随目标数线性增长的问题；¹⁰⁰ 提出 **Conflict‑Aware Adversarial Training**，量化标准与对抗梯度冲突，引入冲突感知因子提升鲁棒性；¹⁰¹ 给出全流程 **算法偏差系统综述**，为多任务公平与偏差提供理论框架。 |
| **6. 可解释/因果推断与系数/对齐** | ³、¹¹、¹⁹、²²、³⁰、³⁷、⁴⁰、⁴⁴、⁴⁸、⁶³、⁶⁷、⁸⁵、⁹⁰、⁹⁴ | 解释模型内部决策、因果干预、反事实、特征重要性 | ³ 把 **LLM** 当作 **概念抽取器 & 先验**，在贝叶斯框架下实现 **BC‑LLM**，在图像、文本、表格上兼顾解释性与准确性；¹¹ 通过 **Transformer‑Pointer** 在列生成中生成负 reduced‑cost 列，保持最优性；¹⁹ 明确 **模型干预** 能否具有因果解释的条件，给出未观测特征情况下的局限性；³⁰ 使用 **APG** 直接优化 **ℓₚ (p<1)** 稀疏正则，实现稀疏且流形对齐的反事实解释；⁸⁵ 用 **Gromov‑Wasserstein** 找到 **功能相似子网络**，支撑模型压缩与微调；⁹⁰ 在 **RL** 中给出 **Return‑Gap‑Minimizing Decision Tree** 的上界，转化为非欧几里得聚类。 |
| **7. 新型注意力 / 位置编码 / 长度泛化** | ⁸、⁴⁰、⁴¹、⁴⁵、⁴⁷、⁵⁵、⁶⁵、⁶⁹、⁷⁴、⁸⁸、⁹⁸ | 传统 Softmax 注意力的数值问题、长序列 extrapolation、适配器位置效能 | ⁸ 提出 **GPAM/daGPAM**，允许负注意力得分且保持总和不变，理论上避免 rank‑collapse 与梯度消失；⁴⁰ 通过 **Adapter Placement Search**（长程、循环）证明 **梯度秩** 与性能高度相关；⁴¹ 设计 **Mesa‑Extrapolation** 编织位置编码，使 LLM 超过训练长度仍保持推理；⁹⁸ 对 **Heavy‑Tail 噪声** 证明 **梯度归一化** 单独即可收敛，并在结合剪枝时获得更快收敛速率。 |
| **8. 时间序列、时空预测与模式学习** | ¹⁰、¹³、⁴³、⁴⁸、⁵⁰、⁶⁰、⁶⁴、⁷⁶、⁸⁴、⁹⁰、⁹⁴ | 多模态特征融合、少样本、预测 + 检测、长期依赖 | ¹⁰ **SSMT** 只用单源城市数据通过记忆‑增强注意力完成 few‑shot 交通预测；⁴³ **FlickerFusion** 通过随机遮挡观测实现 intra‑trajectory 动态实体增删的 OOD 鲁棒性；⁶⁴ **TimeMixer++** 引入 **MRTI / TID / MCM / MRM** 四阶段混合策略，在 8 大时序任务上实现 SOTA；⁹⁴ **SoftSRV** 用 LLM 生成目标分布的合成数据，提升下游时序任务。 |
| **9. 优化理论、信息论与统计界限** | ⁵、⁶、⁵⁰、⁵⁹、⁶⁴、⁶⁸、⁷⁰、⁷⁴、⁸³、⁸⁸、⁹⁰ | Regret 上界、贝叶斯/信息理论解释、最小化误差 | ⁵ 通过凸多面体结构把 **Pareto 前沿** 转为 **局部遍历**；⁶ 给出 **Good‑Arm Identification** 的 **Minimax‑optimal** 停止时间与非参数 anytime‑valid 检验；⁵⁰ 在有限时间 MDP 上用 **Bayesian Regret** 推导 **Minimax Regret** 信息论界限；⁶⁴ 在 **VC 维** 上给出 **Group ConvNet** 的上下界；⁸⁸ 通过 **信度‑矩阵（MMD）** 实现 **GNSS 干扰分类** 的 FL 早停机制。 |
| **10. 生成模型与 Diffusion** | ¹⁴、²⁹、⁵⁸、⁸³、⁸⁹、⁹⁷ | 内容安全、条件图生成、梯度泄露 | ¹⁴ 通过 **Adversarial Preservation** 只保留对目标概念影响最大的 **adversarial concepts**，在 Stable Diffusion 上实现更干净的概念擦除；²⁹ 首次把 **DDPM** 用于 **Traffic Matrix Estimation**，把矩阵降维后做噪声参数化，实现合成与估计双优；⁵⁸ **SeaDAG** 采用半自回归扩散在 DAG 生成中保持全图视角，支持属性控制；⁸³ 用 **CartesianMoE** 在 LLM MoE 中实现“乘法”路由提升专家共享。 |

---

## 二、代表性工作细节与技术要点  

### 1. 分布式贝叶斯优化与多目标决策  
- **[1] Distributed Thompson Sampling under constrained communication**  
  - **方法**：每个智能体维护独立 **Gaussian Process**（GP）代理模型；通过图结构的邻居采样点实现信息共享。  
  - **理论贡献**：给出 **Bayesian average regret** 与 **Bayesian simple regret** 的上界，界限随 **通信图的谱半径** 线性增长；证明在连通图下收敛速度优于单智能体顺序 TS。  
  - **实验**：在经典 Ackley、Rastrigin 等函数上验证，图连通度提升显著加速 regret 收敛。  

- **[5] How to Find the Exact Pareto Front for Multi‑Objective MDPs?**  
  - **几何洞察**：Pareto 前沿是 **凸多面体** 的边界，顶点对应 **deterministic policies**，相邻顶点只在 **一个状态‑动作对** 上不同。  
  - **算法**：先一次性求解单目标 MDP 获得首个顶点，再 **局部遍历** 相邻顶点（相邻策略差异 1），显著降低搜索复杂度。  
  - **优势**：无需遍历连续偏好空间，可 **精确** 得到 Pareto 前沿，实验在随机 MDP 与真实调度问题上均优于基于权衡线的近似方法。  

- **[53] Near‑Optimal Algorithm for Non‑Stationary Kernelized Bandits**  
  - **模型**：时间变化的奖励函数使用 **SE / Matérn** 核建模。  
  - **新算法**：**R‑PERP**（Restarting Phased Elimination with Random Permutation），通过 **随机排列查询候选** 实现 **更紧的置信上界**，在理论上匹配已知的 **下界**，且计算复杂度线性。  

- **[54] CartesianMoE**  
  - **创新**：在 **Mixture‑of‑Experts** 中将专家
