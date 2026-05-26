# 2026-05-22 · cs.IR · Part 1/1

> 论文数：19 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑05‑22 cs.IR 研究动态报告  
（共 19 篇论文，依据摘要完整提炼，未加入任何推测）

---

## 一、热点方向概览  

| 方向 | 研究主题 | 代表性论文（编号） |
|------|----------|-------------------|
| **1️⃣ 长尾 / 大规模生成式推荐** | 解决商品/内容推荐中的数据不平衡、模型规模‑效能、冷启动与实时性问题 | 【1】、【2】、【4】、【6】、【7】、【13】 |
| **2️⃣ 推荐系统中的知识/特征迁移与压缩** | 通过语义 ID、教师‑学生蒸馏、层次特征聚合等手段在保持召回质量的同时显著降低延迟/资源 | 【1】、【4】、【9】 |
| **3️⃣ 检索‑增强生成（RAG）与分布式检索** | 将检索与大语言模型（LLM）结合，关注边缘/联邦环境、记忆管理、几何对齐等技术细节 | 【3】、【14】、【15】、【16】 |
| **4️⃣ 生成式搜索引擎的可解释性·安全性审计** | 检测 AI 生成内容被误当作权威来源、品牌可见度随提示变化、品牌曝光层级失衡等风险 | 【5】、【17】、【18】 |
| **5️⃣ 多语言/跨域检索与嵌入评估** | 对专利、学术、商业文献的向量化表示进行系统化基准测试，探索 Fine‑tune 方案和跨域迁移 | 【11】、【12】 |
| **6️⃣ 用户行为与搜索决策的理论建模** | 用贝叶斯框架解释用户在搜索结果列表中的检查‑停止行为，提供可微的学习‑to‑rank 似然 | 【10】 |
| **7️⃣ 统一查询理解** | 将原本碎片化的工业搜索意图解析模块统一到一个小语言模型中，解决长尾查询一致性问题 | 【19】 |

> **总体趋势**：  
> 1. **模型规模与效率并行**——大模型在离线训练上一路放大（从 2M 到 1B 参数），但生产部署仍必须通过 **知识蒸馏、分段预测、缓存** 等手段压缩推理成本。  
> 2. **“统一模型”思路升温**——同一模型（如 TubiFM、HARNESS‑LM）被用于多任务（召回、排序、搜索），通过 **统一的序列化视图** 或 **多阶段蒸馏** 替代多套专用网络。  
> 3. **检索‑增强生成技术的系统化落地**——从中心化大模型转向 **联邦/边缘 RAG（FD‑RAG）**，并加入 **记忆‑引导、几何对齐** 防止信息稀释。  
> 4. **可解释性与安全审计成为必需**——随着生成式搜索与 AI‑助理进入商业场景，**AI 生成来源的误引用、品牌曝光的提示敏感性** 被系统化量化。

---

## 二、代表性工作细分

### 1️⃣ 长尾 & 大规模生成式推荐  

| 论文 | 核心贡献 | 方法亮点 | 任务场景 & 实验 |
|------|----------|----------|-------------------|
| **【1】From Head to Tail: Asymmetric Knowledge Transfer in Long‑tail Recommendation** | 首次在长尾推荐中显式建模 **“头‑尾不对称知识转移”**，提出 **AKT‑Rec** 框架。 | ① 使用 **Multimodal LLM** 经监督微调得到内容‑协同语义表征；<br>② **Residual‑Quantized VAE (RQ‑VAE)** 将连续表征离散为 **语义 ID**；<br>③ **Cluster‑Guided Adaptive Embedding** 把 ID 表征拆分为共享簇向量与独立向量，配合 **不对称对比损失** 与 **activity‑aware gating** 把头部知识有选择地迁移至尾部。<br>④ **Hierarchical Feature Aggregation** 构建并自适应融合多视角特征，针对不同活跃度样本优化。 | 大型工业数据集（Alibaba Tmall），离线提升 **AUC +0.35% / GAUC +1.53%**，线上 A/B 测试 **CTR +2.76% / GMV +3.47%**。 |
| **【2】Towards Generalizable and Efficient Large‑Scale Generative Recommenders** | 系统性分析 **生成式推荐模型随模型规模的收益曲线**，并针对生产约束提出一套 **效率优化** 手段。 | ① **参数规模扩展**（从 2M 到 1B backbone，embedding/decoder 之外保持不变）；<br>② **任务‑依赖 scaling law** 用 **offset scaling‑law fits** 判断何处继续放大有意义；<br>③ **多 token 预测** 对齐服务延迟；<br>④ **Sampled Softmax + 投影解码头** 降低重复训练成本；<br>⑤ **语义物品塔 + collaborative‑embedding masking** 解决冷启动（仅有元数据时）。 | 生产级标题推荐场景，覆盖多下游任务。1B‑backbone 在 **1M 用户的 shadow‑evaluation** 中在所有任务上 MR R 超越 2M 基线。报告强调 **模型规模仅是迁移问题的一个维度**，需综合任务上限、延迟、物品新鲜度等因素。 |
| **【4】HARNESS‑LM: A Three‑Phase Training Recipe for Harnessing SLMs in Sponsored Search Retrieval** | 将 **千亿参数检索模型** 的能力迁移至 **600M 以下的轻量模型**，实现高吞吐低延迟。 | ① **教师‑学生框架**：先用 **Qwen3‑Embedding‑4B/8B** 训练高性能检索器；<br>② **L2 对齐** 将教师的 query 表征蒸馏到 **<600M** 学生编码器；<br>③ **对比精炼** 进一步提升学生在检索任务上的表现。 | 在 **Bing Ads** 实验中，学生模型 **恢复 98%+** 的教师精度，在线延迟降低 **27×**，吞吐提升 **20×**（A100）。业务 A/B 测试显示 **Revenue +1% / Impression +0.6% / Click +0.4%**。 |
| **【6】TubiFM: Unified Item, Carousel, and Search Ranking for Streaming Discovery** | 把 **Item、Carousel、Search** 三类推荐统一为 **“用户故事”(User Story)** 序列化输入，单模型即能完成三任务。 | ① **User Story**：将用户跨表面的属性、会话、观看事件、搜索事件等交叉编码为 token 序列；<br>② **Llama 3.2‑1B** 通过 **next‑token 预测** 完成不同任务的 Prompt；<br>③ 无需任务专属结构，直接在 **共享语法** 上进行推断。 | 离线评测：单模型整体优于专用基线；线上 A/B：**Search TVT +3.9%**，**Carousel TVT +0.30%**，Item TVT +0.14%（持平成熟堆栈），**p99 latency** 从 **500 ms→200 ms**。 |
| **【7】Memento: Personalized RAG‑Style Long‑Retention Data Scaling for META Ads Recommendation** | 引入 **检索增强** 思路以应对 **365+ 天历史** 的广告推荐，突破传统 **LastN** 线性截断的瓶颈。 | ① 将用户历史交互视作 **文档集合**，广告请求视作 **查询**；<br>② 用 **Maximal Marginal Relevance (MMR)** 检索 **相似+多样** 的历史交互；<br>③ **两种应用**：<br> - **Representation Memento**：检索历史嵌入用于特征增强；<br> - **Data Memento**：检索过去训练样本进行多轮训练。<br>④ 基础设施：**Temporal Chunking、INT8 量化、异步服务**，实现 **5‑10×** 资源效益。 | 在线 **CTR +1%**、**CVR +1.2%**，延迟 **<10 ms**，在 Facebook Feed 与 Reels 中验证。 |
| **【13】Ocean4Rec: Offline LLM‑Derived OCEAN Profiles for Request‑Time VOD Reranking** | 将 **LLM** 只在离线阶段用于生成 **OCEAN（5‑维人格）** 内容特征，后端直接基于数值特征完成 **实时重排**，避免每次请求都调用 LLM。 | ① 用 LLM 为每个视频生成 **Openness, Conscientiousness, Extraversion, Agreeableness, Neuroticism** 五维分数；<br>② 在线将用户最近点击的项目映射到同一空间并 **时间衰减聚合**；<br>③ 重排通过 **数值加权**（基线分数 + OCEAN + recency）完成，无需 LLM 调用。 | 在 Samsung Smart TV VOD **离线复现** 中，**NDCG@20** 提升 **7.6%（NCF）** 与 **61.5%（LightGCN）**，HR@20 对 LightGCN 亦提升 **67.3%**。证明 “离线 LLM + 在线数值重排” 的可部署性。 |

**共性**  
- **语义聚类/离散化**（语义 ID、OCEAN、MMR）帮助在海量稀疏历史中抽取有效信号。  
- **知识迁移/蒸馏**（教师‑学生、对比精炼）是提升轻量模型性能的核心手段。  
- **多任务统一** 通过 **统一序列化** 或 **统一特征空间**（User Story、OCEAN）实现了 **模型共享、系统简化**。  

**差异亮点**  
- AKT‑Rec 强调 **不对称** 知识转移并使用 **残差量化 VAE**；  
- HARNESS‑LM 关注 **超低 latency** 与 **广告检索业务**，引入 **L2 对齐** 而非对比学习；  
- TubiFM 通过 **LLM 生成的“用户故事”** 实现跨任务统一，而非传统特征拼接；  
- Memento 将 **检索增强** 纳入 **实时广告系统**，并通过 **MMR** 兼顾相似性与多样性；  
- Ocean4Rec 在 **离线-在线分离** 上走到极致，仅在离线阶段使用 LLM，显著降低推理成本。

---

### 2️⃣ 检索‑增强生成（RAG）与记忆对齐  

| 论文 | 核心贡献 | 方法亮点 | 实验/评估 |
|------|----------|----------|-----------|
| **【3】TPMM‑DPO** | 解决 **Iterative Direct Preference Optimization** 中 **噪声偏好累积** 导致的性能波动。 | ① 将迭代产生的 Policy 模型视作 **优化轨迹**；<br>② **Trajectory‑aware Preference‑guided Model Merging**：用可学习的融合权重对轨迹中的模型进行加权合并，形成更稳健的 **Reference Model**；<br>③ 对比 **简单平均**，证明 **learnable‑weight fusion** 更能缓解后期过度优化。 | 在 **in‑domain 与 out‑of‑domain** 数据上均显著提升 **win‑rate** 与 **reward score**，且 **ablation** 证实融合权重的有效性。 |
| **【14】FD‑RAG: Federated Dual‑System Retrieval‑Augmented Generation** | 在 **边缘/联邦** 环境下实现 RAG，兼顾 **隐私** 与 **低延迟**。 | ① 学习 **语义感知自适应超图** 对本地语料进行结构化；<br>② 将超图压缩为 **紧凑 QA Memory**；<br>③ 推理时先 **Memory Matching**，仅在覆盖不足时调用 LLM；<br>④ **跨设备匿名记忆聚合**，不泄露原始文档。 | 在 QA 基准上 **准确率提升 ≤7.8%**，**推理延迟降低 8.4×**，并提供 **O(1/ε²)** 收敛理论保证。 |
| **【15】RE‑TRIANGLE** | 首次以 **几何三角形面积** 为目标监督 **多模态对齐**（文本‑视频‑音频），弥补传统 **pairwise cosine** 的盲区。 | 通过最小化 **模态三元组在单位球面上的面积** 来强制 **全局一致**；实验显示在 **zero‑shot** 检索中 **Recall@1** 可提升 **+8.7**，但 **从零训练** 难以复现，需要 **cosine 正则化 + 数据‑文本匹配 (DTM) 损失** 稳定训练。 | 重现实验确认 **几何目标有效**，但对 **domain** 敏感，需 **domain‑supervision** 才能发挥全部优势。 |
| **【16】MGRetrieval** | 在长对话场景下引入 **记忆引导的反思检索
