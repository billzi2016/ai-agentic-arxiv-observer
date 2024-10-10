# 2024-10-08 · cs.CV · Part 1/1

> 论文数：92 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑10‑08 cs.CV 当日研究动态报告**  
（共 92 篇论文，全文基于摘要原文撰写，未作任何推断或杜撰）

---

## Ⅰ 热点概览

| 主题 | 关键技术/模型 | 代表性论文（编号） |
|------|--------------|-------------------|
| **扩散模型与视觉生成** | 多概念融合（TweedieMix）、检索增强（ReFIR、DiffusionGuard、Training‑Free Open‑Ended Detection）、评估基准（HUB） | 3、4、14、10、45 |
| **大规模多模态与视频语言模型** | 视频时间基因模型（TRACE、TG‑Vid、Temporal Grounding LLM）、跨模态对齐（EMMA、Aria、GLOV） | 7、16、41、52、66 |
| **专业领域视觉** | 水下目标检测、遥感分割、SAR 目标识别、360°深度估计、森林点云、道路车道映射等 | 1、5、34、20、26、17 |
| **增量学习 / 少样本学习** | FSCIL 表示学习（CLOSER）、类共享属性（CASA）、Token‑层记忆（Core Tokensets） | 6、31、30 |
| **新型模型架构** | Vision Mamba（CV‑Mamba‑UNet）、SE(3) 等变性图网络、Mixture‑of‑Experts（Aria）、自适应 Prompt（ModalPrompt） | 5、19、52、35 |
| **系统化工具与基准** | 目标检测分析（Diagnosis/TIDE）、视频超分（SeeClear）、动作检测（Cefdet）等 | 1、29、25 |
| **实用化应用** | 边‑云协同卫星分析、尼泊尔身份证 OCR、伪造品检测、混合现实触摸、文档长 PDF 阅读 | 11、18、47、42、48 |

> **趋势概述**  
> 1. **扩散模型从“生成”向“安全、可控、可评估”快速演进**：从多概念融合（TweedieMix）→检索增强（ReFIR）→防御与审计（DiffusionGuard、Training‑Free Open‑Ended Detection），并配套全维度评估平台（HUB）。  
> 2. **视频大模型正向跨模态时序建模**：TRACE 引入因果事件建模、TG‑Vid 用时门控细化时间注意力、Temporal Grounding LLM 通过事件序列实现零样本定位，标志着从“单一文本生成”到“结构化时序推理”。  
> 3. **跨域检索与等变特征学习**：Equi‑GSPR 通过 SE(3) 等变图网络实现稀疏点云配准；SIA‑OVD 用形状不变适配器弥合图像‑Region GAP；GLRT‑ML 用全局似然比强化度量学习。  
> 4. **数据/参数高效化**：Core Tokensets 将记忆抽象到 token 级；ModalPrompt 通过双模态 Prompt 融合实现多任务指令微调；Aria 采用 Mixture‑of‑Experts 只激活少量专家参数，实现 4 × 推理加速。  
> 5. **任务化评估与基准化**：Holistic Unlearning Benchmark、PixLens、ActionAtlas、Temporal Image Caption Retrieval、AR​C (ViTARC) 等，为不同细分任务提供统一测评，促进“可比性”与“可复现性”。  

---

## Ⅱ 细分方向深度解读

### 1️⃣ 扩散模型与视觉生成（31 篇）

| 编号 | 题目 | 核心贡献 & 方法 | 任务/数据 | 亮点 |
|------|------|----------------|----------|------|
| 3 | **TweedieMix** | 将多概念扩散在推理阶段组合：① 前期对象感知采样保证目标出现；② 后期使用 Tweedie 公式在去噪空间混合自定义概念。 | 文本到图像/视频生成 | 兼容任意扩散模型；在图像‑视频两端均实现多概念高保真。 |
| 4 | **ReFIR** | 检索‑增强框架：最近邻检索高质量图像 → Cross‑Image Injection 将检索纹理注入已有 Large Restoration Model（LRM）。 | 图像修复（去噪、去模糊） | 零训练、即插即用，显著抑制 LRM 幻觉问题。 |
| 10 | **Holistic Unlearning Benchmark (HUB)** | 六维评估框架（faithfulness、alignment、pinpoint‑ness、multilingual robustness、attack robustness、efficiency）+ 33 个目标概念、16000 条提示。 | 文本‑图像扩散模型「概念消除」 | 首次系统化评估“忘记”能力，揭示无单一方法能兼顾全部指标。 |
| 14 | **DiffusionGuard** | 在扩散早期加入针对性对抗噪声；Mask‑augmentation 提升对不同遮挡的鲁棒性；提供统一防御基准。 | 文本引导图像编辑防护 | 对抗噪声生成效率提升，兼容多模型、对抗噪声迁移能力强。 |
| 15 | **PixLens** | 基于目标检测 + SAM 的 **disentangled** 评估体系：分别衡量编辑质量与潜在表示的可分离性。 | Diffusion 图像编辑 | 首个提供「编辑+保持」双维度标准，填补评估空缺。 |
| 22 | **Training‑free Diffusion Model Alignment (Demon)** | 通过噪声分布控制在推理时把概率质量引向高奖励区域；支持非可微奖励（VLM API、人类打分）。 | 文本‑图像扩散对齐 | 首个 **无梯度、无微调** 的偏好对齐方案；兼容多样化奖励。 |
| 38 | **Training‑Free Open‑Ended Object Detection & Segmentation** (VL‑SAM) | 将 CLIP 作为通用识别、Segment‑Anything 负责定位；利用 attention map 生成 prompt，无需任何标注训练。 | 开放世界检测/分割 | 零训练即可检测未见对象；演示跨模型通用性。 |
| 44 | **Pyramidal Flow Matching** | 将去噪轨迹视作金字塔多尺度流，唯一高分辨率层进行完整计算；端到端 Diffusion Transformer（DiT）统一训练。 | 大规模 5‑10 s 768p 视频生成 | 训练成本仅 20.7k GPU h，兼容 24 FPS，显著提升效率。 |
| 54 | **Shielded Diffusion (SPELL)** | 稀疏 Repellency 在采样 SDE 中加入排斥项，使生成轨迹远离「受保护」图像集合；可动态更新参考集。 | 提升多样性 / 防泄露 | 在保持 FID 的同时显著提升样本多样性，支持 1.2 M ImageNet 盾牌。 |
| 57 | **RepLDM** | 两阶段重编程：① Self‑attention‑guided 高质量潜空间初始化；② 像素空间渐进上采样。 | 高分辨率图像生成 | 少步数、高质量 HR 生成，超越所有同类方法。 |
| 58 | **Contrastive Learning to Fine‑Tune Feature Extraction for the Visual Cortex** | 使用对比学习将 CNN 特征与 fMRI 响应对齐，提升早期视觉 ROI 编码精度。 | 神经科学‑视觉编码 | 在多数据集、跨主体上均提升编码效果，验证 CL 迁移价值。 |
| 59 | **RefineStyle** | 动态卷积残差（低秩）加在 StyleGAN 动态核上；通过 token 对应矩阵控制残差复杂度。 | StyleGAN 图像逆向 & 跨域编辑 | 参数高效、仅需少量训练即可实现高保真编辑。 |
| 62 | **X2‑DFD** | 多模态 LLM+特征评估 → 强化特征 → 弱特征补充 → 端到端微调；实现可解释的 Deepfake 检测。 | Deepfake 检测 | 将解释性、可扩展性纳入框架，显著提升检测/解释性能。 |
| 63 | **Unsupervised Eye‑Region Segmentation** | 使用 SAM 自动精炼眼部先验 → 逐层噪声‑感知训练得到无标注分割网络。 | 眼部区域分割（VR/AR） | 仅 90%/85% 性能即可媲美有标注网络。 |
| 64 | **Adaptive Label Smoothing (ALS)** | 使非真类概率相同、最大概率不被过度约束，兼顾 OOD 检测与分类。 | 分类 + OOD 检测 | 在六大数据集上显著提升 OOD 检测同时不牺牲准确率。 |
| 66 | **GLOV** | LLM 通过提示生成 VLM prompt → 计算“offset vector” 作为 LLM 内部层偏置，形成隐式优化器。 | VLM 零样本分类 & 安全性 | 对 CLIP/LLava 等模型提供 15 %‑57.5 % 性能提升和显著鲁棒性增强。 |
| 68 | **Treat Visual Tokens as Text?** | 通过邻域感知注意、无效头剪枝、层级跳跃等降低 LLM 对视觉 token 的二次代价。 | 大规模 MLLM 推理加速 | 计算削减 88% 且保持基准性能，适用于 LLaVA、Qwen2‑VL 等。 |
| 70 | **RelitLRM** | Feed‑forward Transformer 结合几何重构 + Diffusion 生成可重光 3D 高斯 Splatting。 | 稀疏视图外光照重建 | 与基于密集视图的优化方法相当，却快数十倍。 |
| 71 | **TEOChat** | 融合时间序列遥感数据的指令微调 LLM；对话式完成建筑变化、灾害评估等任务。 | 时序 EO 对话 | 零样本超越多任务专用模型，展示跨模态时间推理潜力。 |
| 73 | **ByTheWay** | 基于注意力不一致度的 **Temporal Self‑Guidance** + **Fourier Motion Enhancement**，训练‑free 改善 T2V 结构连贯性与运动感。 | 文本‑视频生成 | 只增 0.03 s 推理时间，却显著降低抖动、提升动感。 |
| 75 | **Story‑Iter** | 全局参考交叉注意（GRCA）迭代加入先前帧信息，实现长篇（≤100 帧）故事可视化。 | 长篇文本‑视频 | 训练‑free 迭代提升语义连贯性，突破原始 T2V 5‑10 s 长度限制。 |
| 76 | **HiSplat** | 层次化 3D Gaussian Splatting：粗‑层捕全局结构，细‑层补纹理；误差感知与调制融合模块实现两层交互。 | 稀疏视图 3D 重建 | 两帧即可生成高保真新视图，跨数据集泛化优于单尺度。 |
| 78 | **Volcanic Eruption Data Splitting** | 采用累计直方图差异指数（CHD）迭代划分数据，用于时间序列火山数据集。 | 数据划分方法 | 在迁移学习/早停情景下表现更佳。 |
| 81 | **Backbone‑Optimizer Coupling Bias (BOCB)** | 系统性实验表明 CNN‑SGD、ViT‑Adam 等耦合显著影响预训练/微调表现。 | 视觉表征学习 | 为模型选型提供实证依据，促进更稳健的训练策略。 |
| 84 | **MIRACLE3D** | 只存每类均值形状 + 关键模态 → 生成多样化样本；加入 Gradient Mode Regularization 提升鲁棒性。 | 3D 类别持续学习 | 记忆仅 15% 竞争方案，仍保持 SOTA。 |
| 85 | **Temporal Action Localisation Challenge** | 重叠标签扩增 + 多模态特征（视频/音频）融合 + Weighted Box Fusion。 | 视频动作定位 | 获得 0.5498 最高分，夺冠。 |

> **技术走向**：从**“大模型直接生成”**向**“可控、可解释、可评估”**迁移；**检索/外部知识**、**对抗噪声**、**层次化/金字塔**的结构化建模成为提升质量与效率的关键手段。

---

### 2️⃣ 多模态大模型与视频语言模型（19 篇）

| 编号 | 题目 | 关键创新 | 目标/实验 |
|------|------|----------|----------|
| 7 | **TRACE** | 因果事件建模 + 任务交错 token 序列，实现视频 LLM 的时间事件预测。 | 视频时间定位（VTG） |
| 16 | **TG‑Vid** | 时间门控模块在 spatial/temporal attention 与 MLP 上分别引入 gating，强化时间感知。 | 视频问答等时间敏感任务 |
| 24 | **DTGVD** | 双重时间定位：为每轮对话生成其专属时间段；list‑wise 对比学习提升对话‑视频对齐。 | 视频对话生成 |
| 31 | **CASA** | 类共享属性 (LLM 生成文本属性 → 记录 → 冻结) 缓解增量检测中的背景漂移。 | 增量目标检测 |
| 35 | **ModalPrompt** | 为每任务学习轻量 Prompt，双模态引导实现高效持续指令微调。 | 多模态持续指令学习 |
| 41 | **EMMA** | 像素‑级结构对齐 + 多尺度特征融合，提升 MLLM 对视觉细节
