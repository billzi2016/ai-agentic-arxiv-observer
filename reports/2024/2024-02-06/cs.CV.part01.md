# 2024-02-06 · cs.CV · Part 1/1

> 论文数：55 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑02‑06 cs.CV 当日研究动态报告  

> **报告说明**  
> - 本报告全部基于 55 篇论文的标题与摘要撰写，未加入任何未在摘要中出现的推断或猜测。  
> - 所有专有名词、模型名称、数据集名称均保留原文英文（不翻译），并在首次出现时给出简要中文解释。  
> - 为方便非专业读者，报告在每个技术块后均提供“科普”说明，帮助理解核心贡献。  
> - 结构上先概括热点方向，再分别阐述每篇论文的核心贡献、方法特点、任务场景、实验对象或应用方向，最后归纳值得关注的趋势。

---

## 一、热点方向概览

| 方向 | 代表性论文（数量） | 关键技术/关键词 |
|------|-------------------|-----------------|
| **多尺度/多视角 3D 重建与检测** | GRASP、Ray Denoising、MoD‑SLAM、EscherNet、YOLOPoint、Rig3DGS、3Doodle、Controllable Diffusion Trajectory (CDT) | 图结构表示、深度感知负样本、NeRF‑based 单目 SLAM、扩散视图合成、关键点‑目标联合检测、3D 高斯 Splatting、3D 笔画抽象、条件扩散轨迹生成 |
| **Diffusion 模型的生成、量化与安全** | QuEST、Polyp‑DDPM、FoolSDEdit、ConsistI2V、EscherNet、CDT、FoolSDEdit、Adversarial Feature Similarity Learning (AFSL) | 低位量化、医学图像合成、属性对抗攻击、图像‑视频一致性、可扩展视角合成、可控轨迹采样、对抗鲁棒性 |
| **大模型（多模态/视觉语言）对齐与轻量化** | CAT‑SAM、VLM‑RLAIF、Vision Superalignment、MobileVLM V2、EVA‑CLIP‑18B、Low‑rank Attention Side‑Tuning (LAST)、CogCoM、MUT‑SAM、SM‑R‑VLM、MedPrompt | 条件调优、强化学习自反馈、弱‑强监督、移动端 VLM、参数高效微调、链式推理、自动提示学习 |
| **医学影像及报告自动化** | GRASP、Intensive Vision‑guided Network (IVGN)、Polyp‑DDPM、MedPrompt、SHMC‑Net、FoolSDEdit（安全考量） | 病理切片亚型、放射报告生成、息肉语义合成、弱监督提示、精子头形态分类 |
| **细粒度分割/检测新数据集与评估** | SISP、SHMC‑Net、Road Defect (多类) 、SHIELD、CorrelationQA、FID & SID 对比、SMART、DFRInst、SHIELD、SISP、TS‑A (CAD)、MDKNet | 船只实例分割、精子形态、道路缺陷、伪造/活体检测、视觉幻觉基准、能量‑基准域适配、跨域计数 |
| **对抗鲁棒性与迁移** | DeCoWA、FoolSDEdit、AttackNet、AFSL、Boosting 对抗转移、Last、DeCoWA | 形变约束、噪声/模糊攻击、活体检测、相似度学习、低秩注意力微调 |
| **理论分析与新算法** | Deep Frequency‑Aware Functional Maps、Elastic Feature Consolidation、Low‑rank Attention Side‑Tuning、Analysis of Deep Image Prior | 频率感知功能映射、增量学习特征巩固、参数高效微调、DIP 动态分析 |
| **基准、评价与综述** | Review of FID & SID、Road Surface Defect Survey、Privacy Leakage Survey、Face Detection Review、Multimodal Rationales for VQA、Human‑vs‑AI pose study | 评价指标、综述分析、数据集整理、可解释性 |

> **整体趋势**：  
> 1. **解释性+结构化**（如 GRASP、Rig3DGS、SMART）正与 **轻量化**（LAST、MobileVLM V2）并行发展。  
> 2. **扩散模型**已经从纯生成转向 **可控合成、低位量化、对抗安全** 多维度应用。  
> 3. **多模态大模型**的对齐方式从 **监督微调 → 强化学习自反馈 → 弱监督提示** 逐步演进，且 **规模与效率**（EVA‑CLIP‑18B vs MobileVLM）成为核心竞争点。  
> 4. **细粒度/跨域数据集**（SISP、Road Defect、CorrelationQA）继续推动 **domain‑bias** 与 **鲁棒性** 研究。  

下面分块展开，每篇论文的核心贡献与细节均给出。

---

## 二、细分技术块详细解读

### 1. 多尺度/多视角 3D 视觉与重建

| 编号 | 论文 | 核心贡献 & 方法亮点 | 任务/数据集 | 科普说明 |
|------|------|------------------|------------|----------|
| **[1]** | **GRASP: GRAph‑Structured Pyramidal Whole Slide Image Representation** | 提出 **轻量级图结构多尺度框架**，利用 **收敛式节点聚合** 取代传统池化，实现对 WSIs（巨像素病理切片）不同放大倍率的动态选择。模型在 **balanced accuracy** 上显著超越 SOTA，且参数量更少。提供 **可解释性分析**（经两位病理学家验证）。 | 病理切片癌症亚型分类（MIL 场景），使用多种 backbone 特征。 | 将大幅面病理图像抽象为层级图，像医生在观察不同放大倍率时“跳转”视角，模型也学会在图上动态“查询”。 |
| **[3]** | **Ray Denoising: Depth‑aware Hard Negative Sampling for Multi‑view 3D Object Detection** | 在多视角 3D 检测的 **DETR‑style** 框架前端加入 **硬负样本采样**：沿相机射线构造难分的负例，迫使网络学习 **深度感知特征**。插件式、几乎不增加推理开销。 | NuScenes、Argoverse 2 多视图 3D 检测基准。 | 想象在摄像头视野里放置“干扰点”，模型必须辨别真实目标和“伪装”点，从而更会估计深度。 |
| **[19]** | **MoD‑SLAM: Monocular Dense Mapping for Unbounded 3D Scene Reconstruction** | 首个 **单目 NeRF‑based** 实时密集映射系统，使用 **Gaussian‑based 无界场景表示** 与 **深度先验监督**，显著提升 **3D 重建** 与 **相机位姿** 精度（分别提升 30% / 15%）。 | 标准单目 SLAM 数据集（如 TUM、EuRoC）。 | 传统 SLAM 只能在“有边界”的小房间工作，MoD‑SLAM 通过高斯无界表示把视野扩展到城市级别的大场景。 |
| **[30]** | **EscherNet: A Generative Model for Scalable View Synthesis** | 基于 **条件扩散模型** 的 **多视图合成**，引入 **相机位置编码** 与 **统一的 3D 表示**；一次训练即可 **生成 100+ 目标视角**，实现 **零样本新视角合成** 与 **单/多图 3D 重建** 的统一框架。 | 多视图合成基准（如 **DTU、LLFF**）。 | 把多个相机的图片喂给扩散模型，模型内部学会隐式 3D 结构，能一次性输出任意数量的视角，类似“一键渲染”。 |
| **[35]** | **YOLOPoint Joint Keypoint and Object Detection** | 将 **YOLOv5** 与 **SuperPoint** 融合为 **单网络**（共享 backbone），实现 **关键点 + 目标** 同时检测，兼容 **实时** 要求。 | HPatches、KITTI 基准。 | 在自动驾驶等场景，车辆既需要检测行人（目标）又要估计关键点（姿态），YOLOPoint 一次前向即可完成。 |
| **[11]** | **Rig3DGS: Creating Controllable Portraits from Casual Monocular Videos** | 基于 **3D Gaussian Splatting (3DGS)**，加入 **3D Morphable Model** 先验的 **可学习变形**，实现 **头部姿态、表情、视点** 的精准控制。训练高效，适用于 AR/VR 头像生成。 | 手机单目视频 → 3D 人像。 | 类似把普通手机拍摄的短视频“变形”为全 3D 角色，用户可以随时调动表情和视角。 |
| **[6]** | **3Doodle: Compact Abstraction of Objects with 3D Strokes** | 将 **3D B‑样条** 与 **超二次曲面轮廓** 组合，直接优化 **稀疏 3D 笔画**，生成 **视角一致的抽象素描**。对比现有草图生成方法，保留更丰富的结构信息。 | 多视图对象图像（未指明具体数据集）。 | 把三维物体抽象为几根“笔画”，既能保留形状，又可随视角投影为 2D 速写。 |
| **[34]** | **Controllable Diverse Sampling for Diffusion Based Motion Behavior Forecasting** | 将 **Transformer‑conditioned 扩散模型** 与 **行为 token**、**终点 token** 结合，生成 **多模态、场景一致** 的交通轨迹（CDT）。通过行为 token 控制“直行/左转/右转”。 | Argoverse 2 轨迹预测基准。 | 类似在生成电影里汽车行驶路径时，让模型可以主动“选择”不同驾驶动作，保持多样性且不违背道路规则。 |

**技术趋势解读**  
- **层级/图结构**（GRASP）与 **神经辐射场**（MoD‑SLAM、EscherNet）正成为对 **多尺度** 与 **无界场景** 的主流建模手段。  
- **硬负样本采样**（Ray Denoising）与 **深度先验** 成为提升多视图检测精度的关键技巧。  
- **扩散模型** 逐渐从“生成图片”转向 **多视角、姿态控制、轨迹预测** 的跨模态生成任务。  
- **实时性**（YOLOPoint、Rig3DGS）与 **轻量化**（共享 backbone、3DGS）并行，满足移动端与 AR/VR 场景需求。

---

### 2. Diffusion 模型的生成、量化与安全

| 编号 | 论文 | 核心贡献 | 关键技术 | 任务/数据集 | 科普 |
|------|------|----------|----------|------------|------|
| **[5]** | **QuEST: Low‑bit Diffusion Model Quantization via Efficient Selective Finetuning** | 通过 **权重微调** 调整 **不平衡激活分布**，实现 **低位（4‑bit、3‑bit）** 扩散模型量化；区分 **保留时序信息层** 与 **对位宽敏感层**，进行 **局部/全局监督微调**。在三项高分辨率图像生成任务上取得 SOTA。 | 量化感知微调、层级选择 | 高分辨率图像生成（未指明具体数据集） | 将“高质量生成”模型压缩到手机可运行的大小，需要先把激活“压平”，再微调关键层。 |
| **[38]** | **Polyp‑DDPM: Diffusion‑Based Semantic Polyp Synthesis for Enhanced Segmentation** | 基于 **mask‑conditioned DDPM** 生成胃肠道息肉图像，以 **高质量合成** 的方式扩充数据集；在 **FID=78.47**（优于 83.79）和 **IoU=0.7156**（优于 0.6694）上领先。 | 条件扩散、医学图像合成 | 胃肠道息肉分割（公开数据） | 通过让扩散模型先看到息肉的二值掩码，再“填充”真实感图像，帮助分割模型在数据稀缺时仍能学习。 |
| **[24]** | **FoolSDEdit: Deceptively Steering Your Edits Towards Targeted Attribute‑aware Distribution** | 对 **SDEdit**（扩散编辑）进行 **属性‑导向对抗攻击**（TAGA），通过 **曝光 + 运动模糊** 的自然噪声联合优化，使生成图像的 **属性分布**（如性别）符合攻击者指定。提出 **SuperPert** 图结构搜索最优噪声执行策略。 | 对抗噪声、属性感知目标函数、NAS‑style 组合 | 两个通用图像数据集 | 类似在用户画草图后，攻击者偷偷在草图上加入光照/运动模糊，让扩散模型误生成“男性”而非“女性”。 |
| **[50]** | **ConsistI2V: Enhancing Visual Consistency for Image‑to‑Video Generation** | 两大技术：① **Spatiotemporal attention** 对第一帧进行全局约束；② **低频噪声初始化** 保持布局一致性。提出 **I2V‑Bench** 基准。显著提升 **视觉一致性**（人类评价以及自动指标）。 | 扩散、时空注意、低频噪声 | 图像‑到‑视频合成（自建基准） | 把一张图片变成视频时，最怕画面“抖动”。作者让模型在每一步都“记住”首帧的像素结构，确保人物、场景不随时间漂移。 |
| **[30]** | **EscherNet**（同上） | **可扩展视角合成** 通过 **条件扩散** 与 **相机位置编码**，一次训练即可在 **单卡** 生成 **100+** 视角，兼容 **零样本新视角** 与 **单/多图 3D 重建**。 | 条件扩散、相机编码 | 多视点合成基准 | 让模型在学习少量视角后，能够对未见视角进行渲染，就像“随手绘” 3D 物体。 |
| **[34]** | **Controllable Diffusion Trajectory (CDT)**（同上） | 将 **行为 token** 注入 **Transformer‑conditioned 扩散模型**，并加入 **终点 token**，实现 **行为多样性** 与 **场景约束** 的轨迹预测。 | 条件扩散、行为 token、Transformer | Argoverse 2 轨迹预测 | 把行人/车辆的“意图”编码成离散 token，送入扩散模型，让它在生成轨迹时主动选“左转”“右转
