# 2021-07-26 · cs.CV · Part 1/1

> 论文数：44 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑07‑26 cs.CV 每日研究动态报告  

**数据来源**：本报告基于 2021‑07‑26 当天 arXiv cs.CV 分类下的 44 篇论文的标题与摘要，严格遵循原文信息，未进行任何捏造或推断。  

---

## 目录
1. 【热点方向】视频理解 ↔ 跨模态检索  
2. 【热点方向】少样本 / 跨域学习  
3. 【热点方向】视觉‑语言语义嵌入  
4. 【热点方向】文本识别的新范式  
5. 【热点方向】点云与 3D 感知  
6. 【热点方向】大规模遥感与农业监测  
7. 【热点方向】网络结构创新与高效卷积  
8. 【热点方向】模型鲁棒性、偏差与公平性  
9. 【热点方向】合成数据、生成模型与安全  
10. 【热点方向】其他垂直应用（医学、表情、语音、深度估计）  
11. 趋势与展望  

---  

## 1. 视频理解 ↔ 跨模态检索  

| 论文 | 任务/场景 | 方法亮点 | 数据集/实验 |
|------|-----------|----------|--------------|
| **[1] ICDAR 2021 Competition on Scene Video Text Spotting** | 视频场景文字检测、追踪、端到端识别（SVTS） | 首个公开 **129** 段、21 种自然场景的全标注视频数据集；设定三大任务（检测、追踪、整体识别），提供统一评测协议 | 参赛 24 支队伍、46 份有效提交，验证了社区对视频文字定位的兴趣 |
| **[4] Temporal Alignment Prediction for Few‑Shot Video Classification** | 少样本视频分类 | 通过 **Temporal Alignment Prediction (TAP)** 预测两段视频所有时间位置的配对分数，实现序列相似度学习；配合上下文信息提升对齐精度 | 在 **Kinetics** 与 **Something‑Something V2** 上超越 SOTA |
| **[16] HANet: Hierarchical Alignment Networks for Video‑Text Retrieval** | 视频‑文本检索 | **三层语义分层**（事件、动作、实体）＋**层次对齐**（帧‑词、片段‑短句、全局‑全局） + 图注意力实现细粒度匹配 | 在 **MSR‑VTT** 与 **VATEX** 上实现领先性能，并提供可解释的关键概念学习 |
| **[29] Adaptive Hierarchical Graph Reasoning with Semantic Coherence for Video‑and‑Language Inference** | 视频‑语言蕴涵（判断句子是否从视频中蕴含） | **自适应层次图网络**：在视频、字幕、语言三层次上动态构建图结构；**语义一致性学习** 强化跨层语义对齐 | 在对应基准上显著提升，验证了图结构可随语言语义调整 |
| **[33] Spatial‑Temporal Transformer for Dynamic Scene Graph Generation** | 动态场景图（随时间演化的对象关系） | **双模块 Transformer**：空间编码捕获帧内关系，时间解码捕获跨帧依赖；可变长视频直接输入，无需切片 | 在 **Action Genome** 上取得最优动态场景图分数 |
| **[18] Learning to Adversarially Blur Visual Object Tracking** | 目标跟踪在运动模糊下的鲁棒性 | **对抗模糊攻击（ABA）**：先基于运动/光累积模型合成自然模糊，再通过 **OP‑ABA**（迭代优化）或 **OS‑ABA**（一次性预测网络 JAMANet）生成对抗帧 | 在 **OTB100、VOT2018、UAV123、LaSOT** 四大追踪基准上造成显著精度下降，验证对抗模糊的威胁 |
| **[26] Accelerating Video Object Segmentation with Compressed Video** | 半监督视频目标分割（VOS） | 利用 **压缩码流的运动矢量** 实现双向多跳 mask 传播；加入 **残差校正模块** 修正噪声矢量误差 | 在 **DAVIS‑17** 与 **YouTube‑VOS** 上实现最高 **3.5×** 加速，精度降幅极小 |
| **[8] Augmentation Pathways Network for Visual Recognition**（间接相关） | 数据增强的稳定训练 | 引入 **多路径** 网络：轻量路径处理轻度增强，重路径专门学习重度增强；路径间依赖交互抑制重增强副作用 | 在 **ImageNet** 上验证对多种增强策略兼容，且推理时参数/计算开销与单路径相当 |

**共性概括**  
- **从“静态‑图像”向“时序‑视频”迁移**：从文字检测到动作识别、检索、推理，研究重点转向 **时序对齐**、**跨模态语义桥接** 与 **高效时序特征传播**。  
- **数据与评测的推动**：ICDAR‑2021 SVTS 赛道提供首个大规模视频文字基准；其他工作分别在 **Kinetics、Something‑Something V2、MSR‑VTT、VATEX、Action Genome** 等公开数据集上展开。  
- **方法趋势**：① **对齐预测 / 序列相似度学习**（TAP） ② **层次/图结构建模**（HANet、Adaptive Graph, STTran） ③ **利用压缩信息降低计算成本**（运动矢量、残差校正） ④ **对抗性分析**（motion blur attack）  

---

## 2. 少样本 / 跨域学习  

| 论文 | 任务 | 创新点 | 实验 |
|------|------|--------|------|
| **[4] Temporal Alignment Prediction**（已在 §1） | Few‑shot 视频分类 | 对齐分数预测 + 时间上下文 | Kinetics / Something‑Something V2 |
| **[6] A Transductive Maximum Margin Classifier for Few‑Shot Learning (FS‑TMMC)** | Few‑shot 分类 | **最大间隔** + **跨域（support + query）** 通过 **L‑BFGS** 优化；利用未标记 query 调整超平面 | miniImageNet、tieredImageNet、CUB，取得 SOTA |
| **[7] Meta‑FDMixup** | 跨域 Few‑Shot Learning (CD‑FSL) | 利用 **少量目标域标签**：1）**Mixup** 跨源‑目标样本混合；2）**特征解耦模块 + 域分类器** 抽取域无关/特定特征 | 在多个跨域基准上显著缩小源‑目标差距 |
| **[14] Parametric Contrastive Learning (PaCo)** | 长尾识别 + Few‑shot | **类中心参数化** 对抗对比损失对高频类的偏向；在平衡数据下仍提升硬例学习 | CIFAR‑LT、ImageNet‑LT、iNaturalist‑2018、完整 ImageNet（81.8% Top‑1） |
| **[35] Improve Unsupervised Pretraining for Few‑label Transfer** | 少标签迁移 | 发现 **目标域未标记样本** 融入无监督预训练可提升聚类质量；提出 **渐进式 Few‑label Transfer** 框架 | 9 个下游任务，显著提升 few‑label 微调表现 |
| **[32] Revisiting Catastrophic Forgetting in Class Incremental Learning** | 类增量学习 | 通过 **对比类浓缩 (C4IL)** 使用对比学习的类聚集效应，抑制 **跨阶段混淆** 与 **分类器偏移** | 多数据集实验显示显著性能提升 |

**共性概括**  
- **跨域信息的主动利用**：Meta‑FDMixup 首次把 **目标域少量标注** 直接纳入 meta‑learning。  
- **利用未标记数据**：FS‑TMMC 将 **query** 视作约束，C4IL 与 PaCo 通过 **对比学习** 的类中心/浓缩来增强特征区分度。  
- **对齐/最大间隔与对比学习的结合** 成为提升少样本泛化的主要思路。  

---

## 3. 视觉‑语言语义嵌入  

| 论文 | 目标 | 方法要点 | 关键实验 |
|------|------|----------|----------|
| **[5] Boosting Entity‑aware Image Captioning with Multi‑modal Knowledge Graph** | 在图文配合的新闻文章中生成包含实体的字幕 | 构建 **文本子图（实体+关系）** + **图像子图（目标检测）**；跨模态实体匹配利用 **Wikipedia‑image 对齐**；整体通过 **图注意力** 融入 caption 生成器 | 在 **GoodNews** 与 **NYTimes800k** 上超越基线 |
| **[9] What Remains of Visual Semantic Embeddings** | 评估 ZSL 中视觉‑语义嵌入对词义信息的捕获 | 将 **ImageNet‑tiered** 拆分用于 ZSL，使用 **对比学习预训练** 防止语义泄漏；对 **词类比、层次结构** 进行系统评估 | 结果显示当下 ZSL 模型对词义关系（类比、层次）学习不足 |
| **[13] Language Models as Zero‑shot Visual Semantic Learners** | 用大规模语言模型（LM）做视觉语义推理 | **VSEP** 探针：把 **Transformer LM** 的上下文表征投射到视觉语义空间；在 **组合零样本** 场景下进行 **词‑视觉对齐** | 对短链组合表现优于静态词向量，指出缺乏互斥偏好限制 |
| **[14] Parametric Contrastive Learning**（亦在 §2） | 长尾 & ZSL | 参数化类中心帮助 **对比学习** 更好保持类间语义结构 | 在长尾与全数据集均提升，间接提升 ZSL 语义对齐 |
| **[31] Contextual Transformer Networks (CoTNet)**（提供更强的视觉特征） | 为视觉‑语言任务提供更具上下文感知的 backbone | 引入 **3×3 卷积编码的键上下文** 再与 query 共同学习 **动态注意力**；静态 + 动态特征融合 | 在图像分类、检测、实例分割皆取得 SOTA，提供更好视觉特征供语言对齐使用 |

**共性概括**  
- **跨模态知识图谱**（[5]）与 **语言模型的上下文表征**（[13]）正在成为提升 **实体/概念层面** 语义对齐的核心手段。  
- 评估层面 **[9]** 暂露了大多数 ZSL 模型对词义关系的学习缺失，提示未来需要 **更丰富的语言信息**（如 LM）而非静态词向量。  
- 强化的视觉 backbone（CoTNet、PaCo）为视觉‑语言对齐提供更高质量的特征。  

---

## 4. 文本识别的新范式  

| 论文 | 任务 | 创新 | 实验 |
|------|------|------|------|
| **[17] Towards the Unseen: Iterative Text Recognition by Distilling from Errors** | 处理 **未见字符序列** 的场景文字识别 | **迭代框架**：利用前一次预测生成的 **误差分布** 通过 **跨模态 VAE** 把离散字符映射到连续仿射参数，条件化下一轮特征；误差分布来自 **错误统计数据** | 在标准与 “train‑test 互斥” 两种设置上均领先 SOTA，特别是在完全未见词汇上表现显著 |
| **[19] Text is Text, No Matter What: Unifying Text Recognition using Knowledge Distillation** | 同时解决 **场景文字**（STR）和 **手写文字**（HTR） | 采用 **三种专用蒸馏损失**（序列层次、注意力映射、特征对齐）在 **可变长序列** 上进行 **知识蒸馏**；实现单一模型覆盖两大子任务 | 在公开 STR 与 HTR 基准上与各自最优模型持平或略胜；消融表明两阶段或域适应方法不如本蒸馏方案
