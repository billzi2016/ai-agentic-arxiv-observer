# 2023-05-31 · cs.CL · Part 1/1

> 论文数：62 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑05‑31 cs.CL（计算语言学）每日研究动态报告  

**报告撰写原则**  
- 全文基于论文摘要，仅复述已出现的信息，严禁捏造。  
- 所有模型、数据集、方法名均保留英文原形。  
- 面向非专业读者，适当加入科普解释。  
- 结构化呈现：热点方向 → 代表性工作 → 新颖方法 → 值得关注的趋势 → 细分论文清单（按主题归类）。  

---

## Ⅰ. 当日热点方向概览  

| 热点方向 | 主要研究议题 | 代表性论文（序号） |
|---|---|---|
| **1️⃣ Transformer 位置编码与长度泛化** | 探讨不同位置编码（PE）对 Transformer 在更长序列上的迁移能力。 | 1 |
| **2️⃣ 小模型的程序化规划与推理** | 用 770 M‑11 B 参数的小语言模型学习程序化知识、实现高质量规划/重规划。 | 2 |
| **3️⃣ Prompt 与 “Lottery” 机制** | 通过搜索或结构化提示提升零/少样本任务表现；包括 Lottery Prompt、DTG、Prompt‑Ensembling。 | 5、29 |
| **4️⃣ Diffusion 与生成可控文本** | 使用扩散概率模型实现细粒度文本风格迁移。 | 6 |
| **5️⃣ 模型压缩、稀疏化与效率提升** | 结构化剪枝 + 知识蒸馏（ASR）、多段交互延迟（LAIT）等，降低计算成本。 | 7、10 |
| **6️⃣ 多语言/低资源技术** | 多语言 ASR、跨语言 TTS、跨语言医学生成、代码切换识别、低资源机器翻译等。 | 9、17、23、24、33、49、58 |
| **7️⃣ 认知/语言学建模** | 第二语言习得、抽象推理、“respectively” 语义推理、心理量表在 LLM 上的可靠性。 | 11、8、12、37 |
| **8️⃣ 安全、鲁棒与解释性** | Clean‑Label 后门、检测器对抗、域迁移鲁棒性、Shapley 值高效估计、主动 AED。 | 13、18、53、43、45 |
| **9️⃣ 结构化生成与语义解析** | 参数化抽取（Argument Quadruplet）、文本到表格、语义解析纠错、逻辑循环一致性、语言‑意义模型。 | 34、52、41、44、51 |
| **🔟 应用驱动** | 健康问答、虚拟家庭规划、图像说明、医学对话、教育设计、决策对话、情感分析等。 | 16、28、30、47、60、61 等 |

> **总体趋势**：  
1. **效率优先**——在大模型已十分成熟的背景下，研究大量涌现关于 **模型压缩（结构化剪枝、层级交互）** 与 **小模型知识蒸馏**，力图把高性能搬到资源受限的终端。  
2. **提示工程深化**——从 “是否有 Lucky Prompt” 到 **Deliberate‑then‑Generate (DTG)** 再到 **Prompt‑Ensembling**，显示社区正把 **prompt 设计** 当作可系统化、可优化的学习任务。  
3. **多语言 & 低资源** 继续是焦点，**跨语言语音、视觉‑语言、医学** 等任务通过 **共享表示、对齐正则化** 或 **多源元学习** 获得显著提升。  
4. **认知科学交叉**——语言模型的**抽象推理、句法归纳偏置、第二语言负迁移**等被系统性评测，表明 LLM 正在从“性能黑盒”向“认知可解释”转变。  
5. **安全与公平**——后门攻击、检测器对抗、域鲁棒性、解释性（Shapley）等议题同步提升，反映业界对 **AI 可靠性** 的高度关注。  

---

## Ⅱ. 代表性工作详解（按主题归类）

### 1️⃣ 位置编码与长度泛化  
**论文 1** 《The Impact of Positional Encoding on Length Generalization in Transformers》  

- **研究动机**：Transformer 在训练时通常只见到固定长度的上下文，真实应用中常需处理更长序列。位置编码被认为是制约 **长度泛化** 的关键因素，却缺乏系统对比。  
- **实验设计**：在 **decoder‑only Transformer** 上对比 5 种位置编码：  
  - **Absolute Position Embedding (APE)**  
  - **T5 的 Relative PE**  
  - **ALiBi**  
  - **Rotary**  
  - **NoPE（不使用任何显式位置编码）**  
- **任务**：一系列推理与数学任务（如计数、列表排序等），重点考察 **在更长测试序列上的表现**。  
- **核心发现**：  
  1. 常用的显式 PE（ALiBi、Rotary、APE）在 **长度外推** 上表现不佳。  
  2. **NoPE** 竟然**超越所有显式 PE**，且不增加计算。  
  3. 通过理论分析证明：NoPE 在 SGD 训练下可以隐式学习出类似 **T5 Relative PE** 的注意力模式。  
  4. **Scratchpad** 格式对长度泛化影响显著，并非总是有利。  
- **意义**：暗示 **显式位置嵌入并非必需**，对于需要长文本推理的任务，可考虑 **去除位置编码** 或通过 **训练策略让模型自行学习位置信息**。  

---

### 2️⃣ 小模型的程序化规划（Procedural Planning）  
**论文 2** 《PlaSma: Making Small Language Models Better Procedural Knowledge Models for (Counterfactual) Planning》  

- **背景**：大模型在规划任务上表现优异，但 **API 成本高、可复现性差**。  
- **方法**：  
  1. **Symbolic Procedural Knowledge Distillation**：把人工编写的程序化知识（如 OpenAI Gym 中的任务图）转化为结构化提示，注入小模型的常识层。  
  2. **Inference‑time Structured Algorithm**：在推理阶段使用 **scratch‑pad‑like** 结构化流程，确保步骤顺序清晰。  
  3. **Replanning 任务**：加入约束情境（如 “无法使用电话预约”），要求模型在已有计划上进行 **有约束的修改**。  
- **实验**：在 **770M‑11B** 参数模型上，对比同等规模的 **teacher LLM**（如 GPT‑3.5）在 **Planning** 与 **Replanning** 两项指标。  
- **结果**：小模型 **在多数指标上超过或匹配** 大模型，显示 **知识蒸馏 + 结构化推理** 能显著提升小模型的程序化能力。  
- **应用**：在 **VirtualHome**（虚拟家居环境）中成功执行规划任务，验证了真实环境可迁移性。  

---

### 3️⃣ Prompt 与 Lottery Prompt  
**论文 5** 《Exploring Lottery Prompts for Pre-trained Language Models》  

- **核心假设**：对每个输入实例，几乎必定存在一个 **Lottery Prompt** 能把 PLM 引导至正确预测。  
- **实现**：在 prompt 空间进行 **高效搜索**（基于梯度‑free 方法），找到 **强 lottery prompts**，并观察其具备 **显著的语言特征**（如特定词性、结构）。  
- **推广**：通过 **Prompt Ensembling**（不调参）将强 lottery prompts 跨样本共享，达到与传统微调相当的性能。  

**论文 29** 《Deliberate then Generate: Enhanced Prompting Framework for Text Generation》  

- **创新点**：在生成前加入 **错误检测（error detection）** 与 **候选纠错** 指令，引导模型先 **“思考”** 再 **“生成”**。  
- **实验范围**：20+ 数据集、7 类生成任务（摘要、翻译、对话等），均显著提升，部分任务达 **state‑of‑the‑art**。  

**关联趋势**：Prompt 已不再是单一“填空”，而是 **可组合、可层叠、可自检** 的调度系统。  

---

### 4️⃣ Diffusion‑Based 文本风格迁移  
**论文 6** 《Fine-grained Text Style Transfer with Diffusion-Based Language Models》  

- **模型**：基于 **扩散概率模型**（Diffusion Probabilistic Model），在 **StylePTB**（细粒度文本风格迁移标准数据集）上进行训练。  
- **特点**：  
  - 训练不依赖任何外部预训练权重，完全 **从零学习**。  
  - 在 **单属性** 与 **组合属性**（如同时改变 Formal ↔️ Informal + Positive ↔️ Negative）上均取得 **SOTA**。  
  - 在 **低资源** 环境下（仅 StylePTB 数据）仍超越使用 **BERT、GPT** 预训练权重的先前工作。  

---

### 5️⃣ 模型压缩与高效 Transformer 结构  

**论文 7** 《Accurate and Structured Pruning for Efficient Automatic Speech Recognition》  

- **目标**：在 **Conformer ASR**（融合卷积与自注意力）上实现 **结构化剪枝 + 知识蒸馏**。  
- **技术**：  
  - **二进制 mask + L0 正则化** 自动学习哪些模块可删减。  
  - **层级蒸馏**：逐层把未剪枝模型的知识迁移给剪枝模型。  
- **成果**：在 **LibriSpeech** 上实现 **模型体积 50%**、**推理成本 28%** 的下降，识别性能几乎不变，领先所有已报告的剪枝基线。  

**论文 10** 《LAIT: Efficient Multi-Segment Encoding in Transformers with Layer-Adjustable Interaction》  

- **思路**：对 **段落级** 输入（如 NLI 两段、阅读理解多段）使用 **双塔（Dual Encoder）** 先独立编码，再在 **后期层** 进行 **跨段交互**。  
- **优势**：保留 **跨段注意力** 的表达能力，同时在前几层大幅 **削减 FLOPs**（30‑50%）。  
- **实验**：覆盖 **NLI、QA、文档检索等** 多任务，实际延迟可降低 **数量级**。  

---

### 6️⃣ 多语言、低资源与跨模态  

| 论文 | 任务 | 关键创新 | 数据/评测 |
|---|---|---|---|
| **9** 《The Tag-Team Approach...》 | 多语言 ASR（印度多语言） | **Common Label Set (CLS)** + 语言 ID / 脚本转换 | 显著降低 WER，验证 OOD 稳健性 |
| **17** 《XPhoneBERT》 | 多语言 **phoneme** 表示 → TTS | **RoBERTa‑style 预训练**，330 M 句子、≈100 语言 | 在 TTS 中提升自然度 & 音调，适用于少量 TTS 数据 |
| **23** 《Automatic Discrimination of Human and Neural Machine Translation in Multilingual Scenarios》 | 人机翻判别 | 多语言预训练模型 + **源文本** 融入 | 单语训练仍能跨语言、跨系统泛化 |
| **24** 《Simple yet Effective Code‑Switching Language Identification...》 | 代码切换语言识别 | **Residual CNN+GRU** + **ASR 多任务预训练** + **银数据** | 在儿童英语‑汉语混合语料上 **55.3%** 提升 |
| **33** 《Med‑UniC》 | 跨语言医学视觉‑语言预训练 | **Cross‑lingual Text Alignment Regularization (CTR)** + **latent language disentanglement**（不需负样本） | 在 5 项医学图像任务、10+ 数据集上均领先 |
| **49** 《MetaXLR》 | 超低资源跨语言学习（NER） | **多源元学习** + **多臂赌博机** 选择语言 | 达到 SOTA，且在相同数据量下仍优于单源 MetaXL |
| **58** 《Strategies for improving low resource speech to text translation...》 | 低资源 **speech‑to‑text translation** | 多语言 ASR 预训练 → **CTC + 翻译** 双目标 | 仅 300 h 预训练数据，在 Tamasheq‑French 上 7.3 BLEU（+1.6） |

> **共性**：多数工作通过 **共享表示 / 对齐正则** 或 **多源元学习**，在 **极少标注** 情况下仍实现 **跨语言/跨模态迁移**。  

---

### 7️⃣ 认知/语言学建模  

| 论文 | 关注点 | 方法摘要 |
|---|---|---|
| **8** 《Large Language Models Are Not Strong Abstract Reasoners》 | 抽象推理基准（新建） | 系统评估 SOTA LLM，表现远低于常规 NLP 任务；提出 **因果路径引导** 可能提升 |
| **11** 《SLABERT Talk Pretty One Day...》 | **第二语言习得 (SLA)** 负迁移 | 建立 **MAO‑CHILDES**（5 语言）数据集；使用 **TILT‑based 跨语言迁移** 观察语言家族距离与负迁移的关联 |
| **12** 《What does the Failure to Reason with "Respectively"...》 | “respectively” 结构推理 | 合成数据 **WikiResNLI** + 实际数据 **NatResNLI**；发现缺少显式监督时模型难以捕获该结构 |
| **37** 《Revisiting the Reliability of Psychological Scales on Large Language Models》 | LLM 的人格测评可靠性 | 对 GPT‑3.5/4、Gemini‑Pro、LLaMA‑3.1 使用 **Big‑Five** 量表 2.5k 次 → 高一致性；可通过 **Prompt 指令** 模拟不同人格 |

**趋势**：语言模型正被系统化地放
