# 2021-06-14 · cs.CV · Part 1/1

> 论文数：43 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑06‑14 cs.CV 研究动态报告**  
（共收录 43 篇论文，本文依据摘要原文信息撰写，未作任何虚构或推断）

---

## 1. 当日热点方向概览

| 方向 | 涉及篇数 | 关键技术关键词 |
|------|----------|----------------|
| **跨模态 / 多光谱视觉** | 6 | 3D‑LiDAR‑RGB 融合、热红外、可见光‑红外‑热成像、深度图补全、极坐标流、极化 |
| **图像生成与高效编辑** | 6 | 单图像训练（SinIR、SinGAN）、随机像素置换、语义先验、事件相机、GAN‑free 重建、风格保留 |
| **对抗鲁棒性与噪声标签** | 3 | 对抗攻击样本选择、Influential‑Rank 后训练、人与机器视觉差距评估 |
| **医学/生物图像分割** | 4 | 生物图像实例分割、热图像域适应、脑 MRI 多分类、脑皮层向量场比较 |
| **视频/时序任务** | 5 | 视频超分辨率（GBR‑WNN）、帧插值（TimeLens）、流式 LiDAR 检测（PolarStream）、视觉 Transformer 对分布偏移的鲁棒性、视频检测（SGE‑Net） |
| **人脸/身份识别** | 5 | 多模态伪装人脸库、合成面孔感知实验、姿态编辑（Pixel‑Attention‑Sampling）、属性‑年龄迁移、UV‑纹理生成 |
| **目标检测与域适应** | 4 | 单阶段检测（SSD / YOLOv5）注意力域适应、两阶段检测与特征金字塔、快速泊车位检测、PV 模块缺陷检测 |
| **新型网络结构** | 4 | 纯 MLP（S²‑MLP）、形态学 NAS（Morphological‑NAS）、量子卷积网络（Quanvolution），以及高分辨率 GAN 的改进 Transformer（HiT） |
| **其它应用** | 7 | 艺术作品表面拓扑归属、自动化 PV 检测、遥感拼接无缝、UI 组件检测、3D 曲面图自动解释、深度特征匹配基准（DFM）等 |  

上述方向彼此交叉频繁，例如 **跨模态感知** 与 **医学/生物图像**、**图像生成** 与 **对抗鲁棒性** 的结合，显示出 CV 社区正向“多源信息融合 + 高效轻量化” 方向聚拢。

---

## 2. 关键技术与代表性工作

### 2.1 跨模态 / 多光谱感知  

| 编号 | 题目 | 方法核心 | 任务/数据 | 亮点 |
|------|------|----------|------------|------|
| 2 | Bayesian dense inverse searching algorithm for real-time stereo matching in minimally invasive surgery | 在“dense inverse searching”基础上引入贝叶斯框架，对不同尺度的图像块进行概率评估；加入空间高斯混合分布处理像素级不确定性 | 实时（10 Hz）640×480 手术场景，单核 i5‑9400 | 在纹理缺失、Lambertian 失真情况下深度误差更低、漏检更少 |
| 6 | Self-training Guided Adversarial Domain Adaptation For Thermal Imagery | 结合对抗域适配与自训练：先用对抗方式对齐 RGB 与热图像分布，再对目标域热图像产生伪标签进行自训练 | 源域 MS‑COCO（RGB），目标域 FLIR‑ADAS（热） | 在不需要 RGB‑热配对的情况下提升热图像目标检测/分割的精度，超过 SOTA 对抗适配 |
| 16 | Deterministic Guided LiDAR Depth Map Completion | 通过 RGB 引导的超像素分割后为每个超像素拟合平面或凸包，再用针孔相机模型插值稀疏 LiDAR 深度 | KITTI 深度补全基准 | 非深度学习方案在精度上已超越多数学习方法，展现传统几何方法仍具竞争力 |
| 31 | PolarStream: Streaming Lidar Object Detection and Segmentation with Polar Pillars | 极坐标系的点云扇区（polar pillars）＋多尺度邻域填充、特征去畸变、距离分层卷积，实现流式检测 | nuScenes（实时） | 与同类基于笛卡尔坐标的流式方法相比，显著降低计算/内存消耗，且检测精度持平 |
| 20 | Computer Vision Tool for Detection, Mapping and Fault Classification of PV Modules in Aerial IR Videos | 基于 UAV 红外视频的模块自动提取 → ResNet‑50 分类 10 类缺陷 | 4.3 M IR 图像，107 842 个模块 | 单模型可每日检查 3.5‑9 MW PV，自动化水平极高，支撑大规模热成像数据集建设 |
| 8 | Sejong Face Database: A Multi-Modal Disguise Face Database | 收集 8 种伪装配件 + 7 种组合，覆盖可见光、可见光+红外、红外、热四光谱 | 100 人（30 + 70） | 为伪装人脸识别提供首个多光谱、严苛伪装数据，baseline 检测结果已公开 |

**趋势**：从单光谱向多光谱、极坐标、热/红外融合拓展；在医学、工业、无人机等真实场景中，**实时性** 与 **几何约束** 成为提升鲁棒性的关键手段。

---

### 2.2 图像生成、编辑与高效重建  

| 编号 | 题目 | 方法核心 | 任务/数据 | 亮点 |
|------|------|----------|------------|------|
| 3 | SinIR: Efficient General Image Manipulation with Single Image Reconstruction | 只用单张自然图像进行多尺度重建训练；通过随机像素置换（Pixel‑shuffling）提升质量；训练目标为像素重建而非 GAN 对抗 | 超分辨率、编辑、风格迁移等 7 项任务 | 与同类 SinGAN 相比训练提速 33.5×，仍保持竞争性能 |
| 12 | Context-Aware Image Inpainting with Learned Semantic Priors | 通过预训练任务的 **semantic priors**（知识蒸馏）引入高层语义信息；自适应融合全局语义与局部纹理的生成器（SPL） | Places2、CelebA、Paris StreetView 填充 | 在复杂场景中实现语义一致且纹理自然的填补，刷新 SOTA |
| 15 | Automated Parking Space Detection Using Convolutional Neural Networks | 使用 LeNet 与 AlexNet 在 Caffe+DiGITS 框架上训练，检测停车位占用状态 | Witwatersrand 大学停车场视频 | 验证集、外部 PKLot 数据集均达 99% 准确率，展现模型对跨场景的泛化 |
| 18 | TimeLens: Event‑based Video Frame Interpolation | 将事件相机的高频亮度变化与传统光流/合成残差两种方式融合；双向贡献（等价贡献法） | 3 个人造、2 真实高速运动基准 | PSNR 提升最高 5.21 dB，发布大规模高速事件数据集 |
| 35 | Improved Transformer for High‑Resolution GANs (HiT) | 低分辨率多轴阻塞自注意力 + 高分辨率去除自注意力，仅保留 MLP；跨层自调节（Cross‑Attention） | ImageNet‑128、FFHQ‑256 | FID 达 30.83 / 2.95，计算复杂度近线性，是首个 **完全无卷积** 的高分辨率生成器 |
| 36 | Face Age Progression With Attribute Manipulation (FAWAM) | 两阶段：属性感知的金字塔 GAN 负责年龄变化；随后属性 GAN 在保持身份的前提下调节属性 | 大规模人脸数据集（具体未列） | 同时实现 **年龄** 与 **属性** 双向可控，量化/质化结果均显著提升 |

**趋势**：**单图像学习**、**语义先验** 与 **事件/时序信息** 正在削减训练成本并提升编辑质量；在高分辨率合成方面，Transformer 正通过结构剪枝实现可接受的计算开销。

---

### 2.3 对抗鲁棒性、噪声标签与人机视觉差距  

| 编号 | 题目 | 方法核心 | 任务/数据 | 亮点 |
|------|------|----------|------------|------|
| 4 | Selection of Source Images Heavily Influences the Effectiveness of Adversarial Attacks | 大规模模型‑模型转移实验（7 种 DNN、包括 ViT），系统分析不同源图像对攻击转移成功率、L2/L∞ 扰动的影响；提出识别“低质量源图像”的简易方法 | ImageNet 攻击实验 | 同等样本数下，转移成功率差 12.5%；提供源图像挑选策略提升评测可靠性 |
| 11 | Influential Rank: A New Perspective of Post‑training for Robust Model against Noisy Labels | 利用已训练模型在决策边界上的 **影响力** 来剔除高影响噪声样本，逐步细化边界 | 多种真实/合成噪声标签数据集 | 与现有噪声学习方法组合后显著提升准确率，证明后训练可有效缓解过拟合 |
| 26 | Partial success in closing the gap between human and machine vision | 人类对 17 个 OOD 数据集的 85 120 次实验 vs. 多种自监督 / 对抗 / CLIP / ViT / 大规模模型；评估 **鲁棒性**、**一致性** 与 **规模效应** | ImageNet‑1K 之外的长尾 OOD 数据 | (1) 视觉Transformer 越大越接近人类； (2) 仍存在显著“图像层级一致性”差距； (3) 数据规模提升有助但非万能 |

**趋势**：对抗攻击与噪声标签研究正从 **“模型端”** 向 **“数据端”** 迁移，强调挑选或过滤数据（源图像、噪声样本）对提升鲁棒性的重要性；与此同时，**人机差距实验** 为评估新模型的真实认知能力提供了标准化基准。

---

### 2.4 医学与生物图像实例分割、分析  

| 编号 | 题目 | 方法核心 | 任务/数据 | 亮点 |
|------|------|----------|------------|------|
| 5 | Object‑Guided Instance Segmentation With Auxiliary Feature Refinement for Biological Images | 先检测对象中心点 → 预测框 → 在框内进行 **对象引导的粗‑细分割**；辅助特征精炼模块在边界区域进行稠密点采样 | 生物图像 3 数据集（神经细胞、植物表型等） | 在同框多对象、低对比度情况下实现更准确分割 |
| 22 | Deep Transfer Learning for Brain Magnetic Resonance Image Multi‑class Classification | 基于 ResNet‑50 与 discriminative fine‑tuning，对 3 公开 MRI 数据集 + 自建数据集进行脑肿瘤多类分类 | Harvard Whole Brain Atlas、SBME、作者自建 86 类别 | 在自建数据集上 86.40% 准确率，展示迁移学习在医学诊断中的可行性 |
| 28 | Comparing vector fields across surfaces: interest for characterizing the orientations of cortical folds | 将曲面向量场映射到统一参数域，利用微分几何实现跨表面比较；用于定量评估皮层褶皱方向的可重复性 | 实际人脑皮层 MRI 数据 | 提供了可复用的 **向量场统计框架**，对脑结构研究有广泛潜在价值 |
| 42 | Weakly‑Supervised Photo‑realistic Texture Generation for 3D Face Reconstruction | UV‑采样器 + UV‑生成器，利用伪真值（3DMM 纹理 + 输入图像）进行弱监督；多判别器降低 UV 完整度缺陷 | 单张人脸图 → UV 纹理图 | 在缺少真实 UV 标注的情况下实现高保真 3D 纹理，降低数据需求 |

**趋势**： **弱监督** 与 **跨模态融合** 成为医学图像分割/重建的关键路径，尤其在标注稀缺的场景下（如 3D 纹理、皮层向量场）通过几何先验或自监督提升效果。

---

### 2.5 视频、时序视觉与高效检测  

| 编号 | 题目 | 方法核心 | 任务/数据 | 亮点 |
|------|------|----------|------------|------|
| 9 | Group‑based Bi‑Directional Recurrent Wavelet Neural Networks for Video Super‑Resolution | 基于 **group‑of‑pictures** 的双向 RNN + **时域小波注意力（TWA）**；在每帧之间共享隐藏状态，提升长程运动捕获 | 多视频 SR 基准 | 在 PSNR/SSIM 上优于 SOTA，特别在大幅运动场景 |
| 13 | SGE net: Video object detection with squeezed GRU and information entropy map | **Squeezed GRU**（通道压缩）+ 信息熵注意力；显著降低参数（6.33 M→0.67 M）且提升 mAP 3.7% | 视频检测基准（未指明） | 兼顾轻量化与精度，适合资源受限设备 |
| 17 | Attention‑based Domain Adaptation for Single Stage Detectors | 对 **单阶段** 检测器（SSD、YOLOv5）引入 **局部注意力**，实现从图像级到实例级的逐层特征对齐 | 多域检测基准（如 Cityscapes→FoggyCityscapes） | 在不需 region proposal 的情况下，超越专用两阶段适配方法 |
| 31 | PolarStream (已列) | 极坐标流式点云感知 | 同上 | — |
| 7 | 2nd Place Solutions in the HC‑STVG track of Person in Context Challenge 2021 | 使用 **YoloV5 + DeepSort（FastReID 替代）** + 视觉 Transformer 进行 **跨模态（文本‑视频）** 人物定位 | PIC Challenge 视频检索 | 通过语义属性过滤、跨模态 Transformer 实现 0.30025 vIoU，展示文本‑视觉对齐的实用性 |
| 32 | Magic Layouts: Structural Prior for Component Detection in User Interface Designs | 学习移动端 UI 布局的 **结构先验**，对 region proposal 进行条件约束 | 手绘或截图 UI 组件检测 | 首次将 UI 布局共现关系编码为先验，提升检测鲁棒性 |
| 34 | Toward Automatic Interpretation of 3D Plots | 生成
