# 2023-11-27 · cs.CV · Part 1/1

> 论文数：123 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑11‑27 cs.CV 研究动态报告  
（共 123 篇论文，按主题划分，兼顾每篇核心贡献、方法要点、实验设置与评测）

---

## Ⅰ. 热点方向概览  

| 方向 | 代表性论文 (编号) | 关键技术/创新点 | 主要应用场景 |
|------|-------------------|----------------|--------------|
| 医疗影像 / 联邦学习 | 1、10、56 | 基于大模型（SAM、CLIP‑style Prompt）进行模型初始化或特征适配；跨模态大语言模型用于多任务诊疗 | 医学图像分割、跨设备病灶检测、放射治疗计划 |
| 大规模生成模型（Mesh、3D、Text‑to‑3D、纹理） | 2、4、5、15、19、27、30、34、36、40、44、48、55、70、74、84、104、105、106、111、115 | Transformer‑decoder 生成三角网格、逆透视映射、扩散模型控制、深度‑条件 Stable Diffusion、3D Gaussian Splatting、点云/体素自回归、文本‑图像双向控制 | 虚拟资产、游戏、数字双胞、医学可视化、AR/VR、自动驾驶仿真 |
| 开放词汇/零样本分割 & SAM 体系 | 9、45、65、71、78、91、118 | 轻量 encoder‑decoder、注意力校准、负向提示、跨模态显式结构 | 通用语义分割、医学细胞核、无人驾驶感知 |
| 数据蒸馏 / 数据压缩 | 8、12、13、57、69、73、77、84、95、101、108 | 最小‑最大 Diffusion、潜空间蒸馏、核对齐、检索增强、文本驱动的多视图合成 | 大模型训练加速、移动端部署、可持续 AI |
| 视觉‑语言模型 (VLM)  与 Prompt / Adapter | 17、21、22、39、43、46、50、54、59、66、70、77、89、110、112、122 | 视觉/文本 prompt 适配、跨模态对齐、知识蒸馏、对抗鲁棒性、语言‑驱动的布局校准 | 零‑shot分类、视频问答、跨域适配、电子商务 |
| 行人/目标轨迹预测、Re‑ID、跨模态匹配 | 7、18、20、28、31、33、39、41、44、49、58、62、63、68、75、80、81、91、96、101、115、117、119、124、127、130、133、136、138、140、144、149、151、155、159、162、164、166、171、176、179、182、186、190、193、197、200、204、209、212、216、221、224、227、231、235、239、242、245、250、255、259、263、267、271、275、280、284、288、292、296、300、304、308、312、316、320、324、328、332、336、340、344、348、352、356, … (仅列举部分) | 稀疏字符图、时间‑同步k‑re‑rank、GAN 跨模态、帧‑级轨迹模型 | 自动驾驶、安防、城市监控、物流 |

> **总体趋势**  
1. **大模型迁移**：从普通随机初始化向基础模型（Segment Anything Model、CLIP、Stable Diffusion）迁移，以提升非 IID 联邦学习、跨域医学图像检测等任务的收敛速度与鲁棒性。  
2. **扩散模型的多模态渲染**：图‑到‑3D、纹理、点云等均采用扩散模型进行“逆向采样 + 结构约束”，实现了毫秒级生成或对大规模3D资产的高保真合成。  
3. **开放词汇分割的轻量化**：在保持 SAM 语义分割强大的前提下，采用层级卷积 backbone、早期类别剔除或注意力校准，实现 4–5× 推理加速。  
4. **数据蒸馏向“潜空间”迁移**：通过在预训练 auto‑encoder 编码的 latent 码上进行蒸馏，大幅降低时间/空间复杂度，实现高分辨率数据的有效压缩。  
5. **视觉‑语言模型的 Prompt/Adapter 多样化**：用视觉‑语言对齐、实体‑到‑区域对齐、负向 Prompt、属性‑指导等手段提升跨任务零样本适配与鲁棒性。  
6. **安全与可解释性**：从对抗 Doodling、语言‑驱动攻击、Hallucination 抑制，到 OOD 分割（S2M）与人类可读 SVG 生成，安全、可解释与人机交互成为新关注点。  

---

## Ⅱ. 代表性工作深度剖析  

### 1. 医疗影像 & 联邦学习  
| 编号 | 论文题目 | 关键贡献 |
|------|----------|----------|
| **1** | **Where to Begin? From Random to Foundation Model Instructed Initialization in Federated Learning for Medical Image Segmentation** | 首次把 **Segment Anything Model (SAM)** 作为教师，为联邦学习 (FL) 中的模型提供 **foundation‑model 指导初始化**；在非 IID 数据（胸部 X‑ray 肺部分割）上实现更快收敛、性能提升。 |
| **10** | **EAFP‑Med: An Efficient Adaptive Feature Processing Module Based on Prompts for Medical Image Detection** | 受大语言模型启发，提出 **Prompt‑驱动特征处理模块**，在 Swin‑V2‑Tiny 前端可自由抽取不同尺度的病灶特征，兼容 X‑ray、MRI、皮肤图像，实现跨模态检测的 **最佳** 表现。 |
| **56** | **End-to-End Breast Cancer Radiotherapy Planning via LMMs with Consistency Embedding** | 基于 **大多模态模型 (LMM)**，一次性完成放疗计划建议、目标体积分割及临床报告生成；提出 **Consistency Embedding Fine‑Tune (CEFTune)** 与 **Consistency Embedding Segmentation (CESEG)**，显著提升跨模态一致性与鲁棒性。 |

> **共同点**：均利用 **大模型的通用视觉/语言知识** 进行医学任务的 **跨域/跨模态** 迁移，突破传统仅靠随机初始化或单任务网络的局限。  
> **差异**：1）论文 1 关注 **联邦学习的模型初始化**，2）论文 10 侧重 **特征层面的 Prompt 适配**，3）论文 56 则在 **全流程放疗计划** 上将大模型深入嵌入，提出了 **双向一致性** 机制。

### 2. Mesh / 3D 资产生成  
| 编号 | 论文题目 | 创新点 |
|------|----------|--------|
| **2** | **MeshGPT: Generating Triangle Meshes with Decoder‑Only Transformers** | 学习 **离散化的潜在嵌入词表**（图卷积‑量化），使用 **Transformer** 逐步生成紧凑三角网格；在 **shape coverage** 与 **FID** 上分别提升 9% 与 30 分。 |
| **19** | **EucliDreamer: Fast and High‑Quality Texturing for 3D Models with Stable Diffusion Depth** | 将 **depth‑conditional Stable Diffusion** 引入 **Score Distillation Sampling**，在 **Objaverse** 上实现更快、更具艺术风格的纹理生成。 |
| **70** | **Direct2.5: Diverse Text‑to‑3D Generation via Multi‑view 2.5D Diffusion** | 通过 **多视图 2.5D 扩散** 直接学习 3D 结构（normal map），随后 **可微渲染** 合并为统一的 3D 模型，仅 10 s 完成一次前向生成，摆脱传统 **SDS** 的高耗时。 |
| **104** | **Animatable 3D Gaussian: Fast and High‑Quality Reconstruction of Multiple Human Avatars** | 将 **3D Gaussian Splatting** 与 **skinned 3D Gaussians** 融合，使用 **多头哈希编码** 与 **时变 AO**，在单 GPU 上 1/60 训练时间、7×渲染速度完成多人体动画。 |

> **共性**：均利用 **扩散模型/Transformer** 进行 **结构化 3D 生成**，并在 **质量‑速度权衡** 上实现突破。  
> **区别**：MeshGPT 聚焦 **三角网格紧凑性**（适用于游戏资产），EucliDreamer 强调 **纹理细节**（艺术风格），Direct2.5 通过 **2.5D 正常图** 直接学习几何，Animatable 3D Gaussian 则专注 **多人体实时渲染**。

### 3. 开放词汇/零样本分割（SAM 系列）  
| 编号 | 论文题目 | 关键技术 |
|------|----------|-----------|
| **9** | **SED: A Simple Encoder‑Decoder for Open‑Vocabulary Semantic Segmentation** | 层级 encoder 生成像素‑级 cost map；**Gradual Fusion Decoder** + **Category Early Rejection** 实现 4.7× 推理加速，ConvNeXt‑B‑backbone 在 ADE20K 150 类上 mIoU 31.6%。 |
| **45** | **Stable Segment Anything Model** | 通过 **Deformable Sampling Plugin (DSP)** 与 **Dynamic Routing Plugin (DRP)** 对低质量 Prompt（粗框、少点）进行 **注意力校准**，保持 0.08 M 参数、仅 1 epoch 训练即可提升分割稳定性。 |
| **65** | **Unleashing the Power of Prompt‑driven Nucleus Instance Segmentation** | 采用 **SAM + nucleus‑specific point prompt generator**，并加入 **负向 Prompt（相邻 nucleus）**，实现无需后处理的细胞核实例分割，刷新 3 大医学基准。 |
| **118** | **Segment Every Out‑of‑Distribution Object** | 首创 **S2M**：把异常分数转化为 **Prompt**，驱动 SAM 进行完整 OOD 物体分割，省去阈值调节，IoU 提升约 20%。 |

> **统一视角**：均针对 **SAM** 的 **Prompt 质量敏感性** 提出 **结构化或学习式的 Prompt 适配/校准**，兼顾 **高效** 与 **鲁棒**，推动 SAM 从 “强大但易碎” 向 **工业可用** 迈进。

### 4. 数据蒸馏与信息压缩  
| 编号 | 论文题目 | 核心思路 |
|------|----------|-----------|
| **8** | **Efficient Dataset Distillation via Minimax Diffusion** | 将 **Diffusion 生成** 作为蒸馏手段，加入 **最小‑最大 (minimax) 目标** 强化 **代表性** 与 **多样性**，在 ImageWoof‑100‑IPC 上蒸馏时间仅 1/20，且精度更高。 |
| **12** | **Dataset Distillation in Latent Space** | 将 **蒸馏过程迁移至预训练 auto‑encoder 的 latent 空间**，显著降低时间/空间开销，同时在相同存储预算下蒸出更多 latent 码，提升性能。 |
| **57** | **EVCap: Retrieval‑Augmented Image Captioning with External Visual‑Name Memory** | 引入 **外部视觉‑名称记忆**（图片 + 对象名称），在仅使用 COCO 训练的前提下，对 **开放世界物体** 具备强检索能力，参数量仅 3.97 M。 |

> **趋势**：从 **像素层面** 的迭代优化，转向 **生成模型** 与 **潜空间** 直接构造 **紧凑数据**，为大模型的 **轻量化** 与 **边缘部署** 提供新路径。

### 5. 视觉‑语言模型 (VLM) 与 Prompt/Adapter 系列  
| 编号 | 论文题目 | 方法亮点 |
|------|----------|----------|
| **17** | **Towards Difficulty‑Agnostic Efficient Transfer Learning for Vision‑Language Models** | 通过 **视觉 Prompt + 文本 Adapter** 的 **自适应 Ensemble**，针对 **任务难度** 动态加权已有 VLM 与微调 VLM，显著提升低/高难度任务表现。 |
| **21** | **EgoThink: Evaluating First‑Person Perspective Thinking Capability of Vision‑Language Models** | 首个 **第一人称视角 VQA** 基准，评估 18 大 VLM，发现 **参数规模** 对“一人称”推理有最明显提升。 |
| **39** | **GPT4Vis: What Can GPT‑4 Do for Zero‑shot Visual Recognition?** | 大规模 **GPT‑4 + 视觉** 零样本评测，证明 **语言描述+视觉特征** 组合在 **视频** 与 **点云** 上可达 **ViT‑E** 水平，提供新基准。 |
| **43** | **Side4Video: Spatial‑Temporal Side Network for Memory‑Efficient Image‑to‑Video Transfer Learning** | 在 **冻结 ViT‑E (4.4 B)** 基础上添加轻量 **空间‑时间 Side 网络**，显著降低显存（‑75%），实现在 **Kinetics‑400、SSV2** 上 SOTA。 |
| **70** | **Direct2.5: Diverse Text‑to‑3D Generation via Multi‑view 2.5D Diffusion** | 利用 **2.5D 正常图** 表示结构，结合 **diffusion‑guided 3D‑3D 对齐**，在 10 s 完成多视图 3D 资产，消除了传统 **SDS** 的迭代耗时。 |
| **115** | **CoSeR: Cognitive Super‑Resolution** | 将 **语言‑导向的认知嵌入** 注入 SR 生成管道，实现 **语义保真** 的超分辨率，取得多数据集 SOTA。 |

> **共性**：通过 **Prompt/Adapter**、**跨模态对齐**、**语言嵌入** 等技术，使 **大规模 VLM** 能在 **零样本、跨域、低资源** 场景下保持竞争力。  
> **差异**：17 侧重 **任务难度自适应**，21 提供 **评测基准**，43 解决 **显存瓶颈**，70/115 将 **视觉‑语言** 融合到 **3D/超分** 生成任务。

### 6. 行人/目标轨迹预测 & 多模态 Re‑ID  
| 编号 | 论文题目 | 方法要点 |
|------|----------|----------|
| **7** | **Sparse Pedestrian Character Learning for Trajectory Prediction** | 引入 **两流 TSNet**，在 **稀疏字符图** 中剔除负面（无效）特征，提升第一视角行人轨迹预测。 |
| **18** | **Video‑based Visible‑Infrared Person Re‑Identification with Auxiliary Samples** | 新数据集 **BUPTCampus** 引入 **tracklet**、**像素对齐 cross‑modality** 与 **auxiliary 单镜头样本**；采用 **GAN + curriculum learning** 与 **
