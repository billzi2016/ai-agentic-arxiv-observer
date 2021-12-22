# 2021-12-20 · cs.CV · Part 1/1

> 论文数：43 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑12‑20 cs.CV 每日研究动态报告**  
（共 43 篇论文，全文基于摘要撰写，未添加任何未出现的信息）

---

## 一、热点方向概览

| 热点方向 | 涉及篇目（≈） | 主要技术趋势 |
|---|---|---|
| **安全与监控（驾驶、行人、交通）** | 1、6、7、18、20、21、41、43 | ① 多模态融合（视觉+雷达、事件相机） ② 轻量化/实时检测（UFPMP‑Det、Vearch、HD Radar） ③ 数据稀缺下的增强（小样本 re‑ID、事件相机光流） |
| **姿态/动作建模** | 2、5、16、24 | ① 图网络（ST‑GCB、DHGCN） ② 多尺度/动态拓扑 ③ 底层‑自上而下（BAPose） |
| **生成与修复（图像完成、超分、Inpainting、NeRF）** | 3、9、19、22、23、28、29、30 | ① 自监督 Siamese、密集对应场 ② 关键点‑Mask、结构‑纹理分离 ③ 大规模 NeRF 并行训练 ④ 扩散模型在潜空间/高分辨率 |
| **跨域/噪声/自监督学习** | 8、10、26、34、35 | ① 教师‑筛选交互、 Reciprocal Normalization、层次标签 ② 仅用目标任务数据的自监督预训练 ③ 结构化层次学习抵抗子群偏移 |
| **专用感知（多光谱、全光谱、显微、嵌入）** | 38、39、42、41 | ① 多光谱自监督聚类/异常检测 ② 投影切片 Wasserstein AE ③ 深度网络提升全息嵌入质量 |
| **多模态关联（人脸‑语音、3D‑问答、文本‑图像）** | 13、12、27、40 | ① 融合+正交投影的跨模态嵌入 ② 3D‑QA ③ 文本驱动扩散模型、 Meme 检测 |
| **轻量/移动端网络** | 11、32、31、33、37、43 | ① 通道注意、递归空洞注意 ② Transformer‑轻量化 ③ 多传感器 IMU 注意力融合 ④ 自适应噪声协方差估计提升卡尔曼滤波 |
| **工业/应用场景（缺陷检测、道路网络、雪板训练等）** | 4、14、15、36、45（未列出）| ① 视觉‑道路图神经网络嵌入 ② 大尺度尺度差估计（Scale‑Net） ③ 基于传统图像处理的雪板动作同步 |

> **整体趋势**：2021‑12‑20 的 CV 研究呈现“**跨模态、跨尺度、跨域**”三大融合趋势；在**高效实时**与**大模型可扩展**之间寻找平衡；与此同时 **自监督** 与 **少样本** 方法在多种实际任务（从交通安全到医学植入）中获得显著进展。

---

## 二、代表性工作与核心贡献

### 1. 安全监控与交通感知  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 数据/实验 |
|---|---|---|---|---|
| 1 | **Driver Drowsiness Detection Using Ensemble Convolutional Neural Networks on YawDD** | 提出 **Ensemble CNN（ECNN）** 融合四种独立 CNN，对打哈欠等疲劳表现进行检测 | 四个专门训练的 CNN（CNN1/2/3/ECNN）在 **YawDD** 上 F1=0.935，显著优于单模型 | YawDD 数据集，评估 F1 分数 |
| 4 | **Product Re-identification System in Fully Automated Defect Detection** | 通过 **AlphaAlexNet**（改进的 AlexNet）+ **Vearch** 检索引擎，实现对几乎相同的水瓶产品进行再识别，提升 4% 准确率 | 小样本（400 张）情形下，展示特征提取+检索的协同作用 | 18 类水瓶，400 张图像 |
| 7 | **UFPMP‑Det: Toward Accurate and Efficient Object Detection on Drone Imagery** | **Unified Foreground Packing (UFP)** 将稀疏前景区域打包为单张马赛克，提高检测速度； **Multi‑Proxy Detection (MP‑Det)** 用多代理学习细粒度类别分布并通过 **Bag‑of‑Instance‑Words 引导的最优传输 loss** 强化多样性 | 在 **VisDrone**、**UAVDT** 上取得新 SOTA，且推理速度显著提升 | 大规模无人机图像，检测小目标 |
| 18 | **Real‑Time Optical Flow for Vehicular Perception with Low‑ and High‑Resolution Event Cameras** | 设计 **inverse exponential distance surface** 将稀疏事件映射为稠密帧，随后使用传统光流算法，实现 **250 Hz（346×260）** 与 **77 Hz（1280×720）** 的实时性能 | 兼容低/高分辨率事件相机，显著超越现有方法 | 驾驶序列，定量误差分析 |
| 20 | **Learning to integrate vision data into road network data** | 将 **遥感影像 + 数字表面模型** 的视觉特征注入道路网络的 **图神经网络（GNN）**，提升道路类型分类 | 提出道路边缘时空分割，丰富路网属性 | OSM+DiDi 数据集（成都），实现 SOTA |
| 21 | **Raw High‑Definition Radar for Multi‑Task Learning** | **FFT‑RadNet** 直接从 **Range‑Doppler** 谱恢复角度信息，省去 3D 张量构建；同时完成 **车辆检测** 与 **可行驶空间分割** | 数据集 **RADIal**（2h 同步摄像头、激光、HD Radar）公开 | 与最新雷达模型对比，计算/内存更省 |

### 2. 姿态与动作建模  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 数据/实验 |
|---|---|---|---|---|
| 2 | **Model‑based gait recognition using graph network on very large population database** | 首次在 **OUMVLP‑Pose**（超大规模）上使用 **Spatial‑Temporal Graph Convolution Blocks (STGCB)** 进行模型型步态识别；引入 siamese 网络最大化同人距离 | 通过姿态序列嵌入实现 SOTA；代码已开源 | OUMVLP‑Pose、CASIA‑B |
| 5 | **DMS‑GCN: Dynamic Multiscale Spatiotemporal Graph Convolutional Networks for Human Motion Prediction** | **多尺度 GCN** 动态融合，不依赖 RNN；采用 **Encoder‑Decoder**，编码器使用 **Temporal GCN + 半自学习 Spatial GCN**，解码器用 **Temporal Conv Nets (TCNs)** | 在 **Human3.6M**、**CMU Mocap** 上参数更少且精度领先 | 参数量显著下降 |
| 16 | **Dynamic Hypergraph Convolutional Networks for Skeleton‑Based Action Recognition** | 使用 **动态超图** 替代固定骨骼图，依据关节运动自适应权重并动态调整拓扑 | 在 **Kinetics‑Skeleton‑400**、**NTU‑RGB+D 60/120** 上取得竞争性能 | 超图能够捕获更丰富的运动关联 |
| 24 | **BAPose: Bottom‑Up Pose Estimation with Disentangled Waterfall Representations** | **Disentangled waterfall** 多尺度模块与 **自适应卷积**，提升拥挤场景下关键点定位 | 在 **COCO**、**CrowdPose** 上刷新 SOTA | 端到端、轻量化 |

### 3. 图像生成、修复与超分  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 数据/实验 |
|---|---|---|---|---|
| 3 | **Contrastive Attention Network with Dense Field Estimation for Face Completion** | 引入 **自监督 Siamese 推理网络** + **密集对应场**，并通过 **双注意力融合模块 (DAF)** 实现多尺度解码 | 对遮挡、口罩等复杂遮罩下的修复效果显著，且提升 **masked face recognition** 性能 | 多种遮罩实验，定量对比 SOTA |
| 9 | **Image Animation with Keypoint Mask** | 直接从 **关键点热图** 生成结构，无需显式运动表示；两种关键点结构方案 → 更好姿态与定量分数 | 纯粹关键点驱动的 **unsupervised** 动画，适用于任意物体 | 定性姿态对齐、定量指标 |
| 19 | **DeePaste – Inpainting for Pasting** | 通过 **inpainting** 处理粘贴边缘，使合成数据的真实感提升，从而在 **实例检测** 与 **前景分割** 上取得 SOTA | 强调边缘修复的生成式细节 | 合成‑实景对比实验 |
| 22 | **SelFSR: Self‑Conditioned Face Super‑Resolution in the Wild via Flow Field Degradation Network** | **Flow‑field 退化网络** 生成更贴合真实模糊的低分辨率图；**自条件块** 在 SR 网络中直接利用输入图像结构，无需外部先验 | 在 **CelebA** 与真实场景数据上均获 SOTA，保持身份一致性 | 质感与感知指标 |
| 23 | **Mega‑NeRF: Scalable Construction of Large‑Scale NeRFs for Virtual Fly‑Throughs** | 通过 **稀疏子网络** 与 **几何聚类** 并行训练，解决数千张图像、大尺度场景的显存/时间瓶颈；再加 **时间一致性** 加速渲染 40× | 在 **Quad 6k**、**UrbanScene3D** 上提升 3×训练速度、12% PSNR | 大规模城市/建筑航拍 |
| 28 | **High‑Resolution Image Synthesis with Latent Diffusion Models** | 将 **Diffusion** 迁移到 **强预训练 Autoencoder 的潜空间**，引入 **Cross‑Attention** 进行条件生成（文本、框），显著降低计算成本并保留细节 | 在 **inpainting、SR、conditional generation** 上均达到或接近像素级 DMs 的表现 | 多任务定量评估 |
| 29 | **3D‑aware Image Synthesis via Learning Structural and Textural Representations** | **VolumeGAN** 将结构体积 → 特征场 → 2D 纹理图 → **Neural Renderer**，实现结构‑纹理解耦，支持独立形状/外观控制 | 在多数据集上比传统 NeRF‑GAN 收敛更快、图像质量更高 | 3D‑aware 合成对比实验 |
| 30 | **StyleSwin: Transformer‑based GAN for High‑resolution Image Generation** | 使用 **Swin‑Transformer** 作为生成器的 **style‑based** 结构；提出 **双重注意力** 与 **位置嵌入强化**；采用 **wavelet 判别器** 消除块状伪影 | 在 **CelebA‑HQ 1024** 超越 StyleGAN，在 **FFHQ‑1024** 与 SOTA 持平 | 大分辨率（1024）生成实验 |

### 4. 跨域、噪声与自监督  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 数据/实验 |
|---|---|---|---|---|
| 8 | **Learning with Label Noise for Image Retrieval by Selecting Interactions** | **Teacher‑based Selection of Interactions (T‑SINT)** 自动发现距离矩阵中的噪声交互，筛选可靠的正负样本用于检索损失 | 在高噪声率下对 **synthetic** 与 **真实** 噪声基准均超越 SOTA | 多数据集、不同噪声比实验 |
| 10 | **Reciprocal Normalization for Domain Adaptation** | **Reciprocal Compensation (RC)** 与 **Reciprocal Aggregation (RA)** 两步基于跨域通道相关性校正与聚合，替代 BN 在 UDA 中的域混合 | 在多种 UDA 框架中集成即提升性能 | 多数据集（Office‑31、VisDA‑2017 等） |
| 26 | **Are Large‑scale Datasets Necessary for Self‑Supervised Pre‑training?** | 只用目标任务数据（如 **Stanford Cars、Sketch、COCO**）进行 **自监督** 预训练；提出 **BEiT‑variant** 对噪声更鲁棒 | 在 **COCO** 检测/分割上超过 ImageNet‑pre‑trained 基准 | 各种下游任务对比 |
| 34 | **Encoding Hierarchical Information in Neural Networks helps in Subpopulation Shift** | 条件监督框架引入 **层次标签** 与 **图距离** 损失，使网络在子群偏移情形下保持结构化预测 | 在子群偏移基准上提升 **3%** 准确率、 **11%** 图距离 | 实验多数据集 |
| 35 | **Translational Concept Embedding for Generalized Compositional Zero‑shot Learning** | 将属性‑对象组合视为 **向量平移**：属性特征在对象原型上平移产生组合概念；采用 **比例方差约束** 与 **预训练词向量** 正则化 | 在 **unbiased / biased** 零样本概念分类任务上实现平衡表现 | 多属性‑对象数据集 |

### 5. 多模态关联  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 数据/实验 |
|---|---|---|---|---|
| 12 | **ScanQA: 3D Question Answering for Spatial Scene Understanding** | 首个 **大规模 3D‑QA** 数据集（40K+ QA 对），提出 **ScanQA** 基线：3D 对象提议 + 句子嵌入融合，实现 3D 包围盒回归以定位回答对象 | 开创 2D‑VQA 无法解决的空间理解任务 | ScanNet 场景 800 幅 3D 扫描 |
| 13 | **Fusion and Orthogonal Projection for Improved Face‑Voice Association** | **FOP** 将人脸与语音特征 **融合 + 正交投影** 形成共同嵌入；利用 **身份标签的正交约束** 替代传统三元组/对比损失 | 在 **VoxCeleb** 多任务（验证、匹配）上优于 SOTA，训练更高效 | 大规模语音‑人脸数据 |
| 27 | **GLIDE: Towards Photorealistic Image Generation and Editing with Text‑Guided Diffusion Models** | 3.5B 参数 **文本‑条件 Diffusion**；对比 **CLIP guidance** 与 **classifier‑free guidance**，后者更受人类评审喜爱，且能直接用于 **inpainting** | 与 **DALL‑E** 在人类感知上竞争甚至超越 | 大规模文本‑图像对数据 |
| 40 | **Hateful Memes Challenge: An Enhanced Multimodal Framework** | 集成 **Detectron** 特征、不同 **VisualBERT / UNITER** 配置与损失，最终 **ensemble** 达到 **AUROC 0.803** | 强化视觉‑文本跨模态融合；代码开源 | Facebook Hateful Memes 竞赛 |

### 6. 轻量
