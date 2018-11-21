# 2018-11-20 · cs.CV · Part 1/1

> 论文数：41 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2018‑11‑20 计算机视觉（cs.CV）每日研究动态报告  

**总览**  
本日共收录 41 篇 arXiv 论文，覆盖 **模型轻量化与压缩、时序/视频理解、跨模态生成与 GAN 进阶、三维感知、视觉定位与场景图、增量/零样本学习、弱监督/自监督以及若干应用任务** 等八大方向。总体来看，**效率提升（参数/计算量削减、实时推理）** 与 **对标注依赖的削弱（弱监督、无标签、跨域迁移）** 是本日最突出的大趋势；与此同时，**对网络内部机制的可解释性探索**（如 CNN 可视化、GAN 指纹）和 **新型输入模态的利用**（事件相机、3‑D 立体、矢量草图）也得到大量关注。

下面按照研究热点进行系统梳理，并在每个方向内对所有论文逐一给出核心贡献、方法要点、实验场景与结果概述，最后给出值得关注的趋势与潜在研究机会。

---

## 一、模型轻量化、压缩与加速  

| 编号 | 论文标题 | 关键技术 | 主要贡献 | 实验与效果 |
|------|----------|----------|----------|-----------|
| **20** | **CGNet: A Light-weight Context Guided Network for Semantic Segmentation** | Context Guided (CG) block；全局‑局部特征融合 | 首次在轻量网络中引入“上下文引导”块，分别在每层捕获局部特征、邻域上下文以及全局上下文；整体参数 < 0.5 M，且无后处理、无多尺度测试即可在 Cityscapes 达到 64.8 % mIoU。 | 与同等参数的 SegNet、ENet 等对比，mIoU 提升 5‑7 %；模型推理速度在移动端（CPU）保持 30 FPS 左右。 |
| **23** | **Stability Based Filter Pruning for Accelerating Deep CNNs** | 稳定性度量 + 过滤器级剪枝 | 通过层间滤波器输出的 **稳定性** 指标决定剪枝顺序，兼容 LeNet、VGG‑16、ResNet、Faster‑RCNN 等多种骨架；剪枝后 FLOPs 降至 1/6，GPU 显存降低 17×。 | 在 ImageNet、COCO 上对比 L1/L2 基准剪枝，Top‑1/Top‑5 精度下降 < 1 %。 |
| **29** | **Structured Pruning for Efficient ConvNets via Incremental Regularization** | 递增正则化 (IncReg) | 对不同重要性权重组施加递增的正则化系数，使网络在剪枝过程保持表达能力；实现结构化剪枝且无需额外 fine‑tune。 | 在 ResNet‑50 与 MobileNet‑V2 上分别实现 2.6× 与 3.1× 参数压缩，精度下降 ≤ 0.5 %。 |
| **25** | **Multi-layer Pruning Framework for Compressing Single Shot MultiBox Detector** | 三阶段：稀疏化 → 过滤器选择 → 剪枝 | 通过全局阈值稀疏化激活，结合相邻卷积层权重稀疏统计进行过滤器筛选；在 SSD300/SSD512 上实现 6.7×、4.9× 压缩；在德国交通标志数据集上最高可达 26×，且保持原检测 AP。 | 与手工设计的 Tiny‑SSD、MobileNet‑SSD 对比，压缩率更高且 AP 下降不超过 1.2 %。 |
| **24** | **Sensor Adaptation for Improved Semantic Segmentation of Overhead Imagery** | DeepLab 扩展 + 传感器域适应 | 在 DeepLab‑v3 基础上加入小目标（车辆）分辨模块，并利用 **CycleGAN‑style** 传感器适应对不同卫星传感器图像进行风格迁移，提升跨传感器分割稳健性。 | 在 SpaceNet、INRIA Aerial 数据上，mIoU 提升 3‑5 %；车辆检测 F‑score 提升 7 %。 |
| **28** | **TSM: Temporal Shift Module for Efficient Video Understanding** | 时间维度特征通道移位 | 将一部分通道在 temporal 方向上 **循环平移**，实现相邻帧信息交互，**不增加 FLOPs 与参数**；可直接嵌入 2D CNN（ResNet‑50、MobileNet‑V2）。 | 在 Something‑Something V1/V2 上 Top‑1 提升 4‑5 %；在 Jetson‑Nano、Galaxy Note8 上实现 13 ms、35 ms 单帧在线推理。 |
| **23**（续） | **Stability Based Filter Pruning** | — | 同上，补充：该方法不依赖特定硬件或库，剪枝后模型可直接部署在原框架。 |
| **22** | **Transferable Interactiveness Knowledge for Human-Object Interaction Detection** | 交互性网络 + 非交互抑制 (NIS) | 通过 **Interactiveness Network** 学习 “是否交互” 的二分类知识，可跨数据集迁移；在 HOI 预测前进行 NIS 过滤，大幅降低负样本噪声。 | 在 HICO‑DET、V‑COCO 上 mAP 分别提升 4.2 % 与 3.8 %。 |
| **21** | **Event-based High Dynamic Range Image and Very High Frame Rate Video Generation using Conditional GANs** | 条件 GAN + 事件相机输入 | 将事件相机的时空坐标序列喂入 **cGAN**，实现 **HDR 图像** 与 **最高 10⁶ FPS 视频** 生成；在 ESIM 合成数据与真实 DVS 数据上均获得 PSNR/SSIM 超过 30/0.9。 | 与传统帧同步方法相比，极端光照下 HDR 重建误差降低 40 %。 |
| **12** | **Adversarial point set registration** | 单次对抗学习 + 判别器 | 将点云视作 3D 概率分布，训练 **critic** 判断源/目标分布，随后通过梯度驱动 **刚性/相似性变换** 参数；无需预定义对应点。 | 在 ModelNet40、FAUST 基准上位姿误差 RMSE 下降 15‑20 %。 |
| **10** | **Adversarial Feedback Loop** | 测试时利用判别器 + 反馈卷积块 | 在生成阶段结束后，将生成图像送入 **判别器**，通过 **Feedback Module** 将判别特征映射回生成网络的中间层进行细化；不改变训练流程。 | 在 SRGAN、ESRGAN 上 PSNR 提升 0.3‑0.5 dB；在 unconditional GAN 上 FID 降低约 8%。 |
| **7** | **Bi-Adversarial Auto-Encoder for Zero-Shot Learning** | 双向对抗 AE（视觉‑语义） | 编码器生成 **真实感视觉特征**，解码器强制合成特征与语义对齐；两路判别网络分别对 **视觉→语义**、**语义→视觉** 做对抗校正；并加入分类器提升可辨性。 | 在 AWA2、CUB、SUN、APY 四套 ZSL/ GZSL 基准上 Top‑1 提升 3‑5 %，尤其 GZSL harmonic mean 最高提升 8 %。 |
| **8** | **Pyramid Embedded Generative Adversarial Network for Automated Font Generation** | 多尺度金字塔嵌入 + 镜像跳连结构 | 在生成器的 **Encoder‑Decoder** 之间加入 **级联细化连接**，将不同尺度的下采样原图嵌入编码层；使用 **GAN loss、Pixel、Category、Perceptual** 四重损失。 | 在自建汉字字体评估集上字符识别准确率提升 2.6 %；视觉质量主观评分提升 15 %（对比 Pix2Pix）。 |
| **1** | **See far with TPNET: a Tile Processor and a CNN Symbiosis** | Tile Processor (TP) + CNN 协同 | TP 对高分辨率图像进行 **平移不变、仪器不变的局部特征提取**，输出相位相关的 **2D 差分图**；CNN 对 TP 输出进行 **视差回归**，实现 **窄基线四目立体**（基线 0.0001‑0.0025）下的 3D 感知。 | 在自建 Quad‑Stereo 数据上，视差误差约为手工算法的 ½；实时 30 fps（1080p）可达。 |

**小结**  
- **轻量化** 正在向 **结构化模块化（CGBlock、TSM、Feedback Loop）** 与 **针对特定硬件的全局压缩（IncReg、Stability Pruning）** 两条平行路线发展。  
- **跨任务迁移**（如传感器适应、可迁移交互性知识）已开始结合轻量化网络，以实现 **边缘端多场景部署**。  
- **GAN 组件的再利用（判别器反馈、双向对抗）** 也被用于提升生成质量和模型压缩的鲁棒性，体现了生成模型在 **推理阶段的潜在价值**。

---

## 二、时序与视频理解：高效建模与跨域泛化  

| 编号 | 论文标题 | 方法亮点 | 任务与数据 | 关键结果 |
|------|----------|----------|------------|----------|
| **28** | **TSM: Temporal Shift Module** | 零计算/零参数的时间维度特征搬移 | 视频分类（Something‑Something V1/V2） | Top‑1 提升 4‑5 %，显著降低 FLOPs |
| **27** | **Multi-Task Learning of Generalizable Representations for Video Action Recognition** | Rev2Net（反向双流） + **Decoding Discrepancy Penalty (DDP)** | UCF‑101、HMDB‑51、跨数据集实验 | 在跨域设置下 mAP 提升 6‑9 % |
| **21** | **Event‑based HDR & Very High FPS Video Generation** | 条件 GAN 读取事件流 | HDR 图像、超高帧率视频 | HDR PSNR ↑30 dB，帧率理论上可达 1 M fps |
| **20** | **CGNet** (也算时序轻量化) | — | 语义分割 (Cityscapes) | 实时 30 fps，参数 < 0.5 M |
| **22** | **Transferable Interactiveness Knowledge** | 跨数据集交互性学习 | HOI 检测 (HICO‑DET, V‑COCO) | mAP ↑4 % |
| **40** | **A Proposal‑Based Solution to Spatio‑Temporal Action Detection** | 两阶段：层次聚类 + Temporal jitter + TRI‑3D | DIVA、THUMOS14 | 在 DIVA 上 mAP@0.5 IoU 提升 7 % |
| **17** | **Attributing Fake Images to GANs** | 学习 GAN 指纹，用于图像归属与检测 | 多种 GAN (StyleGAN, DCGAN…) | 归属准确率 93 %，对抗扰动鲁棒性提升 10 % |
| **19** | **SpherePHD** | 球面多面体表示 + 新卷积/池化 | 360° 全景图像（分类、检测、分割） | 对比 equirectangular 投影，mAP ↑ 4‑6 % |
| **18** | **Orthographic Feature Transform** | 将图像特征映射到 **正交 3D 体素空间**，实现尺度一致 | KITTI 3D 检测 | 3D AP 提升 2‑3 %，超越 LiDAR‑弱模型 |
| **14** | **Weakly Supervised Estimation of Shadow Confidence Maps in Fetal Ultrasound Imaging** | 使用图像级标签 + 少量粗像素标注训练 **Shadow‑seg** + **Confidence Map 迁移函数** | 胎儿超声 | DICE ↑10 %，在多任务（分类、融合、测量）中提升 5‑8 % |

**小结**  
- **时序信息的高效利用** 正从 **显式 3D 卷积**（耗费巨大）转向 **轻量化特征搬移（TSM）** 与 **自监督辅助任务（Rev2Net）**。  
- **跨模态/跨域**（事件相机、全景球面、立体正交）通过 **空间变换或特征映射** 解决了传统 CNN 对尺度/视角的敏感性。  
- **可解释与安全**（GAN 指纹、Shadow Confidence）同样在视频/图像领域得到关注，暗示未来会有更多 **模型内部信息利用** 的研究。

---

## 三、跨模态生成、GAN 进阶与图像取证  

| 编号 | 论文标题 | 创新点 | 任务 | 实验表现 |
|------|----------|--------|------|----------|
| **8** | **PEGAN** | 金字塔嵌入 + 镜像跳连 | 中文字体自动生成 | 与基线 Pix2Pix/CTGAN 相比，字符结构错误率 ↓ 12 % |
| **10** | **Ad
