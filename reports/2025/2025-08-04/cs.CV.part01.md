# 2025-08-04 · cs.CV · Part 1/1

> 论文数：102 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑08‑04 cs.CV 研究动态报告  

**本文基于当日公开的 102 篇计算机视觉（cs.CV）预印本的标题与摘要，严格提炼每篇论文的核心贡献、技术要点、实验对象与应用场景，并在此基础上归纳热点方向、代表性工作、创新方法以及值得关注的趋势。所有专有名词、模型、数据集和方法均保留原始英文形式，避免任何杜撰或推断，力求信息密度高、可读性强，兼具科研与科普价值。**

---

## Ⅰ. 当日热点方向概览

| 序号 | 方向 | 代表性论文（编号） | 研究动机 |
|------|------|-------------------|----------|
| 1 | **对比自监督 / 少标签学习在检测与 3D 感知中的应用** | 1、2、27、32、35、36 | 传统的监督检测需要海量标注；对比学习、密度峰、稀疏表示等技术正被系统化用于提升低标注或无标注条件下的检测、点云下采样和稀疏编码效率。 |
| 2 | **生成式扩散模型的细粒度控制与高效推理** | 6、17、18、26、30、40、54、55、60、71、93、101 | 扩散模型已经在文本到图像、图像编辑、医学剂量规划等任务取得突破；但 **细节保留、LoRA 融合、推理加速、跨模态一致性** 成为新焦点。 |
| 3 | **视觉‑语言模型（VLM）在特定垂直领域的评估与提升** | 7、10、15、41、55、67、81、95、96 | VLM 已在通用图像分类、检索取得进展；但 **时空推理、细粒度交通标志、行业置信度、hallucination 抑制** 等仍显不足。 |
| 4 | **医学影像智能化：从诊断、报告到放疗计划全链路** | 4、9、14、33、47、48、51、68、70、83、89、93 | 受限于标注成本、跨模态噪声，**自监督、结构化报告、剂量预测、异常检测、全身表征** 等方法不断涌现。 |
| 5 | **非视线 (NLOS) 与事件相机在高动态感知中的突破** | 5、19、39、48、58、71、82、84 | 传统视线摄像受光照、帧率限制；**Quasi‑Fresnel 变换、表面法线引导、单帧事件重建、三维高斯 Splatting** 等方案显著降低计算/存储开销。 |
| 6 | **高效多阶段/分布式压缩与传输** | 11、37、43、56、71、78、90、97 | 对 **图像/视频/点云压缩** 的功耗、延迟、带宽需求提出 **latent‑space级联、内容感知、无参数化、边缘‑量化** 等新思路。 |
| 7 | **跨模态身份安全与隐私保护** | 8、22、23、57、61、67、77、98 | 隐私泄露、身份追踪、模型幻觉等安全隐患日益突出，**姿态‑不变 3D 掩码、长序列多参考、空中影像对齐、视觉‑语言模态偏差** 成为研究热点。 |
| 8 | **新型感知任务与基准** | 12、16、24、29、44、45、52、57、63、66、69、73、80、86、94、99、102 | 包括 **3D 姿态估计、人体‑交互、步态识别、统一检测‑姿态、深度学习语义完成、超声‑对比、逻辑约束动作识别、视频搜索、遥感、时间序列、语音‑视觉同步、运动生成、视频虚拟试穿、室内声学、农业图像质量、天文目标检测** 等。 |

---

## Ⅱ. 细分方向深度分析 & 代表性工作

### 1. 对比自监督 & 稀疏表示（少标签/无标签感知）

| 编号 | 题目 | 方法核心 | 关键创新 | 实验对象 & 结果 |
|------|------|----------|----------|-------------------|
| **1** | *Self‑Supervised YOLO: Leveraging Contrastive Learning for Label‑Efficient Object Detection* | 将 **SimCLR** 迁移至 YOLOv5 / YOLOv8 主干进行对比预训练 | ① 将检测 backbone 视作 encoder + 全局池化 + 投影头 ② 在 **COCO‑unlabeled** 120k 张图上做对比学习 ③ 低标注自行车检测微调 | 在 1% / 5% 标注数据上 mAP@50:95 提升至 **0.7663**（YOLOv8），收敛更快，适用于实时检测。 |
| **2** | *On‑the‑Fly Object‑aware Representative Point Selection in Point Cloud* | 两阶段：**Object Presence Detection**（密度峰无监督 + Naïve Bayes 监督）+ **Sampling Budget Allocation** | 动态分配下采样预算，以 **对象相关点保留率** 为目标，兼容多种下游模型 | 在 KITTI / nuScenes 上不同采样率（1%‑10%）均优于 SOTA 基线，显著提升存储/带宽效率。 |
| **27** | *Efficient Chambolle‑Pock based algorithms for Convolutional sparse representation* | 用 **Chambolle‑Pock (CP)** 替代 ADMM 解决 **Convolutional Sparse Coding (CSC)** 与 **Convolutional Dictionary Learning (CDL)** | 无需手调惩罚参数，加入 **各向异性 TV 正则**，加速收敛并提升噪声抑制 | 在噪声‑free 与高斯噪声图像上相比 ADMM，保持相当重建质量，去噪效果更佳。 |
| **32** | *GaussianCross: Cross‑modal Self‑supervised 3D Representation Learning via Gaussian Splatting* | 将 **3D Gaussian Splatting (3DGS)** 作为统一的点云/体素表征，将 **外观‑几何‑语义** 三属性蒸馏到特征场 | **Cuboid‑Normalization** + **Tri‑attribute Adaptive Distillation**，对点云的尺度不敏感 | 在 ScanNet、ScanNet200、S3DIS 上 0.1% 参数、1% 数据即超越 SOTA，细粒度语义/实例分割 mIoU↑9.3%，AP50↑6.1%。 |
| **35** | *Test‑Time Model Adaptation for Quantized Neural Networks* | **Zero‑order Adaptation (ZOA)**：仅两次前向传递即可在量化模型上完成 TTA | ① **Domain Knowledge Management** 存储不同域的适配参数，防止冲突 ② 适配过程计算轻量 | 在 ViT‑B W6A6、CNN‑B 等模型上 ImageNet‑C 上提升 **5.0%**，实现量化模型的鲁棒在线适应。 |
| **36** | *Failure Cases Are Better Learned But Boundary Says Sorry* | 重新审视 **Adversarial Training** 中 hard 样本的学习方式，提出 **Robust Perception (RP)** 目标 | 通过 **感知平滑**（perception‑smoothness）约束，使模型在扰动空间中保持渐变感知，避免过度“噪声‑化”。 | 在 CIFAR‑10/100、Tiny‑ImageNet 上，RPAT 在保持对抗鲁棒性的同时提升干净精度 2‑3%（超过 12 项 SOTA）。 |

**趋势解
