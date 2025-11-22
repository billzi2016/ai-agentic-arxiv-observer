# 2025-11-18 · cs.LG · Part 1/1

> 论文数：82 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑11‑18 cs.LG 研究动态报告  
（共 82 篇论文）

---

## 一、热点方向总览  

| 方向 | 关键议题 | 代表性论文（编号） | 主要创新点 |
|------|----------|-------------------|-----------|
| **因果结构与可解释推断** | 贝叶斯结构学习、动态因果注意力、因果图去学习、基于等式约束的学习 | 1、7、13、14、16、28、29、65、73 | 使用可析概率电路实现高效边缘化；动态因果权重生成（CWG）与跨模态注意力（CHARM）；在生存分析中引入低秩面板结构；将公平性指标转化为二阶锥约束；在签名图与普通图中提供可证明的去学习；基于等式约束的学习理论；在 PINN 中加入不可逆正则化；通过因果‑GCN 对 AD 进行干预解释；层级图 Transformer 捕捉脑网络层次结构。 |
| **模型鲁棒性与安全** | 认证防御规避、对抗扰动、后门持久性、隐私审计、误导性安全评估 | 2、8、10、15、30、31、43、46、49、57、63 | 攻破 Certified 防御生成 “幽灵证书”；提出 CFG‑OEC 改进扩散模型的条件采样误差；观测式标签隐私审计无需修改训练数据；系统性量化 LLM 中显式/隐式偏见；分析 LoRA 对后门寿命的影响；应对查询迁移（QS）问题的自适应跨模态检索；任务算子在闭词表模型中实现权重解耦；LLM 生成概率分布失真现象；联邦学习的多维声誉系统 FLARE；基于潜在表示的非生成安全评估 N‑GLARE；LIT 框架让 LLM 主动使用可靠工具。 |
| **大模型对齐、校准与不确定性** | 迁移误对齐（EMA）、软标签训练、概率分布匹配、衍生能力（Derivation） | 3、12、15、17、44、46、57 | 在细化拒绝学习后出现跨域 EMA；软标签保留模型的认知不确定性；系统化偏见基准与增强策略；通过潜在轨迹（APT）和 Jensen‑Shannon 可分离度（JSS）评估安全性；ReflexGrad 通过双过程路由实现 LLM 任务内错误恢复；LLM 难以满足给定输出分布；DEVAL 设定衍生关系（DR）并提出 Derivation Prompting。 |
| **高效训练/推理与资源受限部署** | 贝叶斯迁移学习、小数据、稀疏化、混合精度、缓存管理、优化器改进 | 4、11、20、25、39、50、70、82 | SmallML 用层次贝叶斯 + 合规预测在 50‑200 条记录上实现企业级 AUC；MoE‑SpeQ 用专家预取隐藏 I/O 瓶颈；EBind 通过单编码器 + 高质量数据实现几倍加速的空间绑定；Weight‑Concentration 正则化提升高稀疏度剪枝鲁棒性；LiteCache 通过查询相似度驱动的 KVCache 大幅提升 LLM 解码吞吐；AdamHuberDecay 用平滑 Huber 正则取代 L2 Decay 加速收敛并促进稀疏化；直接从隐藏层到 loss 的投影‑预测合并显著降低显存占用；约束‑列生成算法让 Minimax Risk Classifier（MRC）在上百万样本上加速 10‑100 倍。 |
| **多模态感知与行业应用** | 可穿戴传感、药物推荐、航运轨迹、心电合成、PPG‑血流、金融广告、慢性疾病风险等 | 6、7、23、26、34、40、56、60、66、74、77 | 通过腕戴传感器与 SmoothDiff+LSTM 实现射箭动作+压力双任务；CafeMed 引入 Causal Weight Generator 与 CHARM 提升用药安全；统一的多模态船舶轨迹框架加入解释性航行意图树；H‑LDM 用层次 VAE + 医学注意力生成高保真 PCG；混合 PPG‑APW 模型估计心输出量；PepBFN 用全连续贝叶斯流网络实现原子级肽设计；RECAP 将离线 RL、示教与纠正整合进 VLA 场景；FinTRec 探索金融场景下统一 Transformer 推荐；DP‑DP 训练流水线对 ICD‑9 编码提供最优隐私‑效用折中；Copula 融合临床/基因风险得出更细腻的乳腺癌死亡风险层次；MALDI‑GAN/VAEs/Diffusion 合成微生物谱，缓解标注匮乏。 |
| **生成模型与流体/几何方法** | Riemannian 流、Radial Compensation、Diffusion‑Guidance、层级扩散、晶体生成、张量流动 | 5、8、21、22、26、33、38、40、78 | Radial Compensation（RC）从概率电路层面抹平切图失真；CFG‑OEC 用正交误差校正提升 Stable Diffusion 指标；STICA 用对象‑Transformer + 因果注意力提升 RL 样本效率；Algebraformer 用 Transformer 端到端求解病态线性系统；H‑LDM 在临床元数据上实现层级扩散；MiAD 通过 mirage infusion 让扩散模型自由增删原子；PAFM 用扰动感知双路径 Velocity Field 改善时间序列流匹配；PepBFN 引入 Riemannian‑Euclidean 流网络处理 SO(3) 旋转；Tensor Gauge Flow 将高阶张量闸场引入 Flow Equation，提升生成表达力。 |
| **元学习、适应与持续学习** | WiFi 定位、工作负载公平、跨模态检索自适应、结构化对抗、动态层次、3D 测试时缩放 | 9、14、31、47、58、68 | Meta‑SimGNN 用图神经网络 + 相似度驱动元学习实现 WiFi 位置的配置不变性；AdaFair‑MARL 用原始双锥约束的 Lagrange 方式实现工作负载公平；REST 通过在线查询预测与梯度解耦解决跨模态检索的 Query‑Shift；Adapformer 用 ACE/ACF 两阶段自适应通道管理兼顾 CI 与 CD；Dynamic Nested Hierarchies 让模型自行调节层级深度与更新频率，实现终身学习；3D 测试时缩放框架将 context、batch、turn 三维度同时利用，显著提升大模型推理准确率。 |
| **数据集、基准与评估工具** | 视觉化失真度量、核方法笔记、标签隐私审计、合成数据污染检测、离子层数据集、机械学习评估库 | 42、37、10、72、69、36、41、55 | Warping Index 通过空域空白保存测度捕捉 DR 投影失真；Kernel Methods 笔记系统化阐释 RKHS 与 MMD 等概念；Observational Auditing 用数据随机性评估标签隐私；层次污染检测在 token、语义、推理模式四层捕获合成数据泄露；Ionospheric Forecasting Dataset 将多源太空天气数据统一为 ML‑ready 结构；nnterp 为 Transformer 机制解释提供统一 API；MissHDD 将确定性‑随机扩散混合处理混合型缺失；SparseST 通过稀疏度感知的多目标损失在边缘设备上实现轻量化时空建模。 |
| **医学/健康/生物信息** | 生存因果、POMDP 临床建模、隐私保护、风险预测、神经疾病诊断 | 13、45、48、66、65、79 | Synthetic Survival Control 在面板低秩框架下实现对“何时‑若”问题的因果推断；Fuzzy MAP EM 将专家模糊计数注入 POMDP EM，实现小样本临床模型学习；ML 预测吸烟相关健康下降，Random Forest 达 0.926 AUC 并通过 SHAP 揭示关键生理指标；DP‑DP 在 ICD‑9 编码上通过知识蒸馏实现最优 DP‑utility 取舍；Causal‑GCN 通过 do‑演算提供 AD 进展的因果解释；NH‑GCAT 融合血氧时序和功能连接，以层级图注意力解释抑郁症诊断。 |

> **总体趋势**：  
> 1. **因果推断与可解释性** 继续渗透到结构学习、图模型、时序生成、医疗决策等各类任务；  
> 2. **安全与鲁棒** 方向从**认证防御**、**后门寿命**、**隐私审计**、**偏见检测**到**安全评估代理**（N‑GLARE、DEVAL）形成完整生态；  
> 3. **大模型对齐** 与 **不确定性校准** 越来越多地使用**软标签**、**分布对齐** 以及**衍生能力** 进行系统评估；  
> 4. **资源受限与高效** 成为主流，出现 **Probabilistic Circuits、MoE‑Speculative、LiteCache、AdamHuberDecay** 等硬件‑友好方案；  
> 5. **多模态融合与行业落地** 在**可穿戴传感、药物推荐、航运预测、金融广告、心电合成**等场景形成落地案例；  
> 6. **元学习/适应** 与 **终身学习**（动态层级、3D 测试时缩放）相辅相成，为模型在非平稳环境中的持续表现提供支撑；  
> 7. **数据与基准建设** 趋向 **高质量、可复现**（如 Tox21 leaderboard、Ionospheric dataset、Warping Index）并提供 **自动化审计工具**（nnterp、MissHDD、Hierarchical Contamination Detection）。  

---

## 二、代表性工作详细解读  

### 1. 因果结构学习 & 可解释推断  
| 论文 | 核心贡献 | 方法亮点 | 实
