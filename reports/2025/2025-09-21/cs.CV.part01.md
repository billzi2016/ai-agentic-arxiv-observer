# 2025-09-21 · cs.CV · Part 1/1

> 论文数：58 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑09‑21 计算机视觉（cs.CV）每日研究动态报告  
**共 58 篇论文（第 1/1 部分）**  

---

## 一、热点方向概览

| 方向 | 代表性论文（编号） | 关键技术/任务 | 主要创新点 |
|------|-------------------|---------------|------------|
| **资源受限的嵌入式感知** | 1 | 结构化通道剪枝、分布式计算 | 通过 **参数统计** 自动识别 **Invariant Salient Channel Space (ISCS)**，实现确定性、超低延迟的特征传输。 |
| **SLAM 与稠密 3D 重建** | 2、9、24、34、50、51 | 3D Gaussian Splatting、全 Transformer SLAM、混合辐射场、基于扩散‑Transformer 的 NeRF、无姿态 3DGS | **ConfidentSplat** 引入 **confidence‑weighted 深度融合**；**SLAM‑Former** 将前后端统一到单一 Transformer；**HyRF** 用显式高频 Gaussian + 网格神经场压缩 3DGS；**DT‑NeRF** 结合扩散‑Transformer 提升细节恢复；**SPFSplatV2** 彻底摆脱姿态标注，实现“姿态‑自由”稀疏视角 3DGS。 |
| **大规模多模态数据集/基准** | 3、25、46、57、21、22、31 | 多模态/多视角、跨任务基准、文档质量、视觉可供性 | **M³VIR**：Unreal Engine5 生成的 **LR‑HR** 多视角对，覆盖 SR、NVS、可控视频生成；**MIR**：首个 **多图像交叉文本** 推理基准并提供 **curriculum learning**；**VaseVQA**：古希腊陶器 QA，配套 **VaseVL** 强化学习微调；**CHDFFN**（21）与 **DocIQ**（22）分别聚焦高光谱变化检测与文档图像质量评估；**Informative Text‑Image Alignment**（31）通过互信息约束提升视觉可供性学习。 |
| **医学图像分割/诊断** | 4、38、44、45、55、30、31、32 | 医学分割、模糊分割、超声视频生成、视网膜疾病分类、心脏功能预测 | **SAM‑DCE** 改进 SAM 的 **token uniformity** 与 **语义过平滑**；**Uncertainty‑Supervised Evidential Segmentation**（38） 用三条不确定性原则自监督；**Segmentation Schrödinger Bridge (SSB)**（44）首用 **Schrödinger Bridge** 处理模糊医学分割；**Echo‑Path**（45）生成特定心脏病理的回声视频；**MDF‑MLLM**（55）多层 U‑Net + LLaMA 融合提升眼底疾病分类；**CardiacCLIP**（30）基于 CLIP 的 **few‑shot LVEF** 预测。 |
| **红外小目标检测与评估** | 5、32 | 小目标检测、细粒度检测、评价指标 | **Rethinking Evaluation of Infrared Small Target Detection**（5）提出 **混合层级指标** 与跨数据集错误分析手册；**Enhanced Detection of Tiny Objects in Aerial Images**（32）通过 **MoonNet** 与多注意力模块提升航空图像微目标检测。 |
| **跨模态预训练与知识蒸馏** | 6、7、8、10、11、12、14、15、16、17、18、20、33、36、40、41、42、43、46、47、48、49、52、53、54、56、58 | 文本‑图像对齐、数据‑自由蒸馏、跨模态生存分析、参数高效微调、伪标签降噪、LLM 辅助检测、扩散模型安全、边缘‑云协同、风格一致性、点云生成/预训练等 | **CoMTIP**（6）将 **gene name + expression value** 同时纳入对比遮蔽预训练；**PRISM**（7）用 **precision‑recall 引导的 diffusion** 生成数据‑自由蒸馏样本；**ME‑Mamba**（8）多专家 Mamba‑架构高效融合病理影像与基因组；**LoRA**‑微调 **Virchow** 系列（10）提升罕见有丝分裂细胞分类；**ProSFDA**（11）原型引导的 **source‑free** 语义分割；**SD‑RPN**（12）自蒸馏 RoI 生成提升 MLLM 细粒感知；**VidCLearn**（14）文本‑视频扩散的 **continual learning** 框架；**MO‑R‑CNN**（15）轻量化多光谱定向检测；**Penalizing Boundary Activation**（16）训练‑免费通过边界激活惩罚解决扩散模型对象缺失；**LLM‑Assisted Semantic Guidance**（17）在稀疏标注遥感检测中利用 LLM 产生高置信伪标签；**SaSaSa2VA**（18）通过 **帧采样增强 + 多 Token 融合** 提升视频对象分割；**VCE**（20）针对 autoregressive 生成构建 **视觉对比消除** 框架；**Dual‑Modulation Framework**（33）空间衰减注意力 + 自适应模态融合用于 RGB‑T 人群计数；**SFN‑YOLO**（36）规模感知融合实现自由放养家禽检测；**CoBEVMoE**（40）在 BEV 空间引入 **动态 Mixture‑of‑Experts** 处理跨视角异构感知；**Stencil**（41）轻量模型微调 + 大模型上下文引导实现 **subject‑driven** 生成；**SAEC**（42）边缘‑云协同 + 多模态 LLM 实现工业视觉检验；**AlignedGen**（37）通过 **ShiftPE** + **Advanced Attention Sharing** 在 DiT 中实现风格一致；**Uncertainty‑Supervised Evidential Segmentation**（38）自监督不确定性提升医学分割鲁棒性；**Echo‑Path**（45）合成带病理标签的回声视频；**Guided & Unguided Conditional Diffusion for 3D Point Clouds**（47）在扩散过程中直接注入语义标签；**Point‑RTD**（48）**Replaced Token Denoising** 为点云 Transformer 预训练提供更强结构先验；**MirrorSAM2**（49）结合深度与 RGB‑D 提升镜面分割；**Optimized Learned Image Compression for Facial Expression Recognition**（52）压缩‑识别联合优化；**Task‑Oriented Communications for 3D Scene Representation**（53）引入 **Age‑of‑Information + 语义信息** 的上下文带宽选择；**Automated Facility Enumeration**（54）门检测 + LLM 推理实现建筑合规自动计数；**Multimodal Prompt Decoupling Attack**（56）利用图像模态进行 **jailbreak**；**Global Prompt Refinement with Non‑Interfering Attention Masking**（58）一轮联邦学习中通过注意力遮罩实现 Prompt 跨任务泛化。 |

> **总体趋势**  
1. **跨模态协同**：从 **CoMTIP**、**ME‑Mamba** 到 **SAEC**、**CoBEVMoE**，多模态信息的对齐、异构特征融合以及动态专家网络成为提升感知精度的核心手段。  
2. **数据‑自由 / 低标注学习**： **PRISM**、**ProSFDA**、**SD‑RPN**、**Point‑RTD**、**SPFSplatV2** 等展示了在缺乏标注或真实数据的场景下，利用生成模型、原型或对比学习实现有效知识迁移。  
3. **大模型微调效率**： **LoRA**、**Stencil**、**GPR‑NIAM** 等聚焦 **参数‑高效微调**（PEFT）或 **一轮联邦学习**，兼顾算力受限与下游任务适配。  
4. **安全与伦理**： **VCE**、**VCE**（20）与 **Multimodal Prompt Decoupling Attack**（56）分别从 **概念擦除** 与 **跨模态 jailbreak** 两侧探索生成模型的安全防护。  
5. **高效 3D 重建**： **3D Gaussian Splatting** 系列（2、34、51）以及 **Hybrid Radiance Fields**（34）突破传统 NeRF 的存储与渲染瓶颈，向实时、压缩方向迈进。  
6. **基准/数据集驱动**： **M³VIR**、**MIR**、**VaseVQA**、**SAGES CVS Challenge**、**DocIQ** 等新数据集的发布，为评估新算法提供更丰富、更贴近实际的场景。  

---

## 二、代表性工作详细解读  

### 1. 资源受限的嵌入式感知  
**[1] ISCS: Parameter‑Guided Feature Pruning for Resource‑Constrained Embodied Perception**  
- **任务**：在人机交互机器人等计算受限设备上实现高效视觉感知。  
- **方法**：利用**权重方差与偏置**统计直接评估每个通道的重要性，发现 **Invariant Salient Channel Space (ISCS)**，将通道划分为 **Salient‑Core**（结构）和 **Salient‑Auxiliary**（细节）。  
- **创新**：**无需数据集特定的消融实验**，一次性得到全局通道重要性，实现 **确定性、超低延迟** 的特征裁剪与分布式计算。  
- **实验**：在多个公开数据集上实现端到端延迟显著下降，保持可接受的精度，适用于 **human‑aware embodied systems**。  

### 2. SLAM 与稠密 3D 重建  
| 编号 | 关键贡献 | 实验/数据 |
|------|----------|-----------|
| **[2] ConfidentSplat** | 将 **多视几何深度** 与 **Omnidata ViT** 的单目先验进行 **confidence‑weighted 融合**，生成高置信度 proxy depth，用于在线 3DGS 地图的优化。 | 在 **TUM‑RGBD、ScanNet** 以及自制移动数据集上提升 L1 depth、PSNR、SSIM、LPIPS。 |
| **[9] SLAM‑Former** | 用 **单一 Transformer** 同时实现前端（实时跟踪）与后端（全局 BA）功能，前后端交替执行互相促进。 | 在多套 **dense SLAM** 基准上表现“优势或持平”。 |
| **[24] Efficient 3D Scene Reconstruction and Simulation from Sparse Endoscopic Views** | 将 **Gaussian Splatting** 与 **virtual‑camera regularization** 结合，缓解内镜视角稀缺导致的过拟合；加入 **稀疏控制节点‑MPM** 实现实时变形模拟。 | 重建时间仅数分钟、交互式实时变形可用。 |
| **[34] HyRF** | 将 **显式高频 Gaussian** 与 **网格神经场** 混合，使用 **decoupled geometry / view‑dependent** 网络，模型大小压缩 **>20×**，保持实时渲染。 | 在 **real‑world** 场景中优于纯 3DGS 与 NeRF。 |
| **[50] DT‑NeRF** | 将 **Diffusion** 与 **Transformer** 嵌入 NeRF 优化流程，提升稀视角细节恢复与多视角一致性。 | 在 **Matterport3D、ShapeNet** 上显著提升 PSNR、SSIM、Chamfer。 |
| **[51] SPFSplatV2** | **无姿态** 端到端学习 3DGS 与相机位姿，利用 **masked attention** 估计相对姿态，**pixel‑level reprojection loss** 强化几何约束。 | 在 **极端视角变化** 与 **极少图像重叠** 条件下仍达 SOTA。 |

> **共性**：所有工作都在 **降低对高精度姿态／密集视图的依赖**，通过 **自监督几何约束**、**概率/扩散模型** 或 **混合显式‑隐式表示** 来提升鲁棒性与效率。  

### 3. 大规模多模态数据集与基准  
- **[3] M³VIR**：80 场景、8 类、使用 **Unreal Engine 5** 渲染的高质量 LR‑HR 对、**多视角** 与 **多模态**（图像＋深度＋光照等），提供 **SR、NVS、NVS+SR** 三大任务子集；首次给出 **多风格、对象级别** 的控制视频生成基准。  
- **[25] MIR**：专为 **Multi‑image Interleaved Reasoning** 设计，要求模型在 **图文交错** 环境下关联特定图像区域与文本，提供 **分层 curriculum**（easy→hard）以及 **逐步推理步骤**。实验显示 **阶段式训练** 能显著提升多图像推理能力。  
- **[46] VaseVQA**：31 k 张古希腊陶器图像、67 k QA，对 **文化遗产** 视觉理解进行系统评估；提出 **VaseVL**（监督微调 + 强化学习）在推理密集问答上优于单纯 SFT。  
- **[21] CHDFFN**：针对 **高光谱变化检测**，引入 **跨层差分特征融合** 与 **双核通道‑空间注意力**，在 4 大公开数据集上提升 OA、KC、F1 平均 **4.61% / 19.79% / 18.90%**。  
- **[22] DocIQ**：收集 **DIQA‑5000**（5 k 文档图像 + 15 人评分），提出 **布局感知无参考质量评估网络**，利用 **多层特征融合 + 独立质量头** 同时预测整体、锐度、色彩三维度分数，显著超越通用 IQA 基线。  

### 4
