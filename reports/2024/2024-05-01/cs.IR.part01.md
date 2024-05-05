# 2024-05-01 · cs.IR · Part 1/1

> 论文数：9 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑05‑01  cs.IR 研究动态报告**  
（共计 9 篇论文，覆盖推荐系统、检索模型鲁棒性、跨模态检索、信息抽取及用户行为生理测量等多个前沿方向）

---

## Ⅰ. 当日研究热点概览

| 热点 | 主要议题 | 关联论文 |
|------|----------|----------|
| **图/序列推荐的稀疏性与负样本、冷启动问题** | 通过对比学习、硬负样本、LLM 知识蒸馏等方式提升推荐表现，尤其在用户稀疏、长尾商品上取得突破。| ① SCONE；③ Distillation Matters: DLLM2Rec；⑧ Efficient and Responsible Adaptation of LLMs |
| **大型语言模型（LLM）在推荐系统中的落地与成本** | 将 LLM 直接用于推荐虽性能优秀，但推理时延与算力成本高；研究聚焦于 **知识蒸馏**、**混合任务分配**、**查询式调度**等降低成本的方案。 | ③ DLLM2Rec；⑧ Hybrid adaptation；⑤ Exploring Positional Bias（LLM 生成攻击） |
| **推荐过程中的偏差与公平性** | 关注 **选择偏差（selection bias）**、**位置偏差（positional bias）** 对推荐结果的系统性影响，提出模拟/攻击与去偏方法。 | ⑤ Positional Bias；⑦ Selection Bias in Preference Elicitation |
| **跨模态（音频–文本）检索中的数据不平衡** | 通过 **ChatGPT**‑驱动的 **距离采样（distance sampling）** 进行文本变换，缓解“一对多”映射导致的检索退化。 | ④ Distance Sampling‑based Paraphraser |
| **信息抽取的任务与资源** | 新数据集（KVP10k）支撑 **Key‑Value Pair** 抽取的非预定义键场景；大型语言模型用于 **化学危害** 自动抽取，强调 **Prompt Engineering** 的重要性。 | ⑥ KVP10k；⑨ Chemical Food Safety Extraction |
| **用户行为的生理测量与搜索过程建模** | 首次利用 **EDA、PPG、EEG、瞳孔** 等多模态生理信号，对信息需求、查询、提交、相关性判断四阶段的认知负荷与情感波动进行量化分析。| ② Characterizing Information Seeking Processes |
| **神经检索模型的鲁棒性与安全** | 揭示 **Transformer 注意力的 positional bias** 可被利用进行 **query‑agnostic 内容注入攻击**，并提出补偿策略。| ⑤ Positional Bias |

> **总体趋势**：  
> 1. **LLM 与传统模型的协同**（蒸馏、混合分配）成为解决成本‑性能矛盾的主流思路。  
> 2. **数据质量与多样性**（硬负样本、文本改写、KVP 数据集）在提升冷启动、长尾以及跨模态检索效果上仍是关键瓶颈。  
> 3. **偏差与安全性**（选择偏差、位置偏差）逐渐受到系统层面的关注，相关的模拟器与攻击实验开始出现。  
> 4. **跨学科测量**（生理信号）为搜索交互研究提供了更细粒度的用户感知视角，预示着人机交互评估的下一代标准。  

---

##Ⅱ. 代表性工作及核心贡献

### 1. 推荐系统方向

| 论文 | 方法亮点 | 解决的问题 | 实验规模 |
|------|-----------|------------|----------|
| **SCONE**（①） | 基于 **score‑based generative models** 的 **Stochastic sampling**，同步生成 **contrastive views** 与 **hard negative samples**。 | ① 数据稀疏导致的表示学习不稳；② 负样本选择不佳导致对比学习效果低；③ 冷启动用户 & 长尾商品的推荐质量。 | 在 **6** 个公开基准（包括 MovieLens、Amazon 等）上全线优于最优基线；对 **用户稀疏** 与 **商品流行度** 两大维度均有显著提升。 |
| **DLLM2Rec**（③） | 两阶段蒸馏：<br>‑ **Importance‑aware ranking distillation**（依据教师置信度 & 学生‑教师一致性加权）；<br>‑ **Collaborative embedding distillation**（融合教师嵌入与协同信号）。 | ① LLM 教师知识噪声；② 教师‑学生容量差距；③ 语义空间不对齐导致的蒸馏失效。 | 对 **SASRec、GRU4Rec、NextItNet** 三种典型序列模型平均提升 **≈48 %**，在部分数据集上甚至超越原始 LLM 推荐器。 |
| **Efficient & Responsible Adaptation of LLMs**（⑧） | **双相任务分配**：<br>① 用传统协同过滤/学习‑to‑rank 处理“强用户”；<br>② 对 **weak/inactive** 用户采用 **in‑context learning** 把每段交互历史包装成独立排名任务交给 LLM。 | ① LLM 对海量长查询的推理成本高；② 子群体（弱用户）性能差导致系统鲁棒性不足。 | 在 **3** 个真实业务数据集上，弱用户比例下降约 **12 %**，整体 Top‑k 准确率提升 **≈3‑5 %**，且整体算力成本仅略增 **≈7 %**。 |
| **A First Look at Selection Bias in Preference Elicitation**（⑦） | 构建 **topic‑based preference elicitation simulator**，系统化评估选择偏差对后续推荐的放大效应；提供基准去偏方法（基于逆概率加权）。 | ① 现有公开数据缺失偏好询问交互；② 选取偏差在对话式推荐中的放大效应未被量化。 | 模拟实验显示，若不校正选择偏差，推荐列表中热门项目的 **over‑representation** 可提升 **≈15 %**；去偏后推荐准确率提升 **≈6 %**。 |
| **Exploring Positional Bias for Query‑Agnostic Generative Content in Search**（⑤） | 通过 **Transformer 注意力的 positional bias** 实现 **query‑agnostic** 内容注入攻击；对比 **gradient‑based** 攻击的通用性。 | ① 神经检索模型对非相关（广告）内容的鲁棒性不足；② 传统Lexical模型在此类攻击下更为稳健。 | 实验使用 LLM 生成的 **promotional text**（few‑shot prompting），发现只要控制注入位置即可显著降低相关文档的rank，而对 **lexical BM25** 幾乎无影响。 |

### 2. 跨模态检索方向

| 论文 | 方法 | 关键创新 | 实验结果 |
|------|------|----------|----------|
| **Distance Sampling‑based Paraphraser Leveraging ChatGPT**（④） | 采用 **Jaccard similarity** 计算文本对的语义距离；基于距离在 **ChatGPT** 上进行 **few‑shot prompting**，生成 **可控多样度** 的改写文本。 | ① 用 **distance‑controlled** 采样替代随机增强；② 将 **LLM** 作为可调节的 paraphraser，突破传统同义扩展的多样性瓶颈。 | 在 **AudioCaps、Clotho** 两大音频‑文本检索数据集上，检索 Recall@10 提升 **5‑7 %**，显著超过基于 WordNet/Back‑translation 的传统增强。 |

### 3. 信息抽取方向

| 论文 | 资源/方法 | 贡献 |
|------|----------|------|
| **KVP10k**（⑥） | 规模为 **10,707** 张标注图像，涵盖 **多模板、复杂布局**，并提供 **Key‑Value Pair** 抽取的统一评测协议。 | 首个聚焦 **非预定义键** 的大规模 KVP 数据集，填补了 KIE 与 KVP 之间的资源空白；同时提出 **KIE+KVP** 融合任务，推动模型兼顾细粒度与结构化抽取。 |
| **Extracting chemical food safety hazards …**（⑨） | 直接使用 **ChatGPT（GPT‑3.5）** 进行 **zero‑shot**/ **few‑shot prompting**，对科学摘要进行化学危害抽取；比较 **three prompt designs**（直接询问、步骤拆解、示例引导）。 | 步骤拆解式 Prompt 在 **93 %** 准确率上领先其他两种，验证 **Prompt Engineering** 对特定信息抽取任务的决定性影响；仅需普通 CPU 可完成，展示 LLM 在低资源场景的实用性。 |

### 4. 用户行为与生理测量方向

| 论文 | 实验设计 | 关键发现 |
|------|----------|----------|
| **Characterizing Information Seeking Processes with Multiple Physiological Signals**（②） | 受控实验 26 人，采集 **EDA、PPG、EEG、Pupil** 四类信号；四阶段：**Information Need (IN)**、**Query Formulation (QF)**、**Query Submission (QS)**、**Relevance Judgment (RJ)**；比较 **文本输入 vs. 语音输入**、**文本 vs. 音频反馈** 两种交互模式。 | - IN 阶段认知负荷最高且伴随轻微警觉提升；<br>- QF 需求更高的注意力集中；<br>- QS（尤其是口述）比 QF 负荷更大；<br>- RJ 阶段情感（兴趣、参与度）激增，说明答案获取后的心理奖励效应。<br>首次提供 **跨模态生理** 的量化基准，为后续 **对话式搜索**、**情感驱动交互** 提供实验依据。 |

---

##Ⅲ. 新颖方法深度剖析

| 方法 | 核心技术要点 | 为什么重要 |
|------|--------------|------------|
| **Stochastic Sampling (SCONE)** | - 采用 **score‑based generative model**（如 NCSN）在潜在空间中随机采样；<br>- 同时生成 **对比视图**（view augmentation）和 **hard negatives**（高相似度负例），两者共享同一采样过程，保证分布一致性。 | 解决了传统对比学习在稀疏图中负样本“太易”或“太难”导致的梯度不稳问题，提升了表示的 **uniformity** 与 **diversity**。 |
| **Importance‑aware Ranking Distillation (DLLM2Rec)** | - 计算 **teacher confidence**（logits 熵）与 **student‑teacher consistency**（相似度）加权样本；<br>- 只蒸馏 **可靠且易吸收** 的排名信息，避免噪声传递。 | 在教师（LLM）可能产生错误或不确定的推荐时，过滤不可靠知识，显著提升低容量学生模型的学习效率。 |
| **Collaborative Embedding Distillation** | - 将教师的 **embedding space** 与数据本身的 **协同信号** 融合，使用 **contrastive loss** 对齐两者。 | 直接对齐高维语义空间，克服了仅蒸馏 logits 时的 **semantic drift**。 |
| **Hybrid Task Allocation (LLM+RS)** | - **两阶段**：先用传统 RS 生成基线排名；在 **弱用户** 侧使用 **in‑context learning** 把用户历史包装为 **“prompt + ranking task”** 交给 LLM。 | 能把 LLM 的强语义推理能力集中在最需要提升的子群体，显著降低整体推理成本，同时提升子群体公平性。 |
| **Distance‑Controlled Paraphrasing** | - 用 **Jaccard distance** 量化两句文本的相似度；<br>- 按距离划分 **text clusters**，在同一簇内对 ChatGPT 进行 **few‑shot** 提示，让模型生成 **指定多样度** 的改写。 | 通过 **可调节的语义距离**，实现了比随机改写更可预测、更符合下游检索需求的文本增强。 |
| **Positional Bias Exploitation** | - 研究 **Transformer** 的 **position‑wise feed‑forward** 与 **self‑attention** 在无 query 条件下对文档位置的敏感度；<br>- 通过 **注入非相关文本**（仅改变位置）实现 **query‑agnostic** 攻击。 | 揭示了神经检索模型在 **位置编码** 上的系统脆弱性，为未来的 **鲁棒性防御** 提供了明确攻击面。 |
| **Prompt Engineering for Hazard Extraction** | - 对比 **direct query**, **step‑by‑step**, **example‑driven** 三类 Prompt；<br>- 采用 **few‑shot** 示例（两类食材）微调 LLM 对 **化学名词** 的抽取精准度。 | 证明 **Prompt 结构** 对 LLM 零样本抽取任务的影响可达 **10‑15 %** 的准确率差异，提示在实际业务部署时必须投入 Prompt 设计与验证。 |
| **Physiological Signal Analytics** | - 多模态同步采样（EEG、EDA、PPG、Pupil）<br>- 使用 **非参数重复测量检验**（Friedman + Nemenyi）对四阶段信号差异做统计检验。 | 给出最细粒度的 **认知负荷曲线**，为未来基于 **脑‑机交互** 的搜索系统（如自适应提示、实时干预）奠定实验基础。 |

---

##Ⅳ. 值得关注的趋势与未来工作方向

1. **LLM + 传统模型的协同范式**  
   - 通过 **蒸馏**（DLLM2Rec）或 **任务分配**（⑧）实现 **性能‑成本平衡**。预计将出现更多 **多模态蒸馏**（如视觉‑语言推荐）和 **层级混合**（轻量模型处理常规请求，LLM 只针对难例）的系统设计。

2. **负样本与数据多样性的主动生成**  
   - **SCONE** 的随机采样与 **ChatGPT‑驱动距离采样** 两种路径表明，**对比学习** 与 **跨模态检索** 均依赖 **高质量负样本**。未来可能出现 **生成式负样本框架**（如 diffusion‑based 短文本负例）以及 **自适应负样本难度调度**。

3. **偏差感知与去偏方法的系统化**  
   - **选择偏差** 与 **位置偏差** 两类研究首次在信息检索/推荐中形成 **偏差‑攻击—防御闭环**。后续工作可能聚焦于 **偏差感知的实时监控**（如在线估计用户选择概率）以及 **对抗训练** 来减弱 positional/selection 偏差的影响。

4. **大规模标注资源的构建**  
   - **KVP10k** 为 **Key‑Value Pair
