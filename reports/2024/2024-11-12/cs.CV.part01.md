# 2024-11-12 · cs.CV · Part 1/1

> 论文数：69 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑11‑12 cs.CV 日度研究动态报告  

> **编写原则**  
> - 全部基于摘要信息，未出现的内容不作推断。  
> - 专有名词、模型、数据集等均保留原英文。  
> - 兼顾科研深度与科普可读性，力求让非专业读者也能抓住核心技术点。  
> - 按研究主题聚合，先概述共性，再逐篇说明贡献、技术亮点、实验对象或应用场景。  

---

## Ⅰ. 生成式模型与扩散模型的前沿进展  

| 方向 | 代表性论文 | 核心贡献 | 关键技术/方法 | 实验/数据集 |
|------|------------|----------|----------------|-------------|
| **全场景天气退化图像恢复** | 1. *All‑in‑one Weather‑degraded Image Restoration via Adaptive Degradation‑aware Self‑prompting Model* | 首次在单一模型中兼顾多种天气（雨、雾、雪等）退化的恢复，解决了以往缺乏退化感知的低效问题。 | - 使用 **CLIP** 训练 **Latent Prompt Generators (LPGs)**，产生“退化类型”“退化属性”“图像描述”三类潜在提示。<br>- 将退化提示注入扩散模型的 **time embedding**，提升对不同天气的感知能力。<br>- **Latent caption prompt** 通过跨注意力（cross‑attention）引导逆采样过程，实现更精准的重构。<br>- 为加速逆采样并改善频域感知，引入 **Wavelet‑oriented Noise Estimating Network (WNE‑Net)**。 | 在 8 个公开天气退化数据集上验证，既适用于单一天气任务，也在 all‑in‑one 设置上取得显著提升。 |
| **扩散模型可解释性与来源追溯** | 2. *Tracing the Roots: Leveraging Temporal Dynamics in Diffusion Trajectories for Origin Attribution* | 提出系统化的 “数据来源追溯” 框架，利用完整的 diffusion 轨迹动态判别图像是训练集成员、模型生成或外部数据。 | - 证明 **全轨迹（full‑trajectory）** 的时间动态比传统 “Goldilocks zone” 更鲁棒。<br>- 揭示现有 membership inference 在分布漂移或模型生成数据情况下失效的根本缺陷。<br>- 第一次给出 **白盒（white‑box）model attribution** 方法，直接在 diffusion 模型内部进行。 | 在多种 diffusion 生成模型上实验，展示了对抗分布漂移和混入模型生成数据时的可靠性。 |
| **规模化视觉‑语言密集描述数据** | 3. *BLIP3‑KALE: Knowledge Augmented Large‑Scale Dense Captions* | 构建 **218 M** 对图文对的 **KALE** 数据集，融合合成密集描述与网页 alt‑text，得到更具事实依据的 caption。 | - 两阶段流水线：① 用大规模 VLM（如 BLIP）和语言模型生成 **knowledge‑augmented captions**；② 以此训练专用 VLM，实现 **规模化**。 | 在多项视觉‑语言下游任务（VQA、检索等）上实验，显示使用 KALE 训练的模型在准确性和常识性上均有提升。 |
| **训练‑自由的条件生成** | 23. *Flow Matching Posterior Sampling* <br>24. *Leveraging Previous Steps: A Training‑free Fast Solver for Flow Diffusion* | 两篇分别从 **后验采样** 与 **ODE 求解加速** 两个角度突破了 **training‑free conditional generation** 的瓶颈。 | - FMPS 在 **Flow Matching** 上引入 **校正项（correction term）**，等价于对未显式给出的 score function 进行近似，实现更广泛的条件生成（非线性逆问题）。<br>- 通过 **Taylor 展开 + 多步缓存**，显著降低 Flow Diffusion 的 **NFE（函数评估次数）**，在 CIFAR‑10、LSUN‑Church 等数据上把 **FID‑30K** 从 13.79 降至 6.75（NFE=10）。 | 兼容已有的 Flow Matching 与 Flow Diffusion 预训练模型，提升了生成质量且显著加速。 |
| **跨模态/多任务的生成与解释** | 40. *Novel View Synthesis with Pixel‑Space Diffusion Models* <br>51. *JanusFlow: Harmonizing Autoregression and Rectified Flow for Unified Multimodal Understanding and Generation* <br>62. *Latent Space Disentanglement in Diffusion Transformers Enables Precise Zero‑shot Semantic Editing* | - NVS 采用 **像素空间 diffusion**，直接端到端生成新视角，证明了更强 generative backbone 对 NVS 的提升大于几何信息的微调。<br>- JanusFlow 将 **自回归语言模型** 与 **Rectified Flow** 融合，实现同一模型的理解（classification、检索）与生成（图像、文本）功能，只需 **解耦编码器** 并在统一训练中对齐表示。<br>- 探索 **Diffusion Transformers (DiT)** 的潜在空间，揭示其 **语义可解耦（semantic disentanglement）** 特性，提出 **Encode‑Identify‑Manipulate (EIM)** 零样本编辑框架，使用 **Hessian Score Distillation Sampling (HSDS)** 自动发现编辑方向。 | - 在单视角数据集上实现跨视角合成，显著提升泛化到未见场景的能力。<br>- JanusFlow 在多模态基准（如 COCO‑Captions、VQA）上匹配或超越专门模型。<br>- EIM 在自建的细粒度编辑基准上表现出比传统指令微调更精细的控制。 |

### 研究热点与趋势
1. **全轨迹分析与模型溯源**——从 2 篇工作看，社区正关注生成模型的责任归属与数据产权，提出 **trajectory‑level** 判别与白盒 attribution。  
2. **Prompt‑driven 扩散模型**——ADSM 通过 **latent prompt** 把退化感知、文本描述直接注入 diffusion，显示未来扩散模型将更依赖 “语言‑视觉” 双向提示。  
3. **训练‑free 条件生成**——FMPS 与 Flow Solver 的出现表明，利用已有的 **unconditional** 大模型进行 **Zero‑shot** 条件生成已经可行，降低了大规模微调成本。  
4. **跨模态统一模型**——JanusFlow 的统一框架、DiT 零样本编辑展示出 **多模态、生成与理解同体化** 的趋势。  

---

## Ⅱ. 多模态视觉‑语言、数据集与评测  

| 论文 | 目标任务 | 关键创新 | 数据集/资源 |
|------|----------|----------|--------------|
| 3. *BLIP3‑KALE* | 大规模视觉‑语言预训练 | 两阶段生成密集 caption + 事实 alt‑text，构建 218 M **KALE** | KALE 将公开于 HuggingFace |
| 8. *SparrowVQE* | VQA → **视觉问题解释（VQE）** | 三阶段训练（多模态预训练 → 指令调优 → 领域微调），采用 **SigLIP** + **Phi‑2** + MLP adapter | 14‑周机器学习课程的 **MLVQE** 数据集（885 张幻灯片 + 110 k 文字稿 + 9.4 k QA） |
| 19. *Grounded Video Caption Generation* | 视频字幕生成 + 对象 grounding | 首创 **GROC** 任务与标注集，使用 LLM 进行帧级 caption 聚合与对象追踪，提出 **VideoGround** 模型 | 自动标注的 **HowToGround**（HowTo100M 生成） |
| 20. *Quantum Information‑Empowered GNN for Hyperspectral Change Detection* | 高光谱变化检测 | 引入 **QUEEN**（量子深度网络）实现 **unitary‑computing** 特征；层次化 **graph‑level** 与 **pixel‑level** 特征学习 | 多个真实高光谱数据集 |
| 45. *RadioActive* | 交互式 3D 放射科分割基准 | 提供 **交互式** 3D 医学分割评估框架，系统化比较 **2D/3D SAM**、自研模型；首次在少交互下 **SAM2** 超越专用模型 | 多种放射科 3D 数据、2D/3D 交互协议 |
| 46. *Joint multi‑dimensional dynamic attention and transformer for general image restoration* | 多任务图像恢复（除雨、雾、噪声、模糊、增强） | **U‑Net** 编码‑解码中 **CNN** 搭配 **Transformer**，在**latent layer** 使用 **多维动态注意力** 与 **transpose‑self‑attention**；兼顾全局‑局部特征 | 五大恢复任务基准，兼容高层视觉任务 |
| 55. *Scaling Properties of Diffusion Models for Perceptual Tasks* | 将 diffusion 用于感知任务（深度、光流、无遮挡分割） | 系统分析 **训练/推理 compute scaling** 对感知任务的影响，提出 **compute‑optimal** 配方 | 多任务 benchmark（NYU Depth、FlyingThings、Amodal Seg） |
| 57. *TIPO* | 文本‑图像生成 Prompt 优化 | 轻量 **预训练模型** 进行 **文本预采样**，在保持原意的前提下生成更丰富的 Prompt，避免大模型 RL/LLM 的高算力 | 多领域 T2I 基准，提升文本对齐与视觉质量 |
| 65. *Aligning Visual Contrastive learning models via Preference Optimization* | 对比学习模型对齐 & 鲁棒性 | 将 **Preference Optimization (PO)**（如 RLHF、DPO）用于 CLIP 类对比模型，提升对 **typographic attacks** 与 **性别偏见** 的抵御能力 | 对比模型 fine‑tune 实验，评估攻击与公平性指标 |
| 66. *Retrieval of sun‑induced plant fluorescence …* | 高分辨率（30 m）空间植物荧光检索 | 使用 **DESIS** 高光谱数据，结合 **self‑supervised simulation + perturbation regularizer**，实现对 **O₂‑A** 吸收带的 SIF 检索 | 与 **HyPlant** 航空基准对齐，MAE=0.78 mW nm⁻¹ sr⁻¹ m⁻² |

### 共同点与发展趋势
- **数据规模化**：BLIP3‑KALE（218 M）与 HowToGround（LLM‑生成）展示了 **大规模自动标注** 的可行性，推动“弱标签”训练潮流。  
- **语言提示的深度融合**：ADSM、SparrowVQE、TIPO 等工作通过 **text prompt / latent prompt** 直接调控视觉模型行为，说明 **语言-视觉对话** 正从检索转向生成与控制。  
- **跨模态一致性校准**：Preference Optimization 与 Quantum‑GNN 通过 **多模态/量子特征** 强化一致性，预示未来模型会更关注 **跨域/跨模态偏差校正**。  
- **评测基准不断细化**：从 VideoGround、RadioActive、PHAD 到 SIF 检索，出现 **任务‑特化的多模态基准**，为模型竞争提供更细粒度的衡量标准。

---

## Ⅲ. 3D 重建、渲染与点云感知的高效方法  

| 方向 | 论文 | 关键技术 | 数据/实验 |
|------|------|----------|-----------|
| **3D Gaussian Splatting（3DGS）改进** | 7. *GUS‑IR* <br>9. *HiCoM* <br>12. *GaussianCut* <br>17. *Projecting Gaussian Ellipsoids While Avoiding Affine Projection Approximation* | - **GUS‑IR**：统一前向/延迟 shading，使用 **shortest‑axis normals** 与 **depth‑related regularization**，提升粗糙/光泽表面逆渲染。<br>- **HiCoM**：**层次一致运动 (Hierarchical Coherent Motion)** 与 **perturbation smoothing** 构建紧凑初始 3DGS；动态合并/裁剪 Gaussians，训练时间 <2 s/帧，存储节约 85%。<br>- **GaussianCut**：把 3DGS 看作图结构，使用 **图割 (graph‑cut)** 结合用户点/笔划/文本交互，实现 **交互式分割**，无需额外分割网络训练。<br>- **Ellipsoid‑based projection**：针对 **affine 投影误差** 提出 **高斯椭圆投影**，并配合 **预过滤** 处理相机原点在椭圆内部等异常情况。 | 多个公开 3DGS 数据集（MureCOM、Tanks‑and‑Temples、其他基准）。 |
| **点云质量评估 & 语义理解** | 35. *No‑Reference Point Cloud Quality Assessment via Graph Convolutional Network* <br>49. *Learning Disentangled Representations for Perceptual Point Cloud Quality Assessment* <br>55. *Scaling Properties of Diffusion Models for Perceptual Tasks* (涉及点云感知) | - **GC‑PCQA**：多视图投影 → **感知一致图** → **GCN** 对投影视图之间的相互依赖建模，实现 **无参考 PCQA**。<br>- **DisPA**：双支路网络，用 **互信息最小化 (MI)** 将 **内容特征**（掩码自编码）与 **失真特征**（小块局部）强行解耦，提高对感知质量的判别能力。 | 在 **PCQA** 基准（SJTU‑PCQA、MPEG‑PCQA）以及 **PCQA** 公开数据集上显著超越 SOTA。 |
| **点云注册与稀疏感知** | 36. *3D Focusing‑and‑Matching Network* <br>37. *Efficient 3D Perception on Multi‑Sweep Point Cloud with Gumbel Spatial Pruning* <br>38. *Constraint‑Aware Feature Learning for Parametric Point Cloud* | - **3DFMNet**：**3D multi‑object focusing** 产生对象中心 proposals；**self‑/cross‑attention** 实现模型‑点云对齐；**dual‑masking** 细化配准。<br>- **GSP (Gumbel Spatial Pruning)**：学习 **动态点稀疏**，可在累计 10→40 sweep 的情况下保持计算预算，显著提升 nuScenes、Waymo 等远程/遮挡目标检测。<br>- **CstNet**：为 **CAD‑derived 参数化点云** 设计 **约束‑感知特征**（面、轴、尺寸），在 **Param20K** 数据集上提升分类/旋转鲁棒性。 | 在 **Scan2CAD、ROBI、nuScenes、Param20K** 上取得新纪录。 |
| **点云交互式生成** | 54. *GaussianAnything* | 采用 **VAE + 多视图 RGB‑D‑N 渲染** 生成 **点云结构潜在空间**，并用 **层级流 (latent flow) 模型** 实现 **形状‑纹理解耦**，支持 **点云 / 文本 / 单图** 条件生成。 | 在 **ShapeNet、ModelNet** 等 3D 数据集上优于现有原生 3D 生成方法。 |
| **高分辨率遥感与大模型** | 32. *ImageRAG* | 将 **UHR (≥100k×100k) 遥感图
