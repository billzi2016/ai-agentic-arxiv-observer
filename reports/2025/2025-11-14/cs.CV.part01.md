# 2025-11-14 · cs.CV · Part 1/1

> 论文数：120 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑11‑14 cs.CV 研究动态报告  

**数据来源**：本报告依据 arXiv 当日公开的 120 篇计算机视觉（Computer Vision）论文的标题与摘要撰写，所有信息均严格取自原文，未进行任何捏造或推断。  

---  

## 1. 总览与热点方向  

| 编号 | 主题关键词 | 涉及篇数 | 研究热点概括 |
|------|------------|----------|--------------|
| 1 | **实时监控与安全** | 5（[1],[4],[7],[12],[13]） | 短时序视频、无人机高空图像、人体微表情等场景的实时检测与识别，强调 **低延迟、轻量化** 与 **细粒度标注**。 |
| 2 | **多模态情感/情绪识别** | 6（[2],[12],[13],[14],[20],[21]） | 跨语言、跨视觉/音频模态的情绪推断，采用 **跨模态注意力、对比学习、层次原型对齐** 等手段提升类别不平衡与特征融合能力。 |
| 3 | **天气/降雨/气象预报** | 5（[3],[44],[58],[59],[60]） | 基于 **Vision Transformer / Space‑Time Transformer** 的短时降雨/降水强度预测，聚焦 **概率预报 (CRPS, RPS)** 与 **低算力实现**。 |
| 4 | **大语言模型（LLM）辅助标注** | 2（[1],[6]） | 通过 **LLM‑based 自动 caption** 或 **正负 Prompt 监督** 为视觉任务生成标签，显著提升少标注或零样本场景下的性能。 |
| 5 | **模型解释性、归因与可视化** | 2（[5],[23]） | 采用 **相位窗口搜索（PhaseWin）** 或 **视觉利用度度量**，在 **目标级别** 基础模型上实现 **近线性复杂度** 的高保真归因。 |
| 6 | **Out‑of‑Distribution (OOD) 检测** | 2（[6],[77]） | 引入 **正负 Prompt 监督** 与 **梯度引导的频谱/像素增强**（D‑GAP）提升对未见分布的辨识能力。 |
| 7 | **表情/微表情识别** | 4（[7],[11],[13],[14]） | 基于 **YOLOv11/12、DEFT‑LLM、MCN‑CL** 等轻量检测器和 **跨模态注意力 + 对比学习**，实现 **高精度、实时** 的表情判别。 |
| 8 | **知识蒸馏 & 异构网络压缩** | 2（[8],[18]） | **Heterogeneous Complementary Distillation（HCD）** 与 **Hierarchical Parallel Autoregressive ConvNet（HPAC）**，分别解决 **跨架构特征对齐** 与 **可训练 AR 压缩**。 |
| 9 | **医学影像分割、联邦学习 & 公平性** | 4（[9],[22],[31],[76]） | 通过 **频域风格重标定、双层原型对齐、因果图建模** 与 **协同特征聚合**，在 **数据分布异构** 与 **人口公平性** 场景下提升分割鲁棒性。 |
|10 | **Vision‑Language 大模型的 3D 能力** | 7（[10],[26],[33],[34],[43],[69],[70]） | 采用 **抽象 3D 框架（SandboxVLM）**、**超曲面嵌入（Hyperbolic）**、**状态空间模型（Mamba/Arcee）** 等，为 **空间推理、体素/3D检索** 注入几何语义。 |
|11 | **生成式模型安全 & 多样性** | 5（[19],[25],[45],[48],[79]） | **CLUE、SP‑Guard、SimuFreeMark** 等从 **无伪数据、显式安全约束** 切入，提升 **医学、合成媒体** 生成的可信度。 |
|12 | **多模态大模型路由/专家网络** | 4（[14],[24],[55],[87]） | **ERMoE、VisMem、AlignVQA、Multi‑type FCDD** 在 **稀疏路由、记忆增强、专家特化** 方面提供新范式。 |
|13 | **高效图像/视频压缩与生成** | 3（[18],[30],[41]） | **HPAC、Hybrid‑grained Cache（HGC）** 与 **Diffusion‑based Shape Completion**，兼顾 **压缩率、计算成本、生成质量**。 |
|14 | **自监督 & 语义感知特征** | 3（[75],[81],[83]） | **Φeat、EmbryoDiff、Phys‑Liquid** 通过 **物理先验、跨尺度特征融合** 学习更具 **几何/物理含义** 的表征。 |
|15 | **其它前沿** | 7（[16],[17],[29],[36],[38],[39],[42]） | 含 **时序稳定化（PAS）**、**二元验证工作流**、**社会属性预测**、**LoRA 融合投影**、**轻量注意力**、**DRL‑强化视频推理**、**透明玻璃液体测量** 等多元方向。  

> **总体趋势**：  
> 1. **跨模态融合** 成为主流，尤其是视觉‑语言‑时间三模态的统一建模。  
> 2. **大语言模型（LLM）在视觉任务中的标签生成、Prompt 设计与多任务适配** 正在快速普及。  
> 3. **轻量化、实时性** 与 **高精度** 并重；诸多工作在 **nano‑YOLO、Transformer‑lite、Sparse‑MoE** 的驱动下实现毫秒级推断。  
> 4. **解释性与安全性** 越来越受到关注：从 **归因搜索** 到 **OOD/Prompt‑监督** 再到 **生成式水印**，形成完整的可信链路。  
> 5. **医学、气象等关键行业** 的 **公平性、联邦学习、跨域迁移** 正在通过 **因果图、层次原型** 等方法落地。  

---  

## 2. 代表性工作与核心贡献（按主题组织）  

### 2.1 实时监控与安全  

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验与效果 |
|------|----------|----------|----------|-----------|
| **[1]** | Short‑Window Sliding Learning for Real‑Time Violence Detection via LLM‑based Auto‑Labeling | 提出 **短窗口滑动学习**（1‑2 s Clip） + **LLM 自动 caption 标注**，实现细粒度暴力事件捕获。 | 将完整帧信息全部用于短片的时序连续性，利用 LLM 生成高质量细粒标签。 | 在 **RWF‑2000** 上达到 **95.25 %**，对 **UCF‑Crime** 长视频提升至 **83.25 %**，验证实时可用性。 |
| **[4]** | YOLO‑Drone: An Efficient Object Detection Approach Using the GhostHead Network for Drone Images | 基于 **YOLOv11n**，引入 **GhostHead** 替换检测头，提升高空无人机图像检测精度与速度。 | GhostHead 通过轻量化特征聚合降低计算开销。 | 在 **VisDrone** 数据集上 **Precision +0.4 %**, **Recall +0.6 %**, **mAP@0.5 +0.5 %**，并略快于 **YOLOv8/v9/v10**。 |
| **[7]** | Facial Expression Recognition with YOLOv11 and YOLOv12: A Comparative Study | 对 **YOLOv11n** 与 **YOLOv12n** 两款轻量检测器进行 FER 任务的系统评估。 | 将 FER 数据集 **FER2013 / KDEF** 转化为检测任务，比较 **mAP、Precision、Recall**。 | **YOLOv12n** 在 KDEF 达 **mAP@0.5=95.6 %**，在 FER2013 取得 **mAP=63.8 %**；YOLOv11n 在 FER2013 保持更高 **Precision=65.2 %**，展现轻量模型在噪声环境下的鲁棒性。 |
| **[12]** | Language‑Guided Graph Representation Learning for Video Summarization | 提出 **LGRLN**：帧‑图生成 + **双阈值图卷积** + **语言引导跨模态嵌入**，实现高效视频摘要。 | 对帧顺序建图、前向/后向/无向三种边结构，显著降低参数（‑87.8 %）与推理时间（‑91.7 %）。 | 多基准实验均超越现有方法，代码已开源。 |
| **[13]** | Text‑guided Weakly Supervised Framework for Dynamic Facial Expression Recognition | 采用 **Vision‑Language 预训练模型** 提供 **细粒文本情感描述**（视觉 Prompt），并利用 **多粒度时间网络** 捕捉短‑长时序情感流。 | 解决 **MIL‑框架标签稀疏** 与 **情感时序一致性**；引入 **视觉 Prompt** 对齐文本与帧特征。 | 在 **Dynamic FER** 任务上提升 **generalization、interpretability**，对细微表情变化更敏感。 |

### 2.2 多模态情感/情绪识别  

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验与效果 |
|------|----------|----------|----------|-----------|
| **[2]** | MCN‑CL: Multimodal Cross‑Attention Network and Contrastive Learning for Multimodal Emotion Recognition | 提出 **跨模态注意力网络 + 对比学习**，解决 **类别不平衡、AU 时间建模、模态异构** 三大难点。 | **Triple Query** 机制 + **Hard Negative Mining** 消除冗余，提升情绪特征保真度。 | 在 **IEMOCAP** 加 **Weighted F1 +3.42 %**，在 **MELD** 加 **+5.73 %**，显著超越 SOTA。 |
| **[20]** | PROMISE: Prompt‑Attentive Hierarchical Contrastive Learning for Robust Cross‑Modal Representation with Missing Modalities | 通过 **多层次原型对齐 + Prompt‑Attentive 对比学习**，在 **模态缺失** 场景保持跨模态一致性。 | 动态生成 **模态‑特定 Prompt**，在缺失时仍能稳健映射。 | 多基准实验显示在 **缺失模态** 下精度提升 **8‑10 %**（相对），对比传统生成式补全方法更稳健。 |
| **[21]** | EmoVid: A Multimodal Emotion Video Dataset for Emotion‑Centric Video Understanding and Generation | 首个 **情感标注的多模态视频数据集**（动画、电影片段、贴纸），助力 **情感理解 + 生成** 双向研究。 | 包括 **情感标签、视觉属性、文本摘要**，并提供 **情感条件视频生成** 基线。 | 在 **Wan2.1** 上微调后，实现 **定量指标 +8.3 %**（SAT Real），证明抽象 3D 框架对情感生成有效。 |
| **[24]** | VisMem: Latent Vision Memory Unlocks Potential of Vision‑Language Models | 受人类记忆启发，加入 **短期 vs. 长期潜在视觉记忆** 模块，提升 VLM 对长序列的 **视觉保持** 与 **语义一致性**。 | **动态记忆查询** 在推理时对视觉特征进行再调用，无需额外训练。 | 在多项视觉推理与生成基准上 **相对提升 11.0 %**，并超过所有已公开对比模型。 |
| **[68]** | StyleQoRA: Quality‑Aware Low‑Rank Adaptation for Few‑Shot Multi‑Style Editing | 针对 **少样式编辑**，提出 **质量感知的 LoRA 低秩适配** 与 **混合路由 MoE LoRA**，自动决定每层最佳秩。 | **质量指标驱动的秩选择** + **风格‑共享/专用路由**，实现 10‑倍参数压缩仍保持高质量编辑。 | 在 5 种风格编辑基准上明显领先于普通 LoRA，且只需极少参数。 |

### 2.3 天气/气象预报  

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验与效果 |
|------|----------|----------|----------|-----------|
| **[3]** | DINOv3 as a Frozen Encoder for CRPS‑Oriented Probabilistic Rainfall Nowcasting | 将 **预训练 Vision Transformer (DINOv3‑SAT493M)** 作为 **冻结编码器**，上接 **V‑JEPA 投影头 + 概率分布头**，端到端优化 **RPS**。 | 采用 **离散经验 CDF（eCDF）** 预测 4 h 降雨累计量。 | 在 **Weather4Cast‑2025** 基准上 CRPS **3.5102**，相当于 **26 %** 的效果提升相较最强 3D‑UNet。 |
| **[44]** | A Space‑Time Transformer for Precipitation Nowcasting | 提出 **SaTformer**：全 **Space‑Time Attention** Transformer，配合 **分类化回归 + 类别加权损失** 处理降水长尾分布。 | **全局时空注意力** + **类别权重**，在极端降雨预测上表现突出。 | 获得 **NeurIPS Weather4Cast‑2025** “Cumulative Rainfall” 赛道 **第一名**。 |
| **[58]** | A Comparison of Lightweight Deep Learning Models for Particulate‑Matter Nowcasting in the Indian Subcontinent & Surrounding Regions | 采用 **CAMS 全球大气成分分析** 作为输入，设计 **三种轻量化专用网络**（针对 **PM1/2.5/10**）实现 6 h 预报。 | 关注 **低参数、快速推理**，适配印度次大陆特定空间分辨率。 | 与 **Aurora 大模型** 对比，显著降低 RM
