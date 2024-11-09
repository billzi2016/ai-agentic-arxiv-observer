# 2024-11-07 · cs.CV · Part 1/1

> 论文数：80 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑11‑07 计算机视觉（cs.CV）每日研究动态报告  
**报告来源**：本日 arXiv cs.CV 类别共有 80 篇新论文（标题 + 摘要）。  
**编写原则**：严格依据摘要内容，所有专有名词、模型、数据集均保留原英文；不添加未出现的信息；对每篇论文给出核心贡献、技术亮点、任务场景及实验对象/数据集；在同一研究方向内先概括共性，再逐篇对比差异与亮点；提供面向非专业读者的简要科普解释；信息密度高，结构清晰。

---

## Ⅰ. 热点方向概览

| 方向 | 涉及论文数 | 关键技术/概念 | 主流任务 |
|------|------------|----------------|----------|
| **Diffusion / 大规模生成模型的控制与修复** | 10 | Stable Diffusion、ControlNet、ControlNet‑style 插件、参数化模型、文本‑图像对齐、张量量化 | 手部恢复、人物肖像、风格迁移、长时序视频、3D 场景合成、跨域微调 |
| **视觉‑语言（Vision‑Language）大模型 & 多模态理解** | 13 | CLIP、SAM、OCR‑layout、Prompt‑learning、跨模态检索、去偏、文本‑图像对齐、光学字符识别 | 视觉问答、跨模态检索、文本‑图像生成、图文对齐、视觉语言模型解释 |
| **三维视觉与点云 / 3D 场景感知** | 12 | LiDAR、点云、3D‑VG、Transformer 编码‑解码、跨域特征、NeRF、3D‑GS、segment‑anything、图拓扑建模 | 3D 定位、目标检测、场景重建、视觉定位、3D 视觉 grounding |
| **人体姿态、动作捕捉与运动重建** | 9 | 单目 3D 人体重建、时序 Graph、Skeleton Diffusion、Transformer‑VAE、自动路径规划、UAV AOD | 动作捕捉、姿态预测、运动生成、全身三维重建 |
| **无人机（UAV）感知与主动视角规划** | 4 | Deep RL、视角主动检测、桥梁检测、YOLO 系列、轻量化检测模型 | 桥梁结构检测、主动目标检测、 UAV‑AOD 数据集 |
| **医学图像分割、合成与隐私保护** | 9 | 联邦学习、差分隐私、合成数据、跨模态分割、伪标签、医学大模型、Longitudinal 生成 | 病灶分割、组织分类、数据安全、跨域分割 |
| **多模态融合与传感器校准** | 6 | ToF 深度补全、红外‑可见融合、声‑视觉隐式表示、光学三维重建、跨域特征传播 | 深度完成、图像融合、透明表面重建 |
| **数据集、基准与评估** | 9 | MalHand、UEVAVD、PASSION、Solar‑Potential、Population‑Estimation、DocVQA‑RAG、Video‑Subtitle | 为特定任务提供标注、评估基准 |
| **模型压缩、量化与加速** | 5 | 4‑bit 量化、低秩分支、Run‑Length Tokenization、轻量化线性模型、超轻 gaze 估计 | 部署在边缘设备、实时推断、资源受限平台 |
| **其他新颖探索** | 12 | 视频‑Transformer 加速、统计分析、CNN 分布、可解释性、偏差去除、自动编辑 | 统计特性、可解释性、自动编辑、视频处理等 |

> **科普小贴士**：  
> - **Diffusion** 模型是一类通过逐步“去噪”生成图像的深度生成网络，近年已成为文本‑图像、视频生成的主流技术。  
> - **Vision‑Language**（视觉‑语言）模型把图像和文字映射到同一特征空间，可用于检索、问答或跨模态生成。  
> - **主动视角规划**（Active Object Detection）指让无人机通过自己移动寻找最有利的观察角度，以提升检测准确率。  

下面依次对每一个热点方向进行详细展开，逐篇列出论文贡献。

---

## Ⅱ. 代表性工作与细分贡献

### 1️⃣ Diffusion / 大规模生成模型的控制、修复与微调

| # | 论文 | 关键方法 | 任务 & 场景 | 数据/评估 | 亮点 |
|---|------|----------|-------------|-----------|------|
| **[1] HandCraft** | 利用 **Stable Diffusion** 的 **diffusion‑based image editor**，在**手部掩码+深度图**的条件下，自动纠正生成图像中畸形的手部。无需对扩散模型微调，只需**参数化手部模型**生成掩码/深度，保持原图风格、颜色。贡献 **MalHand** 数据集（大量手部畸形图）用于检测与基准。| 手部恢复（图像编辑）|
| **[5] MegaPortrait** | 三段式模块：**Identity Net**（定制化个人身份生成），**Shading Net**（重渲染光照），**Harmonization Net**（融合人像与身体）。使用 **ControlNet** 作为控制层，优于现有商业 AI 人像产品在身份保持与图像细节上。| 高保真个人肖像生成 |
| **[13] DomainGallery** | **Few‑shot** 微调 **Stable Diffusion**，采用 **属性消除 / 属性解耦 / 正则化 / 增强** 四步策略，克服少样本领域微调的 “属性泄漏” 与 “风格漂移”。| 领域驱动图像生成（如风格独特、少数样本） |
| **[29] TAP‑VL** | 将 OCR 输出视为独立模态，引入轻量 **Transformer‑based OCR** 编码，将 **布局信息** 编码为固定长度序列，**模型无关**（可嵌入任意 VL 模型）。预训练后只需少量微调即可提升 scene‑text 与文档 VL 基准。| 文本‑图像对齐中的文字信息融合 |
| **[31] Taming Rectified Flow** | 提出 **RF‑Solver**（基于高阶泰勒展开的 ODE 求解器）提升 **Rectified‑Flow**（如 FLUX、OpenSora）逆向过程精度；随后 **RF‑Edit** 将逆向特征共享到编辑阶段，实现图像/视频编辑的结构保持。| 生成模型逆向与编辑 |
| **[42] Controlling Human Shape & Pose** | 使用 **SMPL** 参数化模型生成 **synthetic SURREAL** 数据，基于 **ControlNet** 微调；在 **classifier‑free guidance** 向量中分离合成条件，实现 **Domain‑Adaptation**，保持视觉保真度并提升姿态/形状多样性。| 文本‑图像扩散模型的人体姿态控制 |
| **[44] GANESH** | 第一次在 **Lensless Imaging**（无透镜）场景下实现 **NeRF**‑style **3D‑Novel‑View‑Synthesis** 与 **refinement**，无需每个场景单独训练，支持 **on‑the‑fly** 推理并可调节场景特定细化。| 3D 场景重建（镜头‑less） |
| **[52] MVSplat360** | 将 **3D Gaussian Splatting (3DGS)** 与 **Stable Video Diffusion (SVD)** 融合，稀疏视角下直接在 **SVD 潜空间** 注入几何特征，实现 **360°** 新视角视频合成，端到端可训练。| 稀疏视图 360° 视频合成 |
| **[53] StoryAgent** | 多代理框架（Story‑Design, Storyboard, Video‑Creation, Coordination, Evaluation），引入 **LoRA‑BE** 用于 **Image‑to‑Video** 的帧内时序一致性，提升定制化叙事视频中主角一致性。| 章节化、可定制视频生成 |
| **[54] DimensionX** | 通过 **ST‑Director** 学习 **空间‑时间 LoRA**，在单张图片上生成 **3D/4D 场景**（空间布局 + 时间演变），并用 **trajectory‑aware** 与 **identity‑preserving** 机制提升真实感。| 单图 3D/4D 场景生成 |
| **[63] SG‑I2V** | 零‑shot **Self‑Guided** 轨迹控制：在预训练 **image‑to‑video diffusion** 中直接抽取内部运动特征，无需微调或额外标注，实现即时对象/相机运动调控。| 图像到视频的可控生成 |
| **[71] SVDQuant** | **4‑bit** 端到端量化 **Diffusion** 模型，采用 **低秩分支 + SVD** 吸收激活/权重异常值，配合 **Nunchaku** 推理引擎融合 kernel，显著降低内存与延迟（FLUX‑1 12B 下降 3.5×，速度提升 3×）。| 大模型部署加速 |
| **[76] Run‑Length Tokenization (RLT)** | 在 **Video Transformers** 前置 **run‑length 编码**，将时间上重复的 patch 合并为单 token + 长度信息，实现 **30%** 训练时间加速与 **35%** 推理吞吐提升，几乎不损失精度。| 视频 Transformer 加速 |

**共性**：多数工作围绕 **“控制生成过程”**（姿态、风格、文字布局、视角、运动轨迹）展开，采用 **轻量微调 / 领域适配 / 结构化条件** 的思路，强调 **不破坏原有扩散模型的视觉保真**，并提供 **公开数据集/代码**，促进可复现性。

**细分亮点**：
- **HandCraft** 与 **MegaPortrait** 均为 **plug‑and‑play** 方案，只需提供掩码/深度或少量个人照片，即可在 **不重新训练** 主模型的前提下实现专业级图像编辑。
- **DomainGallery** 通过 **属性消除/解耦** 解决少样本微调的“属性泄露”，为 **Few‑Shot 风格迁移** 提供新范式。
- **RF‑Solver** 嵌入 **解析 ODE** 与 **高阶泰勒**，实现 **逆向精度提升**，对后续编辑任务提供更稳固的潜空间映射。
- **SVDQuant** 与 **RLT** 分别从 **模型量化** 与 **输入 token 结构** 两个层面优化 **计算成本**，为生成模型的大规模产业化铺路。

---

### 2️⃣ Vision‑Language (VL) 大模型、跨模态检索与去偏

| # | 论文 | 关键技术 | 任务 | 数据集/基准 | 贡献 |
|---|------|----------|------|------------|------|
| **[2] GazeGen** | **DFT Gaze**（281 K 参数）经 **知识蒸馏 + Adapter** 轻量化，实时眼动估计（Raspberry Pi 4），驱动 **视觉内容生成**（图像/视频）通过**视线定位**实现添加、删除、重定位、风格修改。| 视线驱动的交互式内容生成 | AEA、OpenEDS2020 | 首个将实时 gaze 与扩散生成结合的系统 |
| **[8] BendVLM** | **非线性、无微调** 的 **test‑time debiasing**，对每个输入动态学习 **非线性变换**，无需预知输入集合，适用于在线检索与文本‑图像生成。| VLM 嵌入去偏 | — | 克服传统“一刀切”线性去偏的局限 |
| **[9] Efficient single image non‑uniformity correction** | 视为 **1‑D flickering**，将 **movie‑deflickering** 算法直接作用于红外图像列/行，实现 **实时**、仅 **两次像素运算** 的非均匀性校正，无需标定图案。| 红外图像噪声抑制 | 实际红外图像 & 合成 | 轻量、无注册、无伪影的硬件无关方法 |
| **[10] FreeCap** | 单 **LiDAR + 移动摄像头**，**局部‑全局姿态对齐**（跨传感器匹配） + **可扩展粗细两阶段优化**，实现 **开放环境多人物运动捕捉**，在 **Human‑M3 / FreeMotion** 数据集上显著优于单模态。| 多摄像头/激光运动捕捉 | Human‑M3, FreeMotion | 完全免标定、可扩展的多人捕捉系统 |
| **[11] YOLO Benchmark for Bridge Inspection** | 对 **YOLOv5‑v8** 四代 **23 种** 轻量模型在 **COCO‑Bridge‑2021+** 上评测，挑选 **YOLOv8n、YOLOv7tiny、YOLOv6m、YOLOv6m6** 为 UAV 实时检测的最佳组合（mAP@50≈0.8‑0.87，推理 5‑39 ms）。| UAV‑桥梁细节检测 | COCO‑Bridge‑2021+ | 为实际 UAV 检测提供明确模型选型指南 |
| **[12] CFPNet** | **Direct‑Attention‑Based Propagation (DAPM)** + **Large‑Kernel‑Based Propagation (LKPM)**，实现 **ToF 深度** 从 **Zone 区域** 向 **外区** 的特征跨区传播；在 **ZJU‑L5** 上刷新 SOTA。| 轻量 ToF 深度完成 | ZJU‑L5 | 解决 ToF 小视场导致的深度外区缺失 |
| **[14] Pose2Trajectory** | 基于 **Transformer 编码‑解码**，输入 **人体关节点 + 球位置**，输出 **网球选手未来轨迹**（中心坐标序列），用于自动摄像机跟踪。| 运动员轨迹预测 | 自建网球姿态+轨迹数据集 | 在复杂物理任务中展示姿态信息对轨迹推断的价值 |
| **[15] FedDP** | **联邦学习 + 差分隐私**（噪声梯度）在 **HE‑WSI** 分割上实现 **跨机构协同**，Dice/Jaccard/Acc 下降 < 0.7% 的情况下保障数据隐私。| 病理图像分割 | 多机构 H&E WSI | 兼顾隐私与高分割性能的医疗协同学习 |
| **[18] LidaRefer** | **对象‑中心特征选择** + **Transformer 编码‑解码**，提出 **DiSCo** 监督策略建模 **目标‑上下文‑歧义对象** 的空间关系；通过 **伪标签** 自动获取非目标空间标注，在 **Talk2Car‑3D** 上实现 SOTA。| 户外 3D 视觉定位（语言指令） | Talk2Car‑3D | 首个显式学习 referential context 的 3D‑VG 框架 |
| **[19]
