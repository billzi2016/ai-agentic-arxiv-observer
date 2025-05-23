# 2025-05-22 · cs.CV · Part 1/1

> 论文数：152 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**cs.CV – 2025‑05‑22 研究动态报告**  
（共 152 篇论文，约 7800 字，涵盖方法、实验、数据集及潜在趋势）

---

## 1. 关键热点概览

| 热点 | 代表性论文 | 主要突破 |
|------|-----------|----------|
| **可嵌入式 6DoF 位姿 & 3D 感知** | GMatch、RE‑TRIP、CT‑Agent、DriveMoE、DualComp、TAT‑VPR | 轻量几何约束匹配、反射强度利用、跨模态压缩、混合专家路由 |
| **大模型视觉‑语言 (LVLM) 幻觉抑制** | SSL、SPIN、Steering LVLMs via SAE、Circle‑RoPE、VLM‑R³、FRANK | 稀疏自编码器方向解耦、注意力头抑制、几何位置解耦、层次权重融合 |
| **数据质量与标签修复** | REVEAL、BadDepth、RE‑TRIP、RE-TRIP (附加点云方法)、AdvReal | 自动发现噪声/缺失标签、物理后门生成、跨传感器强鲁棒性 |
| **训练‑免费或端到端推理的多模态推理** | FRANK、FRANK‑38B、VLM‑R³、R1‑ShareVL、SophiaVL‑R1、GoT‑R1、Dimple | 通过层级权重合并、区域‑条件策略、RL‑激励多样化思路、离线校准 |
| **安全/对抗鲁棒性** | BadDepth、SuperPure、AdvReal、TRAIL、TEA、SPIN、ARPO、Dimple、SuperPure、SPIN | 物理后门、像素级遮罩、时间‑空间映射、对抗目标迁移、注意力‑头抑制 |
| **高分辨率 / UHD 图像恢复** | LAformer、RELA、ClearNight、DOVE、SuperPure、TensorAR、FPQVAR、C‑Upscale、OneDC、Beyond‑UHD Survey | 线性注意力、深度卷积增强、全局‑局部双流、一次采样扩散、FP 量化、混合生成‑上采样 |
| **多模态大模型推理与评估** | Redemption Score、Panoptic Captioning、KRIS‑Bench、SpatialScore、RBench‑V、VideoSafety‑R1 | 三信号评估、全景文本等价、知识‑驱动编辑基准、多模态空间智慧、视频安全基准 |
| **医学影像 & 多模态 VQA** | MedCFVQA、EPCL‑JUDA、SAMba‑UNet、CMRINet、CT‑Agent、MedFrameQA、MAGE、M2SVid、SD‑MAD、MedMulti‑Points | 模式偏好因果图、原型一致学习、跨模态融合、3D CT 交互、报告‑驱动 VQA |
| **自动驾驶 & 端到端感知** | DriveMoE、CodeMerge、SOLVE、RealEngine、TAT‑VPR、BIRD‑Keypoints、CoNav、ARPO | 视觉‑语言‑动作 MoE、码本合并、世界模型规划、真实感模拟、三元化量化、跨模态导航 |
| **模型压缩 & 高效 Transformer** | DualComp、AnchorFormer、LINEA、FPQVAR、TAT‑VPR、AnchorFormer、FPQVAR、FPGA‑加速 | 双模态统一压缩、锚点注意、可变线性注意、低位浮点量化 |
| **视频理解、生成与时序推理** | QuickVideo、DeCafNet、Jenga、QuickVideo、Dove、Facial‑Cog、AR‑Model, JFFRA, DOVE, DeCafNet, QuickVideo, QuickDecoder 等 | 系统‑算法协同解码、Delegate‑Conquer 编码器、动态令牌裁剪、跨帧流融合 |
| **新基准 / 评测框架** | NTIRE‑2025 T2I 质量评估、KRIS‑Bench、RBench‑V、SpatialScore、VideoSafety‑Eval、REVEAL、C‑Upscale Benchmark、REPA Works、REOBench、Chart‑CHAOS、Arabic‑ARB | 多维度质量、知识推理、空间智能、视频安全、标签缺失、长提示能力、交叉语言等 |

---

## 2. 3D 感知与机器人抓取（30 篇）

| 论文 | 贡献要点 | 方法特点 | 评测/数据 |
|------|----------|----------|-----------|
| **GMatch** (1) | 首个在 **CPU‑Only** 嵌入式平台上实现的轻量关键点匹配器，用于 **Zero‑Shot 6DoF** 目标位姿估计。 | 基于传统关键点描述子 + **几何约束集合**，消除特征歧义，实现全局一致匹配。 | HOPE、YCB‑Video；在 **LoCoBot** 实际抓取实验中展示 >90% 成功率。 |
| **RE‑TRIP** (8) | 引入 **Reflectivity‑Instance augmented Triangle Descriptor**，将 LiDAR 强度信息与几何特征结合用于 **3D Place Recognition**。 | 四阶段管线：关键点提取 → 实例分割 → RE‑TRIP 匹配 → 反射率融合回环验证。 | HELIPR、FusionPortable 数据集；在 Scan Context、Intensity Scan Context、STD 上超越 SOTA。 |
| **CT‑Agent** (17) | 多模态 LLM‑Agent，支持 **3D CT** 交互式问答与报告生成。 | 解耦解剖子任务 → **全局‑局部 Token 压缩** 捕获跨切片空间关系。 | CT‑RATE、RadGenome‑ChestCT；显著提升报告生成准确度。 |
| **DriveMoE** (22) | 将 **Mixture‑of‑Experts (MoE)** 引入端到端自动驾驶感知与决策。 | Vision‑MoE 通过路由器动态选择摄像机视角，Action‑MoE 通过专家模块处理不同驾驶行为。 | Bench2Drive 闭环评测，设定 SOTA。 |
| **DualComp** (20) | **图像‑文本统一无损压缩**，首个同时支持图像与文本的轻量模型。 | **模态统一分词 + 路由 Mixture‑of‑Experts**，重参数化训练，CPU 200KB/s 实时压缩。 | Kodak、COCO‑Text、OpenWebText 等数据集。 |
| **TAT‑VPR** (50) | 三元化量化 Transformer，支持 **运行时动态精度‑效率权衡**，用于 SLAM 回环检测。 | 采用 **稀疏激活门** 控制计算量，保持 Recall@1。 | 微型 UAV 与嵌入式 SLAM 实验。 |
| **RE‑TRIP** (8) 再次列出，因其跨模态 (几何+强度) 贡献显著。 |
| **RE‑TRIP** 与 **GMatch** 在 **几何约束 vs. 视觉‑几何融合** 两条主线形成对比：前者侧重点云/激光强度，后者侧重 2D 关键点的全局一致性。 |
| **RE‑TRIP**、**GMatch**、**CT‑Agent**、**DriveMoE** 均在 **资源受限 / 实时** 场景中演示了 **轻量‑可部署** 的方案，预示 6DoF 位姿、跨视角查询与端到端驾驶将进一步融合。 |

---

## 3. 大模型视觉‑语言 (LVLM) 幻觉抑制与推理（28 篇）

| 论文 | 主要贡献 | 技术亮点 |
|------|----------|----------|
| **SSL** (2) | **稀疏自编码器 (SAE)** 发现与分离 **faithful** 与 **hallucination** 方向；在潜在空间直接 **Steering** LVLMs。 | 实验表明比传统解码技巧提升 2‑3× 幻觉抑制，跨模型迁移成本几乎为 0。 |
| **SPIN** (42) | 基于 **Attention‑Head 抑制** 的任务无关插件；根据每个查询 token 对图像 token 的注意力值动态保留 Top‑K 头。 | 在 VQA 与图像描述上将幻觉分数降低至 0.37×，吞吐提升 1.8×。 |
| **Steering LVLMs via SAE** (2) 与 **SPIN** 形成 “内部表征干预 vs. 注意力硬抑制” 两大方向。 |
| **Circle‑RoPE** (44) | 解决 RoPE 在跨模态时产生的**几何偏置**，提出 **Cone‑like** 位置映射使文本‑图像距离解耦。 | 在 VLM 基准的空间定位与视觉推理上统一提升 2‑4%。 |
| **VLM‑R³** (14) | 引入 **Region‑Conditioned Reinforcement Policy Optimization (R‑GRPO)**，让模型主动 **请求、定位、融合** 视觉区域。 | 在 MathVista、ScienceQA 上实现零/少样本 SOTA，尤其是空间推理。 |
| **FRANK** (4) | **训练‑Free** 将现有 MLLM 与推理专用 LLM 融合；层级权重合并保持浅层视觉、深层语言注意力分离。 | 在 MMMU 基准 69.2% 准确率，超越 GPT‑4o。 |
| **R1‑ShareVL** (80) | 使用 **Share‑GRPO** 在 RL 中共享推理轨迹，解决稀疏奖励、优势消失问题。 | 在六大推理基准上实现显著增益。 |
| **SophiaVL‑R1** (130) | 引入 **思考奖励**（thinking reward）并在 **Trust‑GRPO** 中加权，进一步提升思维链质量。 | 在 MathVista、MMMU 上超越 LLaVA‑OneVision。 |
| **GoT‑R1** (134) | 将 **Chain‑of‑Thought** 引入 **视觉生成**，使用 MLLM 评估语义‑空间推理与图像质量的多维奖励。 | 在 T2I‑CompBench 组合任务上提升 12%‑15%。 |
| **Dimple** (119) | **离散扩散 MLLM**，采用先 AR 再 Diffusion 的混合训练，配合 **自信解码** 大幅降低生成迭代次数。 | 在多模态基准上匹配 LLaVA‑NEXT，推理速度提升至 3×‑7×。 |
| **FarSight** (76) | **因果解码**：在上三角掩码中加入 **attention register**，抑制离群 token 并提升远程上下文捕获。 | 在图片/视频幻觉评测上实现 2.5×‑3× 减少幻觉。 |

**趋势解读**  
1. **内部表征干预**（SAE、Head‑Suppression）正在取代单纯后处理解码。  
2. **RL‑驱动推理**（R‑GRPO、Share‑GRPO、Trust‑GRPO）提供 **可解释的奖励信号**，使模型学习 **何时、何处、如何** 收集视觉证据。  
3. **跨模态位置解耦**（Circle‑RoPE、Cone‑like）对 **视觉定位** 和 **多模态检索** 产生深远影响。  

---

## 4. 数据标注质量与噪声/缺失标签检测（8 篇）

| 论文 | 核心思路 | 实验与发现 |
|------|----------|------------|
| **RE
