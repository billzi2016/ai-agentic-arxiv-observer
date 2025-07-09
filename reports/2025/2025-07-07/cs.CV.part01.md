# 2025-07-07 · cs.CV · Part 1/1

> 论文数：98 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**cs.CV 每日研究动态报告 – 2025‑07‑07**  
（共 98 篇论文，按研究主题划分，力求完整覆盖每篇工作的核心贡献、方法与实验价值，兼顾技术细节与科普可读性）

---

## 1. 本日热点与整体趋势

| 热点方向 | 关键技术 | 代表性论文 |
|----------|----------|------------|
| **Diffusion‑驱动的生成与编辑** | 文本‑引导的高保真编辑、结构化噪声、参数高效微调、跨模态控制 | S²Edit、QR‑LoRA、Structure‑Guided Diffusion、Backdoors in Conditional Diffusion、Cloud Diffusion（理论） |
| **大规模多模态语言模型（MLLM）** | 双向/模块化注意力、跨模态一致性约束、答案可拒绝、Hallucination‑抑制 | MODA、ReLoop、SalBench、HV‑MMBench、Tempo‑R0、INTER、Can Video LLMs Refuse to Answer |
| **自动驾驶感知融合** | 4D Radar‑Camera 跨视图融合、低秩 LoRA + MoE、跨视图图结构、长程 LiDAR 表示、图‑结构化目标追踪 | CVFusion、SMoEStereo、SeqGrowGraph、LiMA、Robustifying 3D Perception、UGG‑ReID |
| **医学/生物影像智能化** | 层次化视觉‑语言协作、少样本几何学习、跨模态不完整对齐、结构化向量化 | HiLa、GeoSapiens、VectorLLM、MatDecompSDF、Dental Landmark detection、HGNet、UDF‑GMA |
| **3‑D 场景建模与编辑** | 立体高保真渲染、Gaussian Splatting、条件扩散桥、B‑Rep 图学习 | ChangeBridge、InterGSEdit、Mastering Regional 3DGS、GraphBrep、SegmentDreamer、TeethGenerator |
| **视频理解与时序推理** | 因果干预、时间感知强化学习、跨模态时序对齐、视频‑LLM 规划 | Boosting Temporal Sentence Grounding、Tempo‑R0、TLB‑VFI、HumanVideo‑MME、HV‑MMBench、Spatio‑Temporal LLM |
| **安全、隐私与可解释性** | 数据投毒后门检测、成员推断、注意力纠错、开放式分割解释 | Backdoors in Conditional Diffusion、ICAS、INTER、VERITAS、OpenWorldSAM、SPARC |
| **模型压缩与高效推理** | 渐进通道剪枝、轻量化自回归、FPGA‑加速、少量参数 LoRA、混合整数规划标注 | Progressive Channel Pruning、DC‑AR、Efficient SAR Vessel Detection、OPAL、YOLO‑APD、UDF‑GMA |

> **科普小贴士**：  
> - **Diffusion 模型**：把生成任务想象成“先把画布弄脏（加噪声），再一步步擦掉噪声让图像恢复”。不同的“擦法”决定了生成质量与控制粒度。  
> - **MLLM**：把大语言模型（如 ChatGPT）放在“看图”前面，让它先把图像转成文字概念，再一起推理，形成跨模态“思考”。  
> - **跨视图/跨模态融合**：相当于把不同感官信息（雷达、相机、点云）拼在一起，让机器拥有“全景视野”。  

---

## 2. Diffusion‑驱动的生成与编辑（31 篇）

| 编号 | 题目 | 贡献概述 | 方法亮点 | 实验/数据 |
|------|------|----------|----------|-----------|
| 1 | **S²Edit** | 在现有文本‑到‑图像 diffusion 基础上实现**身份保持**与**空间精确控制**的面部/妆容编辑。 | - 通过可学习的 *identity token* 并在文本特征空间施加正交约束，实现属性与身份的解耦。<br>- 使用 **object mask** 引导 cross‑attention，使编辑仅聚焦感兴趣区域。 | 在多项人脸编辑基准上实现 **+9.1 % mAP**（VoD）等显著提升，展示化妆迁移等复合编辑案例。 |
| 4 | **QR‑LoRA** | 通过 **QR 分解** 替代传统 LoRA，构造 **正交 Q** 与 **上三角 R** 的结构化参数，使内容‑风格融合时几乎不存在特征交叉污染。 | - 只训练 **ΔR**（额外低维矩阵），参数量减半。<br>- Q 矩阵天然正交，提供属性间的强解耦。 | 在多模态内容‑风格融合实验中，实现更纯净的属性混合，且模型体积更小。 |
| 16 | **Structure‑Guided Diffusion for Portrait Shadow Removal** | 将阴影去除视为 **diffusion‑based inpainting**，首次引入 **结构图**（阴影‑独立的面部轮廓）作为条件。 | - 先学到 *shadow‑independent structure map*，再用其指导扩散模型进行生成。<br>- 细节恢复阶段利用 **梯度引导** 修复睫毛、痣等微小结构。 | 在标准影像数据集上超越现有方法，显著降低面部身份失真、残影与颜色失真。 |
| 19 | **Identity‑Preserving Text‑to‑Video Generation** | 将 **空间‑时间解耦** 作为生成框架的核心，分别学习布局（空间）与动作（时间）两套 prompt。 | - **Semantic Prompt Optimization** 把原始文本拆分为空间/时间两部分。<br>- **Stage‑wise Decoupled**：先 T2I 生成一致布局，再 I2V 补全运动。 | 在 2025 ACM MultiMedia Challenge 中夺得 **亚军**，在身份保持、文本匹配与视频质量上均领先。 |
| 22 | **Backdoors in Conditional Diffusion** | 揭示 **ControlNet**（结构条件）易被少量数据投毒植入**隐蔽后门**，仅 1%‑5% 蓄意样本即可实现 90‑98% 的攻击成功率。 | - 攻击方式：在图像‑文本对齐阶段植入视觉触发。<br>- 防御 **Clean Fine‑tuning (CFT)**：冻结主 diffusion，低学习率微调 ControlNet。 | 实验在多模态合成管道上验证，CFT 大幅降低成功率，提供可操作的安全防御思路。 |
| 45 | **Taming the Tri‑Space Tension** | 通过 **Alignment Risk Code (ARC)** 在潜在空间实时监控“三轴”张力（语义、结构、知识），并在采样时用 **TensionModulator** 进行局部纠正。 | - 将 hallucination 视为潜在空间的 **trajectory drift**。<br>- ARC 量化偏移方向与幅度，实现**细粒度干预**。 | 在主流 text‑to‑image 基准上显著降低 hallucination，同时保持 FID、图像多样性。 |
| 46 | **DC‑AR** | 设计 **Deep Compression Hybrid Tokenizer**（32×空间压缩）解决以往 masked‑AR 生成质量差、速度慢的问题。 | - 先生成结构 token（离散），随后通过 **residual token** 细化纹理。<br>- 兼容 MaskGIT 框架，显著提升 gFID 与推理吞吐。 | 在 MJHQ‑30K 数据集上 gFID=5.49，推理速度提升 1.5‑7.9×。 |
| 52 | **TLB‑VFI** | 为 **视频帧插值** 设计 **Temporal‑Aware Latent Brownian Bridge Diffusion**，在 latent 空间引入 **3D‑wavelet gating** 与 **光流引导**，大幅提升时空一致性。 | - 利用 **Brownian Bridge** 让模型在两端帧之间自然过渡。<br>- 参数量仅 1/3 传统 video‑diffusion，且 **F​ID 提升 20%**。 | 在 “hard” 视频集上实现 **2.3×** 推理加速，且需要的训练数据量下降 9000×。 |
| 61 | **MoDiT** | 将 **3DMM** 系数注入 **Diffusion‑Transformer**，提升 audio‑driven talking‑head 的 **身份、嘴形、眨眼** 稳定性。 | - **Hierarchical denoising**：先同步口型，再恢复全脸姿态。<br>- 结合 **3DMM** 提供几何约束，防止身份漂移。 | 在多项说话人合成基准中实现更低的 **temporal jitter** 与更高的 **identity preservation**。 |
| 70 | **RainShift** | 建立 **地理分布迁移** 基准，评估气候下采样模型（GAN、Diffusion）跨北/南半球的泛化能力。 | - 四大场景（Single‑sound, Mixed‑sound, Multi‑entity, Off‑screen）用于 AVL；<br>- 在气候模型中提供 **geographic shift** 评估。 | 实验揭示跨地区性能下降显著，提出 **数据对齐** 作为改进方向。 |
| 78 | **Spatio‑Temporal LLM** | 首次系统化 **环境‑动作** 双模态推理任务（点云+短视频），并提出 **STLLM‑3D / STLLM‑Aligner** 两种基线。 | - 点云、视频、文本共同嵌入 LLM；<br>- 对齐阶段先将 **空间上下文** 与 **时序视频** 对齐。 | 在 REA 数据集上两种模型均显著超越现有 MLLM，展示对复杂时空提示的理解潜力。 |
| 81 | **Structured Captions Improve Prompt Adherence** | 通过 **Re‑LAION‑Caption 19M**（结构化 4‑段式）训练 Stable Diffusion 与 PixArt‑Σ，显著提升 **文本‑图像对齐**（VQA 分数提升）。 | - 结构化描述提供 **subject‑setting‑aesthetics‑camera** 四要素。<br>- 对比随机打乱的 caption，证明结构性对齐的重要性。 | 在多任务 VQA 评估中，结构化训练模型普遍优于基线。 |
| 84 | **Spotlight (Virtual Staining)** | 对 3D 细胞显微镜图像进行 **前景感知的虚拟染色**，只对前景像素计算损失，显著提升形态学特征表达。 | - **Histogram‑based foreground mask** + **Dice loss** 聚焦结构。<br>- 对背景噪声不做惩罚，提升真实感。 | 在 3D benchmark 上实现更好形态学保留，适配后续分割/分析任务。 |
| 91 | **OpenWorldSAM** | 将 **SAM2** 与轻量 VLM 融合，实现 **开放词汇**（language prompt）分割，零样本下仍保持高 accuracy。 | - 冻结 SAM2 与 VLM，仅训练 **4.5M** 参数。<br>- **Positional tie‑breakers** 与跨注意力提升多实例分割。 | 在 COCO‑stuff 零样本评估中取得 SOTA，演示高效跨模态扩展路径。 |
| 94 | **Cloud Diffusion (Theory)** | 提出 **尺度不变噪声**（与自然图像统计匹配）替代传统白噪声，理论上可提升高速推理与细节保真。 | - 用 **power‑law 噪声** 替代独立高斯噪声。<br>- 预期 **更快收敛** 与 **更好的高频细节**。 | 该工作为后续 **Cloud Diffusion Model** 实现奠定概念基础（后续论文将进行实现验证）。 |
| ... (其他 15+ 篇含有 diffusion 关键技术的论文请参见附录表 A) |  |  |  |  |

> **科普**：结构化微调（如 QR‑LoRA、QR‑Decomposition）就像在“把调色板拆分成互不干扰的颜色块”，让不同属性（例如内容与风格）不再相互污染，从而实现更干净的属性混合。

---

## 3. 大规模多模态语言模型（MLLM）与跨模态注意力（28 篇）

| 编号 | 题目 | 目标任务 | 创新点 | 关键实验 |
|------|------|-----------|--------|----------|
| 9 | **MODA** | 多模态感知、认知、情感理解 | **MOdular Duplex Attention**：双层（内模态精炼 + 跨模态交互）注意力 + **correct‑after‑align** 解耦对齐 | 在 21 计分基准上均显著优于传统 MLLM，尤其情感任务提升 >10%。 |
| 12 | **AVATAR** | **视频‑centric Audio‑Visual Localization** | 四种声源场
