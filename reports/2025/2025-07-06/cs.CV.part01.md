# 2025-07-06 · cs.CV · Part 1/1

> 论文数：38 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑07‑06 cs.CV 日度研究动态报告**  
（共 38 篇论文，全文基于摘要原文撰写，未加入推测信息）

---

## 一、热点主题概览

| 主题方向 | 关键技术/模型 | 代表论文（序号） |
|---|---|---|
| **① Diffusion 体系的加速、量化与可控生成** | Quick Bypass Mechanism、Revised Reverse Process、MPQ‑DMv2、CoT‑Diff、SVD‑style personalization | 1、10、26、29 |
| **② 多模态内容生成与风格迁移** | DreamPoster / Seedream3.0、Domain‑Generalizable Portrait Style Transfer、DreamVLA、Grounded Gesture Generation | 2、3、25、33 |
| **③ 3D 重建、场景/城市生成及跨模态感知** | MoReMouse、Sat2City、Mamba‑Fusion、DMAT、NeRF‑view‑consistent sampling、Just‑Add‑Geometry、MambaVideo | 4、20、15、13、21、37、35 |
| **④ 跨域/行业化视觉模型与鲁棒性** | ZERO（业界视觉基础模型）、LEAwareSGD、GSTDS、M³‑Med、DLCN、DMAT、ME‑SSM、Mamba‑Fusion、MVNet | 6、11、5、9、12、13、19、15、22 |
| **⑤ 大规模基准与数据集** | M³‑Med (多语言多模态医疗视频)、DLCN (夜间动态光 rPPG)、SFOOD (光谱食谱)、M3‑VQA (CT‑VQA) | 9、12、24、14 |
| **⑥ 可解释性、解释迁移与信息瓶颈** | 视觉解释迁移、CoIBA、FA（Forced Prompt Learning） | 17、18、32 |
| **⑦ 资源受限场景的轻量化/高效网络** | LiteIE、BiVM、GSTDS、A Data‑Driven Novelty Score | 7、27、5、34 |
| **⑧ 多模态融合与多任务学习** | MambaFusion、ME‑SSM、OmniVec2、MV‑Loc、U‑ViLAR | 15、19、38、31、30 |

> **趋势提示**：  
> 1. **Diffusion 体系正从“高质量生成”向“高效推理 / 低位宽”转型**——包括迭代跳跃 (QBM) 与极低位宽混合量化 (MPQ‑DMv2)。  
> 2. **多模态大模型向行业/特定场景迁移**，ZERO 体现“少量高质量行业标签即可实现零样本部署”。  
> 3. **3D 场景构建正跨越单视角重建到大尺度城市/城市级生成**，Sat2City、MoReMouse、Just‑Add‑Geometry 为代表。  
> 4. **跨域数据集与 benchmark 正在爆发**，M³‑Med、DLCN、SFOOD 为新兴的多语言/光谱/夜间场景提供基准。  
> 5. **可解释 AI 与自适应数据筛选并行兴起**——从信息瓶颈 (CoIBA) 到光谱导向数据选取 (GSTDS)、以及基于动态系统的学习率调节 (LEAwareSGD)。  

---

## 二、详细论文解读

### 1. Diffusion 模型的加速、量化与可控生成

| 编号 | 论文标题 | 主要贡献 | 方法亮点 | 任务/实验 |
|---|---|---|---|---|
| **1** | **Quick Bypass Mechanism of Zero-Shot Diffusion-Based Image Restoration** | 提出 **Quick Bypass Mechanism (QBM)**，在零样本图像恢复中通过从中间近似状态直接进入后期迭代，显著减少去噪步数；并配合 **Revised Reverse Process (RRP)** 对噪声权重进行再校准，提升随机性、减少“画面不协和”。 | - 通过预估的中间图像跳过前期迭代<br>- RRP 在噪声比例上做动态加权 | 在 ImageNet‑1K 与 CelebA‑HQ 上的 **超分辨率、去模糊、压缩感知** 三类任务均保持原有 PSNR/SSIM，迭代次数下降 30‑40%。 |
| **10** | **MPQ‑DMv2: Flexible Residual Mixed Precision Quantization for Low‑Bit Diffusion Models** | 为 **2‑4 bit 超低位宽** 扩散模型设计 **Flexible Z‑Order Residual Mixed Quantization**（二进制残差支路）以及 **Object‑Oriented Low‑Rank Initialization**，并引入 **Memory‑based Temporal Relation Distillation** 维持时序一致性。 | - 解决 outlier‑sensitive 量化问题<br>- 通过 LoRA 低秩初始化利用前置误差信息<br>- 在线时间感知像素队列实现跨帧蒸馏 | 在多种生成基准（如 CIFAR‑10、LSUN）下的 **FID** 与 **most‑likely sample quality** 均比上一代低 15‑25%，且 2‑bit 版仍能保持可接受的视觉质量。 |
| **26** | **CoT‑Diff: Let’s Reinforce T2I Generation Step‑by‑step** | 将 **Chain‑of‑Thought (CoT)** 形式的 **多模态大模型（MLLM）** 融入 **扩散去噪** 循环：每一步使用 MLLM 对当前图像状态进行布局评估并输出 **3D 语义布局 + 深度图**，再通过 **condition‑aware attention** 注入扩散模型，实现 **细粒度空间控制**。 | - 将语言推理与像素生成**同步**进行<br>- 动态更新布局，使复杂场景的 **空间一致性提升 34.7%** | 在 3D 场景合成基准中，与最优布局控制方法对比，显著降低对象相对位置误差。 |
| **29** | **A Training‑Free Style‑Personalization via SVD‑Based Feature Decomposition** | **无训练** 实现风格个性化：在扩散推理阶段对内部特征进行 **SVD** 分解，利用 **Principal Feature Blending**（用奇异值重构风格分量）和 **Structural Attention Correction**（基于内容注意力校正结构）完成 **风格迁移**。 | - 只在推理阶段加入轻量控制模块<br>- 通过奇异值直接操控风格信息 | 与微调后模型的 **style fidelity**、**prompt fidelity** 差距 < 5%，推理速度提升 2‑3×。 |

**共性**：以上工作均在 **扩散模型的推理阶段** 寻求 **算力/时间/位宽** 的突破，且都保持 **零样本或无微调** 的使用场景。**差异化** 在于：1) QBM 侧重 **迭代跳跃**；2) MPQ‑DMv2 攻击 **极低位宽量化**；3) CoT‑Diff 将 **语言推理** 嵌入每一步；4) SVD‑Style 则通过 **线性代数分解** 实现 **训练免费** 的风格控制。

---

### 2. 多模态内容生成与风格迁移

| 编号 | 论文标题 | 主要贡献 | 方法亮点 | 任务/实验 |
|---|---|---|---|---|
| **2** | **DreamPoster: A Unified Framework for Image‑Conditioned Generative Poster Design** | 首个 **图像‑条件海报生成** 框架，能够在保持 **内容忠实度** 的同时自适应 **分辨率 & 布局**。 | - 基于 **Seedream3.0** 的统一 T2I 核心<br>- **系统化数据标注流水线**，提供文本‑层级排版标注<br>- **渐进式训练** 让模型逐层掌握多任务生成 | 在内部 **PosterBench** 上的可用率 88.55%（对比 GPT‑4o 47.56%），并已上线 Bytedance 系列 App。 |
| **3** | **Domain Generalizable Portrait Style Transfer** | 通过 **密集语义对应** 与 **AdaIN‑Wavelet** 融合，实现 **跨域肖像风格迁移**，细粒度覆盖头发、眼睛、皮肤等局部。 | - 使用 **预训练模型 + 语义适配器** 构建语义对应并 **扭曲参考图像**<br>- **AdaIN‑Wavelet** 在潜空间混合低频（风格）与高频（内容）<br>- **双条件扩散模型 + ControlNet** 进一步精细化 | 在公开肖像风格数据集上对比 StyleGAN‑based、AdaIN 等基线，整体 **视觉质量 SSIM 提升 0.07**，并提供 **代码开源**。 |
| **25** | **DreamVLA: A Vision‑Language‑Action Model Dreamed with Comprehensive World Knowledge** | 将 **世界知识预测** 融入 **VLA**（视觉‑语言‑动作）循环，实现 **逆动力学建模**，提升机器人操作的成功率。 | - **动态区域引导** 的知识预测模块<br>- **块式结构化注意力** 防止动态/空间/语义信息相互泄漏<br>- **扩散‑Transformer** 生成条件动作分布 | 在 **CALVIN ABC‑D** 基准上 **成功率 76.7%**，真实机器人任务中表现优于同类 **image‑only** 方法。 |
| **33** | **Grounded Gesture Generation: Language, Motion, and Space** | 首个 **空间落地点** 与 **语言/动作** 同时建模的手势生成数据集与框架。 | - 人工合成的 **referential gesture** 数据 + **MM‑Conv** 实际对话数据<br>- 通过 **物理模拟器** 实现 **场景‑约束** 的合成与评估 | 为后续 **具备环境感知的交互体** 奠定基准，已发布 **7.7h** 同步多模态数据。 |
| **24** | **SFOOD: A Multimodal Benchmark for Comprehensive Food Attribute Analysis Beyond RGB with Spectral Insights** | 首个 **光谱+RGB** 食品属性大规模基准，覆盖 **甜度、重量、产地** 等 17 类属性。 | - 采集 **3,266 种食品** 的 **高光谱** 图像（2,351k 点）<br>- 实验室仪器测量 **甜度、重量** 作为标签<br>- 对比 **大模型** 与 **人类** 的属性预测差距 | 实验显示 **光谱信息** 对 **甜度、品质** 的判别提升显著；现有 **RGB** 大模型仍显乏力。 |

**共性**：这些工作均在 **“从单一图像/文字到多任务、多模态输出”** 的路径上推进：DreamPoster、DreamVLA、Grounded Gesture 将 **文本或语音** 与 **视觉** 融合生成 **结构化产出**（海报、动作、手势），而 **Domain‑Generalizable Portrait Style Transfer** 与 **SVD‑Style** 则专注 **风格/属性的细粒度控制**。显著趋势是 **逐层进化的训练策略**（渐进式、块式注意力）以及 **利用大语言/视觉模型的先验** 来降低标注成本。

---

### 3. 3D 重建、城市/场景生成与跨模态感知

| 编号 | 论文标题 | 主要贡献 | 方法亮点 | 实验/数据 |
|---|---|---|---|---|
| **4** | **MoReMouse: Monocular Reconstruction of Laboratory Mouse** | 首个针对 **C57BL/6 小鼠** 的单目密集 3D 重建网络；提供 **高保真合成数据集**。 | - **三平面 (triplane)** 表示 + Transformer 前馈网络<br>- **Geodesic‑based continuous correspondence embeddings** 为表面一致性提供语义先验<br>- 合成 **Gaussian mouse avatar** 的 **密集视角** 数据 | 在 **real‑world 小鼠视频** 上比 **OpenMVS、COLMAP** 等基线误差降低 30% 以上，重建细节在四肢、尾巴表现尤佳。 |
| **20** | **Sat2City: 3D City Generation from A Single Satellite Image with Cascaded Latent Diffusion** | 从单张卫星影像生成 **大尺度 3D 城市**，首次使用 **稀疏体素网格 + 潜在扩散** 双重表示。 | - **级联潜在扩散** 逐层恢复城市结构<br>- **Re‑Hash** 在 VAE bottleneck 处生成 **多尺度特征网格**<br>- **逆采样** 让外观平滑过渡 | 在自建 **SynthCity**（合成城市 + 高度图）上，生成的城市在 **几何完整度** 与 **纹理细节** 双项指标均优于现有 **NeRF‑style** 城市生成方法。 |
| **15** | **MambaFusion: Height‑Fidelity Dense Global Fusion for Multi‑modal 3D Object Detection** | 首次证明 **纯 Mamba 块** 能实现 **高效全局特征融合**，且通过 **height‑fidelity LiDAR 编码** 保留高度信息，提升摄像机‑LiDAR 融合检测。 | - 基于 **State‑Space Model (SSM)** 的 **线性注意力**<br>- **Voxel compression** 维持精确高度<br>- **Hybrid Mamba Block** 同时捕获局部与全局上下文 | 在 **nuScenes** 验证集上 NDS=75.0，超过使用高分辨率输入的多数方法且 **推理速度更快**。 |
| **13** | **DMAT: An End‑to‑End Framework for Joint Atmospheric Turbulence Mitigation and Object Detection** | 将 **大气湍流去噪** 与 **目标检测** 同时端到端优化，使用 **3D Mamba** 处理时空畸变。 | -
