# 2018-07-24 · cs.CV · Part 1/1

> 论文数：46 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2018‑07‑24 cs.CV 论文动态报告**  

**概览**  
当天共收录 46 篇计算机视觉（Computer Vision）论文，覆盖 **实时立体深度估计、密集视觉感知、弱监督定位、跨模态融合、医学影像分割、三维重建、视频生成与表情动画、以及传感器标定与自动驾驶等** 多个前沿方向。整体来看，**深度卷积神经网络（CNN）仍是主流技术**，而 **“效率‑质量并重”“弱监督/半监督学习”“跨模态/多任务学习”“可解释/用户交互式学习”** 成为热点趋势。下面按照研究主题逐一展开，兼顾技术细节与科普解释，帮助非专业读者快速把握每篇工作的核心贡献与潜在应用价值。

---

## 1. 实时立体视觉与深度预测

| 论文 | 关键技术 | 主要贡献 | 实验/应用 |
|------|----------|----------|-----------|
| **StereoNet** (1) | 端到端 Siamese 特征提取 → 超低分辨率 **cost volume** → **层次化 Edge‑aware 上采样**（像素‑到‑像素细化网络） | 首个在 **60 fps**（Titan X）下实现亚像素精度的实时立体匹配；通过极低分辨率体积保留全局匹配信息，利用颜色引导的上采样实现边缘保留；量化误差几乎为零 | 在 KITTI、Scene Flow 等公开基准上获得与传统高成本方法相当的误差率，展示了在机器人、AR/VR 中对算力受限设备的实用性 |
| **CReaM** (7) | “教师‑学生” 知识蒸馏 → 轻量化 **深度网络**（Condensed Model） | 在 NVIDIA‑TX2 上实现 **30 fps** 的单目深度估计；提出 **从大模型到小模型的逐层蒸馏**，在保持精度的前提显著压缩网络参数 | 通过在真实机器人平台上部署，验证了实时结构感知对移动机器人导航的可行性 |
| **Learning Human Poses from Actions** (15) | 使用 **动作标签**（廉价）+少量 **姿态标注**（昂贵） → **双分布概率框架**（条件分布 + 预测分布） | 在不完全标注的情况下仍能学到高质量姿态预测；利用动作信息缩小姿态搜索空间，显著降低标注成本 | 在 MPII 骨架数据集上超过仅使用全姿态标注的基线，展示了弱监督在人体姿态估计中的潜力 |

**趋势解读**  
- **精度与速率的平衡**：StereoNet 用极低分辨率的代价体积实现亚像素匹配，CReaM 通过蒸馏压缩模型，两者都在 **实时**（≥30 fps）约束下保持 **高质量**（误差低于传统方法）。  
- **弱监督／多任务学习**：Learning Human Poses from Actions 表明，**利用辅助标签**（动作）可以在标注成本极高的视觉任务中取得可观收益，这为以后在大规模视频/监控数据上训练提供了思路。

---

## 2. 弱监督与自监督视觉定位/分割

| 论文 | 方法要点 | 创新点 | 成果 |
|------|----------|--------|------|
| **Self‑produced Guidance (SPG)** (4) | 从高置信度注意力区域递进生成 **前景/背景分离掩码** → 用作 **像素级辅助监督** | 通过 **stage‑wise** 方式逐步扩大 SPG 掩码，有效补足仅有分类标签的空间信息缺失 | 在 ImageNet‑VID（ILSVRC）上 Top‑1 本地化错误率降至 **43.83 %**（新纪录） |
| **Convolutional Simplex Projection Network (CSPN)** (22) | 在网络输出后插入 **Simplex 投影层**，强制满足 **类面积约束**（仅图像级标签） | 投影层可无缝嵌入任意 CNN，使 **强监督模型** 可直接转为 **弱监督**；实现了在仅有图像标签的情形下提升分割精度 | 在多种弱监督分割基准上优于现有方法，验证了投影约束的有效性 |
| **Top‑Down Feedback for Crowd Counting** (2) | **底层 CNN**（双列不同感受野）提供密度图 → **顶层反馈 CNN** 通过 **乘性门控** 对底层特征进行空间‑特征层面的调制 | 引入 **自上而下的全局语义反馈**，克服仅前向卷积的局部视野限制，提升对密集人群的计数鲁棒性 | 在 ShanghaiTech、UCF‑CC 50 等主流数据集上误差显著下降 |
| **Example Mining for Incremental Learning in Medical Imaging** (9) | **Hard Example Mining** 选取关键样本进行 **增量微调**，保持旧任务性能 | 首次将硬样本挖掘用于医学影像的 **增量学习**；在牙科龋齿检测上实现与一次性全数据训练相近的准确率 | 为医疗 CAD 系统的持续更新提供了资源‑高效方案 |

**趋势解读**  
- **从全监督向弱/半监督迁移**：SPG、CSPN、Top‑Down Feedback 均围绕 **如何在缺少像素级标注的情况下提取空间信息** 展开，表现出 **层次化掩码生成** 与 **约束投影** 两大趋势。  
- **增量学习的实用化**：医学影像增量学习（9）展示了 **模型生命周期管理** 的新思路，尤其适合需要长期维护的临床系统。

---

## 3. 医学影像分割、诊断与多源数据融合

| 论文 | 任务 | 方法 | 数据/实验 |
|------|------|------|-----------|
| **DeepLab v3‑Atrous for Skin Lesion Segmentation** (3) | 病灶分割（皮肤） | 使用 **DeepLab v3** 中的 **空洞卷积（Atrous Convolution）** 对皮肤图像进行分割 | 在 ISIC 数据集上 Jaccard≈0.498，虽未达到最佳但证明了迁移 DeepLab 的可行性 |
| **ISIC 2018 Skin Lesion Segmentation** (16) | 病灶分割 | **深度 Encoder‑Decoder** 网络 + **多模型融合** 与 **数据增强** | 在 ISIC 2018 Challenge 上取得竞争性成绩 |
| **Multi‑Class Lesion Diagnosis with Pixel‑wise Classification** (27) | 病灶分类（多类） | 将 **DeeplabV3+** 直接用于 **像素‑级多分类**，并结合后处理 | 参加 ISIC Challenge 任务 3，展示像素级诊断的可行性 |
| **Skin Lesion Classification via Residual+Fisher Vector** (18) | 病灶分类 | **Residual Network** 提取局部特征 + **Fisher Vector** 聚合为图像级表示 | 在 ISIC 2018 第三任务上取得优秀排名 |
| **Combining Heterogeneously Labeled Datasets for Training Segmentation Networks** (8) | 多源医学分割 | **自定义损失函数** 兼容标签缺失或合并的情况，实现 **跨数据集联合训练** | 在大腿 MRI 与心脏 MRI 上实验，显著优于仅掩码法 |
| **Ensemble of Multi‑sized FCNs for White Matter Lesion Segmentation** (32) | 脑白质病灶分割 | 三种不同尺度 **FCN** → 两阶段 **Ensemble‑Net** + 新激活函数 | 在 MICCAI 2017 WMH 挑战上 Dice 提升显著 |
| **Deep Learning on Retina Images for Diabetic Retinopathy Screening** (28) | 糖尿病视网膜病变筛查 | 预处理 → **CNN** 多分类（5 类） | 与专家标签一致率 76.73 %（Kaggle 竞赛） |
| **Handwritten Digit Recognition by Elastic Matching** (36) | 手写数字（MNIST） | 基于 **弹性匹配**（几何不变性）而非大规模学习 | 识别率低于深度模型，但结构可解释性强，适合作为轻量化基线 |
| **User Loss – Forced‑Choice Training** (33) | 医疗图像去噪（X‑ray/Fluoro） | 通过 **用户偏好对比实验** 构造 **User Loss**，结合 **Laplacian Pyramid**（仅 6 参数） | 两位专家分别训练得到针对 “锐化‑降噪” 权衡的模型，验证了交互式学习的可行性 |

**趋势解读**  
1. **深度分割网络的多样化**：从 **DeepLab v3** 到 **DeeplabV3+** 再到 **Encoder‑Decoder**，研究者不断尝试 **空洞卷积、金字塔池化** 等手段提升皮肤、视网膜和脑白质病变的分割精度。  
2. **跨数据集标签不一致的解决方案**：论文 (8) 通过自定义损失函数实现 **异构标签融合**，为医学影像中常见的 **标注不统一** 问题提供了通用框架。  
3. **从像素级到图像级诊断的统一建模**：利用 **像素级分类网络（DeeplabV3+）** 直接输出疾病类别（27），而 (18) 通过 **Fisher Vector** 聚合特征，这两种思路分别代表 **端到端** 与 **特征工程** 两大路线。  
4. **交互式/用户驱动的模型优化**：User Loss (33) 展示了 **直接利用用户主观偏好** 训练模型的可能性，预示未来医学影像系统将更贴合不同医生的使用习惯。

---

## 4. 跨模态 / 多任务 融合与特征共享

| 论文 | 融合对象 | 方案 | 效果 |
|------|----------|------|------|
| **Feature Fusion through Multitask CNN for Large‑scale Remote Sensing Image Segmentation** (14) | RGB、红外、DSM（数字表面模型） | 基于 **DeepUNet** 的 **多任务** 框架，先对各模态分别走 **任务分支**，后进行 **共享‑私有特征融合** | 在 ISPRS 语义标注竞赛中取得领先性能 |
| **Multicolumn Networks for Face Recognition** (24) | 多张人脸图像集合 | **Multicolumn Network** 先评估每张图像的 **视觉质量**（分辨率、光照），再依据 **内容质量** 进行动态加权 | 在 IJB‑A/B/C、IARPA IJBC 上提升 2‑6 % 识别率，刷新 SOTA |
| **Multimodal Classification with Deep Convolutional‑Recurrent Neural Networks for EEG** (45) | EEG 时频图像 + 光流 | 将 **EEG 视频** 当作图像序列输入 **CNN+RNN**，光流捕获时变信息 | 在认知事件分类上显著优于传统机器学习，支持 BCI 康复系统 |
| **SafeDrive: Enhancing Lane Appearance for Autonomous Driving Under Limited Visibility** (46) | 实时相机图像 + 先前地图/3D 重建 | 利用 **稀疏 3D 重建** 与 **几何投影** 将历史车道线投射到当前视野，实现 **视觉增强** | 在雨雾、夜间等低能见度场景中提高车道检测成功率，无需额外传感器 |
| **Encoderless Gimbal Calibration of Dynamic Multi‑Camera Clusters** (34) | 动态相机（带云台）+ 静态相机 | 同时估计 **运动学参数** 与 **未知关节角**（无编码器） → 与 **OKVIS VIO** 融合实现在线姿态与角度估计 | 在 UAV 实验中实现与传统静态多摄像头相当的定位精度 |

**趋势解读**  
- **多源信息互补**：遥感 (14) 与多摄像头 (34) 的工作展示了 **利用不同传感器的空间/光谱优势** 来提升任务精度。  
- **质量感知的特征聚合**：Multicolumn Networks (24) 通过 **自评估视觉质量** 与 **内容重要性** 双重加权，使得 **冗余或噪声图像** 对整体特征的影响被抑制，这一思路对 **人脸识别、视频检索** 等需要聚合多帧/多视角的任务极具参考价值。  
- **从单一模态到跨模态学习的转变**：EEG‑Video (45) 把时序信号转化为动态图像，配合 **光流** 捕获时变特征，体现了 **把非视觉信号映射到视觉域** 的创新尝试。  

---

## 5. 3D 重建、形状生成与几何学习

| 论文 | 目标 | 方法 | 亮点 |
|------|------|------|------|
| **Learning to Generate and Reconstruct 3D Meshes with only 2D Supervision** (31) | 3D 形状重建 & 生成 | 采用 **形状‑姿态分离** 的概率框架；使用 **网格（Mesh）** 而非体素；利用 **光照/shading loss** 从单张 2D 图像中学习 | 在无姿态标注、单视角情况下仍能生成 **凹形** 对象，优势在于可视化更细腻且训练需求更低 |
| **PReMVOS** (23) | 视频对象分割（半监督） | 分**Proposal 生成 → Refinement → Merging** 三阶段，针对多目标跟踪进行 **时序一致性** 优化 | 在 DAVIS‑2017/2018 与 YouTube‑VOS 挑战中分别取得 **71.6 % J&F** 与 **第一名**，证明提案-细化-合并流水线的高效性 |
| **Visual Dynamics: Stochastic Future Generation via Layered Cross Convolutional Networks** (29) | 未来帧生成（多样性） | **Cross Convolutional Network** 将图像特征与运动核分别编码，实现 **层级卷积** 生成多种可能的未来帧 | 在 2D 形状、游戏 sprite 与真实视频上均可生成逼真、风格多样的未来图像，展示了 **概率生成模型** 在视频预测中的潜力 |
| **GANimation** (30) | 表情动画（连续、可控） | 基于 **StarGAN** 扩展，使用 **Action Units (AU)** 作为连续控制向量；加入 **注意力机制** 和 **无监督训练**（仅 AU 标注） | 能在单张人脸图上合成 **任意强度** 的表情组合，克服传统离散表情库的限制，适用于 **动画、虚拟主播** 等场景 |
| **Quadriletral Senary Bit Pattern (QUEST) for Facial Expression Recognition** (19) | 表情特征描述 | 新的 **六位二进制** 局部纹理编码，基于 **四象限六位模式** 捕获局部梯度变化 | 在 MMI、GEMEP‑FERA、OULU‑CASIA、ISED 四大数据集上均超过现有方法，且计算成本低，适合移动端实时表情识别 |

**趋势解读**  
- **从体素到网格的表示转移**：31 通过网格和光照 loss，显著降低对 3D 标注的依赖，预示 **更轻量化、可解释的 3D 生成** 正在兴起。  
- **多阶段流水线的高效性**：PReMVOS 把提案生成、局部细化、全局合并拆分，提升了 **多目标、跨帧一致性**，为未来的 **视频编辑、增强现实** 奠定基础。  
- **可控的表情/动作生成**：GANimation 和 QUEST
