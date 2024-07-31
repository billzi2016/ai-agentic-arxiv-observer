# 2024-07-31 · cs.AI · Part 1/1

> 论文数：39 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑07‑31 cs.AI 研究动态报告  
（共计 39 篇论文）

---

## 一、整体概览与热点方向  

本日 cs.AI 版块呈现出 **四大热点**：

| 序号 | 热点方向 | 关键技术/关键词 | 代表性论文（编号） |
|------|----------|----------------|-------------------|
| 1 | **医学影像与临床 AI** | 超分辨 OCT、自动报告审计、机器人强化学习、视觉‑语言大模型 | ① Automated Quantification of Hyperreflective Foci； ⅱ Image‑Based Deep RL； ⅲ Quality Control for Radiology Report Generation； ⅳ MetaOpenFOAM（跨领域） |
| 2 | **时序预测 & 动态建模** | 频域变换与跨变量注意力、分段时间序列一致性学习、情感分布式 ODE | ② Fi²VTS； ⅳ Con4m； ⑥ Dual‑Constrained Dynamical Neural ODE |
| 3 | **检索增强生成 (RAG) 与知识图谱融合** | 多层知识金字塔、零‑shot KG 推理、LLM‑多工具代理、知识‑驱动的多模态检索 | ③ PolyRAG； ④ MetaOpenFOAM（RAG+LLM）； ⑦ Tree‑of‑Traversals； ⑩ RagVL； ⑪ KemenkeuGPT |
| 4 | **大型语言模型（LLM）体系结构与效率** | 多模态大模型、稀疏 expert、KV‑缓存压缩、工具库自适应、跨语言/跨模态能力 | ⑧ EKLF（控制模型驱动图）； ⑭ Parallel BFGP； ⑮ FSSC（联邦学习+Swin Transformer）； ⑯ Operator‑based Semantics； ⑲ Tulip Agent； ⑳ Llama 3 Herd； ⑳⑥ MoMa； ⑳⑧ Finch； ⑳⑨ SmileyNet（趣味实验） |

> **趋势**：  
> 1. **跨模态、跨域 RAG** 正在从“检索‑生成”向“检索‑推理‑自适应”演进。  
> 2. **模型效率**（稀疏专家、并行搜索、KV‑压缩）成为硬件受限场景的关键突破口。  
> 3. **医学/健康 AI** 逐步从 “诊断‑预测” 向 “可解释‑质量控制‑自动化工作流” 转变。  
> 4. **伦理与安全**（AI 政策、误导性解释、形式化义务）与技术创新同步出现，形成“技术‑治理”双向驱动格局。

---

## 二、代表性工作深度解读  

### 1. 医学影像与临床 AI  

| 编号 | 论文标题 | 主要贡献 | 方法要点 | 实验与结果 |
|------|----------|----------|----------|------------|
| 【1】 | Automated Quantification of Hyperreflective Foci in SD‑OCT With Diabetic Retinopathy | 首个 **全自动** 量化 OCT 中高反射斑点（HF）的系统，提供体积、大小、位置等临床指标 | ① ROI 生成：形态学重建 + 直方图聚类 ② HF 估计：基于 component tree 的极值区域提取 ③ 两条平行流水线合并得到最终分割 | 在 40 例 NPDR / PDR / DME 患者的 3D SD‑OCT 数据上，Dice≈70%，相关系数 r≈0.99，证明量化精度足以支撑临床评估 |
| 【5】 | Image‑Based Deep Reinforcement Learning with Intrinsically Motivated Stimuli | 引入 **内在动机**（novelty、surprise）提升稀疏奖励环境下的机器人连续控制学习效率 | NaSA‑TD3：在 TD3 基础上加入自编码器产生的内在刺激；使用像素输入（image‑based）直接学习 | 在仿真和真实机器人任务中均显著超越 SOTA 图像‑RL 方法，且无需预训练或人类示范 |
| 【18】 | Quality Control for Radiology Report Generation Models via Auxiliary Auditing Components | 为自动放射报告生成加入 **模块化审计组件**（疾病分类器），实现生成文本的语义可信度过滤 | 将 disease‑classifier 当作 **Auxiliary Component (AC)**，基于其置信度对生成报告进行筛选 | 在 MIMIC‑CXR 上，过滤后 F1 提升显著；利用 AC 置信度进一步提升审计效果 |
| 【4】 | MetaOpenFOAM: an LLM‑based multi‑agent framework for CFD | 将 LLM 多代理协作与 **RAG** 相结合，实现仅靠自然语言完成 **CFD**（网格前处理、求解、后处理）全流程 | 采用 MetaGPT 组装线 + LangChain 检索 OpenFOAM 教程；八项 CFD 任务平均成本 $0.22，成功率 85% | 对比消融实验表明每一模块（多代理、RAG）均对成功率有贡献；低随机性 LLM 更稳健 |
| 【17】 | TRGR: Transmissive RIS‑aided Gait Recognition Through Walls | 首次将 **透射式 Reconfigurable Intelligent Surface (RIS)** 与 RF 步态识别相结合，实现穿墙身份辨认 | 利用 RIS 增强 CSI 幅度；残差卷积网络 (RCNN) 进行特征学习；交替优化 RIS 配置 | 在混凝土墙穿透实验中，平均识别率 97.88%，显示 RIS 在低 SNR 场景的潜在价值 |

> **小结**：医学/健康 AI 正在从单一影像分割向 **全链路自动化**（从图像预处理、报告生成，到质量审计）拓展；同时，引入 **物理增强**（如 RIS）与 **内在动机** 的 RL，展示跨学科创新的趋势。

---

### 2. 时序预测与动态情感建模  

| 编号 | 论文标题 | 主要贡献 | 方法要点 | 实验与结果 |
|------|----------|----------|----------|------------|
| 【2】 | Fi²VTS: Time Series Forecasting Via Capturing Intra‑ and Inter‑Variable Variations in the Frequency Domain | **频域视角** 同时捕获变量内部与跨变量波动，显著降低计算复杂度 | Fi²VBlock：① Frequency Transform 将时序映射至频域 ② 实部/虚部 **Frequency Cross Attention** 捕捉 intra‑variation ③ Inception block 捕获 inter‑variable 关联；残差结构防止梯度退化 | 计算复杂度从 O(L²) → O(L)；在两大基准数据集上超越所有对比模型 |
| 【33】 | Con4m: Context‑aware Consistency Learning Framework for Segmented Time Series Classification | 针对 **多类时段长度不一 (MVD)** 的分段 TSC，引入上下文一致性学习以利用相邻段落的依赖关系 | ① 数据层面：使用上下文先验约束 ② 标签层面：一致性正则化解决标注边界噪声 ③ 通过 **Con4m** 框架实现双层一致性 | 在多个公开数据集上显著提升分类准确率，尤其在边界噪声较大的任务中表现稳健 |
| 【6】 | Dual‑Constrained Dynamical Neural ODEs for Ambiguity‑aware Continuous Emotion Prediction | 将 **情感模糊性** 表示为 **情感分布**（极性/价值），并对其随时间演化进行建模 | 使用 Neural ODE 参数化的 **CD‑NODE** 估计分布参数；加入双约束保证输出分布合法（范围约束） | 在 RECOLA 数据集上多指标（CCC、RMSE 等）均实现 “非常有前景” 的表现 |

> **小结**：时序建模正从 **时域 → 频域**、**离散 → 连续** 迁移，尤其强调 **跨变量/跨段落上下文** 与 **不确定性（情感模糊）** 的显式建模。Future work 可能聚焦 **频域‑分布混合** 与 **多任务联合学习**。

---

### 3. 检索增强生成 (RAG) 与知识图谱融合  

| 编号 | 论文标题 | 主要贡献 | 方法要点 | 实验与结果 |
|------|----------|----------|----------|------------|
| 【3】 | Knowledge Pyramid Construction for Multi‑Level Retrieval‑Augmented Generation | 提出 **三层知识金字塔**（本体 → KG → 文本块）实现 **精度‑召回平衡** 的 RAG 框架 **PolyRAG** | 跨层增强（跨层检索）+ 跨层过滤（KG 压缩）+ 瀑布式检索（从上到下） | 在学术与金融两大特定领域基准上，击败 19 种 SOTA 方法；对 GPT‑4 进行增强后 F1 提升 395%（0.1636 → 0.8109） |
| 【4】 | MetaOpenFOAM: an LLM‑based multi‑agent framework for CFD | 将 **MetaGPT 组装线** 与 **RAG**（OpenFOAM 教程检索）相结合，实现自然语言驱动的 CFD 全流程 | 多代理分工（网格、求解、后处理）+ LangChain 检索模块 | 8 项 CFD 任务通过率 85%，单次成本 $0.22；消融实验证实 RAG 与多代理均是关键 |
| 【7】 | Tree‑of‑Traversals: A Zero‑Shot Reasoning Algorithm for Augmenting Black‑box LLMs with Knowledge Graphs | **零样本** 将 KG 接入 **黑盒 LLM**，通过树搜索与 **KG 动作** 实现高置信度推理路径 | 为 LLM 设计 KG 接口动作 + 交叉树搜索算法 | 在两个 QA 基准上显著提升 QA 与 KG‑QA 成绩 |
| 【10】 | MLLM Is a Strong Reranker: Advancing Multimodal Retrieval‑augmented Generation via Knowledge‑enhanced Reranking and Noise‑injected Training | 将 **多模态大模型** 作为 **检索后排序器**，并通过 **噪声注入** 提升对噪声对应的鲁棒性 | ① 指令微调让 MLLM 学会排序 ② 对图像特征注入视觉噪声（数据层、Token 层） | 在两个多模态 RAG 数据集子集上，检索‑生成整体性能显著提升 |
| 【11】 | KemenkeuGPT: Leveraging a Large Language Model on Indonesia's Government Financial Data and Regulations to Enhance Decision Making | 将 **LangChain + RAG** 与 **中文 LLM** 融合，面向公共财政决策 | 收集 2003‑2023 年财政、统计、IMF 数据 → 通过 Prompt Engineering、微调提升语义匹配 | 人工评估和 LLM 评估显示准确率从 35% → 61%，Faithfulness 73%，在实际政策讨论中获专家肯定 |
| 【12】 | Multi‑agent Assessment with QoS Enhancement for HD Map Updates in a Vehicular Network | 使用 **单代理 Q‑learning** 迁移到 **多代理** 环境，缩减状态‑动作空间，提高 HD Map 传输 QoS | 多代理协同学习不同奖励函数（单车/全网） | 在语音、视频、HD Map、Best‑effort 四类业务中，延迟分别降低 40.4%‑12% |
| 【13】 | eSPARQL: Representing and Reconciling Agnostic and Atheistic Beliefs in RDF‑star Knowledge Graphs | 为 **RDF‑star** 中的元声明（关于声明的声明）提供 **四值逻辑** 查询语言 **eSPARQL** | 扩展 SPARQL‑star，新增 FROM 子句处理冲突信念；支持查询、聚合、冲突检测、信念嵌套 | 通过四个用例验证可表达信念查询、冲突检测等功能 |
| 【21】 | CEAR: Automatic construction of a knowledge graph of chemical entities and roles from scientific literature | 将 **Chebi 本体** 与 **LLM** 结合，实现化学实体及其角色的自动抽取与 KG 构建 | ① 用 Chebi 注解语料增强训练 ② 微调 LLM 进行实体/角色识别 ③ 两阶段抽取→KG（CEAR） | 在 8,000 篇 ChemRxiv 文献上实现高精/召回，生成的 KG 能补足 ChEBI 的覆盖缺口 |
| 【22】 | UMMAN: Unsupervised Multi‑graph Merge Adversarial Network for Disease Prediction Based on Intestinal Flora | 首次将 **多图 GNN** 与 **对抗学习** 用于肠道微生物多源疾病预测 | 原始图 + 随机扰动图 + Node Feature Global Integration (NFGI) + 对抗+混合注意力损失 | 在 5 个 OTU 数据集上表现优于现有方法，证明能捕获微生物间的隐式关联 |
| 【24】 | Artificial Intelligence Approaches for Energy Efficiency: A Review | 综述 **AI（特别是多代理）** 在智能建筑与能源管理中的应用，划分为 **直接** 与 **间接** 两类 | 讨论 AI‑IoT‑大数据的协同、异常检测、智能能耗管理等 | 为后续在能源领域的 AI 系统设计提供全景视角 |
| 【28】 | The Llama 3 Herd of Models | 发布 **405 B 参数** 的大模型系列（多语言、代码、推理、工具使用），并对 **多模态**（图像/视频/语音）进行 **组合式** 集成实验 | 对比 GPT‑4 在众多任务上表现相当；发布 Llama Guard 3 做安全过滤 | 虽未全面开放，但模型、代码及评测已公开，预示大模型开放生态的进一步成熟 |
| 【26】 | MoMa: Efficient Early‑Fusion Pre‑training with Mixture of Modality‑Aware Experts | 为 **混合模态早融合** 设计 **Modality‑aware MoE**，显著降低 FLOPs 耗费 | 将专家划分为专属文本/图像子组，内部路由保持语义适配；与 MoD 组合进一步压缩 | 在 1 trillion token 训练预算下，MoMa‑1.4 B 在 FLOPs 上整体 3.7× 节约，且保留或提升预训练效果 |
| 【27】 | Tulip Agent – Enabling LLM
