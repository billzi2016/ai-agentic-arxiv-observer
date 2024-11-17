# 2024-11-15 · cs.CV · Part 1/1

> 论文数：99 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑11‑15 cs.CV 每日研究动态报告**  
（共 99 篇论文，约 9 k 字）  

---

## 1. 本日热点方向总览  

| 方向 | 关键技术 | 代表性论文 | 主要突破 |
|------|----------|------------|----------|
| **Diffusion · 逆问题 / 超分 / 内容控制** | 逆向噪声测量、Crafted Measurement、频谱增强、可训练提示 | ① DPS‑CM、④ Content‑Aware Generation、⑦ DiffFNO、⑨ Polarization Dehazing、⑜ Trajectory‑Explanation、⑥ CATE、⑩ JRadiEvo、⑪ GGAvatar、⑩⁶ DiffFNO、⑬ EAH、⑔ M‑SWG、⑦⁰ TaylorIR、⑪⁰ DR‑BFR | ① 通过在 **噪声测量** 上构造后验梯度，显著降低高频早期引入导致的逆问题误差；<br>⑦ 将 **Fourier Neural Operator** 融入扩散框架，提升任意尺度 SR 的频谱保真度；<br>⑧‑⑨ 将 **偏振光** 与 **物理扩散核** 结合，实现在雾/水下场景的高质量去雾；<br>⑬ EAH 在多层注意力中强化图像 Token 的 “attention‑sink”，快速抑制 LVLM 幻觉；<br>⑭‑⑮ M‑SWG 用 **滑动窗口遮挡** 进行训练‑无引导，提升大模型采样质量；<br>⑧⁰ TaylorIR 通过 **1×1 Patch Embedding + TaylorShift**，实现细粒度像素交互，显著降低注意力 O(N²) 成本。 |
| **对比学习 · 多模态/多视角表示** | 随机遮挡、语义视图、跨视角对齐、视觉条件、跨模态自监督 | ② OCL、Ⅷ Motion‑Grounded Video Reasoning、②² GSEditPro、③³ OSDiffST、④⁸ EVOKE、⑤⁴ MV‑UWMD、⑤⁹ CorrCLIP、⑥⁰ Multi‑Task AVAE、⑦⁶ GRUDE‑Net（未列出但属同类） | ② 通过 **随机遮挡** 生成语义级对比视图，仅用 **Patch‑Mask** 即实现高效概念学习；<br>Ⅷ 引入 **GROUNDMORE** 大规模问答–分割数据集，推动 **question‑driven** 动作推理；<br>②² 将 **SAM** 区域与 **Cross‑Attention** 结合，实现 **3D Gaussian Splatting** 的精准编辑；<br>③³ 通过 **Vision‑Condition** 模块对 **Stable Diffusion** 进行少样本多视角风格迁移；<br>④⁸ 使用 **多视图对比学习 + 患者特定提示**，提升胸片报告的多视角一致性；<br>⑤⁴ 强化 **Patch‑Correlation** 重建，显著提升 CLIP 零样本分割性能。 |
| **隐私 / 脱识别** | GAN、Diffusion、语义级遮挡 | ③ Face De‑identification Survey | 通过系统化分类（像素‑层、表征‑层、语义‑层）并量化 **隐私保护 vs. 实用性**，为后续 **Diffusion‑based 去标识** 指明方向。 |
| **无地图视觉导航** | Feudal Learning、记忆代理、WayNet、无RL/无odometry | ⑤ Memory Proxy Maps | 将 **视觉记忆投影** 编码为自监督 latent map，替代传统 **图‑结构 + 里程计**，在 Image‑Goal Navigation 中取得 SOTA。 |
| **医学/病理基础模型适配** | 概念锚点、信息瓶颈、跨模态提示 | ⑥ CATE、⑩ JRadiEvo、⑧⁶ EVOKE、⑧⁸ Multi‑Task AVAE | ⑥ 通过 **Concept‑Anchor** 与 **Information‑Bottleneck** 动态校准通用病理特征；⑩ 基于 **进化式模型融合** 只用 50 条日语标注即可匹配英文本体模型；⑧⁶ 引入 **多视图对比 + 病人症状** 进行胸片报告生成。 |
| **3D Gaussian Splatting & 实时渲染** | 长轴分裂、恢复感知剪枝、显式语义标签、密度控制 | ⑪ GGAvatar、⑭ GSEditPro、⑮ Efficient Density Control、⑯ SPARS3R、⑰ Oxford Spires、⑱ USP‑Gaussian | ⑪ 首次实现 **单目视频 → 服装分离 3D Gaussian Avatar**；⑭ 在 **ADC** 基础上加入 **Long‑Axis Split** 与 **Recovery‑Aware Pruning**，提升细节恢复与训练效率；⑱ 提供大规模 **LiDAR‑视觉** 基准，揭示 **3DGS** 仍在姿态外推方面的不足。 |
| **LLM · VLM · 多模态大模型解释性 & 跨模态幻觉抑制** | 注意力‑Sink、训练‑免费调优、视觉‑语言协同推理、步骤‑前置、概念驱动 Steering | ⑬ EAH、⑧⁸ VLA、⑨⁶ Fill‑in‑the‑Blanks、⑧⁰ Llama Guard 3 Vision、⑨⁸ LLaVA‑CoT、⑨⁹ VIC、⑩⁰ Debias‑LLM、⑩¹ VIC、⑨³ Vision‑Eagle Attention、⑨⁴ CoSAM | ⑬ 通过 **增强注意力头** 对 Image Token 的 “sink” 结构进行训练‑Free 调整，显著降低 MLLM 幻觉；⑧⁸ **视觉‑语言代理** 将 LLM 与检测器、分类器闭环，提高上下文一致性；⑨⁶ 将 **Mask‑to‑Markov‑Chain** 解释视作 **图遍历**，实现 **零训练** 交互式分割；⑨⁹ 引入 **Prompt‑Guided** 对抗姿态监测，提高 LLM 对不良内容的检测能力。 |
| **Few‑Shot · Open‑Set · 跨域适配** | Open‑Set‑Aware Meta‑Learning、伪开放样本、样式 Prompt、分布对齐 | ⑮ Unlocking Transfer Learning FSOSR、⑩⁵ Step‑SPT、⑩⁶ FedEvPrompt、⑨⁰ Domain‑Generalized SAM、⑨¹ SEAGULL | ⑮ 将 **Open‑Set‑Aware Meta‑Learning** 与 **Open‑Set‑Free Transfer** 结合，仅额外 1.5 % 训练时间即可在 mini‑ImageNet/ tiered‑ImageNet 实现 SOTA；⑩⁵ 在 **Style Prompt** 上做 **Step‑wise Distribution Alignment**，实现 **Source‑Free CDFSL**；⑨⁰ 通过 **Mask‑Based Feature Extractor** 与 **VLM** 对 ROI 进行无参考质量评估。 |
| **对抗攻击 · 防御** | 神经渲染、天气鲁棒、环境一致、物理‑场景嵌入 | ⑳ RAUCA、⑨⁶ PG‑ECAP、⑨⁸ Prompt‑Guided Adversarial Patch | ⑳ 引入 **E2E‑NRP** 将光照、天气信息显式嵌入渲染过程，提升车辆检测对抗伪装的跨天气鲁棒性；⑨⁶ **Prompt‑Guided** 利用 **Diffusion** 生成与环境自然融合的对抗补丁，兼顾攻防效果与视觉隐蔽性。 |
| **新数据集 · 基准 · 评估创新** | 大规模文本‑视频问答、局部文字检索、布局‑到‑图像、跨语言医学报告、历史文档布局 | Ⅷ GROUNDMORE、Ⅶ⁶ Partial Scene Text Retrieval、⑭⁸ MV‑UWMD、⑲ Diachronic Document Dataset、⑳⁵ Multi‑Task AVAE、⑲⁹ RETR、⑳⁶ GLM‑智能阅读 | GROUNDMORE 为 **运动推理 + 像素级分割** 提供首个 250K 掩码问答基准；Part‑Scene‑Text Retrieval 用 **MIL‑Rank** 解决缺少局部标注的检索；MV‑UWMD 通过 **层次互助蒸馏** 兼容全视角、子视角输出，提升多视角一致性；Diachronic 文档布局覆盖 1600‑2024 年 7 k 页，为 **历史文献自动重建** 奠基。 |

> **总体趋势**：  
> 1️⃣ **Diffusion + 物理/频谱约束** 已成为逆问题、超分辨率、去雾、去标识等任务的核心技术。  
> 2️⃣ **对比学习** 正从单模态自然图像向 **多视角/跨模态** 扩展，配合 **大语言模型（LLM）** 进行 **多模态提示** 与 **知识蒸馏**。  
> 3️⃣ **隐私、去标识与对抗防御** 逐步从 **GAN** 向 **Diffusion** 迁移，强调 **可解释/可控** 的生成过程。  
> 4️⃣ **3D Gaussian Splatting** 与 **NeRF** 竞争激烈，关注 **密度控制、显式语义分割、跨视角一致**。  
> 5️⃣ **LLM / VLM** 的 **幻觉、偏见、解释性** 成为热点，出现了 **注意力‑Sink、训练‑Free 调整、跨模态推理链** 等新手段。  
> 6️⃣ **少样本/开放集** 与 **跨域适配** 趋向 **Prompt‑tuning、分布对齐、概念锚点**，实现 **数据高效** 与 **任务通用**。  

---

## 2. 生成模型与逆问题：Diffusion 的新范式  

| # | 题目 | 核心方法 | 解决的关键问题 | 实验/数据 |
|---|------|----------|----------------|-----------|
| **①** | **Enhancing Diffusion Posterior Sampling for Inverse Problems by Integrating Crafted Measurements** (DPS‑CM) | 在 **后验梯度** 中使用 **Crafted Measurement**（由逆向去噪产生的噪声观测），而非传统的原始退化图像。 | 传统后验采样在早期就引入高频信息，导致累积误差；通过 **噪声测量** 软化先验‑观测对齐。 | 在 **高
