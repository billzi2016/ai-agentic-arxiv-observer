# 2026-04-22 · cs.CV · Part 1/1

> 论文数：91 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑04‑22   cs.CV（计算机视觉）每日研究动态报告**  

> **声明**：本报告全部基于当日公开的论文标题与摘要撰写，未对实验细节进行推断或捏造。所有模型、数据集、方法名称均保留原英文写法。

---

## Ⅰ. 热点概览

| 主题 | 关键技术/方法 | 代表性工作 |
|------|--------------|------------|
| **3D 场景感知与重建** | 重复对象建模、集合注意力、布局优化、Gaussian Splatting 完成、时空一致的几何校正 | FurnSet、GSCompleter、GeoRect4D、GeoRelight、GeoRect4D |
| **人体姿态、骨骼与动作生成** | 拓扑感知骨架检测、跨模态姿态评价、保持语音的表情操控 | Lighthouse‑Skel、HumanScore、STCCL、Stability‑Driven Motion Generation |
| **多模态推理 & 视觉问答** | 跨模态因果去偏、结构化链式推理、医学/手术 VQA、热感 VQA、眼科跨模态推理 | Dual Causal Inference、SurgCoT、WildFireVQA、X‑PCR、OMIBench |
| **语义分割 & 医学影像** | 基于 CLIP 的开放词汇分割、半监督蒸馏、加权知识蒸馏、轻量化 U‑Net 变体 | Semantic‑Fast‑SAM、Weighted KD、STR‑Net、MambaLiteUNet、GSCompleter 对 3D GS 的补全 |
| **生成模型与 hallucination 控制** | 生成式视觉模型的零样本理解、Diffusion 早期幻觉检测、层次化去幻觉、生成式模型作为“通用视觉学习器” | Vision Banana、HEaD+、MPD、R‑CoV、Project‑Gradient Unlearning |
| **跨模态检索 & 组合查询** | 零样本组合检索、噪声三元组学习、金字塔噪声剔除、快速检索‑精排二阶段框架 | UniCVR、ConeSep、Fast‑then‑Fine、CONE‑Sep、SCAN‑VLA |
| **高效 Transformer 与注意力** | Laplacian kernel 线性注意力、内容自适应稀疏注意、跨尺度特征融合、图像大小无关 ViT 预训练 | LaplacianFormer、DynamicRad、MambaLiteUNet、Self‑supervised image‑size‑agnostic ViT |
| **少样本 / 高效算子** | INT8 量化超分、块缓存加速世界模型、少步 Flow‑Matching、蒸馏‑自由场景补全 | Efficient INT8 SISR、X‑Cache、Semi‑Supervised Flow Matching、GSCompleter |
| **行业/应用导向** | 骨密度筛查、手术视频推理、航空火灾 VQA、外科视线跟踪、航空图像检索、遥感检测 | STR‑Net、SurgCoT、WildFireVQA、Where‑are‑they‑looking‑in‑the‑OR、RefAerial、Remote‑Sensing Retrieval 系列 |

> **总体趋势**：  
> 1. **“几何+生成”融合** 逐渐取代纯几何或纯生成的单一思路；  
> 2. **因果图与结构化推理** 成为多模态 VQA、医学问答的核心手段；  
> 3. **大模型的“通用视觉学习”**（Vision Banana、Image Generators are Generalist Vision Learners）正成为新范式，推动生成模型与判别任务的统一；  
> 4. **低算力、实时化** 仍是驱动研究的主旋律——从 INT8 超分到块缓存再到稀疏注意，均展示了在边缘/嵌入式场景的落地潜力。  

---

## Ⅱ. 详细工作拆解

> 为便于非专业读者理解，以下每个小节先给出技术背景，再逐篇列出核心贡献、方法特点以及实验验证。

### 1. 3D 场景感知与重建  

| # | 论文 | 核心贡献 | 方法要点 | 实验/数据 |
|---|------|----------|----------|-----------|
| 1 | **FurnSet: Exploiting Repeats for 3D Scene Reconstruction** | 首次显式利用“重复实例”提升单视角 3D 场景重建。 | - 为每个对象引入 CLS token； <br> - **Set‑aware Self‑Attention** 将相同实例聚成一组，跨实例共享观测； <br> - 场景‑与对象‑级条件联合，引导几何生成； <br> - 后续使用 3D/2D 投影 loss 对布局进行优化。 | 在 **3D‑Future** 与 **3D‑Front** 两大室内数据集上显著提升重建质量（定量指标与可视化均优）。 |
| 5 | **GSCompleter: A Distillation‑Free Plugin for Metric‑Aware 3D Gaussian Splatting Completion in Seconds** | 解决 3D Gaussian Splatting（3DGS）在稀疏视角下出现的 “几何空洞/漂浮体”。 | - **Generate‑then‑Register**：先合成 2D 参考图，再用 **Stereo‑Anchor View Selection** 把图像提升为 3D 高斯体； <br> - **Ray‑Constrained Registration** 将新体稳定位于全局。无需蒸馏、收敛更快。 | 在三个公开基准（未指明名称）上刷新 SOTA，保持细节并大幅提升速度。 |
| 60 | **GeoRect4D: Geometry‑Compatible Generative Rectification for Dynamic Sparse‑View 3D Reconstruction** | 将生成式 Diffusion 与显式几何约束相结合，解决稀疏视角下动态场景的漂移与漂浮。 | - 采用 **降解感知反馈** 将 3DGS 作为稳固基底； <br> - 单步 Diffusion **Rectifier** 负责高质量细节补全，配合 **结构锁定** 与 **时空协同注意力** 保持几何一致。 | 在多组动态稀疏视角数据上实现了最高的感知质量、时空一致性以及细节保真度。 |
| 56 | **GeoRelight: Learning Joint Geometrical Relighting and Reconstruction with Flexible Multi‑Modal Diffusion Transformers** | 同时学习 **几何恢复** 与 **光照重光**，实现光照变化下的姿态一致性。 | - 引入 **iNOD**（无失真 NDC‑正交深度）以兼容 Diffusion； <br> - **混合数据训练**：合成 + 自动标注真实数据，提升鲁棒性。 | 在光照重建任务上超过所有仅重光或仅几何模型。 |
| 61 | **LLaDA2.0‑Uni: Unifying Multimodal Understanding and Generation with Diffusion Large Language Model** | 将 **离散 Diffusion** 与 **大语言模型** 融合，实现统一的多模态理解 + 生成。 | - **SigLIP‑VQ** 将视觉信号离散化； <br> - MoE dLLM 支持 **文本+图像** 同时进行 **Masked Diffusion**； <br> - 高效前缀感知与少步蒸馏提升推理速度。 | 在多项视觉/生成基准上匹配或超越专用 VLM/生成模型。 |
| 68 | **Linear Image Generation by Synthesizing Exposure Brackets** | 首次针对 **线性（scene‑referred）图像** 进行文本到图像生成。 | - 将线性图像分解为 **曝光括号序列**（每段覆盖不同动态范围）； <br> - 基于 **DiT flow‑matching** 生成每个括号； <br> - 支持 **线性编辑** 与 **结构化控制**（ControlNet 风格）。 | 在 HDR‑level 布局保持上优于传统 Diffusion，对极端亮暗细节恢复显著。 |
| 70 | **Unlocking Multi‑Spectral Data for Multi‑Modal Models with Guided Inputs and Chain‑of‑Thought Reasoning** | 通过 **输入映射 + CoT 指令** 让仅训练于 RGB 的 LLM 直接使用 **多光谱** 数据。 | - 将多光谱波段映射到 RGB 空间的 **视觉前置**； <br> - 在推理时加入 **Chain‑of‑Thought** 提示，引导模型利用光谱信息。 | 在遥感评测上显著提升 Zero‑Shot 性能，展示了跨传感器复用的潜力。 |

> **技术解读（非专业）**  
> - **重复实例的利用**：在现实室内往往出现多把椅子、同一款沙发等。FurnSet 把这些相同物体看成“集合”，共享彼此的视角信息，从而推断出更完整的几何形状。  
> - **Gaussian Splatting**：一种把 3D 场景表示为一堆可微的高斯体（比点云更稠密）。GSCompleter 通过先渲染 2D 图像再映射回 3D，使得缺失的高斯体可以快速“填补”。  
> - **生成式补齐**：GeoRect4D 和 GeoRelight 把 **Diffusion**（一种噪声‑到‑图像的生成过程）与已有几何模型结合，让模型在保持结构完整的前提下“想象”缺失的细节或光照。  

---

### 2. 人体骨骼、姿态与动作生成  

| # | 论文 | 核心贡献 | 方法亮点 |
|---|------|----------|----------|
| 2 | **Topology‑Aware Skeleton Detection via Lighthouse‑Guided Structured Inference** | 将 **结构连续性** 纳入骨架点检测，显著降低断裂。 | - 双分支：点级 **Skeleton Confidence Field** + **Structural Anchors**（端点、交叉点）； <br> - **Lighthouse‑guided** 通过“灯塔”点在低代价路径上补全断裂骨架。 |
| 6 | **HumanScore: Benchmarking Human Motions in Generated Videos** | 第一次提供 **六维度运动质量指标**（运动学可行性、时序稳定性、Biomechanical Consistency 等），用于评估 AI 视频生成的真实感。 | - 通过严格设计的 Prompt 采集多种动作； <br> - 对 13 种最新生成模型进行量化与排名。 |
| 11 | **Learning Spatial‑Temporal Coherent Correlations for Speech‑Preserving Facial Expression Manipulation** | 通过 **空间‑时间相关度** 保证在改变表情的同时不破坏说话时的嘴形。 | - 学习 **Spatial Coherent Correlation** 与 **Temporal Coherent Correlation**； <br> - **Correlation‑aware Adaptive Strategy** 自动聚焦难点区域。 |
| 26 | **Stability‑Driven Motion Generation for Object‑Guided Human‑Human Co‑Manipulation** | 首次用 **Flow‑Matching + 稳定性驱动** 生成两人合作搬运同一对象的动作序列。 | - 依托对象 **affordance** 生成策略； <br> - **Adversarial Interaction Prior** 保证自然姿势； <br> - **Stability‑driven simulation** 通过采样优化消除不稳态。 |
| 57 | **Render‑in‑the‑Loop: Vector Graphics Generation via Visual Self‑Feedback** | 将 **SVG 生成** 设为 **闭环**：每一步渲染后再供模型感知，以纠正路径冲突与遮挡错误。 | - **Fine‑grained Path Decomposition** + **Visual Self‑Feedback** 训练； <br> - **Render‑and‑Verify** 推理过滤冗余/错误路径。 |
| 59 | **Exploring High‑Order Self‑Similarity for Video Understanding** | 引入 **多阶时空自相似 (MOSS)**，捕获跨帧更高层次的运动对应关系。 | - 轻量化模块，可直接插入任意视频网络； <br> - 在动作识别、视频 VQA、机器人任务上均提升显著。 |

> **技术解读**  
> - **Lighthouse‑guided** 形象比喻：把骨架中断点看作 “黑暗中的灯塔”，模型在这些灯塔之间寻找“最短安全路径”，从而把散落的骨骼点连成完整的骨架。  
> - **HumanScore** 为业界提供了 **可比的、物理上有意义的** 评价维度，让模型研发者不再只看“画面是否真实”。  
> - **STCCL** 的核心是把“同一句话、不同情绪”视为 **局部空间‑时间相关**，利用这种自然出现的关联来约束表情迁移网络，从而实现“说的是同一句话，但表情可以变”。  

---

### 3. 多模态融合、超分辨率与低算力视觉  

| # | 论文 | 主要创新 | 关键技术 |
|---|------|----------|----------|
| 3 | **Semi‑Supervised Flow Matching for Mosaiced and Panchromatic Fusion Imaging** | 第一次把 **无监督先验** 与 **Flow Matching** 结合，用于 **低分辨率马赛克 HSI + 高分辨率 PAN** 融合。 | - 两阶段训练：先无监督生成 HR‑HSI 初始图；再 **Conditional Flow Matching** 进行细化； <br> - **随机投票** 与 **冲突‑自由梯度引导** 保证光谱‑空间一致。 |
| 18 | **Efficient INT8 Single‑Image Super‑Resolution via Deployment‑Aware Quantization and Teacher‑Guided Training** | 端到端 **INT8** 超分辨率，兼顾 **质量** 与 **移动端部署**。 | - **Extract‑Refine‑Upsample** 结构：低分辨率空间完成大部分计算； <br> - 三阶段：基本恢复 → Charbonnier + DCT 超分 → 量化感知微调； <br> - **Mamba‑teacher** 引导提升量化后 PSNR。 |
| 39 | **DynamicRad: Content‑Adaptive Sparse Attention for Long Video Diffusion** | 对 **长视频 Diffusion** 引入 **自适应径向稀疏注意**，在保证关键信息的同时显著提速。 | - **双模式**（静态比例 / 动态阈值）结合 **离线 Bayesian Optimization** 选取稀疏率； <br> - **语义运动路由** 将 Prompt 映射至合适稀疏策略。 |
|
