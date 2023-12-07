# 2023-12-05 · cs.CV · Part 1/1

> 论文数：100 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑12‑05 Computer Vision (cs.CV) 当日研究动态报告  

**数据来源**：本报告基于当日 arXiv cs.CV 类别（共 100 篇）提供的标题与摘要，严格按照原文信息进行归纳、对比与解读，未进行任何捏造或超出摘要的推断。  

---

## 1. 热点方向概览  

| 方向 | 代表性论文 | 关键技术/创新点 |
|------|------------|----------------|
| **① 多模态与大语言模型（MLLM）在视觉任务中的增强** | 5 Lenna、20 Machine Vision Therapy、64 LLaVA‑Grounding、53 BenchLMM、41 MyPortrait、45 FG‑MDM | 引入语言推理、跨模态提示、任务统一的解码器，将 LLM 的世界知识与视觉特征结合，实现语义感知、推理检测、风格生成等。 |
| **② 生成式扩散模型的可定制化/模块化** | 4 Orthogonal Adaptation、84 Customization Assistant、21 GeNIe、69 Alchemist、68 AmbiGen、70 GauHuman、78 HHAvatar | 通过正交残差、无微调交互、噪声调节、属性控制或多视角一致性，实现大规模概念定制、材质编辑或姿态变化，兼顾可扩展性与高保真。 |
| **③ 多粒度/多模态感知在自动驾驶 & 交通场景** | 1 MGTR、10 HBD‑Net、38 车辆进出管理系统、92 ScAR、17 MDCNet、35 DeepPointMap | 结合 LiDAR、点云、语义特征、模块化目标检测等，在运动预测、桥梁/电池检测、车辆入口管理等任务上取得 SOTA。 |
| **④ 语义/实例分割与 SAM 的再利用** | 2 U‑SAM、8 SAM‑Assisted Remote‑Sensing, 93 AI‑SAM、19 Graph Information Bottleneck、24 Prompt2NeRF‑PIL | 将 SAM 生成的无语义蒙版转化为带类信息的分割，或通过图结构、对象/边界约束提升遥感/通用分割精度。 |
| **⑤ 视频生成、编辑与跨模态对齐** | 46 PMMTalk、47 BIVDiff、59 FACTOR、61 LivePhoto、63 Drag‑A‑Video、75 DreamVideo、100 DiffusionAtlas | 通过帧级扩散、混合逆向、控制提示、运动强度估计等，实现高保真、可控、时间一致的视频合成与编辑。 |
| **⑥ 3D 重建 / NeRF 与点云/高效表示** | 24 Prompt2NeRF‑PIL、29 DreaMo、44 C‑NERF、70 GauHuman、73 ReconFusion、95 HybridNeRF、81 ZeroReg | 引入轻量化 latent、视角‑条件化扩散、混合体素‑表面渲染、基于 2D 基础模型的 3D 对齐与配准，显著降低算力需求。 |
| **⑦ 监督/无监督/增量学习、数据效率** | 57 MIND、60 MoSA、23 FEAL、58 MPerceiver、37 Analyzing Diffusion Training、51 DIPR、90 Adaptive Multi‑step Refinement | 通过知识蒸馏、稀疏适配器、蒸馏‑对比学习、动量‑EMA 调整等手段，提高模型在少标签、跨域或增量场景下的性能。 |
| **⑧ 新基准与数据集** | 10 GLH‑Bridge、16 RetriBooru、17 X‑ray PBD、34 HOI‑Synth、52 Café、71 VisDiffBench、72 GPT4Point、66 MVHumanNet | 侧重大规模、跨模态或专用（桥梁、手‑对象交互、3D 人体、图像集合差异）标注，推动开放评测与方法对标。 |
| **⑨ 公平性、鲁棒性、偏见探讨** | 12 Inspecting Model Fairness、53 BenchLMM、65 Geography‑Agnostic Classification、77 Stable Diffusion Exposed、20 Machine Vision Therapy | 分析模型在地域、性别、噪声等维度的偏差，提出评估基准或利用 MLLM 进行“疗愈”。 |
| **⑩ 其它创新** | 68 AmbiGen、69 Alchemist、71 VisDiff、79 VRAP、30 Diffusion Noise Feature、31 Synchronization Is All You Need | 从文字艺术（Ambigram）到物理对抗、生成图像检测、跨模态时间同步等提供新思路。 |

---

## 2. 代表性工作细分

下面对每个主题进行 **共性概括 → 单篇亮点** 的结构化阐述，所有专有名词、数据集、模型名均保留原文英文。

### 2.1 多模态大语言模型（MLLM）驱动的视觉理解与推理  

**共性**：  
- 把 **LLM** 的语言推理能力与视觉特征融合，以提升视觉任务的语义深度。  
- 采用 **<DET>**、**<DET> token**、**prompt‑tuning**、**跨模态对齐** 等技巧实现视觉‑语言的双向交互。  
- 关注 **零标注/低标注** 场景，强调 **训练成本低、迁移代价小**。  

| 论文 | 核心贡献 | 方法特点 | 评估/数据 |
|------|----------|----------|-----------|
| **5 Lenna** | 在多模态大语言模型 (MLLM) 上加入 **<DET> token**，实现位置感知的 **ReasonDet** 检测任务。 | 通过在词表中加入无语义的定位 token，引导模型在语言指令中输出对应位置的检测框；只使用极少的标注即可完成训练。 | 在新构建的 **ReasonDet** 数据集上获得显著提升，训练成本极低。 |
| **20 Machine Vision Therapy** | 使用 **MLLM** 进行 **Denoising In‑Context Learning (DICL)**，自动纠正视觉模型的噪声预测。 | 通过估计 **class transition matrix**，构造含有正确与错误示例的指令，促使 MLLM 产生纠正后标签；无需人工标注。 | 在 **ImageNet、WILDS、DomainBed** 等 OOD 数据集上显著提升鲁棒性。 |
| **53 BenchLMM** | 构建 **BenchLMM** 基准测评 LMM 在 **艺术、传感器、应用** 三大风格转移下的鲁棒性。 | 发现跨风格性能下降、不同模型的风格适应性不一致；提出 **先预测风格再提示** 的训练‑免费提升方法。 | 对 **GPT‑4V、LLaVA** 等最新 LMM 进行系统评估。 |
| **64 LLaVA‑Grounding** | 结合 **分割模型** 与 **语言模型**，实现 **Grounded Visual Chat**（GVC）。 | 通过 **对象一致性约束** 将语义分割结果送入 LLM；提供 **Grounding‑Bench** 基准；实现统一的对话+定位能力。 | 在 **RefCOCO/+/g、Flickr30K‑Entities** 上保持 SOTA，且在 GVC 任务上超越其他 LMM。 |
| **41 MyPortrait** | 在 **talking‑face** 生成中加入 **形态先验 (morphable prior)** 与 **个体化先验**，实现 **定制化的音视频驱动人像**。 | 通过一段单视角视频提取个体化特征，结合 3DMM 空间实现高保真实时与离线版本。 | 在多项客观指标与主观评测中均超越现有方法。 |
| **45 FG‑MDM** | 通过 **ChatGPT** 细化文本描述，实现 **零样本人体动作生成**。 | 将粗糙描述分解为部位细粒度文本，再用 **Transformer‑based diffusion** 生成动作；提升跨分布生成能力。 | 在 **HumanML3D、KIT** 上显著优于基线。 |

**趋势解读**：MLLM 正从“语言生成→视觉推理”方向快速扩展到“任务解码→多模态对齐”，且对 **少标注、跨域、实时** 场景表现出强适应性。未来可能出现 **统一的多任务提示语言**（既能聊也能定位），并进一步结合 **视觉注意力解释** 提升透明度。

---

### 2.2 生成式扩散模型的可定制化 / 模块化  

**共性**：  
- 目标是 **单模型支持海量概念/属性**，避免为每个新概念单独微调。  
- 采用 **正交残差、噪声层级调节、属性控制向量** 等方式确保 **概念之间互不干扰**（正交或稀疏）。  
- 多数方法在 **推理阶段** 通过 **权重相加、噪声混合** 实现 **模块合并**，不增加额外计算。  

| 论文 | 关键技术 | 任务/场景 | 性能亮点 |
|------|----------|-----------|-----------|
| **4 Orthogonal Adaptation** | 通过在微调阶段强制 **残差权重正交**，便于后期 **模型叠加**（相加）而不产生冲突。 | **文本‑to‑image** 概念定制（单概念或多概念） | 在 **身份保持、无额外计算** 上显著优于现有基线。 |
| **84 Customization Assistant** | 使用 **大语言模型 + 扩散模型**，实现 **零微调** 的快速定制；交互方式从 **指令/文案** 扩展至 **聊天**。 | 任意概念的 **即时生成**（2‑5 秒） | 兼顾 **多模态交互** 与 **高质量输出**。 |
| **21 GeNIe / GeNIe‑Ada** | 将 **潜在扩散模型** 与 **源‑目标对照噪声调节** 相结合，生成 **hard‑negative** 样本；自适应噪声层级提升多样性。 | **Few‑shot / long‑tail** 场景下的数据增强 | 在 **few‑shot 分类** 与 **长尾分布** 上显著超越已有增强方法。 |
| **68 AmbiGen** | 将 **DeepFloyd IF**（大型视觉‑语言扩散）用于 **文字双向可辨认** 的 **Ambigram**（两视角文字）生成。 | 文本艺术设计 | 在 **单词准确率** 与 **编辑距离** 上分别提升 11.6% 与 41.9%。 |
| **69 Alchemist** | 使用 **scalar‑value + 指令** 控制 **材质属性**，并在 **合成渲染数据集** 上预训练后微调至真实图像。 | **材质编辑**（粗糙度、金属度等） | 能在 **真实图像** 中保持其它属性不变，实现 **NeRF‑style** 材质编辑。 |
| **70 GauHuman** | 将 **高斯点云** 与 **线性混合蒙皮 (LBS)** 结合，实现 **单视角视频 → 3D 人体** 的 **1‑2 分钟训练、实时渲染**。 | **单人视频 → 3D 人体** | 在 **ZJU_Mocap / MonoCap** 上保持 SOTA 精度且渲染至 189 FPS。 |
| **78 HHAvatar** | 通过 **3D Gaussian + MLP 变形场** 实现 **头部+动态头发** 的 **高保真渲染**（2K 分辨率）与 **表情/头发驱动**。 | **头部 avatar** 的快速生成与动画 | 对比其他稀疏视角方法，显著提升细节与实时性。 |

**趋势解读**：从 **单概念微调** 向 **正交/稀疏模块化** 迁移，目标是 **“一模型，多概念”** 的可扩展体系。未来可能出现 **“模块库”**（每个概念对应一个小残差块），通过 **加法或乘法** 在推理时动态组合，实现 **概念级别的即时生成**。

---

### 2.3 自动驾驶与交通场景感知  

| 论文 | 研究任务 | 核心技术 | 数据集/基准 | 主要成果 |
|------|----------|----------|--------------|----------|
| **1 MGTR** | **运动预测**（多类交通参与体） | **Multi‑Granular Transformer** 编码‑解码框架 + **LiDAR 语义特征**（离线特征提取器） | Waymo Open Motion Prediction Challenge 2023 | 在 Waymo leaderboard 首位（SOTA） |
| **10 HBD‑Net** | **桥梁检测**（大尺寸 VHR RSIs） | **Separate Detector‑based Feature Fusion (SDFF)** + **Shape‑Sensitive Sample Re‑weighting (SSRW)** | 新建 **GLH‑Bridge**（6 k 图像、59 k 桥）| 实现 OBB/HBB 统一基准，且在跨数据集上表现强鲁棒性 |
| **38 Vehicle Entrance & Parking** | 自动车辆入口/车位管理 | **YOLOv8n** 检测 + Tesseract‑OCR 车牌识别 + 人脸检测/识别 | 自建工业园区数据 | 端到端系统实现高效车牌、车体、人员关联，显著提升记录与安全 |
| **92 ScAR** | **LiDAR 目标检测** 的 **黑盒尺度对抗鲁棒性** | 基于 **模型感知 / 分布感知 / 盲攻击** 的三种 **Scaling** 攻击 + 对抗训练 | KITTI / Waymo / nuScenes | 在多个检测模型上提升鲁棒性，且攻击成功率在受限场景下仍保持高水平 |
| **17 MDCNet** | **电池内部极板端点检测**（X‑ray） | **多维协作网络**（线/计数预测 + 距离自适应掩码） | **X‑ray PBD**（1.5 k X‑ray图） | 超越传统角点检测、计数与小目标检测方案，提供强基线 |
| **35 DeepPointMap** | **LiDAR SLAM** 中的 **稀疏神经描述子** | 神经网络提取 **高表示性稀疏描述子**，支持 **多尺度定位**、**协同多机器人** | 多公开 LiDAR 数据集 | 在定位与回环检测上兼顾 **精度** 与 **记忆效率** |
|
