# 2025-03-09 · cs.CV · Part 1/1

> 论文数：91 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑03‑09 cs.CV 研究动态报告**  
（共 91 篇论文，全文基于摘要原文撰写，无任何臆测或补充）

---

## Ⅰ. 本日热点方向概览

| 序号 | 方向名称 | 涉及论文（编号） | 关键技术趋势 |
|------|----------|------------------|--------------|
| 1 | **大模型×多模态对齐** | 1、5、42、59、66、71 | Matryoshka‑式多模态 LLM、能量‑基对齐、跨模态推理、视觉‑语言模型的 hallucination 抑制、Zero‑shot 多模态生成 |
| 2 | **扩散模型的高效生成与控制** | 2、35、41、43、45、64、69、78、79、80 | ODE‑flow 生成、单步/少步扩散蒸馏、层次缓存+自适应量化、时间‑旋转量化、跨模态控制（文本 + 视觉/结构）、颜色对齐、光照一致化 |
| 3 | **Transformer / State‑Space 结构的高效感知** | 3、4、24、58、68、70 | ViT 在纹理识别中的 Orderless 编码、旋转不变 SSM（Spectral VMamba）、冗余层注意剔除、卷积模拟 Self‑Attention、层级注意量化、Delta‑DCT 参数压缩 |
| 4 | **3‑D 重建与 Gaussian Splatting 系列** | 19、49、71、78、79 | 动态 Gaussian Splatting（StructGS、CoDa‑4DGS）、无偏深度约束、几何‑运动约束、Diffusion‑驱动光照校正、上下文‑感知 4D 语义 |
| 5 | **压缩‑蒸馏‑量化的实用化** | 7、22、30、44、45、70 | 特征+熵蒸馏（FEDS）、在线稠密点跟踪（SPOT）、对抗鲁棒蒸馏（MMARD）、时间‑旋转量化（TR‑DQ）、数据‑自由 Delta‑DCT |
| 6 | **多模态感知任务的跨域与稀疏标注** | 10、15、20、46、63、65、71 | Open‑Vocabulary 3D 检测、动态 Curriculum、Sparse‑Supervised 3D 检测（SP3D）、未来‑感知交互网络（Future‑Aware Interaction），个人化/零样本姿态/服装分类 |
| 7 | **数据集、评估与可解释性** | 8、11、12、14、25、31、38、39、40、57、67、88 | Turning‑Disorder 指标、脑‑图像语义评估 SEED、Optimal‑Transport OOD 检测、属性表达度分析、个性化驾驶数据集 PDB、动作检索‑生成（ExGes）、链式推理分割（Seg‑Zero）、3D 骨骼活动基准（SGA‑INTERACT）、统一时间戳定位（TimeLoc）、AI‑生成视频检测基准（Chameleon）、PixelSHAP 可解释性框架、VLM 加速后的实例级答案漂移 |
| 8 | **细分领域的创新应用** | 13、16、17、23、26、27、32、33、34、36、37、41、48、51、52、53、54、60、62、72、73、74、75、76、77、84、85、86、87、90、91 | CLIP‑驱动遥感融合（M³‑amba）、几何‑引导联邦学习（GGEUR）、Wi‑Fi 深度成像（Wi‑Depth）、中文书法多模态（CalliReader）、病理 VQ 蒸馏（Path‑VQ）、事件流手语（VECSL）等众多细分任务 |

> **科普提示**：本报告所列的“方向”是对当天论文的高层归类，实际每篇工作往往跨多个方向。为了帮助非专家读者，我们在每篇小结后都给出“通俗解释”，说明该技术可以解决什么实际问题或带来哪些潜在价值。

---

## Ⅱ. 代表性工作细分与核心贡献

### 1️⃣ 大模型 × 多模态对齐

| 编号 | 题目 | 核心贡献 | 通俗解释 |
|------|------|----------|----------|
| **1** | *Adaptive Audio‑Visual Speech Recognition via Matryoshka‑Based Multimodal LLMs* | - 首个 Matryoshka 结构的多模态 LLM（Llama‑MTSK）<br>- 动态分配音视频 token 以适配不同算力<br>- 采用三种 LoRA‑based 微调方式（全局+尺度‑专用）<br>- 在主流 AVSR 数据集上实现与固定压缩水平相当甚至更好 | 让语音识别系统在嘈杂环境下既能听懂说话内容，又能省算力；就像把“大尺寸”的模型装进“小盒子”，按需取出所需信息。 |
| **5** | *TI‑JEPA: An Innovative Energy‑based Joint Embedding Strategy for Text‑Image Multimodal Systems* | - 基于 Energy‑Based Model（EBM）的跨模态对齐框架<br>- 通过自监督的预测任务捕获文本‑图像关系<br>- 在多模态情感分析、VQA 等基准上取得 SOTA | 用能量函数把文字和图片的“相似度”量化，让机器更懂“这句话配这张图”。 |
| **42** | *ARMOR: Empowering Multimodal Understanding Model with Interleaved Multimodal Generation Capability* | - 纯自回归、轻量的架构，加入前向切换机制实现 **文字‑图像交错生成**<br>- 精心收集的 Interleaved 数据集 + “what or how to generate” 三阶段训练 | 让已经很会理解图文的模型还能顺畅生成图文交错的内容，如“先给我照片，再写说明”。 |
| **59** | *DiffCLIP: Differential Attention Meets CLIP* | - 将 **Differential Attention**（强化有用上下文、抑制噪声）嵌入 CLIP 双编码器<br>- 参数增量极小，提升零样本分类、检索、鲁棒性 | 像在听力受损时使用降噪耳机，帮助 CLIP 把注意力放在真正重要的视觉/文字线索上。 |
| **66** | *AA‑CLIP: Enhancing Zero‑shot Anomaly Detection via Anomaly‑Aware CLIP* | - 两阶段：构造 **异常‑感知文本锚** + **Patch‑level 对齐**<br>- 通过残差 Adapter 渐进式适配，保持 CLIP 的类别知识 | 在工业或医学检测中，帮助 CLIP 更敏锐地分辨“正常”与“异常”，即使只看一次图像。 |
| **71** | *REArtGS: Reconstructing and Generating Articulated Objects via 3D Gaussian Splatting with Geometric and Motion Constraints* | - 引入 **无偏 SDF** 引导 3DGS 中的透明度约束<br>- 通过 **运动‑约束的可变形场** 实现未见姿态的自动生成 | 把“可动的机器人手臂”或“开合的门”用极少的照片就能重建并生成新姿态，适合动画、VR。 |

---

### 2️⃣ 扩散模型的高效生成与控制

| 编号 | 题目 | 核心贡献 | 通俗解释 |
|------|------|----------|----------|
| **2** | *Generative Video Bi‑flow* | - 将 ODE‑flow 直接从过去帧映射到未来帧（而非噪声）<br>- 同时学习 **误差消除**（加入噪声训练）<br>- 只需更少 ODE 求解步数即可生成质量匹配条件扩散的无条件视频 | 类似把视频看成“水流”，一次直接推算未来画面，同时修正累积误差，提升速度。 |
| **35** | *LightMotion: A Light and Tuning‑free Method for Simulating Camera Motion in Video Generation* | - 在潜空间 **Permutation + Resampling** 实现相机平移、缩放、旋转<br>- 通过 **Latent‑Space Correction** 注入噪声抵消 SNR 下降 | 用最小代码让生成视频自动“摇摄”，不需要复杂的深度估计或重新训练。 |
| **41** | *One‑Step Diffusion Model for Image Motion‑Deblurring* | - **单步**去噪的 OSDD 框架（eVAE + Dual‑Adapter）<br>- 构建高质量合成去模糊数据集 | 一张照片只要一次网络前向就能去除抖动模糊，速度媲美传统去模糊算法。 |
| **43** | *QuantCache: Adaptive Importance‑Guided Quantization with Hierarchical Latent and Layer Caching for Video Generation* | - 三级加速：**层次潜空间缓存**、**自适应重要性量化**、**结构冗余剪枝**<br>- 在 Open‑Sora 上实现 **6.7×** 推理加速 | 把庞大的视频生成模型“压进”显存，省时省电。 |
| **45** | *TR‑DQ: Time‑Rotation Diffusion Quantization* | - 按时间步划分并使用 **旋转矩阵** 平滑激活<br>- 为每个时间步配置独立量化超参数<br>- 兼容 **Classifier‑Free Guidance** | 按“时间段”分别量化，让压缩后模型仍能保持高质量图像/视频生成。 |
| **64** | *Adding Additional Control to One‑Step Diffusion with Joint Distribution Matching* | - **JDM**：最小化反向 KL，解耦 **保真度学习** 与 **条件学习**<br>- 支持未知控制信号、增强 CFG 与人类反馈 | 让一次性扩散模型在遇到新控制需求（如新形状约束）时不必重新蒸馏。 |
| **69** | *Learning Few‑Step Diffusion Models by Trajectory Distribution Matching* | - 统一 **Distribution** + **Trajectory** 匹配<br>- 只需 **4 步**即可超越教师模型（甚至用户偏好更好）<br>- 可推广至 **视频**（CogVideoX‑2B） | 把“慢慢走”改成“快跑”，在保持图像质量的前提下大幅缩短采样步数。 |
| **78** | *Diffusion Models are Secretly Zero‑Shot 3DGS Harmonizers* | - 揭示扩散模型对 **光照/阴影** 的隐式理解<br>- 用 **Delta Denoising Score** 优化 3DGS 物体的光照一致性 | 让自动生成的 3D 场景在不同光源下依旧自然，不需要手工调光。 |
| **79** | *CoDa‑4DGS: Dynamic Gaussian Splatting with Context and Deformation Awareness for Autonomous Driving* | - 结合 **语义分割模型** 为 4DGS 提供上下文<br>- 追踪每个 Gaussian 随时间的 **形变特征**<br>- 提升自动驾驶动态场景渲染质量 | 为自动驾驶仿真提供更真实的“流动”车流与路面纹理。 |
| **80** | *Color Alignment in Diffusion* | - 将扩散采样投影到 **颜色空间**，实现 **颜色模式约束**<br>- 保持结构多样性的同时强制颜色符合目标分布 | 生成图像时能严格控制颜色（如企业品牌色），防止偏色。 |

---

### 3️⃣ Transformer / State‑Space 结构的高效感知

| 编号 | 题目 | 核心贡献 | 通俗解释 |
|------|------|----------|----------|
| **3** | *VORTEX: Challenging CNNs at Texture Recognition by using Vision Transformers with Orderless and Randomized Token Encodings* | - 把 **ViT** 当作 **冻结特征提取器**<br>- 采用 **多深度 Token** + **Orderless 编码 + 线性 SVM**<br>- 在 9 大纹理数据集上匹配/超越 CNN SOTA | 用最新的 Transformer 直接做纹理识别，不用专门的 CNN 调整，省去繁琐特征工程。 |
| **4** | *Spectral State Space Model for Rotation‑Invariant Visual Representation Learning* | - 引入 **Spectral VMamba**：使用图拉普拉斯谱实现 **旋转不变**<br>- **Rotational Feature Normalizer (RFN)** 进一步去除方向依赖 | 让模型对图像旋转“视而不见”，在卫星图、医学切片等场景更稳。 |
| **24** | *Enhancing Layer Attention Efficiency through Pruning Redundant Retrievals* | - 用 **KL‑divergence
