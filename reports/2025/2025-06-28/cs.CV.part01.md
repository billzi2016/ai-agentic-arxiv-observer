# 2025-06-28 · cs.CV · Part 1/1

> 论文数：49 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**cs.CV – 2025‑06‑28 研究动态报告**  
（共 49 篇论文，按照主题划分并逐篇概括核心贡献、技术要点、实验设置与应用场景，随后给出总体趋势与后续关注点）

---

## Ⅰ. 关键研究热点概览

| 热点方向 | 代表性论文 | 研究动机 | 技术创新 | 实验/数据 | 潜在影响 |
|---|---|---|---|---|---|
| **轻量化盲超分辨率** | LightBSR【1】 | 盲 SR 需要对未知降解进行表征，现有方法在表征可区分性上投入不足，导致模型臃肿 | ① 对比学习‑降解先验约束提升 **IDR（隐式降解表示）** 的判别性 ② 知识蒸馏 + 特征对齐把教师的降解知识迁移到轻量学生网络 | 对多种盲 SR 基准（包括噪声、复杂降解）进行大规模实验，展示在参数/计算量极小的情况下仍保持 “优秀” PSNR/SSIM | 为移动端、嵌入式视觉提供可部署的盲 SR 方案 |
| **长序列视频超分辨率** | VSRM【9】 | CNN 局部感受野受限、Transformer 二次复杂度阻碍对长视频的高效建模 | 引入 **Mamba**（线性时序建模）并设计 **Spatial‑to‑Temporal / Temporal‑to‑Spatial Mamba** 模块；用 **Deformable Cross‑Mamba Alignment** 改进帧间对齐；提出 **Frequency Charbonnier‑like loss** 保持高频细节 | 在多个公开 VSR 基准（如 REDS、Vimeo‑90K）上创下 SOTA，特别在长序列上保持线性计算 | 为实时视频增强、AR/VR 流媒体提供可伸缩模型 |
| **可控金属透镜摄影** | Degradation‑Modeled Multipath Diffusion【7】 | 金属透镜提供极致轻薄，但光学退化复杂且难以精确校准，现有恢复方法易产生幻觉 | 使用 **正 / 中性 / 负 Prompt** 三路 Diffusion 控制高频细节、结构保真与退化抑制；加入 **pseudo data augmentation** 与 **SVDA（空间变异退化感知注意力）**；实现 **可调 Decoder** 进行 fidelity‑perceptual 权衡；构建 **MetaCamera** 实体验证平台 | 在真实金属透镜数据上显著超越现有 SOTA，兼顾细节锐度与视觉自然度 | 为微型摄像头、可穿戴成像系统提供端到端软硬件方案 |
| **多模态医学图像融合与恢复** | UniFuse【5】 | 传统医学图像融合假设高质量、像素对齐；真实临床常出现噪声、错位，导致融合失效 | ① **Degradation‑aware Prompt Learning** 将退化信息注入融合网络 ② **Omni Unified Feature Representation** 采用 **Spatial Mamba** 编码多方向特征并缓解模态差异 ③ **Universal Feature Restoration & Fusion** 基于 **LoRA**（ALSN）实现恢复‑融合一体化 | 在多个医学多模态数据集（如 CT‑MRI、PET‑CT）上实现“一站式”恢复+融合，显著优于两阶段 Baseline | 为临床跨模态诊断、手术导航提供鲁棒的全流程工具 |
| **点云几何‑属性联合上采样** | JGAU【6】 | 大规模彩色点云需同步提升几何密度与属性真实感，现有仅几何或属性单独上采样 | (1) 发布 **SYSU‑PCUD** 大规模彩色点云上采样数据集 (121 条、6 类、4 采样率)  <br> (2) **Geometry Up‑sampling Network** + **Attribute Up‑sampling Network**；属性网络利用已上采样几何进行邻域相关建模 <br> (3) 两种粗上采样策略 **GDWAI** 与 **DLAI** + **Attribute Enhancement Module** 细化属性 | 在 4×、8×、12×、16× 四个倍率上 PSNR 分别达 33.9/32.1/31.1/30.4 dB，较 SOTA 提升 2.1‑2.5 dB | 为城市建模、数字孪生、VR/AR 提供高质量彩色点云 |
| **3D 场景扩展与重建** | RGE‑GS【12】 | 单次行车片段扫描不完整，需要在模拟器中生成完整道路结构；直接用 Diffusion 生成会累积物理不一致 | 引入 **Reward Network** 预筛选 Diffusion 输出的“可信模式”，只保留一致性高的区域 <br> 采用 **Differentiated Gaussian‑Splatting 训练策略** 按 scene‑convergence 动态调整高斯优化步长 | 在公开驾驶数据集上实现 SOTA 重建质量，代码即将开源 | 为自动驾驶仿真、强化学习提供更真实、可扩展的 3D 场景 |
| **点云压缩与质量评估综述** | Point Cloud Compression and Objective Quality Assessment: A Survey【32】 | 3D 点云数据激增，压缩与感知质量评估仍缺系统性指引 | 全面梳理 **手工‑与学习‑基** 的压缩算法、**PC‑QA** 指标；提供大规模基准对比、优缺点分析；指出 **混合压缩、特征提取** 为未来方向 | 综述中列出 30+ 方法、30+ 数据集，形成实用选型矩阵 | 为研发者、工业落地提供路线图 |
| **多视角 3D 场景理解（开放词汇）** | MVOV3D【17】 | 2D 多视角特征融合在 3D 开放词汇语义分割中受噪声限制，现有 3D‑only 方式训练成本高且概念覆盖不足 | 采用 **CLIP** 区域级图像特征 + 文本特征，结合 **3D 几何先验** 对多视角特征进行噪声抑制，**无训练** 直接提升 3D 语义分割 | 在 ScanNet200、Matterport160 上分别突破 14.7% / 16.2% mIoU，显著领先已训练的 3D 网络 | 为机器人导航、AR 场景检索提供轻量、开放词汇的 3D 语义感知 |
| **概念擦除与可控生成** | Concept Pinpoint Eraser (CPE)【14】 | 需要在扩散模型中删除不当概念（商标、名人）同时保持其它概念多样性，现有线性微调难以兼顾 | 在 **Cross‑Attention** 加入 **非线性 Residual Attention Gate (ResAG)**，配合 **Attention Anchoring Loss** 防止遗忘；采用 **对抗式迭代训练** 同时优化 **可学习文本嵌入** | 在名人、艺术风格、显式内容的擦除实验中显著优于前沿方法，且对攻击 Prompt 更具鲁棒性 | 为生成式 AI 合规、版权保护提供可解释、稳健的技术路径 |
| **VLM 可靠性与校准** | TCA (Prompting without Panic)【18】 | Test‑time Prompt Tuning（TPT）提升准确率但破坏置信度校准，导致安全敏感场景不可用 | 使用大语言模型（LLM）提供 **属性先验** 进行 Prompt 初始化；引入 **类内距离收敛 / 类间距离扩张** 正则化；在 CLIP 系列上 15 个数据集验证 | ECE 降至 4.11（对比原始 TPT 11.7），保持或提升 Top‑1 Accuracy；代码公开 | 为 VLM 在自动驾驶、医疗等高安全需求场景的在线自适应提供校准保障 |
| **概念‑驱动深度伪造及检测** | PhonemeFake【10】 | 现有 DeepFake 数据集缺乏真实攻击场景，导致检测模型高估性能 | 通过 **语言推理** 对关键语音段落进行 **Segmental Manipulation**，显著降低人类感知度 42% 与基准准确率 94% | 发布 PF 数据集并开源 **双层检测模型**，在 3 大公开 DF 数据集上 EER 降 91%，推理速度提升至 90% | 为音视频伪造防御提供更真实的攻击基准及高效检测方案 |
| **可解释模型互相调节** | CBM‑HNMU【13】 | 黑箱模型可解释性弱，缺少在全局层面进行概念干预的手段 | 采用 **Concept Bottleneck Model** 近似黑箱推理，自动发现 **有害概念** 并通过 **梯度全局贡献** 删除/替换；经改进的 CBM 再 **Distill** 回黑箱提升准确性 | 在 Flower‑102、CIFAR‑10/100、FGVC‑Aircraft、CUB‑200 上提升最高 2.64% 准确率，整体 1.03% 平均提升 | 为 AI 可信交互、模型审计提供可干预、双向提升的框架 |
| **机器人操作模拟 & 视频编辑** | RoboPearls【8】 | 实际演示数据昂贵、Sim‑to‑Real 差距大；需要高保真、可编辑的仿真环境 | 基于 **3D Gaussian Splatting** 将演示视频转为视角一致、光照真实的 3D 场景；提供 **Incremental Semantic Distillation**、**3D‑NNFM Loss** 实现对象编辑；集成 **LLM** 进行指令解析与自动化场景生成；配合 **VLM** 进行学习问题分析形成闭环 | 在 RLBench、COLOSSEUM、Ego4D、Open X‑Embodiment 与真实机器人上验证，模拟质量显著提升 | 为通用机器人政策学习、跨域仿真提供可编辑、低成本的高保真平台 |
| **训练‑免费视频编辑** | STR‑Match【26】 | 现有 T2V 编辑受限于时空一致性，需大量领域特定训练 | 引入 **Spatio‑Temporal Relevance (STR) Score**，利用 2D 空间注意力 + 1D 时间模块捕捉相邻帧像素关联，嵌入 **latent mask‑guided优化** 中实现 **Training‑Free** 编辑 | 对比 SOTA 在大幅度域转变、保持关键视觉属性上均取得更好质量与时序连贯性 | 为快速视频内容创作、广告生成提供即插即用的编辑框架 |
| **弱监督工业缺陷分割** | Region‑Aware CAM【25】 | 传统 CAM 低分辨率、细节缺失，导致工业缺陷定位不精细 | 1) **Filtering‑Guided Backpropagation (FGBP)** 过滤梯度幅度提升目标区域感知；2) **Region‑Aware Weighted Module** 增强空间精度；3) **Pseudo‑Label 训练** 循环迭代提升分割 | 在工业缺陷数据集上显著超越基线，兼顾标注成本低与高分辨率输出 | 为智能工厂、自动质检提供可解释、标注友好的缺陷定位方案 |
| **跨模态检索+局部分割** | MaTIR【24】 | 传统 Text‑to‑Image Retrieval 只返回全图，缺乏局部定位； RES 计算成本高不适用于大库 | 两阶段：① 使用 **SAM‑2** 生成对象掩码并用 **Alpha‑CLIP** 提取区域嵌入实现高效检索；② 用 **Multimodal LLM** 对检索结果进行二次排序并生成目标框，与掩码匹配 | 在 COCO、D³ 数据集上检索准确率与分割质量双提升 | 为电商、版权监控、安防等需要 **检索+定位** 的场景提供统一框架 |
| **可解释/安全 VLM 攻击** | CroPA Reproducibility【41】 | Cross‑Prompt Attack 已被证明在 VLM 上高迁移，但缺乏系统复现与改进 | 1) **初始化策略** 改进 ASR；2) **跨图像通用扰动** 学习；3) 目标 **视觉 Encoder Attention** 的新 loss；在 Flamingo、BLIP‑2、InstructBLIP、LLaVA 上验证提升 | 改进后攻击成功率进一步提升，验证了 VLM 安全漏洞的普遍性 | 为 VLM 防御、鲁棒性评估提供最新基准 |
| **大规模点云去噪** | DMD‑Net【23】 | Mesh 噪声多样且传统滤波难以保留细节 | 双流 **Primal‑Dual Graph ConvNet** + **Feature‑Guided Transformer**：① 特征提取器为 transformer 提供局部特征引导；② Primal‑Dual 融合块实现信息互通；③ Denoiser 对中间表征进行细化 | 在大规模 3D 物体数据集上对比 SOTA 获得竞争甚至更佳结果，且在极端噪声下仍保持鲁棒 | 为数字内容制作、AR/VR 建模、工业逆向工程提供高质量网格恢复 |
| **多模态生成及推理** | ActAlign【39】 | 零样本细粒度动作分类缺少时间建模，现有 CLIP 只处理单帧 | 使用 **LLM** 生成动作子序列描述，利用 **Dynamic Time Warping** 在 CLIP 的共享嵌入空间对视频帧序列对齐，无需任何微调 | 在 ActionAtlas 上达 30.5% 准确率，显著优于大模型且参数 8×更少 | 展示语言结构先验 + 经典序列对齐可实现高度开放的细粒度视频理解 |
| **跨模态检索，隐私/防伪** | Peccavi【38】 | 视觉改写攻击可彻底去除隐形水印，危及法律合规 | 将水印嵌入 **Non‑Melting Points (NMPs)**——金属干扰不改变的核心
