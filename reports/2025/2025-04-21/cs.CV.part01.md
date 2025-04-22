# 2025-04-21 · cs.CV · Part 1/1

> 论文数：77 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑04‑21 计算机视觉（cs.CV）每日研究动态报告**  
*共 77 篇论文（第 1/1 部分）*  

---

## 一、整体概览与热点方向  

| 方向 | 涉及篇数 | 核心技术/概念 | 应用场景 |
|------|----------|----------------|----------|
| **1. 大模型/多模态融合** | 15 | Vision‑Language Models (VLM)、Large Multimodal Models (LMM)、跨模态图推理、prompt/adapter、校准 | 图文检索、视觉推理、视频理解、医学影像、自动驾驶 |
| **2. Diffusion 模型的多元化扩展** | 22 | 扩散控制、低光增强、云去除、版权水印、图像恢复、3D 生成、医学跨模态翻译、反射渲染 | 远程感知、低光摄影、版权保护、图像超分/去噪、3D 内容创作 |
| **3. 数据高效利用与蒸馏** | 9 | 数据蒸馏、分布感知蒸馏、在线过滤、迁移学习、无标注/弱标注学习 | 图像恢复、视频‑文本流、时序动作定位、终身 ReID、视频质量评估 |
| **4. 轻量化与高效网络** | 6 | ECViT、VRF‑DETR、可变感受野、K‑AN卷积、局部‑全局注意力融合 | 实时驾驶监控、无人机检测、航空遥感、低功耗嵌入式 |
| **5. 医学/生物影像专用** | 7 | MIL‑Dropout、乳腺 MRI 密度、医生眼动、DXA 骨折风险、热成像深度估计、体内‑体外注册 | 病理切片 WSI、乳腺癌风险评估、骨折预测、手术辅导 |
| **6. 3D 建模与动画** | 8 | 3D Gaussian、动态纹理、可控 3D 生成、动画驱动、扫描编辑、场景重建 | 虚拟人物、动画角色、交互式数字环境 |
| **7. 视觉推理与基准** | 7 | FG‑BMK、VisuLogic、All‑Angles、CAPTURe、IV‑Bench、Mood Space、LongPerceptualThoughts | 细粒度问答、空间推理、计数、对话式生成、长链思考 |
| **8. 安全、鲁棒与对抗** | 4 | 快速视频对抗训练、DSPO‑人类偏好、Gaussian Shading++、Manifold Bias检测 | 视频鲁棒性、真实‑感知超分、版权水印、生成图像检测 |
| **9. 其它创新** | 5 | 机器人‑IoT知识蒸馏、光学字符识别扰动指南、插入‑Anything、低光‑Diffusion‑Transformer、动态版面规划 | 农业检测、OCR 实际环境、图像插入、低光增强、文本‑视频生成 |

> **总体趋势**：  
> 1. **大模型+多模态** 正在成为解决弱监督、跨任务需求的主流手段，围绕 **prompt、adapter、校准、推理基准** 的研究激增。  
> 2. **Diffusion 模型** 已从纯生成任务扩展到 **图像恢复、去噪、跨模态翻译、物理约束渲染、版权防护** 等实用场景，且出现 **训练‑free、控制‑prompt、频谱调制** 等新技巧。  
> 3. **数据效率**（蒸馏、在线过滤、弱标注伪标签）被广泛用于 **视频‑文本流、医学图像、终身学习**，显著降低算力需求。  
> 4. **轻量化架构**（ECViT、VRF‑DETR、KAN‑卷积）在 **资源受限的 UAV、实时监控、边缘 AI** 中展示了 **计算‑性能 Pareto** 的新平衡。  
> 5. **视觉推理基准** 正在从 **单图像问答** 向 **多视角、跨模态、计数‑遮挡** 转变，揭示现有 LVLM 在视觉推理方面仍有显著缺口。  

---

## 二、代表性工作详解（按方向划分）

### 1. 多模态大模型及视觉‑语言校准  

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 任务/数据集 |
|------|----------|----------|----------|--------------|
| 7 | **Object‑Level Verbalized Confidence Calibration in Vision‑Language Models via Semantic Perturbation** | 提出 **CSP** 框架，用高斯噪声扰动关键目标区域，构建视觉不确定性 ↔ 口头置信度映射 | 两阶段：监督微调 + 偏好优化 | 主流 VLM 基准，显著提升置信度校准与整体性能 |
| 16 | **GenCLIP: Generalizing CLIP Prompts for Zero‑shot Anomaly Detection** | 多层次 Prompt 与双分支推理提升 ZS‑AD 的通用性与类别专一性 | Multi‑layer prompting + dual‑branch (视觉增强 & query‑only) + 文本过滤 | 多种异常检测任务，保持 CLIP 零样本能力 |
| 24 | **Benchmarking Large Vision‑Language Models on Fine‑Grained Image Tasks** | 建立 **FG‑BMK** 基准（1.01 M 问题 / 0.33 M 图像），系统评估 LVLM 在细粒度识别、特征表征等方面 | 人类/机器双视角评估，解析训练范式、模态对齐、扰动鲁棒性 | 12 种 LVLM/VLM，提供未来模型设计指引 |
| 59 | **VisuLogic: A Benchmark for Evaluating Visual Reasoning in Multi‑modal Large Language Models** | 首个专注 **视觉中心** 推理的基准，1000 题目覆盖量化、空间、属性比对等 | 人类‑验证题目、分析常见失误 | 多数 MLLM（GPT‑4V、Gemini‑2.0‑Flash 等）均低于 30% |
| 60 | **Seeing from Another Perspective: Evaluating Multi‑View Understanding in MLLMs** | **All‑Angles Bench**（2100+ Q/A）评价跨视角几何一致性 | 六大任务（计数、属性、相对距离/方向、操作、摄像机姿态） | 27 种 MLLM，显露跨视角推理显著不足 |
| 70 | **IV‑Bench: A Benchmark for Image‑Grounded Video Perception and Reasoning in Multimodal LLMs** | 首个评估 **图像‑引导视频** 认知的基准，2585 条查询，13 类任务 | 对比开放/闭源模型，探讨帧数、分辨率等因素 | 近 30 种 MLLM，最高 28.9% 准确率 |
| 73 | **CAPTURe: Evaluating Spatial Reasoning in Vision Language Models via Occluded Object Counting** | 通过遮挡计数任务检验 VLM 对 **未见空间关系** 的推理能力 | 两套真实/合成数据，分析遮挡对计数影响 | GPT‑4o、Intern‑VL2、Molmo、Qwen2‑VL 均表现不佳 |
| 62 | **LongPerceptualThoughts: Distilling System‑2 Reasoning for System‑1 Perception** | 生成 30K 长链思考数据，训练感知模型提升系统‑2 推理 | 三段数据合成：可验证问答 → 简短 CoT → 长思考 | 7+ 视觉任务基准，平均 +3.4 分提升 |
| 52 | **Zero‑Shot, But at What Cost? Unveiling the Hidden Overhead of MILS's LLM‑CLIP Framework for Image Captioning** | 揭示 MILS 多步迭代带来的计算开销，与单步 BLIP‑2、GPT‑4V 对比 | 量化时间/算力成本，质疑迭代式零样本方案的实际效益 | Image captioning 零样本基准 |

**共同趋势**：  
- **置信度校准** 与 **人类偏好对齐** 逐步成为提升模型可信度的关键方向。  
- **多层 Prompt、双分支** 成为提升 **Zero‑shot** 能力的有效手段。  
- **评估基准** 从单一任务转向 **跨视角、跨模态、空间推理**，为后续模型提供明确改进目标。

---

### 2. Diffusion 模型在各种任务的扩展  

| 编号 | 论文标题 | 关键创新 | 适用任务 | 主要实验/数据集 |
|------|----------|----------|----------|----------------|
| 2 | **DC4CR: When Cloud Removal Meets Diffusion Control in Remote Sensing** | **Diffusion Control** 与 **prompt‑driven** 云去除；低秩适配 + subject‑driven 生成 | 遥感云去除 | RICE、CUHK‑CR，取得 SOTA |
| 4 | **ECViT** | CNN‑Transformer 混合、局部‑Attention + 多尺度金字塔 | 图像分类（高效 ViT） | 多种分类基准 |
| 5 | **Distribution‑aware Dataset Distillation for Efficient Image Restoration (TripleD)** | 预训练 ViT 评估样本复杂度 → 两阶段蒸馏（简‑难样本） | 多任务/全能图像恢复、4K 超清 | 多个恢复基准，8h 训练达 500×资源节省 |
| 19 | **TWIG: Two‑Step Image Generation using Segmentation Masks in Diffusion Models** | 先生成分割掩码，再在 **避开形状** 的条件下生成图像，抑制版权复制 | 版权保护、避免 source copying | 与现有水印/元数据方法对比，显著降低结构相似度 |
| 20 | **PIV‑FlowDiffuser** | 迁移学习的 **FlowDiffuser**（光流→PIV） + 上采样 2× | 粒子图像测速 (PIV) 降噪 | Sintel、KITTI 预训练 → PIV 数据集，AEE 降 59.4% |
| 21 | **3D Gaussian Head Avatars with Expressive Dynamic Appearances** | **Tensorial 表示** + 三平面静态 + 1‑D 动态特征线，实时渲染、存储轻量 | 3D 头像（表情） | 实验显示渲染实时、存储显著降低 |
| 22 | **Cyc3D: Fine‑grained Controllable 3D Generation via Cycle Consistency** | **循环一致** 两级约束（视图‑一致、条件‑一致） | 条件 3D 生成（边缘、草图） | PSNR 提升 +14.17%（edge） |
| 23 | **RealisDance‑DiT** | 基于大模型 Wan‑2.1，仅微调少量层、低噪声 warm‑up、large‑batch‑small‑iter | 开放场景角色动画 | 在 TikTok、UBC 等数据上显著领先 |
| 28 | **Gaussian Shading++** | 双通道水印 + 误差纠错码 + 噪声信道软判决 + 公钥签名 | Diffusion 模型版权水印的部署版 | 在多种参数/攻击下保持无性能损失、强鲁棒 |
| 29 | **DyST‑XL** | **训练‑free** 动态布局规划 + Dual‑Prompt Attention + Entity‑Consistency 约束 | 组合文本‑到‑视频生成 | 基于 CogVideoX‑5B，显著提升实体一致性 |
| 32 | **Structure‑guided Diffusion Transformer for Low‑Light Image Enhancement (SDTL)** | Wavelet 压缩 + Structure‑Enhancement Module + 结构导向注意块 | 低光图像增强 | 多个低光数据集达到 SOTA |
| 34 | **VistaDepth** | **Latent Frequency Modulation** + **BiasMap** 适应远距深度 | 单目深度估计（Far‑range） | 在 UCF‑101、HMDB‑51 相关实验显示远距细节大幅提升 |
| 44 | **Acquire and then Adapt:
