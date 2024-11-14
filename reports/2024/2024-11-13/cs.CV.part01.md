# 2024-11-13 · cs.CV · Part 1/1

> 论文数：63 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑11‑13 cs.CV 每日研究动态报告  
**共计 63 篇论文（第 1 / 1 部分）**  
**撰稿人：arXiv 学术舆情分析师**  

---

## 一、整体热点概览  

| 热点方向 | 关联论文（序号） | 关键技术/数据集 | 主要应用场景 |
|----------|-------------------|----------------|--------------|
| **1. 3D 场景表示、动态重建与 SLAM** | 1, 2, 18, 24, 50, 51 | Laplace‑Beltrami （LBONet）、3D Gaussian Splatting (3DGS)、NeRF、Mamba、Uncertainty‑aware 正则化、Denoised Smoothing、4D Radar、V2X‑R、EgoVid‑5M、EgoDreamer | 非刚性形状分析、运动模糊 SLAM、航空植被表型、纹理化 billboard、动态场景新视图合成、鲁棒 3D 目标检测 |
| **2. 多模态检索、生成与理解** | 3, 6, 8, 19, 38, 43, 44, 58, 59 | MVideo（mask‑seq motion condition）、MIRe（modality‑interaction, 不融合）、MLLM4WTAL（LLM 辅助 WTAL）、Generative BEDLAM、Retrieval‑augmented recipe、LangView、CoMiX（HSI‑X 融合）、ViT （钢琴转录） | 文本‑到‑视频、跨模态检索、弱监督时序动作定位、生成式训练数据、烹饪配方生成、视角选择、光谱‑可见融合、音乐可视化 |
| **3. 注意力/结构搜索与自监督** | 7, 34, 56, 57, 60, 61, 62 | SASE（NAS 搜索注意力块）、LG‑Gaze（geometry‑aware 连续 prompts）、CSFIQA（scale‑contrastive BIQA）、KnowAda（knowledge‑adapted captions）、多传感器 Faster‑RCNN、Synthetic‑drone detection、Reusable Motion Prior (ReMP) | 通用视觉 backbone、视线估计、盲图像质量评估、VLM 微调、工业检测、无人机检测、跨域姿态估计 |
| **4. 医疗与生物/脑影像图谱** | 16, 17, 23, 25, 26, 27, 35, 41, 55 | HGNN（功能‑结构融合）、AD‑DINO（距离感知手势）、Iris bias、Fisher‑vector WSI、DLBCL 亚型分类、MLV²‑Net（MLV 分割）、SAM 零样本骨骼分割、TRACE（风险评估 Transformer）、Meta‑optics CT | 轻度认知障碍诊断、具身参照理解、虹膜识别公平性、数字病理、淋巴瘤分型、脑淋巴管分割、骨骼 CT 分割、临床风险评估、光学计算 CT |
| **5. 自动驾驶/交通感知融合** | 9, 10, 15, 22, 29, 30, 31, 39, 40, 45, 46, 48, 52 | DEEGITS（YOLOv8 + DeepSORT）、DyConfidMatch（3D SSL 动态阈值）、V2X‑R（LiDAR‑4D Radar fusion + diffusion）、因素分析（RF + Shapley）、Krawtchouk Moments 检索、UIFormer（iFSOD + iFSIS）、NavAgent（UAV VLN）、OSMLoc（OSM + 几何/语义）、Vision‑autoregressive survey、异常检测（Two‑Stream I3D + MIL）、Masked Image Modeling + semi‑supervised segmentation、Hybrid State Space LLM、卫星 + 地面图像预测 SEP、等 | 车辆/行人检测、半监督 3D 学习、恶劣天气感知、误差因素解释、跨模态检索、增量少样本检测、城市 UAV 导航、开放街图定位、生成式视觉模型、异常行为检测、半监督语义分割、长序列多模态、社会经济预测 |
| **6. 合成/隐私‑友好数据生成** | 11, 20, 28, 33, 36, 37, 47, 53, 54, 57, 58, 63 | 多标签情感中文数据、HyperFace（embedding sphere packing）、APDDv2（绘画美学）、Analysis‑by‑Synthesis‑Pose、Fake 检测（频谱 + 空间）、MikuDance（混合运动）、Desktop action extraction、角膜炎分类、双头蒸馏、KnowAda、CoMiX、仇恨 Meme 检测 | 情感/人格标注、隐私保护人脸、艺术美学、姿态合成、合成图像防伪、卡通角色动画、桌面操作记录、眼科诊断、蒸馏优化、多模态 VLM 微调、光谱‑融合语义分割、社交媒体有害内容 |
| **7. 大规模数据集与基准** | 13, 14, 18, 21, 32, 38, 42, 49, 50, 55, 60 | EgoVid‑5M、MambaX‑Tracker、UAV oblique 3DGS+SAM、FER 图学习综述、细长目标分割、Gen‑BEDLAM、Puck Lagoon 遥感、RepNet 评估、4D GS uncertainty、Meta‑optic CT、制造业多模态检测 | egocentric 视频生成、超声针追踪、作物表型、表情图学习、遥感海底、姿态合成、海岸测绘、重复计数基准、动态场景重建、光学 CT、工业检测 |

> **总体趋势**  
1. **3D Gauss‑Splatting 与 NeRF 的融合** 成为新视图合成与 SLAM 的核心手段，尤其在运动模糊、动态场景以及实时渲染（MBA‑SLAM、4DGS‑Uncertainty、BBSplat）上呈现突破。  
2. **多模态大语言模型（MLLM）** 被用于提供语义先验（MLLM4WTAL、Multimodal Instruction Tuning），但仍受算力限制，传统浅层模型（KSM/CSR）仍有生存空间。  
3. **自监督和对比学习**（DyConfidMatch、CSFIQA、Masked Image Modeling）继续在数据稀缺或不平衡场景（3D SSL、图像质量评估）中发挥价值。  
4. **医‑生/脑影像图谱** 趋向 **异构图神经网络**（HGNN）和 **跨模态注意力**（AD‑DINO）以提升诊断鲁棒性。  
5. **隐私友好合成数据**（HyperFace、Generative BEDLAM、MikuDance）正在通过 **空间‑光谱约束**、**可解释的 embedding 设计** 等方式，弥补真实标注成本的缺口。  
6. **自动驾驶感知** 逐步从 **单模态 LiDAR/摄像** 向 **LiDAR‑4D Radar 融合 + Diffusion 去噪**（V2X‑R）迁移，以应对恶劣天气。  
7. **开放大模型的零样本/少样本能力**（SAM zero‑shot bone、BBSplat、Vision‑autoregressive survey）已在纹理、几何、医学等细分任务中展示出 **存储/计算·压缩** 的潜力。

---

## 二、主题深度拆解（按方向组织）

### 1️⃣ 3D 场景表示、SLAM 与新视图合成  

| 论文 | 核心贡献 | 方法亮点 | 任务/数据 |
|------|----------|----------|-----------|
| **[1] LBONet** | 通过监督学习让 **Laplace‑Beltrami** 本征基适配特定任务（检索/分类/分割/对应）。 | 在 LBO 之上加入可微分算子，使特征 **task‑specific**；显著提升热核签名等传统谱描述子。 | 形状检索、分割等非刚性形状任务。 |
| **[2] MBA‑SLAM** | 首个针对 **运动模糊** 的 **Gaussian Splatting/NeRF‑SLAM** 框架。 | 通过显式建模曝光期间相机位姿，结合 **motion‑blur‑aware tracker** 与 3D scene mapper；在合成/真实模糊数据上领先。 | 动态模糊视频 SLAM，代码已公开。 |
| **[18] UAV oblique 3DGS + SAM** | 将 **3DGS** 与 **Segment Anything Model** 融合，用多视角倾斜 UAV 图像实现精准作物 **生物量** 估计。 | 3DGS 迭代 7k/30k 次得到 PSNR≈28–30；SAM 提供高 mIoU、F1；点云体积回归 R²=0.976。 | 油菜（油籽菜）田间高通量表型。 |
| **[24] BBSplat** | 引入 **billboard (平面) primitives** 替代 3D 高斯，兼具 **可纹理化** 与 **压缩**（模型体积 ↓×17）。 | 通过稀疏纹理正则化实现 **2D‑3D** 渲染桥接；可直接提取 3D mesh。 | Tanks&Temples、DTU、Mip‑NeRF‑360 等新视图合成基准。 |
| **[50] 4D GS + Uncertainty‑aware 正则化** | 为 **动态场景** 的 4D Gaussian Splatting 增加 **不确定性感知** 与 **diffusion‑prior** 正则化。 | 自动检测观测稀疏区并施加深度平滑 + diffusion 先验；在手持单目视频上显著提升重建质量。 | 动态场景新视图合成（少帧/高速运动）。 |
| **[51] Confidence‑aware Denoised Fine‑tuning** | 为 **离线鲁棒性** （certified robustness）提供 **后置微调**，仅对 **可靠的去噪图像** 进行优化。 | 利用原模型 confidence 过滤 hallucinated 去噪图；仅微调少量参数即可提升 ℓ₂ 认证上限。 | 各类 ImageNet‑style 分类模型的对抗鲁棒性。 |
| **[34] LG‑Gaze** | 把 **语言模型** 的语义嵌入与几何信息结合，实现 **视线估计** 的跨域对齐。 | **Geometry‑aware 连续 prompts** + **多模态对比回归损失**，显著提升跨域泛化。 | 四种跨域基准（MPIIGaze、GazeCapture 等）。 |
| **[15] V2X‑R** | 首个 **LiDAR‑4D Radar** 融合数据集（12k 场景）并引入 **多模态去噪扩散 (MDD)**，提升雨雾天气检测。 | 多种融合策略 + MDD 使用 Radar 作为条件引导 **Diffusion** 去噪 LiDAR 特征，提升 5–7% AP。 | V2X 场景的 3D 目标检测（包括雾雪）。 |
| **[13] EgoVid‑5M** | 规模最大、标注最细致的 **egocentric 视频生成** 数据集（5 M 片段），提供动作‑控制信号与文本描述。 | 完备的数据清洗管线保证帧一致性、动作连贯性；配套 **EgoDreamer** 实现双向条件生成。 | 促进 AR/VR、游戏中的第一人称视频生成。 |

**趋势解读**  
- **从光学到几何的跨模态桥接**：LBONet 把谱几何变为可学习；BBSplat 用显式平面纹理补足 3D 高斯的几何缺陷。  
- **运动模糊/动态场景处理**：MBA‑SLAM 与 4DGS‑Uncertainty 通过 **运动模型 + 不确定性先验** 双管齐下，表明未来 SLAM 将更加贴近真实光学噪声。  
- **融合多传感器（LiDAR+Radar）与扩散模型**：V2X‑R 展示了 **Diffusion 去噪** 能作为跨模态特征校正器，在恶劣天气中提升鲁棒性。  

---

### 2️⃣ 多模态检索、生成与理解  

| 论文 | 任务 | 创新点 | 关键数据/实验 |
|------|------|--------|----------------|
| **[3] Restoration for Active Imagers** | 大气湍流导致的 **斑点 / 闪烁** 修复 | 采用 **改进 TRM3** 指标实现 MTF‑类评估；利用 NATO‑TG40 现场数据验证。 | 提升对主动成像系统（激光雷达、光学）噪声的恢复质量。 |
| **[6] MVideo** | **文本‑到‑视频**，增强复杂动作生成 | 引入 **mask sequence** 作为运动条件；自动生成 mask（GroundingDINO、SAM2）并对齐文本。 | 通过动作编辑与组合实现更长、流畅的视频，项目页已公开。 |
| **[8] MIRe** | **多模态检索**（图文混合查询） | **不融合** 文本到视觉的交互：文本仅 *attend* 视觉，不回传；大规模预训练数据 (问答 → 长文本)。 | 四个检索基准零样本下显著超越 SOTA，代码已公开。 |
| **[19] MLLM4WTAL** | **弱监督时序动作定位** (WTAL) | 用 **Multimodal LLM** 提供 **关键语义匹配 (
