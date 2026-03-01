# 2026-02-28 · cs.CV · Part 1/1

> 论文数：76 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑02‑28 计算机视觉（cs.CV）每日研究动态报告**  
（共 76 篇论文，约 30 GB+ 文字信息）  

---

## Ⅰ. 当日热点方向概览

| 序号 | 方向 | 代表性论文（#） | 关键技术关键词 |
|------|------|----------------|----------------|
| 1 | **空间/几何智能 + 3D‑视觉‑语言** | SSR(#1)、PointAlign(#2)、MLLM‑4D(#28)、ICLA(#8) | 2D↔3D 对齐、结构化场景图、特征层正则化、层内自纠 |
| 2 | **扩散模型高效化 & 生成** | 改进 ADC for Real‑VSR(#11)、Jano(#30)、AlignVAR(#43)、SCOUT(#57) | 1‑step蒸馏、早期收敛感知、全局自回归、伪标签生成 |
| 3 | **多模态大语言模型（MLLM）可靠性** | ICLA(#8)、PaLMR(#75)、MMA‑RAG(#26)、MIDAS(#40) | 层注意自纠、过程对齐奖励、动态检索自适应、跨图像链式推理 |
| 4 | **层次化/结构化视觉认知** | TARA(#6)、HiClass(#24)、Taxonomy‑aware Representation Alignment(#6) | 层次标签树、知识对齐、双向特征融合 |
| 5 | **Token 组织与高效 Transformer** | Random Wins All(#20)、TokenCom(#18)、Vision‑TTT(#29) | 随机分组、双分辨率Tokenizer、Test‑Time Training |
| 6 | **医学影像专用模型** | InstructX2X(#5)、TAP‑SLF(#7)、U‑VLM(#17)、LSS‑LTCNet(#12) | 局部编辑、任务感知Prompt、分层视觉注入、连续时间细化 |
| 7 | **天气/遥感/高分辨率融合** | Station2Radar(#4)、ScaleFormer(#36)、RC‑GeoCP(#51) | 高斯点喷洒、跨尺度Transformer、雷达‑相机几何共识 |
| 8 | **视频理解 & 帧选择** | DreamWorld(#15)、WFS‑SB(#27) | 多源世界建模、语义边界检测、波形分解 |
| 9 | **3D 重建与场景规划** | DiffTrans(#3)、SesaHand(#10)、ArtiFixer(#21)、TokenSplat(#59) | 可微分光线追踪、语义结构对齐、自动回归高斯、无姿态估计 |
|10 | **协同感知 & 多Agent系统** | CodeAlign(#47)、CoLC(#56)、RC‑GeoCP(#51) | 码本对齐、稀疏点传输、几何共识 |
|11 | **安全/攻击/公平性** | CaptionFool(#33)、MIDAS(#40)、DUCK(#67)、Roots Beneath the Cut(#74) | 通用对抗扰动、跨图像链式破解、工具使用偏差分解、概念恢复攻击 |
|12 | **基准/评估体系** | UNICBench(#44)、Data‑Centric Benchmark(#45)、UNICBench(#44) | 全模态计数、标签噪声估计、可解释评估框架 |
|13 | **轻量化/资源受限模型** | BornoViT(#64)、Random Wins All(#20)、Vision‑TTT(#29) | 0.65 M 参数、随机分组、线性时序学习 |
|14 | **跨模态/知识蒸馏** | Mema(#52)、M2E(#71)、Social‑JEPA(#72) | 记忆适配器、网格专家混合、线性同构对齐 |
|15 | **专项医学任务** | Stroke outcome prediction(#65)、Low‑field MRI SR(#54)、MoLRE head‑CT(#55) | 扩散自编码、k‑space直接重建、低秩专家适配 |

> **整体趋势**：  
> 1. **空间/几何智能**成为突破口，传统语言模型被系统化地注入 2D/3D 几何特征；  
> 2. **扩散模型的速度与内存瓶颈**被多层面（蒸馏、调度、局部收敛感知）攻克；  
> 3. **MLLM 的可信度**从“答案是否正确”转向“过程是否可信”，出现了层内自纠、过程对齐奖励等新方案；  
> 4. **层次化标签、场景图与结构化表示**被用于提升细粒度识别与跨域迁移能力；  
> 5. **Token 组织**的简化（随机分组、双分辨率Tokenizer）显示出在保持或提升性能的同时显著降低计算成本。  

下面按照主题对每篇论文进行 **核心贡献、技术创新、实验场景** 的详尽解读。为方便非专业读者，所有专有名词均保留原文，随后给出简要中文解释。

---

## Ⅱ. 详细论文拆解

### 1. 空间/几何智能与 3D‑视觉‑语言（7 篇）

| # | 论文标题 | 核心贡献 | 方法特点 | 任务/实验 |
|---|----------|----------|-----------|-----------|
| 1 | **SSR: Pushing the Limit of Spatial Intelligence with Structured Scene Reasoning** | 通过轻量级跨模态对齐把 2D 视觉语义与 3D 几何特征直接绑定，形成 **结构化场景推理**。 | - 交叉模态 **addition + token interleaving**，无需大规模对齐预训练。<br>- **Scene‑graph 生成**：把全局布局拆成局部三元组（相对坐标），递增生成。<br>- 7B 参数模型在 **VSI‑Bench** 上 73.9 分，超过更大模型。 | 3D 全局定位、空间问答等空间智能基准。 |
| 2 | **PointAlign: Feature-Level Alignment Regularization for 3D Vision‑Language Models** | 在 **3D‑VLM** 的中间点云 token 与视觉 token 之间加入 **特征层对齐正则**，保留细粒度几何‑语义信息。 | - 只训练一个轻量 **alignment projector** + **LoRA** 适配器。<br>- **一致性 loss** 强制中间点云 token 与图像 token 对齐。 | 在 ModelNet40、Objaverse 上分类提升 2.08%~7.5%，3D 目标描述提升 4.88%（Qwen2‑72B‑Instruct）。 |
| 8 | **Self‑Correction Inside the Model: Leveraging Layer Attention to Mitigate Hallucinations in Large Vision Language Models** | 在 LVLM 生成阶段加入 **内部自纠（ICLA）**：每层通过 **对角交叉层注意** 读取前层信息进行自我修正。 | - 只增加 0.2 M + 0.1 M 参数。<br>- 兼容 LLaVA1.5‑7B 与 Qwen2.5‑VL‑7B。 | 在多个幻觉基准上显著提升视觉对齐准确率。 |
| 15 | **DreamWorld: Unified World Modeling in Video Generation** | **Joint World Modeling Paradigm**：在视频生成器中同时预测像素和来自基础模型的特征，以捕获 **物理常识、3D 与时间一致性**。 | - **Consistent Constraint Annealing (CCA)** 逐步强化世界约束。<br>- **Multi‑Source Inner‑Guidance** 在推理时注入已学世界先验。 | 在 VBench 上比 Wan2.1 高 2.26 分，提升视频整体一致性。 |
| 28 | **MLLM‑4D: Towards Visual‑based Spatial‑Temporal Intelligence** | 建立 **4D（时空）指令数据集**（M​LLM4D‑2M・R1‑30k）并用 **Group Relative Policy Optimization (GRPO)** 进行强化学习，赋予 MLLM 对 **立体时空** 的理解与推理能力。 | - **Stereo video → 4D 教学数据**，成本低。<br>- **Spatiotemporal Chain‑of‑Thought** 与 **ST‑reward** 促使模型在 2D RGB 输入下学会 3D + 时间推理。 | 在 **MLLM4D‑Bench** 上实现 SOTA 时空推理，未改模型结构。 |
| 16 | **High Dynamic Range Imaging Based on an Asymmetric Event‑SVE Camera System** | 硬件‑算法协同： **SVE（Spatial‑varying exposure）** 相机 + 事件相机，使用 **两阶段跨模态对齐**（粗糙单应性 + 多尺度细化）实现 HDR。 | - **跨模态 HDR 重建网络**：卷积融合 + 互信息正则 + 可学习融合损失。 | 在真实/合成 HDR 基准上显著提升高光恢复及边缘保真度。 |
| 20 | **Random Wins All: Rethinking Grouping Strategies for Vision Tokens** | 提出 **随机 token 分组**（无任何手工设计），在多种视觉 Transformer、点云、VLM 等任务上几乎 **超越所有精心设计的分组**。 | - 只需满足 *位置信息、头特征多样性、全局感受野、非固定模式* 四要素。<br>- 通过实验分析证明随机分组的理论合理性。 | 在 ImageNet、COCO、Point Cloud 分类等多任务上验证，亦适用于跨模态。 |

> **非专业解读**：这些工作基本上在教机器“**看得懂三维世界**”。传统的语言模型只能处理文字，或者把图片扁平化成文字序列；而这里把**空间坐标、深度信息、时间变化**直接注入模型，让它们在回答问题或生成内容时，不会出现“看错了东西就给出答案”的错误。

---

### 2. 扩散模型高效化与生成（6 篇）

| # | 论文标题 | 核心贡献 | 方法特点 | 实验/效果 |
|---|----------|----------|-----------|-----------|
| 11 | **Improved Adversarial Diffusion Compression for Real‑World Video Super‑Resolution** | 将大型 **3D‑Transformer（DiT）** 老师（DOVE）蒸馏到 **2D Stable Diffusion** 骨干，加入 **1D 时序卷积** 与 **双头对抗蒸馏**（像素/特征两头），实现 **95% 参数削减、8×加速**。 | - 兼顾细节与时序一致性。 | 在 Real‑VSR 基准上保持竞争质量，显著提升推理速度。 |
| 30 | **Jano: Adaptive Diffusion Generation with Early‑stage Convergence Awareness** | 发现不同图像区域在 **去噪过程** 中收敛速度不同，于是 **早期复杂度感知** 检测并在运行时 **自适应 Token 调度**。 | - 训练‑free，直接在推理阶段使用。<br>- 平均 2.0× 加速，最高 2.4×，不牺牲图像质量。 | 在 Stable Diffusion、DiT 系列上验证。 |
| 43 | **AlignVAR: Towards Globally Consistent Visual Autoregression for Image Super‑Resolution** | 将 **自回归（VAR）** 引入 ISR，解决 **局部注意偏向** 与 **仅残差监督** 的全局一致性问题。 | - **Spatial Consistency Autoregression (SCA)**：自适应掩码重加权注意力。<br>- **Hierarchical Consistency Constraint (HCC)**：每层都加入完整图像监督，防止误差累积。 | 10× 推理加速、参数削减 50% 之余，结构一致性远超 diffusion 方法。 |
| 57 | **SCOUT: Fast Spectral CT Imaging in Ultra Low‑data Regimes via PseUdo‑label Generation** | 通过 **空间非局部相似性 + 投影共轭性质** 生成 **伪 3D 数据**，实现 **无外部数据、无预训练** 的 **超低剂量 CT 重建**。 | - 自监督、极少计算；解决环形伪影与细节恢复。 | 在真实低剂量 CT 上达到与完整数据相近的细节恢复。 |
| 66 | **Analyzing and Improving Fast Sampling of Text‑to‑Image Diffusion Models** | 系统化分析 **采样时间表** 对生成质量的影响，提出 **Constant Total Rotation Schedule (TORS)**，保证采样轨迹的几何变化均匀。 | - 基于 **Frenet‑Serret** 曲率/扭率理论。 | 在 Flux.1‑Dev 与 Stable Diffusion 3.5 上仅 10 步即可实现高质量图像。 |
| 71 | **MME: Mixture of Mesh Experts with Random Walk Transformer Gating** | 对 **网格
