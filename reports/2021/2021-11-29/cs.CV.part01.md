# 2021-11-29 · cs.CV · Part 1/1

> 论文数：86 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑11‑29 cs.CV 当日研究动态报告  

## 一、引言  

2021 年 11 月底，计算机视觉（cs.CV）领域呈现出“**跨域鲁棒、轻量高效、多模态融合、生成式与自监督**”四大热点。86 篇论文覆盖了从人像再识别到大尺度三维重建、从医学影像增强到视觉推理的全谱图景。下面从热点方向展开系统梳理，随后按方向列出每篇论文的核心贡献、关键技术与实验验证，最后提炼出新颖方法与值得关注的趋势。

---

## 二、热点方向概览  

| 方向 | 代表性议题 | 关键技术 | 典型论文（编号） |
|------|------------|----------|-------------------|
| **1. 跨域鲁棒与迁移学习** | 域通用 person‑ReID、跨域人像搜索、半监督/自监督域适应、OOD 鲁棒基准 | 两流自适应学习、样本对样本自蒸馏、样本到样本自蒸馏、Unit‑Class Loss、Cross‑Modality Discriminator、OOD‑CV 基准、Synthetic‑Unknown 数据 | 1、6、12、15、10、13、57 |
| **2. 生成式 3D 重建与 NeRF 系列** | 处理模糊 / HDR / 城市规模的 NeRF、Transformer 融合的多视图立体 (MVS) | Deformable Sparse Kernel、Tone‑mapper、Virtual‑Point Fusion、Feature‑Matching Transformer、TransMVSNet、Urban Radiance Fields、HDR‑NeRF | 2、26、47、44、18、48 |
| **3. 轻量化与高效推理** | 超紧凑网络、稀疏 Transformer、量化、模型蒸馏、神经集成、稀疏 DETR、TinyDefectNet、Nonuniform‑to‑Uniform Quantization | 两流自适应 BN、Sparse DETR token 过滤、TinyDefectNet 仅 427K 参数、ACKD 对抗协同蒸馏、N2UQ 可学习阈值 | 1、8、7、73、16、31 |
| **4. 多模态感知融合** | LiDAR+Stereo 融合、音视说话人分割、视觉‑语言推理、跨模态人脸、视频问答、视觉导航 | Virtual‑Point Fusion、Audio‑Visual Relation Network、Cross‑Modality Discriminator、Multimodal Tracking Transformer、Agent‑Centric Relation Graph、LiVLR、TransWeather | 18、25、10、64、69、22、66 |
| **5. 自监督、对比学习与文本驱动** | Masked point modeling、相似度对比学习、SwinUNETR 预训练、Zero‑Cap 零样本图文生成、VQ‑Diffusion、Self‑Supervised Denoising | MPM‑BERT、Similarity Contrastive Estimation、Swin‑UNETR、CLIP+DDPM 融合、Mask‑and‑Replace Diffusion、Iterative Data Refinement (IDR) | 68、42、62、24、70、17 |
| **6. 医学影像与安全** | GAN 增强 MR、对抗鲁棒、异常感知分割、医学模型防御、自动标注 | PGGAN‑SSIM、MedRDF 预测‑投票、Synthetic‑Unknown 语义分割、CounterSynth 形变生成、ILabel 交互式标注 | 3、39、13、76、46 |
| **7. 人体与行为关联任务** | Person‑ReID、Person‑Search、姿态图注意、人体动作捕捉、姿态引导图注意网络、动作模糊估计 | 两流自适应、Pose‑Guided Graph Attention, ACAE、Motion‑from‑Blur、Agent‑Centric Relation Graph | 1、6、20、20、28、22 |
| **8. 大规模数据集 & 基准** | COTS 检测、InstaOrder 几何顺序、CoNIC 细胞核、DanceTrack MOT、AV‑AVD、O​OD‑CV | 多标签/多任务标注、几何顺序标注、超分辨率分割、音视频同步标签 | 5、38、30、54、25、12 |
| **9. 可解释性与安全推理** | Saliency‑Guided Training、Counterfactual 解释、Deformable ProtoPNet、注意力可视化、医学诊断对抗防御 | 迭代掩码、对抗正则、可变形原型、迭代投票、特征‑门耦合 | 9、86、81、57、39 |
| **10. 其他新颖方向** | 激活函数创新 (FPLUS)、低光增强、超高分辨率分割、超曲面恢复、宽度/深度平衡的神经集成、语义‑几何同步、行为预测 | Power‑Unit‑with‑Sign、Decoupled Low‑light, Continuous Refinement Model、EMS‑Superquadric、Neural Ensembles、Riemannian Functional Map、MultiPath++ | 14、27、29、33、31、60、80 |

---

## 三、详细工作汇总（按方向分类）  

### 1. 跨域鲁棒与迁移学习  

| 编号 | 标题 | 核心贡献 & 方法特点 | 实验/数据 |
|------|------|----------------------|------------|
| **1** | **TAL: Two‑stream Adaptive Learning for Generalizable Person Re‑identification** | 提出 Two‑stream Adaptive Learning (TAL)，一个 **domain‑specific** 流使用 BN 参数捕获训练域统计；一个 **domain‑invariant** 流使用自适应 BN 近似未知域统计；两流通过 **adaptive matching layer** 动态聚合。 | 在单源、多源 DG‑ReID 任务上显著超越 SOTA。 |
| **6** | **Learning Context‑Aware Embedding for Person Search** | 搭建 **Attention Context‑Aware Embedding (ACAE)**，通过跨图像/跨实例的注意力循环搜索相似行人，隐式学习共乘者关系；加入 **Image Memory Bank** 提升训练效率。 | 各一阶段 Person‑Search 方法上取得 SOTA。 |
| **10** | **Heterogeneous Visible‑Thermal and Visible‑Infrared Face Recognition using Unit‑Class Loss and Cross‑Modality Discriminator** | **Unit‑Class Loss** 通过抑制模态信息保留身份信息； **Cross‑Modality Discriminator** 将图像配对分类融入网络，实现端到端跨模态人脸识别。 | 在 5 大跨模态人脸数据库上显著领先。 |
| **12** | **OOD‑CV: A Benchmark for Robustness to Out‑of‑Distribution Shifts of Individual Nuisances in Natural Images** | 构建含 10 种 nuisance（姿态、形状、纹理、环境等）的 OOD‑CV 基准，支撑 **图像分类、目标检测、3D 姿态估计** 的鲁棒性评测。实验显示： (1) 部分 nuisance 对性能影响极大； (2) 现有鲁棒方法提升有限； (3) CNN 与 Transformer 差距不大。 | 通过 4 大基准对比，提供细粒度鲁棒分析。 |
| **13** | **Anomaly‑Aware Semantic Segmentation by Leveraging Synthetic‑Unknown Data** | 生成 **Synthetic‑Unknown** 边界数据（Masked Gradient Update），并在交叉熵中强调边界，实现异常感知语义分割。 | 在两大异常分割数据集上创 SOTA。 |
| **15** | **Semi‑supervised Domain Adaptation via Sample‑to‑Sample Self‑Distillation** | 采用 **teacher‑student** 样本对，辅助特征在 teacher 与 student 之间做风格迁移，实现 **样本对自蒸馏**，渐进桥接源‑目标域差距。 | 在标准 SSDA 基准上显著提升。 |
| **57** | **Overcoming the Domain Gap in Contrastive Learning of Neural Action Representations** | 为跨动物神经‑行为数据设计 **Domain Gap Augmentation**，配合 **self‑supervised contrastive loss + ℓₚ‑ball adversarial augment**，提升对齐人类感知的 invariance。 | 在 Drosophila 多模态数据上验证显著改进。 |
| **58** | **Domain Adaptation of Networks for Camera Pose Estimation: Learning Camera Pose Estimation Without Pose Labels** | 通过 **DANCE** 框架，利用 3D 点云渲染合成标注图像，搭配 **无监督图像‑to‑图像翻译** 消除 synthetic‑real 域差距，实现 **无标签单目位姿学习**。 | 在真实数据上接近 fully‑supervised SCR 性能。 |
| **59** | **A Simple Long‑Tailed Recognition Baseline via Vision‑Language Model** | 将 **大规模对比视觉‑语言预训练模型** 直接用于 **长尾分类**（BALLAD），先在目标长尾数据上继续对比学习，再冻结 backbone，使用 adapter 强化 tail 类表征。 | 在 3 大长尾基准上刷新 SOTA。 |

### 2. 生成式 3D 重建与 NeRF 系列  

| 编号 | 标题 | 创新点 |
|------|------|--------|
| **2** | **Deblur‑NeRF: Neural Radiance Fields from Blurry Images** | **Deformable Sparse Kernel (DSK)** 模块模拟空间可变模糊核；联合优化 NeRF 与 DSK，实现 **从模糊图像恢复锐利 NeRF**，兼容运动模糊与散焦。 |
| **26** | **HDR‑NeRF: High Dynamic Range Neural Radiance Fields** | 将 **辐射场 + 物理曝光调制器** 两个隐函数结合，使用仅 LDR 多曝光图像训练，能够 **合成 HDR 视图** 并控制曝光。 |
| **47** | **Urban Radiance Fields** | 在 **街景户外** 场景中加入 **异步 LiDAR、曝光变换、天空分段先验**，提升大规模城市级 NeRF 重建质量。 |
| **44** | **TransMVSNet: Global Context‑aware Multi‑view Stereo Network with Transformers** | 引入 **Feature Matching Transformer (FMT)** 对多视图特征做自/交叉注意力；配合 **Adaptive Receptive Field** 模块，实现 **全局上下文感知的 MVS**，在 DTU、T&T、BlendedMVS 上获 SOTA。 |
| **18** | **VPFNet: Improving 3D Object Detection with Virtual Point based LiDAR and Stereo Data Fusion** | 使用 **Virtual Points** （密度介于 LiDAR 3D 点与 2D 像素之间）桥接分辨率差距；在 KITTI 上取得 **83.21% moderate AP** 与 **15 FPS**。 |
| **48** | **Motion‑from‑Blur: 3D Shape and Motion Estimation of Motion‑blurred Objects in Videos** | 采用 **可微渲染** 对 **多帧模糊** 进行统一参数化（位置、旋转、加速度、弹跳等），实现 **从强运动模糊视频估计 3D 形状 + 运动**。 |

### 3. 轻量化与高效推理  

| 编号 | 标题 | 关键技术 |
|------|------|----------|
| **7** | **TinyDefectNet: Highly Compact Deep Neural Network Architecture for High‑Throughput Manufacturing Visual Quality Inspection** | 通过机器驱动的 **Design Exploration** 生成仅 427K 参数、97M FLOPs 的网络，保持 NEU 缺陷基准的 SOTA 检测率，推理速度在 AMD EPYC 上提升 7.6‑9×。 |
| **8** | **Sparse DETR: Efficient End‑to‑End Object Detection with Learnable Sparsity** | **稀疏 Encoder Token** 只更新可能被 Decoder 参考的 10% token，配合 **auxiliary detection loss**，在 COCO 上比 Deformable DETR 更好且计算下降 38%。 |
| **16** | **Improved Knowledge Distillation via Adversarial Collaboration** | **ACKD** 通过 **多个 auxiliary learner + Adversarial Collaborative Module (ACM)** (attention + adversarial) 扩大学生模型容量，显著提升蒸馏效果。 |
| **31** | **On the Effectiveness of Neural Ensembles for Image Classification with Small Datasets** | 在 **固定计算预算** 下对比 **浅层 ensemble** 与 **更深/更宽单模型**，证明
