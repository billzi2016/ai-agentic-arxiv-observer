# 2025-03-18 · cs.CV · Part 1/1

> 论文数：137 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2025‑03‑18 cs.CV 每日研究动态报告  
**栏目**：计算机视觉（Computer Vision）  
**收录篇数**：137 篇（第 1 / 1 部分）  

> **报告说明**  
> - 本报告严格依据论文标题与摘要撰写，未加入任何未出现的推断。  
> - 所有模型、数据集、方法名均保持原英文表述。  
> - 为便于阅读，先按研究热点对工作进行归类概览，再在每一大类中逐篇列出核心贡献、技术要点、任务场景以及使用的数据集或评测指标。  
> - 每篇摘要的要点均已完整保留，力求信息密度最高，兼顾非专业读者的可理解性。  

---

## 1. 视觉‑语言大模型（LVLM）与多模态理解的最新挑战  

| # | 论文标题 | 核心贡献 & 方法 | 任务/场景 | 数据/评测 |
|---|----------|-----------------|-----------|-----------|
| **1** | *Identifying and Mitigating Position Bias of Multi‑image Vision‑Language Models* | ① 提出 **Position‑wise Question Answering (PQA)** 量化 LVLM 对多图位置的推理能力。② 发现开源模型在后置图像上表现更好，商业模型在首尾图像上略好但中间图像欠佳。③ 提出 **SoFt Attention (SoFA)** – 通过线性插值在 **因果注意力** 与 **双向注意力** 之间平衡，实现训练‑free 位置偏差消除。 | 多图问答（Multi‑image VQA） | 在 7 种 LVLM（含公开与闭源）上对 PQA 任务进行系统实验，SoFA 显著降低位置偏差并提升整体准确率。 |
| **20** | *Where do Large Vision‑Language Models Look at when Answering Questions?* | 将 **iGOS++** 热图方法扩展至自由生成式 LVLM，提出 **视觉相关 token 选择** 机制以捕获答案‑图像关联。系统性分析不同 LVLM 在需要视觉信息的基准（如 VQA‑Hard）上的关注分布、结构差异及 LLM 规模影响。 | LVLM 可解释性、视觉注意力分析 | 公开的 VQA、NLVR、ScienceQA 等数据集；提供热图可视化代码。 |
| **10** | *See‑Saw Modality Balance: See Gradient, and Sew Impaired Vision‑Language Balance to Mitigate Dominant Modality Bias* | 通过 **BalGrad** 框架：① 梯度重加权，使 KL‑loss 对两模态的贡献均衡；② 任务梯度投影消除冲突梯度。理论证明不平衡梯度导致单模态占优。 | 抑制 “Dominant Modality Bias” 的 VL 任务 | UPMC Food‑101、Hateful Memes、MM‑IMDb，显著提升在受损模态下的鲁棒性。 |
| **21** | *Exploiting Inherent Class Label: Towards Robust Scribble Supervised Semantic Segmentation* | 利用 **class‑driven scribble promotion network**：在利用标注 scribble 的同时，依据类标签生成高质量伪标签。提出 **Localization Rectification** 与 **Distance Perception** 模块提升噪声抑制。 | 弱监督语义分割（Scribble） | 新建 **ScribbleCOCO**、**ScribbleCityscapes** 基准，展示对噪声和标注风格的鲁棒性。 |
| **28** | *ChatBEV: A Visual Language Model that Understands BEV Maps* | 创建 **ChatBEV‑QA**（137k 条）覆盖全局、车‑车、车‑路交互问答；微调 **ChatBEV** VLM，使其直接从 BEV 地图抽取上下文信息并回答。 | 交通场景 BEV 视觉‑语言问答 | 基于真实交通数据生成的多视角 BEV；评测包括准确率与回答一致性。 |
| **30** | *Multi‑Modal Self‑Supervised Semantic Communication* | 在语义通信系统中引入 **多模态自监督学习**：预训练阶段学习跨模态不变特征，随后在下游任务上微调。显著降低跨无线链路的训练传输开销。 | 语义通信、跨模态特征提取 | NYU Depth V2；指标包括通信量、下游任务精度。 |
| **39** | *Survey of Adversarial Robustness in Multimodal Large Language Models* | 系统回顾 **MLLM** 在文本、图像、视频、音频、语音等模态下的对抗攻击种类、基准与评估指标，提出未来研究方向。 | 对抗鲁棒性综述 | 包含攻击 taxonomy、数据集概览、评估框架。 |
| **40** | *FlexVLN: Flexible Adaptation for Diverse Vision‑and‑Language Navigation Tasks* | 将 **Instruction Follower**（监督学习）与 **LLM Planner**（大模型推理）层级结合；加入 **Verification Mechanism** 与 **Multi‑model Integration** 抑制 LLM 幻觉。 | VLN（跨数据集零样本迁移） | REVERIE、SOON、CVDN‑target 作为跨域验证集，显著领先所有既有方法。 |
| **43** | *SpaceVLLM: Endowing Multimodal Large Language Model with Spatio‑Temporal Video Grounding Capability* | 引入 **Spatio‑Temporal Aware Queries** 与 **Query‑Guided Space Decoder**；构建 **Uni‑STG**（480k 条、多任务）数据集。 | 视频时空定位（spatio‑temporal grounding） | 在 11 项基准上实现 SOTA，显示跨模态时空推理能力。 |
| **55** | *Intra and Inter Parser‑Prompted Transformers for Effective Image Restoration* | 通过 **Parser‑Prompted Feature Generation Network** 生成结构化解析信息；设计 **IntraPPA**、**InterPPA** 两种注意力机制以及 **Parser‑Prompted FFN**，在去雨、去雾、低光增强等任务中实现 SOTA。 | 图像恢复（去雨、去雾等） | 多个公开恢复数据集。 |
| **57** | *Fast Autoregressive Video Generation with Diagonal Decoding* | **Diagonal Decoding (DiagD)**：在时空 token 网格上沿对角线并行解码，配合 **Attention‑Alignment Fine‑tuning**，实现最高 10× 推理加速且保持画质。 | 自回归视频生成 | 多种长时序视频生成基准。 |
| **59** | *Growing a Multi‑head Twig via Distillation and Reinforcement Learning to Accelerate Large Vision‑Language Models* | 在早期视觉层上加装 **twig**，实现 **twig‑guided token pruning (TTP)** 与 **self‑speculative decoding (SSD)**；进一步提出 **TwigVLM++**（多头 twig + 两阶段蒸馏+强化学习）提升剪枝质量与生成速度。 | LVLM 推理加速 | 在 LLaVA‑1.5‑7B 上保留 96% 性能，视觉 token 剪枝率 88.9%，加速 154%。 |
| **71** | *CoSpace: Benchmarking Continuous Space Perception Ability for Vision‑Language Models* | 采用 2,918 张连续视角图片与 1,626 条 QA，构建 **CoSpace** 基准，评估 VLM 在 **连续空间感知**（同一视角下的微小旋转）上的一致性与准确率。 | 连续视角 VLM 推理 | 19 种 VLM（开源 + 商业）评测，发现大模型在一致性上仍不足。 |
| **115** | *MusicInfuser: Making Video Diffusion Listen and Dance* | 通过 **layer‑wise adaptability criterion** 与 **constructive influence function** 选取可调层，仅对少量层进行微调，即可让预训练文本‑to‑video diffusion 与音乐同步跳舞。 | 音乐驱动视频生成 | 在舞蹈数据集上实现更好节拍同步，训练成本低（单卡 1 天）。 |
| **126** | *ShapeShift: Text‑to‑Mosaic Synthesis via Semantic Phase‑Field Guidance* | 将 **Diffusion** 特征的语义方向信息用于 **phase‑field** 动态扩张，实现 **语义感知的重叠消除**；生成满足文字概念且无冲突的物体马赛克。 | 文本到马赛克布局生成 | 在概念表达任务上显著优于单纯几何约束方法。 |

**热点解读**  
- **位置／模态偏差**仍是多图 LVLM 的主要瓶颈，**SoFA** 与 **BalGrad** 为两条互补的缓解路线。  
- 可解释性与可视化（Paper 20）正逐步走向 **梯度/注意力对齐** 的细粒度分析，为后续 **安全‑可靠** 评估奠基。  
- **跨模态语言‑视觉推理** 继续向 **时空、BEV、连续空间** 扩展，有力支撑**自动驾驶** 与 **机器人导航** 场景。  
- **高帧率视频理解**（Paper 37）与 **Diagonally‑decoded 自回归**（Paper 57）展示了提升**时序细粒度**的两条路径：**帧率提升** 与 **解码并行化**。  
- **加速剪枝**（Paper 59）与 **twig** 架构已可在保持接近原模型效果的前提下，大幅降低计算成本，预示 LVLM 将更快进入边缘部署阶段。

---

## 2. 开放词汇／零样本检测与分割 —— “不需要人工标注”的新范式  

| # | 论文标题 | 创新点 | 任务/数据 | 关键结果 |
|---|----------|--------|-----------|----------|
| **2** | *LED: LLM Enhanced Open‑Vocabulary Object Detection without Human Curated Data Generation* | 直接在检测头中 **cross‑attention 融合 LLM 隐状态**，采用 **zero‑initialized adapter**；发现仅调优 LLM 前层即获最大增益。 | OVD（OmniLabel） | 在 Swin‑T 基础上提升 GroundingDINO 3.82%（8.7% GFLOPs 额外），更大 backbone 达 6.22%。 |
| **5** | *DescriptorMedSAM: Language‑Image Fusion with Multi‑Aspect Text Guidance for Medical Image Segmentation* | 将 **CLIP 文本编码** 融入 MedSAM，设计四种描述（N／NS／NL／NSL），并使用 **跨模态注意力** 融合。 | 医学分割（FLARE 2022） | NSL 提示在全监督下 Dice 0.9405，零样本保留率 76.31%，仅 50 张标注图即可恢复至 97.02%。 |
| **19** | *YOLO‑LLTS: Real‑Time Low‑Light Traffic Sign Detection via Prior‑Guided Enhancement and Multibranch Feature Interaction* | 三大模块：**HRFM‑SOD**（保留远距小标志）、**MFIA**（多尺度特征交互）与 **PGFE**（低光增强）。并发布 **CNTSSS** 夜间交通标志数据集。 | 低光交通标志检测 | 在 TT100K‑night、CNTSSS、GTSDB‑night 上分别提升 2.7%–7.5% mAP50，实时部署验证。 |
| **23** | *HSOD‑BIT‑V2: A New Challenging Benchmark for Hyperspectral Salient Object Detection* | 新的 **HSOD‑BIT‑V2** 大规模基准，涵盖小目标与前后景相似挑战；提出 **Hyper‑HRNet** 高分辨率网络并引入 **自相似光谱特征** 降维。 | 超光谱显著目标检测 | 在五大挑战上均超越已有方法，显著提升细粒度光谱利用。 |
| **31** | *Make the Most of Everything: Further Considerations on Disrupting Diffusion‑based Customization* | **Dual Anti‑Diffusion (DADiff)**：① 先生成 **prompt‑level 对抗向量**，② 在 UNet 上进行 **图像‑level 对抗**，并破坏 **自/交叉注意力** 相关性；加入 **local random timestep gradient ensemble**。 | 防止定制化滥用（隐私/操控） | 在 10‑30% 的跨提示、跨模型、跨机制评测上显著提升防御效果。 |
| **34** | *Light4GS: Lightweight Compact 4D Gaussian Splatting Generation via Context Model* | **显著剪枝**（>64%）+ **熵受限球谐压缩** + **深度上下文模型** 实现 **120×** 存储压缩、渲染 fps 提升 20%。 | 动态 3DGS（4DGS） | 在 4DGS 基准上保持或提升渲染质量，同时大幅降低存储与计算。 |
| **42** | *A‑SCoRe: Attention‑based Scene Coordinate Regression for wide‑ranging scenarios* | 用 **Transformer‑style attention** 替代 CNN，直接在描述子图上做注意力，支持 **dense / sparse** 输入（深度图、SLAM、SfM）。 | 场景坐标回归（定位） | 在多基准上与 SOTA 持平，且显著降低模型体积与存储需求。 |
| **45** | *Rethinking Cell Counting Methods: Decoupling Counting and Localization* | 将计数与定位 **解耦**：计数网络在中间特征上预测全局数量并生成粗密度图；定位网络在粗密度图辅助下恢复高分辨率密度图。加入 **全局消息传递**。 | 细胞计数（显微镜） | 在四个数据集上均超越 SOTA，展示解耦学习的强大效能。 |
| **68** | *Comparative and Interpretative Analysis of CNN and Transformer Models in Predicting Wildfire Spread Using Remote Sensing Data* | 对 **AutoEncoder、ResNet、UNet、Swin‑UNet** 在十年加州遥感火灾预测任务上进行量化与 XAI 对比。 | 野火扩散预测 | Swin‑UNet 与 UNet 在预测精度与可解释性上领先，提供模型选择指引。 |
| **72** | *Lightweight Gradient‑Aware Upscaling of 3D Gaussian
