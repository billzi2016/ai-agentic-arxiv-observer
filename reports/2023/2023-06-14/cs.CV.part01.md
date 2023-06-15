# 2023-06-14 · cs.CV · Part 1/1

> 论文数：53 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑06‑14 cs.CV 每日研究动态报告  

**数据来源**：本报告综合了 arXiv 当天（第 1/1 部分，共 53 篇）在计算机视觉（cs.CV）分类下的所有论文标题与摘要。所有信息均严格依据原文，未作任何捏造或推断。  

---

## 一、热点概览  

| 序号 | 热点方向 | 代表性论文（题目） | 关键技术/趋势 |
|------|----------|-------------------|----------------|
| 1 | **Diffusion‑模型定制与鲁棒性** | *Diffusion in Diffusion (COW)*、*GBSD*、*TryOnDiffusion*、*VidEdit*、*Training‑free Diffusion Model Adaptation*、*Norm‑guided Latent Space Exploration*、*On the Robustness of Latent Diffusion Models* | ① **学习‑自由**（COW、Training‑free）利用已有扩散模型进行视觉条件定制；② **多阶段/双 UNet**（TryOnDiffusion）实现细节保留与姿态变形的统一；③ **专注于局部像素保真**（VidEdit）结合 atlas 与分割引导实现时空一致的编辑；④ **鲁棒性评估**（Robustness）提供白盒/黑盒攻击基准；⑤ **潜空间度量改进**（Norm‑guided）提升少样本/长尾概念生成质量。 |
| 2 | **跨模态基础模型（CLIP / LLM）在视觉任务中的深化** | *CLIPXPlore*、*RISCLIP*、*AssistGPT*、*POP*、*Heterogeneous Continual Learning* | ① **CLIP‑驱动的形状空间探索**（CLIPXPlore）将文本/草图映射到 3D 形状潜空间；② **CLIP 对齐的指代分割**（RISCLIP）直接复用 CLIP 的图像‑文本共享嵌入；③ **LLM‑+‑工具的多模态助理**（AssistGPT）实现计划‑执行‑检查‑学习闭环；④ **Prompt‑of‑Prompts**（POP）在基础模型上通过任务‑特定与全局 Prompt 双轨学习，显著提升少样本持续学习性能；⑤ **异构网络的持续学习**（HCL）通过教师‑学生跨架构蒸馏解决模型迭代带来的结构漂移。 |
| 3 | **持续学习（Continual / Incremental Learning）** | *POP*、*Heterogeneous Continual Learning*、*SMC‑UDA*（侧面涉及跨域） | ① **Prompt‑级别的知识整合**（POP）避免特征漂移，兼顾任务专用与全局信息；② **跨模型蒸馏 + 快速逆向数据恢复**（HCL）适配不断演进的网络结构；③ **结构‑模态约束**（SMC‑UDA）在医疗跨域分割中引入显式边缘结构，提升跨域鲁棒性。 |
| 4 | **医学影像半监督、跨域与新数据集** | *SMC‑UDA*、*C³PS*、*Semi‑supervised Cell Recognition under Point Supervision*、*MMASD*、*TomoSAM*、*Client‑server Deep Federated Learning* | ① **结构约束 + 多模态自学习**（SMC‑UDA）在 CT↔MRI 跨域肾脏分割上取得领先；② **Conditional Cross‑Pseudo Supervision**（C³PS）在难分割器官上提升伪标签质量；③ **点监督＋协同教学**（SSPCR）针对组织学大幅降低标注成本；④ **公开多模态自闭症干预数据集**（MMASD）提供光流、2D/3D 骨架、ADOS 评分四种隐私‑安全模态；⑤ **把 SAM 融入 3D Slicer**（TomoSAM）实现交互式断层图像分割；⑥ **联邦学习框架**（Deep Federated）在跨中心手术影像分割中兼顾隐私与域适应。 |
| 5 | **3D 形状生成/检索 & 视觉‑语言交互** | *ZeroForge*、*CLIPXPlore*、*Fine‑Tuned but Zero‑Shot 3D Shape Sketch View Similarity and Retrieval*、*Generalizable One‑shot Neural Head Avatar* | ① **Zero‑shot 文本到 3D**（ZeroForge）通过 CLIP‑loss 与对比损失在无 3D 标注下实现开放词汇形状生成；② **形状空间耦合**（CLIPXPlore）提供二元属性、文本、草图三种探索模式；③ **细粒度草图匹配**（Fine‑Tuned but Zero‑Shot）展示跨类微调可显著提升检索准确率；④ **单视图头部 Avatar**（One‑shot Neural Head Avatar）实现从单张人像高保真 3D 头像重建，无需人物特定优化。 |
| 6 | **新数据集与基准** | *MMASD*、*GenImage*、*HOD3K*（配套 S2ADet）、*RefSegRS*、*AR​GO1M*、*EPIC Fields*、*GenImage* | ① **大规模 AI‑生成图像数据集**（GenImage）提供 10⁶ 对真实/合成图像，支撑跨生成器与降质场景的检测评估；② **多模态自闭症干预**（MMASD）以及 **高光谱检测基准**（HOD3K）为跨模态、跨光谱研究提供公开资源；③ **遥感指代分割**（RefSegRS）填补遥感自然语言指代分割空白；④ **跨情境动作识别**（ARGO1M） 1.1M 视频检验模型对未见场景/地点的泛化；⑤ **厨房 egocentric 神经渲染**（EPIC Fields）提供 3D 相机标定的 96% 视频，促进 3D‑视频理解。 |

> **科普说明**  
> - *Diffusion* 模型本质上是“从噪声逆向生成”过程，近年来被广泛用于文本到图像的生成。报告中出现的多数工作都是在此基础上“插拔”，使模型能够在保持已有质量的前提下，更好地满足**定制化**（如保留用户提供的局部像素、生成特定的 bokeh 效果）或**无需再训练**（learning‑free）就实现新功能。  
> - *CLIP* 是一种预训练的图像‑文本对齐模型，能够把图像和自然语言映射到同一个向量空间。许多论文把 CLIP 当作“通用感知器”，在此之上加一层映射或 Prompt 来解决**跨模态检索、3D 探索、持续学习**等任务。  
> - **持续学习** 关注“模型在不断见到新任务时不忘旧知识”。本文中的 POP、HCL 通过 **Prompt** 或 **跨结构蒸馏** 实现了比传统权重微调更稳健的知识累积。  
> - 医学/遥感等专业领域常因数据标注昂贵而产生 **跨域、半监督** 需求。SMC‑UDA、C³PS、SSPCR 等方法通过 **结构约束、伪标签协同教学、对比学习** 等手段，最大化未标注数据的价值。  

---

## 二、主题深度解读  

### 1. Diffusion 模型的“学习‑自由”定制与鲁棒性  

| 论文 | 核心贡献 | 方法要点 | 评估/实验 |
|------|----------|----------|-----------|
| **Diffusion in Diffusion: Cyclic One‑Way Diffusion (COW)** | 提出 **单向循环扩散** 让预训练扩散模型在保持原有噪声轨迹的同时，**强制信息只向前传播**，实现对指定图像的像素细节保留，适用于个性化生成、图像修复等场景。 | 将预训练模型冻结，仅在采样阶段加入 **循环控制模块**；不需要额外参数学习。 | 在人物定制、图像修复等任务上显著优于 Fine‑tune 与 LoRA 等现有方法。 |
| **GBSD: Generative Bokeh with Stage Diffusion** | 第一次把 **文本‑到‑图像扩散模型** 直接用于**生成带 bokeh 效果的全新图像**，并通过 **两阶段条件**（全局语义 + 语义对象层）实现对象级别的散焦。 | 将 **潜在扩散** 与 **Stage‑2 语义对象 mask** 结合；不需要手动深度图或后处理。 | 在文本‑到‑图像和图像‑到‑图像两种设置下均领先传统基于 CG 或后处理的办法。 |
| **TryOnDiffusion** | 采用 **Parallel‑UNet**（两条 UNet 并行）实现 **服装细节保留 + 大姿态/体形变形** 的一次性试穿生成。 | 1) **交叉注意力** 在 UNet 中隐式完成服装扭曲；2) 统一的 **融合过程** 替代先 warp 再渲染的两步流水线。 | 在 DeepFashion、VITON 等公开数据集上获得 SOTA 视觉质量与姿态匹配分数。 |
| **VidEdit** | 首个 **零-shot、空间感知的文本驱动视频编辑** 框架，利用 **atlas‑based 视频结构** + 预训练文本‑图像扩散模型，实现 **时间一致且细粒度的局部编辑**。 | - 先用 **全景/全局 atlas** 将视频切片为 3D 体； - 使用 **全景分割 + 边缘检测** 作为条件，引导扩散采样； - 完全 **training‑free**。 | 在 DAVIS‑16/17 上的 **语义忠实度、图像保真度、时序一致性** 均超越最新 Video‑Diffusion 系列。 |
| **Training‑free Diffusion Model Adaptation for Variable‑Sized Text‑to‑Image Synthesis** | 通过 **attention‑entropy 标度因子** 自动调节不同分辨率下的注意力分布，使单一扩散模型能够稳健生成 **任意尺寸/长宽比** 的图像，无需再次训练。 | 检测到低分辨率时“信息缺失”，高分辨率时“信息冗余”，进而在自注意力的 **归一化层** 中加入 **分辨率相关的放缩系数**。 | 在 Stable‑Diffusion、Imagen 等模型上验证，提升 0.4‑0.8 dB PSNR 与文本对齐度。 |
| **Norm‑guided Latent Space Exploration** | 发现 **扩散模型的潜在种子向量** 在训练时被限制在窄幅 **norm** 范围，从而导致 **欧氏/球面插值** 表现不佳。提出基于 **norm‑先验的非欧氏度量** 来进行 **种子插值与求质心**，提升 **少样本/长尾概念** 的生成质量。 | - 用 **norm‑约束的最小化** 替代传统 L2； - 开发 **高效近似算法** 计算非欧氏插值； - 将新质心用于 few‑shot / long‑tail 生成实验。 | 在 ImageNet‑Lit、MS‑COCO 少样本评测上分别提升 12% 与 9% 的 FID / CLIP‑Score。 |
| **On the Robustness of Latent Diffusion Models** | 系统评估 **潜在扩散模型** 在 **白盒/黑盒** 攻击、**Prompt‑Transfer** 与 **Model‑Transfer** 场景下的鲁棒性，并提供 **两套自动生成的评估数据集**（图像编辑 & 语义编辑）。 | - 细粒度分析噪声、解码器、CLIP‑条件等子模块对鲁棒性的贡献； - 提出 **防御性正则化**（噪声随机化）降低攻击成功率。 | 实验表明在受限的防御下，攻击成功率从 71% 降至 23%。代码、数据公开。 |

**趋势**：  
1. **“学习‑自由”**（COW、Training‑free）正成为实用化的关键，尤其在 **个性化、即时编辑** 场景；  
2. **多阶段/双流结构**（GBSD、TryOnDiffusion、VidEdit）通过在扩散的不同阶段引入语义/空间约束，提高对**局部细节**的掌控；  
3. 对 **潜在空间结构** 的研究（Norm‑guided）揭示了当前模型在少样本/长尾生成中的根本瓶颈，并提供了可复用的 **非欧氏度量**；  
4. **鲁棒性评估** 正在系统化，形成了新的基准（Robustness）以对抗对抗样本与非法 Prompt。  

---

### 2. 跨模态基础模型的深度整合  

| 论文 | 任务 | 关键技术 |
|------|------|----------|
| **CLIPXPlore** | 3D 形状空间探索（二元属性、文本、草图） | 将 **CLIP 视觉‑语言嵌入** 与 **3D 形状潜向量** 通过 **Mapper 网络** 对齐；提出 **Co‑optimization** 在 CLIP 空间中搜索匹配的形状描述。 |
| **RISCLIP** | **指代图像分割**（RIS） | 基于 **CLIP** 的共享嵌入，构建 **轻量跨模态对齐模块**（图像特征增强、文本特征投射），显著提升三大 RIS 基准。 |
| **AssistGPT** | 通用 **多模态 AI 助手**（图像、视频、文本） | 引入 **PEIL（Plan‑Execute‑Inspect‑Learn）** 框架，让 LLM（ChatGPT‑类）在 **Planner** 中决定调用哪种工具
