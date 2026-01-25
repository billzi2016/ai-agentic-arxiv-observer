# 2026-01-23 · cs.CV · Part 1/1

> 论文数：61 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑01‑23 计算机视觉（cs.CV）研究动态报告**  

**一、整体概览**  
本日检索到的 61 篇 cs.CV 论文覆盖了 *多模态大语言模型（MLLM）与空间/情感推理*、*专用视觉任务的结构化创新*、*生成模型的效率与质量提升*、*大规模数据集与标准基准的构建*、以及*跨学科应用（医学、建筑、交通、教育等）*等多个热点方向。下面按照主题归类，先概括共性，再逐篇阐述核心贡献、技术要点和实验验证。

---

## 二、热点方向与代表性工作  

### 1. 多模态大语言模型（MLLM）在空间、情感与交互推理中的突破  

| 方向 | 代表论文 | 关键贡献 | 实验亮点 |
|------|----------|----------|----------|
| **视角感知与空间分配** | **[1] Cognitively‑Inspired Tokens Overcome Egocentric Bias in Multimodal Models** | 提出 *Perspective Tokens*（基于人体关键点或抽象旋转的两类嵌入），在 LLaVA‑1.5‑13B 中实现 allocentric（客体中心）空间推理；证明基础 MLM 已具备潜在方位敏感性，只是缺少显式结构。 | 在 *Isle Bricks V2、COCO、3DSRBench* 上提升视觉视角任务的准确率；通过表征分析显示 fine‑tuning 激活了潜在的方向感受野。 |
| **情感理解** | **[9] Emotion‑LLaMAv2 and MMEVerse** | 构建 *Emotion‑LLaMA v2*：① 去除外部人脸检测的多视角编码器；② Conv‑Attention 前融合模块；③ “perception‑to‑cognition” curriculum 在 LLaMA2 上统一情感识别与推理。<br>配套 *MMEVerse* 统一 12 公开情感数据，重新标注至 130k 训练、36k 测试 clip。 | 在 18 项情感基准上均显著领先；展示了大规模、跨模态情感指令调优的可行性。 |
| **组合空间几何推理** | **[15] TangramPuzzle** | 设计 *Tangram Construction Expression (TCE)*——符号化坐标约束的几何表达，消除视觉近似歧义。两任务：Outline Prediction（从局部拼块预测全局轮廓）和 End‑to‑End Code Generation（逆向几何装配代码）。 | 评估显示主流 MLLM 更倾向于匹配轮廓而忽视几何约束，导致拼块形变。 |
| **持续空间记忆与 3D 场景感知** | **[17] OnlineSI** | 引入 *有限空间记忆*（固定大小缓存）防止记忆膨胀；融合 3D 点云与语义信息，实现在线视频流的对象定位与识别。 | 在两大数据集上推出新的 *Fuzzy F₁* 评价指标，显著提升在线 3D 理解的鲁棒性。 |
| **手术环境的多模态感知** | **[41] Evaluating Large Vision‑language Models for Surgical Tool Detection** | 零样本与 LoRA 微调两种设置下，对 Qwen2.5、LLaVA‑1.5、InternVL‑3.5 在 *GraSP* 手术工具数据集进行系统评估。 | Qwen2.5 在零样本与微调均领先，且在开集检测上与 *Grounding DINO* 相当，凸显 MLLM 在医疗场景的潜力。 |
| **遥感图像的稀疏约束微调** | **[49] GRASP** | 提出 *Guided Region‑Aware Sparse Prompting*（GRASP）：在冻结视觉 token 网格上生成空间结构化软提示，配合问题驱动的稀疏融合，实现对遥感图像的高效适配。 | 在多个遥感 VQA 基准上保持竞争性能，参数开销极低。 |

**共性分析**  
- **结构化嵌入/提示**：从 *Perspective Tokens*、*Conv‑Attention*、*Sparse Prompting* 等看，多数方案在 **token‑level** 或 **prompt‑level** 引入显式空间/情感结构，以弥补原始 MLLM 的“平铺式”融合。  
- **任务驱动的 Curriculum**：情感模型与视角模型均采用逐层强化的 curriculum（感知‑认知、视角‑空间），表明 **逐步提升** 是提升复杂推理的关键。  
- **轻量化与模型不可知**：大多数方法（如 *Perspective Tokens*、*GRASP*）保持 **模型‑agnostic**，只在输入嵌入或提示层进行改造，易于迁移到不同的 LLM/视觉模型上。  

**值得关注的趋势**  
1. **“从感知到认知”的端到端指令调优** 正在成为标准；未来可能出现统一的 “空间‑情感‑因果” 多任务指令框架。  
2. **跨模态记忆机制**（如 OnlineSI）暗示对 **持续流式交互** 的需求日益增长，可能催生基于记忆的视觉‑语言代理。  

---

### 2. 专用视觉任务的结构化创新  

| 细分任务 | 代表论文 | 创新要点 | 实验效果 |
|----------|----------|----------|----------|
| **少样本异常检测** | **[2] VTFusion** | ① 自适应视觉/文本特征提取器桥接工业域与预训练模型；② 融合块 + 像素级分割网络实现跨模态异常图生成。 | 在 *MVTec AD*（96.8% AUROC）和新发布的汽车塑料部件数据集（93.5% AUPRO）上刷新记录。 |
| **指代表达分割** | **[3] ResAgent** | 引入 *Entropy‑Based Point Discovery (EBD)*（基于信息最大化的点筛选）与 *Vision‑Based Reasoning (VBR)*（视觉‑语义联合校验），实现从粗框到细掩码的迭代细化。 | 四大 RES 基准（RefCOCO 系列、ReasonSeg）均获 SOTA。 |
| **红外小目标检测** | **[5] DCCS‑Det**、**[7] MDAFNet** | DCCS‑Det：双流显著增强 + 跨尺度语义聚合；MDAFNet：多尺度差分边缘 + 频域自适应特征增强，均针对小目标的噪声与目标‑背景混淆问题。 | DCCS‑Det 在多数据集上实现行业领先精度；MDAFNet 在保留细微边缘的同时抑制高频噪声。 |
| **航空小目标检测** | **[22] BPIM** | 通过 *位置引导（PIG）*、*边界引导（BIG）*、跨尺度融合（CSF、TFF、AWF）实现边界‑位置‑尺度的统一建模。 | 在 *VisDrone2021、DOTA1.0、WiderPerson* 上显著超越 Yolov5‑P2，保持计算开销相当。 |
| **面部交换与遮挡** | **[6] AlphaFace**、**[8] Masked Face Recognition under Different Backbones** | AlphaFace：利用 CLIP 视觉/文本对比损失实现姿态鲁棒的实时换脸；[8] 对比不同 backbone（ResNet‑r100、ViT‑S/T）在口罩下的识别表现，提供部署指南。 | AlphaFace 在 *FF++、MPIE、LPFF* 极端姿态下领先；[8] 明确指出 r100‑mask_v2 在 90% 准确率的口罩场景中最优。 |
| **情感/审美预测** | **[37] Incorporating Eye‑Tracking Signals Into Multimodal Deep Visual Models** | 双支路 CNN‑LSTM 融合视觉特征与眼动信号，预测住宅内部空间的客观与主观审美维度。 | 客观维度 72.2% 准确率、主观维度 66.8%——显著优于仅视觉基线。 |
| **医学分割/分类** | **[10] VISTA‑PATH**、**[21] A Lightweight Medical Image Classification Framework**、**[25] Reliable Brain Tumor Segmentation Based on Spiking Neural Networks**、**[44] Domain‑invariant Mixed‑domain Semi‑supervised Medical Image Segmentation**、**[52] StealthMark** | VISTA‑PATH：交互式、类感知的大规模病理分割 foundation model（1.6 M 图‑标‑文三元组）。<br>轻量化分类：SimCLR + 参数化量子电路（PQC），在 MobileNetV2 上实现 2‑3 M 参数的高精度。<br>3D 脑肿瘤 SNN：多视角 ensemble + FPTT 训练，FLOPs ↓87%。<br>混合域半监督：Copy‑Paste 增强 + Cluster‑MMD 对齐，实现跨 scanner/domain 的鲁棒分割。<br>StealthMark：通过不改变输出的 **不确定性‑导向后门**（QR‑code）实现医学分割模型的所有权验证。 | VISTA‑PATH 在 9 个器官、93 类组织上全方位超越现有分割 foundation；量子‑自监督模型在多任务上均优于纯卷积基线；SNN 方案在 BraTS 2023 上保持竞争精度且大幅降低计算；混合域方法在 Fundus 与 M&Ms 上显著提升 AUPR；StealthMark 在 SAM 上实现 >95% 验证成功率且几乎不损失 Dice/AUC。 |
| **姿态与 3D 重建** | **[12] Multi‑View Consistent Wound Segmentation With Neural Fields**、**[32] Flow Matching for Probabilistic Monocular 3D Human Pose Estimation**、**[30] A Step to Decouple Optimization in 3DGS**、**[55] LGDWT‑GS**、**[61] Three‑dimensional Damage Visualization…** | WoundNeRF：基于 NeRF‑SDF 的多视图创伤分割，证明神经场在 3D 创面恢复中的潜力。<br>FMPose：流匹配 + GCN 条件 2D‑→‑3D，提供显式不确定性分布。<br>3DGS 系列：从 *稀疏 Adam*、*Re‑State Regularization* 到 *Local‑Global Frequency Regularization*（LGDWT‑GS），系统化解耦优化瓶颈，提升稀疏视角下的几何稳定性。<br>GS‑数字孪生：将 3DGS 用于结构化损伤可视化，实现多尺度重建与时序更新。 | 各自的实验均表明：<br>• WoundNeRF 在与 ViT‑SOTA 对比时取得更高分割准确率。<br>• FMPose 在 Human3.6M、MPI‑INF‑3DHP 上速度比 diffusion 快 2‑3×、精度更优。<br>• 3DGS 解耦优化方案在 Mip‑NeRF‑‑R 及 3DGS‑MCMC 上均实现收敛加速与渲染质量提升。<br>• LGDWT‑GS 在稀疏视角（4‑6 张）下恢复细节更丰富。<br>• GS‑数字孪生在合成地震后建筑数据集上实现 3D 损伤的精细可视化。 |
| **服装/面部生成** | **[23] SCHIGAND**、**[48] GlassesGB** | SCHIGAND：集成 StyleCLIP、HyperStyle、InterfaceGAN、Diffusion 形成端到端合成流水线，兼顾 **身份保持** 与 **多样性**。<br>GlassesGB：将 2D GAN 生成的眼镜（StyleGAN）与
