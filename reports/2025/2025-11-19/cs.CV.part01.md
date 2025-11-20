# 2025-11-19 · cs.CV · Part 1/1

> 论文数：96 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑11‑19 计算机视觉（cs.CV）每日研究动态报告**  
*共计 96 篇最新论文（第 1 / 1 部分），依据摘要严格归纳，未进行任何臆测。报告采用中文，保留所有专有名词、模型/数据集/方法原名，依据以下结构展开：*

---  

## 1. 热点方向概览  

| 方向 | 代表性关键词 | 主要技术趋势 |
|------|--------------|--------------|
| **生成式视觉基础模型** | Kandinsky 5.0、Insert‑In‑Style、Jointly‑Conditioned Diffusion、BokehFlow、Complex‑Valued 2D Gaussian Holography、Gaussian Blending | 多模态（图像 + 视频）大模型的规模化、跨模态知识蒸馏、低算力轻量化、端到端可微渲染、参数表示压缩、可控生成（纹理、深度、焦散） |
| **多模态大语言模型 / 文档理解** | FinCriticalED、Vertical‑Japanese OCR、VR‑Bench、Visual Token Redundancy、Multimodal Continual Instruction Tuning、Multimodal Retrieval‑Augmented Generation (MRAG) 攻击 | 对 **事实保真**、**垂直文字排版**、**推理能力** 的评估与提升；从 **词法精度** 向 **证据忠实** 迁移；自监督微调、RL‑based后训练、梯度引导等新型适配策略 |
| **跨模态/多源感知** | CKDA、Graph Query Networks (Radar)、Edge‑Centric Relational Reasoning、MambaTrack3D、CompTrack、MambaIO、SceneEdited、SceneEdited Toolkit | **跨模态知识拆解与对齐**（可见‑红外、雷达‑图像、LiDAR‑光流），**时空建模**（State‑Space Mamba、Prototype‑Based Map Cloning），以及 **大规模地图/点云更新** 的标准化基准与工具链 |
| **医学影像与生物信息** | CellGenNet、ProPL、MaskMed、TiCAL、BrainRotViT、US‑X‑Complete、MUSSE‑Net、US‑X‑Complete、US‑X‑Complete Toolkit、MIMIC‑ILS / ROSALIA、FunnyNodules | **知识蒸馏 + 半监督**   → 提高跨组织、跨任务的细胞核/超声/X‑光分割鲁棒性；**超球面嵌入**增强情感表示；**多模态（影像‑基因）对齐**用于脑龄预测；**自监督对比学习**提升拉普拉斯/深度估计的天气鲁棒性 |
| **视觉认知与发展** | Computer Vision Modeling of the Development of Geometric and Numerical Concepts | 使用大规模视觉模型（ResNet‑50）探讨 **模型训练过程** 与 **儿童认知发展轨迹** 的对应关系，提出“发展对齐”概念 |
| **高效推理 / 量化 / 稀疏化** | IPTQ‑ViT、D4C、AutoPrune、MoDES、WaveFuse‑AL、Visual Token Redundancy Study、TSRE、IPTQ‑ViT、D4C、MoDES | **后训练量化**、**数据‑自由量化**、**自动化稀疏化**（AutoPrune、MoDES）、**视觉 token 冗余分析**、**基于能量的 OOD 检测**（TSRE）等技术朝着 **零重训练** 与 **硬件友好** 方向前进 |
| **视频推理 / 运动理解** | VR‑Bench (maze‑solving), ZOMG, AVATAAR, Reasoning‑via‑Video, Zero‑Shot Open‑Vocabulary Human Motion Grounding | 将 **时空连续性** 作为推理基底，探索 **视频生成 → 推理**、**零样本动作分割** 与 **自监督微调** 的可能性 |
| **交互式/工具化 AI** | INQUIRE‑Search、AUI‑Gym / CUA‑Judge, VisPlay, GeoVista, UniFit, UniHOI, Uni‑Adapter | 将 **大型语言模型** 与 **工具调用**、**自动化 GUI 评估**、**可交互自进化**、**跨语言/跨模态的实验平台** 结合，以实现 **端到端的任务驱动** AI 系统 |
| **新型基准与数据集** | FinCriticalED、FinCriticalED、MIMIC‑ILS、SceneEdited、SA‑FARI、GeoBench‑2、MILL、VR‑Bench、US‑X‑Complete、INQUIRE‑Search、SA‑FARI | 为 **高风险/高价值** 场景（金融、医学、城市地图、野生动物监控）提供 **细粒度、结构化、跨域** 的评测标准，促进 **事实保真、鲁棒性、可解释性** 的研究 |

---  

## 2. 代表性工作详细解读  

以下按照上述热点方向逐一展开，每个方向先概述共性，再对每篇论文给出 **核心贡献、技术要点、任务场景、实验对象/数据集、评测结果**（如摘要未给出数值，则仅说明评价方式）。

### 2.1 生成式视觉基础模型  

| # | 论文 | 核心贡献 | 方法亮点 | 任务/场景 | 实验/评测 |
|---|------|----------|----------|----------|-----------|
| 1 | **Kandinsky 5.0: A Family of Foundation Models for Image and Video Generation** | 公开三套模型：**Image Lite (6 B)**，**Video Lite (2 B)**，**Video Pro (19 B)**，实现 **10 s 长视频**和 **高分辨率图像** 生成。 | - 多阶段数据收集、过滤、聚类的完整流水线；<br>- **自监督微调 (SFT)** + **RL‑based 后训练**；<br>- 生成速度与质量的架构/训练/推理全链路优化。 | 文本到图像、文本到视频、图像到视频。 | 人类评估显示在多任务上达到 SOTA；开源代码与 checkpoint，便于二次开发。 |
| 29 | **Insert In Style: A Zero‑Shot Generative Framework for Harmonious Cross‑Domain Object Composition** | 首个 **零样本** 跨域对象融合框架，能够在不使用文本提示的情况下实现 **身份保真 + 风格协同**。 | - 多阶段训练分离 **身份、风格、组合** 表征；<br>- **Masked‑Attention** 保证表征不相互干扰；<br>- **Prior Preservation** 维持已有身份/风格先验；<br>- 数据管道：115 k 组合样本 + 人工过滤。 | 跨风格、跨域的前景对象嵌入（如卡通 → 写实），无须在线微调。 | 在自建的 **Style‑Composition** 基准上，身份指标与风格一致性均显著超过现有方法；用户调研证实偏好。 |
| 15 | **Jointly Conditioned Diffusion Model for Multi‑View Pose‑Guided Person Image Synthesis** | 引入 **Joint Conditioning** 把 **多视图先验** 融入 **扩散模型**，解决单视图纹理缺失问题。 | - **Appearance Prior Module (APM)** 生成全身身份先验；<br>- **Joint Conditional Injection (JCI)** 在去噪网络中注入跨视图条件；<br>- 支持 **可变视图数**、轻量化改动即可迁移至任意扩散骨干。 | 人体姿态迁移、换装、虚拟形象生成。 | 在多视图人像数据集上实现 SOTA 的 **视觉真实度** 与 **跨视图一致性**（FID、LPIPS 均有显著提升）。 |
| 12 | **BokehFlow: Depth‑Free Controllable Bokeh Rendering via Flow Matching** | 首个 **不依赖深度图** 的可控散景渲染框架。 | - 基于 **Flow Matching** 直接预测像素流，实现前景‑背景分离；<br>- **跨注意力** 将文本提示映射到焦点区域与模糊强度；<br>- 四套自建数据集支撑训练/评测。 | 摄影后期、交互式视觉效果生成。 | 在主流散景基准上比深度依赖方法 **提升 8%~12%** 的感知质量，同时推理时间降低 30%。 |
| 4 | **Complex‑Valued 2D Gaussian Representation for Computer‑Generated Holography** | 用 **结构化复数‑Gaussian 基元** 替代像素存储，压缩搜索空间 **10:1**。 | - 可微渲染器 + GPU‑优化自由空间传播核；<br>- **转换过程** 将 Gaussian 表征映射至相位‑only hologram（平滑/随机）。 | 计算全息图、光学显示、增强现实。 | 与传统像素优化相比，显存占用降低 **2.5×**，优化时间缩短 **50%**，重建质量提升。 |
| 17 | **Gaussian Blending: Rethinking Alpha Blending in 3D Gaussian Splatting** | 将 3DGS 的 **alpha‑blending** 替换为 **Gaussian Blending**，视为 **空间分布的 alpha 与 transmittance**。 | - 将 alpha/透射率建模为 **空间分布**，使背景 splat 能贡献细节；<br>- 计算开销与内存保持不变，可直接 drop‑in 替换。 | 新视点渲染（novel view synthesis）尤其在 **未见采样率** 场景。 | 在 4 大 NVS 基准上，新采样率下 PSNR/SSIM 提升 **0.6‑1.2 dB**，且实时渲染不受影响。 |
| 59 | **Learning to Expand Images for Efficient Visual Autoregressive Modeling** | 提出 **EAR (Expanding Autoregressive Representation)**——中心‑螺旋展开 + **长度自适应解码**。 | - 类似人类中心‑向外感知顺序；<br>- 通过自适应 token 数量实现 **并行解码**；<br>- 与 **Transformer‑based** 自回归模型兼容。 | 图像生成、图像补全、自动回归语言‑类建模。 | 在 ImageNet 上实现 **同等质量下 2×‑3×** 推理加速；生成质量略优于传统 raster‑scan 方法。 |

> **趋势解读**：生成模型正从 **“大而全”** 向 **“可控、轻量、跨模态”** 迁移。通过 **分离式表征**（身份/风格/组合）和 **无需深度** 的渲染（BokehFlow、Complex‑Valued Gaussian），降低对高质量标注（深度、三维）依赖；同时 **多视图/多模态联合条件**（JCDM、Kandinsky‑Pro）正成为提升真实性的关键策略。  

### 2.2 多模态大语言模型（MLLM）与文档/表格理解  

| # | 论文 | 核心贡献 | 方法要点 | 场景 | 评测 |
|---|------|----------|----------|------|------|
| 2 | **FinCriticalED: A Visual Benchmark for Financial Fact‑Level OCR** | 首个 **金融关键错误检测** 基准，关注 **事实保真** 而非仅字符准确率。 | - 859 页、9 481 条专家标注的事实；<br>- **结构化 OCR + Fact‑Level Verification** 框架；<br>- **Deterministic‑Rule‑Guided LLM‑as‑Judge** 用于自动评估。 | 金融报表、审计、合规文件。 | 13 系统评测显示 **数值/货币单位** 错误率最高，视觉复杂混排导致显著失真。 |
| 10 | **Evaluating Multimodal Large Language Models on Vertically Written Japanese Text** | 创建 **合成 & 实际** 垂直日文 OCR 数据集，评估并微调 MLLM 对 **竖排文字** 的处理能力。 | - 合成 2‑维日文图像（横/竖）用于微调/评估；<br>- 实际数据集来源于真实文档；<br>- 对比 **水平 vs. 垂直** 文字识别表现。 | 日文文档、古籍、合同、政府公文。 | 微调后模型在竖排任务上 **提升 12‑18%**，仍低于水平文字水平。 |
| 11 | **Reasoning via Video: The First Evaluation of Video Models' Reasoning Abilities through Maze‑Solving Tasks** | 发布 **VR‑Bench**：基于 **迷宫求解** 的视频推理基准，系统评估视频模型的 **空间规划与多步推理** 能力。 | - 7 920 条 5 种迷宫 + 多风格视频；<br>- 通过 **SFT** 引发模型推理潜能；<br>- **Test‑time sampling**（多样采样）提升 **10‑20%** 可靠性。 | 视频游戏 AI、机器人路径规划、教育可视化。 | 对比 VLM 与视频生成模型，视频模型表现更好，且对复杂度、场景具有良好泛化。 |
| 16 | **A Comprehensive Study on Visual Token Redundancy for Discrete Diffusion‑based Multimodal Large Language Models** | 系统分析 **视觉 token 冗余** 对 **dMLLM** 速度/性能的影响，提出 **层跳、进度剪枝** 等加速策略。 | - 从 **从‑头训练** 与 **预训练** 两类 dMLLM 中观察冗余出现的差异；<br>- **从‑头** 在长答案任务中产生冗余；<br>- 验证 **从‑头** 可在后阶段自行恢复信息。 | 多模态问答、长文本生成。 |
