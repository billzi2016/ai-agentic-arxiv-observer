# 2024-08-06 · cs.LG · Part 1/1

> 论文数：42 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑08‑06 cs.LG 每日研究动态报告**  
（共 42 篇论文，约 5300 字，信息全部来源于摘要，未作任何捏造）

---

## 一、热点主题概览

| 主题 | 代表性论文（编号） | 研究动机 | 主要贡献 |
|------|-------------------|----------|----------|
| **训练/推理效率与模型压缩** | 1、4、5、8、14、16、18、19、23、30、31、33、35、38、39、40 | 计算资源、显存、通信成本持续成为深度学习的瓶颈。 | ① **Metric‑driven mixed‑precision**（1）提供基于度量的数值选取流程，可在语言模型上实现 8‑bit 训练；② **Marcus Mapping**（4）将稀疏矩阵映射为双随机图，兼顾稀疏性和最优传输；③ **Confidence‑tensor ensemble**（5）通过跨类置信度张量实现少量基学习器的强集成；④ **光谱一致性 + WIME**（8）实现宽带电磁场 surrogate 在未见波长上的高精度；⑤ **TSC**（14）用随机遮罩+对比约束双向抑制 GCN 过平滑；⑥ **FedBAT**（16）在本地训练阶段直接学习二值化模型更新；⑦ **FedMRN**（18）用 1‑bit mask + 随机噪声表达本地梯度；⑧ **StreamiNNC**（19）利用卷积移位不变性实现在线流式 CNN 推理；⑨ **Compute‑optimal test‑time scaling**（23）提出按 Prompt 难度自适应分配 FLOPs；⑩ **RHiOTS**（30）系统化评估层次时间序列预测算法的鲁棒性；⑪ **DCDL**（31）把分布学习嵌入深度聚类并给出理论分析；⑫ **KL‑导向校准**（33）指出传统校准不足，以 KL 最小化实现更可信概率；⑬ **GP surrogate for EV battery**（35）用高斯过程提供带不确定性的 crash 预测；⑭ **LLM 时序异常检测**（38）通过提示工程让 GPT‑4/ LLaMA 3 具备竞争力；⑮ **EEG‑ViT 与 Depthwise‑Separable CNN**（39、40）显著提升基于 EEG 的视线预测。 |
| **联邦学习与去中心化协作** | 10、16、18、41 | 数据隐私、跨边缘设备的协同训练是工业化部署的关键。 | ① **Crop‑Yield FL**（10）对比中心化 & 去中心化（环/网）拓扑，展示 > 97% 的预测精度并把响应时间削减约 75%；② **FedBAT**（16）通过可学习二值化直接在本地训练中压缩通信；③ **FedMRN**（18）用掩码 + 随机噪声实现 1‑bit 更新并附带强收敛理论；④ **FLASH**（41）把 Federated Learning 与 Retrieval‑Augmented Generation 结合，实现社交网络私密查询聊天机器人。 |
| **持续学习、鲁棒决策与安全** | 3、13、17、21、34、36 | 面对不断变化的环境或对安全性要求极高的系统，传统一次性训练已难以胜任。 | ① **Big World Simulator**（3）提出“大‑小代理”实验框架与两大设计准则，呼吁更真实的持续学习基准；② **Certifiably robust policies**（13）在参数化 MDP 与 IMDP 两层不确定性上给出 PAC 可靠性保证；③ **Attention‑based meta‑optimizer**（17）使用 Transformer 学习权重更新规则，显著降低遗忘；④ **HMILnet**（21）通过局部图推理实现大规模恶意实体检测，突破了可扩展性瓶颈；⑤ **Sequential Conditional Transport**（34）将因果图与 OT 融合用于可解释的个体公平反事实；⑥ **DPO 多价值标度**（36）给出理论 scaling law，解释在多元价值学习时的泛化难度。 |
| **图神经网络、图结构学习与 Prompt 技术** | 14、15、20、26、31 | 图结构数据在社交、脑成像、定位等场景中日益重要，如何提升 GNN 表达力与训练效率是核心。 | ① **TSC**（14）提供两侧约束（随机遮罩+对比）解决 GCN 过平滑；② **RELIEF**（15）将 Prompt 视作离散+连续动作，使用 RL 优化节点选择与特征 Prompt；③ **GCA‑MUSIC**（20）在部分校准稀疏子阵列上利用差分共阵列实现超自由度 DOA 估计；④ **MLC‑GCN**（26）通过层次时空特征生成多级连接体，实现 AD 早期诊断并具可解释性；⑤ **Deep Clustering via Distribution Learning**（31）把分布学习理论化并提出 Monte‑Carlo 边缘化，用于无监督聚类。 |
| **大语言模型（LLM）新范式** | 2、23、27、36、38、41 | LLM 已从语言理解转向多模态、合成、推理与价值对齐等更广阔的应用空间。 | ① **HARMONIC**（2）利用大模型 fine‑tune 生成隐私‑友好的 tabular 合成数据，并提出 DLT/ LLE 隐私/性能指标；② **Compute‑optimal test‑time scaling**（23）证明在固定 FLOPs 下，适配不同 prompt 难度可比 14× 更大的模型更有收益；③ **LAMPO**（27）把 LLM 视作偏好机，对每个 demonstration 做二元比较，再聚合成序数分类，突破上下文长度限制；④ **DPO 多价值 scaling**（36）给出理论框架阐明在多价值学习中的泛化极限；⑤ **LLM 时序异常检测**（38）通过精心 Prompt（in‑context + chain‑of‑thought）让 GPT‑4 达到与专用检测器相当的水平并通过指令微调提升 LLaMA 3；⑥ **FLASH**（41）将 LLM 与 Federated Learning 结合，提供社交网络私密查询的 RAG 系统。 |
| **数据隐私、合成与蒸馏** | 2、25、28、29、33 | 生成式模型在隐私敏感数据上容易泄露，如何在保留效能的同时降低风险是热点。 | ① **HARMONIC**（2）通过 k‑最近邻指令构造让模型记住“结构而非数据”，并用 DLT 量化隐私风险；② **Diff‑Noise‑Adv‑DA**（25）把 diffusion 噪声转化为跨域信息载体，提高跨用户 HAR 适配性；③ **PAD**（28）在数据蒸馏阶段引入信息对齐（裁剪低层特征、只用深层），显著提升匹配‑based 蒸馏效果；④ **Generalized Gamma Belief Network**（29）将线性 GBN 拓展为非线性生成模型，并用 Weibull 推断网络完成变分学习；⑤ **Probabilistic Scores & KL‑优化**（33）指出单纯校准不足，以 KL 最小化直接对齐预测分布。 |
| **物理仿真、跨尺度建模与数值加速** | 6、7、8、32、35 | 多尺度 PDE 与仿真在航空、能源、燃烧等领域仍需高效数值方法。 | ① **KA‑PointNet**（6）把 Kolmogorov‑Arnold 网络嵌入 PointNet，对不规则几何流场进行端到端预测，显著提升压阻与升力计算精度；② **Data‑driven stochastic closure**（7）将 Fourier Neural Operator 与 Score‑based Diffusion 结合，提供非局部、随机的 PDE 闭合模型；③ **Broadband EM surrogate**（8）提出光谱一致性概念并用 Wave‑Informed Multiplicative Encoding 让模型在未见波长上误差下降 71%；④ **TVD‑NN closure**（32）在训练时强制 NN 参数满足 TVD 约束，防止燃烧模拟中出现非物理振荡；⑤ **GP surrogate for EV battery**（35）利用高通量 FE + 高斯过程构建带不确定性的 crash 性能预测模型。 |
| **时序、信号恢复与多模态预测** | 9、11、12、25、30、38、39、40 | 传感器网络、医疗信号、时间序列异常检测等领域对时序建模有强需求。 | ① **CDGCN**（9）利用张量 M‑product 将空间‑时间卷积统一为单一张量图卷积，并加入微分平滑正则；② **Self‑adaptive reward shaping**（11）用 Beta‑分布 + KDE + RFF 为稀疏奖励生成自适应 shaping，提升 RL 样本效率；③ **Deep RL for autonomous driving**（12）比较 DQN 与 PPO，在交叉路口等复杂交通场景显著优于传统规则；④ **Diff‑Noise‑Adv‑DA**（25）通过 diffusion 噪声实现跨用户 HAR 域适配；⑤ **RHiOTS**（30）提供层次时间序列预测鲁棒性评估框架并发现传统统计模型在多数扰动下更稳健；⑥ **LLM 时序异常检测**（38）已在前述“LLM 新范式”中列出；⑦ **EEG‑ViT / EEG‑DCViT**（39、40）分别研究卷积核大小、Depthwise‑Separable CNN 与聚类预处理对基于 EEG 的视线预测的影响，分别将 RMSE 降至 53 mm 与 51.6 mm。 |
| **教育与可解释系统** | 37、42 | 机器学习教育与人机交互的可解释性是推动技术落地的关键。 | ① **HCI‑Datasets in Project‑Based Courses**（37）系统总结了在本科项目式课程中引入 HCI 数据集的教学案例，展示了学生参与度与技能提升；② **MicroXercise**（42）在远程康复中加入多维 DTW 与归因解释，显著提升特征互信息与连续性指标（分别提升 39% 与 42%）。 |

---

## 二、重点方向深度
