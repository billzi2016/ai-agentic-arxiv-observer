# 2023-10-05 · cs.CV · Part 1/1

> 论文数：55 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑10‑05 cs.CV 日研动态报告  
**总览**：本日共收录 55 篇 cs.CV 预印本，涵盖 **扩散模型高效化 & 多模态生成**、**跨模态感知（视觉‑语言‑音频‑点云）**、**医学影像/组织学分析**、**3D 感知与姿态估计**、**领域适应与鲁棒性提升**、**少样本/增量学习**、**模型压缩与加速** 等七大热点。以下按照热点划分，对每篇论文的核心贡献、技术要点、实验对象与应用场景进行归纳，并在每个热点中先概括共性，再点出各篇的差异与亮点，最后给出趋势性解读。报告全部基于摘要原文，未进行任何捏造。

---

## Ⅰ 热点一：**扩散模型的高效化与多模态生成**  

### 1. 代表性工作概览  

| 编号 | 论文标题 | 关键技术 | 目标任务 | 实验数据/指标 |
|------|-----------|----------|----------|----------------|
| **[1]** | EfficientDM: Efficient Quantization‑Aware Fine‑Tuning of Low‑Bit Diffusion Models | QALoRA（低秩适配器量化感知）＋数据‑free 蒸馏、scale‑aware 优化、时间学习步长量化 | 将扩散模型 4‑bit 量化，保持生成质量 | LDM‑4 在 ImageNet 256×256 上 sFID 增加 0.05；量化速度提升 16.2× |
| **[10]** | Denoising Diffusion Step‑aware Models | 进化搜索得到的多规模网络池，实现“步骤感知”网络切换 | 降低 DDPM 每一步的计算量 | CIFAR‑10 计算削减 49%，CelebA‑HQ 61%，ImageNet 76%（不损失质量） |
| **[14]** | Realistic Speech‑to‑Face Generation with Speech‑Conditioned Latent Diffusion Model with Face Prior | 语音条件的 Latent Diffusion + 对比预训练的语音/人脸编码器 + 统计人脸先验 | 从语音合成逼真人脸 | AVSpeech / VoxCeleb 上余弦距离提升 32.1‑32.7 |
| **[25]** | Kandinsky: an Improved Text‑to‑Image Synthesis with Image Prior and Latent Diffusion | 先训练 CLIP 文本→图像 embedding 的 Image Prior，再用改进的 MoVQ 作为 VAE；3.3B 参数 | 高质量文本到图像生成（含融合、局部编辑） | COCO‑30K FID 8.03，居开源排行榜首位 |
| **[42]** | Aligning Text‑to‑Image Diffusion Models with Reward Backpropagation | 通过梯度回传直接对奖励函数（语义对齐、审美、压缩性等）进行微调；低秩适配器 + checkpointing | 让扩散模型在特定下游奖励下更好 | 与 RL‑based 方法相比收敛更快、奖励更高 |
| **[43]** | ContactGen: Generative Contact Modeling for Grasp Generation | 生成式接触图 (contact map / part map / direction map) + 基于模型的优化 | 从物体条件生成多样、几何可行的手‑物接触与抓取 | 实验展示对多种物体的高保真、丰富抓取 |
| **[55]** | Parking Spot Classification based on surround view camera system | 采用 YOLOv4 + 多边形包围盒模型，针对全景鱼眼摄像头 | 区分普通/电动车/残障停车位 | 在自动泊车场景中实现高精度分类 |

> **共性**：均围绕 **扩散模型**（或其变体）提升 **生成质量、计算效率或可控性**；通过 **条件化**（文本、语音、姿态、奖励）或 **网络结构裁剪**（step‑aware、低秩适配器）实现 **高效推理**。  
> **差异**：  
> - **[1]** 关注 **量化**（低位、无数据）并引入 **QALoRA**；  
> - **[10]** 通过 **进化搜索** 为不同采样步挑选 **规模不同的网络**；  
> - **[14]** 把 **语音-人脸跨模态对应** 与 **扩散先验** 结合；  
> - **[25]** 引入 **Image Prior** 与 **MoVQ**，实现 **文本‑图像‑编辑** 多模态功能；  
> - **[42]** 直接 **反向传播奖励**，省去高方差 RL；  
> - **[43]** 将 **接触图生成** 融入 **grasp 规划**，突破纯视觉生成的局限。  

### 2. 趋势解读  

1. **扩散模型向“轻量‑可控”方向演进**：量化（[1]）、步骤感知（[10]）以及低秩适配器（[42]）表明社区正在解决部署瓶颈。  
2. **跨模态条件化**（语音→人脸、文本→图像、文本→3D 场景）正成为主流，体现了 **“语义桥梁”** 的价值。  
3. **生成式表示的任务化**（接触图、停车位分类）显示扩散模型正在从“通用图像生成”转向 **特定行业需求** 的高效解决方案。  

---

## Ⅱ 热点二：**跨模态感知与多模态融合**  

### 1. 文本‑图像 / 视觉‑语言  

| 编号 | 论文 | 关键技术 | 任务 | 数据/评估 |
|------|------|----------|------|-----------|
| **[5]** | Expedited Training of Visual Conditioned Language Generation via Redundancy Reduction | 逐步合并相似视觉 token、避免模型坍塌、单损失框架 | 加速视觉‑语言大模型（BLIP‑2 类型）预训练 | 训练加速 5 倍，使用 1/10 数据仍接近 SOTA |
| **[6]** | Can pre‑trained models assist in dataset distillation? | 探索 PTM 初始化、架构、训练轮次、领域匹配对 DD 的影响 | 用 PTM 引导 Dataset Distillation（DD） | 多模型实验表明模型多样性提升 DD 效果，跨架构泛化提升 |
| **[7]** | Investigating the Limitation of CLIP Models: The Worst‑Performing Categories | 定义 Class‑wise Matching Margin (CMM)，利用 LLM 丰富低表现类描述，构建加权 Prompt Ensemble | 改善 CLIP 最差类别的零样本识别 | 在 ImageNet worst‑10 类上从 0% 提升到 5.2% |
| **[21]** | Robustness‑Guided Image Synthesis for Data‑Free Quantization | 基于特征与预测层面的一致性度量，优化生成图像的鲁棒性与多样性 | 为 data‑free 量化提供高质量合成数据 | 在多个量化基准实现 SOTA |
| **[27]** | Exploring DINO: Emergent Properties and Limitations for Synthetic Aperture Radar Imagery | 在 SAR 上预训练 ViT‑DINO，分析注意力图与 token 表征的价值 | SAR 地表覆盖分类 | 小幅提升（≈2%），重点在 attention map 的可解释性 |
| **[40]** | Leveraging Unpaired Data for Vision‑Language Generative Models via Cycle Consistency | ITIT 框架：图‑文双解码 + 循环一致性，引入大规模单模态数据 | 在极少配对数据（3M）上实现与大规模配对同等性能 | 文本‑图像生成、图像‑文本互转均达 SOTA |
| **[42]** | AlignProp (见热点一) | 通过奖励梯度回传对扩散模型进行对齐 | 与 [5]、[40] 同属对齐/调优的视觉‑语言任务 | 见热点一 |
| **[44]** | Improved Baselines with Visual Instruction Tuning | 对 LLaVA 采用 CLIP‑ViT‑L‑336px + MLP 投影，加入学术任务 VQA 数据进行微调 | 大型多模态模型的轻量指令微调 | 13B 参数模型在 11 项基准均刷新 SOTA，仅 1.2M 数据、1 天训练 |
| **[53]** | Beyond Random Augmentations: Pretraining with Hard Views | 选取 “hard” view 对比对，提升 SSL 预训练效果 | DINO、SimSiam、iBOT、SimCLR 等在 ImageNet‑1k 上提升 | DINO ViT‑B/16 线性评估 78.8%（+0.6%） |

> **共性**：围绕 **视觉‑语言对齐**、**数据效率** 与 **模型鲁棒** 三大目标展开。多数工作采用 **大模型 + 微调/轻量适配层** 的范式（[5]、[40]、[44]），或 **利用已有 PTM**（[6]、[21]）提升数据稀缺场景的性能。  
> **差异**：  
> - **[5]** 用 **冗余消除** 直接在单阶段训练中加速；  
> - **[6]** 从 **Dataset Distillation** 视角审视 PTM 的帮助；  
> - **[7]** 专注于 **CLIP 最差类别** 的诊断与 Prompt 改进；  
> - **[21]** 关注 **生成数据的鲁棒性**，提供 data‑free 量化方案；  
> - **[27]** 将 **自监督 DINO** 拓展到 **SAR**，探讨跨域可迁移性；  
> - **[40]** 引入 **循环一致性** 让单模态海量数据参与训练；  
> - **[44]** 通过 **视觉指令微调** 展示 **小数据高效** 的可行性；  
> - **[53]** 则是 **SSL** 视角，强调 **hard view** 对预训练的提升。

### 2. 音频‑视觉融合  

| 编号 | 论文 | 关键技术 | 任务 |
|------|------|----------|------|
| **[23]** | Multi‑Resolution Audio‑Visual Feature Fusion for Temporal Action Localization | 多分辨率音视频特征融合、层级门控交叉注意力 | 精细的动作起止定位（TAL） |
| **[46]** | Integrating Audio‑Visual Features for Multimodal Deepfake Detection | 将音频与视频特征细粒度融合，构造四类标签进行二分类 | 深度伪造检测（跨域、跨模态） |

> **共性**：两篇均探讨 **音频信息在视觉任务中的增益**，采用 **跨模态注意力/特征拼接**。  
> **差异**：**[23]** 聚焦 **时序定位** 需要精准的时间对齐；**[46]** 关注 **伪造检测**，强调 **模式间不一致** 为判别依据。

### 3. 点云/3D 视觉  

| 编号 | 论文 | 关键技术 | 任务 |
|------|------|----------|------|
| **[13]** | CSI: Enhancing the Robustness of 3D Point Cloud Recognition against Corruption | Critical Subset Identification (density‑aware sampling + self‑entropy minimization) | 让点云分类在噪声/腐蚀下更稳健 |
| **[18]** | OpenPatch: a 3D patchwork for Out‑Of‑Distribution detection | 从预训练点云模型抽取 patch 表征，基于 “单类重构” 判别 OOD | 3D 语义 OOD 检测 |
| **[30]** | 3D‑Aware Hypothesis & Verification for Generalizable Relative Object Pose Estimation | 多假设生成 + 3D 变换验证，利用 3D 表征 | 单视角相对姿态估计（跨类） |
| **[32]** | BID‑NeRF: RGB‑D image pose estimation with inverted Neural Radiance Fields | 在 iNeRF 上加入深度损失、序列图像 loss、去层级采样 | 提升 NeRF‑based 位姿估计收敛速度与容错范围 |
| **[35]** | High‑Degrees‑of‑Freedom Dynamic Neural Fields for Robot Self‑Modeling and Motion Planning | 基于 2D 视图（带相机位姿）学习高 DOF 动态神经密度场 | 机器人自建动力学模型、规划 |
| **[20]** | FreeReg: Image‑to‑Point Cloud Registration Leveraging Pretrained Diffusion Models and Monocular Depth Estimators | 使用预训练扩散模型提取 “diffusion features” + 单目深度生成的几何特征 | 跨模态配准（无需专门训练） |
| **[41]** | Robust Novelty Detection through Style‑Conscious Feature Ranking (Stylist) | 基于大型预训练模型的特征风格剔除 | 3D OOD / novelty 检测（侧重风格变化） |
| **[45]** | WLST: Weak Labels Guided Self‑training for Weakly‑supervised Domain Adaptation on 3D Object Detection | 融合 2D 框生成的 3D 伪标签，引入自训练 | 3D 检测的弱监督 DA |

> **共性**：均围绕 **点云/3D 表征的鲁棒、跨域或自监督学习**；强调 **对噪声/缺失、跨模态差异的适应**。  
> **差异**：  
> - **[13]** 和 **[18]** 关注 **数据质量/异常检测**，前者为 **鲁棒分类**，后者为 **OOD 判别**；  
> - **[30]** 与 **[32]** 侧重 **姿态/位姿估计**，但前者采用 **hypothesis‑verification**，后者改进 **NeRF** 位置优化；  
> - **[35]** 将 **神经隐式场** 用于 **机器人自模型**（而非普通点云），强调 **高自由度**；  
> - **[20]**
