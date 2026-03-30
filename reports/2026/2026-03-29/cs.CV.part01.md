# 2026-03-29 · cs.CV · Part 1/1

> 论文数：65 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑03‑29 cs.CV 研究动态报告  
**共 65 篇论文**（按主题聚类，兼顾每篇核心贡献、方法亮点、实验对象及应用场景），并在每个子领域给出 **热点概览**、**代表性工作** 与 **趋势解读**。报告面向 **计算机视觉** 研究者与 **跨学科** 读者，尽可能使用通俗语言解释技术要点，所有专有名词、模型与数据集名称保持原文英文不翻译，严格依据摘要撰写，禁止杜撰。

---

## Ⅰ 热点概览（本日主要科研趋势）

| 方向 | 关键技术/模型 | 代表性论文 | 研究动机/价值 |
|------|---------------|------------|----------------|
| **自监督 3D 重建 & 逆渲染** | 3D Gaussian Splatting、共享 Transformer、深度‑基 Gaussian 表达 | NAS3R、SGS‑Intrinsic、GS3LAM、MV‑RoMa、RINO、RHO | 通过 **无标注** 或 **稀疏视角** 数据实现高质量几何、材质、光照分离，降低对昂贵的相机标定与大规模 3D 数据的依赖。 |
| **多模态大语言模型（MLLM）与视觉‑语言对齐** | GRPO、Group‑Relative Policy Optimisation、Transformer‑级跨模态对齐、事件流融合、结构化观察语言 | Difference Feedback、Learning to Focus & Precise Cropping、Chat‑Scene++、Event‑MLLM、SOL‑Nav、STRIDE、SAGE、LVRPO | 解决 **多步推理稀疏奖励**、**细粒度视觉定位**、**极端光照**、**长视频流** 等瓶颈，使 LLM 能在视觉任务中实现更可靠、可解释的过程对齐。 |
| **跨模态基础模型与数据规模** | 大规模公开医学/农业/遥感数据集、元数据驱动融合、物理先验图谱 | Project Imaging‑X、SPROUT、Transferring Physical Priors、OpenDPR、Demo‑Pose、RAP、A Metadata‑Driven Fusion Paradigm (MDFP) | 梳理 **数据碎片化**、**器官/模态分布不均** 的现状，提出 **数据融合** 与 **统一表征** 方案，为下一代 “Foundation Model” 提供更丰富的训练基座。 |
| **低功耗/事件感知视觉** | 全脉冲神经网络（SNN）+ RGB、事件‑RGB 融合、空间正交滤波、轻量化时空交互模块 | STATrack、E‑TIDE、Event‑MLLM、SOR‑Track、BINO、E‑TIDE、E‑TIDE、RHO‑、StatTrack、OPRO | 在 **能源受限**（UAV、嵌入式、边缘）场景下，以 **事件流或脉冲计算** 替代传统帧‑级卷积，显著降低功耗但保持或提升精度。 |
| **开放词汇 / 零样本检测与分割** | VLM‑驱动的跨模态检索、像素级注意力消解、视觉‑语言对齐、跨视角几何对齐 | SL‑HOI、PICA、OpenDPR、PANDORA、YOEO、R‑PANDORA、Open‑DPR‑W、RINO、RHO、MARGINAL | 将 **文本嵌入** 作为类标签，引入 **跨域不变对齐**、**视觉原型检索**、**注意力消解**，实现对 **未知类别/变化** 的鲁棒检测与去除。 |
| **可控生成、扩散调控与水印/擦除** | Token‑Offsets、空间‑时间扰动、控制网关、无提示零‑样本删除、Diffusion‑Guided 原型检索 | TokenDial、OmniColor、Gated Condition Injection、PANDORA、YOEO、ICM、Composer、Poppy、SAGE、Attention‑ICM | 通过 **显式属性向量**、**多模态约束**、**梯度引导** 等手段，实现 **细致、连续的属性控制** 与 **去除/防篡改**，并提升 **生成内容的可信度**。 |
| **强化学习 + 交互式推理** | 差分反馈、信息缺口、结构化经验库、可验证奖励、工具调用策略 | Difference Feedback、Learning to Focus & Precise Cropping、TIR‑Agent、Wan‑R1、MuSEAgent、Synergizing Exemplars, Self‑Refined Experience | 通过 **过程级监督**、**自适应奖励**、**经验回放**，提升 **多步骤视觉‑语言推理**、**图像恢复**、**视频规划** 的稳定性与样本效率。 |
| **高效推理 / Token‑Pruning** | R\'enyi Entropy‑导出重要度、曲率感知视频裁剪、非边缘稀疏化 | V‑CAST、R\'enyi Entropy、Amped、SAGE | 在 **大模型长序列** 场景下，用 **信息熵/曲率** 预测保留关键 token，显著削减显存与时延而几乎不损失性能。 |
| **任务‑特化的视觉系统** | 车流计数、姿态估计、地理定位、火焰层析、光谱‑物理一致性、草图‑动画等 | COVID‑Travel‑Demand（车计数）、Demo‑Pose、RHO、Flame‑Tomography、PriorSeg、Poppy、MoViD、V‑CAST | 将 **计算机视觉** 与 **遥感、医学、工业** 场景深度耦合，提供 **端到端** 解决方案。 |

> **整体趋势**：2026 年 CS.CV 研究强调 **“少标注/自监督”**、**“跨模态统一表征”** 与 **“低功耗边缘部署”**。从 3D 重建到视频理解，再到生成模型的可控性，几乎全部围绕 **“让模型在更少的监督、更多的模态、更加真实的硬件环境中可靠运行”** 展开。

---

## Ⅱ 分领域详细报告

### 2.1 自监督 3D 重建与逆渲染  
| 论文 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|----------|----------|-----------|
| **NAS3R** (From None to All) | 第一次 **全自监督** 前馈框架，可同时学习 **3D Gaussians** 表示与相机姿态，**无需任何标注或预训练先验**。 | 将 **重建** 与 **相机预测** 融入同一 **Transformer** 主干，使用 **masked attention** 稳定训练；采用 **深度‑基 Gaussian** 形式防止数值不稳定。 | 在公开 3D 重建基准上实现 **首屈一指** 的自监督性能，可直接迁移到已有监督模型。 |
| **SGS‑Intrinsic** (Semantic‑Invariant Gaussian Splatting) | 稀疏视角下的 **室内逆渲染**，不仅恢复几何，还实现 **材质‑光照分离**。 | 构造 **语义‑几何一致的 Gaussian 语义场**，结合 **混合光照模型** 与 **材质先验**，并加入 **去阴影约束** 抑制阴影对材质的干扰。 | 在多个室内数据集上对比传统 3DGS‑based 方法，提升 **几何保真度** 与 **材质恢复质量**。 |
| **GS3LAM** (Gaussian Semantic Splatting SLAM) | 首个 **实时** 利用 3D Gaussian Splatting 进行 **语义 SLAM** 的系统。 | 建立 **Semantic Gaussian Field**，在 **相机位姿** 与 **语义高斯** 之间做多模态误差约束；引入 **Depth‑adaptive Scale Regularization** 与 **随机抽样关键帧映射** 防止遗忘。 | 在 SLAM 基准上实现 **更高跟踪鲁棒性** 与 **更细致的语义地图**，且满足实时要求。 |
| **MV‑RoMa** (Multi‑View Track Reconstruction) | 通过 **多视图稠密匹配** 替代传统两两匹配，显著提升 **SfM** 的轨迹质量与 3D 稠密度。 | 采用 **多视图编码器**（利用先前配对结果作几何先验）与 **像素级注意力** 的 **匹配细化器**；后处理将一致匹配转化为 **高质量 SfM Track**。 | 在多套基准上产生 **更稠密、更精确** 的 3D 重建，显著优于现有稀疏/稠密匹配方法。 |
| **RINO** (Rotation‑Invariant Non‑Rigid Correspondences) | **无监督**、**旋转不变** 的 3D 形状稠密对应框架，兼容 **刚性/非刚性**、**部分缺失** 与 **非流形** 输入。 | 引入 **RINONet**，将 **SO(3) 向量不变学习** 与 **复数功能映射** 融合，实现 **端到端** 特征抽取，无需预对齐或手工描述子。 | 在多种非刚性匹配基准（任意姿态、噪声、局部缺失）上创下 **前所未有** 的精度。 |
| **RHO** (Robust Holistic OSM‑Based Metric Cross‑View Geo‑Localization) | 将 **全景图** 与 **OpenStreetMap** 融合，实现 **3‑DoF**（位置+朝向）跨视角定位。 | 两分支 **Pin‑Pan** 结构；提出 **SUM（Split‑Undistort‑Merge）** 处理全景畸变；**POF（Position‑Orientation Fusion）** 提升定位精度。 | 在新建的 **CV‑RHO** 大规模基准（2.7 M 图像）上比最先进方法提升 **≈20%**。 |
| **RINO**（
