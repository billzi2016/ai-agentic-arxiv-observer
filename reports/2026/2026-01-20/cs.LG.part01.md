# 2026-01-20 · cs.LG · Part 1/1

> 论文数：75 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑01‑20 cs.LG 研究动态报告  
（共 75 篇论文，全文基于标题与摘要撰写，未进行任何捏造或推断）

---

## 一、今日热点概览

| 热点方向 | 涉及篇数 | 关键技术/概念 |
|----------|----------|----------------|
| **优化理论与算法** | 9 | Muon 预条件、随机交替最小化、二次上界、最优 L₂ 正则、线性化子空间细化、输入‑连接 MLP、Transformer 误差模型、Q‑learning + Adj. Matching |
| **大模型适配·高效部署** | 10 | 结构化 MoE（ButterflyMoE、Yuan3.0 Ultra）、模块化迁移（Neural Organ Transplantation）、边缘分割学习（ELS​A）、稀疏适配器融合、SCPL 并行训练、Orthogonium 正交/1‑Lipschitz 库 |
| **生成式模型·扩散技术** | 9 | Diff‑MN（MoE‑NCDE + diffusion）、Diffusion‑in‑Diffusion、LG‑Flow（latent graph diffusion）、VJEPA、MSR‑HINE、vLinear、Diffusion 在语言模型中的全局一致性 |
| **可解释性·逆向工程** | 6 | Patterning（训练数据逆向设计）、SOM 逆向（MUSIC）、Differentiable Logic Synthesis、Transformer 错误模型、InT（细粒度信用分配）、Self‑Improvement 的 Coherence 理论 |
| **多目标/多任务优化** | 5 | LUMOS（荧光分子逆向设计）、DiSPA（子结构‑通路注意力）、Multi‑objective hierarchical LLM、Multi‑objective fluorescent design、Multi‑objective hierarchical optimization with LLM |
| **强化学习·自监督** | 9 | RAM（行为知识合并）、TimeART（工具‑增强时间序列推理）、RL‑BioAug、Q‑learning with Adjacent Matching、Jet‑RL（FP8 RL）、FireCastRL（火灾预测 + 抑制）、UAV‑IoT 多目标 RL、Attention‑Based Offline RL for Sepsis、KAGE‑Bench 视觉 RL 基准 |
| **隐私·公平·安全** | 6 | PAC‑Private（输出隐私）、Chernoff 信息公平‑隐私权衡、FG‑OrIU（增量去学习）、Quadratic Upper Bound（FAT 稳定性）、对抗攻击与随机扰动关联、模型合并中的任务向量失配 |
| **行业与科学应用** | 13 | EV 充电数据插补（PRAIM）、机器学习辐射参数化、GeoDynamics（脑功能连接 Riemannian）、DRGW（图水印）、EEG‑Titans（长时程癫痫预测）、CO₂ 电动车‑内燃机对比、软组织手术仿真、PAtt（ETA 预测）、Causal Feature Selection for Soft Sensor、Riemannian Liquid ST‑GNN、Pick‑up Point Emission Reduction、Log Anomaly Detection、Graph‑Transformer EHR（GT‑BEHRT） |
| **跨模态 & 其它创新** | 4 | 多模态图学习（NSG‑MoE）、生成式多保真度代理模型（LG‑Flow + NF）、语言模型文化/语言纠缠、量子强化学习用于投资组合 |

> **整体趋势**：  
> 1. **模块化 + 几何化**：从 ButterflyMoE、NOT、NSG‑MoE、Riemannian GNN 看到模型结构正向几何约束（正交、1‑Lipschitz、流形）演进，以突破线性存储/计算瓶颈。  
> 2. **检索增强大模型**：PRAIM（EV 充电）、Diff‑MN、ELSA、ELLA 等把外部记忆或检索机制嵌入 LLM/Transformer，提升多模态、跨站学习能力。  
> 3. **理论化自我改进**：从 Self‑Improvement as Coherence 到 Patterning 逆向训练，再到 Q‑Learning with Adjacent Matching，显示社区正逐步建立“自监督闭环”与“可解释的优化动力学”。  
> 4. **隐私‑公平‑鲁棒三位一体**：PAC‑Private、Chernoff‑Info、FG‑OrIU 与 QUB 等工作共同描绘出在非 IID、联合训练环境下的安全与公平框架。  
> 5. **边缘/联邦深度学习**：ELS​A、UAV‑IoT MORL、Hierarchical Uplift Bandits、Edge‑LLM Split‑Learning 等凸显在算力受限、数据异构场景下的算法创新。  

---

## 二、优化理论与算法进展

| 编号 | 论文 | 核心贡献 & 方法 | 适用任务 | 实验亮点 |
|------|------|----------------|----------|----------|
| 1 | **Preconditioning Benefits of Spectral Orthogonalization in Muon** | 通过 **梯度光谱正交化**（spectral orthogonalization）得到的 **Mu​on** 优化器在矩阵因式分解和线性 Transformer 的上下文学习中实现 **线性收敛**，收敛速率与条件数无关。理论上证明 **动态在谱域解耦为独立标量序列**，说明正交化产生了 **预条件** 效果。 | 大规模语言模型预训练、矩阵因式分解 | 与 GD、Adam 对比，迭代复杂度独立于条件数；收敛实验验证线性收敛。 |
| 3 | **StoTAM: Stochastic Alternating Minimization for Tucker‑Structured Tensor Sensing** | 在 **Tucker 分解** 框架下直接对 **核心张量** 与 **因子矩阵** 交替进行 **随机小批量** 更新，避免全张量投影，显著降低每次迭代的计算成本。 | 高维信号恢复、低秩张量感知 | 合成实验显示在相同精度下壁钟时间快于现有随机恢复基线。 |
| 17 | **Quadratic Upper Bound for Boosting Robustness** | 为 **快速对抗训练（FAT）** 推导 **二次上界 (QUB)**，将其与现有 FAT 结合后提升对抗鲁棒性；理论上 QUB 使损失曲面更平滑。 | 对抗鲁棒模型训练 | 在多种数据集上使用 QUB 训练的模型在强度更高的攻击下仍保持显著提升的鲁棒性。 |
| 28 | **Optimal L2 Regularization in High‑dimensional Continual Linear Regression** | 给出 **高维持续线性回归** 场景下 **闭式期望泛化误差**，证明 **最优 L₂ 正则强度 ≈ T / ln T**（T 为任务数），并通过实验验证此标度律在线性模型与神经网络上均成立。 | 持续学习、线性回归 | 在多任务线性回归与神经网络实验中，采用该正则强度可显著提升泛化。 |
| 34 | **A universal linearized subspace refinement framework for neural networks** | 提出 **Linearized Subspace Refinement (LSR)**：在已训练网络的 **Jacobian 线性化子空间** 上解最小二乘问题，得到 **子空间最优线性预测器**，不改变网络结构，仅一次后处理即可显著降低误差。 | 监督函数逼近、算子学习、物理信息网络 | 在 22 项基准上实现 **量级误差下降**，证明梯度训练常因数值条件不佳导致潜在可达精度未被利用。 |
| 36 | **Universal Approximation Theorem for Input‑Connected Multilayer Perceptrons** | 为 **IC‑MLP**（每层隐藏单元直接接收原始输入）证明
