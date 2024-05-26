# 2024-05-24 · cs.CV · Part 1/1

> 论文数：114 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑05‑24 计算机视觉（cs.CV）每日研究动态报告**  
*共计 114 篇论文（第 1/1 部分），本文在遵照原始摘要的基础上对每篇工作进行归类、核心贡献、技术要点以及可能的研究趋势进行系统化梳理，力求信息密度高、结构清晰，并兼顾非专业读者的可读性。*

---

## Ⅰ. 今日热点方向概览

| 方向 | 论文数量 | 关键技术关键词 | 主要价值 |
|------|----------|----------------|-----------|
| **3D Gaussian Splatting（3D‑GS）系列** | 6 | 3DGS、隐写、HDR、连续性/不连续性、实时变形、特征向量 | 以高效显式点云为核心的渲染/编辑框架，极大提升新视图合成速度、质量及安全性。 |
| **视觉‑语言大模型（VLM）与多模态学习** | 23 | CLIP、Prompt‑Tuning、Online Lifelong Learning、Zero‑Shot、跨语言、幻觉抑制、因果对齐 | 探索 CLIP 等对齐模型在增量学习、持续学习、偏见公平、跨语言、因果鲁棒性等方面的可扩展性。 |
| **扩散模型向新任务迁移** | 12 | Diffusion、HDR‑GS、NIVeL、ArtWeaver、Diff3DS、NVS‑Solver、iVideoGPT | 将 2D 扩散模型用于 HDR 渲染、向量图、3D 生成、视频合成、交互式世界模型等，突破传统的图像‑到‑图像限制。 |
| **点云与 3D 结构的高效学习** | 9 | PointRWKV、PoinTramba、PS‑CAD、GSDeformer、Feature Splatting、K‑NN、Mamba | 通过线性‑或混合‑时间复杂度的 Transformer/Mamba 结构降低点云学习的算力壁垒，同时提升 CAD 重建、离散渲染等精度。 |
| **增量/终身学习** | 2 | UPCL、MULTI‑LANE、CIL、类不平衡 | 从数据不平衡视角重新审视类别增量学习，提出统一原型对比学习和任务专属路径压缩两大思路。 |
| **合成/伪数据与域适应** | 4 | ODGEN、Synthetic‑Aerial‑Human、SynPoseDiv、ScribbleSC | 通过扩散或可控渲染生成高质量标注，或利用稀疏笔画标注降低标注成本，显著提升跨域检测与分割的鲁棒性。 |
| **视频、运动与时序建模** | 5 | ARVideo、iVideoGPT、NVS‑Solver、ETTrack、Trackastra | 自监督、自动回归、强化学习等手段在大规模视频、运动分割、目标追踪等任务上实现更高效、更长时序的表示学习。 |
| **医学成像与三维生成** | 5 | Brain3D、Semantic Scene Completion、Polyp Segmentation、Inverse Tone Mapping、CPT‑Interp | 将 fMRI‑到‑3D、稀疏标注、跨模态对齐等新技术引入医学影像的几何恢复与诊断任务。 |
| **检测公平性、鲁棒性与安全** | 6 | Deepfake‑Fairness、Unbiased Faster‑RCNN、AdvUnlearn、DEEM、Redundant‑Semantic‑Env、BDetCLIP | 关注模型在性别/种族/属性上的公平性，提出对抗训练、因果建模、对抗提示等防御手段。 |
| **基准/数据集发布** | 7 | ScribbleSC、MagicBathyNet、CowScreeningDB、PlantD、M4U、Goldilocks‑Face、AFOV | 通过公开稀疏标注、海量真实/合成数据、跨语言多学科任务，为后续方法提供统一评估平台。 |
| **模型结构创新与效率提升** | 6 | Retro、Activator、ConvLLaVA、Diffusion‑Mamba、Steerable‑Transformer、SIMA | 侧重于降低显存/算力需求，保持或提升准确率，为大模型部署提供新思路。 |

---

## Ⅱ. 代表性工作深度解读

### 1️⃣ 3D Gaussian Splatting（3D‑GS）系列

| 论文 | 核心贡献 | 方法亮点 | 实验/结果 | 趋势分析 |
|------|----------|----------|-----------|----------|
| **GS‑Hider** (1) | 首个针对 3DGS 的隐写系统，能够在不影响渲染质量的前提下嵌入多模态信息（3D 场景 + 图像）。 | 用 **coupled secured feature attribute** 替换球面谐波系数；设计 **scene decoder** 与 **message decoder** 两路解码。 | 在公开数据上实现高容量、鲁棒、可逆的隐写；安全性、容错均优于传统 NeRF 隐写。 | 3DGS 作为显式点云正被拓展到信息安全领域，表明「渲染」与「通信」的融合潜力。 |
| **HDR‑GS** (2) | 将 **High‑Dynamic‑Range** 合成迁移至 3DGS，推出 **Dual Dynamic Range (DDR)** 高效模型。 | 使用球面谐波同时拟合 HDR 颜色，MLP‑tone‑mapper 生成 LDR；并行 **Parallel Differentiable Rasterization (PDR)** 实现两路渲染。 | LDR/ HDR NVS PSNR 提升 3.84 dB / 1.91 dB；推理速度提升 **1000×**，训练成本仅 6.3%。 | 通过在 3DGS 中加入色彩动态范围，实现 **渲染+曝光** 双向控制，预示着 3D 内容创作的“摄影级”自由度。 |
| **DisC‑GS** (13) | 解决原始 3DGS 对 **不连续边界** 渲染失真问题。 | 引入 **Bézier‑boundary gradient approximation**，保持可微分且在边缘处提升锐度。 | 在包含明显边缘的场景上视觉误差显著下降。 | 让 3DGS 兼容「硬边」场景（工业、医学），为后续光线追踪与混合渲染打开可能。 |
| **GSDeformer** (61) | 第一次在 3DGS 上提供 **cage‑based 实时变形**，无需重新训练。 | 通过 **proxy point‑cloud** 将高斯点映射到笼子空间；**split‑process** 处理弯曲；自动 **render‑and‑reconstruct** 生成笼子。 | 与现有编辑方法比较，变形质量更好、对极端变形更稳、实时（≥30fps） | 使 3DGS 成为可交互的 **编辑** 平台；与 AR/VR、数字内容创作的结合更为紧密。 |
| **Feature Splatting (FeatSplat)** (62) | 将颜色信息从 **球面谐波** 替换为 **每高斯特征向量 + MLP 解码**，提升不重叠视角合成能力。 | 颜色特征 **α‑blended** 后输入小型 MLP，并加入 **camera embedding** 进行视角调制。 | 对低重叠、远视点的合成质量提升明显，甚至可输出 **语义标签**。 | 为 3DGS 增添 **可学习特征空间**，为后续跨模态（如文本‑到‑3D）奠定基础。 |
| **总体趋势** | 3DGS 从 **渲染** 向 **信息安全、HDR、离散、编辑、特征学习** 多维度扩展，形成完整生态链。 | | | 未来工作可能在 **分层高斯**、**可微渲染与光线追踪融合**、**多模态指令控制**（如语言指令）上继续深化。 |

### 2️⃣ 视觉‑语言大模型（VLM）与多模态学习

| 论文 | 贡献要点 | 关键技术 | 实验亮点 | 趋势洞察 |
|------|----------|----------|----------|---------|
| **CLIP 作为 Efficient Online Lifelong Learner** (5) | 首次系统评估 CLIP 在 **在线终身学习**（OLL）
