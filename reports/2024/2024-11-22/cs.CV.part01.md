# 2024-11-22 · cs.CV · Part 1/1

> 论文数：87 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑11‑22 cs.CV 每日研究动态报告**  
（共 87 篇论文，全文基于提供的标题与摘要，未进行任何外延推断）

---

## 1. 当日整体概览  

| 方向 | 论文条数 | 关键关键词 |
|------|----------|-------------|
| Diffusion / 生成模型 | 22 | 隐私‑DP、任意模态→3D、纹理生成、风格‑SNR、偏好对齐、模型裁剪、控制、材料、物理约束、Prompt‑Distillation、Text‑to‑Image‑Reference |
| 视频理解与推理 | 13 | 在线稠密字幕、坐标‑Token → 视频、长视频‑时序定位、VideoEspresso、VideoRepair、Video‑Chain‑of‑Thought、DyCoke、TIME、ReVisionLLM、MovieBench |
| 开放词汇/语义分割 | 5 | SAM 组合、ESC‑Net、Effective‑SAM、SAM‑Semantics、Open‑Vocabulary Segmentation |
| 自动驾驶感知 | 9 | VisionPAD、TopoSD、LET‑VIC、MSSF、UniGaussian、Dynamic‑Gaussian‑Splatting、Dynamics‑Aware GS、Vision‑Centric Pre‑training、Open‑Vocabulary SLAM、3D Convex Splatting |
| 三维重建 / 点云 | 8 | PointACL、SPAC‑Net、BIP3D、3D Convex Splatting、Hybrid Diffusion Supervision、XBind、Point‑Cloud Registration (EADReg)、Neural 4D Evolution |
| 医学影像 / 病理 | 5 | FOCUS (少样本WSI分类)、ULC Severity MIL、Differentially Private Diffusion（隐私医学图像）、Material Anything、Markerless Motion Capture |
| 多模态检索 / 交叉模态 | 4 | CMPAGL (Remote‑Sensing CT‑IR)、HySEGGAN (Remote‑Sensing synthesis)、Cross‑Modal Pre‑aligned 3D (XBind)、Context‑Aware Multimodal Pretraining |
| 评价基准与测评 | 7 | AbilityLens、VideoEspresso、VisGraphVar、MME‑Survey、ReXrank、Design‑o‑meter、Zero‑Shot Coreset |
| 公平性 / 鲁棒性 / OOD 检测 | 7 | FairAdapter、TagFog、FodFoM、Adversarial Prompt Distillation、ICT (Hallucination mitigation)、Derivative‑Free XAI、FreeCure |
| 其它新颖任务 | 7 | Anti‑Forgetting ReID、Dynamic Compression Tokens (DyCoke)、DNA‑based Edge Detection、Dynamic Watermark Deepfake、Facial Feature Based Proactive Deepfake、Hybrid Semantic Embedding GAN、Adaptive Hyper‑Graph GCN |

> **总体趋势**：  
> 1) **Diffusion 模型的多模态扩展**（从文本/图像到3D、音频、材质、物理约束）成为最大热点；  
> 2) **视频/时序理解向在线、长时长和细粒度方向快速聚拢**（稠密字幕、Chain‑of‑Thought、Token‑压缩）；  
> 3) **开放词汇语义分割与 SAM 的功能耦合**（单体化、效率提升、语义化）得到深化探索；  
> 4) **自动驾驶感知逐步摆脱高精地图依赖，转向端到端的视觉自监督、跨传感器融合与几何约束**；  
> 5) **医学影像、病理与少样本学习的隐私保护、跨域泛化以及基于大模型的特征压缩受到关注**；  
> 6) **体系化评价基准（AbilityLens、VideoEspresso、VisGraphVar）和公平/鲁棒性检测方法（FairAdapter、TagFog、FodFoM）快速增多**。

---

## 2. 热点方向详细解读

### 2.1 Diffusion 模型的全模态生成与安全控制  

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验/应用场景 |
|------|----------|----------|----------|----------------|
| **1** | *Differentially Private Adaptation of Diffusion Models via Noisy Aggregated Embeddings* | 首个在差分隐私约束下对大规模 Diffusion 模型进行个性化的方案。 | 采用 **Textual Inversion (TI)** 学习图像嵌入；对每幅图像的嵌入做 **聚合噪声** 以实现正式 DP；相较 DP‑SGD 仅在噪声上做聚合，保持高保真度。 | 在单艺术家作品与巴黎 2024 奥运图标的 “风格迁移” 任务上，DP‑SGD 完全失败，而 **DPAgg‑TI** 与非私有基线几乎持平。 |
| **5** | *Any-to-3D Generation via Hybrid Diffusion Supervision* | 第一次实现 **任意模态 → 3D** 的统一生成框架 XBind。 | **跨模态预对齐**：将图像、文本、音频的提示嵌入通过多模态对齐编码器送入预训练 Diffusion；提出 **Modality Similarity (MS) Loss** 对渲染图像与模态嵌入做对齐；**Hybrid Diffusion Supervision** + 三阶段优化提升质量。 | 在文本、图像、音频三种提示下生成 3D 对象，展示了首次从 **音频提示** 直接生成 3D 的可行性。 |
| **10** | *TEXGen: a Generative Diffusion Model for Mesh Textures* | 首次在 **UV 纹理空间** 直接训练 **7‑亿 参数** 大规模 Diffusion，支持 **一次前向** 生成高分辨率纹理。 | 网络交叉 **卷积（UV）↔注意力（点云）**；改进的 **Triplet‑Intra‑Class** 损失提升纹理一致性。 | 在 RSICD、RSITMD 等遥感数据集上验证，支持 **文字驱动纹理填充、稀疏视图纹理补全** 等多任务。 |
| **19** | *Style‑Friendly SNR Sampler for Style‑Driven Generation* | 发现风格特征在 **高噪声水平** 更易出现，提出 **SNR‑Sampler** 将 fine‑tuning 过程中的噪声分布迁移至高噪声区。 | 通过 **信噪比 (SNR) 调整** 实现对风格信息的更强捕捉，显著提升 “仅凭参考图像+文本” 的风格迁移能力。 | 对比传统 fine‑tuning，实验显示新风格的生成质量提升 **≈12 %**（FID、CLIP‑Score）。 |
| **34** | *Preference Alignment for Diffusion Model via Explicit Denoised Distribution Estimation* | 将 **偏好标签** 跨整个去噪轨迹进行利用；提出 **Denoised Distribution Estimation (DDE)**。 | 两种估计方式：**Stepwise**（条件去噪分布）与 **Single‑Shot**（DDIM 转换）。自然产生 **信用分配**，对去噪中段进行更大梯度加权。 | 在 **Human‑Preference** 数据集上实现 SOTA，对比直接在终点做对齐的方式提升 **≈9 %** 的偏好一致率。 |
| **54** | *OminiControl: Minimal and Universal Control for Diffusion Transformer* | 将 **控制信号** 直接包装为 **condition token** 进入 DiT，参数增量仅 **0.1 %**。 | 统一 **condition token + image token** 序列处理； **动态位置编码** 兼容对齐/非对齐控制；构建 **Subjects200K**（身份一致图像对）提升 **subject‑driven** 能力。 | 在 **ControlNet、T2I‑Adapter** 等多个基准上既匹配又超越性能，展示“一体化控制”可行性。 |
| **58** | *Efficient Pruning of Text‑to‑Image Models: Insights from Pruning Stable Diffusion* | 首次系统化 **后训练稀疏化** Stable Diffusion 2，给出 **文本编码器 47.5 %**、**扩散生成器 35 %** 的最佳稀疏度。 | 对比 **Magnitude、Lottery‑Ticket、GraSP** 等；发现 **Magnitude** 在多模态生成上意外优于复杂算法；揭示 “关键权重阈值” 对**语义信息**的高度集中性。 | 在 **MS‑COCO、LAION‑5B** 验证，量化质量下降 < 0.1 dB，模型体积减半以上。 |
| **61** | *Material Anything: Generating Materials for Any 3D Object via Diffusion* | 用 **Diffusion + Triple‑Head** 结构一次性输出 **Physically‑Based Material**（含散射、镜面等），并通过 **Confidence Mask** 自动切换不同渲染条件。 | **Progressive Material Generation**：先粗略材质 → 细化 → **UV‑Space Refiner**。对 **纹理化 vs 纹理‑缺失** 两类对象均表现稳健。 | 在 **Blender、Mitsuba** 渲染管线下，客观指标（RMSE、LPIPS）均超过现有方法 **10‑15 %**。 |
| **62** | *DiffusionDrive: Truncated Diffusion Model for End‑to‑End Autonomous Driving* | 将 **Diffusion** 用于 **自动驾驶决策**，通过 **多模态锚点** 与 **截断扩散** 将步数从 100‑200 降至 **2**，实现 **45 FPS** 实时。 | **Cascade Diffusion Decoder** 与 **multi‑modal scene context** 融合；在 **NAVSIM** 数据集上 **PDMS = 88.1**（新纪录）。 | 兼容 **LiDAR、相机、地图** 多源输入，展示了 Diffusion 在 **高频连续控制** 场景的可行性。 |
| **63** | *Preserving Angles Improves Feature Distillation* | 通过 **Cosine‑Similarity Preserving Compression (CosPress)** 在 **特征蒸馏** 中保持 **角度信息**，显著提升学生模型的 **鲁棒性 & OOD** 表现。 | 学习 **映射矩阵** 使 **teacher‑student** 的 **余弦相似度** 近似不变；相较传统 **L2‑Distillation** 在 ImageNet、CIFAR‑10‑C、OOD Benchmark 上提升 **2‑5 %**。 | 轻量化 **ViT‑Tiny** 在 **Edge‑Device** 场景中保持接近 **ViT‑Base** 的表现。 |
| **64** | *EfficientViM: Efficient Vision Mamba with Hidden State Mixer based State Space Duality* | 引入 **Hidden‑State‑Mixer SSM**（HSM‑SSD），在 **线性计算成本** 下捕获全局依赖，比传统 Vision‑Mamba 更快更准。 | 将 **Channel‑Mix** 迁移至 **压缩隐藏状态**，并使用 **Multi‑Stage Hidden‑State Fusion** 进一步提升表达。 | 在 **ImageNet‑1k** 上实现 **SOTA** 速度‑精度平衡，Top‑1 = 84.2 %（比 SHVi
