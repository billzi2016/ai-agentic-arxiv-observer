# 2023-10-31 · cs.CV · Part 1/1

> 论文数：54 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑10‑31 cs.CV 每日研究动态报告**  
（共 54 篇论文，全文基于摘要，未作任何捏造）

---

## 一、热点方向概览

| 热点方向 | 核心关注点 | 代表性技术/模型 | 主要数据集/实验平台 |
|----------|------------|----------------|-------------------|
| **1. 3D 重建与点云感知** | 隐式神经表征、稀疏卷积、层次编码、几何约束 | PINC (p‑Poisson INR)、Refined Equivalent Pinhole Model、HEDNet、ZoomNeXt、UWFormer、FLODCAST、NeRF Revisited、FPO++ | ShapeNet、Waymo Open、nuScenes、Cityscapes、ISPRS‑ZY3、GF7、WHU‑TLC、DFC2019 |
| **2. 多模态视觉‑语言 / 大模型** | 融合语言提示、知识增强、视觉语言模型微调、跨模态生成 | LG‑VQA、CLIP/BLIP‑2、Class‑Incremental with CLIP, CapsFusion、LG‑VQA、InstructBLIP + RAM、SAM、Segment Anything Model、SemanticBoost | A‑OKVQA、Science‑QA、VSR、IconQA、EPIC‑KITCHENS VISOR、MS‑COCO、NoCaps |
| **3. 语义分割 & 领域自适应 / 泛化** | 实时/小模型、注意力融合、半监督、对抗扰动检测、主动学习、监督/无监督联合 | Bilateral Network + Dual‑Guided Attention、UWFormer、DeY‑Net、Annotator、GACE、Dynamic BatchNorm Update、A‑Low‑cost Strategic Monitoring、GACE、DeTTA | Cityscapes、CamVid、SemanticKITTI、SynLiDAR、ISPRS‑ZY3、Medical liver datasets、Real‑world TIR |
| **4. 生成式模型、扩散与降噪** | 图像/视频去莫尔纹、合成医学图、GAN 评价、Stable Diffusion 生成质量 | RawVDemoiré、Diffusion Reconstruction of Ultrasound, SEINE、CapsFusion、SID、Stable Diffusion分析 | RawVDemoiré、COCO、NoCaps、ImageNet、Cityscapes、ULTRA‑US, 3D游戏‑TIR数据 |
| **5. 对抗鲁棒性 & 安全** | 低频/高频扰动、转移攻击、深伪检测、异常监控 | LFAA、SurFake、A‑Low‑cost Strategic Monitoring、Spuriosity Rankings、Dynamic BatchNorm Update | ImageNet、FF++、TIR 数据、GPU/FPGA 故障模型 |
| **6. 医学影像与辅助技术** | CT‑血流建模、血管检测、心脏超声、肌肉体积分割、盲人辅助、乳腺病理描述 | Contrast‑agent deterministic model、View Classification & Object Detection in Cardiac Ultrasound、Muscle volume quantification、A‑Multi‑Modal Foundation Model for pBLV、What a Whole Slide Image Can Tell?、HAP | CTA 数据、Echo 数据、3D MR、WSI 数据、MIT‑A 8、ScanNet |
| **7. 动作 / 手势 / 手部/伪装检测** | 3D 面部动画、手部‑对象分割、伪装目标检测、动作迁移、签语库 | VividTalker、ZoomNeXt、Pose‑to‑Motion、SignAvatars、SemanticBoost、Object‑centric Video Representation | HD‑Face、EPIC‑KITCHENS、HumanML3D、SignAvatars、Ego4D |
| **8. 长尾 / 增量学习** | 多目标优化、图结构、记忆保持、少样本增量 | GBG (Gradient‑Balancing Grouping)、Sample‑to‑Class Graph、Class‑Incremental with CLIP、FPO++、Limited Data‑ViTs | CIFAR‑10‑LT、ImageNet‑LT、Few‑shot class‑incremental benchmarks |
| **9. 其他应用** | 道路危害检测、楼梯感知、AR‑海事搜救、机器人视觉、3D 交互渲染 | YOLOv8 道路危害、StairNet、Thermal‑Infrared Remote Target Detection, FPO++、NeRF Revisited、FPO++ | 实车道路、矢量灯光、ARMA3、乃至 3D 游戏渲染 |

---

## 二、方向细分与代表性工作

### 1. 3D 重建与点云感知

#### 共同挑战
- **稀疏性**：点云在空间上分布极其稀疏，导致特征提取困难。  
- **大尺度与精度**：卫星/航空影像需要兼顾全局几何准确性与局部细节。  
- **几何一致性**：保持梯度/法线的物理属性（如 curl‑free）对表面质量至关重要。  

#### 代表性论文

| 编号 | 题目 & 方法 | 关键创新 | 实验与数据 |
|------|------------|----------|-----------|
| **[1]** | **p‑Poisson surface reconstruction in curl‑free flow** | 将 **p‑Poisson 方程** 直接约束在 SDF 梯度（auxiliary variable）上，加入 **curl‑free** 硬约束；变量拆分提升训练效率。 | 在标准表面重建基准（如 ShapeNet）上实现 **SOTA** 重建质量。 |
| **[2]** | **Refined Equivalent Pinhole Model** | 将线阵 CCD 的 **Rational Functional Model** 等价化为 **Pinhole Camera Model**，首次推导误差公式并提出 **多项式图像精炼**（最小二乘） | 四套卫星影像（WHU‑TLC、DFC2019、ISPRS‑ZY3、GF7）验证 **图像尺寸** 与精度的正相关。 |
| **[10]** | **HEDNet** | **Encoder‑Decoder** 框架在稀疏卷积基础上实现长程依赖捕获；专门设计 **large‑kernel** 与 **跨层注意力** 的层级块。 | Waymo Open、nuScenes 上取得 **最高** 检测精度，且计算效率保持竞争。 |
| **[7]** | **ZoomNeXt** | **统一协作金字塔网络**，模拟人类“放大‑缩小”观察；多头尺度融合 + **不确定性感知 loss**；同时适用于 **图像/视频 COD**。 | 在多个 COD 基准（CAMO、COD10K、VideoCOD）显著领先。 |
| **[40]** | **NeRF Revisited** | 通过 **piecewise‑linear density** 改写体积渲染积分，解决 **quadrature instability**，提升纹理锐度与几何重建。 | 兼容现有 NeRF 系统，实验显示 **更平滑、鲁棒** 的渲染。 |
| **[45]** | **FPO++** | 对 **Fourier PlenOctrees** 进行密度编码的 **Fourier‑based压缩适配**，并通过 **周期性放宽** 的数据增强降低压缩伪影。 | 合成与真实动态场景均得到 **显著** 质量提升。 |
| **[41]** | **HAP** | 在 **masked image modeling** 中引入 **human‑part 先验** 来指导掩码；并采用 **结构不变对齐 loss**。 | 在 11 项人体感知任务（Re‑ID、姿态、属性等）实现 **SOTA**。 |

> **趋势解读**：  
> 1. **几何约束显式化**（curl‑free、p‑Poisson）正成为提升隐式表面质量的关键。  
> 2. **层次 Encoder‑Decoder** 与 **大核/自注意力** 组合，使得稀疏点云的长程信息捕获更高效。  
> 3. **体积渲染公式的数学重构**（如 NeRF Revisited）正从根本上解决数值不稳定性，为后续网络改进提供统一接口。  

### 2. 多模态视觉‑语言 & 大模型

#### 共同挑战
- **知识缺失**：纯视觉特征难以回答需要常识或世界知识的问答。  
- **跨模态对齐**：需要把自然语言提示转化为视觉模型可利用的“prompt”。  
- **稀缺标注**：尤其在盲人辅助、手语 3D 生成等任务中，大规模标注极其昂贵。  

#### 代表性论文

| 编号 | 题目 & 方法 | 关键创新 | 实验与数据 |
|------|------------|----------|-----------|
| **[4]** | **Language Guided VQA (LG‑VQA)** | 将 **rationale / caption / scene graph** 等语言指导作为 **prompt** 注入 CLIP / BLIP‑2；在 A‑OKVQA、Science‑QA、VSR、IconQA 上提升 **7.6% / 4.8%**。 | 代码公开，促使更多研究采用 **轻量语言嵌入**。 |
| **[23]** | **Class Incremental Learning with Pre-trained Vision‑Language Models** | 在 CLIP 上添加 **Linear / Self‑attention Adapter** 或 **Prompt Tuning**；提出 **参数保持** 机制防止灾难性遗忘。 | 多个增量学习基准均取得 **显著** 超越 SOTA。 |
| **[30]** | **CapsFusion** | 利用 **大语言模型** 合并 Web 图文对与 **合成 caption**，解决 **Scalability Deficiency** 与 **World Knowledge Loss**。实验表明在 COCO、NoCaps 上 **CIDEr 提升 18+** 分。 | 大幅降低训练成本（仅 11‑16×）并提升知识深度。 |
| **[9]** | **A Multi‑Modal Foundation Model for Blindness & Low Vision** | 使用 **RAM**（Recognize Anything）进行全图对象标记，结合 **InstructBLIP** 通过 **prompt engineering** 生成环境描述与风险警示。 | 在室内外数据集上实现 **精准对象识别 + 风险提醒**。 |
| **[28]** | **SignAvatars** | 收集 70k 视频、8.34M 帧的 **3D 手语** 数据；自动化 **mesh、姿态、面部、关键点** 注释管线；提供 **SLR** 与 **SLP** 双任务基准。 | 为 **Deaf/Hard‑of‑hearing** 社群提供首个大规模 3D 手语库。 |
| **[31]** | **FLODCAST** | 多模态（光流 + 深度） **循环网络**；共享特征提升两种预测的相互协同；在 **Cityscapes** 上取得 **state‑of‑the‑art**。 | 同时提升 **后续分割预测** 的准确性。 |

> **趋势解读**：  
> 1. **语言提示（prompt）** 已成为跨模态强化的核心手段，能够在不改动原有视觉 backbone 的情况下显著提升性能。  
> 2. **大模型微调 vs. 零样本**：通过 **Adapter / Prompt** 方案，在增量学习和新任务适配方面展示了 **高效的参数利用率**。  
> 3. **跨行业应用**（盲人辅助、手语 3D、航天影像）正逐渐将大模型技术向社会福祉延伸。  

### 3. 语义分割、域自适应与鲁棒性

#### 共同挑战
- **实时性 vs. 精度**：自动驾驶与嵌入式系统要求 **毫秒级** 推理。  
- **跨域分布偏移**：从合成到真实、从昼光到夜光、从不同传感器模态的转移。  
- **标签稀缺**：医学/工业场景常只有少量标注。  

#### 代表性论文

| 编号 | 题目 & 方法 | 关键创新 |
|------|------------|----------|
| **[8]** | **UWFormer** | **Multi‑scale Transformer** + **Nonlinear Frequency‑aware Attention**；半监督训练 + **Subaqueous Perceptual Loss** 产生可靠伪标签。 |
| **[18]** | **Bilateral Network with Residual U‑blocks & Dual‑Guided Attention** | 用 **Dual‑Guided Attention** 替代传统多尺度融合；只需 **近线性** 复杂度，即可获得 **实时** 语义分割。 |
| **[17]** | **Annotator** | **Voxel‑centric online selection** + **Voxel Confusion Degree**（VCD）衡量局部拓扑；在 **AL / ASFDA / ADA** 三种场景下仅标记 **5 voxels/scan** 即达 **87‑94%** 完全监督水平。 |
| **[20]** | **GACE** | 对 **黑盒 LiDAR 检测器** 注入 **几何感知置信度增强**，聚合目标几何属性与空间关系，提高行人/骑行者的检测置信度。 |
| **[24]** | **A Low‑cost Strategic Monitoring Approach** | 仅监测 **2 hidden layers** 的 **quantile markers**，实现 **96% 精度 / 98% 召回** 的异常检测，计算开销仅 **0.3%**。 |
| **[37]** | **Dynamic BatchNorm Statistics Update** | 先在 **频域** 检测腐蚀类型，再 **动态更新 BN 统计**；在 CIFAR‑10‑C、ImageNet‑C 上提升 **8% / 4%**。 |
| **[15]** | **From Denoising Training to Test‑Time Adaptation (DeTTA)** | 在 U‑Net 基础上加入 **auxiliary denoising decoder**，实现 **domain‑generalizable** 肝脏分割；Test‑time 进一步自适应。 |
| **[38]** | **Addressing Limitations of State‑Aware Imitation Learning** | **Multi‑stage Vision Transformer** 引入 **state token**，显著降低 “惯性” 问题，并提高离线/在线一致性。 |
| **[39]** | **StairNet** | 515k *stairs* 图像标注 + 多种轻量网络（2D/3D CNN、ViT、CNN‑LSTM）实现 **98.8%** 分类准确，部署至智能眼镜（1.5 s）与 GPU（2.8 ms）上。 |

> **趋势解读**：  
> 1. **轻量注意力/结构先验**（Dual‑Guided Attention、Residual U‑blocks）在保证 **实时性** 的同时提升精度，正成为移动/嵌入式视觉的首选设计。  
> 2. **主动学习 + 结构化查询**（Annotator）显示在大规模点云标注场景下 **成本降至 1% 以下** 仍保持高性能。  
> 3. **跨模态自适应**（GACE、DeTTA、Dynamic BN）表明 **几何信息** 与 **输入统计自适应** 是提升鲁棒性的主流思路。  

### 4. 生成式模型与图像/视频恢复

| 编号 | 题目 & 方法 | 关键创新 |
|------|------------|----------|
| **[22]** | **Recaptured Raw Screen Image and Video Demoiréing** | **颜色分离特征分支** + **通道/空间调制**，并构建 **RawVDemoiré** 数据集；在原始 Raw 域中去除屏幕 Moiré，取得 **SOTA**。 |
| **[33]** | **Diffusion Reconstruction of Ultrasound Images** | 将 **DDRM** 与 **线性直接模型** 结合，引入 **超声物理先验**；利用 **多样本方差** 评估不确定性。 |
| **[42]** | **SEINE** | **短‑至‑长视频扩散模型**，通过 **随机遮罩** 生成自然过渡；提出 **时序一致性、语义相似、文本‑视频对齐** 三大评测指标。 |
