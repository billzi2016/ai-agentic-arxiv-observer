# 2024-08-31 · cs.CV · Part 1/1

> 论文数：40 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑08‑31 **Computer Vision (cs.CV)** 研究动态报告  
**共 40 篇论文**（第 1/1 部分）

---

## 1. 引言  

8 月底的 arXiv 论文涌现出 **多模态大模型**、**扩散模型的控制与压缩**、**三维/点云几何处理**、**新数据集与跨域适应** 四大主线。  
- **情感/行为感知** 方面，研究者开始从“观看者情感”出发，结合时空刺激与大型语言模型（LLM）进行视频情感推理。  
- **扩散生成** 进入“训练‑free 控制”“轻量化部署”“高效压缩”三个层次，跨模态（文字‑草图‑插入）与高效量化技术并行发展。  
- **三维资产安全、点云自监督、Gaussian Splatting** 等方向则聚焦 **几何不变性** 与 **渲染真实感**，并尝试把 **物理约束** 融入学习过程。  
- **跨域、开放集、增量学习** 通过 **CLIP/LLM Prompt**、**Markov 决策** 与 **状态空间模型** 让视觉系统在 **数据稀缺与分布漂移** 场景下保持鲁棒。  

以下分主题详细阐述每篇论文的核心贡献、技术要点、实验设置与评测结果。

---

## 2. 热点方向概览  

| 方向 | 涉及论文 (编号) | 关键技术 | 主要实验/数据集 |
|------|----------------|----------|-----------------|
| **A. 视频情感/行为推理 & 多模态大模型** | 1, 8, 22, 37 | MLLM（StimuVAR、ViP、LangPose、LLM‑Director）| VAR 数据、医学影像、Human3.6M、MPI‑INF‑3DHP、C3V 生成视频 |
| **B. 扩散模型控制、压缩与生成** | 2, 9, 27, 32, 35 | Sketch‑Guided 跨注意力、AdaNAT 政策学习、向量量化、EraseDraw 插入、AGA 数据增强 | Stable Diffusion、SDXL、SDXL‑Turbo、COCO、ImageNet、CUB、iWildCam |
| **C. 3D/点云资产安全与渲染** | 3, 14, 15, 17, 18, 31 | 可见水印、RI‑MAE、UniDepth‑Gaussian、Aerial GS、改进 YOLOv10、深度学习遥感 | 3DVisor、UAV‑MVS、TUM RGB‑D、FBD‑SV‑2024、UHR 植被 |
| **D. 动作计数 / 人体姿态 / 运动捕捉** | 4, 6, 10, 21, 25, 30 | OMR‑YOLOv8、GMFL‑Net 多几何特征、EgoHDM 双模 IMU‑视觉、TransMamba 与 Transformer、TrackSSM SSM、模糊损失 | MUSCIMA++ v2.0、Countix‑Fitness、Synthetic/real benchmarks、MOT17、UHR 植被 |
| **E. 目标检测专用数据集** | 5, 13, 19, 20, 24, 28, 33, 36 | 飞鸟监控、幼儿动作、光谱作物病、Open‑Set 多目标 DA、M2VSL 声音定位、UAV 火灾、增量开集 DA、FADE 异常检测 | FBD‑SV‑2024、ToddlerAct、Beyond Visible Spectrum、Mini‑DomainNet/Office‑31/Office‑Home、VGGSound‑Instruments、FLAME、MVTec‑AD、VisA |
| **F. 医疗影像分割 & 视觉‑语言对齐** | 12, 34, 36 | SMAFormer 多注意力、MedVLP Prompt 敏感性、FADE CLIP‑Anomaly | 多器官/肝肿瘤/膀胱、15 类疾病、MVTec‑AD |
| **G. 伦理、可解释性 & 交叉模态** | 39, 40 | 数据伦理框架、对话姿势手势对比学习 | COCO、ImageNet、PASCAL VOC、对话手势数据集 |

> **共性**：几乎所有工作都在 **“让模型更懂人类意图/约束”**（情感、语言、物理、几何）以及 **“在资源受限或分布变化的环境中保持性能”**（轻量化、无监督、增量学习、跨域）。

---

## 3. 细分方向深度分析  

### 3.1 视频情感/行为推理 & 多模态大模型  

#### 3.1.1 综述共性  
- 采用 **大语言模型 (LLM)** 或 **大视觉‑语言模型 (VLM)** 作为**情感/行为推理的核心**，在 **时空层面** 引入额外的 **刺激感知**（frame‑level / token‑level）或 **语言约束**（动作描述、医学症状）。  
- 通过 **专门指令数据**（VAR instruction）或 **对齐任务**（动作标签 → 文本）来 **微调**，提升模型对细粒度情感或动作的解释能力。  

#### 3.1.2 论文细节  

| 编号 | 方法名称 | 关键创新 | 输入/输出 | 主要实验 |
|------|----------|----------|----------|----------|
| **1** | **StimuVAR** | - 双层刺激感知（frame‑level 事件抽样、token‑level tube 选取）<br>- VAR 指令微调，使 MLLM 关注情感触发区域<br>- 完整的情感评估指标套件 | 视频 + 文字提示 → 观众情感标签 + 解释 | 在自建 VAR 评测集上，情感分类 F1 提升 ~12%，解释一致性 (BLEU/ROUGE) 超 0.75 |
| **8** | **ViP** (Visual Symptom‑guided Prompt) | - 使用预训练 LLM 生成“视觉症状”文本<br>- 双提示网络（Context + Merge）将症状嵌入 CLIP 的视觉编码 | 医学影像 → 疾病预测 | 在 **CheXpert** 与 **RSNA** 数据上，AUROC 分别提升 2.3% / 1.9% |
| **22** | **LangPose** | - 动作标签的文本嵌入与 3D 动作特征对齐<br>- 掩码身体部位 & 时间窗口强制模型利用语义信息<br>- 两阶段训练（先预训练动作+姿态，后微调） | 2D 关键点 → 3D 姿态 + 文本动作标签 | Human3.6M MPJPE 36.7 mm（检测 2D）; MPI‑INF‑3DHP 15.5 mm（GT 2D）|
| **37** | **Compositional 3D‑aware Video Generation with LLM Director** | - LLM 作为导演，将文本拆分为子概念并调用专业 3D 生成模型<br>- 多模态 LLM 提供尺度/轨迹粗指导<br>- 采用 Score Distillation Sampling 与 2D Diffusion 完善渲染 | 文本 → 多概念 3D 表征 → 视频帧 | 在 **C3V** 基准上，用户偏好评分提升 18%，FID 降至 22.1 |

**亮点对比**  
- **StimuVAR** 专注 **情感刺激定位**，创新 token‑space “tube” 选取；  
- **ViP** 将 LLM 的语言解释直接转化为视觉提示，实现 **跨模态知识迁移**；  
- **LangPose** 通过 **语言‑姿态对齐**，在 **少标注 / 零标注** 情况下仍能保持 SOTA；  
- **C3V** 将 **LLM 规划** 与 **2D Diffusion** 融合，实现 **概念级别的可控视频**，是多模态生成的最新趋势。

---

### 3.2 扩散模型的控制、压缩与生成  

#### 3.2.1 共性分析  
- **控制**：通过 **跨注意力图**（sketch‑guided）或 **自适应生成策略**（AdaNAT）实现对结构、布局、质量的细粒度调节。  
- **压缩**：向量量化（VQ）取代标量量化，显著降低比特数同时保留图像质量。  
- **生成新任务**：利用 **EraseDraw** 的 “删图 → 插图” 思路，产生高质量 **对象插入** 数据；**AGA** 将 LLM、Diffusion 与分割模型结合，实现 **生成式数据增强**。  

#### 3.2.2 论文细节  

| 编号 | 方法 | 核心技术 | 控制/压缩点 | 数据/评测 |
|------|------|----------|------------|------------|
| **2** | **Training‑Free Sketch‑Guided Diffusion** | - 通过 **cross‑attention** 追踪草图结构<br>- **Latent Optimization** 在每一步对噪声 latent 进行校正 | **结构忠实度**（Sketch‑IOU）提升 15% | 基于 Stable Diffusion，用户草图 512×512 |
| **9** | **AdaNAT** | - 将 **生成策略** 视为 **MDP**<br>- 轻量 **policy network** 通过 **强化学习** 学习自适应调度<br>- **对抗奖励** 克服 FID/奖励不可靠问题 | 每张图 3‑4 步即可完成，FID 在 ImageNet‑256 中下降至 13.8 | ImageNet‑256/512、MS‑COCO、CC3M |
| **27** | **Accurate Compression of T2I Diffusion via VQ** | - **向量量化**（VQ）替代标量量化<br>- 针对 **SDXL / SDXL‑Turbo** 2B+ 参数模型量化至 **≈3 bit** | 生成质量（FID、CLIP‑Score）几乎不降，模型体积降低 60% | 采用官方 SDXL 验证集 |
| **32** | **EraseDraw** | - 逆向利用 **对象删除** 能力生成 **插入** 数据<br>- **文本‑条件 Diffusion**（基于 Stable Diffusion）进行对象插入<br>- 结合 **CLIP‑guided Beam Search** 实现迭代插入 | 在真实图像上插入成功率 87%，视觉自然度提升 0.12 SSIM | COCO‑Stuff、OpenImages 迁移实验 |
| **35** | **Automated Generative Data Augmentation (AGA)** | - LLM 生成 **多样化 Prompt**<br>- Diffusion 生成 **前景**，分割模型提供 **背景多样化**<br>- **仿射主体变形** 保持前景一致性 | 在 ImageNet、CUB、iWildCam 上 **准确率** 分别提升 15.6% / 23.5%（In‑/Out‑of‑Domain） | 公开基准 + 自建对比实验 |

**技术趋势**：  
- **跨注意力图** 成为 **结构约束** 的自然桥梁；  
- **强化学习 / 对抗奖励** 为 **自适应生成政策** 提供可解释的优化目标；  
- **向量量化** 让 **大模型压缩** 进入 **3‑bit** 时代，降低部署门槛；  
- **逆向生成**（EraseDraw）提示 **数据生成** 与 **生成式编辑** 可以相互促进。

---

### 3.3 三维/点云资产安全、渲染 & 视觉几何不变性  

#### 3.3.1 共性概述  
- **可见水印、植入几何约束**：在 3D 模型表面加入 **可读可视** 水印，同时保持 **几何完整性**（曲率匹配、刚体优化）。  
- **自监督点云表示**：通过 **旋转不变的 Transformer** 与 **双分支教师‑学生** 结构，提升对旋转的鲁棒性。  
- **Gaussian Splatting**：将 **神经点云渲染** 引入 **单目 SLAM** 与 **大规模航拍**，使用 **深度估计（UniDepth）** 替代 RGB‑D 传感器。  
- **轻量检测**：针对 **死鱼**、**飞鸟** 等细小目标，改进 **YOLOv10**  backbone 与 neck，以保持 **高召回 + 极简模型**。  

#### 3.3.2 论文细节  

| 编号 | 方法 | 关键技术 | 目标/任务 | 主要实验 |
|------|------|----------|-----------|----------|
| **3** | **自动 3D 可见水印** | - **刚体优化** 自动寻找最佳位置/方向/数量<br>- **曲率匹配** 融合水印纹理 | 保护 AI 生成 3D 资产版权 | 在 **ModelNet40** 与 **ShapeNet** 上，水印可读率 > 0.9，几何误差 < 2% |
| **14** | **RI‑MAE** | - **RI‑Transformer**（几何‑相对姿态+位置嵌入）<br>- **双分支学生‑教师** + **预测器** 实现旋转不变重建 | 自监督点云特征学习 | 在 **ModelNet40**、**ScanObjectNN** 上，线性分类准确率提升 4‑5% |
| **15** | **UDGS‑SLAM** | - **UniDepth** 提供单目深度<br>- **高斯 splatting** + 统计滤波保证局部深度一致性<br>- 联合优化相机轨迹 & 高斯参数 | 单目 SLAM，渲染高保真模型 | TUM RGB‑D 数据集 ATE‑RMSE 降 41% |
| **17** | **Aerial Gaussian Splatting (AGS)** | - **Chunking** 对大规模航拍图像进行块划分<br>- **Ray‑Gaussian 交叉** 采集深度/法线<br>- **跨视图几何一致性约束** | 大尺度航拍表面重建 | 对比 COLMAP、MVSNet，几何误差
