# 2024-01-26 · cs.CV · Part 1/1

> 论文数：43 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑01‑26 cs.CV 论文日常研究动态报告**  
（共 43 篇论文，全文基于摘要内容撰写，未做任何捏造或推断）

---

## 一、热点方向概览

| 序号 | 方向 | 涉及论文（摘要中出现） |
|------|------|-----------------------|
| 1 | **跨模态与源‑自由迁移（Domain Adaptation / Prompt‑based Transfer）** | CNG‑SFDA【2】、SSR（SAM 正则）【7】、PL‑FSCIL（Prompt‑Learning）【20】、Memory‑Inspired Temporal Prompt (MITP)【25】、VJT（Video Transformer）【15】、GeoDecoder（多模态地图）【37】 |
| 2 | **视频质量提升、超分辨率与联合恢复** | 超高效 ARSR【4】、B2BDet（YOLO + Super‑Resolution）【5】、VJT（去模糊、低光、去噪）【15】、Masked‑Pre‑train‑then‑Iterative‑fill（MPI）零‑shot去噪【30】 |
| 3 | **持续/终身学习与关系推理** | Lifelong Scene Graph Generation (LSGG)【3】、PL‑FSCIL【20】、MITP【25】 |
| 4 | **三维重建 & 新视图合成（NeRF 及其变体）** | Du‑NeRF【11】、Learning Neural Radiance Fields of Forest Structure【32】、NeRF‑based 视频/图像合成（Survey）【9】 |
| 5 | **细粒度检测与环境感知** | 食材多标签识别【1】、航空小目标检测 B2BDet【5】、街道塑料垃圾检测 pLitterStreet【10】、厨房食物残渣分割【39】、番茄成熟度分类【34】 |
| 6 | **对抗鲁棒性、隐私与安全** | AFD（特征解耦）【8】、Deep Variational Privacy Funnel【19】、Unrecognizable Yet Identifiable（保留特征的图像扭曲）【33】、BackdoorBench（后门学习基准）【31】 |
| 7 | **模型压缩、可解释性与高效推理** | MPTQ‑ViT（混合精度后训练量化）【27】、Adaptive Point Transformer（AdaPT）【24】、DAM（Diffusion Activation Maximization）【29】、PARSAC（并行 RANSAC）【28】 |
| 8 | **新兴感知应用** | Egocentric 人体姿态 SimpleEgo【17】、软体物体隐式神经表征【26】、Driver Action Recognition DFS【23】、Nano‑drone 视觉姿态估计【42】、气象稀疏时序预测 VN‑Net【43】、地图理解 GeoDecoder【37】 |
| 9 | **跨领域生成与编辑** | TIP‑Editor（文本+图像提示 3D 编辑）【21】、Text Image Inpainting（GSDM）【22】、Annotated Hands for Generative Models【36】 |
| 10| **大模型评测与多模态理解** | MLLM 评测（GPT‑4 / Gemini）【35】、Spatial Transcriptomics Zero‑shot（SGN）【16】 |

---

## 二、代表性工作与核心贡献

### 1. 跨模态迁移与 Prompt‑学习

| 论文 | 核心贡献 | 方法亮点 | 任务/实验 | 应用前景 |
|------|----------|----------|------------|----------|
| **CNG‑SFDA**【2】 | 在 **Source‑Free Domain Adaptation** 场景下提出 **Clean‑Noisy Region Guided** 更新机制，在线/离线均可使用。 | 将目标域样本划分为 “clean” 与 “noisy” 区域；对 clean 区直接采用伪标签训练，对 noisy 区引入 **mix‑up** 以压缩簇间距离。 | 多数据集（online/offline SFDA）实验，取得 SOTA。 | 适用于仅拥有源模型、无标签目标数据的实际部署（如工业视觉、医疗影像迁移）。 |
| **SSR**【7】 | 利用 **Segment‑Anything Model (SAM)** 作为强正则化器，提升语义分割在跨域（GTA5 → Cityscapes）上的鲁棒性。 | 只在训练期间把 SAM 的中间特征（MiT‑B5 四阶段）正则化，仍保留 ImageNet 预训练 backbone，且不增加推理开销。 | GTA5→Cityscapes 上显著提升，且不需额外计算。 | 为已有分割模型提供“一键”跨域提升方案，尤其在自动驾驶、遥感等领域。 |
| **PL‑FSCIL**【20】 | 首次将 **视觉 Prompt** 融入 **Few‑Shot Class‑Incremental Learning**（FSCIL）中，使用 **ViT** 作为骨干。 | 两种 Prompt：Domain Prompt（适应新数据分布）+ FSCIL Prompt（任务特定），分别注入 ViT attention 层；配合原型分类器。 | CIFAR‑100、CUB‑200实验显示竞争性表现。 | 轻量化、易于迁移的增量学习方案，对实际机器人、边缘设备的持续学习有直接价值。 |
| **MITP**【25】 | 受人类记忆启发，提出 **Memory‑Inspired Temporal Prompt Interaction**，在大规模多模态模型（LMM）上实现高效 Prompt‑交互。 | 两阶段：Acquiring（在中间层使用 Temporal Prompt）→ Consolidation & Activation（相似度驱动的 Prompt 交互 + Prompt 生成）。 参数仅 2M（约 1% 预训练模型），显著降低内存。 | 在多个视觉‑语言基准上达到竞争性结果。 | 为大模型的下游微调提供一种“记忆化”低成本手段，适合随时更新的多模态任务。 |
| **GeoDecoder**【37】 | 结合 **BeitGPT** 架构和专用 **图像‑文本专家模块**，实现 **多模态地图理解**。 | 使用高德 Amap 底图为视觉输入，融合符号、轨迹、热图等外部特征；统一的 GPT‑style 文本输出；一次性支撑多任务。 | 在八大预训练任务后，微调三个下游地图任务均有显著提升。 | 为智慧城市、导航、交通监控等提供统一的 AI 接口，降低多模型集成成本。 |

> **趋势解读**：源‑自由迁移仍是现实部署的痛点，**SAM**、**Prompt** 与 **大模型** 的结合正在成为提升跨域鲁棒性的关键手段。未来可能出现更多“**正则化+Prompt**”的混合框架，以最小化标注成本实现快速适配。

---

### 2. 视频质量提升、超分辨率与联合恢复

| 论文 | 核心贡献 | 方法细节 | 实验/效果 |
|------|----------|----------|-----------|
| **超高效 ARSR**【4】 | 首个 **同时** 进行 **压缩伪影去除** 与 **超分辨率**（ARSR）的轻量 CNN。 | 加强特征提取层、专门构造低码率 VBR 编码训练集。 | VMAF 提升 4–6 分（对比 Lanczos、Bicubic）。 |
| **B2BDet**【5】 | 两阶段框架：**Domain‑specific SRGAN**（推理阶段）+ **增强 YOLOv5** 检测。 | SRGAN 细调针对航拍图像；网络创新：**Efficient Attention Module (EAM)**、**Cross‑Layer FPN (CLFPN)**。 | VisDrone mAP 52.5%（仅 27.7M 参数），比 baseline YOLOv5 提升 5.5%。 |
| **VJT**【15】 | 首次提出 **Video Transformer** 同时完成 **去模糊、低光增强、去噪**。 | 多层 **Tier‑to‑Tier** 融合；自适应加权；构建 **MLBN** 数据集（真实模糊+噪声+低光）。 | 与多种 SOTA 方法对比显著领先。 |
| **MPI (Masked Pre‑train then Iterative fill)**【30】 | 观察到 **Mask‑based预训练** 天生具备去噪能力，提出 **零‑shot去噪** 框架。 | 先在海量自然图像上做随机遮挡重建，后在单张噪声图上 **迭代填充**。 | 在多种噪声设置下超越现有零‑ shot 方法，同时显著降低推理时长。 |

> **趋势解读**：视频/图像恢复正向 **“多任务合一”** 方向发展，轻量 CNN 与 Transformer 的组合能够在 **保持实时性** 的同时兼顾 **去伪影 + 超分**，满足流媒体、航拍、安防等高带宽/低算力场景需求。

---

### 3. 持续/终身学习与关系推理

| 论文 | 关键创新 | 任务设置 | 实验结果 |
|------|----------|----------|----------|
| **Lifelong Scene Graph Generation (LSGG)**【3】 | 引入 **in‑context Prompt Learning** 让模型在不保存全部历史数据的情况下学习新 **predicate**，仅保留少量 exemplar。 | 任务流式展开，模型只能访问当前任务数据；评估在 Visual Genome 与 Open‑Image(v6) 上的连续学习与传统 SGG。 | 在 LSGG 场景下显著优于现有 SGG，兼顾记忆保持与新关系学习。 |
| **PL‑FSCIL**（已在跨模态章节提及） | 将 Prompt 引入 **Few‑Shot Incremental**，实现类增量学习时的高效适配。 | 同上。 | 竞争性表现。 |
| **MITP**（同上） | 在大型多模态模型中使用 Temporal Prompt 实现记忆化持续学习。 | 多模态下游任务。 | 竞争性结果。 |

> **趋势解读**：**“在一次学习后不再回看全部历史数据”** 已成为视觉关系推理与增量分类的共识。借助 **Prompt** 与 **in‑context learning**，模型能够在 **资源受限** 的场景中实现 **终身学习**，这对机器人、AR/VR 持续更新非常关键。

---

### 4. 三维重建 & 新视图合成（NeRF 系列）

| 论文 | 贡献 | 方法要点 | 实验亮点 |
|------|------|----------|----------|
| **Du‑NeRF**【11】 | **双神经辐射场**（SDF + density）实现 **几何重建 + 新视图渲染** 双赢。 | 通过在 density 场中分离 view‑independent 成分并将其作为 SDF 的监督标签；减小形‑光混淆。 | 在室内数据集上显著提升几何精度与渲染质量，尤其在细粒度、颜色不一致的区域。 |
| **NeRF for Forest Structure**【32】 | 将 NeRF 融入 **遥感森林监测**，实现细粒度 3D 结构表达、模态融合、指标提升。 | 1）细致捕捉树冠/枝干几何；2）融合多源遥感（光学+LiDAR）；3）改进森林指标计算。 | 实验证明比传统遥感方法在三维结构与指标上均更优。 |
| **Future Frame Synthesis Survey**【9】 | 系统梳理 **确定性 → 生成式** 的转变，提出 **随机性 taxonomy** 并指出 **实时预测** 与 **大规模生成** 两大主流路线。 | 不涉及新方法，仅提供研究全景和未来挑战。 | 为后续研究指明 **效率 vs. 语义一致性** 的权衡点。 |

> **趋势解读**：NeRF 正从 **单一渲染** 向 **几何‑光照协同**、**跨模态遥感** 扩展；**双场景（SDF+density）** 设计已成为提升几何精度的主流思路。

---

### 5. 细粒度检测与环境感知

| 论文 | 目标 | 方法要点 | 数据集 & 结果 |
|------|------|----------|----------------|
| **食材多标签识别**【1】 | 从 **食物图像** 中识别 **多个原料**。 | ① 用 sliding‑window 定位候选区域；② 单原料 CNN 分类模型（110 类，9982 张单原料图）进行归类；③ **模型剪枝** 提升速度；④ 两种决策算法完成多原料判定。 | 在自行构建的多原料数据集上实验，显著提升多原料识别能力。 |
| **B2BDet**（已在视频恢复章节出现） | **航空小目标+模糊** 场景的检测。 | 先用 **SRGAN**（航拍专调）提升分辨率，再用 **改进 YOLOv5**（EAM + CLFPN）检测。 | VisDrone mAP 52.5%，参数 27.7M，较 baseline 参数下降 53.8%。 |
| **pLitterStreet**【10】 | 街道 **塑料垃圾** 与 **垃圾桶** 检测与热力图映射。 | 采集 13k+ 带框标注的车载摄像头图像；评估 Faster RCNN、RetinaNet、YOLOv3、YOLOv5，平均 AP > 40%。 | 数据集开源，成果验证车载摄像头用于城市塑料垃圾绘图的可行性。 |
| **厨房食物残渣分割**【39】 | 为 LILA 家庭堆肥机提供 **营养成分估算**。 | 19 类高分辨率语义分割数据集；实验 4 种 SOTA 分割网络，**SegFormer‑MiT‑B5** 获得 mIoU 67.09%。 | 为食品废弃物的资源化提供自动化评估手段。 |
| **番茄成熟度分类**【34】 | 在 **复杂自然场景** 中判断番茄成熟度（5 类）。 | 两阶段：① 前处理检测感兴趣区域；② 使用深度网络分类 5 种颜色/成熟度。 | 在跨语言、跨光照的互联网收集图片上取得良好分类率。 |

> **趋势解读**：**细粒度、多标签** 检测正在向 **低成本、轻量化** 的方向迈进；**域特定的 SR** 与 **模型裁剪** 成为提升检测精度与速度的关键手段。同时，**公开大规模标注数据集**（如 pLitterStreet、食材单类
