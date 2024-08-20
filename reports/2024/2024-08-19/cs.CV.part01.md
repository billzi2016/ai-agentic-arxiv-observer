# 2024-08-19 · cs.CV · Part 1/1

> 论文数：80 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑08‑19 cs.CV 每日研究动态报告**  
（共 80 篇论文，全文基于摘要信息撰写，未出现任何捏造或推断）

---

## Ⅰ 热点方向概览  

| 方向 | 涉及篇数 | 典型代表 | 主要驱动因素 |
|------|----------|----------|--------------|
| 深度伪造/安全检测 | 2 | C2P‑CLIP、CLIP‑DPO | 大模型（CLIP、Vision‑LLM）在检测/纠错中的跨模态能力 |
| 低光增强 & 图像恢复 | 3 | ExpoMamba、MS‑Mamba、Lit‑Net | 对实时、边缘设备的计算/功耗要求，频域/状态空间模型的高效建模 |
| 3D 人体/场景重建（Gaussian Splatting、Mamba） | 7 | CHASE、SG‑GS、LoopSplat、OccMamba、SpaRP、MeshFormer、NeuRodin | 高质量渲染 ↔ 轻量存储；从稀疏/单视图到全局一致性 |
| 超分辨率 & 多尺度 SR | 3 | IGConv、IGConv⁺、ML‑CrAIST | 跨尺度特征共享、频率偏差校正、空间‑通道双注意力 |
| Vision‑Language (VLM) Prompt/Adapter & 多模态生成 | 6 | MePT、RealCustom++、LongVILA、FFAA、C²RL、CLIP‑Cleaner | Prompt‑tuning、真实‑词代替伪词、跨模态对齐、零样本鲁棒性 |
| 医学影像分析 & 数据压缩 | 7 | Histo‑DD、MSP60K+LLM‑PAR、R2GenCSR、Prostate‑Cancer‑Classifier、Iris‑Anti‑Spoofing、SyncSAM、Radiology‑Report‑Generation (Mamba) | 大模型在医学报告、属性识别、数据蒸馏中的迁移 |
| 事件相机 / 稀疏视图视频任务 | 3 | CeleX‑HAR、EVMamba、Event‑Stream‑HAR | 高动态范围、低功耗、对高速运动的捕获 |
| 训练‑Free / Trajectory‑Guided 生成 | 2 | TraDiffusion、Factorized‑Dreamer | 无需大规模标注数据的图像/视频控制 |
| 公平性、隐私与安全 |_Misc_| FAIRNESS‑UNDER‑COVER、Watermark‑Robustness、CLIP‑DPO、FFAA、SANER | 对模型偏见、对抗与隐私泄漏的系统评估 |
| 基准/数据集建设 | 9 | MSP60K、EN‑HA、CeleX‑HAR、LNQ‑challenge、PolypDB、HaSPeR、CoVLA、Mechanical‑Mechanisms、Hand‑Shadow‑Puppetry、Iris‑Anti‑Spoofing‑CDT | 为特定任务提供大规模、跨域标注，推动可重复实验 |

> **整体趋势**：  
> 1. **跨模态大模型渗透**：CLIP、Mamba、SAM、Long‑VLM 等通用 backbone 被用于从深度伪造检测到医学报告生成的全链路任务。  
> 2. **状态空间模型（State‑Space Model, SSM）**成为 **高效替代 Transformer** 的热点（ExpoMamba、MambaLoc、OccMamba、MS‑Mamba），兼顾线性计算复杂度与长程依赖。  
> 3. **稀疏/单视图 3D 重建** 通过 **Gaussian Splatting** 与 **Contrastive / Geometry‑aware 学习** 达到全局一致性，显著降低存储与训练成本。  
> 4. **数据压缩与蒸馏**（Implicit Grid Convolution、Dataset Distillation）在超分辨率、医学图像、表格生成等方向显著降低参数/存储需求。  
> 5. **可解释/公平/隐私评估**（Fairness‑Under‑Cover、SANER、FFAA）伴随大模型的广泛部署被系统化，提供新评估协议（例如 Iris‑Anti‑Spoofing‑CDT）。

---

## Ⅱ 深度伪造与安全检测  

| 编号 | 方法 | 关键技术 | 实验亮点 |
|------|------|----------|----------|
| **[1] C2P‑CLIP** | 在 CLIP 文本编码器中加入 *Category Common Prompt*，使图像编码器感知类共享概念；无需额外测试参数。 | - 解码 CLIP 检测特征 → 文本 → 词频分析，发现 CLIP 通过概念相似性识别伪造。<br>- 将类共性提示注入文本编码，提升检测 12.41%。 | 在 2 大数据集（覆盖 20 种生成模型）上实现 **SOTA**。代码已公开。 |
| **[37] CLIPCleaner** | 利用 CLIP 零‑shot 分类器离线筛选噪声标签（Learning with Noisy Labels）。 | - 通过 CLIP 的视觉‑语言对齐，构造语义感知的 “clean sample” 选择；避免自确认偏差。 | 在多噪声基准上单步即达或超越复杂迭代方法。首次将 VL 模型用于 LNL。 |
| **[71] CLIP‑DPO** | 将 CLIP 的图文相似度作为 **preference**，对 LVLM 进行 DPO（Direct Preference Optimization），降低 hallucination。 | - 从已有监督微调数据生成多样预测，依据 CLIP 相似度进行排序，产生正负对。<br>- 无需外部 API/额外数据。 | 在 MobileVLM‑v2、LlaVA‑1.5 上显著降低幻觉，同时保持原有零样本能力。 |
| **[45] FFAA** | **Open‑World Face Forgery Analysis VQA**，配合多模态大模型（MLLM）与多答案决策系统（MIDS）实现可解释的伪造分析。 | - 数据集提供真实/伪造面孔的**描述+推理**标注。<br>- 通过假设式提示 + MIDS 缓解模糊分类边界。 | 在解释性与准确度上均超过 prior 方法，代码已公开。 |
| **[63] SANER** | **Societal Attribute Neutralizer**，在 CLIP 文本特征层面去除属性信息，仅对属性中性描述进行中立化。 | - 训练‑推理解耦；不需要属性标注；保留属性‑specific 描述信息。 | 在多个 bias 测试上优于对抗学习/投影法。 |

> **解读**：CLIP 与其变体已经从“特征提取器”转变为 **跨任务安全防线**（检测、去噪、去偏、解释），并通过**Prompt / Adapter** 或 **Zero‑shot 评估** 直接服务于实际安全需求。

---

## Ⅲ 低光成像与通用图像恢复  

| 编号 | 方法 | 主要创新 | 性能 |
|------|------|----------|------|
| **[2] ExpoMamba** | 将 **频域感知 State‑Space Model** 嵌入改进 U‑Net（ExpoMamba）。解耦 **振幅**（亮度）与 **相位**（结构）并实现 **2‑3×** 推理加速。 | - 在六个低光基准上提升 **PSNR +6.8%**，实现 **SOTA**。 |
| **[52] MS‑Mamba** | **Multi‑Scale State‑Space Model**（global + regional SSM）配合 **Adaptive Gradient Block** 与 **Residual Fourier Block**，兼顾频域与梯度信息。 | - 在九个图像恢复基准（去雨、去雾、去噪、低光）上均刷新 **SOTA**，且保持低计算。 |
| **[26] Lit‑Net** | **多阶段** (保留原分辨率 → 细化 → 重建) 轻量网络，采用 **并行 1×1 卷积** 加速局部特征，结合 **加权颜色通道 L1 损失**。 | - EUVP 数据集上 **PSNR 29.477 dB (+1.92%)**， **SSIM 0.851 (+2.87%)**。 |

> **趋势**：**状态空间模型** 与 **频域解耦** 成为提升低光及通用图像恢复效率的核心思路，尤其适配边缘/嵌入式平台。

---

## Ⅳ 3D 人体/场景重建 —— Gaussian Splatting 与 Mamba 系列  

| 编号 | 方法 | 关键技术 | 实验与数据 |
|------|------|----------|-----------|
| **[3] CHASE** | 稀疏输入下的 **3D‑Consistent Human Avatar**；引入 **Cross‑pose Intrinsic 3D Consistency Supervision** 与 **3D Geometry Contrastive Learning**。 | - 动态 Avatar Adjustment (DAA) 通过相似姿势校正稀疏高斯。<br>- Geometry‑aware 对比学习提升全局一致性。 | 在 **ZJU‑MoCap**、**H36M** 上稀疏/全姿均超越 SOTA。 |
| **[4] SG‑GS** | **Semantically‑guided Gaussian Splatting**；利用 **Semantic Human‑Body Annotator (SHA)** 注入 SMPL 语义标签进行 **属性‑驱动优化**。 | - 语义投影 + 2D 正则化、密度正则化、邻域一致性三大策略。 | 在视觉几何基准上取得 SOTA 几何/外观分数。 |
| **[42] Implicit Gaussian Splatting (IGS)** | 将显式点云与 **多层三平面 (tri‑plane) 隐式特征** 结合，提供 **几 MB** 大小的紧凑存储。 | - 层级渐进训练 + 空间正则化<br>- 端到端压缩管线（点云 + 特征网格）。 | 在渲染质量与存储之间实现竞争性平衡。 |
| **[54] LoopSplat** | 解决 **3DGS** 场景的 **全局一致性**（Loop Closure） via **3DGS 注册** 与 **Pose‑Graph 优化**。 | - 在线闭环检测 → 3DGS 子图配准 → 全局图优化。 | 在 **Replica、TUM‑RGBD、ScanNet** 上实现 SOTA 追踪／建图。 |
| **[53] Structure‑preserving Image Translation** | 为结肠镜深度估计设计 **synthetic‑to‑real** 图像翻译 pipeline，保留深度几何。 | - 结构保持的 domain‑transfer；附加真实临床序列用于翻译质量提升。 | 下游深度估计在多数据集上表现提升。 |
| **[55] NeuFlow‑V2** | 轻量 **光流** 网络（非 3D 重建，但属于时空场景理解），采用新轻量骨干 + 快速细化模块。 | - 10‑70× 加速，20 FPS 于 Jetson Orin Nano（512×384）。 | 在合成与真实光流基准上保持 SOTA 精度。 |
| **[57] NeuRodin** | **两阶段** SDF‑基体渲染，先用 **密度‑渲染** 再通过 **RL‑驱动视点选择** 提升细节；解决 SDF‑to‑density 与几何正则化瓶颈。 | - UCB‑based 视点选择、几何奖励。 | 在 **Tanks‑and‑Temples**、**ScanNet++** 上实现更细致表面。 |
| **[61] SpaRP** | 从 **稀疏视图** 生成 3D 纹理网格并估计相机姿态；**Diffusion‑based** 预测姿态 & 多视图图像。 | - 20 s 完成 3D 重建 + 相机位姿。 | 在三大数据集上显著超越基线。 |
| **[62] MeshFormer** | **Sparse‑view** 重建，使用 **3D 稀疏体素 + Transformer + 3D Conv**；引入 **法线图** (由 2‑D Diffusion 生成) 作为几何引导。 | - SDF + 表面渲染联合学习；不需多阶段训练。 | 生成高质量网格，兼容 2‑D Diffusion 单图/文本到 3D。 |
| **[23] OccMamba** | **语义占用 (Semantic Occupancy)** 预测，首个基于 **Mamba** 的线性 SSM 网络。实现 **Hierarchical Mamba + Local Context Processor** 与 **2D Hilbert 展开**。 | - 在 **OpenOccupancy、SemanticKITTI、SemanticPOSS** 上分别提升 IoU / mIoU 超过 5%。 | 同时实现高效、全局‑局部特征融合。 |
| **[18] CeleX‑HAR** | 高分辨率 **事件相机** 数据集 (1280×800) + **EVMamba** 视觉 Backbone (空间多方向扫描 + 体素时间扫描)。 | - 超过 20 主流 HAR 模型基准。 | 为事件流视觉提供强大基准与专用网络。 |

> **整体洞见**：  
> - **Gaussian Splatting** 已从 **渲染加速** 向 **语义约束、稀疏输入一致性、全局闭环** 多维度演进。  
> - **Mamba/State‑Space** 系列正逐步取代 Transformer，在 **3D 场景理解、占用预测、光流、低光增强** 等任务中实现 **线性时空复杂度**。  
> - **跨模态融合**（Diffusion → 3D 位置、法线）和 **对比/几何自监督** 成为稀疏视图重建的核心。

---

## Ⅴ 超分辨率 & 多尺度图像重建  

| 编号 | 方法 | 创新点 |
|------|------|--------|
| **[5] Implicit Grid Convolution (IGConv)** | 将 **Sub‑Pixel Convolution (SPConv)** 的跨尺度相关性统一到 **IGConv** 中，实现 **单 Encoder + 多尺度 Upsampler**。 | - 1 / 3 参数、存储量，保持原有 latency。<br>- IGConv⁺ 用频谱偏差校正、输入‑依赖上采样提升 PSNR +0.21 dB（Urban100×4）。 |
| **[31] ML‑CrAIST** | 在 Transformer SR 中同时利用 **空间‑通道自注意力** 与 **低‑高频交叉注意力**。 | - 跨尺度低‑高频信息的 **Cross‑Attention**，在 Manga109×4 上提升 0.15 dB。 |
| **[30] Enforcing View‑
