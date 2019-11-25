# 2019-11-21 · cs.LG · Part 1/1

> 论文数：45 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2019‑11‑21 cs.LG 研究动态报告**  
（共 45 篇论文，全文基于摘要信息，未作任何推断）

---

## Ⅰ. 当日热点研究方向概览  

| 序号 | 方向 | 涉及篇数（标题） |
|------|------|------------------|
| 1 | **高效神经网络结构搜索与压缩** | AutoShrink、Data Proxy Generation、BONAS |
| 2 | **模型鲁棒性与安全（对抗/噪声）** | Robustness Certificates for Sparse Adversarial Attacks、Filter Response Normalization (FRN) |
| 3 | **多模态/跨域学习与弱监督** | 事件检测（协同+概率源）、PC‑GAN、Pani 正则化、VBDA、视觉‑触觉融合、移动轨迹模式、Hybrid‑NAS（ShrinkCNN/ ShrinkRNN） |
| 4 | **图结构与知识图谱嵌入** | HAKE、Customized Graph Embedding、Discrete & Continuous Deep Residual Learning over Graphs |
| 5 | **强化学习、样本效率与探索** | Suboptimal Guidance (Q‑filter)、Memory‑Efficient Episodic Control、MEMEC、Observe‑Before‑Play 多臂老虎机、系统识别的时间感知 RNN |
| 6 | **时间序列与金融/水文/工业建模** | MSTD‑RCNN、ARIMA/LSTM/BiLSTM 对比、Accurate Hydrologic Modeling、Multi‑PCA HVAC 故障检测、鸡行为时间序列分类 |
| 7 | **可解释性、规则提取与记忆分析** | One‑Class SVM 规则提取、Neural Network Memorization Dissection、Approximate Orthonormal Normalisation (AON) |
| 8 | **优化算法、隐私与计算效率** | BANCO（无学习率 LDP‑SGD）、Volume‑preserving Networks、Poisson‑minibatching Gibbs、Byzantine‑Robust Distributed Learning、STE（层级 Ensemble 正则化） |
| 9 | **新数据集与评测基准** | WildMix + Spectro‑Temporal Transformer、Controlled Real‑World Noisy‑Label Benchmark |
| 10| **端到端预测‑决策一体化** | JANOS（预测‑规制一体化） |

> **总体趋势**：  
> 1. **资源受限环境**（移动/边缘、隐私）驱动 **NAS、压缩、数据代理** 的快速搜索与加速；  
> 2. **鲁棒性** 通过 **随机消融、批归一化替代** 等手段从 L₀ 攻击扩展到更一般的噪声场景；  
> 3. **多模态融合**（视觉‑触觉、社交‑传感、跨域特征）与 **弱监督** 成为提升实际任务（灾害检测、移动轨迹、属性编辑）可靠性的关键；  
> 4. **图神经网络** 正在从 **离散残差** 向 **连续 ODE‑残差** 迁移，并加入 **层次/自定义** 嵌入以捕获语义层级；  
> 5. **强化学习** 越来越依赖 **外部指导、记忆‑检索、最大熵探索** 来降低样本需求；  
> 6. **隐私‑安全优化**（局部差分隐私、拜占庭容错）与 **硬件‑友好压缩**（体积保持、正交归一化）同步发展。  

下面对每个方向的代表性工作进行细致归纳。

---

## Ⅱ. 方向一：高效神经网络结构搜索与压缩  

| 论文 | 核心贡献 | 方法亮点 | 实验/应用 |
|------|----------|----------|-----------|
| **AutoShrink** | 首个 **拓扑感知**、**节点级** NAS；通过 **DAG 边削减** 动态收缩搜索空间，实现搜索速度 6–7× 加速。 | - 将网络抽象为有向无环图（DAG） <br> - 逐步 “edge‑shrinking” 使搜索空间自适应收窄 <br> - 只需 **1.5 GPU 小时** 即可得到 ShrinkCNN 与 ShrinkRNN | - ShrinkCNN 在 ImageNet‑1K 上实现 **48% 参数**、**34% MAC** 减少，精度与 SOTA 相当 <br> - ShrinkRNN 在语言任务上同样保持性能并大幅加速搜索 |
| **Data Proxy Generation for Fast and Efficient Neural Architecture Search** | 提出 **数据代理**（proxy）概念：通过统计 **相对精度排序影响** 来挑选对 NAS 影响大的样本，实现 **10–20×** 数据量压缩而几乎不损失排序信息。 | - 计算每条样本对不同网络配置相对排序的贡献度 <br> - 根据贡献度抽取子集形成代理 | - 在公开 NAS 基准上验证：使用代理数据仍能恢复原始搜索的 **相对准确排名** |
| **BONAS (Bayesian Optimized Neural Architecture Search)** | 将 **样本型 NAS** 与 **权共享** 结合：在每轮 BO 中选取多个 **结构相似** 的候选网络，一次训练共享权重即可评估全部候选。 | - 使用 **Graph Convolutional Network** 作为 BO 代理 <br> - **Weight‑sharing** 仅在结构相似的网络之间进行，提升可靠性 | - 实验显示搜索时间比传统样本型 NAS 快 **≈5–6×**，且保持或提升找到的网络精度 |

**整体评价**：三篇工作共同指向 **“快速、资源友好”** 的 NAS 研究路线：AutoShrink 通过拓扑约束直接压缩搜索空间，Data Proxy 通过数据层面削减计算，BONAS 则在搜索策略层面引入 **贝叶斯优化 + 权共享** 的混合方案。未来的 NAS 可能会把这三种思路进一步融合，实现 **端到端的低时延、低能耗搜索**。

---

## Ⅲ. 方向二：模型鲁棒性与安全  

| 论文 | 核心贡献 | 方法亮点 | 实验/效果 |
|------|----------|----------|-----------|
| **Robustness Certificates for Sparse Adversarial Attacks by Randomized Ablation** | 首次把 **随机消融（ablation）** 代替 **随机噪声** 用于 **L₀**（稀疏）攻击的可证鲁棒性，提供 **像素级别的证书**。 | - 在每次推断时随机丢弃（mask）若干输入特征 <br> - 通过统计多数投票得到 **证书** <br> - 与同类基于噪声的工作相比，证书更宽松（MNIST 8→**16** 像素，ImageNet 1→**4** 像素） | - 在 MNIST 上 50% 以上样本可证书到 **8 像素** 的扰动 <br> - 实际对抗实验显示模型在 **31 像素** 稀疏扰动下仍保持稳健（仅 2.3% 准确率下降） |
| **Filter Response Normalization (FRN) Layer** | 通过 **无批依赖** 的归一化层实现与 BatchNorm 同等或更好表现，间接提升在 **小批次、相关数据** 场景下的鲁棒性。 | - 对每个通道的每个样本单独做 **L₂** 归一化 + 非线性（ReLU） <br> - 省去跨样本统计，避免小批量噪声放大 | - 在 ImageNet、COCO 等任务中相对 BN 提升 **0.7–1.0%**（大批次）与 **>1%**（小批次）|  

**整体评价**：随机消融提供了 **可证明的稀疏攻击防御**，而 FRN 则从 **训练层面的数值稳定性** 出发，提升模型对噪声与小批量波动的耐受度。两者分别从 **理论证书** 与 **实践鲁棒性** 两个维度拓宽了对抗防御的研究版图。

---

## Ⅳ. 方向三：多模态/跨域学习与弱监督  

| 论文 | 任务 | 关键技术 | 结果亮点 |
|------|------|----------|-----------|
| **Event Detection in Noisy Streaming Data with Combination of Corroborative and Probabilistic Sources** | 实时 **自然灾害**（滑坡、洪水等）检测 | - **协同源**（可信传感器）+ **概率源**（社交媒体）融合 <br> - 在线 **概念漂移自适应** 与 **持续学习** 框架 | 在线演示显示对滑坡事件的 **实时、准确** 报警；框架可扩展至其他物理事件 |
| **Robust Conditional GAN from Uncertainty‑Aware Pairwise Comparisons (PC‑GAN)** | 基于 **成对比较** 的属性编辑（弱监督） | - 使用 **贝叶斯不确定性估计** 与 **噪声容忍的对抗训练** <br> - 只需 **相对排序** 标注，无需绝对属性标签 | 在人脸属性编辑上达到 **与全监督同水平**，且在噪声标签下表现更稳健 |
| **Patch‑level Neighborhood Interpolation (Pani)** | 通用 **正则化**（VAT、MixUp 变体） | - 在每层构建 **patch‑level 图**，对邻域特征做线性插值 <br> - 生成 **非局部扰动** 供 VAT、MixUp 使用 | - Pani‑VAT、Pani‑MixUp 在 **监督/半监督** 图像分类中均超越原始方法，且计算成本更低 |
| **Improving Unsupervised Domain Adaptation with Variational Information Bottleneck (VBDA)** | **无标签目标域** 适配 | - **信息瓶颈** 正则化，使特征仅保留任务相关信息 <br> - 通过 **变分推断** 计算瓶颈 | 在 **3** 大规模 DA 基准上显著超越 SOTA；特征可解释性提升 |
| **Visual Tactile Fusion Object Clustering** | **视觉 + 触觉** 对象无监督聚类 | - **深度非负矩阵分解** + **自编码器** 结构 <br> - **图正则化** 捕获模态内部结构 <br> - **模态共识正则化** 对齐两模态 | 在公开多模态数据集上聚类指标（NMI、ARI）优于单模态或传统多视角方法 |
| **A Probabilistic Approach for Discovering Daily Human Mobility Patterns with Mobile Data** | 基于 GPS 的 **日常轨迹模式** 挖掘 | - **无限高斯混合模型 (IGMM)**（非参数） <br> - 使用 **KL 散度** 进行分布相似度度量 <br> - 自动决定聚类数 | 与传统 GMM 对比，IGMM 在 **聚类准确率** 与 **鲁棒性** 上均有提升；还能估计最小数据长度需求 |

**整体评价**：以上工作展示了 **“弱标注 + 多源融合”** 正在成为跨域感知与生成的主流策略。PC‑GAN 将 **成对比较** 视作强噪声信号并通过贝叶斯方法抑制；Pani 通过 **局部图结构** 引入跨样本信息；VBDA 用 **信息瓶颈** 正式化了“只保留任务信息”的直觉；而 **视觉‑触觉融合** 与 **移动轨迹** 则把 **真实世界多模态感知** 纳入机器学习管线，强调系统对概念漂移的自适应能力。

---

## Ⅵ. 方向四：图结构与知识图谱嵌入  

| 论文 | 目标 | 创新点 | 实验表现 |
|------|------|--------|----------|
| **Learning Hierarchy‑Aware Knowledge Graph Embeddings (HAKE)** | 在 KG 中显式建模 **语义层级** | - 将实体映射到 **极坐标系**：半径表示层级深度，角度区分同层实体 <br> - 结合 **旋转** 与 **缩放** 操作捕获层次结构 | 在 FB15k‑237、WN18RR 等链接预测基准上 **显著 beat** 现有 SOTA（如 RotatE） |
| **Customized Graph Embedding (CGE)** | 让 **图嵌入** 与 **下游任务** 同步学习 |
