# 2025-11-25 · cs.IR · Part 1/1

> 论文数：14 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑11‑25 cs.IR（信息检索）日度研究动态报告  

**总览**  
本日共收录 14 篇来自 arXiv 的最新论文，围绕 **推荐系统、跨域学习、生成模型、跨模态检索、工业级高效排序** 等热点展开。整体可以划分为以下四大研究方向：

| 方向 | 代表性论文 | 核心关键词 |
|------|------------|------------|
| 1️⃣ LLM 与生成模型在推荐/检索中的深度融合 | ① LLM-EDT、⑥ GRASP、⑧ HHFT、⑪ MixLM、⑤ Tri‑View Diffusion | Large Language Model、Diffusion Model、Transformer、高吞吐率 |
| 2️⃣ 跨域/跨学科知识迁移与冷启动 | ① LLM-EDT、⑬ TextBridgeGNN、④ Adaptive Knowledge Transfer、⑦ HKRAG | Cross‑Domain, Knowledge Transfer, Retrieval‑Augmented Generation |
| 3️⃣ 人本、可解释与公平‑信任‑情感驱动的推荐 | ② Workshop (HCRS)、⑫ Emotion‑Driven AIGC、⑭ Evaluation Sequence | Human‑Centered, Emotion‑Aware, Interface Design |
| 4️⃣ 实用化与效率提升的工业化探索 | ⑧ HHFT、⑨ E‑GEO、⑪ MixLM、⑩ EHR Query Generation、③ Popularity Bias | CTR Prediction, Generative Engine Optimization, Knowledge Tracing, Theoretical Bias |

下面按 **热点方向 → 代表性工作 → 细分论文** 的结构展开，兼顾学术深度与面向非专业读者的科普说明。

---

## 1️⃣ LLM 与生成模型在推荐/检索中的深度融合  

### 1.1 研究热点简介  
近年来 **大规模语言模型（LLM）** 具备强大的知识推理和文本生成能力，被广泛尝试嵌入推荐系统与检索排序。与此同时 **扩散模型（Diffusion Model）** 与 **混合嵌入（mix‑interaction）** 等生成式技术，为捕捉用户偏好提供了“先生成后筛选”的新范式。该方向的核心挑战是 **（1）噪声/幻觉（hallucination）抑制**、**（2）模型效率与工业延迟**、以及 **（3）跨模态信息的统一表示**。

### 1.2 代表性工作  

| 论文 | 创新点 | 任务/场景 | 关键实验/结果 |
|------|--------|----------|----------------|
| **① LLM‑EDT** | 双相训练 + 可转移 Item Augmenter + 域感知画像模块 | 跨域序列推荐 (Cross‑Domain Sequential Recommendation) | 在 3 个公开数据集上显著提升整体准确率，代码已开放 |
| **⑥ GRASP** | “生成‑增强检索 + 全局注意力” 通过检索相似用户/物品缓冲 LLM 幻觉 | 序列推荐 (Sequential Recommendation) | 在 2 个公开基准 + 1 个工业数据集上实现 **SOTA**，兼容多种底层模型 |
| **⑧ HHFT** | 分层异构特征 Transformer（语义块划分+块特定 QKV）+ Hiformer 层捕获高阶交互 | 工业级点击率（CTR）预测 | 在淘宝生产环境部署，CTR AUC 提升 **+0.4%**，GMV 增长 **+0.6%** |
| **⑪ MixLM** | **Mix‑Interaction**：将商品描述预编码为少量嵌入向量，配合文本上下文；采用缓存 + 近线存储降低推理成本 | LLM 跨编码排序 (LLM‑based ranking) | 在 LinkedIn 搜索实战中 **吞吐量提升 10×**（对比强基线），DAU 提升 **+0.47%** |
| **⑤ Tri‑View Diffusion** | 从热力学视角统一 **能量最大化** 与 **熵最小化**；AR‑GSP 采样强化稀有负例 | 扩散模型驱动的推荐 | 在多个基准上 **准确率 +0.6%**, 推理时间与传统 DM 相当，展示了理论与实践的兼容性 |

### 1.3 细分论文解读  

#### 1.3.1 **LLM‑EDT**（跨域序列推荐）  
- **问题**：跨域场景中常出现 **“域不平衡”**（某域交互压倒性主导）和 **“跨域转移困难”**（混合序列难以捕捉用户跨域偏好）。  
- **方法**：① **Transferable Item Augmenter** 使用 LLM 生成潜在的跨域行为，平衡数据分布；② **双相训练**（domain‑specific + domain‑shared）让模型在局部域特征与全局背景间交叉学习；③ **Domain‑Aware Profiling** 为每个域单独构建用户画像，再加权合成全域画像。  
- **实验**：三大公开数据集（未在摘要中列出）均显著优于现有基线，证明噪声抑制与特征平衡的有效性。  

#### 1.3.2 **GRASP**（序列推荐）  
- **核心**：**Generation‑Augmented Retrieval**：先用 LLM 生成描述性候选，再检索相似用户/物品；随后 **Holistic Attention** 对检索结果与原序列进行多层注意力融合。此设计在 LLM 产生幻觉时，检索到的相似实例提供稳健的“外部监督”。  
- **结果**：在两大公开基准（如 Amazon、MovieLens）以及一家工业平台上均取得 **SOTA**，说明框架对不同底层模型的兼容性。  

#### 1.3.3 **HHFT**（工业 CTR）  
- **结构**：① **语义特征划分** 将用户、商品、行为等异构特征分块；② **异构 Transformer Encoder** 为每块配置独立的 QKV 投影，防止语义混淆；③ **Hiformer Layer** 捕获跨块高阶交互。  
- **部署价值**：在真实高并发环境（Taobao）实现 **+0.4%** CTR AUC 提升，直接转化为 **+0.6%** GMV 增长，展示了从学术模型到商业落地的完整链路。  

#### 1.3.4 **MixLM**（高效 LLM 排序）  
- **技术**：先对全库商品进行 **Embedding‑Only 编码**（仅数个向量），保存在近线缓存；线上只将这些向量与用户查询文本拼接，引入 **混合交互**（text + embedding tokens），显著压缩输入长度。  
- **工业验证**：LinkedIn 搜索服务在相同 latency 预算下，吞吐量 **提升 10×**，且相关性指标几乎持平；对比完整文本 LLM reranker 甚至 **快 75.9×**。该方案已经在全流量环境上线，带来 **+0.47%** DAU。  

#### 1.3.5 **Tri‑View Diffusion**（扩散推荐）  
- **理论视角**：将 **传统推荐** 看作 **熵最小化**（压缩信息），而 **扩散模型** 看作 **能量最大化**（生成多样化偏好），二者在 **Helmholtz free energy** 目标下统一。  
- **实现**：在逆过程加入 **anisotropy‑preserving denoiser**，保持用户‑物品之间的结构相关性；再用 **Acceptance‑Rejection Gumbel Sampling (AR‑GSP)** 强化对稀缺负样本的学习。  
- **实验**：在公开推荐基准上对比多种 DM 与非 DM 方法，表现出 **更高的准确率和更低的计算成本**，验证了热力学框架的可行性。  

### 1.4 趋势解读  
- **LLM 生成+检索双管齐下** 已成主流：从 **LLM‑EDT**（生成跨域行为）到 **GRASP**（生成+检索）再到 **MixLM**（检索‑加速），形成“生成→检索→融合→排序”的闭环。  
- **效率优先**：MixLM、HHFT 等工作展示了 **工业部署可行性**——通过缓存、特征块划分以及混合 token 表示，显著降低延迟。  
- **理论深化**：Tri‑View Diffusion 将 **热力学概念** 引入推荐，为后续 **能量‑熵统一优化** 提供新视角。  

---

## 2️⃣ 跨域 / 跨学科 知识迁移与冷启动  

### 2.1 研究热点简介  
跨域推荐（Cross‑Domain Recommendation）旨在利用 **多个业务域**（如电影、音乐、购物）之间的交叉信息提升推荐质量。面临的关键难点包括 **数据不平衡、领域特征差异、ID 不可迁移** 以及 **冷启动（新用户/新领域缺少交互）**。本方向的创新点在于 **利用文本/语言模型作为桥梁** 或 **混合专家网络** 来实现更细粒度的知识映射。

### 2.2 代表性工作  

| 论文 | 关键技术 | 解决的核心痛点 | 实验覆盖 |
|------|----------|----------------|----------|
| **① LLM‑EDT**（同上） | LLM 生成跨域行为 + 双相训练 | 域不平衡、跨域转移 | 3 公共数据集 |
| **⑬ TextBridgeGNN** | 文本做语义桥梁 + 层次 GNN 预训练 + 相似转移初始化 | ID 不可迁移、结构不兼容 | 跨域、多域、零训练设置 |
| **④ Adaptive Knowledge Transfer** | 混合专家网络 + 对抗生成网络 + 聚类迁移 | 跨学科冷启动、实体稀缺 | 20 个极端场景实验 |
| **⑦ HKRAG**（视觉文档） | 双掩码检索器 + 不确定性驱动生成 | 细粒度（fine‑print）知识缺失 | 开放域视觉 QA 基准 |

### 2.3 细分论文解读  

#### 2.3.1 **TextBridgeGNN**  
- **思路**：利用 **文本描述**（如商品标题、评论）作为跨域**语义桥**，把原本孤立的 **ID‑embedding** 空间连通。  
- **预训练阶段**：文本信息驱动 **多层图传播**，学习 **domain‑specific** 与 **domain‑global** 表征。  
- **微调阶段**：提出 **Similarity Transfer Mechanism**，根据语义相似度将源域的 ID 向量 **初始化** 到目标域，从而实现 **ID 迁移**。  
- **结果**：在跨域、多个域以及 **无需微调的“training‑free”** 场景下均优于现有方法，且无需对大型语言模型进行实时推理，保持高效。  

#### 2.3.2 **Adaptive Knowledge Transfer for CDCKT**  
- **场景**：教育领域的 **跨学科冷启动知识追踪 (Cross‑Disciplinary Cold‑Start Knowledge Tracing, CDCKT)**——学生在新学科几乎没有行为记录。  
- **模块**：① 预训练源学科模型并对学生知识状态聚类；② **Mixture‑of‑Experts** 网络通过 **门控机制** 使用聚类属性作为跨域映射桥；③ **对抗判别器** 拉近同属性学生特征、拉远不同属性特征，实现 **特征分离**。  
- **实验**：在 20 种极端跨学科冷启动情境下验证显著提升预测精度，说明对抗学习与专家混合的组合能够有效缓解样本稀缺。  

#### 2.3.3 **HKRAG**（视觉文档）  
- **创新**：传统 RAG（Retrieval‑Augmented Generation）倾向检索“显眼”文本、图像，忽略 **细小文字、上下文细节**（fine‑print）。HKRAG 通过 **Hybrid Masking Retriever** 分别建模 **显著** 与 **细节** 知识，并使用 **Uncertainty‑guided Agentic Generator** 根据答案不确定度决定两类知识的融合比例。  
- **效果**：在开放域视觉问答基准（如 DocVQA）中 **零样本** 与 **监督** 两种设置下均显著超越基线，证明 **全局‑细粒度** 检索的必要性。  

### 2.4 趋势解读  
- **文本语义桥梁** 正在成为跨域传递的核心：无论是 **TextBridgeGNN** 的多层 GNN 还是 **LLM‑EDT** 的生成式行为扩充，都把 **自然语言** 当作领域间共享的“公共语言”。  
- **对抗学习 + 专家混合**（如 Adaptive Knowledge Transfer）提供了 **高阶非线性映射**，在 **冷启动** 场景表现突出。  
- **细粒度检索**（HKRAG）提醒我们，跨模态文档理解必须兼顾 **显著信息** 与 **细节信息**，未来可能迎来 **全谱检索** 的新框架。  

---

## 3️⃣ 人本、可解释、情感驱动的推荐与交互体验  

### 3.1 研究热点简介  
传统推荐系统往往以 **点击率、转化率** 为唯一指标，忽略了 **用户价值观、情感、信任** 等人本因素。近期出现 **Human‑Centered Recommender Systems (HCRS)** 研讨会、情感感知模型以及界面交互实验，标志着 **推荐伦理、可解释性、情感适配** 正式进入主流议题。

### 3.2 代表性工作  

| 论文 | 关注点 | 方法亮点 | 实验/结论 |
|------|--------|----------|-----------|
| **② Human‑Centered Recommender Workshop** | 价值观、信任、福祉等人本指标 | 召集跨学科（HCI、AI‑Safety、Social Computing） | 设立 3 大主题：人类理解、参与、影响；推动 LLM‑交互推荐等方向 |
| **⑫ Emotion‑Driven AIGC Recommendation** | 实时情感/意图驱动的内容推荐 | 多模态情感识别（ViT、Wav2Vec2、BERT）+ Attention‑Based 融合 | 在 AIGC‑INT、MELD、CMU‑MOSEI 等数据集上 F1 提升 4.3%，线上提升 15.2% 互动时长 |
| **⑭ Evaluation Sequence Effect** | 评价顺序对消费者评分的心理影响 | 实验 + 大规模二手数据分析（Yelp、Letterboxd） | “Rating‑First” 在高质量服务中提升评分，在低质量服务中降低评分；情感启发 + 认知负荷的中介效应被证实 |

### 3.3 细分论文解读  

#### 3.3.1 **Human‑Centered Recommender Systems Workshop**（第 2 研讨会）  
- **定位**：呼吁从 **“提升参与度”** 向 **“理解与惠及人类”** 转变，强调 **信任、透明
