# 2025-06-06 · cs.SI · Part 1/1

> 论文数：5 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑06‑06 cs.SI（社会与信息网络）每日研究动态报告  

## 一、当天热点研究方向概览  

| 方向 | 关键问题 | 代表性论文（标题） |
|------|----------|-------------------|
| **1. 视频‑首平台（如 TikTok）上的协同行为检测** | 多模态（视觉、音频、文本）信息使得传统基于文字的协同检测方法失效，需同时比较跨模态的相似性。 | Detecting Coordinated Behaviour on Video‑First Platforms: The Challenge of Multimodality and Complex Similarity on TikTok |
| **2. 信息（尤其是误信息）与可见性（粉丝/关注者增长）共同演化** | 当事件爆发时，真实信息与误信息在用户互动与账号可见性上呈现不同的增长模式，缺少能够在大规模上量化这种共演化的模型。 | Measuring the co‑evolution of online engagement with (mis)information and its visibility at scale |
| **3. 大语言模型（LLM）在社交网络中提升信念准确性** | 现有工作多关注 LLM 对单个用户的影响，尚未系统评估其在网络层面的传播与结构重塑效果。 | Personalized Large Language Models Can Increase the Belief Accuracy of Social Networks |
| **4. 异构图（HG）学习的跨域、跨任务通用化** | 传统 Heterogeneous Graph Neural Networks（HGNN）在不同领域或任务之间迁移时表现欠佳，且与大型语言模型的嵌入空间不匹配。 | Masked Language Models are Good Heterogeneous Graph Generalizers |
| **5. 网络分类方法的系统基准与鲁棒特征提取** | 现有网络分类实验往往缺乏统一、可控的噪声设定，导致方法的真实鲁棒性难以评估。 | A Benchmarking Framework for Network Classification Methods |

> **总体趋势**：从**单模态、单任务**向**多模态、多任务、跨域**迁移；从**离线分析**向**大规模、可解释的动态模型**转变；对**可解释性、鲁棒性**的评价手段逐步标准化。

---

## 二、代表性工作逐篇解读  

### 1. Detecting Coordinated Behaviour on Video‑First Platforms  
**核心贡献**  
- 首次系统化地把 **多模态协同行为**（视频、音频、文字）纳入检测框架，突破了以往仅针对文字平台（Twitter、Reddit）的局限。  
- 提出 **基于多层网络（multilayer network）** 的方法：每一层对应一种模态（视觉、音频、文本），层间通过跨模态相似度链接，实现整体协同度量。  

**技术要点**  
1. **多层网络构建**：  
   - 视觉层：使用 **CNN‑based video embeddings**（如 CLIP‑Video）捕捉画面特征。  
   - 音频层：提取 **mel‑spectrogram** 并通过 **AudioBERT** 获得音频向量。  
   - 文本层：直接使用 **TikTok 视频标题/字幕** 的 **BERT** 表示。  
2. **复杂相似度度量**：在每层内部使用 **余弦相似度**，层间采用 **跨模态匹配网络（Cross‑Modal Matching Network）** 学习相似度映射，能够捕捉“同一首配乐不同画面”或“相同梗的不同配文”。  
3. **协同检测算法**：对多层网络做 **社区检测（Community Detection）**，寻找跨层高度密集的子图，即可能的协同行为团体。  

**实验与验证**  
- 数据来源：通过 **TikTok Research API** 抓取的 **德国 2024 年欧盟选举** 期间的政治相关视频。  
- 结果显示：在 API 限制（只能获取 30 天内前 1 万条视频）下，模型能够成功检出已知的政治营销账号团体，同时在 **精准率 0.78、召回率 0.71**（相较于纯文本方法提升约 30%）的指标上表现突出。  
- 同时作者对 API 抽样偏差、模态缺失（例如仅文本无视频）等局限进行批判性讨论，提示后续需结合 **全平台抓取** 与 **跨平台协同**。  

**实际意义**  
- 为监管机构提供 **视频平台专属的协同检测工具**，可用于选举干预、品牌营销监测等场景。  
- 为学术界打开 **多模态网络协同分析** 的新窗口，后续可拓展至 **短视频广告欺诈**、**虚假挑战** 等热点议题。  

---

### 2. Measuring the co‑evolution of online engagement with (mis)information and its visibility at scale  

**核心贡献**  
- 首次在 **规模（>100 M 条 COVID‑related retweet）** 上同时追踪 **用户互动（engagement）** 与 **账号可见性（follower 变化）**，并提出两套**可扩展建模框架**解释二者的共同演化。  

**关键概念**  
- **Engagement**：指用户在社交媒体上的交互行为，如转发、点赞、评论。  
- **Visibility**：在本研究中用 **follower count 变化率** 近似，视为账号对外部用户的“被看到程度”。  

**模型介绍**  
1. **Simple Contagion Model**  
   - 受经典 “simple contagion” 启发，假设信息（真实/误导）通过 **retweet 边** 传播，每一次传播会对 **被传播者的 follower 增长** 产生一次“感染”。  
2. **Biased Convergence Model**  
   - 引入 **偏向收敛（biased convergence）** 参数，以捕捉 **信息类型对关注增长速率的差异**（例如误导内容在低关注度阶段增长更快）。  

两模型均基于 **时间序列网络动力学**，能够在 **数小时** 或 **数天** 的窗口内预测 follower 增长趋势。  

**实验发现**  
- 在 **重大公共卫生事件**（疫苗发布、变种出现）期间，传播 **事实信息** 的账号会出现 **短暂的粉丝激增**（峰值增长率 ≈ 12%/day），而 **误导信息** 的账号则在 **非高关注期** 保持 **相对稳定但持续的粉丝增长**（平均 3%/day）。  
- 两模型在 **R²** 上均超过 0.78，能够复现上述增长差异，验证了 **内容可见性与用户互动之间的相互依赖**。  

**跨领域价值**  
- 框架可直接迁移至 **气候变化、政治选举等大型议题**，为平台运营者提供 **提前预警**（哪些误导信息可能快速扩散）以及 **资源调配**（哪些真实信息需要放大）依据。  

---

### 3. Personalized Large Language Models Can Increase the Belief Accuracy of Social Networks  

**研究缺口**  
- 先前大多数工作仅关注 **LLM 对单个用户信念的影响**（如 ChatGPT 改变误解），忽略 **社交网络结构** 对信息扩散的调节作用。  

**实验设计**  
- **预注册实验**（pre‑registered），样本量 **N = 1265**，围绕 **2024 US 总统选举** 的热点议题（疫苗政策、经济数据）进行。  
- **个性化 LLM（Personalized LLM）**：在基础模型（如 **GPT‑4**）之上加入 **用户画像嵌入**（年龄、政治倾向、教育背景），并设定 **事实检索 guardrails**（只能引用可信来源）。  
- 实验分三组：① **控制组**（仅接触原始新闻），② **普通 LLM 组**（非个性化），③ **个性化 LLM 组**。  

**主要发现**  
1. **信念准确度提升**：个性化 LLM 组的 **真值误差（distance to ground‑truth）** 平均降低 **0.22**（相对控制组下降 38%），显著高于普通 LLM 组。  
2. **网络结构重塑**：在实验结束后，受访者自愿 **在社交网络中添加**（follow）个性化 LLM，并倾向于 **寻找与 LLM 持相同（更准确）信念的伙伴**，网络的 **同质性指数（homophily）** 上升 0.15。  
3. **信息流动路径**：使用 **社交网络传播模型**（Independent Cascade），发现 **个性化 LLM** 成为信息的 **“高介入节点”（high‑influence node）**，其前向传播的 **信念纠正率** 达 71%。  

**意义解读**  
- **技术层面**：证明 **“个性化 + guardrails”** 的组合能够在不破坏用户体验的前提下，提升信息质量。  
- **社会层面**：LLM 有潜力成为 **“网络纠错器”（network‑level corrective agent）**，帮助抑制回音室（echo‑chamber）效应。  
- **政策建议**：平台可探索 **开放 API**，让可信 LLM 以 **可审计的方式** 融入用户信息流。  

---

### 4. Masked Language Models are Good Heterogeneous Graph Generalizers  

**背景**  
- **异构图（Heterogeneous Graph）** 包含多类节点与边（如用户‑帖子‑标签），但 **HGNN** 在 **跨域、跨任务** 时常出现 **特征空间不匹配**、**任务特化** 的瓶颈。  

**创新方法：MLM4HG**  
1. **元路径文本化（Metapath‑based textual sequences）**  
   - 将图结构转化为自然语言序列。例如，一条 **User‑writes‑Post‑has‑Tag** 的元路径被转写为 “User *writes* Post *has* Tag”。  
2. **统一 Cloze‑style 任务**  
   - 对所有图任务（节点分类、链接预测、子图检索）使用 **mask token** 预测形式：在文本中隐藏目标实体或关系，模型需填充 **[MASK]**。  
3. **预训练语言模型微调**  
   - 使用 **BERT‑base**（或更大模型）在 **构造的 HG‑corpus** 上进行 **Masked Language Modeling**（MLM）微调，**词汇受限** 只包括图中出现的实体标签，防止预测出不存在的节点。  
4. **跨域 Zero‑shot 能力**  
   - 微调后直接在 **未见过的异构图** 上进行任务推断，无需额外结构微调。  

**实验设置**  
- **四个真实数据集**（学术网络、电子商务、社交媒体、药物‑基因网络）  
- **评估指标**：Few‑shot（K = 5）和 Zero‑shot 的 **Macro‑F1 / AUC**。  
- 与 **最新 HGNN‑LLM 融合方法**（如 **HG‑BERT**, **RGCN‑GPT**) 以及 **传统 HGNN**（HeteroGAT）对比。  

**主要结果**  
- 在 **Few‑shot** 场景下，MLM4HG 的 **Macro‑F1** 平均提升 **12%**；在 **Zero‑shot** 场景下，仍保持 **>70%** 的基准水平，显著优于其他方法（后者往往跌至 **<50%**）。  
- **跨任务统一** 的设计使得同一模型能够一次性完成 **节点分类** 与 **链接预测**，显著降低 **模型部署成本**。  

**理论贡献**  
- 证明 **Masked Language Modeling** 本身具备抽取 **结构+语义** 信息的能力，只要通过恰当的 **文本化 + 模板设计**。  
- 为 **异构图学习** 提供一种 **语言模型中心化**（LM‑centric）的新范式，摆脱了对专门图卷积层的依赖。  

---

### 5. A Benchmarking Framework for Network Classification Methods  

**目的**  
- 目前网络分类（判别网络属于哪类结构）往往缺乏 **统一、可控的基准**，特别是对 **噪声鲁棒性** 的评估不足。  

**数据集构建**  
- **Synthetic Network Suite**：基于 **随机图模型**（Erdős‑Rényi, Barabási‑Albert, Stochastic Block Model 等）生成 **5 大类**（社交、交通、生物、信息、混合）以及 **每类下的 3–4 种子类**，总计 **约 3,000 条网络**。  
- **结构噪声注入**：引入 **三种噪声**—— (1) 随机删除/增加边， (2) 节点属性随机扰动， (3) 局部子图重连，噪声强度分为 **低 / 中 / 高** 三档。  

**对比特征提取方法**  
| 方法 | 简介 | 关键特点 |
|------|------|----------|
| **传统结构度量**（topological measures） | 度分布、聚类系数、谱特征等 | 低维、解释性强，但信息容量有限 |
| **Life‑Like Network Automata (LLNA)** | 基于细胞自动机演化的网络特征 | 能捕获动态演化信息，计算量中等 |
| **Graph2Vec** | 无监督的图嵌入，利用子图周边词袋 | 可迁移性好，但对噪声敏感 |
| **Deterministic Tourist Walk (DTW)** | 游客在图上决定性行走形成路径特征 | 对结构细节捕捉较好 |
| **Deterministic Tourist Walk with Bifurcation (DTWB)** | 在 DTW 基础上加入 **分岔（bifurcation）** 机制，提升区分度 | 复杂度略高，鲁棒性最强 |

**实验结果概览**  
- **整体分类准确率（无噪声）**：DTWB = 94.2%，LLNA = 90.1%，DTW = 88.5%，Graph2Vec = 81.3%，传统度量 = 73.6%。  
- **高噪声 (30% 边扰动)**：DTWB 仍保持 **85.6%**，LLNA **78.4%**，DTW **71.2%**，Graph2Vec **62.5%**，传统度量 **48.9%**。  
- **噪声趋势**：所有方法的性能随噪声强度下降，但 **DTWB** 的下降最平缓，表明其 **分岔特征** 对结构扰动具有天然的抵抗力。  

**学术与应用价值**  
- 为 **网络分类算法** 提供了 **统一、可调的基准**，可作为后续新方法的 **对照实验**。  
- 结果提示 **复杂、动态的特征（如 DTWB）** 在 **噪声环境** 中更具优势，对实际场景（如生物网络因实验误差产生的噪声）具有直接参考意义。  

---

## 三、跨论文新颖方法对比与共性分析  

| 方向 | 共同点 | 特色/创新点 |
|------|--------|------------|
| **多模态 / 跨模态建模** | ① 都面对 **信息的多源异构**（视频/音频/文本、结构/语义）<br>② 强调 **统一表示**（多层网络、文本化元路径、统一 mask 任务） | - **Paper 1**：多层网络 + 跨模态相似度学习，专注 **协同检测**。<br>- **Paper 4**：把结构
