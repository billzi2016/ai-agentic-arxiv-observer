# 2024-10-31 · cs.CV · Part 1/1

> 论文数：90 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑10‑31 计算机视觉（cs.CV）每日研究动态报告**  
*共 90 篇论文（第 1/1 部分）*  

---  

## 1. 本日热点方向概览  

| 热点方向 | 涉及论文数量 | 关键技术关键词 |
|----------|--------------|----------------|
| **Diffusion 与生成模型** | 15 | 逆向扩散、In‑Context LoRA、Efficient Diffusion Transformer (EDT)、Text‑DiFuse、ScalingConcept、CreTok、DiffPano、Video‑VDM、DiffPAD、MM‑Det、DEMO、DiffPAD、In‑Context LoRA、Trip‑Plane Fusion |
| **3D 重建、表示与渲染** | 13 | 3D Gaussian Splatting (3DGS)、低光 3D 重建、XRDSLAM、Fused‑Planes、GeoSplatting、NoPoSplat、SE‑GS、DELTA、Aquatic‑GS、URAvatar、Vehicle 3D 编辑 |
| **视觉‑语言/多模态大模型** | 12 | HiFi‑Net++, Phrase‑Decoupling Visual Grounding、Zero‑Shot Composed Image Retrieval (MoTa‑Adapter)、MapDR、Web‑Scale Visual Entity Recognition、GPT‑4V‑Fashion, FRoundation, FaceScanPaliGemma, FaceScanGPT |
| **图像/视频取证与检测** | 9 | 低光特征提取 (LBurst) 同时属于取证、Diffusion‑Based Video Forgery Detection (MM‑Det)、Directional Inconsistency DeepFake (DIP)、HD‑OOD3D、DiffPAD、Adversarial Attack Survey、Mask‑Enhanced Change Caption (MV‑CC)、DeepFake detection、Video token merging |
| **医学影像与健康 AI** | 8 | EchoNarrator (EF 解释)、Parameter‑Efficient Fine‑tuning MLLMs (PFMVG)、Surgical Scene Synthesis (CASDM)、Cell‑AI Kidney Pathology、Clinical Evaluation of Synthetic WCE (CEMIS)、TIDE‑II (WCE synthesis)、Muscles‑in‑Time (MinT)、Medical foundation models 抗忘 (EXACFS) |
| **遥感与卫星图像** | 7 | AllClear 云去除、GS‑Blur 去模糊、Change Detection QA (VisTA)、Scale‑Aware Satellite Recognition、Semantic Knowledge Distillation (卫星 EO)、SeafloorAI 声纳、Aerial Flood Classification |
| **机器人/自动驾驶与传感** | 6 | 手部压力估计 (PiMForce)、星图识别 (Reverse Attitude Statistics)、交通标志法规 HD‑Map (MapDR)、道路标志规则 (MapDR)、光学透镜攻击 (LensAttack)、无人机象牙鼻孔姿态估计 (Elephant Pose) |
| **姿态、动作与骨骼分析** | 5 | Recover‑and‑Resample Skeleton Action (跨数据集)、ST‑RTR (Skeleton Transformer)、Muscles‑in‑Time、Self‑Occluded Avatar Recovery (SOAR)、Extended Object Tracking (Linear Splines) |
| **数据集/基准** | 9 | RePAIR (2D/3D 拼图)、AIDOVECL (车辆 outpaint)、AllClear、DiffPano、GS‑Blur、DVF (Diffusion Video Forensics)、QAG‑360K (Change QA)、TrajImpute、RePAIR、Aerial Flood Dataset |

> **总体趋势**：  
> 1. **扩散模型从“生成”向“感知、编辑、评估、去噪、嵌入”全链路渗透；  
> 2. **3D Gaussian Splatting** 成为跨模态 3D 重建与版权保护的核心表示，围绕 **可编辑性、效率、去噪、版权水印** 的工作激增。  
> 3. **多模态大模型**（CLIP, LLM, VLM）与 **语言引导** 结合，提升细粒度检测、视觉问答、零样本检索等任务的可解释性与鲁棒性。  
> 4. **数据驱动的基准构建**（AllClear、GS‑Blur、RePAIR、AIDOVECL、SeafloorAI 等）在推动细分子任务（云去除、拼图、海底声纳）向真实规模迁移。  
> 5. **隐私与安全** 议题突显：从 **synthetic face leakage**、**adversarial patch decontamination** 到 **光学镜头攻击**，展示对生成模型与感知系统的攻击面日益多样。

---

## 2. 代表性工作细读  

### 2.1 Diffusion / 生成模型  

| 编号 | 题目 | 核心创新 | 任务与实验 |
|------|------|----------|------------|
| **[2]** | *There and Back Again* | 发现 DDIM 逆向过程前几步产生低多样性噪声；提出 **前向扩散替代首步** 的简易修正，使潜在空间更易编辑和插值。 | 在 ImageNet、AFHQ 等数据上显著提升逆向编辑质量（更平滑的 latent 变化）。 |
| **[24]** | *In‑Context LoRA for Diffusion Transformers* | 证明 Text‑to‑Image DiT 本身具备 **in‑context 生成** 能力，仅需在 **少量样本 (20‑100)** 上通过 LoRA 微调，即可适配新任务，无需结构改动。 | 在文字‑图像配对、风格迁移等 4 项基准上超过全参数微调的效果。 |
| **[27]** | *EDT: Efficient Diffusion Transformer* | 引入 **Attention Modulation Matrix**（受人类素描启发）以及 **Token‑Relation‑Masking** 训练策略，大幅削减计算量（最高 3.9× 训练加速）且提升 FID。 | 与 MDTv2、DiT‑B 相比在 ImageNet‑1K 采样上实现更低 FID 与更快推断。 |
| **[57]** | *ScalingConcept* | 通过 **概念分解**（在 Text‑Guided Diffusion 中的内部语义子空间）实现概念 **放大/抑制**，无需加入新概念，只调节强度。 | 在 WeakConcept‑10 数据集上证明可提升“概念增强”任务；支持图像、音频的零样本概念调节。 |
| **[58]** | *CreTok* | 将 **<CreTok>** 作为专用“创意” token 注入 Stable Diffusion，使模型能够直接生成“组合创意”图像（如 “lettuce‑mantis”）而无需微调。 | 在 8 项创意基准上超越基线，显著提升 CLIP 相似度与人类偏好评分。 |
| **[30]** | *Parameter‑efficient Fine‑tuning MLLMs for Medical Visual Grounding (PFMVG)* | 采用 **轻量化 LoRA‑style 提示** 适配医学视觉定位，突破传统多模态 LLM 需要大规模数据的瓶颈。 | 在 MedVisual‑Grounding 基准上超过 GPT‑4V（约 4% mAP 提升）。 |
| **[46]** | *DiffPAD* | 将 **扩散模型的超分辨率 + 二值化 + 滑窗定位** 用于 **对抗补丁去污**，并在逆向采样过程中直接进行 **图像修复**（无需文本或额外 fine‑tune）。 | 在 Patch‑Attack、Physical‑Patch 攻击上取得 SOTA 鲁棒性，且恢复图像自然度高。 |
| **[62]** | *DiffPano* | 建立 **大规模全景‑文本‑深度‑姿态** 数据集；使用 LoRA 在单视图 Stable Diffusion 上微调，同时加入 **球面对偶视差** 注意力保证多视图一致性。 | 生成 360° 全景图在文本一致性与视角连贯性上超过全景‑GAN 基线。 |
| **[67]** | *DEMO* | 将 **文本分解为内容/运动** 两路编码，并在 **内容/运动条件** 上分别注入，显著提升 Text‑to‑Video 生成的运动真实感。 | 在 MSR‑VTT、WebVid‑10M 等数据集上提升 FVD 与 R‑Precision。 |
| **[70]** | *Muscles in Time (MinT)* | 首个 **大规模肌肉激活合成数据集**，用 OpenSim 生成 9 小时、402 条肌肉信号；展示利用合成数据学习肌肉激活的可行性。 | 基于 Transformer‑Seq2Seq 的模型在预测肌肉激活时实现 15%‑20% MAE 降低。 |
| **[71]** | *Self‑Ensembling Gaussian Splatting (SE‑GS)* | 通过 **不确定性感知扰动** 生成 Δ‑model 与 Σ‑model，形成 **自蒸馏** 形式的 3DGS 集成，从而缓解少视角过拟合。 | 在 LLFF、Mip‑NeRF‑360、DTU 等数据上在 3‑view 条件下提升 PSNR 0.8‑1.2 dB。 |
| **[64]** | *NoPoSplat* | 第一次在 **无相机姿态**（仅稀疏未配准图像）条件下使用 **前馈网络** 学习 3DGS 参数；通过 **相机内参 token** 融入来解决尺度歧义。 | 在 sparse‑view (≤5) 条件下新视图合成 PSNR 超过传统 COLMAP+3DGS 方法 1.5 dB，且姿态估计误差下降 30%。 |

> **趋势解读**：  
> * **逆向/编辑能力**（[2], [57]）与 **零样本/概念调节**（[58]）正从“生成”向“可控”和“理解”方向延伸。  
> * **轻量化适配**（LoRA、Prompt‑Tuning）正成为跨任务快速部署的主流手段（[24], [30], [57]）。  
> * **多视图一致性**（DiffPano、NoPoSplat、GeoSplatting）在 3DGS 基础上得到强化，表明 3D 场景生成正向真实感、几何一致性双轨迈进。  

---

### 2.2 3D 重建、表示与渲染  

| 编号 | 题目 | 创新点 | 任务/实验 |
|------|------|--------|-----------|
| **[1]** | *LBurst* | **Burst‑feature 学习** 在毫微光 (millilux) 条件下检测高质量特征，显著提升低光 3D 重建的稀疏点云质量。 | 在地下矿井、夜间搜索‑救援场景的真实低光数据上，重建误差比传统 SIFT‑Burst 降低 35%。 |
| **[15]** | *XRDSLAM* | **模块化、进程并行 SLAM 框架**，统一数据管理、可视化、度量；集成 **NeRF、3DGS、Odometry** 等多种后端。 | 对 TUM‑RGBD、KITTI、ETH3D 进行统一基准，展示各子模块的鲁棒性与伸缩性。 |
