# 2023-05-24 · cs.CV · Part 1/1

> 论文数：96 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 📅 2023‑05‑24 计算机视觉（cs.CV）每日研究动态报告  
**共计 96 篇论文**（第 1/1 部分），本文把同类工作进行归类、概括共性，并逐篇指出亮点与创新点。所有专有名词、模型、数据集均保留原始英文形式，力求信息完整、可读性强，兼顾非专业读者的科普需求。

---

## Ⅰ. 研究热点概览

| 热点方向 | 关键技术/模型 | 代表性工作（本文中） | 主要应用/任务 |
|----------|----------------|----------------------|---------------|
| **多模态视觉‑语言** | 文本‑图像生成、视觉‑语言推理、视觉‑语言指令微调 | Vision + Language Applications: A Survey、BLIP‑Diffusion、IdealGPT、LayoutGPT、MultiFusion、Alt‑Text with Context、NuScenes‑QA 等 | 文本到图像、图文检索、跨模态问答、文档/社交媒体图像辅助、自动驾驶多模态问答 |
| **大规模/标签高效学习** | 数据融合、弱/自监督、标签高效方法 | FaceFusion、Label‑Efficient Learning in Agriculture、Collaborative Auto‑encoding for BIQA、SUVR、Weakly Supervised Vision‑and‑Language Pre‑training (RELIT) | 人脸识别、农业智能、图像质量评估、无监督表征学习 |
| **3D/几何感知 & NeRF 系列** | Neural Object Volumes、Dynamic NeRF、OD‑NeRF、Deceptive‑NeRF/3DGS、InNeRF360 等 | NOVUM、OD‑NeRF、InNeRF360、Deceptive‑NeRF/3DGS、UniINR、Dynamic‑Static Fusion (DynStaF) | 3D 目标分类、动态场景合成、稀疏视角重建、滚动快门校正、全景 NeRF 编辑 |
| **视频超分辨率 & 专用场景** | 真实噪声建模、去模糊、双分支网络 | NegVSR、EgoVSR、Video‑LQ / FLIR experiments、NegVSR‑augmented negatives、TD‑VSR等 | 真实世界视频 SR、头戴式（egocentric）视频提升 |
| **模型压缩、加速与高效推理** | 二值化 ViT、子空间搜索、Token 重要性预测、双流感知 | BinaryViT、OLSS、Predicting Token Impact、Dual‑Path Transformer (DualFormer)、DualPath Transformer、BinaryViT、BinaryViT、BinaryViT、BinaryViT | 边缘设备部署、实时检测、轻量化 ViT、快速 VSR |
| **鲁棒性/安全（对抗、防御）** | 硬负样本增强、对抗传输、鲁棒蒸馏 | HARD、Robust Diffusion Classifier (RDC)、Introducing Competition (CFM) | 对抗样本可迁移性、模型稳健性、知识蒸馏改进 |
| **自监督/无监督大规模学习** | Masked Image Modeling、搜索‑基无监督、跨分辨率遥感、Unbalanced OT 生成 | Delving Deeper into Data Scaling in MIM、SUVR、T1 (DPF scaling)、Unbalanced OT (UOTM) | 大模型预训练、跨尺度遥感变化检测、生成模型稳定性 |
| **专业领域应用** | 医疗姿态评估、ACL 损伤预测、甲状腺/烧伤检测、低光压缩、光极化感知等 | ACL Risk Assessment (OpenPose+LESS)、Alt‑Text with Context、Polarimetric Imaging for Perception、Thinking Twice (Thyroid US), Burn severity (BAM) 等 | 运动医学、社交媒体可访问性、自动驾驶感知、医学图像诊断 |
| **合成数据 / 数据增强** | 学习对象放置分布、Diffusion‑Inversion、Deceptive‑NeRF、Synthetic negative set、Cross‑modal UI‑to‑Code | Realistically distributing object placements, Diffusion Inversion, Deceptive‑NeRF/3DGS, Synthetic negative for anomaly detection | 训练数据质量提升、少样本图像分类、稀疏视图 3D 重建 |
| **新任务/benchmark** | 视觉‑语言 VQA 细粒度度量、多模态 VQA、文档布局、跨尺度遥感变化检测 | Measuring Faithful and Plausible Visual Grounding, NuScenes‑QA, ICDAR‑2023 Layout Segmentation, Continuous Cross‑resolution RS Change Detection, GAMUS、GAMUS等 | VQA 可解释性、自动驾驶多模态问答、文档结构解析、遥感跨分辨率监测 |

> **总体趋势**：  
> 1. **多模态统一模型** 越来越强调「一次训练、跨多模态」(e.g., Diffusion‑Blender、MultiFusion、BLIP‑Diffusion)。  
> 2. **大模型的效率化** 成为核心：从二值化 ViT、子空间加速到只在关键 token 上做筛选，都在压缩计算成本。  
> 3. **真实噪声/真实场景建模**（NegVSR、EgoVSR、Realistic Object Placement）取代传统合成噪声；  
> 4. **自监督/无监督** 方法正从「去标签」向「更高阶的分布建模」演进（UOT、DPF、MIM scaling）。  
> 5. **可解释性与安全** 获得持续关注：FPVG、HARD、RDC 等在衡量模型可信度与对抗鲁棒性上提出新评估/防御手段。  

下面按方向展开，逐篇阐述贡献、方法要点、使用的数据集/任务及亮点。

---

## Ⅱ. 详细技术拆解

### 1️⃣ 多模态视觉‑语言（Vision‑Language）  
| # | 题目 & 核心贡献 | 方法要点 | 任务/数据集 | 亮点 |
|---|----------------|-----------|--------------|------|
| **[1] Vision + Language Applications: A Survey** | 系统化梳理文本‑图像生成、跨模态应用并提供 Github 资源库 <https://github.com/Yutong-Zhou-cv/Awesome-Text-to-Image> | 综述多模态研究轨迹，涵盖文本、视觉、音频等 | 综述类 | 为后续工作提供统一资源索引 |
| **[15] BLIP‑Diffusion** | 通过 **BLIP‑2** 预训练的多模态编码器为扩散模型提供 **subject representation**，实现 **zero‑shot** 与 **20×加速** 的定制化生成 | 1) 先预训练视觉‑语言对齐编码器；2) 设计 subject‑representation 学习任务；3) 与 ControlNet、Prompt‑to‑Prompt 兼容 | 文本‑图像生成、主题微调 | 省去长时间微调，兼容多种控制方式 |
| **[46] IdealGPT** | 采用 LLM 生成子问题 → VLM 回答子问题 → LLM 再次推理，形成 **迭代分解** 的零样本 VL 推理框架 | 1) LLM 用于子问题生成；2) VLM（如 CLIP‑VLM）提供子答案；3) LLM 进行最终推理与置信度判断 | VCR、SNLI‑VE 等视觉推理基准 | 递归式多模态分解显著超越 GPT‑4‑类模型 |
| **[24] Alt‑Text with Context** | 针对 Twitter 图像，利用 **tweet 文本** 与 **图像** 双模态生成 alt‑text，超过 2× BLEU@4 提升 | 1) 多模态 Encoder‑Decoder；2) 结合 tweet 上下文信息；3) 建立 371k 图文‑alt 数据集 | 社交媒体图像可访问性 | 证明上下文文本对 alt‑text 生成的重要性 |
| **[84] LayoutGPT** | 让 LLM 在 **style‑sheet** 语言中生成布局，从文本自动规划 2D/3D 可视布局，随后交给图像生成模型 | 1) 在 LLM 中加入 visual planning 示范；2) 多模态布局生成；3) 与 downstream diffusion 组合 | 文本到图像、3D 场景布局 | 在保持自然语言交互的同时，实现数值/空间关系的精准布局 |
| **[74] MultiFusion** | 通过 **预训练模型对齐** 实现 **多语言、多模态** 的图像生成，避免从头训练 | 1) 对齐各 modality 的特征空间；2) 多语言文字、音频、草图等任意组合 | 复杂概念的文本‑图像生成 | 只用单模态数据即可实现多模态输入 |
| **[77] Visual Programming for Text‑to‑Image Generation (VPGen/VPEval)** | 采用 LLM 进行 **step‑by‑step** 生成（对象‑数量‑布局‑图像），并提供基于视觉模块的可解释评估 | 1) 用 LM 生成对象/布局指令；2) 通过图像模块执行；3) 可解释评估 (VPEval) 结合多模块 | 细粒度 T2I 控制 | 通过“视觉编程”提升可解释性与生成可控性 |
| **[63] DiffBlender** | 将 **结构、布局、属性** 三类条件统一为统一的 **multimodal diffusion**，无需改动预训练权重 | 只微调少量新组件，保持原 diffusion 强大生成能力 | 多模态 T2I，支持布局/属性控制 | 实现“一模型多模态”，提升跨模态生成一致性 |
| **[68] Realistically distributing object placements** | 研究 **synthetic data 中对象放置分布** 对 3D 车辆检测的影响，实验在 CARLA → KITTI，显著提升检测精度 | 保持其它合成要素不变，仅调节 **object placement sampler** | 目标检测（3D） | 强调合成数据“分布匹配”比单纯逼真度更关键 |
| **[70] Delving Deeper into Data Scaling in MIM** | 在 **Coyo‑700M** 大规模网络图像上系统性评估 **MAE** 等 MIM 方法随数据规模的表现 | 1) 构造 0.5M‑100M 多规模子集；2) 评估重建目标、下游任务 | 大规模自监督 | 揭示 MIM 在“数据更大”时的 **capacity‑limited** 行为 |
| **[83] A Neural Space‑Time Representation for Text‑to‑Image Personalization** | 提出 **时空‑条件** 表示（time×layer）并用 **小型神经映射器** 存储概念，实现高效、可编辑的个性化 | 1) 将概念分解为多个 time‑space 向量；2) 用神经网络映射压缩表示；3) 文本 bypass 提升收敛 | 主题个人化（DreamBooth 替代） | 参数极少、可控制概念重要度 |
| **[54] Unpaired Image‑to‑Image Translation via Neural Schrödinger Bridge** | 将 **Schrödinger Bridge (SB)** 视作一系列 **adversarial learning**，实现高分辨率 **unpaired I2I** | 1) 通过 SB 学习任意分布间的 SDE；2) 引入判别器与正则化 | Unpaired 图像翻译（如风格迁移） | 首次在 **高分辨率** 场景使用 SB，突破传统 diffusion 对高分辨率的限制 |
| **[52] UniINR** | **Unified Rolling‑shutter correction、去模糊、帧插值**，采用 **空间‑时间隐式神经表征 (STE → STR)** | 1) 将 RS‑blur + 事件数据映射到同一隐式表征；2) 通过小模型（0.38M）实现 31× 插值 | 滚动快门视频、事件相机 | 轻量化多任务统一框架，首次把事件相机纳入 RS 校正管线 |
| **[49] Transferring Visual Attributes from Natural Language to Verified Image Generation** | 将 **自然语言描述** 转化为 **视觉提示**，生成后用 **VQA** 检验一致性，实现 **+11%** 生成可信度提升 | 1) 把 NL → visual prompt；2) T2I；3) VQA 验证 | 复杂自然语言（含非视觉信息） | 通过**后置验证**提升 T2I 的一致性 |
| **[53] Audio‑Visual Dataset and Method for Anomaly Detection in Traffic Videos** | 首个 **音视频** 交通异常检测数据集 **MAVAD**，提出 **AVACA** 跨模态交叉注意力网络 | 视觉 + 音频特征交叉注意；评估 **图像匿名化** 对性能的影响 | 交通异常检测 | 音频信息提升 5.2% 检测，证明多模态在安全监控中的价值 |
| **[30] NuScenes‑QA** | 首个针对 **自动驾驶** 场景的 **VQA** 基准，涵盖 **图像+点云** 多模态、连续帧、多样化问答模板 | 1) 结合 3D 检测标注构造 Scene Graph；2) 自动生成 34k 场景、460k Q‑A 对 | 自动驾驶 VQA | 促进多模态、时序 VQA 研究，以真实驾驶数据为基础 |
| **[25] Polarimetric Imaging for Perception** | 提出 **RGB‑Polarimetric** 传感器，对 **单目深度估计** 与 **自由空间检测** 在中午光照下均有 **显著提升** | 在同一网络上轻度改动即可使用极化信息 | 自动驾驶感知 | 把 **光极化** 这一传统物理属性纳入深度学习感知管线 |
| **[41] DC‑Net (Divide‑and‑Conquer for Salient Object Detection)** | 两条分支（边缘、位置）并行学习，使用 **两层 Residual nested‑ASPP** 提高多尺度特征捕获 | 并行子任务 + **Parallel Acceleration** 达 60/55 FPS | 显著目标检测 | 将 **分治** 思想引入 SOD，提高效率与精度 |
| **[12] EgoVSR** | 关注 **头戴/第一视角** 视频，设计 **Dual Branch Deblur Net (DB²Net)** 与 **blur mask** 引导去模糊 | 1) 生成模糊 mask + 对应 loss；2) 额外 **MaskNet** 预测 mask；3) 线上模糊合成 | 头戴式视频 SR | 第一次专为 **ego‑motion blur** 设计 VSR，显著超越通用 VSR 基线 |
| **[14] Leveraging Future Relationship Reasoning for Vehicle Trajectory Prediction** | 使用 **lane‑level waypoint occupancy** 概率推断未来交互，引入 **stochastic future relationship** 分布 | 预测 lane‑occupancy → 计算相邻 lane 通过概率 → 交互分布学习 | 车辆轨迹预测（nuScenes、Argoverse） | 通过 **未来交互概率** 打破 deterministic 轨迹预测的瓶颈 |
| **[13] Streaming Object Detection on Fisheye Cameras for Automatic Parking** | 双流感知模块预测 **未来帧**，采用 **rotate bounding box** 与 **periodic angle loss** 解决鱼眼畸变 | 1) 动态/静态两路；2) 新的
