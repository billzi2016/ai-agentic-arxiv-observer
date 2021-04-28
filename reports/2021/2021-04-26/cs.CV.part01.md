# 2021-04-26 · cs.CV · Part 1/1

> 论文数：45 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑04‑26 cs.CV 每日研究动态报告  

**摘要**  
本报告对 2021 年 4 月 26 日在 arXiv cs.CV 版块公开的 45 篇论文进行系统梳理。围绕 **网络结构改进、生成模型、跨模态与自监督学习、自动驾驶感知、异常与对抗安全、医学影像、天气/遥感预测、数据标注与硬件协同** 等八大热点方向展开，既概括了同一方向的共性研究思路，也逐篇阐释了各篇论文的核心贡献、技术细节、实验设置以及潜在应用价值。报告力求信息密度高、结构清晰，并在必要时加入简短科普解释，帮助非专业读者快速把握每项技术的意义。

---

## 一、热点方向概览  

| 序号 | 方向 | 主要技术关键词 | 涉及论文（序号） |
|------|------|----------------|-------------------|
| 1 | **网络结构与高效推理** | Wise‑SrNet、Visformer、CompOFA、SGNet、HAO、PatchVisionTransformer、Mutual Contrastive Learning | 1、22、29、44、41、38、25 |
| 2 | **生成模型与图像/视频恢复** | BAT‑Fill、VCGAN、CAGAN、EigenGAN、Generative Weather GAN、DDRF‑Net、Metal‑Artifact‑GAN | 3、6、30、19、17、5、21 |
| 3 | **跨模态/自监督学习** | MDETR、Multimodal Clustering, Joint Rep‑Learning, Multimodal Contrastive, GPT2MVS, MDETR | 40、33、34、43、15 |
| 4 | **自动驾驶感知与轨迹预测** | 交叉路口分类、视域运动分割、异构体轨迹预测、行人检测、拥挤计数 | 10、9、13、8、20 |
| 5 | **异常检测、对抗安全与隐私** | ODDObjects、PatchGuard++、Substitute Training、Explanation‑Based Model Inversion、Adversarial Replay | 2、27、7、32、16 |
| 6 | **医学影像与健康应用** | Metal‑Artifact‑Reduction、Retinal Captioning、Multi‑modal Medical Captioning、Lie‑Detector Dataset | 21、18、4 |
| 7 | **天气、遥感与 3D 场景** | ECLIPSE、天气‑GAN、3D 场景压缩、nDSM 辅助遥感分类、Green View Index 分析 | 11、17、13、45、28 |
| 8 | **数据标注与高效训练** | 大规模标注策略、少样本学习、富语义 Few‑shot、Gaze Estimation Review、Automated Parking Vision 综述 | 35、36、31、23、37 |

> **科普小贴士**：  
> - **GAP (Global Average Pooling)** 是在 CNN 最后把每个特征通道全部像素取平均，常用于压缩特征图。它计算快但会“抹平”空间信息。  
> - **Transformer** 最早用于自然语言，后来被迁移至视觉任务，能够捕捉远距离像素之间的相互依赖。  
> - **自监督 / 对比学习** 通过让模型辨别“同／异”样本对来学习特征，无需人工标签。  

---

## 二、代表性工作与核心贡献  

### 1. 网络结构改进与高效推理  

| 论文 | 关键创新 | 试验与效果 | 应用场景 |
|------|----------|------------|----------|
| **Wise‑SrNet** (1) | 用 **Depthwise‑Convolution‑Inspired** 模块替代 GAP，保留空间分辨率且不增算力。 | 在 Intel、MIT Indoors、ImageNet 子集上 Top‑1 提升 **2‑8%**（224×224）和 **3‑26%**（512×512）。 | 高分辨率图像分类、细粒度识别。 |
| **Visformer** (22) | 逐层从 **Transformer → Conv** 的消融实验，提出 **Vision‑friendly Transformer**，在相同 FLOPs 下超过纯 Transformer 与 ConvNet。 | ImageNet Top‑1 在低模型容量/小数据集时提升 **≈2‑4%**。 | 资源受限的移动端/嵌入式视觉。 |
| **CompOFA** (29) | 通过 **复合关系**（compound relationships）约束搜索空间，使子网络数目从指数降至数百。训练时间 **≈2×** 加速、搜索时间 **≈216×** 加速，且保持 Pareto‑optimal 性能。 | 在 ImageNet 上验证，可直接为多硬件平台导出子模型。 | 多平台部署（手机、边缘、服务器）。 |
| **SGNet** (44) | 引入 **Super‑class Branch (SCB)**，利用高层语义（超类）指导细类预测；提供 **两步推理** 与 **直接推理** 两种部署方式。 | CIFAR‑100、MS‑COCO 上分类/检测均优于基线 1‑3% 绝对提升。 | 大类‑小类层次分类、检测任务。 |
| **HAO** (41) | 将 **整数规划** 融入硬件感知 NAS，直接输出满足资源约束的最优加速器配置；结合 **精度‑延迟预测** 构建 Pareto 前沿。 | 在 Xilinx ZU3EG 上实现 72.5% Top‑1、帧率 50fps，比 MnasNet 快 60%，比 FBNet 快 135%。 | FPGA‑级别的实时视觉推理。 |
| **PatchVisionTransformer** (38) | 通过 **Patch Diversity Loss** 强制不同 patch 的特征向量保持差异，避免深层 self‑attention “同质化”。 | 在 Cityscapes、ADE20K 上提升语义分割 SOTA；训练更稳。 | 大规模视觉 Transformer 预训练。 |
| **Mutual Contrastive Learning (MCL)** (25) | **跨网络对比学习**（ICL），每个网络在学习对自身对比的同时，还获取其他网络的 embedding 信息，提升互信息下界。 | ImageNet、COCO 迁移到检测均提升 1‑2%；兼容监督/自监督。 | 多模型协同训练、知识蒸馏。 |

**共同趋势**：在 **保持或提升精度的同时降低算力/显存**，通过 **结构创新（深度可分离卷积、层次语义、搜索空间约束）** 与 **训练技巧（跨模型对比、特征多样化）** 实现。  

### 2. 生成模型、图像/视频恢复与增强  

| 论文 | 生成主体 | 特色机制 | 实验表现 |
|------|----------|----------|----------|
| **BAT‑Fill** (3) | 基于 **Bidirectional Autoregressive Transformer**（BAT） | 同时使用 **双向掩码语言模型**（类似 BERT）和 **自回归像素序列**，实现多样化填充。 | 在多数据集上实现更高 **多样性（LPIPS）** 与 **保真度（PSNR/SSIM）**。 |
| **VCGAN** (6) | **Video Colorization** 的 **Hybrid GAN** | 采用 **全局特征提取器** + **占位符特征提取器**，并加入 **Dense Long‑Term Loss** 保证远帧一致性。 | 与现有方法相比，颜色更鲜活、时序漂移降低 30% 以上。 |
| **CAGAN** (30) | 文本到图像的 **Combined Attention GAN** | 融合 **Word‑Attention** 与 **Squeeze‑Excitation (SE) Attention**，再加 **Spectral Normalization**。 | 在 CUB 上 IS/FID 提升，COCO 上 FID 进一步降低。 |
| **EigenGAN** (19) | **层级特征子空间** (每层线性正交基) 的 **GAN** | 自动发现 **“eigen‑dimensions”**，可在任意层对语义（姿态 / 颜色）进行线性控制。 | 人脸实验显示可 disentangle 高层姿态、低层颜色；理论上等价于 PCA。 |
| **天气‑GAN** (17) | 基于 **极端天气事件分割掩码** 的 **条件 GAN** | 将 **极端事件掩码** 作为条件注入生成器/判别器，实现对气象场景的时空一致生成。 | 在表面辐射、纬向风数据上表现优于普通时序 GAN。 |
| **DDRF‑Net** (5) | **动态卷积 + 动态退化核** 的 **图像恢复＋融合** 网络 | 动态卷积学习每张图像的恢复/融合权重；退化核模拟多种噪声/模糊。 | 在多种降解情况下对比 SOTA 方法提升 1‑3 dB PSNR。 |
| **Metal‑Artifact‑GAN** (21) | **3D GAN** 用于 **CT 金属伪影消除** | 通过 **物理模拟金属伪影** 生成合成训练对，随后训练 3D GAN 进行去伪。 | 在真实耳蜗植入 CT 上明显提升结构可视化（PSNR 提升 2‑4 dB）。 |

**共性**：**Transformer‑style 长程依赖** 与 **多模态条件**（文本、全局语义、事件掩码）相结合，实现 **更丰富的内容生成** 与 **时空一致性**，并在 **高分辨率或三维医学** 场景中展现出显著优势。

### 3. 跨模态/自监督学习与大规模预训练  

| 论文 | 任务 | 跨模态技巧 | 关键实验 |
|------|------|------------|----------|
| **MDETR** (40) | **Modulated Detection**（文本‑驱动目标检测） | Transformer 跨模态早期融合 + 1.3M 文本‑图像对预训练；支持 **few‑shot** 类别扩展。 | 在 RefCOCO、PhraseGrounding 取得 SOTA。 |
| **Multimodal Clustering Networks** (33) | **自监督跨模态嵌入**（视频‑文本） | 在实例对比学习基础上加入 **聚类步骤**，实现语义聚类；在 HowTo100M 上训练。 | 在 Text‑to‑Video 检索、动作定位上分别突破 2‑3% mAP。 |
| **Joint Rep‑Learning & Novel Category Discovery** (34) | **新类别发现**（单/多模态） | 结合 **标签对比** 与 **跨模态对比**，并用 **WTA 哈希** 产生伪标签。 | 在 Kinetics‑400、VGG‑Sound、ImageNet 上均刷新 SOTA。 |
| **Multimodal Contrastive Training** (43) | **视觉表示学习**（COCO‑预训练） | 同时优化 **模态内对比** 与 **模态间对比**，实现 55.3% ImageNet Top‑1。 | 在下游检测、分割任务均显著提升。 |
| **GPT2MVS** (15) | **多模态视频摘要**（文本‑视频） | 引入 **Contextualized Video Summary Controller** 与 **交互注意力网络**。 | 在 Multi‑modal Video Summarization 基准上 **+5.88% Acc**, **+4.06% F1**。 |
| **MDETR** (40) 之 **可扩展检测** | 同上 | 同上 | 同上 |

**共性趋势**：**早期跨模态融合 + 对比学习** 已成为提升视觉表征的主流手段；同时 **聚类 / 哈希** 等离线标签生成方式帮助模型在 **无标签或少标签** 场景下实现 **新类别发现** 与 **跨域适应**。

### 4. 自动驾驶感知与轨迹预测  

| 论文 | 目标 | 方法亮点 | 数据集 / 实验 |
|------|------|----------|----------------|
| **Model Guided Road Intersection Classification** (10) | 交叉路口场景分类 | **教师‑学生** 框架 + 多输入配置（RGB、光流等） | KITTI、KITTI‑360；帧级准确率领先 SOTA。 |
| **Spherical Motion Segmentation** (9) | 鱼眼摄像机运动分割 | 将 **正高、正深、极线** 约束映射至球面坐标，实现摄像机无关分割 | 自动驾驶实车鱼眼数据验证有效。 |
| **HAICU** (13) | 异构体（车辆、行人、骑行者）轨迹预测 | 显式使用 **类别概率分布**；引入 **PUP** 数据集（含长尾类概率） | 在 Cityscapes‑Lidar、nuScenes 上显著降低 ADE/FDE。 |
| **Variational Pedestrian Detection** (8) | 高密度行人检测 | 将 **Dense Proposals** 视为潜在变量，基于 **AEVB** 进行变分推断 | CrowdHuman、CityPersons 上提升 AP 2‑3%。 |
| **Dense Point Prediction (SCALNet)** (20) | 人群计数 + 关键点定位 | 将计数与定位统一为 **像素密集预测**；引入 **NSF** 与 **FP** 损失抑制误检 | NWPU‑Crowd 上计数误差下降 10%，定位提升 5%。 |

**共性**：在**复杂城市环境**中，**几何约束（球面化、变分推断）** 与 **概率信息（类别不确定性）** 的显式建模显著提升鲁棒性；同时 **教师‑学生** 与 **多模态融合** 为稀缺数据提升了学习效率。

### 5. 异常检测、对抗安全与隐私  

| 论文 | 方向 | 创新点 | 结果 |
|------|------|--------|------|
| **ODDObjects** (2) | **无监督异常检测（Mask‑Object）** | 在 COCO‑style 数据上训练 **记忆增强卷积自编码器**，利用重建误差进行 OOD 判别。 | 与其它 Autoencoder 比，记忆增强版检出率提升约 5‑7%。 |
| **PatchGuard++** (27) | **可证明的对抗 Patch 检测** | 在特征层使用 **小感受野 CNN** + **全掩码评估**，形成模式集合检测攻击。 | 在 ImageNette/ ImageNet / CIFAR‑10 上 provable robustness 提升 10‑15%。 |
| **Delving
