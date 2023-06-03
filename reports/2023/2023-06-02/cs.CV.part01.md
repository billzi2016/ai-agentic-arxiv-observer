# 2023-06-02 · cs.CV · Part 1/1

> 论文数：54 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑06‑02 cs.CV 每日研究动态报告  

**数据来源**：当天 arXiv cs.CV 共 54 篇论文（标题+摘要）。本报告严格依据摘要内容撰写，所有专有名词、模型/数据集名称均保持原文英文，未进行任何捏造或猜测。  

---

## Ⅰ. 本日热点方向概览  

| 方向 | 关键关键词 | 代表性论文（编号） |
|------|------------|-------------------|
| **极端环境下的视觉感知** | 恶劣天气、低光、宽基线全景、雷达‑LiDAR 融合、外观可调新视角合成 | 1, 9, 10, 18, 25, 40 |
| **少标签 / 半监督学习** | 半监督、Few‑shot、Prompt‑learning、源自由域适应、自监督鲁棒性 | 2, 6, 14, 29, 30, 33 |
| **生成模型的安全与隐私** | 伪造检测、数据中毒、隐私泄露、不可学习扰动 | 5, 12, 48, 45 |
| **3D 与几何重建** | 点云 Transformer、SDF、结构化扩散、房屋平面图 → 3D、两视几何评分 | 3, 15, 21, 31, 28 |
| **文档/古文献自动识别** | 符号定位与分类、压缩域文档分类、跨模态文档理解 | 4, 11, 38 |
| **医学影像与生物信息** | 注释偏置、Transformer‑based 分割、基因表达预测、ECG 合成 | 8, 27, 43, 44 |
| **模型压缩与优化** | 模块化网络、通道剪枝、快速自适应动量、Prompt‑learning OOD | 7, 24, 17, 6 |
| **多模态/跨模态学习** | 视觉‑语言、跨模态注意力、提示学习、统一基础模型 | 23, 32, 41, 34 |
| **数据集/基准建设** | DeepfakeArt、FSC‑147‑D、VitalVideos‑Europe、Tree‑Height Mapping | 5, 42, 54, 52 |
| **方法论/综述** | 局部机制综述、Self‑Supervised 对前景/背景去除的鲁棒性 | 51, 14 |

> **整体趋势**：  
> 1. **“跨域/跨模态鲁棒性”** 成为主流，尤其是对 **恶劣天气、低光、数据分布偏移** 的适应方法频频出现。  
> 2. **Prompt‑learning 与大模型微调** 在少样本 OOD 检测、半监督 FER、CLIP 伪标签等场景展现出显著提升。  
> 3. **生成模型的安全防护**（数据中毒检测、Unlearnable Diffusion）与 **隐私评估**（Score‑Based Fingerprinting）同步兴起，反映业界对生成式 AI 滥用的高度关注。  
> 4. **结构化扩散（Diffusion）** 正向 **几何重建、分割、颜色化、ECG 合成** 等任务渗透，显示该生成范式的通用性。  

---

## Ⅱ. 代表性工作深度解析  

### 1. 极端环境下的视觉感知  

| 编号 | 题目 | 任务/场景 | 方法亮点 | 实验验证 |
|------|------|-----------|----------|----------|
| **1** | *Counting Crowds in Bad Weather* | 人群计数（雾、雨、雪） | **天气查询（weather queries）** 与计数模块同训；不采用先恢复再计数的两阶段，而是让特征学习自行适配天气退化。 | 在多种恶劣天气基准上显著提升计数精度；代码、模型公开。 |
| **9** | *Bilevel Fast Scene Adaptation for Low‑Light Image Enhancement* | 低光图像增强（跨场景） | **双层（bilevel）学习**：上层学习场景间的 encoder 参数对应关系（参数相近），下层为 scene‑specific decoder；采用 Retinex‑induced 架构并加入自监督损失。 | 在多个真实低光数据集上实现“场景不可知”通用性，性能接近或超越 SOTA。 |
| **10** | *Adjustable Visual Appearance for Generalizable Novel View Synthesis* | 新视角合成 + 天气/光照调节 | 基于 **预训练通用 Transformer**，在合成数据上微调实现**外观条件可调**，无需目标场景的参考图。 | 在真实/合成场景实验中实现 3D‑一致渲染并能平滑插值不同外观。 |
| **18** | *Bi‑LRFusion: Bi‑Directional LiDAR‑Radar Fusion for 3D Dynamic Object Detection* | 动态目标检测（LiDAR+Radar） | **双向特征增强**：先用 LiDAR 丰富 Radar 的局部特征，再在 Bird’s‑Eye‑View 中融合；对不同 Radar 格式均有效。 | 在 nuScenes 与 ORR 数据集上取得 SOTA 动态目标检测表现。 |
| **25** | *PanoGRF: Generalizable Spherical Radiance Fields for Wide‑baseline Panoramas* | 宽基线全景新视点合成 | **球面辐射场 + 360° 单目深度先验**；直接在全景投影下聚合几何/外观特征，避免透视转换信息损失。 | 超越 OmniSyn、IBRNet、NeuRay 等在多数据集的全景合成基准。 |
| **40** | *OCBEV: Object‑Centric BEV Transformer for Multi‑View 3D Object Detection* | 多视角 BEV 检测（自动驾驶） | **对象对齐时序融合、局部高度采样、对象感知查询增强**；显著提升动态目标的时空特征捕获。 | 在 nuScenes 上比 BEVFormer 高 1.5 NDS，收敛速度快 2×。 |

**共性**：均通过 **“显式建模环境/传感器差异”**（天气查询、双向特征、球面投影、对象对齐）来实现 **跨场景/跨传感器的通用性**。不同之处在于：① 计数任务侧重 **特征‑查询协同**（1）；② 低光增强侧重 **双层超参数优化**（9）；③ 新视图合成采用 **预训练 Transformer + 合成数据微调**（10）；④ LiDAR‑Radar 融合使用 **双向特征学习**（18），而 **全景合成** 采用 **球面几何先验**（25）；⑤ BEV 检测通过 **对象‑中心化 query** 与 **时空对齐**（40）。

### 2. 少标签/半监督 & Prompt‑Learning  

| 编号 | 题目 | 目标 | 方法 |
|------|------|------|------|
| **2** | *Exploring the Boundaries of Semi‑Supervised Facial Expression Recognition* | FER 少标签学习 | 系统评测 11 种最新 SSL 方法（Pi‑model、FixMatch、ReMixMatch 等），覆盖 **in‑distribution、out‑of‑distribution、unconstrained** 三类未标数据。发现 **FixMatch** 在同分布未标数据上最佳，**ReMixMatch** 在 OOD 与稀缺未标数据上领先。 |
| **6** | *LoCoOp: Few‑Shot Out‑of‑Distribution Detection via Prompt Learning* | Few‑shot OOD 检测 | 在 CLIP 基础上 **局部正则化 Context Optimization**：利用 CLIP 的局部特征作为 OOD 特征进行正则化，去除文本嵌入中的背景噪声。1‑shot 设置已超越零样本与全监督基线。 |
| **14** | *Evaluating The Robustness of Self‑Supervised Representations to Background/Foreground Removal* | SSL 表征对遮挡/分割的鲁棒性 | 使用 **CCA / CKA** 分析 DINOv2、MAE、SwaV 在 **前景/背景遮挡** 与 **中心遮挡** 下的特征变化，指出并非所有 SSL 方法都能分离前景/背景信息。 |
| **29** | *Towards Source‑free Domain Adaptive Semantic Segmentation via Importance‑aware and Prototype‑contrast Learning* | 源‑自由语义分割 | 在没有源数据的前提下，提出 **重要性感知** 与 **原型对比** 两大机制，从已训练好的 source model 中抽取 domain‑invariant 信息并用原型学习 target‑domain 知识。 |
| **30** | *HomE: Homography‑Equivariant Video Representation Learning* | 多视角视频自监督 | 通过 **Homography Equivariance** 强化跨视角对应关系；在 UCF101（动作分类）与 STIP（行人意图预测）上取得显著提升。 |
| **33** | *Towards In‑context Scene Understanding* | 零样本泛化的密集视觉任务 | 采用 **最近邻检索 + Prompt** 方式，利用 **Hummingbird** 预训练的特征进行 **in‑context** 推理，几乎不需要微调即可完成语义分割、深度估计等任务。 |

**共性**：均围绕 **“如何在极少/无标注情况下利用大规模预训练特征”**，通过 **Prompt/Query**、**原型对比** 或 **结构化评估** 达到跨数据域或跨任务的迁移。**LoCoOp** 和 **FixMatch/ReMixMatch** 表明 **文本/视觉提示的正则化** 能显著降低 OOD 误判；**HomE** 与 **Hummingbird** 则强调 **几何约束** 在自监督中的价值。

### 3. 生成模型安全与隐私  

| 编号 | 题目 | 关注点 | 创新点 |
|------|------|--------|--------|
| **5** | *DeepfakeArt Challenge: A Benchmark Dataset for Generative AI Art Forgery and Data Poisoning Detection* | 生成艺术伪造 & 数据投毒 | 公开 **32k** 对图像对（真‑伪），覆盖多种 **生成伪造与对抗污染** 技术，为防御算法提供统一基准。 |
| **12** | *Quantifying Sample Anonymity in Score‑Based Generative Models with Adversarial Fingerprinting* | 隐私泄漏评估 | 设计 **对抗指纹搜索**，在 **Score‑Based Diffusion** 中估计可复现训练样本的概率上限；实验表明若不加防护，模型可泄露医学图像等敏感数据。 |
| **45** | *Revisiting the Role of Language Priors in Vision‑Language Models* | 语言偏见 & 检索 | 引入 **VisualGPTScore**（生成式 VLM 的匹配概率），并通过 **后处理去偏** 提升跨数据集的检索零样本性能。 |
| **48** | *Unlearnable Examples for Diffusion Models* | 防止未授权训练 | 通过 **max‑min** 优化产生 **不可学习的扰动**（EUDP），对 **DDPM**、**Stable Diffusion** 等模型的训练产生显著降质，达到“不可学习”。 |

**趋势**：生成模型安全从 **检测层面**（5）逐步延伸到 **隐私可量化**（12）与 **主动防护**（48），并结合 **语言模型偏见**（45）形成更系统的安全评估框架。

### 4. 3D / 几何重建的结构化扩散与点云学习  

| 编号 | 题目 | 任务 | 方法 |
|------|------|------|------|
| **3** | *Collect‑and‑Distribute Transformer for 3D Point Cloud Analysis* | 点云分类/分割 | **CDFormer**：局部 self‑attention → **proxy reference points**（长程） → cross‑attention 分发。加入 **Context‑aware Position Encoding**。 |
| **15** | *Learning Signed Distance Functions from Noisy 3D Point Clouds via Noise‑to‑Noise Mapping* | SDF 学习（无地面真值） | **噪声‑到‑噪声映射**：多次随机噪声观测间的统计一致性损失，无需法向或干净点云。 |
| **21** | *PolyDiffuse: Polygonal Shape Reconstruction via Guided Set Diffusion Models* | 多边形 / 线段结构化重建 | **Guided Set Diffusion**：在 forward 过程加入 **集合排除歧义** 的引导网络，reverse 过程实现 **条件生成**（平面图、HD‑Map等）。 |
| **31** | *Automatic Reconstruction of Semantic 3D Models from 2
