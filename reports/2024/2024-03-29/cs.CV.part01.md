# 2024-03-29 · cs.CV · Part 1/1

> 论文数：86 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑03‑29 cs.CV 每日研究动态报告  
**数据来源**：本日 arXiv cs.CV 版块共 86 篇论文（标题 + 摘要），全部逐句阅读后归纳。  
**撰写原则**：  
- 仅依据摘要内容进行阐述，禁止任何凭空猜测。  
- 所有模型、数据集、方法名称均保留原英文（如 **NeRF、Diffusion Model、ViT、CLIP、SAM** 等），不作翻译。  
- 把握每篇工作核心贡献、技术要点、实验场景、使用的数据集或任务，力求信息密度高。  
- 同一研究方向的论文先给出共性概括，再分别列出各篇的独特亮点。  
- 各章节标题统一采用中文，内容面向非专业读者做适度科普解释。  

---  

## 1️⃣ 研究热点概览  

| 序号 | 主题 | 涉及篇数 | 关键技术/数据集 |
|------|------|----------|----------------|
| ①   | 自动驾驶感知与安全评估 | 7 (1,5,30,33,43,20,45) | **PLoc**评估指标、**全几何全景定位**、**3D Gaussian Splatting**、**HO‑Gaussian**、**eTraM** 事件相机、**HARMamba** 轻量 HAR |
| ②   | 神经场 / NeRF 与 3D 重建 | 13 (9,23,24,26,31,62,63,71,80,81,82,84?) | **MI‑NeRF、Stable Surface Regularization、MulFAGrid、NeSLAM、InstantSplat、HO‑Gaussian、Multi‑Level Neural Scene Graph** |
| ③   | 扩散模型 / 视觉生成 | 10 (3,41,53,61,62,70,71,73,74,75) | **StrDiffusion、StegoGAN、Relation Rectification、FreeSeg‑Diff、GDA、InstantSplat、Snap‑it‑Tap‑it‑Splat‑it、FreeSeg‑Diff** |
| ④   | 多模态大模型的公平性、去偏与鲁棒 | 8 (14,16,63,79,80,32,67,68) | **Harvard‑FairVLMed、FairRAG、CC‑Neg、NegLabel、MMStar、UPD、FairCLIP** |
| ⑤   | 医疗影像 / 生物医学视觉 | 6 (6,39,55,74,78,57) | **DR 分类、MedCLIP‑SAM、AgileFormer、CT 呼吸‑motion、Prototype‑based解释** |
| ⑥   | 高效网络结构与轻量化 | 7 (15,18,35,46,48,64,66) | **EfficientMod、SMART‑Pruning、SAM、Sketch‑to‑Architecture、SCB‑Net、ConvPrompt、MTLoRA** |
| ⑦   | 持续学习 / 参数高效微调 | 5 (21,40,55,64,35) | **Continual Adapter Tuning、ECLIPSE、SAM、ConvPrompt、Selective‑Attention‑Modulation** |
| ⑧   | 新型数据集与标注策略 | 5 (1,7,20,59,71) | **ApolloScape‑R、HISF、eTraM、CATSNet、Multi‑weather co‑presence (MePe)** |
| ⑨   | 目标跟踪 / 多模态追踪 | 4 (19,50,69,70) | **Prompt‑modulation TNL、MTMMC、DVIS‑DAQ、Generalized Diffusion Adaptation** |
| ⑩   | 低光 / 视频增强 | 2 (13,46) | **二值化低光原始视频、Sketch‑to‑Architecture（生成式建筑）** |

> **整体趋势**：  
> 1. **安全感知评估**从单纯的精度指标向“**基于物理位置的安全风险度量**”迁移（PLoc）。  
> 2. **神经场与 3D‑GS**继续高速迭代，重点在**少视角 / 稀疏视图**、**实时渲染**和**城市/道路大场景**的可扩展性。  
> 3. **扩散模型**不再仅用于生成，而被用于**语义一致的图像修复、结构引导的图像填充、跨模态检索**等任务。  
> 4. **大模型公平性**从 NLP 迁移到 **视觉‑语言**，出现了**专门的公平性数据集**、**最小化偏见的最优传输方案**以及**对否定语言的理解研究**。  
> 5. **轻量化与可部署**成为硬件受限场景的关键，如**全几何全景定位**、**HARMamba**、**EfficientMod** 等均展示了**毫秒级推理**或 **极低参数量** 的可行性。  

---  

## 2️⃣ 代表性工作深度解读  

### 2.1 自动驾驶感知与安全评估  

| 论文 | 关键创新 | 实验/数据 |
|------|----------|-----------|
| **PLoc** (1) | 首次提出 **基于物理位置的评估指标**（PLoc），通过标注行人所在的行车车道 vs 人行道，强调危险程度的空间差异。 | 重新标注 **ApolloScape‑R**（ApolloScape 的 pedestrian 子集），对 9 大检测模型做 PLoc 评测，发现车道内行人检测准确率显著低于人行道。 |
| **Fully Geometric Panoramic Localization** (5) | 只利用 **2D‑3D 线几何**（不使用视觉描述子），通过 **主方向** 与 **交点** 构建紧凑空间上下文，实现 **千级姿态候选** 毫秒级筛选。 | 在多种 domain shift 场景（相似结构、极端光照）上对比传统 descriptor 方法，定位误差 < 0.5 m，显著降低隐私泄露风险。 |
| **HO‑Gaussian** (30) | 结合 **grid‑based volume** 与 **3D‑GS**，**去除 SfM 点依赖**，加入 **点稠密化** 与 **Gaussian Direction Encoding**（替代 SH）提升远景、天空渲染质量。 | 在 **nuScenes** 与 **Waymo** 城市数据集上实时渲染（> 30 fps），实现 **photo‑realistic** 城市场景，代码公开。 |
| **SGD: Street View Synthesis with Gaussian Splatting and Diffusion Prior** (33) | 将 **Diffusion Model** 作为先验，结合 **LiDAR 深度** 对 **未见视角** 进行正则化，解决 3D‑GS 在稀疏视角下的失真。 | 在 **KITTI‑360** 与 **Argoverse** 的街景合成基准上，显著提升 SSIM/LPIPS，验证对广视角的鲁棒性。 |
| **HGS‑Mapping** (43) | 首次将 **Hybrid Gaussian**（不同属性的 Gaussians）用于 **在线密集建图**，并在 **大规模城市** 场景中实现 **66 % Gaussians** 即可完成 20 % 加速。 | 与传统 NeRF‑based online mapping 对比，地图误差下降 30 %，实时性满足 10 Hz 以上。 |
| **eTraM** (20) | 收集 **10 h 事件相机** 交通监控数据，提供 **2 M** 框标注，覆盖 8 类交通参与体。 | 基于 **RVT、RED、YOLOv8** 等最新检测器评估，夜间和未知场景的 mAP 提升 ≥ 12 %。 |
| **HARMamba** (45) | 轻量 **双向 Mamba** 状态空间模型，用于 **可穿戴传感器** 人体活动识别，参数仅 0.6 M。 | 在 **PAMAP2、WISDM、UNIMIB‑SHAR、UCI** 四数据集上 F1 ≥ 97 %（部分数据集达 99.7 %），显著降低功耗。 |

> **为什么这些工作重要？**  
> - 自动驾驶安全评估已经从“检测率”“AP” 迁向 **真实风险度量**（PLoc），对于法规制定和安全验证尤为关键。  
> - 传统基于特征点/描述子的定位难以在 **隐私受限** 或 **结构相似** 场景中工作，全几何线方法提供了 **“无学习”** 的可靠备选。  
> - **3D‑GS** 与 **Diffusion** 的融合，使得渲染引擎能够在 **稀疏视角、城市大尺度** 场景下保持高保真、实时，直接推动 **虚拟仿真** 与 **数字孪生** 的落地。  

### 2.2 神经场（NeRF）与 3D 重建的快速与少视角突破  

| 论文 | 创新点 | 实验/结果 |
|------|--------|----------|
| **MI‑NeRF** (9) | **单一统一 NeRF** 学习多身份，人脸动态通过 **乘性模块** 对身份信息和非身份信息进行解耦；仅需 **单目视频** 任意长度。 | 在 **talking‑face** 与 **表情迁移** 任务上，比多模型基线训练时间降低 45 %，在未知身份上仍能生成自然表情。 |
| **Stable Surface Regularization (ASDF)** (23) | 引入 **Annealing SDF**（从粗到细）解决 **Eikonal loss** 在少视角下的稀疏信号问题，配合 **grid representation** 与 **单目几何先验**。 | 与 **NeuS、SparseNeRF** 对比，在 **ScanNet** 少视角 (≤ 3 views) 下 **收敛速度提升 45×**，几何误差下降 30 %。 |
| **Grounding and Enhancing Grid‑based Models (MulFAGrid)** (24) | 从 **Grid Tangent Kernel** 理论出发，提出 **MulFAGrid**，在 **2D 图像拟合、3D SDF 重建、Novel View Synthesis** 全面领先。 | 在 **NeRF‑Real** 与 **SDF** 基准上 PSNR 提升 0.8 dB，训练时间下降 20 %。 |
| **DerainNeRF** (26) | 将 **注意力网络** 预测雨滴位置，随后在 **NeRF** 中屏蔽水滴，实现 **雨天场景的去水滴 3D 重建**。 | 在合成 & 真实雨天数据集（10 场景）上，渲染 PSNR 提升 2.3 dB，视觉上几乎去除雨滴痕迹。 |
| **NeSLAM** (31) | **深度完成 + 去噪** 网络为稀疏、噪声 RGB‑D 提供密集先验；采用 **SDF 层次结构** 替代 occupancy；**NeRF‑based 自监督特征跟踪** 提升实时定位。 | 在 **TUM‑RGBD、ICL‑NUIM** 中相对位姿误差下降 35 %，重建细节更完整。 |
| **InstantSplat** (62) | 基于 **大型几何基础模型** 的预训练先验（dense point cloud）初始化，随后 **自监督优化** + **Gauss‑BA** 完成稀疏视角 3D‑GS。 | 在 **Sparse‑View**（5 views）场景下，SSIM 从 0.38 → 0.76，重建速度 **30×** 加速。 |
| **Multi‑Level Neural Scene Graph** (80) | 为 **城市大规模动态场景** 设计 **层级神经场图**，支持 **数千张图像**、**百个快速移动目标** 的分解式表示。 | 在新建的 **Urban‑Dynamic‑NVS** 基准上，PSNR 提升 1.2 dB，渲染帧率提升 2×。 |
| **HO‑Gaussian** (30) 已在 2.1 小节列出，此处补充其 **Hybrid** 设计使得 **城市遥感/道路** 场景的**远景、天空** 也能被高质量渲染。 |
| **HGS‑Mapping** (43) 同样涉及 **Hybrid Gaussian**，但侧重 **在线建图**（实时 SLAM）。 |

> **技术脉络**：从 **全局连续场 (NeRF)** 到 **稀疏离散体 (3D‑GS)**，再到 **Hybrid** 与 **Grid‑based** 的理论分析，当前趋势是 **“高保真 + 超快渲染 + 少视角鲁棒”**，这些成果直接服务于 **自动驾驶仿真、AR/VR、数字城市** 等产业需求。  

### 2.3 扩散模型的语义一致与图像/视频生成  

| 论文 | 主要贡献 | 关键实验/结论 |
|------|----------|--------------|
| **StrDiffusion** (3) | 引入 **结构‑引导** 的扩散模型用于 **图像修补**，将 **稀疏结构** 作为时间‑依赖的引导，解决**语义不匹配**（masked vs unmasked）问题。 | 在 **Places2、CelebA‑Mask** 上 PSNR/LPIPS 优于 SOTA（+0.3 dB PSNR），并提供 **自适应重采样** 判定结构是否可靠。 |
| **StegoGAN** (41) | 通过 **隐写**（在生成图中藏匿不匹配信息）提升 **非双射图像翻译** 的语义一致性，尤其在 **源域缺失目标** 场景下。 | 在 **cityscapes → facades**、**horse→zebra** 等任务上，FID 降低 10 %，且视觉上少出现“幻象”对象。 |
| **Relation Rectification (RR‑Net)** (53) | 用 **异构图卷积网络 (HGCN)** 对 **文本编码** 进行细粒度关系校正（如 “dog on sofa” ↔ “sofa on dog”），不改动原 diffusion 参数。 | 在 **Rel‑Bench**（含倒置关系的 2k 对）上，文本‑图像匹配准确率提升 12 %。 |
| **FreeSeg‑Diff** (37) | **零训练、零标注** 的开放词汇分割：使用 **Stable Diffusion** 特征 + **BLIP** 生成 caption，对特征
