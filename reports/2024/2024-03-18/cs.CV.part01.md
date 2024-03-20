# 2024-03-18 · cs.CV · Part 1/1

> 论文数：147 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑03‑18 cs.CV 当日研究动态报告  

**总览**  
本日共收录 **147** 篇计算机视觉（cs.CV）论文，涉及 **多模态医学预测、3D 重建、扩散模型、视觉‑语言与 LLM、对抗鲁棒性、持续学习、无人机追踪、视觉‑语言模型（VLM）鲁棒性、实例分割、运动预测、数据效率、行业落地** 等十余个热点方向。下面按 **主题划分**，先给出每一方向的 **共性趋势** 与 **技术瓶颈**，随后对每篇论文的 **核心贡献、方法亮点、实验设置与结果** 进行 **一稿多评**，力求让非专业读者也能把握核心要义。

---

## Ⅰ. 多模态医学预测与医学影像分割  

### 1）热点共识  
- **多模态融合仍是提升临床预测性能的首选**，但常见问题是 **模态失衡** 与 **生物学解释缺失**。  
- **结构化几何先验（圆形、球形）** 正在被显式引入，以降低分割自由度、提升旋转不变性。  
- **模型迁移与合并（Model Merging）** 被用于克服医学数据稀缺，尤其是跨任务、跨初始化的合并方法。

### 2）论文概览  

| # | 题目 | 核心贡献 | 方法要点 | 任务/数据 | 主要实验/结果 |
|---|------|----------|----------|-----------|----------------|
| **1** | **Path‑GPTOmic** | 首次在癌症生存预测中同时利用病理图像 + bulk RNA‑seq，解决基因交互信息被忽视、模态失衡两大痛点。 | ① 对 **scGPT**（单细胞预训练模型）进行 **embedding 调整** 以适配 bulk RNA‑seq；② **梯度调制机制**（针对 Cox partial likelihood）实时监控并平衡两模态的贡献。 | TCGA‑BRCA、TCGA‑LUAD 等生存预测 | 在两数据集上 **C‑index 提升约 5‑7%**，显著优于传统 Cox‑Lasso、DeepSurv。 |
| **25** | **CircleSnake** | 将 **圆形表示** 引入医学实例分割，针对球形组织（细胞、肾小球、核）实现 **端到端** 训练。 | ① 用 **圆形检测 → 圆形轮廓提议 → 圆形卷积** 完整流水线；② **圆形参数仅 2 维**（半径+中心），显著降低自由度；③ **Circular Graph Convolution** 抓取局部几何。 | 病理图像（肾小球、细胞、嗜酸细胞） | 在对应数据集上 **mAP 提升 3‑5%**，且在旋转测试中保持 **0.98** 以上的鲁棒性。 |
| **56** | **MedMerge** | 第一次实现 **不同初始化模型的权重合并** 用于医学图像任务。 | ① 为每层学习 **kernel‑level 权重**（可正/负）并在合并时做加权平均；② 采用 **元学习** 优化合并策略。 | 多种医学影像（胸片、乳腺、脑 MRI） | 在 5 个下游任务上 **F1 提升 4‑7%**，其中肺结节检测提升 **7%**。 |
| **59** | **LocalStyleFool** | 基于 **Segment Anything Model (SAM)** 的 **区域式视频风格攻击**，提升对抗样本的自然感。 | ① 用 SAM 按语义划分区域并追踪；② 对挑选的区域施 **StyleFool**；③ 细粒度 **梯度关联** 选择攻击区域。 | Kinetics‑400 视频分类 | 与原 StyleFool 相比 **感知自然度提升 12%**，攻击成功率保持 **>90%**。 |
| **64** | **Exploring 3D‑aware Latent Spaces for Efficiently Learning Numerous Scenes** | 将 **Tri‑Plane** 作为共享潜空间，显著降低 **每场景显存** 与 **训练时长**。 | ① 学习 **3D‑aware latent** → 共享 Tri‑Plane；② **场景共享模块** 把公共结构抽取出来。 | 1000 公开室内场景 | **内存降 44%**，**时长降 86%**，渲染质量维持在 **PSNR≈30dB**。 |
| **67** | **TrajectoryNAS** | 使用 **Neural Architecture Search (NAS)** 自动搜索点云轨迹预测网络，兼顾 **精度** 与 **实时**。 | ① 对 **点云特征提取 → 检测 → 预测** 三阶段构建搜索空间；② 基于 **进化搜索** 评价。 | nuScenes 点云轨迹预测 | **MAE 降 4.8%**，**推理时延下降 1.1×** 相比手工设计基线。 |
| **71** | **LSKNet** | 引入 **Large Selective Kernel (LSK)**，在遥感图像上动态调节 **大感受野**，解决目标尺度差异。 | ① **可变尺度卷积** 实现选择性大核；② 轻量化设计（<10M 参数）。 | 遥感分类/检测/分割（UC Merced、DOTA） | 在 5 项基准均 **创历史最佳**（如分类 Top‑1 提升 2.3%）。 |
| **84** | **HVDistill** | **Hybrid‑View Distillation**，利用 **图像‑平面 + Bird‑Eye‑View** 两视角对齐，提升点云特征学习。 | ① 投影点云至 2D；② 深度估计得到 BEV；③ 两视角特征融合蒸馏。 | nuScenes、SemanticKITTI、KITTI | 在多数点云任务上 **mAP 提升 1‑3%**，显著优于只用单视角的蒸馏。 |
| **96** | **GNeRP** | **高斯法向量** + **偏振先验** 解决反射表面重建难题。 | ① 用 **高斯分布** 表示 SDF 法向；② **极化图像** 作为软约束；③ **自适应加权** 抑制噪声。 | 真实金属、玻璃、PANDORA 反射数据 | 对比传统 SDF 重建 **RMSE 降 30%**，细节恢复更完整。 |
| **104** | **Pedestrian Tracking with Monocular Camera using Unconstrained 3D Motion Model** | 基于 **3D 统计模型**（行人身高分布）设计 **无约束 3D 运动模型**，兼顾 **2D 投影准确性** 与 **3D 轨迹可信度**。 | 使用 **Unscented Kalman Filter (UKF)** 对 3D 状态进行滤波；模型无需地面平面假设。 | MOT‑17 | 3D 轨迹 **误差 < 0.3 m**；2D 轨迹与基线相同（MOTA≈0.77）。 |
| **119** | **Expandable Subspace Ensemble (EASE)** | 为 **Pre‑Trained Model‑Based 类增量学习** 引入 **可扩展子空间适配器**，实现 **新类学习不干扰旧类**。 | 每任务训练 **轻量 LoRA**；子空间通过 **语义原型补全** 生成旧类特征。 | CIFAR‑100、ImageNet‑R、iNat | 与传统 CIL 方法对比 **误差下降 3‑5%**，参数增长 < **0.5%**。 |
| **132** | **POLAR Traverse Dataset** | 提供 **极地月球模拟立体视觉** 数据，支持 **视觉里程计** 与 **深度估计** 研究。 | ① 高保真光照模拟；② 采集 **立体对 + 轨迹**。 | 模拟月球极地地形 | 为 SLAM、VIO 提供 **真实感极端光照** 基准。 |
| **140** | **双向 3D‑RGB‑D 人流计数系统** | 通过 **RGB‑D 传感器** 与 **RealSense D415** 实现 **实时双向客流统计** 与 **上限检测**。 | ① C++/Python/ PHP 联合实现；② 基于 **OpenCV** 的深度阈值检测。 | 实际场馆（体育场、机场） | **检测准确率 96%**，功耗 < **15 W**，延迟 < **50 ms**。 |

> **科普解释**：  
> - **多模态学习**（如 Path‑GPTOmic）像是把“显微镜图”和“基因报告”合在一起，让算法看得更全。  
> - **圆形表示**（CircleSnake）把血细胞等圆形结构直接用圆来描述，只要定位圆心和半径，就能省掉大量像素级的计算。  
> - **模型合并**（MedMerge）相当于把两个已经训练好的医生的经验合并成一个更强的医生，而不需要再从头训练。

---

## Ⅱ. 3D 重建、Gaussian Splatting 与时空一致性  

### 1）热点共性  
- **Gaussian Splatting（3DGS）** 正取代传统 NeRF，因 **渲染实时、显存友好** 成为 3D 场景、SLAM、导航的首选。  
- **状态空间模型（SSM）** 与 **全方向 Omni‑Selective Scan** 被注入 Gaussian 结构，以解决 **长程依赖** 与 **单向建模** 的局限。  
- **联邦学习**, **分布式渲染**, **动态图像** 正在向 **大规模（city‑scale/room‑scale）** 方向扩展。  

### 2）论文概览  

| # | 题目 | 关键创新 | 方法细节 | 任务/数据 | 主要结果 |
|---|------|----------|----------|-----------|----------|
| **7** | **VmambaIR** | 将 **State Space Models (SSM)** 与 **Omni‑Selective Scan (OSS)** 融入 **Unet**，实现 **线性复杂度** 的图像恢复。 | OSS 包含 **6 方向** 交叉信息流；EFFN 负责高效前馈。 | 去雨、超分辨、真实 SR | 在 4 项任务上 **SOTA**，参数仅 30% of Swin‑IR，推理 **2× 加速**。 |
| **11** | **Motion‑aware 3DGS** | 从 **光流** 挖掘运动信息，提升 **动态图像** 重建质量。 | ① 3D‑Gaussian ↔ 像素光流映射；② **Flow Augmentation** 融合不确定性；③ **Transient‑aware Deformation Aux**。 | 多视点/单视点动态场景 | 渲染 PSNR 提升 **0.6‑1.2 dB**，模型体积下降 **30%**。 |
| **15** | **Fed3DGS** | 首次在 **联邦学习** 框架下训练 3DGS，实现 **跨客户端、跨季节** 的城市级重建。 | *Distillation‑based* 模型更新 + **Appearance Modeling** 处理非 IID 数据。 | 大规模城镇数据（Virtual KITTI、CityScapes） | 重建误差 **≤ 1.5 %**，与中心化训练持平。 |
| **42** | **3DGS‑Calib** | 将 **3D Gaussian Splatting** 用于 **多模态时空标定**（相机‑IMU‑LiDAR），实现 **快 10‑15×** 的校准。 | 基于 **渲染速度** 的标定损失；对齐 **BEV+RGB**。 | KITTI‑360 | 标定误差 < **0.02 rad**，比 NeRF‑based 方法快 **12×**。 |
| **50** | **GaussNav** | 将 **3DGS** 作为 **地图表示** 用于 **Instance ImageGoal Navigation**。 | 记忆几何+语义+纹理；渲染匹配实现目标定位。 | Habitat‑Matterport 3D (HM3D) | SPL 从 **0.347 → 0.578**，显著提升实例导航成功率。 |
| **55** | **Diffusion‑Based Environment‑Aware Trajectory Prediction** | 用 **diffusion** 捕获多 agent 交互与环境约束，输出多模态轨迹。 | 在 **交互引导** 上加入 **运动约束**；对**不合作** 体进行调节。 | nuScenes、Waymo 等大规模真实场景 | 与 SOTA LSTM/Transformer 基准相比 **ADE ↓ 12%**, **FDE ↓ 15%**。 |
| **65** | **NEDS‑SLAM** | 基于 **3D Gaussian** 的 **稠密语义 SLAM**，引入 **Spatially Consistent Feature Fusion** 与 **Virtual Camera View Pruning**。 | 将语义特征压缩至高维 Gaussian；剔除异常 Gaussian。 | Replica、ScanNet | 轨迹误差 **≈ 0.04 m**，语义 mIoU 超 **70%**。 |
| **70** | **Implicit Discriminative Knowledge Learning for VI‑ReID** | 在 **跨模态（可见‑红外）** 人体检索中，显式利用 **模态特定** 与 **共享** 特征的 **隐式判别知识**。 | 双流网络 → **模态净化** → **知识蒸馏** → 对齐损失。 | SYSU‑MM01、RegDB | Rank‑1 提升 **3‑5%**，跨模态 mAP 上升 **4%**。 |
| **78** | **Deep Medial Voxels** | 使用 **半隐式 Medial Voxels** 近似 **中轴线**，实现医学形体的 **拓扑保留** 重建。 | 将 **圆形/球形** 中轴 → 卷积表面生成。 | 脑部 MRI、肺 CT | 在细节保留（Hausdorff ≤ 2 mm）上优于纯 SDF。 |
| **87** | **BAD‑Gaussians** | 将 **模糊图像** 与 **不准相机位姿** 融合到 **Gaussian Splatting** 中，实现 **Bundle‑Adjusted Deblur**。 | 联合 **运动模糊模型** 与 **位姿优化**；显式学习高斯参数。 | 合成/真实运动模糊数据 | PSNR 超 **31 dB**，渲染实时（30 fps）。 |
| **95** | **SuperLoRA** | 将 **LoRA** 扩展为 **SuperLoRA**，支持 **多层注意力** 参数高效微调，兼容 3DGS 等视觉任务。 | 通过 **group‑fold‑shuffle‑project‑tensor‑factor** 实现极高自由度。 | 多任务微调（图像分类、分割） | 在 1% 参数预算下 **SOTA**，推理 FLOPs ↓ **30%**。 |
| **100** | **EffiVED** | **Instruction‑guided 视频编辑**（文本指令）采用 **单步扩散**，通过 **两种高效数据采集工作流** 构造大规模视频编辑对。 | ① 利用图
