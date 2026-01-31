# 2026-01-30 · cs.CV · Part 1/1

> 论文数：107 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑01‑30 cs.CV 每日研究动态报告**  
*(共 107 篇论文，约 5600 字)*  

---

## 一、报告概览  

- **文献规模**：本日 cs.CV 版块出现 107 篇论文，涉及**大语言模型、生成模型、异常检测、3D 感知、遥感/农业、医学影像、基准与数据集、效率与压缩**等多个热点。  
- **研究热点**：  
  1. **LVLM/MLLM 的可信度与安全**（对象/视频幻觉、语言先验、检索、提示、选择预测、模型压缩、RAG 注意力分散等）  
  2. **扩散/自回归生成模型的语义对齐与时空一致性**（表示引导、强化学习、几何约束、噪声‑频率耦合）  
  3. **视觉异常与伪造检测的“训练‑free”或少标学习**（自检索、特征锚点、跨模态 Prompt、条件兼容性）  
  4. **3D 重建、点云感知与几何表示**（持续状态、Gaussian 表示、层次解码、超球面自编码）  
  5. **遥感/农业大规模数据集与模型冗余**（BCS、建筑变化、光谱少样本、Slimmability）  
  6. **医学影像的几何感知、跨模态学习与自监督**（几何盲点、异常兼容、RL 优化）  
  7. **新基准与评测框架**（PhoStream、Lingua‑SafetyBench、TimeBlind、SANEval、LogicGaze、CoVA、OpenVTON‑Bench、FOTBCD）  
  8. **推理加速、令牌压缩、量化、剪枝**（VisionTrim、CAPA、LINA、TokenTrim、GRACE、DELNet 等）  

下面分别按研究方向展开，**每篇论文均给出核心贡献、方法要点、实验场景或数据集**，并在同一方向下进行**共性归纳、差异化亮点**的对比。

---

## 二、LVLM / MLLM：可信度、检索、提示与高效推理  

### 2.1 对象/视频幻觉抑制（Hallucination Mitigation）  
| 论文 | 核心贡献 | 方法亮点 | 实验与结果 |
|------|----------|----------|------------|
| **[1] Countering the Over‑Reliance Trap** | 揭示 LVLM 随生成长度增长会“依赖语言先验”，导致对象幻觉；提出 **Self‑Validation Framework**，在候选标题中自检对象存在性并进行**Caption Selection/Aggregation**。 | ① 语言先验‑Free Verification，② 训练‑free 框架，③ 通过采样候选进行后处理。 | 在 LLaVA‑v1.5‑7B 上提升 CHAIRI 指标 **65.6 %**，显著超越 SOTA 校准方法。 |
| **[15] Mitigating Hallucinations in Video LLMs** | 首次从 **对比解码** 出发，构造 **Spatiotemporal‑Semantic Contrastive Decoding**：对抗性负特征通过打乱时空一致性得到，解码时在对比损失中压制这些负特征。 | 通过负特征显式捕获 **时间‑语义错配**，而非经验式规则。 | 在多个视频问答/推理基准上显著降低幻觉率，且保持原有推理能力。 |
| **[61] One‑shot Optimized Steering Vector** | 将 **Steering** 视作跨输入可共享的 **生成锚点**，一次优化得到全局向量，仅在推理时注入单层，提升模型对幻觉的抑制和安全性。 | ① 方差‑驱动样本挑选，② 对比‑锚点正则化，③ 完全不改模型参数。 | 在 LLaVA‑1.5‑7B、Qwen2‑VL‑2B 等模型上，Hallucination Metric 提升 **≈10 %**，推理开销几乎为零。 |
| **[96] When RAG Hurts – Attention Distraction** | 发现检索增强（RAG）在 **检索文本过强** 时会 **分散视觉注意**，导致本应正确的视觉问答出错。提出 **MAD‑RAG**：双问题结构 + 注意力混合，保持视觉信息。 | 训练‑free，直接在推理阶段重构注意力路径。 | 在 OK‑VQA、E‑VQA、InfoSeek 上相较于原始 RAG 额外提升 **4.8–9.2 %**。 |
| **[84] CAPA** | 通过 **Attention Contribution**（注意力概率 × Value 大小）精细区分 “Probability Dumps”(可剪) 与 “Structural Anchors”(必保)，并在关键层剪枝视觉 token，随后 **FFN Approximation** 进一步压缩计算。 | 细粒度贡献度度量 + 线性近似；兼顾 **效率‑performance**。 | 在 LLaVA‑1.5‑7B、Qwen‑VL 等模型上实现 **3×** 推理加速，且 BLEU/Answer‑Acc 下降 < 1 %。 |
| **[25] VisionTrim** | **Training‑free** 的 Vision‑Token 压缩框架，包含 **Dominant Vision Token Selection (DVTS)** 与 **Text‑Guided Vision Complement (TGVC)**，保证高分辨/视频 MLLM 的视觉信息完整性。 | 全局‑局部视野融合 + 文本驱动 token 合并。 | 在多模态图像/视频基准上实现 **30–40 %** 计算削减，生成质量基本不变。 |
| **[84] (同上) 与 [84] 的补充** | 将 **Attention Contribution** 与 **FFN 线性化** 结合，实现对 **层次‑critical region** 的有针对性剪枝，提升推理速度。 |  — | 同上。 |
| **[55] Semantic Leakage from Image Embeddings** | 证明即使是 **压缩图像嵌入** 也会泄露语义，提示在 LVLM 系统中需防御此类“隐式泄漏”。 | 通过局部语义邻域对齐推断泄漏路径，提出 **SLImE** 框架。 | 在 CLIP、GEMINI、COHERE 上均能恢复语义标签，攻击成功率 **>80 %**。 |

**共性**：所有工作均聚焦 **“在不大幅改动模型结构/再训练”** 的 **推理阶段干预**（后处理、解码约束、注意力调节、token 剪枝）。  
**亮点对比**：  
- **[1]** 用 **对象存在性自验证**，专注生成文本层面的幻觉。  
- **[15]** 把 **时空‑语义对比** 引入解码，针对视频 LLM。  
- **[61]** 强调 **一次性向量** 跨任务共享，极低计算代价。  
- **[96]** 关注 **检索文本对视觉注意的负面冲击**，提供双问句解耦。  
- **[84] / [25]** 则从 **令牌层面** 直接削减计算，兼顾推理速度与质量。  

### 2.2 跨模态检索、组合查询与视觉语言对齐  

| 论文 | 关键贡献 | 方法要点 | 实验 |
|------|----------|----------|------|
| **[2] ScribbleSense** | 首次利用 **MLLM** 预测自由手绘 **scribble** 的编辑意图，并结合全局生成图像提取局部纹理，实现 **交互式 3D 纹理编辑**。 | ① MLLM 视觉推理 → intent；② 全局‑局部纹理锚定；③ 端到端交互式 pipeline。 | 在 3D 模型纹理编辑基准上获得 **SOTA** 交互体验分数。 |
| **[8] CoVA** | 引入 **音视频复合检索**（Composed Video Retrieval with Audio），提供 **AV-Comp** 基准，涵盖视觉+听觉差异的查询。 | **AVT Fusion**：多模态特征对齐，查询自适配最相关模态。 | 在 AV‑Comp 上 AP/Recall 超过传统单模态方法 **15 %**。 |
| **[24] ExpAlign** | 给出 **Expectation‑guided MIL** 的视觉‑语言对齐框架，利用 **soft‑MIL** 实现 token‑region 软匹配，辅以 **几何一致性正则**。 | 多尺度能量约束 + Top‑K 对比。 | 在 LVIS‑Open‑Vocabulary Detection 上取得 **AP\_r 36.2**，领先同尺度模型。 |
| **[33] OpenVTON‑Bench** | 统筹 **100K 高分辨 VTON** 对齐与评价，提出 **5 维度多模态评估**（背景、身份、纹理、形状、整体），并
