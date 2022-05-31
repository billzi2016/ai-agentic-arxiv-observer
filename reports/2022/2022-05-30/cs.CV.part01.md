# 2022-05-30 · cs.CV · Part 1/1

> 论文数：57 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑05‑30 cs.CV 研究动态报告  

## 一、热点方向概览  

本日 57 篇 **Computer Vision (cs.CV)** 预印本覆盖了 **安全与鲁棒性、无监督异常检测、视觉‑语言大模型、三维场景表示与渲染、图像增强与低光/曝光校正、手写文本识别、三维目标检测与传感器融合、形状装配与点云处理、光谱图像超分、视频推理与问答、可视化色彩迁移、模型不确定性与资源消耗、体积分割、边缘‑云协同检测、Vision‑Transformer 自监督与高效架构、知识蒸馏、少样本/增量学习、综合评测基准、模型压缩与加速、动态 NeRF、音频驱动表情合成、医学影像、神经形态硬件、动作捕捉、几何原语识别以及雷达／光学相干断层成像等**十余个子方向**。

### 1. 安全与鲁棒性  
- **[1]** 对人脸活体检测模型进行细粒度对抗脆弱性分析，引入 **Multitask + Semantic Feature Augmentation (SFA)** 模块，使攻击成功率提升约 40%。  
- **[18]** 将 **Guided Diffusion Model (GDMP)** 融入 **DDPM** 去噪过程，实现对抗样本的“净化”，在 CIFAR‑10 上 PGD 攻击下提升 5% 的鲁棒准确率。  

### 2. 无监督异常检测  
- **[2]** 对 13 种 **MVTec AD** 系列方法进行全方位基准比较，补充推理效率评估并在新 **MVTec 3D‑AD** 数据集上给出 2D 方法的迁移结果。  

### 3. 视觉‑语言大模型 & Prompt 调优  
- **[3]** 提出 **ProGrad**：仅在梯度与“通用方向”（KL loss 梯度）对齐时更新 Prompt，显著提升少样本下的泛化能力。  
- **[34]** 发布 **VLUE** 多任务基准，测评 **Vision‑Language Models** 的跨域泛化与效率‑性能 Pareto，发现当前模型在跨文化 OOD 场景上仍有显著差距。  

### 4. 三维场景表示、NeRF 与模型压缩  
- **[4]** **CCNeRF** 采用 **Rank‑Residual Decomposition**（基于 SVD 的低秩学习）实现显式张量化的 NeRF，可通过截断 rank 动态压缩并实现模型拼接。  
- **[37]** **TiNeuVox** 引入 **Time‑aware voxel** 与微小坐标变形网络，实现动态场景 NeRF 仅 8 分钟训练、8 MB 存储。  

### 5. 图像增强、低光 / 曝光校正  
- **[5]** **Illumination Adaptive Transformer (IAT)** 用约 **90k 参数** 与 0.004 s 速度，实现低光、过/欠曝光图像的快速恢复，并提升下游检测/分割。  

### 6. 手写文本识别  
- **[6]** **Easter2.0** 把多层 **1D Conv + SE + CTC** 组合，并提出 **TACO** 数据增强策略，在 IAM 数据集上取得 SOTA，且在少样本情形下仍优于 Transformer。  

### 7. 三维目标检测、追踪与传感器融合  
- **[7]** **Time3D** 端到端联合单目 3D 检测与跟踪，引入 **Transformer‑based 空间‑时间信息流模块** 与 **Temporal‑Consistency Loss**，在 nuScenes 上检测/追踪均创历史最佳。  
- **[16]** 构建真实噪声分布的 **LiDAR‑Camera Robust Benchmark**，系统评测多模态融合方法在 LiDAR 丢失时的失效情况，并提出鲁棒训练策略。  
- **[26]** 针对 3D 检测的 **Knowledge Distillation**，在 Waymo 数据上实现 44% FLOPs 降低且精度超越教师网络。  

### 8. 形状装配、点云与结构学习  
- **[8]** **Neural Shape Mating (NSM)** 通过自监督切割产生 200K 配对数据，预测两部分点云的 **3D pose** 以实现几何贴合。  
- **[17]** **PSNet** 同步完成点云 **grouping + sampling**，实现稳定、可并行的结构化，显著加速层级点云网络。  
- **[21]** **CompleteDT** 用 **Dense Relation Augment (DRA)** Transformer 在多分辨率 “spots” 上学习局部‑全局关联，实现点云完备。  
- **[30]** **PaRI‑Conv** 通过 **Augmented Point Pair Feature (APPF)** 与因式分解动态卷积实现 **姿势感知的旋转不变卷积**，在分类/分割上领先同类。  

### 9. 高光谱图像超分辨  
- **[9]** 将 **后验分布近似** 作为高光谱特征嵌入机制，引入 **PDE‑Net** 在源‑一致的 SR 框架中迭代残差，提供不确定性估计。  

### 10. 视频理解与推理  
- **[10]** 发布 **Causal‑VidQA** 数据集，包含从描述到因果推理四类问答，评测显示当前 VideoQA 方法在推理（解释、预测、反事实）上远弱于描述。  
- **[40]** **TubeFormer‑DeepLab** 将所有视频分割任务统一为 **video‑tube 预测**，实现一次模型覆盖语义、实例、全景分割，刷新多项基准。  

### 11. 可视化色彩迁移  
- **[11]** 提出 **两步图像‑地形颜色迁移**：将图像颜色组织成规则色格并优化 **dual‑objective**（颜色相似性 + 美学）以生成情感化的 hypsometric tint。  

### 12. 不确定性、资源需求与自动化训练  
- **[12]** 综述 **不确定性量化** 与 **神经架构搜索** 对资源需求的高额开销，并介绍利用不确定性进行少标签学习的技巧。  

### 13. 体积 3D 选择与分割  
- **[13]** 通过 **voxel feature embedding** 与多视图特征结合，实现基于 2D scribble 的 **NeRF / MPI** 3D 对象分割，并提供新标注数据集。  

### 14. 边缘‑云协同目标检测  
- **[14]** **Edge YOLO** 把 **pruning + compressive feature fusion** 结合，在 Jetson 平台实现 26.6 FPS、仅 25.67 MB 参数、mAP 47.3% 的轻量检测。  

### 15. Vision‑Transformer 与自监督  
- **[15]** **HiViT** 通过去除 Swin‑Transformer 中的 “局部单元操作”，实现对 **Masked Image Modeling (MIM)** 的高效支持，MAE 上比 ViT‑B 提升 0.6% 且快 1.9×。  
- **[20]** **GMML** 采用 **Group‑Masked Model Learning**，随机遮盖语义 token 群，实现无需动量编码器等复杂技巧的高效 SSL。  
- **[27]** 通过 **像素‑全局对比** 损失，提升 Vision‑Transformer 在 **语义分割 / 单目深度** 等密集预测上的局部特征质量。  
- **[28]** **ShuffleMixer** 用大核 Depth‑Wise Conv + channel‑shuffle 设计实现轻量 **超分辨**，参数/ FLOPs 下降约 6×，在 NTIRE 2022 获得模型复杂度赛道冠军。  

### 16. 张量化压缩与自适应结构  
- **[29]** **STN** 在训练时加入低秩正则，使网络在后期 **自适应张量分解** 时保持性能，兼容任意网络结构并实现更高压缩比。  

### 17. 语义分组与自监督学习  
- **[38]** **SlotCon** 用 **learnable semantic slots** 进行数据驱动的语义聚类，再通过对比学习提升特征区分度，实现对 scene‑centric 图像的强鲁棒表示。  

### 18. 医学影像与少样本学习  
- **[46]** **Segmentation Inconsistency Loss (SIL)** 通过最大化增强/未增强预测的一致性，提升医学图像分割在 OOD 场景（不同医院）上的泛化。  
- **[39]** 在肺癌组织切片上使用 **ViT**，在 **Zero‑Shot** 与 **Few‑Shot** 设置下分别达到 99.87% 与 100% 准确率。  

### 19. 其他值得关注的创新点  
- **[22]** **TP‑VAE** 引入 **Task‑Prior** 条件 VAE 与任务级正则，针对 **非均匀 Few‑Shot** 场景实现显著提升。  
- **[23]** 通过简化特征融合方式（concat/add/mul）并使用高效 backbone，在 **FloodNet VQA** 上取得 SOTA，显著降低训练/推理成本。  
- **[24]** 结合 **learnable patchmatch** 与 **cross/self‑teaching** 约束，提升内镜多帧单目深度估计在低纹理、亮度波动场景下的鲁棒性。  
- **[25]** 采用 **warping + PSF 估计 + CNN** 三阶段管线，对字符图像盲去模糊取得显著效果。  
- **[31]** **GraphWalks** 用 GNN + 路径嵌入与点分类器实现可微分的 **最短路径 / Geodesic** 估计，可直接嵌入学习管线。  
- **[32]** 针对 **3D FSCIL** 提出 **Microshapes** 正交基表示，缓解 synthetic‑to‑real domain gap，并制定新评测协议。  
- **[33]** **Few‑Shot Domain Adaptation** 通过约束特征归一化统计的优化，仅需极少目标样本即可显著提升跨域分类/分割。  
- **[35]** **DynOPool** 学习每层 **感受野尺度/形状**，在分类与分割上均优于固定池化基线。  
- **[36]** **EAMM** 通过 **Audio2Facial‑Dynamics** 与 **Implicit Emotion Displacement Learner** 生成单帧情感驱动的口型动画。  
- **[41]** 使用 **Accumulator Neurons** 实现 **spiking LCA** 在 DVS 事件流上的字典学习，保持稀疏重建质量。  
- **[42]** **Gator** 通过 **gating + auxiliary loss** 实现跨层、跨块的可定制化通道剪枝，在 ResNet‑50 上实现 50% FLOPs 减少且仅 0.4% Top‑5 下降。  
- **[43]** **Grid HTM** 将 **Hierarchical Temporal Memory** 迁移至视频异常检测，具备在线学习与噪声容忍优势。  
- **[44]** **LiDAR‑aid Inertial Poser** 用单 LiDAR + 4 IMU 实现大尺度 **人体动作捕捉**，并提供 **LIPD** 多模态数据集。  
- **[45]** 通过改进 **Hough Transform** 的局部投票机制，实现对 **分段点云** 中平面、球体等多种几何原语的快速定位与关系推断。  
- **[48]** 对 **Continual Object Detection** 进行系统综述，提供新度量指标衡量 **stability‑plasticity** 权衡。  
- **[49]** **FeatER** 通过在特征图上直接进行 transformer attention，兼顾结构信息保留与计算效率，在 2D/3D 人体重建上显著压缩参数。  
- **[50]** **MVMO** 公开 116k 场景、宽基线、多目标的 **Multi‑View Semantic Segmentation** 合成数据，提供基准并展示现有方法不足。  
- **[51]** 将 **SIFT** 扩展至 **3D SP‑symmetry**，通过二进制 sign 量化实现对坐标反演与强度翻转不变的特征，提升多模态医学配准。  
- **[52]** **Few‑Shot Diffusion Models (FSDM)** 用 **ViT‑based set encoder** 聚合少量图像块信息，以条件 DDPM 实现 5‑shot类生成。  
- **[53]** **GCoNet+** 引入 **Group Affinity Module** 与 **Group Collaborating Module** 并配合 **GST loss**，在 250 FPS 下实现 Co‑Salient 检测 SOTA。  
- **[54]** 提出 **Braille Letter Reading** 基准，比较 **LSTM (Jetson)** 与 **spiking SNN (Loihi)**，实现 500× 能耗优势的事件驱动触觉识别。  
- **[55]** **MeDiNet** 用 **Median Pixel Difference Conv** 替代部分卷积，显著提升在噪声、模糊、JPEG 压缩等真实复杂噪声下的人脸识别鲁棒性。  
- **[56]** 将 **量子‑模拟 OCT** 的
