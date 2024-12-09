# 2024-12-05 · cs.LG · Part 1/1

> 论文数：77 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑12‑05 cs.LG 每日研究动态报告  
（共 77 篇论文）

---

## 一、热点概览

| 热点方向 | 代表性论文（序号） | 核心趋势 |
|---|---|---|
| **动态图 & 图神经网络** | 1、4、19、21、24、31、41 | ① 对 **连续时间动态图（CTDG）** 的表达能力进行信息流理论化分析；② 在 **超曲率空间**（Hyperbolic）加入残差、产品流形与噪声正则化以缓解层数过深导致的 **over‑smoothing**；③ 将 **对比学习** 与 **时序‑静态融合** 用于金融市场预测；④ 引入 **Cluster‑Normalize‑Activate（CNA）**模块提升深层 GNN 的表达与参数效率；⑤ 使用 **Quaternion** 与 **双向旋转** 同时捕获语义匹配与几何距离，提高知识图谱嵌入准确性。 |
| **自监督 / 表征学习** | 2、6、9、12、13、15、18、22、25、36、37、43、45、48、70、71 | ① **INRFlow** 直接在坐标空间学习流匹配，摆脱压缩器的两阶段限制；② 通过系统化的 **8 维度 “可复现性” 议题** 统一社区对 reproducibility 的理解；③ 在 **结构健康监测（SHM）** 中利用 **SSL** 只需极少标注即可实现异常检测；④ **最终模型仅** 的训练数据归因（TDA）统一了各类基于梯度的方法；⑤ **图因果模型（GDC）** 将因果因素在网络中解耦，提升 ITE 估计稳健性；⑥ **JANUS** 通过状态差分检测智能合约的金融中心化风险，突破行为模式依赖；⑦ **LCSS** 用 Stein 恒等式消除 Jacobian 迹的计算，提升 Score‑Based Diffusion 训练效率；⑧ **GAP** 使用 **域随机化 + 元‑RL** 大幅缩小自主渗透测试的迁移鸿沟；⑨ **GPU‑友好** 量化方案 **SKIM** 让 LLM 在 3‑bit甚至更低位宽下仍保持竞争性能。 |
| **强化学习 / 目标导向探索** | 3、40、46、56、57、58、62、64、68、69、71、72 | ① **ELEMENT** 跨尺度最大熵驱动的 **episodic‑lifelong** 探索框架，解决大规模状态空间下奖励稀疏和计算瓶颈；② **HyperMARL** 用 **Agent‑Conditioned Hyper‑Network** 替代参数共享产生的梯度干扰；③ **GRAM** 在同一网络中兼顾 **in‑distribution** 与 **out‑of‑distribution** 动力学的自适应适配；④ **Marvel** 将 **offline safe RL** 的价值函数预对齐、Lagrange 参数自适应，实现安全在线微调；⑤ **FedDW** 与 **FedDUAL** 通过 **权重/梯度一致性** 与 **自适应损失** 解决异构联邦学习中的数据不平衡；⑥ **LMDM** 引入 **潜在分子扩散** 建模 3D 分子结构，兼顾几何等变性与生成多样性；⑦ **MPO** 将 DPO 扩展到 **集合级对比**，在对齐大模型时显著提升偏差收敛速率。 |
| **联邦学习 / 边缘计算** | 8、16、26、53、55、57、60、63、66、72 | ① **GP‑FL** 在过空信道中直接从噪声梯度估计全局 Hessian，获得线性‑二次收敛；② **BEFL** 通过 **SLSQP、聚类+效用驱动** 的资源分配与客户端选择，实现能耗平衡；③ **FL‑Traffic‑Forecast** 案例展示在真实基站数据上，联邦学习在 **精度+可持续性** 两方面均优于中心化方案；④ 首次在 **水平/混合** 联邦场景实现 **Automated Feature Engineering**；⑤ **FedDUAL** 通过 **自适应损失 + 动态聚合** 解决标签倾斜；⑥ **CAFe** 用聚合历史更新消除对 **控制变量** 的依赖，显著降低通信压缩导致的偏差；⑦ **FMGP** 将 **固定均值 GP** 与预训练 DNN 结合，实现后置不确定性估计的高效推断。 |
| **生成模型 & 逆向问题** | 30、35、42、44、49、50、52、61、64、71、73、81（无） | ① **Sharpness‑aware** 记忆度量与正则化减轻生成模型的记忆泄露；② **SKIM** 通过 **混合精度 K‑means** 与 **通道位宽分配**，突破低位宽量化的性能瓶颈；③ **LMDM** 在潜在空间保留原子间力与局部约束，实现高质量 3D 分子生成；④ **Approximate Top‑k** 通过桶化策略提升稀疏采样的并行度；⑤ **NTD** 为 **网络安全** 场景提供 **图‑传输距离** 度量；⑥ **PipeBO** 将 **流水线并行** 融入批量贝叶斯优化，在实验资源受限的实验室环境下加速收敛；⑦ **Koopman‑AE** 系统评估不同损失与算子形式对学习动力系统的影响。 |

> **整体趋势**  
> 1. **理论驱动的模型表达分析**（如 CTDG 信息流框架、Hyperbolic 残差）正与 **多模态/跨域** 实践相结合。  
> 2. **自监督 + 对比学习** 在图、时序、结构健康、智能合约等多领域成为降低标注成本的标准做法。  
> 3. **能耗、通信、隐私** 再次成为联邦学习的核心约束，出现了 **Hessian 直接估计、能耗均衡、一次性聚合** 等创新思路。  
> 4. **大模型对齐** 与 **低位宽量化**、**多集合偏好优化** 共同推动 LLM 在资源受限环境下的部署。  

---

## 二、详细论文拆解

### 1. 动态图表示学习 & 图神经网络（共 7 篇）

| # | 题目 | 方法亮点 | 任务/数据集 | 实验结论 |
|---|---|---|---|---|
| **1** | **Expressivity of Representation Learning on Continuous‑Time Dynamic Graphs** | - 首次从 **Information‑Flow (IF)** 视角给出 CTDG 表达能力的 **理论框架**；<br>- 按 **图结构类型（长程、二部、社群）** 分类现有方法；<br>- 归纳 **预测式 / 对比式 SSRL** 在 CTDG 上的设计要点。 | CTDG 领域，合成 & 真实动态图（社交网络、交易网络） | 实证验证 IF 指标能够解释 **长程依赖捕获** 与 **结构兼容性** 的差异；对比了 8+ CTDG 方法在 **节点分类 / 链接预测** 上的强弱。 |
| **4** | **Residual Hyperbolic Graph Convolution Networks** | - 引入 **超曲率残差连接**，理论证明可保持初始节点信息；<br>- 使用 **产品流形** 与 **HyperDrop**（在超曲率空间注入高斯噪声）防止过拟合。 | 层次结构图（树、层级社交网络） | 在 Cora、PubMed 等数据集上，层数从 2‑8 增加时 **性能下降** 被显著抑制，超过传统 HGCN 10%+。 |
| **19** | **Dynamic Graph Representation with Contrastive Learning for Financial Market Prediction** | - **Embedding Enhancement (EE)** 捕获股票时间序列演化；<br>- **Contrastive Constrained Training (CCT)** 将静态关联图嵌入对比约束；<br>- 采用 **双向图注意力** 融合。 | NASDAQ、NYSE 股票数据（价位、成交量、行业关联） | 超越 TGL 基线（如 TGAT、EvolveGCN）平均 **RMSE 改善 12%**；消融表明 EE 与 CCT 均不可或缺。 |
| **21** | **Graph Neural Networks Need Cluster‑Normalize‑Activate Modules** | - **CNA**：<br>  1. **Cluster**：在每层构造超点（super‑node）聚类；<br>  2. **Normalize**：对每个聚类单独归一化；<br>  3. **Activate**：独立非线性激活。<br>- 参数量显著下降。 | 标准节点分类（Cora, CiteSeer, PubMed） & 图属性回归 | **Cora** 94.18% / **CiteSeer** 95.75% 正确率，超出 GAT、GraphSAGE 3‑5%。 |
| **24** | **Distance‑Adaptive Quaternion Knowledge Graph Embedding with Bidirectional Rotation** | - 在 **四元数空间** 对 **Head** 做右旋转、对 **Tail** 做逆旋转；<br>- 引入 **距离自适应平移** 兼顾语义匹配与几何距离；<br>- 形式化证明可表示 **复杂逻辑关系**（如对称、反对称、传递）。 | FB15k‑237、WN18RR 等 KG 完成基准 | 在 MRR、Hits@10 上均领先前代模型 3‑5% 以上。 |
| **31** | **MultiTASC++: A Continuously Adaptive Scheduler for Edge‑Based Multi‑Device Cascade Inference** | - **多设备级联调度**：轻量模型在本地，重模型在服务器；<br>- **连续自适应** 调整转发决策函数，实现 **吞吐量最大化 + 延迟可控**；<br>- 支持 **100+ 设备** 同时在线。 | 多设备视觉推理（人脸识别、目标检测）仿真 | 维持 95% 满意率的同时，整体准确率提升 2.3%（相较于固定阈值方案），并显著降低云端负载。 |
| **41** | **A History of Philosophy in Colombia through Topic Modelling** | - 使用 **动态主题模型** 对 70 年哲学期刊全文进行 **时序‑主题演化** 分析；<br>- 发现 **价值论、认识论、科学哲学** 为主流；<br>- 揭示 **德国语境**（Kant、Hegel）在拉美的持续影响。 | 哲学期刊文本（Ideas y Valores） | 结果提供一种 **计量人文** 方法，可迁移到其他语言/地区的哲学史研究。 |

### 2. 自监督 / 表征学习与可解释性（共 12 篇）

| # | 题目 | 方法要点 | 实验/数据 | 关键贡献 |
|---|---|---|---|---|
| **2** | **INRFlow: Flow Matching for INRs in Ambient Space** | - **直接在原始坐标空间** 学习 **Flow Matching**；<br>- 条件独立点式目标实现 **连续坐标预测**；<br>- 不依赖手工压缩器，实现 **域无关**。 | Images（MNIST、CIFAR‑10）、3‑D 点云、蛋白质结构 | 在所有模态上均优于 **Two‑Stage** 基线，尤其在 **Protein** 上提升 8%–12%。 |
| **6** | **What Do Machine Learning Researchers Mean by “Reproducible”?** | - 对 **可复现性** 文献进行 **八大主题** 分类；<br>- 追溯到 90 年代前的先驱工作。 | 综述 200+ 论文 | 为后续 **可复现性基准** 与 **评估框架** 提供概念清晰度。 |
| **9** | **Transferring self‑supervised pre‑trained models for SHM data anomaly detection with scarce labeled data** | - SSL‑预训练 + 少量标注 **微调**；<br>- 对比 **SimCLR、MoCo、BYOL** 在桥梁传感数据上的表现。 | 两座在役桥梁多传感器数据 | 在 F1 上提升 **15%‑22%**，展示 SSL 在 **工业监测** 中的潜力。 |
| **12** | **Final‑Model‑Only Data Attribution with a Unifying View of Gradient‑Based Methods** | - 只利用 **最终模型**；<br>- 将 **进一步训练** 视为 “黄金标准”，统一 **Influence Function**、**Grad‑∗** 等梯度方法的近似。 | 表格、图像、文本分类模型 | 实证显示 **一阶近似** 随训练步数退化，二阶（Influence）更稳但精度略低。 |
| **13** | **Graph Disentangle Causal Model (GDC)** | - 将 **特征解耦** 为 **Adjustment** 与 **Confounder**；<br>- 三路 **图聚合**（adjust, conf, counter‑conf）；<br>- 采用 **因果约束** 保证解耦合理。 | 两个网络化观测数据集（社交网络、医学网络） | 与传统 GNN‑ITE 方法相比，误差下降 **10%‑18%**，有效抑制隐藏混淆偏差。 |
| **15** | **JANUS: A Difference‑Oriented Analyzer For Financial Centralization Risks in Smart Contracts** | - 通过 **状态差异**（特权账户 vs 普通账户）检测财务中心化风险；<br>- 采用 **变量摘要 + 状态遍历** 减少状态空间。 | 540 合约基准 + 33,151 实际合约 | 检测准确率提升 **≈ 13%**，发现 2 类已有工具漏检的风险。 |
| **18** | **Local Curvature Smoothing with Stein’s Identity for Efficient Score Matching** | - 用 **Stein 恒等式** 替代 Jacobian trace；<br>- **LCSS** 同时提供正则化与计算加速。 | 多种图像生成基准（CIFAR‑10、ImageNet、1024×1024） | 在 FID、Inception Score 上匹配 **Denosing Score Matching**，且 **训练时间降低约 40%**。 |
| **22** | **Space to Policy: Scalable Brick Kiln Detection and Automatic Compliance Monitoring with Geospatial Data** | - 基于 **Planet Labs 中分辨率影像** 与 **YOLO‑style** 检测 30 638 砖窑；<br>- 自动比对 **印度政策** 实现合规性评估。 | 印度五省遥感数据 | 检测 Recall 0.92，且能够捕捉政策执行差异，提供 **可复制的政府‑AI** 工作流。 |
| **25** | **Mind the Gap: Towards Generalizable Autonomous Penetration Testing via Domain Randomization and Meta‑RL** | - **Real‑to‑Sim‑to‑Real** 管线；<br>- **LLM‑驱动的域随机化** 生成多样化模拟环境；<br>- **Meta‑RL** 加速跨场景适应。 | 多个漏洞虚
