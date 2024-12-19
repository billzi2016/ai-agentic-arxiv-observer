# 2024-12-18 · cs.CV · Part 1/1

> 论文数：119 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑12‑18 计算机视觉（cs.CV）每日研究动态报告**  
（共 119 篇论文）  

---

## 1️⃣ 热点方向概览

| 热点主题 | 涉及篇数 | 研究动机 | 主要技术趋势 |
|---|---|---|---|
| **单目深度/深度完成** | 3（Marigold‑DC、Zero‑Shot LLIE、Zero‑Shot Metric Depth） | 传统深度估计‑深度完成依赖大规模标注或稀疏深度，跨域鲁棒性不足。 | ① **预训练扩散/扩散先验**（Marigold‑DC、Zero‑Shot LLIE） ② **测试时引入稀疏约束**（Marigold‑DC） ③ **无需微调的几何重标定**（Zero‑Shot Metric Depth） |
| **低光/噪声图像恢复** | 4（Zero‑Shot LLIE、DarkIR、VIIS、Distilled 3D LUT Fusion） | 夜间/低光拍摄导致噪声、曝光不足、颜色失真。 | ① **跨模态信息融合**（VIIS 融合红外） ② **轻量 CNN‑Attention 结构**（DarkIR） ③ **零样本扩散先验**（Zero‑Shot LLIE） |
| **3‑D 人体姿态 / 手部 / 3‑D 检测** | 7（MaskHand、Pre‑training Density‑Aware Pose Transformer、FlexPose、ConDo、Look Inside、Level‑Set Parameters、M$^3$‑VOS） | 人体/手部姿态在单目、LiDAR、稀疏点云下仍极具歧义。 | ① **离散姿态 token 化**（MaskHand VQ‑MANO） ② **密度感知 Transformer**（DAPT） ② **姿态分布少量标注迁移**（FlexPose） ③ **持续域扩展**（ConDo） ④ **新形状表示(Level‑Set)** |
| **视频时序理解** | 7（FlashVTG、QUAG、T$^3$‑S2S、Temporal Feature Layering、VideoDPO、TRecViT、JOINT CO‑Speech） | 视频检索、时序分割、视频生成对多模态特征、时序一致性要求更高。 | ① **层级特征分层**（FlashVTG TFL） ② **跨模态查询‑聚焦**（QUAG） ③ **训练‑免费 Triplet Tuning**（T$^3$‑S2S） ④ **单步扩散 + Avatar 判别器**（OSA‑LCM） ⑤ **因果递归 Transformer**（TRecViT） |
| **跨域 / OOD 检测与域泛化** | 5（TARDIS、SEREP、S‑F3D、Self‑Feedback Training、Dynamic Adapter） | 实际部署常遭遇数据分布漂移，需不依赖 OOD 样本的检测或无监督适配。 | ① **后置 surrogate label**（TARDIS） ② **自监督特征一致性**（S-F3D） ③ **损失平坦化一致**（SFT） ④ **动态 adapter 生成**（DASD） |
| **扩散模型新范式** | 9（Marigold‑DC、Zero‑Shot LLIE、OSA‑LCM、Text2Relight、VIIS、Object Style Diffusion、FlashVTG、VideoDPO、AKiRa） | 扩散在图像/视频生成、对齐、光照、畸变、风格转移等方面的“free‑lunch”式效果被放大。 | ① **利用大模型先验**（Marigold‑DC、Zero‑Shot LLIE） ② **单步采样+判别器**（OSA‑LCM） ③ **条件学习的 Query‑Based 控制**（QueryCDR、AKiRa） ④ **跨模态信息融合**（VIIS） |
| **3‑D 场景表示和渲染** | 6（Turbo‑GS、Level‑Set Parameters、RelationField、GAGS、GraphAvatar、TopView） | 从稀疏点云或神经场到高质量渲染、姿态、几何分析，对实时性和存储效率提出新需求。 | ① **稀疏渲染/收敛预算**（Turbo‑GS） ② **参数化 Level‑Set**（Level‑Set） ③ **关系抽取**（RelationField） ④ **高效 GNN‑Gaussian 生成**（GraphAvatar） |
| **多模态检索 / 跨语言** | 4（DASD、Dynamic Adapter、QueryCDR、Dynamic Semantic VSLAM） | 视觉‑语言、跨语言、视觉‑音频协同检索需求增长。 | ① **动态 Adapter**（DASD） ② **查询驱动的可控畸变矫正**（QueryCDR） |
| **少标注 / 自监督** | 9（FlexPose、Hybrid Data‑Free KD、CoE‑DG、Prompt Categories Clustering、Hybrid CNN‑LSTM CSI Localization、CCIL、Pixel‑Level VEL、Learnable Prompt SAM、Hybrid CNN‑LSTM Indoor Localization） | 标签稀缺是大多数真实场景的常态。 | ① **小标注姿态生成**（FlexPose） ② **混合数据蒸馏**（HiDFD） ③ **半监督检测+报告生成**（CoE‑DG） ④ **Prompt‑驱动的弱监督分割**（PCC） |
| **安全与鲁棒性** | 6（Face Cloaking、Adversarial NIR Attack、Hallucination Suppression Nullu、Optical Aberration Calibration、Defensive Suffix LLM、Robust Tracking Mamba） | AI 在监控、自动驾驶、生成式媒体中的安全隐患日益显现。 | ① **细粒度人脸干扰**（Novel AI Camera Camouflage） ② **红外攻击**（AdvNIR） ③ **投射空间剔除幻觉**（Nullu） ④ **光学先验校准**（Optical Aberration） ⑤ **防御后缀**（Defensive Suffix） ⑥ **Mamba‑Token 时序学习**（Robust Tracking） |

---

## 2️⃣ 代表性工作深度剖析

### 2.1 Marigold‑DC：Zero‑Shot 单目深度完成  
- **核心思想**：把深度完成视为**图像条件的深度图生成**，利用已在大规模单目深度估计上预训练的 **latent diffusion model**，在扩散迭代期间通过 **test‑time optimization** 将稀疏深度测量注入噪声去噪过程。  
- **创新点**  
  1. 重新定义任务：从“稀疏深度 inpainting” → “稀疏约束的稠密深度推断”。  
  2. **稀疏观测作为梯度约束**，同步于扩散的 denoising 步骤。  
  3. 零样本跨域：在 NYU、KITTI、Matterport 等多环境上均表现出 **接近上限** 的完成质量。  
- **实验**：对极度稀疏（<1%）和不规则分布均保持稳健；对全新室外场景（无人机航拍）也几乎不降级。

### 2.2 Zero‑Shot Low‑Light Image Enhancement (LLIE)  
- **核心思想**：直接把**预训练的 text‑to‑image diffusion prior**（如 Stable Diffusion）视作光照先验，利用模型内部的特征空间对低光图像进行 **无梯度、零调参** 的恢复。  
- **关键点**  
  - 完全不需要任何额外的优化或微调；只需在推理阶段把低光图像输入 diffusion prior 并读取去噪特征。  
  - 同时在 **Auto White Balance (AWB)** 任务上实现了 **SOTA** 水准，说明颜色校正信息同样被 latent diffusion 捕获。  
- **意义**：提供了一个“一键免费”方案，极大降低了低光增强在实际产品化中的部署门槛。

### 2.3 FlashVTG：视频时序定位（VTG）新框架  
- **任务**：在未剪辑的长视频中，根据自然语言定位 **Moment Retrieval (MR)** 与 **Highlight Detection (HD)**。  
- **技术亮点**  
  1. **Temporal Feature Layering (TFL)**：用多尺度时间卷积层代替稀疏 decoder query，捕获细粒度的短时段变化。  
  2. **Adaptive Score Refinement (ASR)**：利用相邻时段上下文对预测分数进行二次校正，克服了仅凭单独片段评分的局限。  
  3. **无额外训练成本**的改进，使整体 **mAP** 在 QVHighlights 上分别提升 **5.8% (MR)** 与 **3.3% (HD)**，短时段检索提升至原 SOTA 的 **125%**。  

### 2.4 MaskHand：生成式手部网格恢复  
- **目标**：从单张 RGB 图像重建 3D 手部网格，解决 **2D→3D 歧义** 与 **自遮挡**。  
- **方法**  
  - **VQ‑MANO**：通过离散化的姿态 token 编码手部关节空间。  
  - **Context‑Guided Masked Transformer**：随机遮盖姿态 token，学习 **条件化的联合分布**（图像上下文 + 2D 关键点）。  
  - **Confidence‑guided sampling**：在推理时依据 token 置信度采样，得到低不确定性的网格。  
- **结果**：在 FreiHand、HO-3D 等公开基准上 **SOTA**，且在真实世界“wild” 图像中保持 **鲁棒**（遮挡、光照变化）。

### 2.5 Pre‑training a Density‑Aware Pose Transformer (DAPT)  
- **任务**：利用单帧 LiDAR 点云完成 **3D 人体姿态估计**。  
- **创新**  
  - **Density‑Aware**：引入 **joint anchors + exchange module**，使网络在点云密度变化（稀疏/密集）下仍能提取稳定关键点特征。  
  - **1D heatmap** 直接回归关键点位置，避免了后处理的 SMPL 优化。  
  - **大规模合成 LiDAR 人体数据**（随机采样姿态、遮挡模拟）用于 **预训练**，显著提升真实数据（Waymo、SLOPER4D）上的 MPJPE。  
- **表现**：在 Waymo 上比 LPFormer 低 10.0 mm，在 SLOPER4D 上比 PRN 低 20.7 mm。

### 2.6 FlexPose：姿态分布适配  
- **关键假设**：不同数据集的姿态分布本质上是 **相同的几何结构 + 不同的全局变换**（枢轴、旋转、骨长比例）。  
- **实现**  
  - 将 2D 关键点坐标视作 **Skeleton Image**，在 **预训练姿态生成器**（已学到基础姿态 prior）上仅微调 **少量线性层**（负责全局仿射变换），即可迁移到新分布。  
  - 只需 **极少量标注**（数十张）即可合成任意数量的匹配姿态。  
- **实验**：在跨数据集（COCO→MPII、Human3.6M→PW3D）上均取得 **SOTA**，显著优于传统 GAN/VAEs 的姿态迁移。

### 2.7 ConDo：持续域扩张用于 APR  
- **背景**：**Absolute Pose Regression (APR)** 对环境变化极为敏感。  
- **方案**  
  - 持续收集 **未标注的推理数据**，使用 **scene‑agnostic 本体定位器** 作为教师，进行 **知识蒸馏**。  
  - **均匀采样历史+新数据**，保持对旧环境的记忆，同时适应新姿态/天气/几何变化。  
- **结果**：在长期变化的真实城市街景基准上，定位误差从 **14.8 m** 降至 **1.7 m**（>7×），且 **25×** 的训练时间优势相当于完整重新训练。

### 2.8 TARDIS：大规模地球观测 OOD 检测  
- **核心**：在没有 OOD 样本的前提下，利用 **ID 特征空间的内部聚类** 生成 **surrogate OOD label**。  
- **流程**  
  1. 预训练模型 + ID 数据 → 取 **内部激活** 构造特征分布。  
  2. 对于未知分布 **WILD**，通过特征距离划分为 **surrogate ID / OOD**。  
  3. 训练 **二分类器**（post‑hoc）完成 OOD 检测。  
- **评估**：在 EuroSAT 与 xBD 的 17 种分布漂移场景中，13 场景接近上界；在 **Fields of the World** 大规模部署中提供了可视化的模型行为洞察。

### 2.9 VideoDPO：面向视频扩散的 Preference Alignment  
- **问题**：文本‑视频生成往往不满足用户 **视觉质量 + 语义一致** 两方面偏好。  
- **方法**  
  - 从 **OmniScore**（融合视觉质量评分 + 文本‑视频语义相似度）出发，构造 **成对偏好数据**。  
  - 采用 **Direct Preference Optimization (DPO)** 在视频扩散模型上直接微调 **奖励模型**，无需 RL‑style 策略梯度。  
- **结果**：在 **VBench** 与 **MSVD‑Eval** 上同步提升 **视觉质量** 与 **语义对齐**，相较普通 DPO 改进约 **12%**。

### 2.10 其他值得关注的创新趋势  

| 方向 | 新颖技术 | 潜在影响 |
|---|---|---|
| **可控畸变校正** | Query‑Based Controllable Distortion Rectification (QueryCDR) 通过 **Distortion‑aware Learnable Queries** 实现多畸变度的零重新训练控制。 | 为车载、AR 镜头等需要灵活畸变纠正的场景提供“一键可调”方案。 |
| **跨模态纹理/光照合成** | Text2Relight（文本驱动光照）与 VIIS（可见+红外信息合成） | 为 **光照仿真**、**夜间监控**、**工业检测** 引入可解释、可控的光照/信息增益。 |
| **高效 3‑D 高斯渲染** | Turbo‑GS（稀疏渲染 + 收敛预算）  & GraphAvatar（GNN 生成 3D Gaussian） | 大幅降低 3‑D 场景 **训练/存储** 成本，使实时 **Neural Radiance Field** 在移动端可能。 |
| **混合数据蒸馏** | Hybrid Data‑Free Distillation (HiDFD) 只用 **120×** 少量真实数据即可达到 SOTA，解决真实数据难收集的问题。 |
| **大模型安全** | Nullu 通过 **HalluSpace 投影** 消除视觉‑语言模型的 hallucination；防御后缀（Defensive Suffix）在 LLM 中降低对抗攻击成功率。 |
| **自监督/弱监督标注** | Prompt Categories Clustering (PCC) 使用 LLM 生成 **类别聚类** 促进 WSSS；CoE‑DG 将检测与报告生成 **双向信息流**；Learnable Prompt SAM‑Distillation (KnowSAM) 让 SAM 成为医用分割的教师网络。 |

---

## 3️⃣ 细分主题与论文列表（按技术路线划分，便于快速定位）

### 3.1 单
