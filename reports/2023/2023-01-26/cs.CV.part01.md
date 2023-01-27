# 2023-01-26 · cs.CV · Part 1/1

> 论文数：43 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2023‑01‑26 cs.CV 每日研究动态报告  
**共 43 篇论文（第 1 / 1 部分）**  

> 本报告严格依据各篇摘要撰写，所有模型、数据集与方法名称均保留原英文。为帮助非专业读者理解，技术细节后附有通俗解释。报告采用 **热点方向 → 代表性工作 → 新颖方法 → 值得关注的趋势** 四层结构，并对同一方向的多篇论文进行共性概括后逐篇点评。

---

### Ⅰ 热点方向概览  

| 序号 | 方向 | 关键关键词 | 涉及论文 |
|------|------|------------|----------|
|①|**跨模态/多模态学习在医学、遥感与视频中的应用**|医学影像‑语言、Radiology Report‑X‑Ray、Remote‑Sensing、Video‑Language、RGB‑T、Egocentric 多传感器 | 1、5、6、8、10、17、18、20、34、36 |
|②|**Transformer 与自监督/对比学习在视觉任务中的深化**|ViT、Swin‑Transformer、Graph‑Contrastive、Self‑Supervised、CLIP、跨时空建模| 2、3、7、14、18、24、31 |
|③|**Diffusion 模型的噪声调度、分辨率提升与多模态扩展**|Noise‑Scheduling、Recurrent Interface Network、Simple Diffusion、Dual Diffusion、3DShape2VecSet| 12、16、42、43、39 |
|④|**模型压缩、加速与高效算子**|Meta‑Pruning、Binarization、Low‑Rank Winograd、Random Convolution、Sparse Granularity| 15、22、23、31 |
|⑤|**数据稀缺、Few‑shot / Continual / Unsupervised 学习**|Few‑shot NeRF、Dropout‑Few‑shot、Continual Egocentric, Unsupervised Detection, Self‑Supervised RGB‑T| 9、13、19、28、29、35 |
|⑥|**公平性、偏差与安全性分析**|Gender‑Bias, Under/Over‑diagnosis, Adversarial Attack, Anchor‑Free Detection| 17、27、41 |
|⑦|**特定任务的创新方法**|Cell‑Segmentation、建筑变化检测、动态场景生成、呼吸运动模拟、三维动画、冰川分割| 1、4、5、25、37、40 |

> **整体趋势**：2023‑01‑26 的 CV 研究继续围绕 **“跨模态信息融合”** 与 **“高效/可解释模型”** 两大主线展开；同时，**Diffusion 生成模型** 正在向 **高分辨率** 与 **跨域/跨模态** 方向突破；**模型压缩** 与 **公平性安全** 的关注度也在显著提升。

---

## Ⅱ 代表性工作详解  

### 1️⃣ 跨模态 / 多模态医学与遥感（方向①）

| 论文 | 任务 & 数据 | 核心贡献 | 关键技术 |
|------|-------------|----------|----------|
|**[1] PEN**|细胞显微图像的**实例分割**（2D/3D混合采样）|提出 **Projection‑Enhancement Network (PEN)**，把稀疏采样的 3D 体积压缩为 2D RGB 语义图，再与任意实例分割网络（如 CellPose）联合训练；在密集细胞场景中显著提升分割准确率。|子采样 3D → 2D RGB 语义压缩；与 CellPose 共享语义编码；对比最大强度投影（MIP）和 Mask‑RCNN。|
|**[5] MTGCD‑Net**|**离斜航拍**图像的建筑变化检测（双时相）|设计 **三路辅助任务**（屋顶/立面像素分类、屋顶‑图形偏移、屋顶匹配流）以解决因倾斜视角导致的建筑错位；通过 **多模态蒸馏** 将辅助信息融合到主干。|像素级建筑屋顶/立面分割、偏移学习、光流‑式匹配。|
|**[6] UESTC‑MMEA‑CL**|**多模态（RGB + 加速度 + 陀螺仪）**的第一视角（egocentric）活动识别，面向**持续学习** |首次提供 **多模态 egocentric** 数据集，包含同步视频与两类传感器，覆盖 32 类日常活动；对四种常见持续学习方法进行基准评估，展示多模态对抗遗忘的效果。|数据集构建、跨模态同步、持续学习基准。|
|**[8] Affective Faces for Goal‑Driven Dyadic Communication**|基于 **语言模型 + 视觉语言模型** 的对话生成——给定说话者的语音（文本），检索合适的听众面部表情视频|提出组合 **大型语言模型（LLM）** 与 **Vision‑Language Model（VLM）** 的框架，支持目标（人格、背景）条件化；新建 **Dyadic Conversation** 视频数据集。|LLM‑VLM 互相调用、可解释内部表征、跨模态检索。|
|**[10] Cross Modal Global‑Local Representation Learning**|肺部 X‑光（Chest‑X‑Ray）与放射学报告的 **跨模态对齐**，用于五类肺部疾病诊断|利用 **Indiana University Radiology Report (IU‑RR)** 公共数据集，训练 **全局‑局部注意力** 模块捕捉文字/图像共同特征；在 **监督** 与 **零样本** 两种设置下均取得 0.85‑0.87 的 AUC。|跨语言‑视觉注意力、零样本疾病分类。|
|**[17] Vision‑Language Models Performing Zero‑Shot Tasks Exhibit Gender‑based Disparities**|评估 **CLIP**、**ALIGN** 等零样本视觉语言模型在 **分类、检测、分割** 中的性别偏差|系统实验发现（i）不同性别的主体会导致显著的性能差异；（ii）模型校准也随性别变化；（iii）偏差源自语言模型的词嵌入偏见。|Zero‑shot 任务、社会偏差分析、模型校准。|
|**[27] Evaluate underdiagnosis and overdiagnosis bias of deep learning model on primary open‑angle glaucoma diagnosis**|基于 **OHTS** 眼底影像的葡萄膜青光眼检测|发现深度学习模型在 **女性‑年轻** 与 **黑人‑年长** 两个子群存在显著 **欠诊** 与 **过诊**，提示模型在少数族裔和年龄层面可能放大临床偏见。|子群分析、伦理风险评估。|
|**[20] DeepSent**|Sentinel‑2 **多光谱** 与 **多时相** 数据的超分辨率（将 20 m/60 m 波段提升至 10 m，最终 3.3 m）|首次将 **光谱融合** 与 **时间序列融合** 同时嵌入单一网络，而非先后顺序；在真实世界对比 WorldView‑2，显著提升细节保留。|光谱‑时序联合卷积、深度超分辨网络。|

> **通俗解释**：这些工作都在尝试把 **两种或更多信息源**（比如 3D 体积与 2D 图像、文字与图像、不同传感器的信号）拼在一起，让模型在“**看不清**”或“**数据缺乏**”的情况下仍能做出可靠的判断。尤其在医学和遥感等高风险领域， **跨模态对齐** 已成为提升鲁棒性的关键手段。

---

### 2️⃣ Transformer / 自监督强化视觉任务（方向②）

| 论文 | 任务 | 创新点 |
|------|------|--------|
|**[2] SkeletonGCL**|骨架序列动作识别|**图对比学习**：在 **跨序列** 建立 **类间紧凑、类间分散** 的图结构；引入 **实例 & 语义** 两层记忆库，提升对全局上下文的捕获。|
|**[3] Facial Expression Recognition using Squeeze and Excitation‑powered Swin Transformers**|表情识别|将 **Swin‑Transformer** 与 **SE‑block** 结合，引入 **SAM（Spatial Attention Module）** 以在数据较少时仍保持注意力聚焦；在 **AffectNet** 上 F1 = 0.542 超越 2022 ECCV ABAW 冠军。|
|**[7] Compact Transformer Tracker (CTTrack)**|单目标视觉跟踪|证明 **Vanilla ViT 自注意力** 已足够；通过 **Correlative Masked Modeling**（在训练时遮挡模板/搜索图像并重建）提升特征区分度；仅 ViT + box head，40 fps，刷新 5 大追踪基准。|
|**[14] Semantic Segmentation Enhanced Transformer Model for Human Attention Prediction**|显著性（视觉注意）预测|在 **Transformer 编码器** 共享的基础上加 **语义分割子任务**；针对多任务冲突设计 **Multi‑task Attention Module**；对齐“**人眼关注**”与 “**物体分割**” 两种认知线索。|
|**[18] STAN (Spatial‑Temporal Auxiliary Network)**|CLIP‑基视频任务（检索+识别）|**分支式空间‑时间模块**：对 **低层视觉模式** 与 **高层语义** 分别做时序上下文化，兼顾 **检索**（语义）和 **识别**（细节）两大需求。|
|**[24] Self‑Supervised RGB‑T Tracking**|红外‑可见光融合跟踪|利用 **无标签 RGB‑T 视频对**，构造 **跨输入一致性损失**；引入 **样本重加权** 粗糙过滤低质量对；实现 **完全自监督** 的跨模态跟踪，超过 7 个有监督基准。|
|**[31] The Power of Linear Combinations: Learning with Random Convolutions**|CNN 参数效率|实验表明 **不更新随机初始化卷积核**，仅通过 **1×1 线性组合** 即可达到竞争性能；随机卷积本身起到 **隐式正则化**，学习大卷积核时优势随尺寸增长。|

> **通俗解释**：Transformer 的 **自注意力** 能把图像或序列中远距离信息自动关联。上述工作展示了（1）**对比学习** 给图结构注入全局语义；（2）**轻量自监督** 让模型无需标注数据即可学会跨模态一致性；（3）**结构简化**（如 CTTrack、随机卷积）表明 **复杂变体往往是冗余**，只要设计好 **训练目标**（如遮挡重建）即可获得更好特征。

---

### 3️⃣ Diffusion 模型的噪声调度、分辨率与跨模态扩展（方向③）

| 论文 | 贡献概述 |
|------|----------|
|**[12] On the Importance of Noise Scheduling for Diffusion Models**|系统实验表明 **噪声调度** 对不同图像尺寸至关；提出 **输入尺度平移（scale‑by‑b）** 的简易技巧，使同一调度在 256→1024 全分辨率下均表现良好；与 **Recurrent Interface Network (RIN)** 结合，实现 **1024×1024** 单阶段生成，刷新 ImageNet 像素级扩散模型纪录。|
|**[16] Simple Diffusion**|针对 **高分辨率** 提出四条“**简化**”经验：①调节噪声计划；②仅放大 **特定层**；③在关键位置加入 **Dropout**；④采用 **下采样** 降低特征图分辨率；在 ImageNet 上实现 **无需采样修饰** 的 SOTA，验证 **简洁设计** 可匹配复杂级联或潜空间方法。|
|**[42] Dual Diffusion Architecture (DDA)**|解决 **鱼眼畸变图像** 的合成‑实域迁移问题：在 **DDPM** 框架中同步训练 **合成鱼眼 + 未标记实域**，用噪声统一两域分布；再加入 **一次性条件生成网络** 产生更可靠的噪声条件，提升真实鱼眼校正质量。|
|**[43] Understanding and contextualising diffusion models**|提供 **数学理论** 层面的解读：从 **反向扩散（reverse diffusion）** 的 **概率流** 与 **降噪** 视角阐释为何“从完全噪声恢复图像”可行，帮助读者在不关注实现细节的前提下把握扩散模型核心原理。|
|**[39] 3DShape2VecSet**|将 **神经场（Neural Fields）** 与 **Transformer‑friendly 向量集** 结合，为 **3D 形状** 的 **扩散生成
