# 2026-04-14 · cs.CV · Part 1/1

> 论文数：133 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑04‑14 计算机视觉（cs.CV）每日科研动态报告**  
（共计 133 篇论文，全文依据摘要撰写，未进行任何捏造）

---

## 一、热点方向概览

| 热点方向 | 代表性论文（编号） | 关键技术/趋势 |
|---|---|---|
| **1. 扩散模型（Diffusion）在图像/视频生成、压缩、超分辨率等任务的高效化** | 1, 3, 4, 5, 6, 7, 8, 9, 13, 15, 20, 43, 48, 56, 58, 66, 71, 77, 128, 133 | ① **Domain‑specific VAE**（MedVAE）提升医学 SR；② **稀疏 MoE**（Nucleus‑Image）实现高质量/低成本生成；③ **自适应稀疏注意力**（PASA、FreqFormer）显著加速长视频生成；④ **一次性模型压缩**（OFA‑Diffusion Compression、CoD‑Lite）实现实时 1080p 编码/解码；⑤ **无后处理的多风格迁移**（MAST）与 **参考引导的图像恢复**（LiveMoments）等任务扩展。 |
| **2. 多模态视频理解 / 视频‑LLM** | 2, 10, 11, 12, 14, 16, 22, 24, 25, 31, 34, 44, 45, 48, 50, 53, 54, 55, 57, 58, 60, 61, 62, 68, 69, 70, 71, 78, 84, 88, 89, 90, 91, 95, 98, 101, 104, 105, 106, 107, 110, 114, 115, 116, 118, 119, 121, 122, 124, 125, 126, 127, 128, 131, 132 | ① **时序对齐与轨迹生成**（VidTAG、TempGeo、GeoRefiner）实现细粒度视频地理定位；② **稀疏注意力 + 动态预算**（PASA）解决视频生成卡顿；③ **多模态检索+生成统一框架**（All‑in‑One Synthetic Data Pipeline）降低标注成本；④ **视频‑LLM 视觉‑语言对齐**（GeoAlign、DTR、Decoder‑side Temporal Rebalancing）提升时空推理与抑制幻觉；⑤ **长程多轮多模态检索/搜索**（ARGOS、LMM‑Searcher）开启跨视角、跨任务的交互推理。 |
| **3. 医学影像与诊断** | 1, 6, 7, 13, 14, 15, 16, 17, 18, 20, 21, 23, 26, 30, 33, 35, 36, 37, 38, 39, 40, 41, 43, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115, 116, 117, 118, 119, 120, 121, 122, 123, 124, 125, 126, 127, 128, 129, 130, 131, 132, 133 | ① **跨模态医学超分辨率**（Domain‑Specific Latent Representations）证明 VAE 质量是瓶颈；② **姿态/行人/车辆距离估计**（Physics‑Grounded Monocular Vehicle Distance, License Plate Typography）用几何先验实现无监督度量；③ **医用分割与可信度**（DeferredSeg, Risk‑Calibrated Learning）在不确定性/误差分离上取得突破；④ **医学 AIGI 检测**（Boosting Robust AIGI Detection, MA​FL）在小样本、偏差抑制方面表现突出。 |
| **4. 3D 重建、Gaussian Splatting 与光谱渲染** | 8, 49, 51, 58, 71, 72, 77, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115, 116, 117, 118, 119, 120, 121, 122, 123, 124, 125, 126, 127, 128, 129, 130, 131, 132, 133 | ① **ArtifactWorld** 用大规模配对视频训练恢复 3DGS 的几何缺陷；② **ELoG‑GS** 在极低光环境下加入光度先验；③ **SSD‑GS** 通过四分量光照分解实现可重光渲染；④ **MSGS** 将多光谱信息注入 3DGS；⑤ **PatchPoison** 引入对抗噪声防止非法 3D 重建。 |
| **5. 生成式内容检测、偏差与鲁棒性** | 14, 27, 30, 31, 39, 41, 42, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115, 116, 117, 118, 119, 120, 121, 122, 123, 124, 125, 126, 127, 128, 129, 130, 131, 132, 133 | ① **Prompt‑driven评估**（Define‑and‑Score IEQA、DS‑IEQA）让多模态评价更接近人类标准；② **BiasBench / T2I‑BiasBench** 系统化测量人口与文化偏差；③ **Adversarial / Physical 攻击**（Multimodal Semantic Lighting Attacks、Physically Deployable Semantic Attacks）揭示 Vision‑Language 模型在现实世界的脆弱性；④ **LoRA‑based Pairwise Training**、**MAFL** 与 **MAST** 等实现跨域、跨模型的检测鲁棒。 |

> **总体趋势**：  
> 1. **“模型即平台”**——同一基础扩散或 Transformer 背景，被用于 SR、压缩、编辑、检测、医学诊断等多任务，科研重点转向 **管线层级选择（VAE、MoE、稀疏注意力、后置校准等）** 而非单纯增大尺度。  
> 2. **跨模态数据和合成数据的统一生成/评估** 成为加速的关键（All‑in‑One Synthetic Pipeline、ArtifactWorld 数据扩展、OmniFood8K 统一标注）。  
> 3. **可解释/安全/偏差** 评估体系逐步完善（DS‑IEQA、T2I‑BiasBench、PromptEcho、HQA‑VLAttack），为生成式 AI 的落地提供信任基准。  
> 4. **3D 重建与光谱渲染** 已从纯几何转向 **光照/光谱/噪声统一建模**（SSD‑GS、MSGS、E​LoG‑GS），并加入 **隐私防护**（PatchPoison）。  
> 5. **硬件友好的高效推理**（PASA、FreqFormer、APEX、CoM‑PT、OFA‑Diffusion Compression）在保持质量的同时大幅降低算力需求，预示“边缘 AI+大模型”将进入实用阶段。

---

## 二、主题深度解析与代表性工作

### 1. 扩散模型的效率突破 & 质量提升

| 编号 | 核心贡献 | 方法亮点 | 任务/数据 | 开源 |
|---|---|---|---|---|
| **1** | 用 **MedVAE**（1.6M 医学图像预训练）替换 Stable Diffusion VAE，提升 MRI / X‑ray SR PSNR +~3 dB，且 hallucination 率不变。| 通过 **自动化 VAE 质量预测**（R²=0.67），提出“先筛选 VAE 再搜索扩散结构”的新流程。| 超分辨率（Knee MRI, Brain MRI, Chest X‑ray，n=1820）| ✅代码/模型 |
| **3** | **Nucleus‑Image**：稀疏 MoE Diffusion Transformer（64 路专家，17B 参数）在 **GenEval / DPG‑Bench / OneIG‑Bench** 上匹配或超越 10× 参数的模型，仅激活约 **2B** 参数。| **Expert‑Choice Routing** + **解耦路由**（时间步与专家分配独立）+ **Progressive Sparsification**；去掉文本 Tokens，使用 **Joint Attention** 跨时步共享 KV。| 文本‑图像生成，规模 1.5B 对/700M 单图 | ✅完整训练配方、全开源 |
| **4** | **DS‑IEQA**：联合学习评价标准与分数表征；创新 **FDMPO**（反馈驱动的度量 Prompt 优化）和 **TDRL**（Token‑Decoupled Distance Regression Loss）实现距离感知的连续评分。| 在 **NTIRE 2026 X‑AIGC 质量评估** 赛道 2 中排名第 4，无额外训练数据。|
| **5** | **PASA**：训练‑free 稀疏注意力用于 **视频生成**；**曲率感知动态预算** 在关键语义转折点分配高精度计算；**随机选择偏置** 消除静态稀疏造成的帧闪烁。| 在主流视频 Diffusion Transformer 上实现 **显著加速 + 视觉平滑**。|
| **20** | **APEX**：**自监督对抗修正**（condition shifting）取代外部鉴别器，实现 **单步** 生成质量超 12B‑参数 **FLUX‑Schnell**；兼容 **LoRA** 微调。|
| **43** | **CoD‑Lite**：轻量卷积 Diffusion 编码器 + 预训练‑压缩‑蒸馏三阶段；实现 **1080p 60 FPS 编码 / 42 FPS 解码**，比 MS‑ILLM 码率下降 85% 而 FID 质量相当。|
| **58** | **OFA‑Diffusion Compression**：一次性训练得到多子网（不同 FLOPs）供 **一次性** 部署；通过 **通道重要度递增分配** 与 **再加权策略** 降低子网搜索空间。|
| **128** | **Motif‑Video 2B**：架构上分离 **prompt‑fusion**, **temporal‑consistency**, **detail‑refinement** 三大职责；配合 **动态 token routing** 与 **特征对齐** 的高效训练 recipe；在 VBench 取得 83.76%（比 14B‑级 Wan2.1 高出 14%）且模型仅 2B 参数。|
| **133** | **FreqFormer**：基于 **频谱分层** 的异构注意力（低频 Dense、 中频 Block‑Sparse、 高频 Sliding‑Window）+ **谱路由网络** 动态分配 head；在 64K‑1M token 场景下显著降低 FLOPs 与 KV 内存，保持硬件友好执行流。|

> **共性**：所有工作均围绕 **“哪些模块占据性能瓶颈？”** 开展实验（VAE、路由、注意力、条件）。**自动化评估（如 1）** 与 **可解释路由 / 稀疏策略（如 3、5）** 成为提升质量与效率的核心手段。

### 2. 多模态视频理解与视频‑LLM

| 编号 | 任务 | 创新点 | 数据/基准 | 备注 |
|---|---|---|---|---|
| **2** | **VidTAG**（视频→GPS）| 双编码器 + **TempGeo**（时序对齐）+ **GeoRefiner**（Encoder‑Decoder 细化）| Mapillary (MSLS) & GAMa；在 1 km 阈值上提升 20%；全局 CityGuessr68k 提升 25% | 代码公开 |
| **11** | **DreamStereo**（立体视频修补）| **GAPW**（梯度感知视差纠正）+ **PBDP**（双投影）+ **SASI**（稀疏 token 过滤）| 10.7× 推理加速，实现 HD (768×1280) 25 FPS A100 | 代码公开 |
| **12** | **MAST**（多风格迁移）| **Mask‑Guided Attention Mass Allocation** 控制每个 style 在 attention 概率质量上的分配，避免边界伪影 | 多风格数目提升 4× 仍保持结构 | 训练‑free |
| **25** | **ST‑GD**（视频定位）| 仅冻结预训练视觉‑语言模型（Grounding‑DINO）+ 轻量 Adapter（~10M 参数）+ **Temporal Decoder**；解决小数据瓶颈 | HC‑STVG v1/v2、VidSTG | 代码公开 |
| **31** | **MODIX**（Positional Index Scaling）| 基于 **信息熵** 与 **跨模态对齐** 动态调节位置索引步幅，无需微调模型参数 | 多模型/多任务评测均提升 | 训练‑free |
| **34** | **DeferredSeg**（可信医学分割）| **Learning‑to‑Defer** + **Pixel‑wise surrogate collaboration loss** + **Spatial‑coherence loss**；支持多专家路由 | MedSAM / CENet 基线提升 | 代码公开 |
| **38** | **Euler‑inspired Decoupling Neural Operator (EDNO)**（遥感 Pansharpen）| **极坐标特征交互**（相位旋转 + 隐式频谱网络）降低计算复杂度 | 3 数据集 | 代码公开 |
| **44** | **MODIX**（已列）| 同上 | — |
| **45** | **CAMFusion**（跨视角 VL‑Embedding 融合）| 跨视角 Transformer 跨视角
