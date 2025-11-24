# 2025-11-23 · cs.CV · Part 1/1

> 论文数：70 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑11‑23 cs.CV 研究动态报告  

**报告撰写原则**  
- 完全基于摘要内容，绝不杜撰。  
- 专有名词、模型、数据集保持原英文写法。  
- 结构化呈现：热点方向 → 代表性工作 → 关键创新 → 实验与应用。  
- 为非专业读者提供简要科普解释。  

---

## 1. 热点方向概览  

| 方向 | 涉及论文 (编号) | 关键关键词 |
|------|----------------|------------|
| **多模态理解与生成** | 5、19、22、27、45、68、70 | AR‑Diffusion、Layout‑Control、Prompt‑Alignment、结构化输出 |
| **视频推理、预测与编辑** | 2、4、9、21、46、47、57、60 | Plan‑then‑Verify、Diffusion Noise Optimization、Anchor‑Token、Video‑Relighting、感知‑推理解耦 |
| **3D 场景重建、几何与物理属性** | 3、12、24、31、34、36、41、59、62 | LiDAR Scene Flow、Gaussian Splatting、跨视点对齐、物理属性估计 |
| **医学影像重建、分析与安全** | 1、8、15、16、17、35、56、61、65、66 | qMRI 重建、PHI 遮蔽、脑卒中分类、Stereo 校准、血管分割、MRI 高保真、肿瘤合成 |
| **模型效率、压缩与轻量化** | 10、44、50、51、52、69 | Diffusion Distillation‑Adaptation、Zero‑Shot Upsampling、边缘 AI、Continual Learning、低秩展开 |
| **数据集与基准建设** | 6、7、11、18、20、23、29、30、33、38、43、48、58、69 | Satellite‑Video Tracking、Implicit World‑Knowledge、Roadside VQA、Poster Layout、UAV Multi‑Modal、LMM 解释、ViMix‑14M、双视角 X‑ray、中文 VideoQA、Event‑Bench、逆问题采样、跨模态对应 |
| **安全、隐私、可解释性** | 8、39、40、42、67、70 | PHI 防泄漏、增量伪造检测、感知‑奖励、机器忘记、物理对抗补丁、轻量 Capsule 网络 |

下面对每个方向进行深入阐述，并逐篇解析核心贡献与创新点。

---

## 2. 多模态理解与生成  

### 2.1 共性趋势  
- **统一框架**：多数工作尝试在同一网络里兼顾**语义理解**（语言/文本）与**高保真图像/视频生成**，通过**AR‑Diffusion**、**Layout‑Controlled** 或 **Prompt‑Alignment** 机制实现双向交互。  
- **结构化输出**：从文字到图片的生成不再仅仅关注像素质量，而更强调**空间布局（layout）**、**对象身份一致性**以及**对用户偏好的对齐**。  

### 2.2 代表性工作  

| 编号 | 题目 | 创新点 | 任务/数据集 | 实验亮点 |
|------|------|--------|--------------|----------|
| **5** | **MammothModa2** | **AR‑Diffusion**：先用自回归（AR）模块进行离散语义规划，再用单流 **Diffusion Transformer (DiT)** 解码高分辨图像；加入 **AR‑Diffusion Feature Alignment** 让离散向连续的表示平滑对齐。 | 文本‑到‑图像、指令式编辑 | 在 **GenEval** (0.87)、**DPGBench** (87.2)、**ImgEdit** (4.06) 上与专门的理解模型 Qwen3‑VL‑8B 持平，且仅使用 60 M 监督样本，无需外部生成器。 |
| **19** | **ConsistCompose** | 将 **布局坐标直接嵌入语言提示**，实现 **LELG（Linguistic‑Embedded Layout‑Grounded）**；提供 3.4 M 带布局标注的 **ConsistCompose3M** 数据集。 | 多实例图像合成（COCO‑Position、MS‑Bench） | 在空间准确度上大幅提升，同时保持身份保真与通用多模态理解。 |
| **22** | **MagicWand** | 基于 **UniPrefer‑100K**（100 K 图像/视频+偏好描述）构建的 **通用偏好对齐 Agent**，实现 **Prompt 增强、生成‑评估闭环**；配套 **UniPreferBench**（120 K 评价标注）衡量偏好对齐。 | 跨模态图像/视频生成 | 在多任务实验中持续超越基线，证明对用户偏好建模的有效性。 |
| **27** | **Synthetic Curriculum (CompGen)** | 用 **Scene Graph** 定义 **难度指标**，基于 **GRPO** 的强化学习自适应 **难度递增** curriculum；适用于 **Diffusion** 与 **Auto‑Regressive** T2I。 | 组合式文本‑图像生成 | 通过“易‑到‑难”采样策略显著提升模型对复杂对象关系的合成能力。 |
| **45** | **AttnRegDeepLab** | 双分支 **MTL**：视觉分割 (DeepLabV3+ + Attention Gates) + 质量回归 (Multi‑Scale Regression Head)；使用 **两阶段解耦训练** 与 **基于范围的损失** 兼顾解释性与计量精度。 | 胚胎分割与碎片分级 | 达到 **Dice = 0.729**，同时提供可解释的注意力可视化。 |
| **68** | **SO‑Bench** | 结构化输出评估基准，覆盖 **UI、自然图、文档、图表** 四大视觉域；提供 **6.5 K JSON schema** 与 **1.8 K 图片‑Schema 对**。 | 多模态 LLM 结构化生成 | 发现现有模型在遵循 schema 方面仍有显著差距，推动后续模型朝向“结构化思考”。 |
| **70** | **DL‑CapsNet** | 深层 **Capsule Network** + **Capsule Summarization** 层降低参数量；兼顾 **高精度** 与 **轻量化**，适用于类别众多的复杂数据集。 | 通用图像分类 | 在保持高准确率的同时实现更快的训练/推理。 |

### 2.3 小结  

- **统一 AR‑Diffusion** 与 **Layout‑Control** 正在成为跨模态生成的核心技术路线。  
- **偏好对齐**（MagicWand）和 **结构化输出评估**（SO‑Bench）显示业界已将 **用户意图** 与 **机器生成质量** 结合得更紧密。  
- 这些工作对 **文本→图像/视频** 的实用化（如指令式编辑、交互式合成）提供了明确技术路径。

---

## 3. 视频推理、预测与编辑  

### 3.1 共性趋势  
- **计划‑验证分离**（Plan‑then‑Verify）被证实能缓解 egocentric 视频中视角漂移与信息缺失的难题。  
- **扩散模型** 通过 **噪声调节**、**负向提示** 或 **感知奖励** 成为高质量视频编辑与去噪的强大工具。  
- **感知‑推理解耦**（Decouple Perception from Reasoning）被提出，用以提升模型对视觉证据的可验证性，减少幻觉。  

### 3.2 代表性工作  

| 编号 | 题目 | 关键创新 | 任务/数据集 | 结果亮点 |
|------|------|----------|------------|----------|
| **2** | **EgoVITA** | **Plan‑then‑Verify**：先生成 **ego‑plan**（第一视角动作序列），再用 **exo‑verification**（第三视角一致性）；使用 **GRPO** 双重奖励。 | Egocentric 视频推理（EgoBlind、EgoOrient） | 超越 Qwen2.5‑VL‑7B **+7.7**、**+4.4** 分数，且仅需 47 k 训练样本。 |
| **4** | **SAVi‑DNO** | 在 **Diffusion** 视频预测中仅对 **噪声** 进行在线优化（Parameter‑Free），保持模型权重冻结；引入 **Ego4D** 连续流适配评估。 | 连续视频预测（Ego4D、OpenDV‑YouTube、UCF‑101） | 在 **FVD/SSIM/PSNR** 上显著提升，验证了 **噪声层适配** 的有效性。 |
| **9** | **Point‑to‑Point** | 引入 **anchor tokens**（稀疏运动点）作为 **可迁移的运动表示**，利用视频扩散模型的先验生成关键点轨迹。 | 视频编辑（保持运动连贯性） | 在编辑与运动保真度上均优于之前的基于布局或隐式运动的方案。 |
| **21** | **FlowPortal** | **Residual‑Corrected Flow** 将普通光流模型转化为可编辑的 **视频 relighting + 背景替换** 流程；提供 **Decoupled Condition Design** 与 **High‑Frequency Transfer**。 | 视频光照重渲染 | 在时序一致性、结构保持与光照自然度上实现 **training‑free** 的高效编辑。 |
| **46** | **DPL** | 明确将 **感知证据** 与 **推理文本** 解耦，通过 **固定格式的感知单元**（时间戳+视觉描述）进行独立监督；配合 **Factual‑Aware Evaluator**。 | 视频问答（如 MathVerse） | 在 3B/7B 规模模型上分别提升 **+9.7%** 与 **+6.6%**，显著降低幻觉。 |
| **57** | **Zero‑Shot Video Deraining** | 利用 **预训练 Text‑to‑Video Diffusion**，通过 **负向提示 + Attention Switching** 将雨的概念从潜在空间中抹除；无需任何有标签或合成数据。 | 真实雨天视频 | 与传统配对方法相比在视觉保真度和通用性上取得 **显著提升**。 |
| **60** | **Zero‑Reference Low‑Light + Deblurring** | 基于 **Visual Autoregressive (VAR)** 模型，使用 **VLM‑derived 可视性/模糊评分** 进行 **曲线调制** 与 **相位域递归**；全 **无监督**。 | 低光+模糊图像 | 在多个基准上达到最新的 **SOTA**。 |

### 3.3 小结  

- **计划‑验证** 与 **噪声/注意力层适配** 成为解决 **视角不确定** 与 **连续流数据** 的关键技巧。  
- **感知‑推理分离**（DPL）和 **感知奖励**（PEARL）为 **多模态大模型** 的可靠性提供了新的评估与训练范式。  

---

## 4. 3D 场景重建、几何与物理属性  

### 4.1 共性趋势  
- **跨传感器、跨数据集训练** 已被证实可显著提升 **低层任务**（如 scene flow、点云重建）的迁移能力。  
- **Gaussian Splatting** 从 **静态渲染** 扩展到 **动态图、属性估计、编辑**，配套 **无优化、实时** 的高速实现。  
- **跨模态（2D→3D）** 通过 **Joint‑Embedding Predictive Architecture** 或 **跨视点对应** 有效降低对大规模 3D 数据的依赖。  

### 4.2 代表性工作  

| 编号 | 题目 | 关键创新 | 任务/数据集 | 关键结果 |
|------|------|----------|------------|----------|
| **3** | **UniFlow** | 跨多数据集（Waymo、nuScenes、
