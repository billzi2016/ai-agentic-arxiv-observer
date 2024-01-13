# 2024-01-12 · cs.CV · Part 1/1

> 论文数：38 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑01‑12 cs.CV 每日研究动态报告**  
（共 38 篇论文，本文依据摘要原文撰写，未添加任何未出现的信息；专有名称、模型、数据集均保留英文原文；为了帮助非专业读者理解，本文在每个技术要点后都加入了通俗解释。）

---

## 一、热点方向概览

| 方向 | 代表性工作 | 关键技术 | 主要贡献 |
|------|------------|----------|----------|
| 视觉‑语言基础模型（Vision‑Language Foundation Models） | ViSAGe、AffordanceLLM、UMG‑CLIP、ModaVerse、APLe、OA assessment | 大规模跨模态对齐、细粒度/多粒度标注、提示学习、医学专用 VLP | 1）首次在全球 135 国范围内系统评估文本‑图像生成的视觉刻板印象；2）把大模型的隐式交互知识迁移到 “可交互区域” 任务；3）实现 CLIP 在图像局部、像素级别的多粒度对齐；4）提出直接在自然语言层面对齐大语言模型与多模态生成器，显著降低训练成本；5）在医学 X‑ray 与报告的配对任务上展示 VLP 的潜力。 |
| 高效 Transformer 与模型压缩 | MIA‑VSR、UPDP、Hyper‑STTN、SuperCluster、Hyper‑STTN、MIA‑VSR、UPDP | 掩码注意力、深度/通道剪枝、超图建模、超点图聚类 | 通过时序特征相似性掩码、块级深度剪枝以及超图/超点聚类，显著降低显存与计算需求，同时保持或提升精度。 |
| Diffusion 模型的提示工程与动画控制 | Seek for Incantations、RotationDrag、360DVD、Motion2VecSets、Adversarial‑Misaligned、Frequency‑Masking (Deepfake) | 自动 Prompt 学习、旋转特征追踪、360° 适配器、4D 向量集 Diffusion、频域掩码 | 1）学习到更符合扩散模型认知的自然语言提示；2）发现并利用特征在平面旋转时的急剧变化，提高点式编辑的准确性；3）为全景 360° 视频生成设计轻量适配层并提供首个配套数据集；4）用 4D latent‑set Diffusion 捕捉非刚性形变；5）证明对抗样本在扩散模型潜在空间中“漂移”，可用于检测；6）首次在频域掩码上训练深假检测器，提升跨模型、跨生成方式的鲁棒性。 |
| 新数据集、基准与评测工具 | ViSAGe、PCB‑Vision、RSC、AOITR、WEB360、PedSynth、seg‑metrics | 多模态标注、RGB‑光谱同步、道路‑树冠遮挡基准、城市 AOI 多源信息、合成行人意图、统一评测库 | 为视觉社区提供了覆盖全球刻板印象、电子电路回收、道路遮挡、城市功能区、全景视频、行人意图等多样场景的高质量基准，从而促进跨任务、跨模态研究。 |
| 医疗/生物图像专用方法 | OA assessment、Self‑supervised Dense Hierarchical Rep、Graph Relation Distillation、Seg‑metrics | CLIP‑style VLP、层次对比‑重建损失、实例图蒸馏、统一分割指标库 | 把通用视觉语言模型迁移到 OA 影像评估；提出兼顾粗细特征的自监督层次表示学习；通过实例/像素图蒸馏实现轻量化生物医学分割；提供统一、易用的分割指标 Python 包。 |
| 鲁棒性、公平性与可解释性 | ViSAGe（刻板印象偏见）、MDPR（ReID 多视角蒸馏）、AttributionScanner、Robustness‑aware 3D detection review、XAI benchmark (Decoupling Pixel Flipping) | 多视角蒸馏、元学习切片发现、跨模态一致性正则、鲁棒性评估框架、对齐度量 | 分别从社会偏见、跨模态特征共识、模型切片可视化与解释、自动驾驶 3D 检测的鲁棒性、特征剔除评估的一致性五个维度提升模型可靠性。 |
| 边缘/低资源部署 | Low‑light Image‑adaptive Module、Thermal Gesture Recognition (SNN+Sparse Seg), Embedded Planogram System, MIA‑VSR | 前置自适应滤波、脉冲神经网络、LoRA‑微调、能量收集 | 通过轻量化前处理或专用硬件（SNN、低分辨率热感）实现对资源受限平台（智能车舱、零售摄像头）的实时视觉功能。 |

---

## 二、细分方向深度解读与代表性工作

### 1. 视觉‑语言基础模型的突破与评估

#### 1.1 **ViSAGe: A Global‑Scale Analysis of Visual Stereotypes in Text‑to‑Image Generation**  
- **核心贡献**：构建 *ViSAGe* 数据集，覆盖 135 个国籍的视觉刻板印象，区分“可视化”（如 sombrero）与抽象（如 attractive）属性。实验显示，生成图像中这些属性出现频率是其他属性的 3 倍，且对非洲、南美、东南亚身份的攻击性更高。  
- **技术要点**：在已有文本刻板印象资源上加入可视化标签，并在多模态 T2I 模型上做系统评估，量化“默认”视觉表征的偏向性。  
- **科普解释**：相当于让 AI 画图时，看看它是否“把某些人画成我们常见的刻板形象”，并发现这类偏见在全球南方国家更明显。

#### 1.2 **AffordanceLLM: Grounding Affordance from Vision Language Models**  
- **核心贡献**：把大规模预训练的 VLM（如 CLIP）中隐含的交互、物理常识转化为 *可交互区域*（affordance）定位，显著提升 AGD20K 基准上的表现，且能在全网未见的对象/动作上实现零样本定位。  
- **技术要点**：利用 VLM 的 “世界知识” 进行跨模态提示，引导模型聚焦对象的功能部位；在多尺度超图上做特征融合。  
- **科普解释**：让 AI 不仅能说“这是一把椅子”，还能指出“坐的地方”在哪儿，即使它从未见过这种椅子。

#### 1.3 **UMG‑CLIP: A Unified Multi‑Granularity Vision Generalist for Open‑World Understanding**  
- **核心贡献**：首次在 CLIP 框架中加入 **图像‑级、区域‑级、像素‑级** 三层级的文字标注（伪标签），并通过 **统一多粒度学习** 同时提升检索、分割、全景分割等多任务性能。  
- **技术要点**：构造包含 region captions 与 pixel tags 的大规模训练集；使用参数‑高效微调策略，使模型兼顾细粒度局部和全局语义。  
- **科普解释**：让“一张图 + 一段文字” 的配对能够在“整张图是什么”“图中的哪个区域是什么”“像素点对应的文字标签” 三个层次上都懂得匹配。

#### 1.4 **ModaVerse: Efficiently Transforming Modalities with LLMs**  
- **核心贡献**：提出 **I/O 对齐** 思路：直接把大语言模型的输出文本映射到生成模型（图像、视频、音频）的输入，而不需要在潜在空间做多层投影。实现 **单阶段** 训练，显著降低数据与算力需求。实验在多模态基准上表现与最先进模型持平。  
- **技术要点**：借鉴 LLM‑as‑agent 设计，将语言指令转化为生成模型的“指令句”，从而省去多阶段的特征对齐。  
- **科普解释**：就像让 ChatGPT 直接写出画画或配音的指令，省去中间“把语言翻译成隐藏向量”的繁琐步骤。

#### 1.5 **APLe: Token‑Wise Adaptive for Multi‑Modal Prompt Learning**  
- **核心贡献**：在 CLIP 结构中实现 **视觉‑语言两端的分层 Prompt 学习**（先训练语言 Prompt 再训练视觉 Prompt），并引入 **Token‑wise Adaptive** 机制，使得不同层的 Prompt 能够自适应调节。  
- **技术要点**：结合层级训练思想和 token 级别的可学习提示，实现对齐效果提升且对 Prompt 长度更加鲁棒。  
- **科普解释**：把“怎么叫这个模型注意图片里重要的东西”和“怎么写文字让模型更懂你想要的东西”分开训练，使两者相互补充。

#### 1.6 **Application Of Vision‑Language Models For Assessing Osteoarthritis Disease Severity**  
- **核心贡献**：把 CLIP‑style 的 **Vision‑Language Pre‑training** 用于 **膝关节 X‑ray + 医生报告** 的联合评估，使用 **对比学习**（正负报告）强化模型区分不同 OA 严重度。  
- **技术要点**：将 X‑ray 图像和基于 OA 打分表格生成的文字报告视为跨模态对，训练模型捕捉二者间的语义对应关系。  
- **科普解释**：让 AI 不只看 X‑ray，还能“阅读”医生的文字说明，从而更准确地判断关节退化程度。

---

### 2. Transformer 与高效计算

#### 2.1 **Video Super‑Resolution Transformer with Masked Inter&Intra‑Frame Attention (MIA‑VSR)**  
- **核心贡献**：通过 **特征级掩码**（依据帧间相似度决定是否计算）以及 **跨帧/帧内注意力块**，在保持 PSNR 的前提下大幅降低显存与 FLOPs。  
- **技术要点**：只重用已增强的 SR 特征作为“补充信息”，并在块级预测掩码，跳过冗余计算。  
- **科普解释**：像是只在画面变化大的地方“重新绘制”，而在相似的帧之间直接复用已经处理好的细节，省时省资源。

#### 2.2 **UPDP: A Unified Progressive Depth Pruner for CNN and Vision Transformer**  
- **核心贡献**：提出 **块级深度剪枝 + 逐层渐进训练**，兼容含 Depth‑wise 卷积、Inverted Residual 等高效模块的 CNN；同样适用于 ViT。实验在 ConvNeXtV1 与多种 ViT 上得到 **参数 <1 %**、**推理时间 <10 %** 的轻量模型，且性能优于现有剪枝方法。  
- **技术要点**：利用 **多模态 Transformer** 将剪枝策略映射到不同网络结构，避免因直接去掉激活层导致权重失效。  
- **科普解释**：把网络“层层削减”，但每一步都做细致的微调，确保删掉的部分不会导致整体性能大跌。

#### 2.3 **Hyper‑STTN: Hypergraph Augmented Spatial‑Temporal Transformer Network for Trajectory Prediction**  
- **核心贡献**：在 **空间‑时间 Transformer** 之外，引入 **多尺度超图**（组大小可变）捕获群体行为的高阶关联；通过 **随机游走卷积** 学习超图特征，并在 **多模态 Transformer** 中融合。 在多个人群数据集上显著超越 SOTA。  
- **技术要点**：超图能够一次性表达 >2 人的交互关系，弥补传统 pairwise 注意力只能描述两两关系的局限。  
- **科普解释**：把“一群人相互影响”看作一种“超链接”，比只看两个人之间的关系更贴近真实的拥挤场景。

#### 2.4 **SuperCluster: Scalable 3D Panoptic Segmentation As Superpoint Graph Clustering**  
- **核心贡献**：将大规模点云的 **全景分割** 重新定义为 **图聚类**，仅需要局部辅助任务，无需昂贵的实例匹配。模型仅 **209k 参数**，是最优方法的 1/30，且在 S3DIS、ScanNet、KITTI‑360、DALES 上刷新 PQ 指标。  
- **技术要点**：利用 **Superpoint** 预分割得到局部图节点，随后在 **Transformer‑style Graph Clustering** 中进行全局聚类。  
- **科普解释**：把每一小块点云看成“超级点”，在图中聚类这些超级点就能快速得到每个物体的完整轮廓。

#### 2.5 **Hyper‑STTN 与 SuperCluster 的对比**  
- **共性**：均采用 **图结构**（超图或超点图）来捕获空间关系，并配合 **Transformer** 完成高效特征学习。  
- **差异**：Hyper‑STTN 侧重 **时空轨迹预测**（需要动态交互信息），使用 **随机游走卷积**；SuperCluster 侧重 **静态 3D 场景全景分割**，采用 **聚
