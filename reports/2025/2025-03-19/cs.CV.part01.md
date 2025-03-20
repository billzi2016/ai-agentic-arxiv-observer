# 2025-03-19 · cs.CV · Part 1/1

> 论文数：121 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑03‑19 cs.CV 每日研究动态报告  

**全文基于 121 篇论文的标题与摘要撰写，严格遵循原文信息，不做任何未出现的推断。**  

---

## 一、热点方向概览  

| 方向 | 关键技术/概念 | 代表性论文（编号） |
|------|---------------|-------------------|
| **兼容检索与特征对齐** | Backward‑Compatible Learning、原型扰动 | ①、② |
| **扩散模型在视觉生成/恢复中的创新** | Diffusion Prior、Score Distillation Sampling、单步/多步蒸馏、光学流/视频恢复 | ②、③、④、⑤、⑥、⑦、⑧、⑨、⑩、⑪、⑬、⑭、⑮、⑯、⑰、⑱、⑲、⑳、㉑、㉒、㉓、㉔、㉕、㉖、㉗、㉘ |
| **大规模多模态语言‑视觉模型（LVLM/MLLM）** | 深度伪造检测、合成图像解释、跨模态对齐、无监督评估、数感/算术能力 | ⑤、⑥、⑬、⑭、⑮、⑯、⑰、⑱、⑲、㉁、㉂、㉃ |
| **3D 场景/形状表征** | 多尺度超图、Polycuboid、NeRF‑BARF、Dynamic Textures、点云分割、3D 目标检测 | ⑧、⑯、⑱、㉎、㉏、㉐、㉑、㉒、㉓、㉔ |
| **时空感知与视频理解** | 场景流估计、连续 OOD 检测、视频自监督、运动生成、细粒度动作识别 | ③、④、⑦、⑨、⽰①、⽰②、⽰③、⽰④ |
| **医疗/临床视觉** | 大规模皮肤数据集、医学视频分割、医学图像质量评估、病灶分割、手写文字识别 | ⑮、⽰⑤、⽰⑥、⽰⑦、⽰⑧、⽰⑨ |
| **低资源学习与模型压缩** | 量化扩散、零阶优化、半监督 KAN、无梯度微调 | ⑨、㉕、㉖、㉗ |
| **可解释性、安全与防伪** | 多频扰动抑制幻觉、Safe Diffusion、合成图像解释、版权防护 | ⑪、⑬、㉘、㉙、㉚ |
| **新基准/数据集** | Fine‑grained OVD、Synthetic Image Detection、FAVOR‑Bench、FakeClue、NEU‑171K、Derm1M | ⑥、⑬、⑲、⑳、㉛、㉜ |

> **总体趋势**：  
> 1. **扩散模型**从单纯的图像合成逐步渗透到 3D 重建、视频恢复、跨模态对齐等高层任务，且大量工作致力于 **降低采样步数、消除近似误差**（如 MAP‑框架、单步蒸馏、Implicit Bridge Distillation）。  
> 2. **多模态大模型**已从“视觉‑语言匹配”扩展到 **深度伪造检测、合成图像解释、数感评估** 等更具社会影响的任务，且 **评估基准**（Forensics‑Bench、VisNumBench、FAVOR‑Bench）在 2025 年迅速增长。  
> 3. **跨域/跨模态通用性**成为检验模型鲁棒性的主要衡量标准，体现在 **Domain‑Generalized GCD、工业异常检测、LiDAR Beam‑Density研究** 等实验设定。  
> 4. **低资源与可部署** 方向（量化、Zero‑order、KAN）与 **可解释/安全**（多频扰动、Detect‑and‑Guide、Guardians of Generation）同步推进，表明社区日益关注模型的 **效能‑安全‑可解释三位一体**。

---

## 二、代表性工作深度解读  

### 1. 向后兼容的检索学习（Backward‑Compatible Learning, BCL）  
- **① “Prototype Perturbation for Relaxing Alignment Constraints in Backward‑Compatible Learning”**  
  - **问题**：传统 BCL 强制新旧模型嵌入严格对齐，导致新模型判别力下降，尤其在旧特征空间类间紧密时。  
  - **创新**：在旧特征 **prototype** 上加入 **扰动**（Neighbor‑Driven Prototype Perturbation, NDPP 与 Optimization‑Driven Prototype Perturbation, ODPP），构造 *伪旧特征空间*，弱化对齐约束。  
  - **方法要点**：扰动同时考虑 **旧模型** 与 **新模型** 的特征分布，使扰动方向在新模型更新时仍保持合理；实现在 **Landmark** 与 **Commodity** 数据集上对标 SOTA BCL。  

- **② “Decompositional Neural Scene Reconstruction with Generative Diffusion Prior”**（DP‑Recon）  
  - **关联**：虽然目标是 3D 场景重建，但使用 **Score Distillation Sampling (SDS)** 作为 **Diffusion Prior** 来补全稀疏视角缺失的信息，这与 BCL 中“利用旧特征空间的伪信息”具有相同的“利用外部生成先验”思路，是 BCL 思路的跨域延伸。  

### 2. 扩散模型在视觉任务中的深化  

| 编号 | 题目 | 关键技术 | 任务/数据集 | 主要贡献 |
|------|------|----------|------------|----------|
| ② | DP‑Recon | Diffusion Prior (SDS) + 可见性引导权重 | **Replica / ScanNet++** 3D 场景分解 | 在 10 view 下超越 100 view 基线；实现 **文本编辑** 与 **UV‑Map 细粒度** |
| ③ | H2ST | Hierarchical Two‑Sample Tests | Task‑Incremental Learning 中 OOD 检测 | **无阈值** 假设检验；层级结构实现 **任务级别** OOD 识别，显著优于传统 OOD 方法 |
| ④ | SemanticFlow | 多任务 (Scene Flow + Instance Segmentation) 自监督 | **Argoverse / Waymo** 点云 | 粗‑细两阶段共享特征；自监督利用刚体变换生成标签；在流估计与分割上均创 **新基准** |
| ⑤ | LVLM‑Deepfake | Knowledge‑guided Forgery Detector + LLM | 多数据集（FF++, CDF2, DFD …） | **关联图像特征与描述嵌入**，实现 **多轮对话** 检测；跨数据集泛化显著提升 |
| ⑥ | 3F‑OVD | 细粒度开放词汇检测 | 自建 **NEU‑171K** | 任务定义为 **Fine‑grained captions + 检测**，提供 **后处理技巧** 以提升检测率 |
| ⑦ | Temporal‑Consistent VR | MAP 框架直接在 Diffusion Seed Space 参数化 | 多种 VR 任务（去噪、去雾、去模糊） | 消除逆扩散近似误差；**双层时序一致性**（语义聚类 + 像素级渐进对齐） |
| ⑧ | DVHGNN | 多尺度 Dilated HyperGraph + 动态超图卷积 | ImageNet‑1K | 通过 **Clustering & DHGC** 捕获多尺度依赖，显著提升 Top‑1 (83.1%) |
| ⑨ | Efficient Personalization of Quantized Diffusion | **Zero‑order** 优化 + Subspace Gradient 过滤 | Stable Diffusion 个性化 | **不需要反向传播**，显著降低显存（最高 8.2×），兼顾图片‑文本对齐 |
| ⑩ | DPFlow | Dual‑Pyramid 结构，适配 8K 光流 | 新建 **Kubric‑NK** 基准 (1K‑8K) | 自动 **自适应尺度**，保持低分辨率训练高分辨率推理；在 MPI‑Sintel/KITTI 等数据集达 SOTA |
| ⑪ | MFP (Multi‑Frequency Perturbations) | 低/高频特征扰动抑制幻觉 | 多种 MLLM 架构 | 在 **CHAIR** 基准上显著降低 object hallucination，兼容训练‑推理两阶段 |
| ⑫ | DG2CD‑Net | 任务算子‑算数 (+ 权重自适应) 用于 DG‑GCD | 多源数据 | **跨域 episodic 训练** + **Task‑Arithmetic** 增强对未见目标域的适应 |
| ⑬ | FakeVLM | 大模型 ⋅ 合成图像检测 + Artifact Explanation | **FakeClue** 100k+ 图像 | **自然语言解释** 与 **统一检测**，无需额外 classifier；在 63,292 条多选问答上表现接近专家 |
| ⑭ | Robust Distribution Alignment | 记忆库 + **Sinkhorn 距离** 在 2D/3D 异常检测 | 受分布漂移影响的工业检测 | 只需少量目标域样本即可对 **未见分布** 提升鲁棒性，击败 SOTA AD 与 DA 方法 |
| ⑮ | Derm1M | 1,029,761 对 图文对齐，基于临床本体 | 皮肤病诊断 8+ 任务 | 预训练 **DermLIP** 系列模型，在 **zero‑shot / few‑shot / full‑shot** 上均显著领先 |
| ⑯ | Deep Polycuboid Fitting | Transformer 检测 6 种面 + GNN 验证空间关系 | Replica / ScanNet / iPhone 捕获 | 将 **矩形几何** 表示为 **poly‑cuboid**，实现 **紧凑 3D 场景表示**；支持虚拟漫游与编辑 |
| ㉑ | GenM³ | Multi‑Expert VQ‑VAE + Multi‑Path Motion Transformer | 11 大型动作库 (≈220 h) + 10k 文本标注 | **统一离散动作表征**，在 HumanML3D 上 FID=0.035（SOTA）并具 zero‑shot 能力 |
| ㉒ | Consistent Video‑to‑Speech (CV2S) | 离散 **Lip Aligner** + 错误检测 → BERT MaskLM | 口型‑语音对齐 | 生成的语音在 **语义、音色、情感** 上均优于现有基线 |
| ㉓ | FAVOR‑Bench | 1,776 视频 + 8,184 QA (闭/开式) | 视频动作细粒度评估 | 揭示 **21 大型 MLLM** 在细粒度运动理解上仍严重不足；提供 **FAVOR‑Train** 数据提升方案 |
| ㉔ | OTAT (Optimal Transport Adapter Tuning) | OT‑Adapter + 交叉模态注意力 | 少样本遥感场景分类 | 将 **视觉‑文本** 融合为 **Platonic 表征空间**，显著提升 FS‑RSSC SOTA |
| ㉕ | VisNumBench | 约 1,900 QA，覆盖 7 种数值属性 | MLLM 数感评估 | 发现 **17 种 MLLM**（包括 GPT‑4o）仍远低于人类；为数感研究提供统一 benchmark |
| ㉖ | UPME | 仅图像 → 自动生成 Q&A + 互评 | MLLM 评估 | 通过 **self‑review** 实现 **Pearson 0.944** 与人类评估对齐，降低人工标注成本 |
| ㉗ | 3D Engine‑ready Photorealistic Avatars | 动态纹理 + 传统 3D 资产管线 | 虚拟角色 | 通过 **动态纹理** 弥补网格缺陷，实现 **实时渲染** 与 **NeRF 级别** 真实感 |
| ㉘ | MMAIF | 多任务&多退化图像融合 + 语言 Guidance | 多种融合场景 | **降噪 & 融合** 统一在 **Diffusion Transformer (DiT)** 潜空间完成，兼具交互式 Prompt |
| ㉙ | Generating Multimodal Driving Scenes | 四模态 (图像、雷达、地图、动作) 自动预测 | 自动驾驶仿真 | **Temporal‑AR** + **Ordered‑AR** 双阶段，加入 **Action‑aware Map Alignment** 保证地图‑行为一致性 |
| ㉚ | ChatStitch | LLM‑Agent 协同的 Surround‑View 自动拼接 | 车载 3‑5 摄像头 | **SV‑UDIS** 解决非全局重叠问题，利用 **LLM‑Agent** 完成 **自然语言交互** 与 **误差抑制** |
| ㉛ | USAM‑Net | U‑Net + 预训练语义分割特征强化 Stereo Depth | 自动驾驶 / AR | 将 **SAM** 分割特征并入 **双路** 编码器，显著降低 **GD / EPE**，在 DrivingStereo 中领先 |
| ㉜ | D2S‑VSE | Dense‑to‑Sparse 文本蒸馏提升图‑文匹配信息容量 | MS‑COCO / Flickr30K | 两阶段：先对 **dense text
