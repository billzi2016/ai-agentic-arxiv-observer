# 2020-04-14 · cs.SI · Part 1/1

> 论文数：9 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2020‑04‑14 cs.SI（社会与信息网络）研究动态报告**  
（共 9 篇论文，全文基于摘要撰写，未添加任何未出现的信息）

---

## 一、当日热点方向概览  

| 方向 | 关键议题 | 代表性论文 |
|------|----------|------------|
| **社交网络结构演化与传播模型** | 友谊网络的时空演化、影响力最大化的自适应策略、基于扩散过程的网络嵌入 | ① 《Evolution Features…》 ⑤ 《Efficient Approximation Algorithms…》 ⑦ 《SI‑spreading‑based network embedding…》 |
| **危机舆情与人道信息处理** | 疫情期间的争议用词、灾害图片快速评估、危机数据集统一、叙事主题抽取 | ② 《Sense and Sensibility…》 ⑥ 《Rapid Damage Assessment…》 ⑧ 《CrisisBench…》 ⑨ 《Probabilistic Model of Narratives…》 |
| **跨语言文本分类** | 多语言仇恨言论检测、低资源语言的模型选取 | ④ 《Deep Learning Models for Multilingual Hate Speech Detection》 |
| **实体消歧与方法综述** | 学术文献中作者姓名消歧的技术框架与发展趋势 | ③ 《Author Name Disambiguation in Bibliographic Databases: A Survey》 |

这些方向围绕 **“从大规模行为/内容数据中抽取结构、预测传播、支撑决策”** 展开，显示了 **数据驱动的网络分析在教育、公共卫生、灾难响应以及学术信息系统中的广泛渗透**。

---

## 二、代表性工作深度解读  

### 2.1 社交网络结构与传播模型  

#### 共同点  
- **数据来源**：真实社交网络或近似网络（校园智能卡、公开社交图、模拟网络）。  
- **研究目标**：揭示网络的宏观结构（如 GCC、small‑world、幂律分布）或提升在网络上**信息扩散/链接预测**的算法性能。  
- **方法层面**：结合**网络科学理论**（渗透理论、连通性分析）与**算法设计**（近似、贪心、随机策略），并在真实网络上进行大规模实验验证。

#### 2.1.1 《Evolution Features and Behavior Characters of Friendship Networks on Campus Life》  
- **核心贡献**：基于**校园智能卡**（30,000+ 学生的消费记录）构建四种“好友”网络，首次将**消费行为的时间序列**转化为社交连边。  
- **发现**：  
  - 网络规模随学期推进呈下降趋势；依旧呈现 **small‑world 效应** 与 **幂律度分布**。  
  - 引入两种高层次行为特征 **orderliness（秩序性）** 与 **diligence（勤奋度）**，通过**同配系数**证明学生之间存在强烈的**同伴效应**。  
  - 对 **orderliness** 进行**渗透分析**，发现网络在关键学生（接近相变点）被干预时会出现相位转变，提示 **群体智能** 可以通过影响少数关键节点实现。  
- **意义**：证明了 **“行为数据 → 社交结构”** 的可逆映射，为教育管理者提供了通过行为干预影响学生社交网络的理论依据。

#### 2.1.2 《Efficient Approximation Algorithms for Adaptive Influence Maximization》  
- **问题背景**：传统 **Influence Maximization (IM)** 只在一次性选种子集合（non‑adaptive）下求解；真实社交平台中往往 **分批** 投放种子并观察实际传播效果。  
- **创新点**：  
  - 提出 **AdaptGreedy** 框架，可将任意已有的 **非适应式 IM** 算法包装成 **自适应** 版本，并给出 **worst‑case 近似比** $1-\exp\!\big(\rho_b(\varepsilon-1)\big)$，其中 $\rho_b=1-(1-1/b)^b$。  
  - 同时设计了新型非适应式算法 **EPIC**，在保证 **期望近似率** 的同时在实验中表现出 **显著的运行效率提升**。  
  - 通过 **随机化策略**（novel randomized policy）对一般 **adaptive stochastic maximization** 问题提供了可迁移的解法。  
- **实验**：在真实社交网络上（具体网络未在摘要中列出）对比多种基线，显示 **AdaptGreedy+EPIC** 在影响范围和运行时间上均优于已有方法。  
- **价值**：为 **动态营销、信息控制、公共宣传** 等需要 **实时监控并迭代种子** 的场景提供了理论与实践的第一套完整方案。

#### 2.1.3 《SI‑spreading‑based network embedding in static and temporal networks》  
- **技术突破**：传统网络嵌入（DeepWalk、node2vec）依赖 **随机游走** 生成节点序列；该工作用 **SI（Susceptible‑Infected）扩散模型** 取代随机游走，从**传播过程**本身抽样路径。  
- **模型**：  
  - **SINE**：针对 **静态网络**，通过一次 SI 传播产生路径，送入 **Skip‑Gram** 进行嵌入。  
  - **TSINE**：针对 **时变网络**，在每个时间片上执行 SI 传播并融合时间信息。  
- **实验**：在 6 组真实网络的 **missing‑link prediction** 任务上，SINE、TSINE 均 **超越** 当前最好的静态/时变嵌入方法，且 **采样规模更小**（路径总长度更短），显示出对大规模网络的高效性。  
- **意外发现**：在本任务中 **加入时间信息** 并不一定提升性能，说明 **链接预测** 更多受 **结构相似度** 而非时间序列影响。  
- **影响**：为 **网络流行病学、信息扩散分析** 提供了新的特征抽取思路，也为 **大规模图学习** 的采样成本降低提供了参考。

---

### 2.2 危机信息与舆情监测  

#### 共同点  
- **目标**：快速、准确地从社交媒体（Twitter、图片）中提取 **危机相关信息**，帮助人道组织或公共治理部门做出及时决策。  
- **技术手段**：大量爬取的 **结构化/非结构化** 数据（文本、图片），结合 **机器学习/深度学习** 与 **统计分析**，并在 **跨语言、跨模态** 场景下进行模型评估。  

#### 2.2.1 《Sense and Sensibility: Characterizing Social Media Users Regarding the Use of Controversial Terms for COVID‑19》  
- **数据规模**：利用 **Tweepy API** 抓取 **1700 万条** 与 COVID‑19 相关的推文及作者信息。  
- **研究重点**：对使用 **争议词汇**（“Chinese Virus”“Wuhan Virus”）的用户与使用 **中性词**（“Coronavirus”）的用户进行 **人口统计、关注度、地理位置** 等维度的对比。  
- **主要发现**：两类用户在 **粉丝数、政治倾向、地域分布** 等方面存在显著差异。  
- **模型实验**：构建分类器预测 **更可能使用争议词** 的用户，标志首次在 **大规模危机期间** 对此类语言行为进行系统化建模。  
- **社会意义**：为 **公共卫生沟通策略**、社交平台内容监管提供了量化依据，帮助辨识潜在的 **仇恨言论或错误信息源**。

#### 2.2.2 《Rapid Damage Assessment Using Social Media Images by Combining Human and Machine Intelligence》  
- **任务场景**：灾害发生后，组织需要在数小时内评估道路、桥梁、建筑等受损程度。  
- **系统概览**：与志愿者响应组织合作，部署 **自动图像处理流水线**，对 **约 28 万张** 社交媒体图片进行分类。  
- **性能**：在专家手动审阅的 **约 2.9 万张** 样本上，系统准确率达到 **76%**。  
- **错误分析**：揭示了 **光照、视角、遮挡** 等导致误判的主要因素，并提出了 **人机协同** 的改进方向。  
- **贡献**：提供了在 **真实灾害情境** 中可落地的 **大规模图像快速评估方案**，对后续 **多模态危机情报系统** 有重要参考价值。

#### 2.2.3 《CrisisBench: Benchmarking Crisis‑related Social Media Datasets for Humanitarian Information Processing》  
- **数据整合**：收集并统一 **8 个人工标注的危机数据集**，形成 **两大任务**：  
  - **信息量 (informativeness)** 分类：166.1k 条推文。  
  - **人道主义 (humanitarian)** 分类：141.5k 条推文。  
- **基准实验**：使用 **CNN、fastText、Transformer**（包括 BERT 系列）对二分类和多分类任务进行评估，提供了 **统一的性能基线**。  
- **开放资源**：数据与实验脚本公开在 **https://crisisnlp.qcri.org/crisis_datasets_benchmarks.html**，极大降低了后续研究的 **数据获取门槛**。  
- **意义**：解决了危机信息处理领域 **数据碎片化** 的痛点，促进 **模型可比性** 与 **跨团队合作**。

#### 2.2.4 《Probabilistic Model of Narratives Over Topical Trends in Social Media: A Discrete Time Model》  
- **任务**：在 **时间标注的推文语料** 中抽取 **事件叙事（narrative）**，帮助人们快速了解信息流背后的主要事件线。  
- **模型设计**：  
  - 基于 **离散时间概率主题模型**，加入 **分类时间分布** 捕捉主题随时间的出现频率。  
  - 通过 **抽取式文本摘要** 将高价值的主题句子拼接成叙事摘要。  
  - 引入 **Significance‑Dispersity Trade‑off (SDT)** 作为评估指标，衡量某主题在整个时间轴上的“生命周期吸引力”。  
- **实验案例**：在 **超过 100 万条** 与 **叙利亚白头盔（White Helmets）** 相关的误信息活动的推文上，模型成功定位了 **高影响力的热点** 并生成了连贯的叙事摘要。  
- **贡献**：提供了 **主题‑时间融合 + 摘要** 的统一框架，为 **舆情演化监测** 与 **信息溯源** 提供了可解释的技术手段。

---

### 2.3 跨语言文本分类  

#### 《Deep Learning Models for Multilingual Hate Speech Detection》  
- **任务**：在 **9 种语言**（16 个数据源）上进行 **仇恨言论检测**，克服大多数现有数据集仅限英语的局限。  
- **方法对比**：  
  - **低资源（few‑shot）** 环境下，使用 **LASER 句向量 + Logistic Regression** 表现最佳。  
  - **高资源** 环境则 **BERT 系列模型**（如 multilingual‑BERT）优势明显。  
  - **零样本（zero‑shot）** 迁移时，意大利语、葡萄牙语等语言仍能取得较好成绩。  
- **实用价值**：提供了 **低资源语言** 的**轻量基线**（LASER+LR），可直接复用到其他跨语言情感/舆情任务；代码、实验配置已在 **GitHub**（https://github.com/punyajoy/DE‑LIMIT）公开，便利社区快速基准。  

---

### 2.4 实体消歧与方法综述  

#### 《Author Name Disambiguation in Bibliographic Databases: A Survey》  
- **研究范围**：对 **学术文献库**（DBLP、Citeseer、Scopus）中的 **作者姓名消歧（Author Name Disambiguation, AND）** 进行系统梳理。  
- **五步框架**：  
  1. **数据准备**（构建标注集）。  
  2. **属性选取**（出版年份、标题、合作作者等）。  
  3. **相似度度量**（编辑距离、余弦相似度、Jaccard 等）。  
  4. **模型选择**（监督学习、半监督、聚类、图模型）。  
  5. **聚类评估**（Purity、F‑measure、ARI）。  
- **分类**：详细列举 **基于规则、基于机器学习、基于图网络** 的代表性方法，并指出当前 **标注成本高、跨库一致性差** 的瓶颈。  
- **前景**：提出 **深度表示学习、跨域迁移、主动学习** 为可能的突破口，为后续 **科研评价、学术网络分析** 提供基础设施。

---

## 三、新颖方法与技术亮点  

| 论文 | 关键创新 | 为何重要 |
|------|----------|----------|
| ① | **从校园消费记录抽取友谊关系**；使用 **渗透理论** 分析 **orderliness** 的相变 | 将行为日志直接转化为社交网络，提供干预关键学生的理论依据 |
| ⑤ | **AdaptGreedy** 框架 + **EPIC** 非适应式算法
