# 2024-09-17 · cs.CL · Part 1/1

> 论文数：65 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑09‑17 cs.CL 每日研究动态报告**  
（共 65 篇论文，已按研究主题聚类，以下内容全部依据摘要撰写，未出现的信息均未添加）

---

## 1. 关键热点概览

| 热点方向 | 代表性工作（论文编号） | 主要贡献/趋势 |
|---|---|---|
| **模型高效化 / 参数‑压缩** | 7 Propulsion、20 KVPruner、18 Quantization、11 TRIM、31 Compression、47 Diversity‑Centric Data Selection | ① 参数‑高效微调 (PEFT) 通过极少参数（如 Propulsion 0.086 M）实现与全微调相当的性能；② 结构化剪枝 (KVPruner) 和宽/深剪枝显著降低 KV‑cache 及显存占用；③ 低位量化 (FP8、AWQ、GPTQ) 在 70 B 规模模型上仍能保持指令跟随能力；④ 通过 **Token Reduction (TRIM)** 直接在多模态 LLM 中削减视觉 token；⑤ 多样性‑驱动的数据子集选择 (47) 让少量高质量指令数据即可提升大模型表现。 |
| **多模态大模型（MLLM）** | 11 TRIM、26 BLIND‑VALM、14 CAST、49 NVLM、46 CoCA、38 Kahaani、64 Survey of MLLM Landscape | ① 视觉‑语言对齐指标转向 **自洽性**（CAST）而非 VQA 正确率；② **BLIND‑VALM** 证明仅使用 CLIP 文本特征即可匹配显式图像检索的效果；③ **NVLM** 融合 decoder‑only 与 cross‑attention 优势，提出 1‑D tile‑tagging 以处理高分辨率图像；④ 对安全性进行 **宪法校准 (CoCA)**，恢复多模态模型在恶意图像下的安全意识。 |
| **评估与基准建设** | 5 CREAM、15 DynamicNER、21 RoMath、39 LOLA、40 Task‑Arithmetic for Speech Translation、45 CORE‑Bench、42 GCA Hallucination Detection、44 THaMES、48 Zero‑Shot Focalization | 多模态、跨语言、长文本、会议摘要、数学推理等场景均出现 **新基准**，并普遍采用 **reference‑free**、**ELO 排名**、**图结构对齐** 等更细粒度评价手段；这些基准强调 **可重复**、**低成本** 与 **跨语言/跨任务** 的统一评估。 |
| **公平性、偏见与安全** | 10 GOSt‑MT、27 SAGED、53 Tokenizer Fairness、57 HEARTS、50 AraDiCE、43 SpMis、46 CoCA | ① 用 **知识图谱** (GOSt‑MT) 量化 MT 中职业‑性别偏差；② **SAGED** 引入对比基准、对比度校准和最大差异指标，揭示模型在国家/角色层面的系统性偏见；③ 从 **Tokenizer** 层面出发提出 **GPE**，提升 Tamil、Sinhala、Hindi 等复杂脚本的表征公平性；④ **HEARTS** 与 **AraDiCE** 分别在文本刻板印象与阿拉伯方言/文化上提供细粒度评估。 |
| **检索‑增强生成（RAG）与上下文可信度** | 8 Context‑Faithfulness、34 Trust‑Score & Trust‑Align、30 O1‑SAT analysis | ① 记忆强度与证据风格共同决定模型对外部证据的采信程度；② **Trust‑Score** 通过引用与拒绝能力对 LLM 在 RAG 中的可信度进行量化，**Trust‑Align** 有效提升多模型的引用质量与拒绝率；③ 对 O1‑preview 的 SAT 求解行为进行剖析，发现模型更倾向于调用外部求解器而非自主推理。 |
| **低资源语言 & 领域适配** | 9 African‑Languages Transfer、13 Typhoon‑Audio、36 Urdu ASR、31 Compression (低资源评估)、50 AraDiCE、61 Mobile‑Health SLM | ① 在 Kinyarwanda→Kirundi 的跨语言迁移实验中，多语言模型 (AfriBERT) 仍优于单语模型；② **Typhoon‑Audio** 通过混合语言数据提升泰语音频任务，接近 Gemini‑1.5‑Pro；③ 首个乌尔都对话式 ASR 数据集揭示 **Seamless‑large** 与 **Whisper‑large** 在读音 vs 对话场景的差异；④ 通过小模型 (TinyLlama) 演示移动端健康事件预测的可行性。 |
| **提示工程 & 交互式推理** | 19 MLPrompt、28 UPO、59 Program‑Trace Prompting、54 CoT for Speech Translation、25 RGER、60 REAL、56 Preference‑Tuning Survey、55 SLM Creative Writing | ① **MLPrompt** 把难遵守的规则翻译成其他语言以吸引模型注意；② **UPO** 在偏好优化循环中加入不确定性估计，降低噪声偏好；③ **Program‑Trace** 用结构化 Python 步骤暴露 CoT 推理过程，便于错误分析；④ **RGER** 将推理图结构加入示例检索，提升数学/逻辑任务表现；⑤ **REAL** 用响应嵌入相似度挑选“最不相似”对，以提升对齐数据质量并节约标注成本。 |
| **特定任务创新** | 1 ReXErr、2 BAD, 4 ASL‑to‑Text, 6 Attention‑Seeker, 12 Contextual Breach, 17 No‑Code Cobots, 22 Word‑Guessing Game Tactics, 23 Diversity‑Grounded Intent Detection, 24 Semformer, 29 ChatGPT Augmentation for ABSA, 31 Compression Impact, 33 Spontaneous Speech Punctuation, 38 Kahaani Storytelling, 41 FLAN‑T5 Distillation for Document Understanding, 58 ProSLM, 63 SC‑Phi2, 65 Event‑Comprehension Review | 这些工作分别在 **错误合成**（ReXErr）、**双向自回归扩散**（BAD）、**手语‑文本翻译**（ASL‑to‑Text）、**无监督关键短语抽取**（Attention‑Seeker）等细分任务上提出新方法，展示了 LLM 在医疗、动作生成、语言教学、代码合成等多元应用场景的渗透。 |

---

## 2. 详细论文梳理

### 2.1 模型高效化与压缩  

| 编号 | 标题 | 方法亮点 | 任务/实验 |
|---|---|---|---|
| **7** | **Propulsion: Steering LLM with Tiny Fine‑Tuning** | 通过在每层插入极少量可训练参数（0.086 M）重新缩放权重，实现 10× 参数压缩；理论上基于 **Neural Tangent Kernel** 证明等价性 | 多任务基准（与 LoRA 对比）展示几乎不损失性能 |
| **20** | **KVPruner** | 全局 perplexity‑based 分析决定每块 KV‑cache 通道重要性，提供多种剪枝策略；仅 2 h LoRA 微调恢复性能 | 运行时内存降低 50%，吞吐提升 35% |
| **18** | **Exploring the Trade‑Offs: Quantization Methods, Task Difficulty, and Model Size** | 评估 FP8、AWQ、GPTQ 在 1B‑405B 参数模型上的 13 项任务；发现 **FP8** 最稳健、**AWQ** 优于 **GPTQ**；硬任务并非 Accuracy 损失最大 | 量化对指令遵循、幻觉检测的负面影响尤为显著 |
| **11** | **Less is More: A Simple yet Effective Token Reduction Method for Efficient Multi‑modal LLMs** | **TRIM** 利用 CLIP 视觉相似度挑选关键图像 token，模仿 VQA 人类注意；在 12 个数据集上大幅降低计算而保持性能 | 多模态 LLM（VQA、图像问答） |
| **31** | **Evaluating the Impact of Compression Techniques on Task‑Specific Performance** | 对 **LLaMA‑2‑7B** 进行 Magnitude Pruning、SparseGPT、Wanda；提出 **Jensen‑Shannon Divergence** 评价压缩后行为，发现 perplexity 下降并不代表下游任务保留 | 大规模任务集实验显示 SparseGPT/Wanda 在 50% 稀疏度仍保留 perplexity，却显著下降任务准确率 |
| **47** | **Diversify and Conquer: Diversity‑Centric Data Selection with Iterative Refinement** | 采用 k‑means 聚类全局覆盖，迭代重抽样降低异常点影响；在 NL reasoning、code、math 任务上分别提升 7%（相对随机）和 3.8%（相对 SOTA） | 说明 **数据多样性** 在指令微调中比单纯质量更关键 |

### 2.2 多模态大模型（MLLM）  

| 编号 | 标题 | 创新点 | 评估/实验 |
|---|---|---|---|
| **11** | **TRIM** | 视觉 token 选取基于 CLIP 相似度，模拟人类视觉注意 | 12 数据集，性能几乎不降 |
| **14** | **CAST** | **Cross‑modal Alignment Similarity Test**：让模型自评两场景相似度的真实性，检验**自洽性**而非客观准确率 | 无 ground‑truth，证明所有具备能力的 VLM 必须自洽 |
| **26** | **BLIND‑VALM** | 将 VALM 中显式图像检索替换为 CLIP 文本嵌入；模型大小/预训练语料相同下性能相当 | 在 VLU、NLU、语言建模任务上与原 VALM 持平且更高效 |
| **49** | **NVLM 1.0** | 融合 decoder‑only 与 cross‑attention 优势；提出 **1‑D tile‑tagging** 处理高分辨率图像；大量高质量多模态数学、推理数据提升文本和视觉能力 | 在视觉‑语言基准、OCR、数学推理上逼近 GPT‑4o、LLaMA‑3‑V |
| **46** | **CoCA** | 使用宪法式安全原则对 MLLM 输出分布进行 **校准**，恢复模型在恶意图像下的安全意识 | 在安全与理解基准上均显著提升 |
| **38** | **Kahaani** | 多模态共创故事系统，融合 LLM、TTS、TTM、TTV，基于 **Freytag’s Pyramid** 与 **Propp** 框架 | 用户研究（3 对亲子）证明提升英语技能、故事结构认知 |
| **64** | **Survey of MLLM Landscape** | 系统回顾现有 MLLM 评测、伦理、安全、效率等维度，为后续研究提供路线图 | — |

### 2.3 评估与基准建设  

| 编号 | 标题 | 评测对象 | 关键技术 |
|---|---|---|---|
| **5** | **CREAM** | 会议摘要（长文本、对话） | **Reference‑free**、Chain‑of‑Thought + 关键事实对齐、ELO 排名 |
| **15** | **DynamicNER** | LLM‑驱动的命名实体识别，覆盖 8 语种、155 类实体 | **动态类别列表**、CascadeNER 两阶段轻量 LLM 方法 |
| **21** | **RoMath** | 罗马尼亚语数学推理（Baccalaureate、竞赛、Synthetic） | 首个非英语数学基准，覆盖低资源语言 |
| **39** | **LOLA** | 160+ 语言的 LLM，使用 **稀疏 Mixture‑of‑Experts** 结构 | 展示 **语言路由** 捕捉语言亲缘关系，缓解多语言诅咒 |
| **40** | **Task Arithmetic for Speech Translation** | 语音‑文本指令微调的语言扩展 | **语言控制模型** 解决任务算术导致的语言混淆 |
| **45** | **CORE‑Bench** | AI 代理在 **计算可复现性** 任务上的表现（270 任务） | 提供语言＋视觉子任务，
