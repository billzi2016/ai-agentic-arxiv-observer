# 2023-01-12 · cs.CV · Part 1/1

> 论文数：35 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑01‑12 cs.CV 每日研究动态报告  

**摘要**：本日共收录 35 篇计算机视觉（Computer Vision）论文，涵盖 **世界模型、分布外（OOD）鲁棒性、医学与生物图像分割、3D 重建与点云、跨模态大模型、效率硬件实现、可解释性与公平性、生成模型扩展、以及交互式推理** 等多个前沿方向。下面按主题层次展开，先概述整体热点，再逐篇梳理核心贡献，并在每个子方向中指出共性、差异与创新点，最后给出值得关注的趋势与未来展望。  

---

## 1. 热点方向概览  

| 主题 | 代表性论文数 | 关键技术关键词 |
|------|-------------|----------------|
| **世界模型 / 移动机器人** | 1 | Hierarchical VAE、概率预测、部分观测学习 |
| **分布外（OOD）泛化 & 域适应** | 2（第 2、3 篇） | Noisy‑Label Learning、Mask‑Level Copy‑Paste、Source‑Free Domain Adaptation |
| **医学图像分割（弱监督 / 半监督）** | 5（4、10、12、13、24?  actually 4,10,12,13 is 3D, also 24 is motion; also 14 crowd flow, 15 ViT SITS, etc）| Adaptive Context Selection、Self‑Supervised Correction、Scribble Supervision、CLIP2Scene、Semantic‑driven Contrastive |
| **图像去雾、视觉增强** | 1（5） | Detail‑Enhanced Convolution、Content‑Guided Attention |
| **3D 重建、隐式表面、点云** | 4（9、13、19、35）| Edge‑Preserving Implicit Surface、CLIP‑guided 3D pre‑training、Sim2Real Point‑Cloud Seg、Image‑to‑Point Contrastive |
| **人体姿态估计 & 多人 3D 捕捉** | 2（7、24）| Mask‑RCNN 改进、Global Context Module、Scene‑aware 多人 3D Motion Capture |
| **高效硬件实现** | 2（8、15? actually 8 FPGA SGM, 15 ViT for SITS）| FPGA 实时 SGM、Vision‑Transformer for Satellite‑Image‑Time‑Series |
| **可解释性 / 公平性** | 3（17、18、28）| Hierarchical Dynamic Masks、Fairness of Visual Privacy、网络剪枝公平性 |
| **生成模型扩展 & 大模型** | 4（20、30、31、33）| X‑Foundation Model、Domain Expansion of Generators、Interactive Prompting (Vision‑Language)、GH‑Feat from StyleGAN |
| **其他应用（森林烟雾、艺术姿态、显著目标检测等）** | 6（21、22、25、26、34、29）| YOLOv7 烟雾检测、艺术姿态数据集、事件驱动帧插值、Accidental Light Probes、视觉障碍显著目标、Diffusion‑based Open‑Vocabulary Segmentation |

从整体来看，**“从大模型到小模型、从模拟到真实、从单一任务到多模态跨域”**是年度主线；同时 **半监督、弱监督、无标注学习** 继续在医学影像和 3D 场景中发挥关键作用；**可解释性与公平性** 正在从理论走向实际应用。

---

## 2. 代表性工作细分

### 2.1 世界模型与移动机器人  
**[1] Predictive World Models from Real-World Partial Observations**  
- **核心贡献**：提出 **Hierarchical VAE (HVAE)** 用于在真实道路环境中预测完整的空间结构，即使仅有部分传感器观测。  
- **创新点**：首次引入 **序列化训练** 使 HVAE 能在没有完整状态 ground‑truth 的情况下学习，从而支持 **continual learning**。  
- **实验**：在确定性区域达到 **96.21 % IoU**，在 stochastic 区域通过最佳预测缩小误差 **62 %**。  
- **意义**：为移动机器人提供可解释且可持续更新的“因果模拟”，是从游戏‑World‑Model 向真实场景迁移的关键一步。

### 2.2 OOD 泛化与域适应（图像分类 & 检测）  
**[2] 1st Place Solution for ECCV 2022 OOD‑CV Challenge Image Classification Track**  
- **路线**：**两阶段**——预训练只用标注的 source 数据；测试时用 **Noisy‑Label Learning** 进行 **Test‑Time Training**。  
- **关键技巧**：  
  - **Mask‑Level Copy‑Paste** 数据增强，提高对形状、姿态、天气等多种分布变化的鲁棒性。  
  - **Label‑Periodically‑Updated DivideMix** 用噪声标签进行自训练，并结合 **Test‑Time Augmentation** 与 **Model Ensemble**。  
- **结果**：在 OOD‑CV **Image Classification** 排行榜夺冠。

**[3] 1st Place Solution for ECCV 2022 OOD‑CV Challenge Object Detection Track**  
- **框架**：**Generalize‑then‑Adapt (G&A)**  
  - **Domain Generalization**：先用 **Supervised Pretraining**（源数据）暖启动，再用 **Weakly Semi‑Supervised Pretraining** 融合 **ImageNet‑1K** 图像级标签提升特征通用性。  
  - **Domain Adaptation**：采用 **Source‑Free** 自监督微调，仅依赖 **未标记目标数据**。  
- **成效**：在 OOD‑CV **Object Detection** 排行榜夺冠。  
- **共同点**：两篇均强调 **仅使用源标注、目标无标注** 的 **test‑time adaptation**，对 OOD 场景的实用性极强。

### 2.3 医学图像分割（弱/半监督）  

| 论文 | 任务 | 关键技术 | 实验亮点 |
|------|------|----------|----------|
| **[4] Adaptive Context Selection for Polyp Segmentation** | 大肠息肉分割 | **Local Context Attention (LCA)**、**Global Context Module (GCM)**、**Adaptive Selection Module (ASM)**（通道注意力） | 在 **EndoScene / Kvasir‑SEG** 两大数据集上取得显著领先 |
| **[10] Self‑Supervised Correction Learning for Semi‑Supervised Biomedical Image Segmentation** | 多任务（息肉、皮肤病灶、视盘） | **双解码器**（分割 + 病灶修补），**Gated Feature Fusion (GFF)**；利用 **inpainting loss** 为未标记样本提供自监督信号 | 在三类医学数据集上均超越已有半监督基线 |
| **[12] ZScribbleSeg** | 弱标注（scribble） | ① **“好 scribble” 设计**（最大化监督、随机模拟）② **空间关系 + 形状先验** 正则化③ **混合比例估计** 用于未标记像素分类 | 在 **ACDC、MSCMRseg、MyoPS、PPSS** 四大任务上刷新 SOTA，证明 **仅 scribble** 也能达到全标注水平 |
| **[13] CLIP2Scene** | 3D 场景语义分割（点云） | **Semantic‑driven Cross‑modal Contrastive Learning**：利用 CLIP 文本语义挑选正负点；**时空一致性正则** 使点云特征与对应图像保持同步 | **annotation‑free** 在 **nuScenes (20.8 % mIoU)**、**ScanNet (25.08 % mIoU)** 达到前所未有；微调 1 % 标注仍领先同类自监督方法 |
| **[14] Density‑based clustering with fully‑convolutional networks for crowd flow detection from drones** | 无人机人群流检测 | **FCN‑based clustering** 自动寻找人群密集中心、跨帧追踪 | 在 **VisDrone** 比赛视频序列上表现出 **实时、端到端** 的检测能力，打开高层次行为分析新思路 |

**共性**：  
- **利用未标记信息进行自监督**（inpainting、contrastive、伪标签）是提升分割性能的核心。  
- **跨模态信息融合**（图像+文本、图像+深度、全局+局部上下文）显著提升对 **形状多样性** 与 **稀疏标注** 的鲁棒性。

### 2.4 图像去雾与视觉增强  

**[5] DEA‑Net: Single image dehazing based on detail‑enhanced convolution and content‑guided attention**  
- **Detail‑Enhanced Convolution (DEConv)**：把先验信息嵌入普通卷积，随后通过 **re‑parameterization** 转化为等价的 vanilla 卷积，保持 **无额外参数/计算**。  
- **Content‑Guided Attention (CGA)**：为每个通道分配 **空间重要性图 (SIM)**，并通过 **CGA‑based mixup fusion** 改进梯度传递。  
- **性能**：在常用去雾 benchmark 上 **PSNR > 41 dB**，模型仅 **3.653 M 参数**，实现 **轻量高效**。

### 2.5 3D 重建与点云学习  

| 论文 | 任务 | 创新点 |
|------|------|--------|
| **[9] Edge Preserving Implicit Surface Representation of Point Clouds** | 隐式表面重建 | **可微分 Laplacian 正则** + **动态边缘采样**，在保边缘细节的同时抑制噪声导致的平滑 |
| **[13] CLIP2Scene**（同上） | 点云语义分割 | 利用 **CLIP 文本语义** 进行跨模态对比学习 |
| **[19] Sim2real Transfer Learning for Point Cloud Segmentation** | 真实工业拆解点云分割 | **合成点云生成 + 不平衡学习策略**；额外提出 **Patch‑based Attention Network** 对抗类别不平衡 |
| **[35] Self‑Supervised Image‑to‑Point Distillation via Semantically Tolerant Contrastive Loss** | 2D→3D 表征蒸馏 | **语义容忍对比损失** 避免将语义相近的区域误判为负样本 + **类‑无关平衡损失** 处理类别偏斜；在 **3D 语义分割** 上全方位提升 |

**趋势**：  
- **跨模态对齐**（图像↔点云、文本↔点云）已成为提升稀疏点云质量的主流手段。  
- **边缘保留** 与 **自监督蒸馏** 被证明能在缺乏高质量 GT 的情况下仍实现高保真重建。

### 2.6 人体姿态估计 & 多人 3D 动作捕捉  

**[7] Towards High Performance One‑Stage Human Pose Estimation**  
- 在 **Mask‑RCNN** 基础上加入 **Global Context Module** 扩大感受野，提升关键点检测。  
- 在 **COCO val2017** 上 **AP 68.1**（ResNet‑50），仅 **77 ms** 推理，接近两阶段 **SimpleBaseline (68.9 AP)**。  

**[24] Scene‑Aware 3D Multi‑Human Motion Capture from a Single Camera**  
- 结合 **2D 关键点、关节角、归一化视差图、分割掩码**；通过 **非线性优化** 同时求解 **全局场景深度、人物尺度、姿态**。  
- 在公开多人人 3D 姿态基准上 **持续领先**，且在野外复杂场景中表现稳健。  

**共性**：**利用多模态预训练特征**（2D joint、深度、语义）并通过 **全局优化** 将单摄像头的限制转化为可行的 3D 捕捉方案。

### 2.7 高效硬件实现  

**[8] Real‑time FPGA implementation of the Semi‑Global Matching stereo vision algorithm for a 4K/UHD video stream**  
- 将 **SGM** 改造为 **4‑pixel‑per‑clock (4ppc)** 接口，支持 **3840×2160@30 fps**，并保持原始精度。  
- 在 **Xilinx VC707** 上验证，展示了 **FPGA** 在超高清视频深度估计中的可行性。  

**[15] ViTs for SITS: Vision Transformers for Satellite Image Time Series**  
- 设计 **TSViT**：空间‑时间分块 tokenization + **时‑空分离 encoder**（先时间后空间），并加入 **Acquisition‑time‑specific temporal positional encoding** 与 **多类可学习 class token**。  
- 在三大 **SITS** 语义分割/分类数据集上显著超越已有方法，奠定 **Transformer** 在遥感时序数据的基准。  

### 2.8 可解释性、隐私公平性与网络剪枝  

| 论文 | 关注点 | 关键方法 |
|------|--------|-----------|
| **[17] Hierarchical Dynamic Masks for Visual Explanation** | 细粒度显著图 | **Dynamic Masks (DM)** + **Auxiliary large masks** 的层级组合，提升对抗扰动鲁棒性 |
| **[18] Fairly Private** | 隐私保护算法公平性 | 在 **PubFig** 上对不同族群的 **面部识别** 性能进行评估，发现遮挡隐私算法在种族间存在显著差异 |
| **[28] Why is the State of Neural Network Pruning so Confusing?** | 剪枝基准公平性 | 解析 **大学习率微调** 与 **保留预训练权重** 两大谜团，指出 **网络可训练性** 是核心因素，提出标准化比较框架 |  

### 2.9 大模型、生成模型与跨模态学习  

**[20] Toward Building General Foundation Models for Language, Vision, and Vision‑Language Understanding Tasks**  
- 提出 **X‑FM**：语言、视觉、融合三路 Encoder + **两大训练技巧**（视觉‑语言训练时阻断语言 Encoder 梯度、视觉 Encoder 受语言‑视觉任务引导）。  
- 在 **语言、视觉、跨模态** 三大任务上均超过专用大模型，展示 **通用基础模型** 的可行性。  

**[30] Domain Expansion of Image Generators**  
- 通过寻找 **“Dormant Directions”**（在潜空间中不影响已有输出的方向），在不改变模型大小的前提下 **一次性加入数百新域**。  
- 生成器可在 **旧域 ↔ 新域** 之间平滑切换，实现 **多域混合** 与 **连续迁移**。  

**[31] See, Think, Confirm: Interactive Prompting Between Vision and Language Models for Knowledge‑based Visual Reasoning**  
- **三阶段**：**See**（视觉概念检测）→**Think**（大语言模型 LLM 组织文本提示）→**Confirm**（LLM 生成推理解释，交叉检验）。  
- 在多项 **知识推理** 数据集上实现 **few
