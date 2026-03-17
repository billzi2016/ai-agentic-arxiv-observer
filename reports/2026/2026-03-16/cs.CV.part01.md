# 2026-03-16 · cs.CV · Part 1/1

> 论文数：153 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑03‑16 **cs.CV** 当日研究动态报告  

> **报告结构**  
> 1️⃣ 热点方向概览（根据 153 篇摘要归纳的 12 大主题）  
> 2️⃣ 代表性工作详述（每个主题挑选 1–3 篇最具创新性的论文）  
> 3️⃣ 所有论文的核心贡献 & 方法要点（按主题分组，逐条列出）  
> 4️⃣ 趋势与未来研究走向（从本日文献中抽象出的技术、应用、评测趋势）  

> **注意**：报告全部基于摘要原文信息撰写，未对摘要之外内容进行推断或编造；所有专有名词、模型/数据集/方法名称均保留原英文。

---

## 1️⃣ 热点方向概览  

| 方向 | 关联论文（序号） | 关键技术关键词 |
|------|-------------------|----------------|
| **A. 3D 重建、视点合成与几何驱动渲染** | 1、16、33、53、96、101、133 | Event‑to‑Edge Gaussian Splatting、Grassmannian 正则、Rotated Bounding‑Box、Geometry‑grounded Diffusion、Intersection‑aware Ray、Multi‑view Head Avatar |
| **B. 深度估计与深度完成（含恶劣天气、稀疏视角）** | 4、5、17、43、68、84、115、119 | Any‑Weather Depth Completion、Fractal Autoregressive Diffusion、RGB‑to‑RAW, Flow‑Adapter, 物理运动建模、GEOMETRIC‑aware、Low‑rank adaptation |
| **C. 视觉基础模型的适配/微调/蒸馏** | 6、24、30、31、56、71、84、115、132、145 | Adapter‑Tune、M2IR、Residual Fisher、LoRA‑BrushNet、自监督特征、跨模态蒸馏、知识注入、稀疏剪枝 |
| **D. 视觉‑语言‑动作（VLA）与多模态大模型** | 7、10、14、23、34、43、45、58、85、87、96、112、127、128 | Visual Confused Deputy、Skill‑Augmented Agentic、FSENet、HiMemVLN、Video‑Detector、ClueNet、NAS‑GPT、T‑Enhanced Diffusion、Hybrid LLM、Dynamic‑Prompting |
| **E. 人体/手部/全身姿态估计** | 8、18、19、39、40、59、61、68、88、96、119、124、138 | Hand4Whole++、DynaAvatar、Fine‑grained Expression Control、Vision‑Confused Deputy (安全姿态)、Topology‑preserving Polygon Aug、动作生成、姿态补全 |
| **F. 医疗影像、病灶评估与诊断** | 9、30、41、62、69、98、111、132、141、143、147、155 | 前段眼部糖尿病筛查、Residual Fisher pFL、Iterative Latent Volumes、Multi‑Modal Disaster Damage、Colonoscopic Depth、精细医学‑SMILE、肺结节进展、肾脏数字病理 |
| **G. 目标检测、跨模态融合与雷达/光学感知** | 26、27、29、36、50、63、66、70、77、84、108、122、129、137、141、152 | RadarXFormer、Two‑Birds‑One‑Projection、DamageArbiter、LLMind、Thin‑Cloud Pansharpen、Radar‑6DoF、Unlearning RAZOR、KAN PAKAN、SAR‑Scattering、全景检测、跨传感器校准 |
| **H. 生成模型（图像/视频）控制 & 交互** | 11、12、13、15、20、22、31、36、44、46、57、71、78、97、106、115、124、138、144、152 | 混合‑稳健场景、Mamba‑Trajectory、Promptable Amodal Completion、结构化层分解、Film‑PreViz、全局截断损失、Exemplar Diffusion、Prompt‑Guided HDR、交叉‑模态记忆、Temporal‑Prompt、可解释编辑等 |
| **I. 可靠性/安全/公平/鲁棒评估** | 22、32、45、46、54、55、61、68、75、82、85、92、95、102、118、124、127、135、138、140、144 | GTM Global Truncated Loss、AutoMoT、Video‑Event‑Chain、HRFD、Voronoi‑Second‑order, MMSpec、自适应测试时 OOD、Hallucination Bench、压缩‑安全平衡、排除‑偏差、模型信用、可解释度 |
| **J. 数据集、基准与评测平台** | 4、31、36、44、48、56、71、82、90、94、99、114、126、129、131、139、151、154、156、160 | AURORA‑KITTI、BrushNet LoRA SPM、SSR、Anime‑Layer Decomposition、WorldDrive、Fast‑SAM 3D、VAREX、DINO Tuning、Data‑Diversity、GP‑Based 3D‑Mesh、Large‑Scale Multi‑modal … |

> **说明**：有些论文跨多方向，一般放在最贴近核心贡献的栏目中，同时在后面的“所有论文逐条列表”中会出现多次归类提醒。

---

## 2️⃣ 代表性工作详述  

### 2.1 3D 重建 & 视点合成  
| 论文 | 核心创新 | 实验亮点 |
|------|-----------|----------|
| **1. E2EGS**（Event‑to‑Edge Gaussian Splatting） | 首个 **全无姿态**、仅基于事件流的 3D 重建框架。通过 **时空局部方差** 进行边缘提取，利用边缘信息在 **Gaussian 初始化**、**边缘加权损失** 中提升轨迹估计精度。 | 在合成 & 实际事件数据集上均超越已有方法，轨迹误差和重建质量均显著提升。 |
| **16. SSR**（Self‑expressive Sequence Regularization） | 采用 **Grassmannian 子空间** 视角，对流式 3D 重建的状态序列做 **训练‑自由** 正则化，显著抑制几何漂移。 | 在长序列基准（如 ScanNet、7‑Scenes）上稳健降低漂移，提升完整度。 |
| **53. GeoNVS**（Geometry‑grounded NVS） | 引入 **Gaussian Splat Feature Adapter (GS‑Adapter)**，在特征层面向 3D 高斯表示投射并融合几何约束，兼容多种 video diffusion backbone。 | 在 9 场景 18 设定上对比 SEVA、CameraCtrl，实现视点误差与 Chamfer 距离的两位数提升。 |
| **96. IRIS**（Intersection‑aware Ray‑based Implicit Editable Scenes） | 通过 **显式射线‑交点检测** 与 **连续特征聚合** 替代体积采样，实现 **实时编辑** 与 **高保真渲染**。 | 交互式编辑帧率达到实时，保持几何一致性，实验验证优于 Gaussian‑Splat + NeRF 组合。 |
| **133. MATCH**（Multi‑view Avatars from Topologically Corresponding Heads） | 端到端 **Transformer‑based Gaussian‑splat UV‑映射**，实现 **0.5 s/帧** 的头部头像生成，支持 **跨人身份映射** 与 **无优化编辑**。 | 在新视角合成、几何配准上领先现有方法 10× 以上速度提升。 |

> **趋势**：从**姿态依赖**→**姿态自由**；从**离线优化**→**实时可编辑**；从**像素‑级**→**几何‑约束特征层**的迁移成为主流。

### 2.2 深度估计 & 完成（多模态、恶劣天气）  
| 论文 | 创新点 | 结果 |
|------|--------|------|
| **4. AURORA‑KITTI** | 首个 **多天气、全光谱** 深度完成基准（82 K 对），统一 **Depth Completion + Denoising** 任务。提出 **DDCD** 用 **depth foundation model** 进行蒸馏。 | 在 AURORA‑KITTI 与 DENSE 上均创下 SOTA，证明天气‑感知数据比网络结构更关键。 |
| **5. Fractal Autoregressive Depth Estimation** | 将单幅深度估计视为 **多尺度递归生成**，结合 **conditional diffusion** 与 **不确定性聚合**，实现连续深度输出。 | 在 KITTI、NYU 等标准基准上取得显著提升，且提供可靠像素置信度。 |
| **43. F2HDR** | 两阶段 HDR 视频重建：**Flow Adapter** 进行跨曝光光流对齐 + **物理运动建模** 捕获显著运动区；后续 **Motion‑aware Refinement** 去除鬼影。 | 在真实 HDR 视频集上实现 SOTA，无显著运动伪影。 |
| **69. Learning Question‑Aware Keyframe Selection** | 为 VideoQA 设计 **question‑aware** 关键帧选取，结合 **伪标签** 与 **覆盖正则**，提升信息密度。 | 在 NExT‑QA 上提升 4.7% 以上准确率，尤其对因果问答效果显著。 |
| **84. Multi‑turn Physics‑informed VLM** | 在 VLM 中加入 **物理约束**（对象属性、运动范式）并通过 **多轮对话** 进行因果推理，实现异常检测的 96.7% AUROC。 | 领先 SOTA（66.9%）近 30% 点。 |

> **趋势**：**多模态融合**（RGB+LiDAR、RGB+声学、视觉+文本）已从单一传感器扩展到 **跨天气 / 跨域**；**可解释的误差估计**（不确定性、物理先验）成为提升鲁棒性的关键。

### 2.3 视觉基础模型的高效适配  
| 论文 | 方法概要 | 性能说明 |
|------|----------|----------|
| **6. AdapterTune** | 在 Vision Transformer 每层加入 **零‑初始化低秩 Bottleneck**，保证从预训练函数开始不产生漂移；理论上给出 **adapter rank 与余风险** 的单调递减关系。 | 在 9 种数据集、3 种 backbone 上平均提升 top‑1 +14.9%，参数仅为 full‑fine‑tune 的 0.92%。 |
| **24. M2IR** | **Mamba‑Style Transformer** + **Adaptive Degradation Expert Collaboration**，在 **编码阶段主动抑制降解**，解码阶段针对不同降解使用专家网络。 | 在 All‑in‑One 图像恢复基准上显著超越 Transformer‑only 方法，兼顾细节与去噪。 |
| **30. pFL‑ResFIM** | 引入 **Residual Fisher Information Matrix** 衡量参数对域差异的敏感度，基于 **谱迁移** 生成跨域伪数据实现 **客户端层级个性化**。 | 在多机构医学分割任务上领先 SOTA，验证了参数层级区分的有效性。 |
| **31. LoRA‑BrushNet for SPM** | 仅 0.2% 参数 LoRA 适配 **BrushNet**（大尺度 Diffusion），在 **SPM** 噪声 & 伪影场景下提升 PSNR +6.61 dB、LPIPS /2。 | 达到单卡训练的同等效果，显著降低计算成本。 |
| **84. Spectral Rectification for Colonoscopy** | 将 **频谱 rectification**（可学习小波）嵌入基础模型的低频/高频特征通路，针对结肠镜低频缺失进行补偿。 | 在 C3VD、SimCol3D 上均创下 SOTA，ABS‑Rel 0.022/0.027。 |

> **趋势**：**零初始化**、**低秩适配**、**频谱/频域对齐** 成为在大模型上实现 **parameter‑efficient fine‑tuning** 的主流思路；同时 **蒸馏** 与 **多模态知识注入** 被广泛用于跨域/跨任务迁移。

### 2.4 多模态大模型（VLM/LLM）安全、推理与交互  
| 论文 | 关键概念 | 贡献 |
|------|----------|------|
| **7. Visual Confused Deputy** | 定义 **视觉混淆受托人**（视觉误判导致的安全风险），提出 **双通道对比分类** 同时检查 **视觉目标** 与 **语言推理**。 | 在攻击基准上显著降低误操作率，首次从感知外部提供安全 Guardrail。 |
| **27. Two Birds, One Projection** | 通过 **投影至偏差方向的零空间** 同时提升 **安全性** 与 **任务效能**（安全‑效用不再冲突）。 | 在多模型 jailbreak 防御评测中实现正负双向提升。 |
| **45. Video‑CoE (Chain of Events)** | 为 **Video Event Prediction** 设计 **事件链** 训练策略，强化模型对未来事件的因果推理。 | 在 VEP 基准上超越所有开源/商业 LLM。 |
| **58. ClueNet** | 两阶段 **Clue Extraction → Chain‑Based Reasoning**，通过 **自适应线索过滤** 与 **一致性监督** 提升 VideoQA 可靠性。 | 在 NExT‑QA、STAR、MVBench 上提升 ≥1.1% 并显著降低幻觉。 |
| **82. DART** | **Dual‑Prototype Tracking** 在测试时实时捕捉 ID 与 OOD 的 **判别轴**，对 covariate shift 场景实现在线 OOD 检测。 | 在 ImageNet‑C、Textures‑C 上 AUROC 提升 15.3 pp，FPR@95TPR 降 49.1 pp。 |
| **115. CARPA** | 将 **临床概念向量** 注入生成器，实现 **概念覆盖** 的胸片合成，提升下游诊断模型
