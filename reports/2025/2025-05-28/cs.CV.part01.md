# 2025-05-28 · cs.CV · Part 1/1

> 论文数：149 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑05‑28 cs.CV 当日研究动态报告**  
（共 149 篇论文，约 38 KB 文本，以下内容全部基于原始摘要，未进行任何杜撰）

---

## Ⅰ. 热点方向概览

| 序号 | 方向 | 关键技术 / 关键词 | 论文数量（本日） |
|------|------|-------------------|-------------------|
| 1 | **生成模型（Diffusion / Transformer / VAE）** | 多模态文本‑图像/视频生成、控制、去噪、隐私/复制防护、加速、蒸馏 | 31 |
| 2 | **视觉‑语言模型（VLM）/ 大语言模型（LLM）在视觉任务中的适配** | 测试时适配、开放词汇分割、跨模态检索、推理评估、多视角、提示/soft‑label、微调 | 24 |
| 3 | **三维 / 点云 / 4 D 场景理解** | 动作‑条件世界模型、3D Gaussian Splatting、点云对抗攻击、稀疏‑视图新视合成、光谱重建、TOF、LiDAR、稀疏点云计数 | 18 |
| 4 | **医学影像 & 健康相关 AI** | 语言‑图像预训练、少样本分割、隐私/复制防护、异常检测、骨密度、脑‑图像重建、医学 CLIP、视觉‑语言报告 | 15 |
| 5 | **细粒度/解释性/安全/隐私** | 数据复制防护（FPAN）、对抗样本/鲁棒性、模型蒸馏、伪标签、客户端/边缘部署、模型指纹、异常攻击、自动校准 | 13 |
| 6 | **高分辨率/遥感/城市/土地利用** | 超大规模 LULC 标注、车辆检测（中东）、LiDAR尘土数据、卫星图像检测 | 5 |
| 7 | **多模态推理与基准** | 抽象视觉推理（MultiStAR）、电影角色性别对象化（MObyGaze）、多视角 LVLM（E3VQA）、A2Seek 航拍异常、VID‑Text / OCR、视频文本理解 | 10 |
| 8 | **新颖数据集/基准** | UniTalk（主动说话者检测）、LiDARDustX、A2Seek、UAVPairs、PanoVid、Doc‑Dewarp、AED‑X、CADReview、AQUA‑Monitor、A2Seek‑R1、etc. | 12 |
| 9 | **高效推理/模型压缩** | Balanced Token Pruning、RePaViT、S2AFormer、Q‑VDiT、Balanced FFN 重参数化、ViT‑加速、ViT‑分层注意力、视觉‑语言 Token 稀疏化 | 9 |
| 10| **自监督 / 迁移 / 领域适应** | Unsupervised Domain Adaptation (RLGLC, HeadCLIP), 迁移学习 (HLIP, LAFAN1), 适配 (SAM‑ELE, InfoSAM, etc.) | 7 |

> **总体趋势**：生成模型依旧是最大流量，尤其是把**控制信号、跨模态检索、隐私防护**融合进 diffusion / transformer 框架。与此同时，**视觉‑语言模型的“测试时适配”与“零样本/开放词汇”** 正在快速成熟，形成一条围绕 *Prompt‑Engineering → TTA → RAG → 评估* 的完整链路。三维感知与多模态世界模型的结合（例如 StateSpaceDiffuser、VRAG）表明 **“时空一致性＋长程记忆”** 成为新重点。

---

## II. 代表性工作细分

### 1. 生成模型及其控制/加速/蒸馏

| 编号 | 论文 | 关键贡献 | 亮点 / 与同类区别 |
|------|------|----------|-------------------|
| **[1] UniMoGen** | 第一次实现 **Skeleton‑agnostic** 动作生成（UNet‑Diffusion） | 动态仅处理所需关节、支持人类/动物、Style+Trajectory 控制 | 对比 100style 数据集上已超 SOTA；同一模型能跨 100style 与 LAFAN1 两套骨架，展示**通用性** |
| **[3] RePaViT** | 发现 **FFN** 是 ViT 推理瓶颈，提出 **Channel‑Idle + 结构重参数化** | 在不改变训练流程的情况下，Large‑ViT 系列 66%–68% 加速且 Top‑1 甚至提升 | 与仅剪枝注意力不同，突出 **FFN 重参数化** 为首例 |
| **[4] FPAN** | 细粒度在 **Token Embedding** 上注入可变噪声，概率式放大噪声幅度 | 复制率降低 28.78%，且保持图像质量；与固定噪声对比提升 26.51% | 将噪声注入视为“隐私防护”新范式 |
| **[14] Reference‑Guided Identity Preserving Face Restoration** | 通过 **Composite Context** 与 **Hard Example Identity Loss**，实现多参考输入 | 在 FFHQ‑Ref、CelebA‑Ref‑Test 上显著提升身份保持度 | 直接利用多参考，且提供 **无训练** 的多参考推理方式 |
| **[15] AlignGen** | 引入 **Cross‑Modality Prior Alignment Token** 与 **选择性跨模态注意力掩码** | 当 Prompt 与参考图像不一致时仍能保持参考内容，超过 ZS 优化与 Test‑time 优化 | 解决 “文本偏向” 的根本问题 |
| **[23] One‑Way Ticket (TiUE)** | **Time‑Independent Unified Encoder**，跨时间共享 encoder，解耦式“一次前向”采样 | 1‑step 生成速度显著提升；加入 KL 正则提升多样性 | 将 **encoder 共享** 视为蒸馏新视角 |
| **[27] D‑Fusion** | 通过 **Mask‑guided Self‑Attention Fusion** 生成 **视觉一致** 的正负样本，用于 DPO | 保持噪声轨迹，提升偏好学习的稳定性 | 直接解决 “视觉不一致” 的 DPO 难题 |
| **[30] PanoWan** | 采用 **Latitude‑aware Sampling、Rotated Semantic Denoising、Padded Pixel‑wise Decoding**，把普通 Text‑to‑Video 扩展到 360° | 通过 **PanoVid** 数据集，首次在全景视频上实现 SOTA | 解决经纬度畸变的显式模块 |
| **[31] GL‑PGENet** | **全局‑局部层次增强 + 参数化生成**，专注多退化彩色文档 | 双分支局部细化、改进的 NestUNet、两阶段预训练（5e⁵+样本） | 同时提升 SSIM 与跨域鲁棒性 |
| **[45] ARFree** | 第一次使用 **非自回归** 的 diffusion 进行 **长时段视频预测** | 通过运动预测 + 连续帧约束，显著降低误差传播 | 与传统自回归模型的根本区别 |
| **[54] Q‑VDiT** | 为 **Video‑DiT** 设计 **Token‑aware Quantization Estimator** 与 **Temporal Maintenance Distillation** | 8‑bit 级别量化仍保持时空一致性，显著提升部署可行性 | 首个专门为 **视频 Diffusion** 设计的量化框架 |
| **[58] Look & Mark** | 将 **放射科医生的凝视 + 边框** 作为 **in‑context** 提示，提升 CXR 报告生成 | 0.43 错误/报告的显著下降，超越专用模型 | 用 **人类注意力** 替代大规模微调 |
| **[62] StateSpaceDiffuser** | 将 **State‑Space Model** 融入 Diffusion，提供 **长期记忆** | 10× 更长的推理步骤仍保持一致性 | 为 **world‑model** 引入显式状态空间 |
| **[78] SRRL** | 结合 **Chain‑of‑Thought** 与 **RL**，在 Diffusion 轨迹上进行 **自省迭代** | 首次在视觉生成任务中实现 “思考‑迭代” 机制 | 将 LLM 的 CoT 思考方式迁移到 Diffusion |
| **[84] Can NeRFs See without Cameras?** | 用 **多路径 RF/音频信号** 替代光学相机训练 NeRF，恢复 **室内平面图** | 跨模态（无线）渲染的突破 | 把 **多径信号** 视为“光线”并成功训练隐式模型 |
| **[112] VScan** | 重新审视 **视觉 Token Reduction**，在 **视觉编码** 与 **语言解码** 双阶段进行合并、合并、剪枝 | 对 LLaVA‑NeXT‑7B 实现 2.9× 前缀加速，仍保留 95% 性能 | 兼顾 **全局 & 局部** 扫描的两阶段设计 |
| **[132] Re‑ttention** | 极度稀疏的 **Attention 统计重塑**，利用 Diffusion 轨迹的软max历史修正 | 只用 3.1% Token 仍保持画质 | 将 **时间冗余** 变为稀疏注意力的支撑 |
| **[137] OSPO** | 基于 **对象‑级别注意力 mask** 与 **对象‑加权 SimPO**，实现 **自我生成偏好数据** | 在多模态生成基准上显著降低对象幻觉 | 将 **object‑centric** 引入无监督偏好学习 |
| **[145] PALADIN** | 将 **循环纠错码** 融入 Diffusion 源码，实现 **近 100%** 神经指纹识别 | 在不牺牲图像质量的前提下保证追踪性 | 以信息论视角提升 **模型 Attribution** |

### 2. 视觉‑语言模型（VLM）与大语言模型（LLM）在视觉任务中的适配、开放词汇和评估

| 编号 | 论文 | 关键贡献 | 与同类的不同点 |
|------|------|----------|----------------|
| **[2] TTA for OVSS** | 设计 **Multi‑Level‑Multi‑Prompt (MLMP) entropy minimization**，在 **Open‑Vocabulary Semantic Segmentation** 期间进行 **测试时适配** | 兼容任意分割网络、无需额外标签、提出 87 种测试场景的标准化基准 | 首个面向 **dense prediction** 的 TTA，显著优于分类 TTA |
| **[5] Beyond Perception (MultiStAR)** | 基于 **RAVEN** 的 **Multi‑Stage AVR** 基准 & **MSEval** 计分新指标 | 明确量化中间步骤的准确性，揭示现有 MLLM 在抽象规则检测的缺陷 | 从 **单步** 演变为 **多阶段**，并提供细粒度评估 |
| **[6] Rethinking Gradient‑based Attacks on Point Clouds** | 两种改进 **WAAttack** 与 **SubAttack**，实现更细粒度、感知不可见的对抗扰动 | 在保持不可感知性的同时提升攻击成功率 | 跨越 **权重梯度** 与 **子集采样** 双管齐下 |
| **[7] HLIP** | **层次化注意力**（Slice‑>‑Scan‑>‑Study）用于 3D 医学语言‑图像预训练 | 直接在 220K/240K 未标注临床研究上预训练，突破手工标注瓶颈 | 对 **3D 结构** 的层次化建模是首例 |
| **[8] GETReason** | **Geospatial / Temporal** 多层代理推理框架 + **GREAT** 评估指标 | 把 **事件、时间、地理** 信息显式抽取，提升对新闻图像的语义理解 | 专注 **公共重大事件** 场景，提供指标衡量 |
| **[9] Cross‑DINO** | 在 **DETR‑like** 框架中加入 **Deep‑MLP** + **Cross‑Coding Twice Module** + **Category‑Size Soft Label** | 通过 **CS** 软标签提升小目标类别评分，显著提升 SOD AP | 同时解决特征聚合（MLP）与目标规模偏置 |
| **[10] EPiC** | 通过 **first‑frame visibility mask** 生成 **anchor video**，消除相机/点云估计误差 | **Anchor‑ControlNet** 参数占比 <1%，大幅降低训练成本 | 采用 **可视区域掩码** 直接对齐，适用于任意 real‑world 视频 |
| **[11] DD‑HGS** | 将 **Diffusion‑Denoiser** 与 **3D Gaussian Splatting** 融合，引入 **波长感知 SH** + KL 光谱损失 | 在 Hyper‑NeRF 数据集上实现新 SOTA，兼顾 **全光谱** 与 **快速渲染** | 第一次把 **diffusion去噪** 用作 **光谱重建** 前处理 |
| **[12] Concentrate on Weakness (CoW)** | **Hard Prototype Generation** 通过 **Support Self‑Prediction** 挖掘弱特征，配合 **MSMF** 融合多相似图 | 对医学少样本分割的 **边界模糊** 有针对性改进 | 把 **硬原型** 与 **多相似图融合** 结合 |
| **[13] CAST** | **SSKD** 框架 + **实例感知像素级对比损失**，三阶段压缩 Vision Foundation Model | 通过对比校准保持 **实例间间隔**，在 Cityscapes & ADE20K 上 11× 小模型仍超越教师 | 第一次在 **实例分割** 中加入 **mask+class 对比** |
| **[16] LiDARDustX** | 30 K 帧 **高尘** LiDAR 数据集（六种传感器）+ 3D 框线 & 语义标注 | 为 **尘土环境** 评估提供首个基准，分析尘土对检测的影响 | 实际工业环境数据稀缺，此数据集填补空白 |
| **[17] BD Open LULC Map** | 891 M 像素 **Bangladesh** 高分辨率 LULC 标注（11 类）+ DeepLabV3+ 基准 | 将 **Bangladesh** 作为 **南亚数据缺口** 公开，推动迁移学习、域自适应 | 首个基于 **Bing 2.22 m/pixel** 的大规模 LULC |
| **[18] InfoSAM** | **信息论** 视角的 **SAM** 微调：双 Mutual‑Information 目标（压缩 domain‑invariant 与最大化 teacher‑student MI） | 在专用任务上显著提升 SAM，保留原始 **segment‑anything** 关系 | 为 **PEFT** 引入 **信息压缩 / 互信息** 正式化 |
| **[19] P2R Loss** | 将 **Point
