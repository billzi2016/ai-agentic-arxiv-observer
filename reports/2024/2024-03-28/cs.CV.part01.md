# 2024-03-28 · cs.CV · Part 1/1

> 论文数：102 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑03‑28   cs.CV 领域每日研究动态报告**  
（共 102 篇论文，按照主题归类并逐篇概括核心贡献、技术要点与实验定位，兼具科普解释）

---

## 1. 本日热点方向概览  

| 主题 | 代表性论文（编号） | 关键技术关键词 | 主要应用场景 |
|------|------------------|----------------|--------------|
| **生成式模型 & Diffusion** | 1、15、16、19、28、48、73、76、85 | Neural ODE、Quantization‑Noise‑Correction、Motion‑Disentangled Diffusion、Rectangling、Burst‑SR、Zero‑Shot Replication、Diff‑Mix、Zero‑Shot HOI | 单光子相机上色、低位宽加速、说话头、图像拼接、视频/图像超分辨率、版权保护、跨模态交互 |
| **自监督 / 表征学习** | 3、11、67、68 | Multi‑View Entropy Bottleneck、Patch‑Relation Prediction、Bad‑Batch Curation、Hypergraph‑MV Action | 通用视觉特征、异常检测、对比学习鲁棒性、事件相机动作识别 |
| **多模态感知 & 传感器融合** | 4、9、6、25、33、41、50、59、62、68、69 | 同时 UIE+UOD、Camera‑Radar KD、Interaction Scene Graph、Missing‑Resistant VPC、Class‑Aware Teacher、Instance‑aware VL‑Map、Subject‑Control 数据生成、跨模态姿态估计、开放词 3D 检测、图像检索‑LLM | 水下目标检测、自动驾驶感知、端到端驾驶、视频段落生成、域偏置缓解、机器人导航、自动驾驶数据扩增、全身姿态、跨模态检索 |
| **Vision‑Language 与 Prompt Engineering** | 8、13、21、30、31、34、37、39、42、43、57、63、71、81、84、86、92 | 黑盒 Prompt 生成、统一文本解析、交互式 Prompt、恢复式追踪、不可感知防伪、光流解耦、超大视角动作、可插拔推理、尺度/位置敏感 loss、非视线成像、稀疏 View‑Gaussians、分层对齐、音频‑视觉 Siamese、开放指令检索、来源追溯、LoRA 组合 | 文本‑图像评价、文档解析、弱监督字幕、目标追踪恢复、版权保护、深度估计、事件相机动作、大语言模型推理、红外小目标、间接 ToF、稀疏光场、图像编辑、特征密集、跨模态检索 |
| **神经场 / 隐式 3D 表示** | 22、32、38、53、57、61、70、79、88、91、93、97、101 | 激活‑初始化关系、单目腹腔 3D 跟踪、Mesh2NeRF、SLAM‑INR 基准、Coherent‑3DGS、Cross‑Scale NVS、4D‑DSA 渲染、训练‑Free anti‑Aliasing、GaussianCube、局部形状编辑、模糊‑NeRF、实例化 3D 实例映射、热成像 SLAM | 神经渲染、手术导航、3D 生成、实时 SLAM、稀疏视图、超大场景、血管成像、别名抑制、通用辐射场、形状细粒度编辑、运动模糊、实例分割、低对比度场景 |
| **轻量 & 高效网络** | 2、29、31、45、55、71、75、78、87、94、99、100 | Low‑Rank Rescaling、ICELUT LUT、保护视觉感知、Hybrid Memory、RL‑驱动剪枝、DenseNet 复兴、位置感知 Caption、Rotational‑Invariant Volumetric Conv、Mamba‑SSM、轻量车道检测、轻量 VLM、合成图像迁移 | 参数高效微调、边缘图像增强、版权防伪、视频分割一致性、结构化剪枝、特征密集、定位监督、体素卷积、时序建模、遥感分类、实时 VQA、迁移学习 |
| **域适应 / Test‑time 泛化** | 33、40、43、65、74、96、101 | 类偏置 Teacher、Test‑Time Style Projection、非视线 ToF、全局优化 SLAM、驾驶风格适配、Seq‑GeM 聚合、热图像时序 SLAM | 检测偏置、跨域人脸防伪、隐式 ToF 重建、SLAM 统一、驾驶风格、视觉定位、热图像长期 SLAM |
| **数据集 & 基准** | 12、14、17、18、20、23、24、27、36、44、47、52、58、60、71、72、83、90、95、102 | Progressive Contrastive、Probabilistic Finetune、深度压缩不确定性、惯性感知 3D、Stagger Fusion、细节正则化、几何‑Aux 学习、零成本 NAS、交互式分割、点‑文本匹配、Bimanual 操作、Holistic 3D Communication、超高分辨率 MRI、认知深度聚类、DenseNet 复兴、3D 语义描述、交互式遥感 Change-Agent、VR 眼动、外科手势、AI 艺术印刷 | 眼底、跨模态检索、视频压缩、动态服装、医学 MR、点云纹理、网络搜索、手部操作、全身交互、脑结构、聚类、密集模型、遥感、虚拟现实、手术、商业艺术 |

---

## 2. 代表性工作细分与技术解读  

### 2.1 生成式模型与 Diffusion 系列  

| 编号 | 题目 | 核心创新 | 实验与效果 |
|------|------|----------|------------|
| **1** | *Generative Quanta Color Imaging* | 引入 **Neural ODE** 作为曝光合成模型，将单帧 1‑bit 单光子相机的二值图像映射为连续曝光序列，实现颜色生成。 | 在单帧与 burst 彩色化任务上显著优于传统彩色化基线。 |
| **15** | *QNCD: Quantization Noise Correction for Diffusion Models* | 统一的 **Quantization‑Noise‑Correction** 方案，分别抑制 **intra‑** 与 **inter‑** 量化噪声，配合特征平滑与运行时噪声估计。 | 在 ImageNet LDM‑4 的 W4A8 与 W8A8 量化设置下实现无损采样，显著超越前沿 PTQ 方法。 |
| **16** | *MoDiTalker: Motion‑Disentangled Diffusion Model for High‑Fidelity Talking Head Generation* | 两阶段模块 **AToM**（音频→口型运动） + **MToV**（运动→视频） ，利用音频注意力与 tri‑plane 结构提升时间一致性。 | 在标准说话头基准上取得 SOTA 性能，用户调研进一步验证细节真实感。 |
| **19** | *RecDiffusion: Rectangling for Image Stitching with Diffusion Models* | 采用 **Motion Diffusion Model (MDM)** 生成几何校正场，再用 **Content Diffusion Model (CDM)** 细化内容；采样过程基于加权掩码聚焦边缘。 | 在公开拼接数据集上，实现最小边框失真且视觉质量领先，定量指标（PSNR/LPIPS）明显提升。 |
| **28** | *DreamSalon: A Staged Diffusion Framework for Preserving Identity‑Context in Editable Face Generation* | **噪声‑引导的两阶段编辑**：高频噪声驱动细粒度编辑，低频噪声在 Boosting 阶段恢复整体质量；通过提示协方差差异实现精准区域控制。 | 在人脸细节编辑任务上相较现有方法提升 10%+ LPIPS，保持身份一致性。 |
| **48** | *Burst Super‑Resolution with Diffusion Models for Improving Perceptual Quality* | 先用 **Burst LR** 特征生成中间 SR 初始图，再在 **Diffusion** 逆过程跳过全局结构阶段，仅细化纹理。 | 在三个公共 BURST‑SR 基准上显著提升感知指标（LPIPS/NIQE），生成更锐利细节。 |
| **73** | *Frame by Familiar Frame: Understanding Replication in Video Diffusion Models* | 系统性分析 **视频 Diffusion** 的样本复制现象，提供 **低复制策略** 与 **复制感知评估**。 | 在多种视频生成模型上测得复制率，提出避免复制的训练/采样技巧。 |
| **76** | *Enhance Image Classification via Inter‑Class Image Mixup with Diffusion Model* | **Diff‑Mix** 利用 Diffusion 生成的跨类图像平移，实现 **类间混合**，兼顾前景真实与背景多样。 | 在 few‑shot、长尾、常规分类任务上提升 1‑3% 精度，优于传统 Mixup/ CutMix。 |
| **85** | *InterDreamer: Zero‑Shot Text to 3D Dynamic Human‑Object Interaction* | 将 **LLM** 与 **Text‑to‑Motion** 预训练模型联合，加入 **World Model** 捕获交互动力学，实现零样本 3D HOI 生成。 | 在 BEHAVE、CHAIRS 数据上生成逼真交互序列，得到人类评估的高一致性。 |
| **93** | *Mitigating Motion Blur in Neural Radiance Fields with Events and Frames* | 基于 **事件双积分** 建立模糊形成模型并学习可微事件‑像素响应函数，以事件为先验抑制运动模糊。 | 在合成与真实动态数据集上相较仅帧或帧+事件融合方法提升 6.13dB（PSNR）与 2.48dB（SSIM）。 |

> **科研解读**：当前生成式研究正在从“图像质量”向“硬件约束”“实时性”“跨模态可控性”拓展。Neural ODE 与量化噪声校正为**低功耗/低位宽**场景提供了可行路径；两阶段/分层 Diffusion（如 DreamSalon、Burst‑SR）则在 **保真度 + 可编辑性** 上取得平衡。对 **版权保护** 与 **模型复制** 的关注（31、73）显示行业对生成模型伦理的早期警觉。

---

### 2.2 自监督 / 表征学习  

| 编号 | 题目 | 方法要点 | 关键实验 |
|------|------|----------|----------|
| **3** | *MVEB: Self‑Supervised Learning with Multi‑View Entropy Bottleneck* | 最大化 **视图间一致性** + **嵌入分布的差分熵**，实现 **最小充分表示**；无需显式 Mutual Information 估计。 | 在 ImageNet 线性评估中，ResNet‑50 达 76.9% Top‑1，刷新同架构 SOTA。 |
| **11** | *Patch Spatio‑Temporal Relation Prediction for Video Anomaly Detection* | 双分支 Vision Transformer 捕获 **Patch‑Similarity** 与 **Patch‑Order**（多标签 + 距离矩阵回归），实现自监督异常检测。 | 在三个公共 VAD 基准上显著超越基于像素生成的模型，尤其在细粒度空间‑时间异常定位方面。 |
| **67** | *The Bad Batches: Enhancing Self‑Supervised Learning in Image Classification Through Representative Batch Curation* | 使用 **Fréchet ResNet Distance (FRD)** 对批次进行相似度筛选，去除“坏批次”提升对比学习稳定性。 | 在 STL‑10 获 87.74% / Flower102 获 99.31% Top‑1，展示大幅度提升。 |
| **68** | *
