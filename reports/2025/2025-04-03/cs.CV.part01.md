# 2025-04-03 · cs.CV · Part 1/1

> 论文数：93 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑04‑03 cs.CV 日度研究动态报告**  
（共 93 篇论文，约 9 500 字）  

---

## 一、全局热点概览

| 热点方向 | 关键问题 | 代表性技术/思路 | 主要应用场景 |
|---|---|---|---|
| **模型隐私与知识删除** | 个人隐私在大模型中难以彻底抹除 | **ESC / ESC‑T**（训练‑free 子空间抹除、可学习 mask） | 脸部识别、个人数据合规 |
| **多模态‑多任务统一学习** | 多任务之间负迁移、跨感官协同 | **MMTL‑UniAD**、**MinkOcc**、**MM‑TSF**、**MVR‑L‑VLM** 系列 | 辅助驾驶、自动驾驶 3D 语义占用、动作识别 |
| **交互式/实时 3D 生成** | 3D 场景交互速度仍在秒级以上 | **WonderTurbo**（StepSplat + QuickDepth + FastPaint）<br>**MonoGS++**（RGB‑only 高速 Gaussian SLAM）<br>**MD‑ProjTex**（UV‑一致纹理） | 虚拟现实、机器人感知、数字孪生 |
| **长视频理解与高效检索** | 长视频帧数巨量、检索成本高 | **T\***（空间搜索映射到时域）<br>**LV‑Haystack** 数据集<br>**TailedCore**（长尾异常） | 视频平台检索、监控、媒体分析 |
| **大模型在专业视觉任务中的适配** | 医疗、遥感、工业检测等领域数据稀缺且分布异构 | **MXA Block**（医学 X‑ray 多标签）<br>**APHQ‑ViT**（PTQ 低比特）<br>**ViT‑Tiny / ViT‑Base**（晶圆缺陷）<br>**F‑ViTA**（可见‑热成像） | 医学诊断、遥感灾害、半导体检测 |
| **生成式模型的可控性与一致性** | 多模态输入、跨视角一致、风格迁移 | **OmniCam**（多模态相机控制）<br>**ConsDreamer**（消除 3D Janus）<br>**SkyReels‑A2**（元素到视频）<br>**OmniTalker**（一键音视频同步）<br>**ACTalker**（多信号驱动） | 影视特效、游戏内容创作、虚拟主播 |
| **数据集与基准建设** | 领域数据缺口、评估缺失 | **SocialGesture**（多人人体手势）<br>**LV‑Haystack**（长视频检索）<br>**HRSSD**（高光谱显著目标）<br>**FBIS‑22M**（田间地块）<br>**STCray**（X‑ray 行李安检）<br>**RISEBench**（推理感知编辑） | 为新任务提供标注标准 |
| **模型鲁棒性与安全** | 对抗干扰、噪声、异常检测 | **SegRMT**（遗传‑元测试），**SLACK**（LiDAR‑SLAM 对抗点注入），**DRANet‑SWD**（UDA 样式迁移），**TailedCore**（长尾噪声），**GPT‑ImgEval**（GPT‑4o 图像生成安全） | 自动驾驶、工业检测、内容安全 |
| **新型计算范式** | 量子‑经典混合、稀疏自编码、可解释性 | **HQViT**（量子加速），**Sparse Autoencoders for VLMs**（单语义特征），**HGFormer**（超图注意力），**SMT**（视觉‑感动机），**Charm**（高分辨率 token 化） | 高效推理、模型解释、资源受限设备 |

---

## 二、代表性工作深度解读

| 编号 | 标题 | 创新点 | 实验/数据 | 影响力 |
|---|---|---|---|---|
| **[1] ESC** | **Erasing Space Concept for Knowledge Deletion** | 首次提出 **Knowledge Deletion (KD)** 任务、度量 **Knowledge Retention (KR)**，两种实现：**训练‑free ESC**（子空间直接屏蔽）和 **ESC‑T**（可学习 mask） | 在 facial‑domain（CFP‑Face、LFW）等多数据集上，删除速度最快、F1 提升 10%+，兼容多模型 | 为 GDPR‑like 隐私擦除提供可复现基准，催生子空间擦除新方向 |
| **[5] T\*** | **Re‑thinking Temporal Search for Long‑Form Video** | 将 **Temporal Search → Spatial Search**，提出 **LV‑Haystack** 大规模标注集（480h 视频、15092 实例） | 在 Longvideobench 上，SOTA 方法仅 2.1% F1，加入 T\* 后在 GPT‑4o 上提升 2.6% 绝对 | 为大规模视频检索提供新框架，推动视频‑语言大模型实用化 |
| **[6] WonderTurbo** | **实时交互式 3D 场景生成** | **StepSplat**（0.26 s 动态 3D 结构），**QuickDepth**（轻量深度补全），**FastPaint**（两步 Diffusion inpainting） | 与 NeRF‑基准比较，速度提升 15×，质量（PSNR、SSIM）几乎持平 | 打通“秒级”交互式 3D 内容生成的技术壁垒 |
| **[10] MXA Block** | **Medical X‑ray Attention** | 在 **EfficientViT** 中插入专为胸片设计的 **MXA** 注意力块，兼顾局部细节与全局上下文；配合 **Knowledge Distillation** | CheXpert 数据集 AUC 0.85（相对提升 233%），显著降低误诊概率 | 为多标签医学影像诊断提供轻量且高效的专用注意力模块 |
| **[14] OmniCam** | **Unified Multimodal Camera Control** | 通过 **LLM** + **Video Diffusion**，实现 **文本/视频轨迹 + 内容参考** 任意组合的相机路径控制；同时发布 **OmniTr** 大规模轨迹数据集 | 在多指标（FID、CLIP‑Score、Temporal Consistency）上超越前沿方法 10%+ | 引领视频创作中的“相机即指令”范式 |
| **[15] ConsDreamer** | **Zero‑Shot Text‑to‑3D Consistency** | 引入 **View Disentanglement Module (VDM)** 与 **Partial‑Order Similarity Loss**，在 Score Distillation 中消除视角偏差，解决 Janus 多面问题 | 在 3DGS、NeRF‑Splatting 基准上显著降低多视图误差（从 0.24 ↓至 0.07） | 为高质量 3D 内容生成提供可推广的视角一致性方案 |
| **[18] SegRMT** | **Segmentation Robustness via Metamorphic Testing** | 用 **遗传算法** 自动搜索 **空间‑频谱变换序列**，保持 PSNR ≥ 30 dB，生成极具破坏性的对抗样本 | DeepLabV3 在 Cityscapes 上 mIoU 仅 6.4%，随后对抗训练提升 73% | 为安全关键分割任务提供可复现的鲁棒性评估与防御手段 |
| **[22] All‑day Depth Completion** | **Thermal‑LiDAR 融合** | **COPS** 框架：深度感知对比学习 + 伪标签（深度基础模型）提升边缘清晰度；首次在雨、低光、室内外全场景进行系统评估 | 在 MS²、ViViD 上在 “极端天气” 下 RMSE ↓28%，对比仅使用 RGB‑LiDAR 下降 12% | 打通全天候、全光谱深度感知的关键技术 |
| **[34] TaylorSeg** | **Few‑Shot Point‑Cloud Segmentation** | 将 **Taylor Series** 引入局部结构拟合，提出 **TaylorConv**，实现 **无预训练** 的 **TaylorSeg‑NN / ‑PN** 两种变体 | 在 S3DIS 1‑shot 上 mIoU 提升 +2.28%（PN），同等参数下匹配 SOTA | 为点云少样本学习提供了数学可解释的结构建模路径 |
| **[41] APHQ‑ViT** | **Post‑Training Quantization for ViTs** | 基于 **Average Perturbation Hessian (APH)** 重新定义重要性估计，针对 **post‑GELU** 采用 **MLP Reconstruction (ReLU‑替换)** | 3‑bit/4‑bit 量化下在 ImageNet、COCO、ADE20K 均保持 > 1 % 精度，超过现有 PTQ 5‑10% | 为 ViT 在移动/边缘设备的 ultra‑low‑bit 部署提供了可行路线 |
| **[65] GPT‑ImgEval** | **GPT‑4o 图像生成全维度基准** | 构建 **生成质量、编辑能力、知识驱动** 三维度评测；利用分类模型逆向推断 GPT‑4o 结构（AR + Diffusion） | GPT‑4o 在所有维度显著领先，缺陷主要为细粒度纹理不一致、可检测的伪影 | 为大模型图像生成的安全评估和迭代改进设立了公开基准 |

> **为什么这些工作代表性？**  
> - **方法创新**：首次提出的子空间抹除、视角映射检索、视角解耦、对比学习核等。  
> - **实验规模**：几乎所有工作都提供了大规模公开数据集或基准，保证可复现。  
> - **跨域影响**：涉及隐私、安全、医学、自动驾驶、创作媒体等关键产业，预示未来技术走向。  

---

## 三、细分方向深度汇总

下面按 **技术主题** 对全部 93 篇论文进行归类、梳理共性、并逐篇指出核心贡献。为避免冗长，每篇仅列出 **任务/场景、关键方法、实验亮点、可公开代码**（若有）。

### 1. 隐私保护与知识删除
| 编号 | 任务 | 方法 | 主要实验 | 代码 |
|---|---|---|---|---|
| **[1] ESC** | 个人知识在模型中彻底删除 | **ESC**（训练‑free sub‑space 剔除）+ **ESC‑T**（可学习 mask）<br>度量 **KR** | 多种人脸/身份数据集，最快删除时间 & 最低
