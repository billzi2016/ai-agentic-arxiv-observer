# 2022-10-31 · cs.CL · Part 1/1

> 论文数：43 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022‑10‑31 cs.CL（自然语言处理）研究动态报告**  
（共 43 篇论文，全部基于作者提供的摘要撰写，未作任何捏造或推断）

---

## 一、当日研究热点概览  

| 热点方向 | 涉及论文（篇数） | 关键技术/概念 |
|----------|----------------|--------------|
| **模型鲁棒性与可解释性** | 1、6、7、13、14、17、20、22、42 | 白盒字符级对抗攻击、Entailment Tree、法律理论评估、Teleportation Negatives、对抗负例生成、噪声通道模型、语义新颖性检测、信息论视角的注意力解释 |
| **高效模型／压缩与自适应推理** | 2、5、8、21、31、36 | CTC Blank Collapse、模块化混合自回归转录器（MHAT）、QuaL​A‑MiniLM、SSD‑LM 扩散语言模型、低资源句对对齐、Textless Speech‑to‑Speech 翻译 |
| **Prompt 与参数高效调优（PEFT）** | 4、23、29、34、35、40 | Genetic Prompt Search、AdaMix、Query‑refinement Prompt、语言特定子网络、模型中间体再利用、Demux 多情感嵌入 |
| **跨语言/多语言与代码切换** | 15、25、31、34、37、40 | XLM‑R/多粒度网络、Domain Curricula for MixMT、LASER/LaBSE 对齐、语言特定 Subnetworks、TaTa 表‑到‑文 数据、情感嵌入跨语言迁移 |
| **领域特化与数据/评估资源** | 3、11、12、19、28、33、38、41、42 | 合成 GEC 数据质量度量、因果跨度检测、VA 死因分类、SummFC 过滤式摘要数据、LILA 数学推理基准、FLANG 金融语言模型、PLM 校准、Joint Audio/Text Rescoring |
| **生成式与自回归改进** | 21、27、32、33、36 | 半自回归扩散模型、Failure Analysis Triplet 生成、Self‑Correction 迭代校正、金融语言模型、无文本监督的直接 S2ST |
| **健康/医学/NLP 应用** | 12、26 | VA 文本驱动死因分类、慢性疼痛叙述强度估计 |

> **整体趋势**：  
> 1. **从“更大”向“更快、更灵活”转变**——大量工作聚焦模型压缩、长度自适应、离线/无文本训练，以满足真实部署需求。  
> 2. **对抗安全与可解释性并重**——不仅提出更强的白盒/黑盒攻击，还通过 RL、信息论等手段提升模型解释可信度。  
> 3. **Prompt 与参数高效微调继续升温**，基因算法、混合适配器、子网络等方法显示出在少量标注情况下的显著增益。  
> 4. **数据质量评估与新基准建设**成为推动任务进步的关键，尤其在 GEC、摘要、数学推理、金融等细分领域。  

---

## 二、代表性工作分主题详述  

### 1. 模型鲁棒性、对抗与可解释性  

| 论文 | 任务/场景 | 方法核心 | 实验亮点 |
|------|-----------|----------|----------|
| **[1] Character-level White-Box Adversarial Attacks against Transformers via Attachable Subwords Substitution** | 文本分类/序列标注等 Transformer 任务 | ① 梯度定位最易受攻击的单词；② 将目标单词拆分为子词(Subtoken) 并利用 **Gumbel‑softmax** 进行可微分替换；③ 加入视觉与长度约束，实现最小字符改动 | 在句子级与 token‑级任务上成功率和编辑距离均优于既有攻击；人工评估表明攻击后标签保持不变 |
| **[14] SDCL: Self-Distillation Contrastive Learning for Chinese Spell Checking** | 中文拼写检查（CSC） | 使用 BERT 编码错误句子与纠正句子，**对比学习** 把错误 token 的隐藏表示拉近到对应正确 token | 在三套 CSC 数据集上显著提升 F1，证明对齐隐藏层对拼写纠错有效 |
| **[17] Pneg: Prompt-based Negative Response Generation for Dialogue Response Selection Task** | 检索式对话回复选择 | 采用大规模语言模型（如 GPT‑3）生成与上下文语义相似但不相关的“负样本”，作为对抗训练数据 | 与手工收集的负样本相比，自动生成的负样本提升检索模型的判别能力，实验覆盖多个对话数据集 |
| **[20] Controllable Factuality in Document-Grounded Dialog Systems Using a Noisy Channel Model** | 文档支撑对话生成 | 将生成过程拆解为 **P(response | context)** 与 **P(document | response, context)** 两个子模型（噪声通道），并通过 **解码近似** 进行控制 | 在多套开放域和任务导向的文档支撑对话数据上，事实性指标显著优于基线，且通过调节比例可在流畅度与事实性间平衡 |
| **[22] Semantic Novelty Detection and Characterization in Factual Text Involving Named Entities** | 细粒度新颖性检测（实体关系层） | 提出 **PAT‑SND** 模型，利用融合实体上下文的结构化表示进行新颖性判别并给出解释；同时构建标注数据集 | 在多个基线上实现大幅提升（显著超越 10 种对比方法），并能够给出“新颖”语句的具体关联路径 |
| **[42] Revisiting Attention Weights as Explanations from an Information Theoretic Perspective** | 注意力可解释性研究 | 通过 **互信息** 测度关联性，系统对比 Additive、Deep、Scaled‑Dot‑Product 三类注意力；探讨 Gumbel‑Softmax 温度对解释性的影响 | 实验显示 Additive 注意力在保留信息、对应互信息排名方面表现最佳，为设计解释友好型注意力提供理论依据 |
| **[6] RLET: A Reinforcement Learning Based Approach for Explainable QA with Entailment Trees** | 可解释问答（Entailment Tree） | 采用 **RL** 框架，以整棵树的累计奖励驱动 **Sentence Selection** 与 **Deduction Generation** 两模块；奖励函数与评估保持一致 | 在 EntailmentBank 三种设置上均超过单步 Seq2Seq 基线，首次将 RL 引入树状推理任务 |
| **[7] Do Charge Prediction Models Learn Legal Theory?** | 法律案件指控预测 | 提出 **Three Principles**（敏感性、选择性、无罪推定）评估模型是否遵循 **Four Elements Theory**；构建评估框架并公开代码/数据 | 在基准数据上发现现有模型虽满足选择性，但对敏感性和无罪推定仍不足，提供法律AI可信度评估新视角 |

**共性与差异**  
- **共性**：均围绕“模型为何给出该输出”展开，或通过对抗样本暴露薄弱环节，或通过信息度量/奖励函数直接量化解释性。  
- **差异**：攻击方向（字符级 vs 负例生成）侧重点不同；解释手段从 **对比学习**、**信息论**、**RL**、**噪声通道** 多样；法律/医学等特定领域加入了 **领域规则**（四要素理论、医学报告）作评估基准。

---

### 2. 高效模型、压缩与自适应推理  

| 论文 | 任务/场景 | 方法关键 | 实验结论 |
|------|-----------|----------|----------|
| **[2] Blank Collapse: Compressing CTC emission for the faster decoding** | 语音 ASR（CTC） | 深入分析 **blank** 标签在 Beam Search 中的贡献，提出 **Blank Collapse** 直接在解码阶段合并冗余 blank 计算 | 在 LibriSpeech 上提升解码速度至 **78%**，精度下降极小，且在模型更准时收益更显著 |
| **[5] Modular Hybrid Autoregressive Transducer (MHAT)** | 大规模端到端语音识别 | 将 **Label Decoder** 与 **Blank Decoder** 结构化分离；引入 **内部 LM 损失** 与 **HAT 损失** 使内部语言模型可独立适配文本 | 在谷歌内部 400k 小时数据上，使用 100B 句子文本适配后 **WER** 降低 12.4%（无 LM 融合）/21.5%（有融合） |
| **[8] QuaLA‑MiniLM** | 通用 NLP（尤其是 SQuAD） | 结合 **MiniLM** 蒸馏、 **Length Adaptive Transformer (LAT)**、**低位量化**，一次训练即可在任意推理预算下自适应 | 在 SQuAD1.1 上实现最高 **8.8×** 加速，准确率下降 <1%；对比所有已有高效模型均占优 |
| **[21] SSD‑LM: Semi‑autoregressive Simplex‑based Diffusion Language Model** | 文本生成、可控生成 | **半自回归** 生成块；在 **simplex (词表) 空间** 做扩散，直接利用 **分类器引导** 实现模块化控制 | 在开放文本生成上匹配/超越 GPT‑2，同等规模下显著提升多样性；在控制任务上表现优于其它扩散或基于提示的基线 |
| **[31] Very Low Resource Sentence Alignment: Luhya and Swahili** | 极低资源平行语料构建 | 评估 **LASER** 与 **LaBSE** 在 Luhya‑English 与 Swahili‑English 上的零样本对齐；在少量平行数据上进行 **微调** 并使用 **相似度阈值筛选** | 微调后 LaBSE 对齐准确率从 22% 提升至 **53.3%**，阈值过滤可达 85% 以上，为非洲低资源 MT 提供了可行路径 |
| **[36] Textless Direct Speech‑to‑Speech Translation with Discrete Speech Representation** | 端到端 S2ST（无文字监督） | 用 **离散语音表示** 替代文本目标，借助 **预训练语音编码器** 与 **Translatotron 2** 框架；对齐语音‑语音对无需转录 | 在 CVSS‑C 多语言语料与 Fisher 英‑西双语语料上，BLEU 与 **Translatotron 2** 持平，且在 Fisher 上比前沿无文本模型提升 **+18.5 BLEU** |
| **[41] Joint Audio/Text Training for Transformer Rescorer of Streaming Speech Recognition** | 两段式流式 ASR 重打分 | 将 **Transformer Rescorer** 与 **未配对的文本语料** 联合训练，使其学习仅依赖 **文本嵌入** 而不必全部依赖音频‑文本对 | 在 Librispeech 与内部大型数据上显著降低 WER，且不增加模型体积或推理时延 |

**共性与差异**  
- **共性**：均通过 **结构化分离**（blank/label、音频/文本、语言模型/声学模型）或 **自适应机制**（长度自适应、半自回归块）来削减计算或提升跨域适配能力。  
- **差异**：压缩手段从 **梯度分析**（Blank Collapse）到 **蒸馏+量化**（QuaLA‑MiniLM）再到 **扩散模型**（SSD‑LM）覆盖广泛；部分工作（MHAT、Translatotron）直接针对 **端到端语音** 场景，而其他（QuaLA‑MiniLM、SSD‑LM）则面向 **文本** 推理。

---

### 3. Prompt 与参数高效微调（PEFT）  

| 论文 | 任务 | 方法要点 | 实验表现 |
|------|------|----------|----------|
| **[4]
