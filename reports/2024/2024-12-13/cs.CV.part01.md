# 2024-12-13 · cs.CV · Part 1/1

> 论文数：108 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑12‑13 cs.CV 每日研究动态报告  

## Ⅰ. 报告结构概览  

| 章节 | 内容要点 | 关键趋势 |
|------|----------|----------|
| **热点方向** | 汇总本日出现频次最高的研究主题 | **① 多模态大模型（LVLM / VLLM）** ② **Diffusion‑Video 生成与高效推理** ③ **物理可微建模（波光学、极化光场）** ④ **数据效率（蒸馏、剪枝、主动选择）** ⑤ **安全与隐私（对抗、伪造防护）** |
| **代表性工作** | 对每一大方向挑选 1‑2 篇最具创新性的论文 | 详述技术亮点、实验设置、公开资源 |
| **新颖方法** | 列举所有出现的新模型、算法、数据集等 | 说明与前沿工作对比的改进点 |
| **值得关注的趋势** | 综合 108 篇摘要提炼的长线发展趋势 | 包括 **可微渲染 → 端到端系统**、**Prompt‑驱动的通用检测/编辑**、**线性‑复杂度视频生成**、**跨模态解释/鲁棒性** 等 |

> 本报告**严格依据摘要内容**，未对未出现的信息进行任何推测。所有专有名词、模型名称、数据集名称均保留英文原文。

---

## Ⅱ. 热点方向深度总结  

### 1️⃣ 多模态大模型（LVLM / VLLM）  
涉及 **语言‑视觉/视频** 融合、**Prompt** 引导、**高效微调** 与 **解释性** 等子议题。  

| 序号 | 论文 | 关键贡献 & 方法 | 任务/场景 | 实验/数据资源 |
|------|------|----------------|-----------|----------------|
| **3** | **CP‑DETR** | - 首创 **Prompt Visual‑Hybrid Encoder**，实现尺度‑级别与多尺度信息的交叉融合 <br>- 两种概念 Prompt 生成方式（**视觉 Prompt** 与 **Optimized Prompt**）降低下游对齐偏差 <br>- 引入 **Prompt Multi‑label Loss** 与 **Auxiliary Detection Head** 完全利用 Prompt 信息 | 通用目标检测（zero‑shot / few‑shot） | Swin‑T 骨干 47.6 AP (LVIS)；Swin‑L 32.2 AP (ODinW35)；交互式检测 68.4‑73.1 AP |
| **4** | **Simignore** | - 通过 **Image‑Text 相似度** 过滤无关图像 Token，降低噪声对 **Chain‑of‑Thought** 推理的干扰 <br>- 只保留与文本语义高度相关的图像 token，提升 LVLM 在复杂推理任务上的表现 | LVLM 复杂推理（CoT） | 在 LLaVA‑1.5 上显著提升复杂推理基准；开源代码 |
| **13** | **Selective State Space Memory (SSMI)** | - 在大型 LVLM 中插入 **轻量 Mamba‑style State‑Space 模块**，仅微调少量参数实现长程依赖捕获 <br>- 兼顾 **视觉‑序列** 与 **语言** 特征的注入，显著提升特定任务的适配效率 | LVLM 领域微调（COCO Caption、VQA、Flickr30k） | 仅更新少量参数即达到 SOTA；提供细粒度的效率/鲁棒性分析 |
| **22** | **B‑VLLM** | - **Text‑conditioned Adaptive Frame Selection** + **Temporal Token Merging**，在保证 VLLM 上下文窗口不被超限的同时保留关键时空信息 <br>- **Spatial Token Sampling / Merging** 控制每帧视觉 token 数量 | 视频理解（长视频问答） | 在多项视频基准上取得显著提升；代码公开 |
| **17** | **STDD**（Spatiotemporal Dynamic Duo） | - 设计 **Space‑time Cross Attention**：在不增加参数的前提下，在每帧空间注意后插入时序交叉注意，实现时空特征的协同 <br>- 通过 **Action Semantic Knowledge Graph (ASKG)** 生成细化文本 Prompt，提升 ZSAR（Zero‑Shot Action Recognition） | 零样本动作识别 | 在 Kinetics‑600、UCF101、HMDB51 上显著超越 SOTA |
| **31** | **END²** | - 提出 **双解码器结构**，Teacher Decoder 负责纯净 watermark，Student Decoder 负责受扰后图像，梯度仅回传给 Teacher，规避非可微失真 <br>- 通过 **余弦相似度对齐** 两解码器特征，实现对任意非可微失真鲁棒 | 可逆水印（Robust Watermarking） | 在多种非可微失真下领先现有方法；兼容所有 END 框架 |
| **37** | **CA³D** | - 首个 **全端到端可训练** 的音频描述系统，仅依赖视觉信息 <br>- 包含 **Temporal Feature Enhancement**, **Anchor‑based AD Event Detector**, **Self‑Refinement** 三大模块，实现自动定位与脚本生成 | 长片音频描述（AD） | 在公开 AD 评测上取得新 SOTA，显著提升检测与生成指标 |
| **40** | **NAS (Negative Augmented Samples)** | - 引入 **Visual Dictionary (VD)** 作为视觉‑语言桥梁 <br>- 基于 VD 生成 **负样本**（仅在 token 级别不同），迫使模型在细粒度层面区分正负 | 细粒度视觉语言预训练 | 在多个细粒任务（如 RefCOCO）显著提升精度；无公开代码声明 |
| **74** | **DeepSeek‑VL2** | - **Mixture‑of‑Experts** 大模型，使用 **Dynamic Tiling Vision Encoder** 处理高分辨率、不同长宽比 <br>- 语言侧采用 **DeepSeekMoE + Multi‑head Latent Attention**，实现高效 KV‑缓存压缩 <br>- 经过大规模视觉‑语言数据微调 | 通用视觉语言理解（VQA、OCR、文档理解等） | Tiny / Small / Full 三档模型均在公开基准上与或超越同规模 SOTA；模型、代码开源 |
| **85** | **UniMed‑CLIP** | - 构建 **UniMed**（5.3 M 图文对，覆盖 X‑ray、CT、MRI、Ultrasound、Pathology、Fundus） | 医学图文检索/零样本 | 在 21 项医学数据集上比 BiomedCLIP 提升 12.61%；全部开源 |
| **83** | **Apollo** | - 全面剖析 **视频‑LLM** 计算瓶颈，提出 **Scaling Consistency** 原则，验证在小模型/小数据上得到的设计可直接迁移至大模型 <br>- 通过实验找出 **fps 采样 > uniform**, **最佳视觉编码器** 等关键经验 | 视频 LMM 研究与模型构建 | **Apollo‑3B** 超越多数 7B 规模模型（55.1 LongVideoBench），**Apollo‑7B** 在 MLVU、Video‑MME 均创 SOTA |
| **84** | **GaussianAD** | - 端到端 **Gaussian‑centric** 自动驾驶框架，使用 **3D 语义 Gaussian** 表示稀疏场景，随后通过稀疏卷积实现感知、流场预测与轨迹规划 | 自动驾驶感知与决策 | 在 nuScenes 上全面提升运动规划、4D 占用预测指标；代码公开 |
| **94** | **DEFAME** | - **动态证据检索 + 多模态专家** 组合的事实核查系统，能够在 **文本‑图像** 复合 Claim 上进行零-shot 检验 <br>- 引入 **六阶段** 流程，根据证据质量动态决定搜索深度 | 多模态事实核查 | 在 VERITE、AVerITeC、MOCHEG 上刷新 SOTA；新增 ClaimReview2024+ 基准，显著超越 GPT‑4o |

**趋势解读**  
- **Prompt‑驱动** 已从文本→视觉的单向引导，进化为 **多模态 Prompt（视觉、概念、优化）**，在通用检测、动作识别、视频理解等任务中显著提升对齐性。  
- **轻量状态空间 / Mamba 模块** 成为 **大模型微调** 的首选，能够在 **参数更新量极低** 的情况下捕获长程依赖。  
- **安全/对齐** 方向不再局限于“检测”，出现了 **主动防御（RID、FaceShield）** 与 **安全对齐（AlignGuard、DEFAME）** 的全流程方法。  

---

### 2️⃣ 3D 重建、NeRF 与几何学习  

| 序号 | 论文 | 创新点 | 目标 & 数据 |
|------|------|--------|--------------|
| **1** | **Polarized Reflectance Fields** | - 使用 **偏振反射场** 结合 **全局统计分析** 获得 **0.1 mm/px** 级别的 **法线** 与 **空间变异反射率**（albedo、specular、roughness、anisotropy） <br>- 两阶段优化（初始 + 整体图像集合）显著提升像素级精度 <br>- 公开 **极化反射场数据集** | 真实物体几何+BRDF 测量，适用于逆渲染、渲染训练数据 |
| **14** | **Spiking‑Neuron Aided Fast Geometry Learning** | - 引入 **脉冲神经元** 动态阈值，自动调节 NeRF 阈值，去除手工阈值调参 <br>- **Round‑Robin** 稳定训练，避免模型坍塌与噪声输出 | NeRF 几何提取（Marching Cubes） | 在合成/真实数据集上实现更锐利的密度场 |
| **38** | **NeRF‑Texture** | - 将 **纹理** 与 **基座几何** 分离，用 **latent features** 表示 3D 纹理 <br>- 通过 **聚类约束** 正则化 latent 分布，提升 **patch‑matching** 稳定性 <br>- 支持 **平面** 与 **曲面** 纹理合成 | 多视角纹理合成 | 在合成与真实纹理实验中优于传统 2D 纹理方法 |
| **45** | **TSGaussian** | - 引入 **语义+深度 引导** 的 **目标特定 Gaussian Splatting** <br>- 使用 **YOLOv9+SAM** 生成 2D 目标 mask，再通过 **身份编码 + 空间一致正则** 聚类 3D Gaussian <br>- **Pruning** 机制削减冗余 Gaussian | 稀疏视角下的目标重建 | 在三大基准 + 自建挑战集上显著提升新视角合成质量 |
| **34** | **SplineGS** | - **Motion‑Adaptive Spline (MAS)**：用 **三次 Hermite 样条** + **控制点剪枝** 表示动态 Gaussian 轨迹 <br>- **无需 COLMAP**，联合优化相机与 Gaussian 属性，具备 **光度+几何一致性** | 单目视频动态场景重建 | 对比 SOTA 动态 3DGS，渲染速度提升数千倍，质量更佳 |
| **48** | **ProbeSDF** | - 两个 **体素网格**（角度 & 空间）分别存储 **仅 4 参数/体素** 的 **最小辐射参数化** <br>- 只需 **一次 MLP 调用** 即完成渲染，训练速率与推理均实现 **实时** | 多视角 3D 重建（物体 / 人体） | 在两大公开数据集上实现显著 PSNR / 速度提升 |
| **70** | **unPIC** | - 通过 **Camera‑Relative Object Coordinates (CROCS)** 作为几何中间表示，既易预测又能为 **appearance decoder** 提供 360° 条件 <br>- 完全 **Feed‑forward**，不需后处理重建步骤 | 图像到 3D（点云）pipeline | 在 Google Scanned Objects 与 Digital Twin Catalog 上全方位超越 InstantMesh、CAT3D 等基准 |
| **73** | **Coherent 3D Scene Diffusion** | - 基于 **3D 场景 Diffusion** 同时去噪 **姿态 + 几何**，并通过 **跨对象关系学习** 保持场景一致性 <br>- 引入 **Surface Alignment Loss**，在缺少完整标注时仍能有效训练 | 单张 RGB 生成完整 3D 场景 | 在 SUN RGB‑D、Pix3D 上分别提升 AP3D 12.04% 与 F‑Score 13.43% |

**趋势解读**  
- **极化/光学可微** 正在从传统摄影测量向 **端到端可学习** 迁移，凸显 **光学物理** 与 **机器学习** 的深度融合。  
- **Gaussian Splatting** 系列方法（TSGaussian、SplineGS、Toy‑GS、SuperGSeg）逐渐从 **渲染** 扩展到 **语义/目标特化** 与 **大规模自由相机轨迹**，并通过 **稀疏场景表示** 实现 **实时渲染**。  
- **新几何中间表示**（CROCS、ProbeSDF）正在对 **点云 / SDF / NeRF** 的多模态管线进行抽象，提升 **预测效率** 与 **下游一致性**。  

---

### 3️⃣ Diffusion‑Based 视频生成与高效推理  

| 序号 | 论文 | 主要技术 | 目标/优势 |
|------|------|----------|-----------|
| **2** | **Differentiable Wave Optics** | - **可微波光学模拟器** 同时建模 **衍射 + 像差** <br>- 端到端联合 **光学 + 算法** 优化 | 计算成像系统（scene reconstruction / classification）更鲁棒 |
| **5** | **Dynamic Try‑On** | - 使用 **
