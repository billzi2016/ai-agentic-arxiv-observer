# 2025-11-15 · cs.CV · Part 1/1

> 论文数：82 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑11‑15 cs.CV 每日研究动态报告  

**全文概览**  
本日共收录 82 篇 **Computer Vision (cs.CV)** 方向的 arXiv 预印本。结合摘要内容，本文按 **研究热点 → 代表性工作 → 方法创新 → 趋势与潜在影响** 四层结构进行系统化梳理，力求让非专业读者也能捕捉到核心技术要点与学术价值。

---

## 1. 热点方向概览  

| 序号 | 主题 | 涉及篇数（≈） | 关键技术关键词 |
|------|------|----------------|----------------|
| 1 | **多模态生成 / 文本‑图像/视频编辑** | 12 | 反射式强化学习 (Image‑POSER)、Mask‑based 生成 (KA‑MIG、FIA‑Edit)、混合离散‑连续 AR (MixAR、MoS)、高效扩散加速 (PipeDiT、D³ToM、Ada‑BOV) |
| 2 | **视觉‑语言模型（VLM）在医学/专业领域的迁移** | 11 | 少样本微调 (Renal Pathology)、语义层次建模 (FaNe、LIHE、LLM‑based VLM 对抗幻觉)、跨模态检索 (UniABG、MAVIS) |
| 3 | **高精度分割与 3D 重建** | 15 | 注意力‑U‑Net (Petroglyph)、Coarse‑to‑Fine 细粒度分割 (LithoSeg)、全景/多相机车道分析 (Road‑Safety, RadarMP)、稀疏/稀疏神经网络 (SpikeNM、SpikeNM、OmniSparse) |
| 4 | **对抗鲁棒性 & 隐私安全** | 3 | 参数动态优化的 Transfer Attack (DPO)、模型逆向攻击针对深度哈希 (DHMI) |
| 5 | **持续学习 / Prompt‑Tuning** | 3 | Hierarchical Layer‑Grouped Prompt (Continual), 任务特定 Prompt 与 LLM (OAD‑Promoter) |
| 6 | **自监督/知识蒸馏 & 轻量化部署** | 5 | Null‑Space Diffusion Distillation (NSDD)、轻量化 SNN 运行时 (SNN‑Runtime)、量化‑Prompt (KA‑MIG) |
| 7 | **自动驾驶感知（LiDAR、雷达、相机）校准与感知** | 6 | 多模态外参标定 (One‑target), RadarMP 运动感知, LiDAR‑GS++, 基于频率的去伪影 (FreRec) |
| 8 | **新基准与评价体系** | 6 | VL‑SurgPT (手术点跟踪), CrossVid (跨视频推理), MAVIS (多模态源归属), ZoomEarth (UHR 遥感主动感知), XAIGID‑RewardBench (生成图像检测解释) |
| 9 | **跨模态稀疏注意 & 长视频 MLLM** | 4 | OmniSparse、FastReasonSeg、D³ToM、DT‑R1 (数字孪生 RL) |

> **总体趋势**：① **“跨模态+大模型”** 成为主流，尤其是将 **自监督视觉 transformer**（如 DINOv3、CLIP）与 **语言模型** 结合，用 **少量标注** 或 **无监督** 方式在医学、遥感、自动驾驶等高价值垂直领域实现 **可解释、鲁棒** 的 AI 系统。② **效率** 与 **硬件适配**（SNN、稀疏注意、模型蒸馏）持续受到关注，推动从 **GPU/服务器** 向 **边缘/嵌入式** 迁移。③ **安全/隐私**（对抗攻击、模型逆向）与 **评价基准**（跨视图、跨视频、源归属）同步发展，为 **真实部署** 铺路。

---

## 2. 代表性工作细分

下面按主题分别列出每篇论文的 **核心贡献、方法亮点、实验场景/数据集、主要评测结果**。  
（为保持信息密度，所有专有名词均保留原英文）

### 2.1 多模态生成与编辑

| # | 论文 | 核心贡献 | 方法要点 | 任务/数据集 | 关键结果 |
|---|------|----------|----------|-------------|----------|
| 1 | **Image‑POSER** | 首个 **反射式强化学习 (Reflective RL)** 框架，实现 **长文本指令的多专家图像生成与编辑**。 | (i) 维护一个 **预训练文本‑图像 / 图‑图 expert registry**； (ii) 将生成过程抽象为 **Markov Decision Process**，通过 **动态任务拆解** 生成子任务； (iii) 采用 **vision‑language model critic** 为每一步提供结构化反馈。 | 长文本Prompt（创意工作流）、行业基准（Imagenet‑Val、COCO‑GPT‑4），以及自建 “长提示” 数据集。 | 在 **对齐度、逼真度、审美** 三项指标上显著超越最前沿单模型 (如 DALL·E‑3、StableDiffusion‑XL)；人类偏好实验 **>70%** 选 Image‑POSER。 |
| 14 | **KA‑MIG** | 引入 **知识增强的 token 级语义依赖图**（共现、语义相似、位置不兼容）提升 **Masked Image Generation** 的语义一致性。 | - 构建三类 **Token Knowledge Graphs**； - **Graph‑aware Encoder** 对 token/position 编码； - **轻量融合** 将增强表示注入现有 MIG（如 MaskGIT）。 | ImageNet‑Class 条件生成 | Dice‑Score 相当于 **+1.8%** 召回提升；在 **类条件** 生成质量上 PSNR 提升 0.4dB。 |
| 43 | **FIA‑Edit** | 首个 **频域交互注意 (Frequency‑Interactive Attention)** 的 **无逆向 (inversion‑free) 文本引导编辑**，兼顾 **背景保真** 与 **编辑精准度**。 | - **FRI** 在自注意力中让源/目标特征在不同频段交互； - **FIJ** 将源图像的 Q/K/V 与文本嵌入直接注入目标分支的 cross‑attention； - 采用 **6 s/512×512** 的实时推理。 | 多场景编辑基准（COCO‑Edit、CelebA‑Edit）及 **医学手术图像出血** 生成实验 | 与最新扩散编辑模型（如 Prompt2Prompt）相比 **FID 降低 15%**、背景 SSIM 提升 **+0.07**；医学场景中 **分类准确率提升 6%**。 |
| 46 | **MixAR** | **离散‑连续混合** 的自回归图像生成框架，将离散 token 作为 **先验** 引导 **连续潜空间 AR**。 | - 三种混合策略： **DC‑SA** (自注意力)、**DC‑CA** (交叉注意力)、**DC‑Mix** (用离散 token 替换同质 mask)。<br>- **TI‑Mix** 对齐训练‑推理分布。 | ImageNet‑256，Flickr30k，使用 **VQ‑GAN** 码本 | **DC‑Mix** 在 256×256 上实现 **PSNR +0.8dB**、FID **-6%**，且推理比纯离散 AR 快 **1.4×**。 |
| 54 | **MoS (Mixture of States)** | 全新 **token‑level router** 在多模态 diffusion 中实现 **稀疏、状态‑驱动交互**，显著降低参数需求。 | - **Token‑wise router** 在每个 denoising 步稀疏挑选 **Top‑k** 隐状态； - ε‑greedy 训练策略； - 只需 **3‑5B** 参数即可匹配 **4×** 更大模型。 | Text‑to‑Image (MS‑COCO) 与 Text‑guided Editing (StableDiffusion 数据) | 在 **FID** 上比同规模基线 **下降 12%**，且推理时间 **≈0.7×**。 |
| 21 | **PipeDiT** | **任务流水线 + 模型解耦** 的 **视频扩散 Transformer** 加速方案。 | (i) **PipeSP**：在多 GPU 上实现 **Sequence Parallelism**，将潜空间生成与跨 GPU 通信流水化； (ii) **DeDiVAE** 将 Diffusion 与 VAE 解耦； (iii) **Attention Co‑processing (Aco)** 进一步压缩显存。 | OpenSora‑Plan、HunYuanVideo，分辨率 720p‑1080p，时步 30‑50 | 在常用配置下 **1.06‑4.02×** 加速，显存占用降低 **≈30%**，生成质量几乎无损（PSNR 差 <0.1dB）。 |
| 32 | **Adaptive Begin‑of‑Video Tokens (Ada‑BOV)** | 为 **自回归视频 Diffusion** 引入 **可学习的 BOV 嵌入**，在 **流式去噪** 中吸收已生成帧信息，减轻误差累积。 | - BOV 通过 **Adaptive‑Layer‑Norm‑like 调制** 融入前序干净帧； - 引入 **细粒度 refinement** 与 **噪声‑增强 schedule**。 | 长视频生成（VoxCeleb‑2、UCF‑101） | 在 **Temporal Consistency (TC)** 指标提升 **+12%**；视觉质量（LPIPS）降 **0.02**，并保持 **2‑3 FPS** 实时流式。 |
| 64 | **D³ToM** | **Decider‑guided 动态 Token Merging** 加速 **Diffusion‑based MLLM**（多模态大语言模型）的推理。 | - 在每个 denoising 步使用 **Decider Tokens** 构建重要性图； - **保留显著 token**，其余基于相似度 **聚合合并**； - 合并比例随去噪步自适应递减。 | 合成图文/视频任务（MM‑Chat、LLaVA‑1.5） | 计算量削减 **≈45%**，视觉/语言生成指标（BLEU、FID）保持 **<1%** 下降。 |
| 10 | **Null‑Space Diffusion Distillation (NSDD)** | **单遍学生网络** 通过 **空域‑扩散蒸馏** 直接从测量到 **光学‑真实** 的透镜无镜成像。 | - 将 **range‑space 强制** 与 **null‑space diffusion‑prior** 分离； - 学生网络在一次前向 **复制** 中完成 **DDNM+** 的空域更新。 | Lensless‑FFHQ、PhlatCam 公开数据集 | 运行时间仅 **≈0.5×** DDNM+，LPIPS 接近 **第二名**（仅次于老师），显存占用 **≈30%**。 |
| 31 | **DGCF (DINOv3‑Guided Cross Fusion)** | 首次使用 **冻结的 DINOv3 Transformer** 引导 **CT** 生成（MRI→CT、CBCT→CT）跨模态医学图像翻译。 | - **Cross‑fusion** 将全局 DINOv3 表征与 CNN 编码器的局部特征层层融合； - **ML‑DINOv3 感知损失** 在特征空间上对齐语义。 | SynthRAD2023 骨盆数据 | **MS‑SSIM**、**PSNR**、以及基于分割的指标均刷新 **+3‑5%**，是首个在医学翻译中使用 DINOv3 的工作。 |
| 23 | **DCA‑LUT** | 首个 **深度学习 + 5D Look‑Up Table** 端到端的 **紫色边缘去除 (Purple Fringing)** 方法。 | - **CA‑CT** 学习图像自适应坐标变换，分离紫边通道； - **5D LUT** 完成非线性颜色映射。 | 合成 PF‑Synth + Real‑world 相机数据 | 相比传统硬件校正 **PSNR 提升 2.1dB**，视觉上去除紫边几乎无残留。 |
| 56 | **Spectral Representation Filtering (SRF)** | **后处理、零成本** 的 **VLM 幻觉抑制** 手段，通过 **特征协方差谱** 过滤低秩幻觉模式。 | - 对 **真实 vs 幻觉** caption 差异进行 **特征差异协方差** 分解； - 在深层前馈层加入 **软谱过滤**。 | LLaVA‑1.5、MiniGPT‑4、mPLUG‑Owl2 在 COCO‑Caption、POPE‑VQA 上 | 幻觉率 **下降 26%‑32%**，而 **BLEU/ROUGE** 基本保持不变。 |

> **技术共性
