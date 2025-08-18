# 2025-08-14 · cs.IR · Part 1/1

> 论文数：10 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑08‑14 cs.IR 研究动态报告  
**全文中文撰写，严格基于摘要内容，保留所有专有名词与模型/数据集名称。**  

---

## 一、热点方向概览  

| 方向 | 主要研究议题 | 代表性论文（编号） |
|------|--------------|-------------------|
| **1️⃣ 推荐系统的目标函数与业务价值** | CTR 与实际转化（ACR、OSR）之间的取舍；在线 A/B 实验验证对 GMV 的影响。 | 【1】 |
| **2️⃣ 隐私保护与联邦学习** | 在用户本地保存原始行为数据的前提下，如何高效挑选贡献大的客户端；利用轻量代理模型与强化学习解决大规模推荐的异构性。 | 【2】 |
| **3️⃣ 语义化 ID 与统一生成式模型** | 把商品/文献等对象的离散标识转化为由嵌入编码得到的 “Semantic ID”，并在同一大语言模型（LLM）中兼顾搜索与推荐两大任务。 | 【3】、【5】 |
| **4️⃣ 生成式推荐的效率与可扩展性** | 消除 Transformer 中冗余的 query‑key 计算、引入 Functional Relative Attention Bias、Attention‑Free Token Mixer，以在工业规模上实现更低时延、更低算力。 | 【6】 |
| **5️⃣ 多模态与超复数表示** | 用 Hypercomplex（超复数）乘法构建跨模态非线性交互，配合 Prompt‑aware 补偿与自监督任务，突破单一向量的表达瓶颈。 | 【7】 |
| **6️⃣ 噪声抑制与实体可信度** | 通过用户/商品的平均训练 loss 估计“可靠度”，在隐式反馈去噪时引入实体层面的信任因子，保持模型宏观解释性且计算开销极低。 | 【8】 |
| **7️⃣ 图结构化检索** | 用 Graph Transformer 直接对专利“发明图”进行稠密检索，利用审查员引用作为高质量的相关信号，实现更快的长文档匹配。 | 【4】 |
| **8️⃣ 分层索引的细粒度学术检索** | 将传统的摘要‑级别平面索引升级为层次化的 Register Tree，支持从宏观主题到具体模块配置的任意粒度查询。 | 【9】 |
| **9️⃣ 检索‑验证闭环在科学事实核查** | 将事实验证成功率作为文档排序的反馈信号（+VeriRel），实现检索阶段即对证据价值进行评估，提升 downstream verification 效果。 | 【10】 |

> **整体趋势**：从“单一任务‑单一指标”向“多任务‑多模态‑业务‑隐私‑效率”综合优化迁移；语义化、图结构、强化学习与自监督等技术交叉融合，形成 **统一、可解释、低成本、可扩展** 的信息检索新范式。

---

## 二、代表性工作详解  

### 1. Clicks Versus Conversion: Choosing a Recommender's Training Objective in E‑Commerce (【1】)  
- **核心贡献**：在真实电商平台上对比 **CTR**（点击率） 与 **OSR**（下单转化率）的训练目标。  
- **实验方式**：大规模在线 A/B 测试，直接测量 GMV（商品交易总额）提升。  
- **关键发现**：OSR‑导向训练带来的 GMV 增幅是 CTR‑导向的 **5 倍以上**，且未削弱新商品的曝光机会。  
- **业务解读**：虽然点击数据易得、通用性强，但直接对齐业务核心（成交）能够显著提升收入。  

### 2. Proxy Model‑Guided Reinforcement Learning for Client Selection in Federated Recommendation (【2】)  
- **背景**：联邦推荐需要在数十万甚至上百万客户端之间轮训模型，随机抽取会因数据分布偏差导致效果下降。  
- **技术要点**：  
  - **ProxyNCF**：在每个客户端部署双分支网络——主 NCF（Neural Collaborative Filtering） + 轻量 **proxy** 分支，用于快速估算该客户端的贡献度。  
  - **Staleness‑aware SA RL Agent**：强化学习代理基于 proxy 贡献和嵌入“陈旧度”进行客户端选择，奖励函数兼顾 **推荐准确率** 与 **嵌入新鲜度**。  
- **实验结果**：在公开推荐数据集上（未注明具体数据集）显著超越随机抽样及已有通用联邦客户端选择策略。  

### 3. Semantic IDs for Joint Generative Search and Recommendation (【3】)  
- **问题**：统一的大语言模型（LLM）需要一种既适用于搜索又适用于推荐的离散标识方式。  
- **方法**：  
  - 采用 **bi‑encoder** 同时在搜索与推荐任务上微调，获取统一的 **item embedding**。  
  - 将嵌入离散化为 **Semantic ID**（离散码），构造单一 ID 空间供生成式模型使用。  
- **实验发现**：统一的 Semantic ID 在两任务上均实现 **强竞争力** 的效果，优于分别为搜索与推荐设计的任务专属 ID。  

### 4. Efficient Patent Searching Using Graph Transformers (【4】)  
- **挑战**：专利文档长、结构复杂，仅靠文本向量检索难以捕捉技术要素之间的关系。  
- **创新**：  
  - 将每项发明抽象为 **特征图**（节点＝技术要素，边＝关系），输入 **Graph Transformer** 进行稠密向量编码。  
  - 训练信号来自 **审查员的引用**，即真实的先前技术关联。  
- **优势**：相较于传统文本嵌入模型，**检索质量** 与 **计算效率** 双双提升，特别是在长文档场景下表现突出。  

### 5. DAS: Dual‑Aligned Semantic IDs Empowered Industrial Recommender System (【5】)  
- **痛点**：两阶段的语义 ID 对齐（先量化再对齐）会导致信息丢失、难以自适应。  
- **核心方案**：  
  - **一阶段 Dual‑Aligned Semantic IDs (DAS)**：量化与对齐同步进行，保留语义完整性。  
  - **Multi‑view Contrastive Alignment**：构建 **dual u2i、dual i2i/u2u、dual co‑occurrence** 三类对比学习任务，最大化语义 ID 与协同过滤信号的互信息。  
  - **Dual Learning**：用户与广告的双向量化同步对齐，提升匹配质量。  
- **落地**：已在 **Kuaishou App** 投放，服务 4 亿日活用户，线上 A/B 实验显示显著收益。  

### 6. FuXi‑β: Towards a Lightweight and Fast Large‑Scale Generative Recommendation Model (【6】)  
- **动机**：生成式推荐的 **规模律**（scaling law）暗示更大模型能提升性能，但会带来训练/推理延迟。  
- **瓶颈分析**：  
  1. **Relative Temporal Attention Bias** 的索引运算耗时。  
  2. **Query‑Key attention map** 与相对 bias 重复。  
- **改进**：  
  - **Functional Relative Attention Bias**：用函数直接生成偏置，省去索引步骤。  
  - **Attention‑Free Token Mixer**：完全去掉 query‑key 注意力，替换为高效混合器。  
- **效果**：在工业大规模数据集上 NDCG@10 **提升 27%–47%**，且推理速度显著快于 FuXi‑α。  

### 7. Hypercomplex Prompt‑aware Multimodal Recommendation (【7】)  
- **背景**：多模态（文本、图像、音频）特征在传统向量空间中难以完整表达，且线性融合忽略深层非线性关联。  
- **技术亮点**：  
  - 使用 **Hypercomplex Embedding**（多分量复数）实现自然的 **非线性跨模态乘法**。  
  - 引入 **Prompt‑aware Compensation**：通过可学习的 Prompt 对齐不同模态的特征碎片，缓解 GCN 的 **过平滑**。  
  - 设计 **自监督任务**（跨模态对齐、模态恢复）进一步提升表征多样性。  
- **实验**：在四个公开多模态推荐数据集上取得 **SOTA** 效果。  

### 8. From Entity Reliability to Clean Feedback: An Entity‑Aware Denoising Framework Beyond Interaction‑Level Signals (【8】)  
- **问题**：隐式反馈（点击、浏览）噪声大，传统去噪方法只聚焦于交互层面，忽视 **用户/商品** 本身的可信度。  
- **方法**：  
  - 将 **平均训练损失** 视作 **实体可靠度**（user/item reputation），与交互置信度共同决定权重。  
  - 框架 **模型无关**、计算成本极低，仅需 **两个超参数**。  
- **结果**：在多数据集和多基线模型上 NDCG@50 **提升最高 27.01%**，且对超参数极为鲁棒。  

### 9. PaperRegister: Boosting Flexible‑grained Paper Search via Hierarchical Register Indexing (【9】)  
- **需求**：科研人员常需检索 **细粒度** 信息（如特定模型配置、实验设置），传统只基于摘要的索引无法满足。  
- **方案**：  
  - 将文献内容转化为 **层级 Register Tree**（从宏观主题到微观段落/表格），实现 **层次化检索**。  
  - 支持 **任意粒度** 的查询请求，兼顾召回率与检索速度。  
- **实验**：在多种粒度的学术检索任务中取得 **SOTA** 表现，尤其在细粒度场景显著领先。  

### 10. +VeriRel: Verification Feedback to Enhance Document Retrieval for Scientific Fact Checking (【10】)  
- **核心思路**：检索阶段直接融入 **验证成功率**（verification feedback）作为文档排序依据，而非仅靠传统相关度。  
- **实现**：在检索模型输出后，结合 **事实验证模块** 的成功/失败标签，重新加权文档得分。  
- **实验**：在 SciFact、SciFact‑Open 与 Check‑Covid 三大科学事实核查数据集上，文档检索指标持续领先，且 downstream 验证准确率同步提升。  

---

## 三、新颖方法深度剖析  

| 方法 | 创新点 | 解决的关键痛点 | 适用场景 |
|------|--------|----------------|----------|
| **ProxyNCF (【2】)** | 双分支轻量代理模型提供 **即时贡献估计**，避免每轮完整本地训练 | 高成本的客户端贡献评估、数据异构性 | 大规模联邦推荐、隐私保护环境 |
| **Dual‑Aligned Semantic IDs (DAS) (【5】)** | **一阶段** 同时量化 & 对齐，**多视图对比学习** 以及 **Dual Learning** | 信息损失、对齐刚性、跨模态协同信号缺失 | 工业广告推荐、需要强语义一致性的场景 |
| **Functional Relative Attention Bias (FuXi‑β, 【6】)** | 用 **函数** 生成相对偏置，省去索引操作；**Attention‑Free Token Mixer** 替代 query‑key 计算 | Transformer 计算瓶颈、延迟高、资源占用大 | 大规模生成式推荐、实时推理需求 |
| **Hypercomplex Prompt‑aware (HPMRec, 【7】)** | **超复数乘法** 捕获跨模态非线性，**Prompt‑aware 补偿** 动态缓解 GCN 过平滑 | 单一向量表达受限、模态融合浅层、图网络信息丢失 | 多媒体/跨模态推荐、需要深层交互建模的产品 |
| **Entity‑Aware Reliability Denoising (EARD, 【8】)** | 用 **训练 loss 均值** 估计实体可靠度，轻量整合到任意推荐模型 | 隐式反馈噪声大、去噪成本高、超参数繁复 | 任何基于隐式反馈的推荐系统、尤其是大流量平台 |
| **Graph Transformer for Patent (【4】)** | 将专利发明抽象为 **特征图**，利用 **Graph Transformer** 捕捉结构化相似性 | 长文档检索低效、文本匹配无法捕捉技术关联 | 专利检索、技术文献查重、法律文档相似度 |
| **Hierarchical Register Index (PaperRegister, 【9】)** | **层次化索引树** 将摘要、章节、段落、表格等信息分别登记，支持 **可变粒度查询** | 传统检索粒度单一、无法满足细节需求 | 学术搜索、技术文档检索、需求工程 |
| **Verification‑Driven Retrieval (+VeriRel, 【10】)** | 将 **验证成功率** 融入检索排序，形成 **检索‑验证闭环** | 仅靠相关度排序导致证据质量不佳 | 科学事实核查、医学文献证据挖掘、法律判例检索 |

---

## 四、值得关注的趋势与未来展望  

1. **统一生成式框架**  
   - 论文【3】与【5】展示了 **Semantic ID** 作为跨任务（搜索+推荐）统一标签的可行性；未来可能出现 **全链路 LLM**，一次
