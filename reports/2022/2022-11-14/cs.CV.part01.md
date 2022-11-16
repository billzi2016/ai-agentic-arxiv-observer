# 2022-11-14 · cs.CV · Part 1/1

> 论文数：59 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑11‑14 cs.CV 每日研究动态报告  
**论文总数：59 篇**  
（以下内容全部基于论文摘要，未作任何推断或捏造；专有名词、模型、数据集等均保留原英文形式）

---

## 一、热点方向概览

| 方向 | 代表性主题 | 关键技术/创新点 | 受益子任务 |
|------|------------|----------------|------------|
| **人脸质量与识别** | IFQA、Unsupervised Face Recognition、Face Presentation Attack、Face Memorability | 像素级判别器、对抗式度量、合成数据、T‑衫攻击库 | 人脸恢复评估、跨域识别、攻击检测、机器记忆分析 |
| **3D视觉（检测 / 重建 / 融合）** | 半监督3D检测（Semi‑Sampling）、递归跨视图（RCV）、Cross‑Modality KD、CoAlign、Piecewise Planar Hull、Structured KD、LAPTNet、Self‑Sampling、Sparse View Synthesis、Latent‑NeRF、Self‑Aligning Radiance Fields、Vision‑Transformer‑Based 3D检测 | 半监督数据增强、仅2D标签的3D框回归、跨模态知识蒸馏、姿态错误鲁棒图、弱监督关键点＋平面Hull、结构化蒸馏、LiDAR‑辅助投影、少量样本的稀疏视图合成、深度正则化 | 自动驾驶、机器人导航、AR/VR、无人机测绘、智能安防 |
| **Vision‑Transformer 与模型压缩** | BiViT、FcaFormer、ParCNetV2、PKCAM、BiViT、Binary Vision Transformer、结构化蒸馏、Pruning、Mask‑based大规模预训练（EVA） | Softmax‑aware 二值化、跨层二值化、权重可学习尺度、前向交叉注意力、超大卷积核、通道注意力、全局‑局部统一卷积块、稀疏权重蒸馏、Masked视觉表示 | 轻量化部署、移动端/边缘计算、跨任务迁移 |
| **对比学习 / CLIP 方向** | ContextCLIP、Info‑guided Pixel Aug、The Role of Local Alignment、Zero‑shot Captioning、Arbitrary Style Guidance、MachineMem | 语义上下文对齐、信息量驱动像素增强、局部‑全局一致性、Anchor‑augmented跨模态对齐、任意风格引导、机器记忆度量 | 零样本分类、检索、图文对齐、跨域微调、图像描述 |
| **自监督 / 域适应** | Meta‑Learning dehazing、Domain‑relevant contrastive、Self‑Supervised Image Restoration、PiPa、Robust Shape‑Sensitization、Stain‑invariant SSL、Self‑Distillation OBD‑SD、Self‑Training Liver Histopathology | 元学习抽取域特征、对比正则、噪声‑模糊对偶监督、像素‑Patch自监督、形状感知对抗、染色不变特征、在线批次扩散、教师‑学生自训练 | 去噪/去雾、医学影像、语义分割、工业异常检测 |
| **医学影像、组织病理 & 组织学** | Hyperspectral Bayesian GCN、Self‑distillation for metric learning、Self‑aligned depth‑regularized Radiance Fields、Stain‑invariant SSL、Seeded iterative clustering、Unsupervised registration (BraTS‑Reg)、WSI MIL (SeqShort) | 贝叶斯层图卷积、强化度量学习、深度融合的NeRF、染色归一化、交互式聚类、逆一致性加权、序列短化、全局‑局部注意力 | 分类、配准、异常检测、报告生成 |
| **异常检测 / 质量检测** | DroneNet、FAPM、LGN‑Net、Robust Deep Learning for AD、Edge2Vec (Jigsaw) | Self‑ONN、Patch‑wise内存、局部‑全局双支路、可信度估计、硬负样本三元组 | 人群密度、工业缺陷、视频异常、拼图重建 |
| **生成模型、文本‑图像/3D** | Paella、Arbitrary Style Guidance、Latent‑NeRF、Composed Image Retrieval、Text‑Feedback Retrieval、Vision‑Diffusion、Art style guidance、GAN‑based NRSfM | 单模型快速采样、任意图像风格引导、潜空间NeRF、局部不确定性正则、跨模态检索、文本指令驱动 | 文本‑图像生成、3D形状重建、检索交互 |
| **安全与隐私** | T‑shirt Attack Database、Unsupervised Face Recognition使用Synthetic Data、AttenFace（考勤） | 新型呈现攻击、合成无标签驱动、实时人脸考勤系统 | 人脸系统安全、隐私友好训练 |
| **数据集/基准** | SportsMOT、DIO、AI4Food‑NutritionDB、LSA‑T、TFPA、DroneNet 数据、FE‑Wireframe、FE‑Blurframe、BraTS‑Reg、Paella、LSA‑T、etc. | 大规模真实/合成场景、跨模态标注、细粒度营养标签 | 推动新任务评估、促进跨任务迁移 |

> **整体趋势**：  
> 1. **从“数据量”向“标签质量”转移**——大量工作提出仅需少量或弱标签（如 2D 框、关键点、合成无标签）即可完成 3D 检测或高质量恢复。  
> 2. **跨模态、跨任务知识蒸馏**日益普遍，尤其是从 LiDAR、文本到视觉的迁移（CMKD、Structured KD、LAPTNet）。  
> 3. **模型压缩与二值化**进入 Transformer 时代（BiViT、Binary Vision Transformer），并伴随自适应软‑max 二值化、跨层处理等细粒度技术。  
> 4. **对比学习向像素/局部粒度细化**（Info‑guided Pixel Aug、Local Alignment），并结合信息理论（InfoMin）提升医学图像的局部表示。  
> 5. **安全、隐私、可解释性**成为独立子主题：T‑衫攻击、合成数据的无监督识别、可解释的像素级质量评估（IFQA）。  

---

## 二、代表性工作详解

### 1. 人脸质量评估与识别  
| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|------|----------|----------|-----------|
| **[1] IFQA** | *Interpretable Face Quality Assessment* | 首个基于对抗框架的**像素级**人脸质量评估器，能够输出局部解释（眼、鼻、口）。 | 生成器模拟恢复，判别器逐像素打分；可直接作为**目标函数**提升恢复模型。 | 在多种恢复架构和困难场景下显著超越通用或面部 IQA 指标。 |
| **[29] USynthFace** | *Unsupervised Face Recognition using Unlabeled Synthetic Data* | 使用**未标注合成人脸**进行自监督学习，最大化同实例两次增强的相似度。 | 大规模几何/颜色变换 + GAN‑based 增强；无需真实身份标签。 | 在多个公开数据上实现相对较高的识别准确率，验证合成数据可行性。 |
| **[31] TFPA** | *Attacking Face Recognition with T‑shirts* | 建立**T‑shirt呈现攻击数据库**（1608 攻击），并评估现有检测算法的迁移泛化。 | 提出深度差异、异常检测及融合三种检测方案。 | 多种 SOTA 攻击检测在新库上表现下降，说明实用性安全风险。 |
| **[18] ROC Uncertainty** | *Assessing Uncertainty in Similarity Scoring* | 对**ROC 曲线**的统计不确定性提供渐进保证，指出传统 bootstrap 在 U‑statistic 场景的危害。 | 引入再中心化技术，保障公平性度量的可靠性。 | 在真实人脸数据集上实验，验证改进的 ROC 评估更稳健。 |
| **[45] AttenFace** | *Real Time Attendance System using Face Recognition* | 将人脸识别嵌入**课堂考勤**流水线，支持并行多教室、10 min 截帧。 | 与 Moodle 等系统解耦，降低计算量（实时 ≈10 min） | 在实际校园部署，实现无人工干预的自动考勤。 |

> **趋势**：从**质量度量**（IFQA）到**隐私友好训练**（USynthFace）再到**安全防护**（TFPA、ROC Uncertainty），人脸技术正向可解释、可持续、可防护的方向深化。

---

### 2. 3D 目标检测、场景重建与跨模态学习  

| 编号 | 题目 | 任务 & 场景 | 创新点 | 关键实验/提升 |
|------|------|------------|--------|----------------|
| **[3] Semi‑Sampling** | *Boosting Semi‑Supervised 3D Object Detection* | 半监督 3D 检测（ScanNet、SUN‑RGBD、KITTI） | GT‑sample 与 pseudo‑sample 数据库 + 随机抽样增广（gt‑sampling 的半监督延伸） | 仅 10%/1% 标注数据，分别在 ScanNet、KITTI 获得 +3.1/6.4 mAP（@0.25/0.5）等大幅提升。 |
| **[4] Recursive Cross‑View (RCV)** | *Use Only 2D Detectors to Achieve 3D Object Detection* | 无 3D 标注，仅 2D 框/分割 → 完全定向 3D 包围盒 (SUN‑RGBD、KITTI) | 三视图原理 + 递归框‑体生成， frustum‑based 迭代直至收敛 | 超越现有 2D‑based 方法，实时 7 fps RGB‑D 传感器部署。 |
| **[12] CMKD** | *Cross‑Modality Knowledge Distillation for Monocular 3D Detection* | 单目相机 → 3D 检测（KITTI、Waymo） | LiDAR → 图像的特征/响应双向蒸馏 + 半监督扩展 | 在 KITTI test、Waymo val 上 1st，性能显著领先。 |
| **[17] CoAlign** | *Robust Collaborative 3D Object Detection in Presence of Pose Errors* | 多车/多机器人协同 3D 检测，考虑姿态误差 | 代理‑object pose graph + 多尺度特征融合；不需姿态真值监督 | 在多数据集上降低相对定位误差，SOTA 检测表现。 |
| **[40] Piecewise Planar Hull** | *Semi‑Supervised Learning of 3D Shape and Pose from 2D Images* | 仅 2D 关键点 + 半监督，估计 3D shape+pose | 手工定义的 **piece‑wise planar hull** 先验，利用 unlabeled 数据一致性 | 使用半标注即可达到全监督水平（≈50% 标注） |
| **[57] Structured Knowledge Distillation** | *Towards Efficient and Compact Multi‑View 3D Detection* | 多视图 BEV 检测（nuScenes） | 空间‑时序蒸馏、BEV 响应蒸馏、权重继承 | +2.16 mAP / +2.27 NDS，显著提升轻量模型。 |
| **[58] LAPTNet** | *LiDAR‑Aided Perspective Transform Network* | 生成语义鸟瞰图（NuScenes） | LiDAR‑辅助的透视变换 bypass depth 预测 | 相比纯视觉提升 8.8 pp / 38% |
| **[24] SVS** | *Adversarial refinement for sparse novel view synthesis* | Sparse view novel view synthesis（少参考图） | Radiance field + 对抗 + 感知损失，专注**hallucination** | 最高 60% 感知误差提升；适用于大基线场景。 |
| **[47] Latent‑NeRF** | *Shape‑Guided Generation of 3D Shapes and Textures* | 文本‑驱动 3D 生成 | 将 NeRF 移入潜空间；引入 **Sketch‑Shape** 约束；支持 **Latent score distillation** | 在公开 3D 生成基准上实现更高质量、显著加速。 |
| **[38] Self‑Aligning Depth‑regularized Radiance Fields** | *Asynchronous RGB‑D Sequences* | 无同步 RGB‑D（无人机） | 时间‑姿态函数 SE(3) 隐式映射 + 联合优化 | 在合成与真实异步数据上均显著优于无正则化基线。 |

> **总体走向**：  
> - **标注依赖**被**弱监督**、**半监督**、**跨模态蒸馏**等方式削弱；  
> - **多视图/多模态信息融合**（LiDAR、单目、2D多视图）已成为提升检测鲁棒性的主流手段；  
> - **稀疏视角 / 大基线**场景的 **hallucination**（SVS、Latent‑NeRF）开始受到关注。

---

### 3. Vision Transformer（ViT）与模型压缩  

| 编号 | 题目 | 方向 | 关键技术 | 实验表现 |
|------|------|------|----------|----------|
| **[5] BiViT** | *Extremely Compressed Binary Vision Transformer* | 二值化 ViT | **Softmax‑aware Binarization**（关注长尾分布） & **Cross‑layer Binarization** + **Parameterized Weight Scales** | TinyImageNet ↑19.8% ，ImageNet Top‑1 75.6%（媲美 Swin‑S），COCO mAP 40.8（Swin‑T + Cascade Mask‑RCNN） |
| **[11] ParCNetV2** | *Oversized Kernel with Enhanced Attention* | CNN ↔ Transformer 混合 | **超大卷积核（kernel = 2×输入）** → 长程感受野 + 隐式位置编码；**Bifurcate Gate Unit** 实现自注意力式加权 | 在多个 CV 基准超越传统 CNN 与 Hybrid 模型；代码即将公开 |
| **[15] FcaFormer** | *Forward Cross Attention in Hybrid Vision Transformer* | 前向跨块注意 | **Learnable Scale Factors (LSFs)** + **Token Merge & Enhancement (TME)**，实现跨块 token 交互 | Imagenet Top‑1 83.1%（16.3 M 参数，3.6 B MACs），比 EfficientFormer +0.7% 而参数减半 |
| **[50] EVA** | *Exploring Limits of Masked Visual Representation Learning at Scale* | 大规模自监督 ViT | **Masked Image‑Text Feature Reconstruction**，1 B 参数，仅用公开数据 | 在 ImageNet、LVIS、COCO 等多任务上创下 SOTA，且可作为 CLIP 视觉塔的强初始化 |
| **[56] Channel Pruning** | *Pruning Very Deep Neural Network Channels* | 结构化剪枝 | 两步 LASSO + 最小二乘重建，支持多层/多分支；在 VGG‑16、ResNet、Xception 上 2×~5× 加速，误差几乎不增 | 代码已开源 |
| **[57] Structured Knowledge Distillation** | *Efficient & Compact Multi‑View 3D Detection* | 蒸馏压缩 | **空间‑时序蒸馏** + **BEV 响应蒸馏** + **权重继承** | 在 nuScenes 上 2.16 mAP、2.27 NDS 增益，显著提升轻量化 BEV 检测模型 |
