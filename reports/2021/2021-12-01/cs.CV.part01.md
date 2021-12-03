# 2021-12-01 · cs.CV · Part 1/1

> 论文数：77 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑12‑01 cs.CV 每日研究动态报告  
**（共 77 篇论文，全部基于摘要原文）**  

---

## 一、热点方向概览

| 方向 | 涉及论文 (编号) | 关键技术/创新点 | 主要实验/数据集 |
|------|----------------|----------------|----------------|
| **多视图立体 (MVS) 与体素/Transformer 3D 重建** | 1, 7, 21, 71, 49 | 3DVNet 采用体素化 3D CNN + 迭代深度更新；VoRTX 使用 Transformer 进行视角‑条件特征融合；MVSTR 引入全局‑视图双 Transformer；FaSS‑MVS 结合表面感知 SGM 实现 UAV 实时深度/法线；线激光+相机的低成本 3D 重建管线 | ScanNet、TUM‑RGBD、ICL‑NUIM、DTU、Tanks & Temples、UAV‑航拍序列 |
| **通用/模块化传感器融合 (AV) 与跨模态感知** | 2, 5, 13, 14, 15, 18, 31, 41, 44, 45, 52, 53, 57, 71, 76, 77 | GSF 提出可插拔的传感器/任务模块化框架；STELA 用稀疏局部注意聚合点云时序信息；SCENIC 场景程序化查询实现 sim‑to‑real 验证；MFA 融合多策略伪标签提升无监督语义分割适配；Object‑aware cropping在 SSL 中引入目标感知裁剪；GLocal/FAAT 引入全局图推理或类条件特征适配提升鲁棒性；多种 Transformer/注意力模块用于 RGB‑D、图像质量、物体检测等 | ScanNet、Cityscapes、GTA5、SYNTHIA、COCO、DeepFashion、OpenImages、COCO‑Stuff、S3DIS、TUM‑RGBD、ICL‑NUIM |
| **少样本 / 跨域 Few‑Shot / 零样本学习** | 3, 10, 30, 31, 60, 65, 66, 70, 71 | 稀疏 PCA + FISTA 提升人脸/图像识别的稀疏特征；Ranking Distance Calibration 为跨域 Few‑Shot 引入目标‑感知距离校准；Dyadic Motion 通过双主体注意力建模交互运动；Spiral‑学习的 RSR 框架在 ZSL 中递进属性组；MDFM 多模型决策融合提升 Few‑Shot 稳定性；RegNeRF 用几何正则化在稀疏视图下保持渲染质量；Augmented Image Prior 只用单张图像进行大规模知识蒸馏；PreViTS 用追踪信号构造更可靠的视频对比学习 | CIFAR‑10/100、ImageNet、Kinetics‑400、MS‑COCO、Cityscapes、ScanNet、SYNTHIA |
| **多模态交互感知（姿态、动作、抓取）** | 4, 8, 24, 30, 76 | PoseKernelLifter 用音频冲击响应恢复绝对尺度 3D 人体姿态；AdaAfford 通过少量交互实现 3D 可动物体的抓取亲和学习；Camera‑motion‑agnostic GMR 用双向 GRU 直接估计相机独立的全局运动；Dyadic Motion 预测交互舞蹈动作；D‑Grasp 将强化学习 + 物理仿真用于动态抓取合成 | ScanNet、PartNet‑Mobility、3DPW、自建 UAV‑视频 |
| **生成式与风格迁移** | 6, 26, 28, 64, 63, 74 | MC‑Blur 大规模多因子去模糊数据集用于方法横向评估；CLIPstyler 用 CLIP 文本嵌入实现“无图像”风格迁移；平移等变量化器通过正交码本提高 VQ‑GAN 效率；StyleGAN2 逆向映射 + Hyper‑network 实现高质量、快速编辑；EQ‑GAN‑SA 用热图提升生成器空间感知；GANORCON 对比生成式特征与对比学习在少样本分割上的效能 | 5k+ 模糊图像、ImageNet、FFHQ、COCO、ADE20K |
| **鲁棒性、对抗防御与未知检测** | 20, 33, 38, 39, 40, 42, 43, 56, 59, 62, 71 | FAAT 通过类‑条件判别器做特征自适应；Adv‑4‑Adv 把不同扰动视作域做对抗域适配；DUA 用 BN 统计在线自适应；Causal WSVOG 用干预消除 spurious 关联；累计风格+雾适配消除双因子域差距；Align‑Former 用弱标注做 HO‑I 检测；MLP 投影层提升无监督预训练迁移；系统综述揭示非对抗鲁棒性缺口；CYBORG 把人类显著图融入损失提升通用性；CondenseNeXt 极端轻量化网络 | ImageNet‑C、COCO‑Stuff、HICO‑DET、V‑COCO、Cityscapes、SYNTHIA、VOC |
| **点云/三维数据压缩与特征学习** | 9, 19, 50, 57, 71, 77 | DOCNN 用深度可分离超参数卷积实现轻量 HSIC；FCAF3D 完全卷积、anchor‑free 3D 检测；MS‑GAT 用多尺度图注意力去除 G‑PCC 颜色伪影；Object‑aware 视频‑语言预训练引入目标框/标签；FaSS‑MVS 实时 UAV 深度/法线；GP‑based 地面分割模型利用局部长度尺度估计不平坦路面 | ScanNet、SUN RGB‑D、S3DIS、Kitti‑Semantic、OpenGL‑point‑cloud、自建 UAV、Robo‑Lab |
| **自监督、对比学习与数据结构** | 18, 22, 35, 38, 41, 48, 57, 70, 72 | Object‑aware Cropping 用目标提案提升 SSL；Unified Unknown‑Detection 统一 OOD / Open‑Set → 分类评测基准；分解分布迁移基准专为单目深度评估；DUA 基于 BN 统计轻量无监督域适配；Transformer‑CNN 融合用于 IQA；BladeNet 结合 UAV + 超像素进行 Blade 故障检测；PreViTS 用视频追踪信号提升对比学习；CLAWS 用硬注意力与弱监督在农业数据上实现高效聚类 | ImageNet、OpenImages、COCO、Cityscapes、UAV‑Blade、V‑COCO、MVTec、Industrial Crop |
| **特定任务的高效网络 / 轻量化** | 36, 37, 46, 60, 62, 63, 64, 66 | On‑device 脚本识别网络仅 1.1 M 参数、2.7 ms 推理；信息论蒸馏用熵估计提升 KD 效率；Subtask‑dominated Transfer 为长尾 Person‑Search 增强 ReID；MDFM 多模型决策融合提升 Few‑Shot；CondenseNeXt 进一步压缩参数/ FLOPs；EQ‑GAN‑SA 用热图提升生成器空间感知；HyperInverter 用 Hyper‑net 完成高保真 StyleGAN 逆向映射；Aug‑Image‑Prior 用单图像 + 蒸馏实现惊人迁移学习 | COCO、ImageNet、Kinetics、MS‑COCO、Cityscapes、COCO‑Stuff、FaceScape、FFHQ |
| **其他有代表性的应用** | 2, 11, 12, 13, 15, 16, 17, 23, 24, 25, 27, 29, 32, 34, 48, 51, 54, 55, 65, 68, 73, 75, 76, 77 | 场景程序查询实现 Sim‑to‑Real 验证；GLocal 用全局‑局部图卷积提升人物图像生成；FDA‑GAN 引入双注意力提升姿态迁移；STELA 稀疏时间局部注意提升点云分割；MFA 多路伪标签融合提升无监督语义分割；Graph Conv Module 为动作定位建图；UP‑ReID 用 intra‑identity 正则化提升 Re‑ID 预训练；CP‑Cluster 用信念传播替代 NMS；Camera‑motion‑agnostic 方法实现世界坐标姿态；签证页印章自动识别系统；Deep Measurement Update 用深度网络学习 Bayes 滤波更新；SegDiff 用扩散模型实现分割；CMO 用多数类上下文为少数类过采样；MAD 大规模电影音频描述语义定位基准；BladeNet 用 UAV 检测风电叶片故障；DSDG 用 VAE 生成多样假体并通过深度不确定性学习提升反欺骗；Neural Emotion Director 用 3D 参数面部模型实现情感控制；DeepSportLab 统一球体检测、玩家实例分割与姿态估计；RegNeRF 对稀疏视图进行几何正则化；Self‑Attention‑Routing 多模态胶囊网络；Post‑mortem Iris 分割与识别；Diverse3DFace 用 VAE+DP‑P 实现多样化 3D 脸部重建；D‑Grasp 建立强化学习 + 物理仿真框架做动态抓取；GP‑Ground Seg 用非平稳核实现复杂路面分割 | ScanNet、COCO、HICO‑DET、Kitti‑Semantic、Cityscapes、DeepFashion、Kitti‑Odometry、UAV‑Blade、V‑COCO、MVTec、OpenImages、TUM‑RGBD、Movie‑Audio、COCO、ImageNet、ADE20K、ICL‑NUIM 等 |

> **总体趋势**  
> 1. **Transformer 与注意力机制渗透至几乎所有细分任务**（MVS、RGB‑D、图像质量、点云分割、视频‑语言、动作定位等），并往 **跨模态融合**、**全局‑局部协同**方向发展。  
> 2. **多视图立体与体素化重建** 正在从纯 CNN 向 **全局视图 Transformer** 迁移，以解决细粒度特征融合的局限。  
> 3. **自监督/对比学习** 与 **域适配** 结合愈发紧密（Object‑aware Cropping、MFA、DUA、PreViTS、CLAWS），表明业界在 **少标签/跨域** 场景的通用特征学习上投入大量资源。  
> 4. **少样本、跨域 Few‑Shot 与 Zero‑Shot** 研究关注 **距离校准、属性组螺旋学习、决策融合**，体现从 **距离度量** 向 **结构化语义关联** 的方法升级。  
> 5. **传感器融合与可插拔模块化**（GSF、STELA、GLocal、AdaAfford）针对 **自动驾驶、家庭机器人** 等实际部署需求，力求 **硬件独立、软件共享**。  
> 6. **鲁棒性与安全** 仍是热点：对抗训练、未知检测、数据分布漂移、真实场景的对抗域适配等方向不断出现新方法。  
> 7. **生成式模型的实用化** 从 **单图像/文本风格迁移**（CLIPstyler、Augmented Image Prior）到 **高效逆向映射**（HyperInverter）以及 **生成式特征用于判别任务**（GANORCON）均有尝试。

---

## 二、代表性工作详解

### 1. 多视图立体与体素/Transformer 重建

| 编号 | 题目 | 关键贡献 | 方法亮点 | 实验/数据 |
|------|------|----------|----------|-----------|
| **1** | **3DVNet: Multi‑View Depth Prediction and Volumetric Refinement** | 首次在同一网络中结合 *深度‑预测* 与 *体素‑卷积* 两大 MVS 流派。使用 **3D 场景建模网络** 在世界坐标下对所有深度图进行并行卷积，使网络可学习全局几何先验。 | - 体素化 3D CNN 直接在 **特征增强点云** 上操作，保证多视图信息的完整聚合；<br>- 迭代细化深度图，深度与体素两端相互约束。 | 在 **ScanNet** 以及 **TUM‑RGBD**, **ICL‑NUIM** 上均取得 depth/3D 重建指标的 SOTA。 |
| **7** | **VoRTX: Volumetric 3D Reconstruction With Transformers** | 将 **Transformer** 用作 **视角‑条件特征融合**，实现宽基线多视图的体素化重建。| - 预测投影几何以 **遮挡感知** 为导向，避免特征回投到已遮挡区域；<br>- Transformer 可并行处理所有视角，克服传统聚合的局部性。 | 同样在 **ScanNet**、**TUM‑RGBD**、**ICL‑NUIM** 上超越所有现有体
