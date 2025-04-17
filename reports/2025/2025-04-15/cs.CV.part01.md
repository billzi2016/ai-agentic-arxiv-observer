# 2025-04-15 · cs.CV · Part 1/1

> 论文数：106 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑04‑15 cs.CV 每日研究动态报告  
**共 106 篇论文**（第 1 页 / 共 1 页）  

> 本报告严格依据稿件摘要撰写，未进行任何虚构或推断。所有模型、数据集、方法名称均保留原英文写法，兼顾专业性与科普性，帮助非专业读者快速把握当天的计算机视觉前沿动向。  

---

## 1. 总体概览  
| 方向 | 论文数量 | 代表性工作 | 关键技术/趋势 |
|------|----------|-----------|----------------|
| 多模态视觉‑语言模型 (VLM) 与评测 | 13 | **Visual Language Models show widespread visual deficits on neuropsychological tests**、**Can Vision‑Language Models Understand and Interpret Dynamic Gestures from Pedestrians?**、**QAVA**、**LVLM_CSP** | ① 系统化的认知/心理学测评 → 发现 VLM 在低层视觉概念上的系统缺陷；② 零样本姿态/手势理解仍极其薄弱；③ 基于 token‑pruning、注意力稀疏化的攻击/防御研究日益成熟。 |
| 扩散模型（Diffusion）在生成、感知与加速 | 12 | **GaSLight**、**OmniVDiff**、**InterAnimate**、**NormalCrafter**、**ARD**、**AD‑T** 等 | ① 将扩散模型与传统几何约束结合（光照、3D 动作、法线等）；② 通过**自回归蒸馏**、**低秩适配**、**频率约束**显著降低采样步数；③ 扩散模型作为“感知前置”在对抗净化、跨模态融合等任务中表现突出。 |
| 遥感／卫星数据的 AI 应用 | 10 | **Rainy**、**LightFormer**、**RestorMixer**、**TerraMind**、**TerraMesh**、**SAR‑to‑RGB Translation**、**K‑means Enhanced Density Gradient Analysis**、**DRIFT**、**DamageCAT**、**Lightning‑related** | ① 多源时空数据集（Rainy、TerraMesh）大幅降低标注成本；② 轻量解码器、混合 CNN‑Transformer‑Mamba 架构（LightFormer、RestorMixer）实现边缘实时分割；③ 跨模态翻译（SAR→RGB）与生成式遥感（TerraMind）开启 “AI‑for‑Science”。 |
| 对抗鲁棒性、攻击与防御 | 8 | **Harnessing the Computation Redundancy in ViTs to Boost Adversarial Transferability**、**CDUPatch**、**QAVA**、**Defending Against Frequency‑Based Attacks with Diffusion Models**、**Token‑Level Constraint Boundary Search**、**Clutter‑free VLM attacks**等 | ① 通过ViT 的计算冗余提升攻击迁移性；② 颜色‑热辐射映射实现跨模态（可见‑红外）通用对抗补丁；③ 频谱/空间双向对抗净化利用扩散模型实现更通用的防护。 |
| 轻量化、边缘部署与加速 | 9 | **LightFormer**、**LVLM_CSP**、**RestorMixer**、**CFIS‑YOLO**、**DMFusion**、**Easy3D**、**ConvShareViT**、**DM‑Fused IR Fusion**、**DM‑Fusion** | ① 通过通道门控、长程注意力或 token‑pruning 大幅削减 FLOPs；② 融合 CNN、Transformer、Mamba 形成“混合异构”网络，兼顾局部细节与全局感受；③ 逆向 UNet、可逆注意力实现 3D 医学体数据单 GPU 训练。 |
| 稀疏标签 / 少样本 / 增量学习 | 6 | **Adaptive Decision Boundary for Few‑Shot Class‑Incremental Learning**、**TSAL**、**S$^2$Teacher**、**TMCIR**、**AMDNet**、**Few‑shot Layout Generation (LayoutCoT)** | ① 通过自适应决策边界、原型‑约束提升 FSCIL；② 动态检索 (AMDNet) 通过主动发现相关时刻大幅压缩模型体积；③ 语言模型的 Chain‑of‑Thought 推理重塑布局生成等。 |
| 3D 几何、点云与形状理解 | 9 | **3D Wavelet Convolutions**、**GATE3D**、**3DAffordSplat**、**PartField**、**3DAffordSplat**、**GaSLight**、**InterAnimate**、**TMCIR**、**GC‑GAT** | ① Wavelet‑卷积扩展感受野；② 3D 高斯 splat、点云‑Gaussian 对齐提升 3D 交互动画；③ 基于点云/3DGS 的跨模态对齐提升 3D 任务的鲁棒性。 |
| 医疗影像、医学自监督 | 7 | **AFiRe**、**PraNet‑V2**、**Cross‑Frequency Implicit Neural Representation**、**Hyperbolic Embedding for Rib Fracture**、**MediSee**、**From Gaze to Insight**、**DeepWheel**（间接关联） | ① 大模型自监督结合解剖指引（AFiRe）提升细粒度诊断；② 超曲面嵌入捕捉骨折层级结构；③ 基于眼动与语言的弱监督实现高效分割。 |
| 数据集/基准建设 | 10 | **Rainy**、**DRIFT**、**PuzzleBench**、**AnimeDL‑2M**、**DRiFT**、**OmniVDiff**、**Any2Omni**、**TerraMesh**、**MSDrone**（对抗弹）、**DRIFT** | ① 多源卫星、视频、动漫、全景等跨域大规模标注集；② 动态生成评测 (PuzzleBench) 解决基准“老化”问题；③ 统一跨模态、跨任务的 benchmark 促进模型通用评估。 |
| 其他应用（交通、安防、工业等） | 8 | **PatrolVision**、**IlluSign**、**Privacy‑Preserving Empathy Detection**、**Safe‑Construct**、**TransitReID**、**Flyweight‑FLIM**、**Crane**、**FAAA** | ① 实时车牌、车辆再识别、交通手势、工地安全等现场部署；② 隐私约束下的情感/同理心检测；③ 基于大模型的零‑样本异常检测 (Crane)。 |

> **总体趋势**：  
> 1. **多模态与跨域** 已成为主流——从 VLM 的认知诊断到遥感‑生成、从视频‑扩散到 3D‑Gaussian，模型越来越多地面对“多源、多尺度、多任务”。  
> 2. **生成模型的感知化**——扩散模型不再仅用于图像合成，而是被用于光照估计、法线估计、对抗防御、甚至作为离散数据的增广器。  
> 3. **轻量化与边缘推理** 需求激增：LightFormer、LVLM_CSP、ConvShareViT 等通过特征门控、token‑pruning、可逆结构，把算力消耗压到 10% 以下。  
> 4. **标准化数据集与可复现评测** 继续扩容：Rainy、DRIFT、PuzzleBench、AnimeDL‑2M、TerraMesh 等提供了从卫星到动漫、从 2D 到 3D 的全链路基准。  
> 5. **安全与隐私并重**：对抗迁移、频域攻击、隐私‑保留学习 (TFMPathy) 与查询‑无关攻击 (QAVA) 同时被关注，说明 AI 安全已进入应用层面。  

---

## 2. 详细主题解读与论文亮点  

### 2.1 多模态视觉‑语言模型（VLM）及其评测  
- **[2] Visual Language Models show widespread visual deficits on neuropsychological tests**  
  - 采用 51 项神经心理学测试（覆盖方向、位置、连续性、遮挡等低层视觉概念）评估 **GPT‑4V、LLaVA‑1.5、InstructBLIP**。  
  - 结果：在对象识别上表现优异，但在低/中层视觉能力上普遍出现“临床显著缺陷”，说明 VLM 能在高层语义推理上取得成功，却未形成类似人类的基础视觉概念。  

- **[16] Can Vision‑Language Models Understand and Interpret Dynamic Gestures from Pedestrians?**  
  - 构建 **Acted TG (ATG)** 与 **Instructive TG In‑The‑Wild (ITGI)** 两套手势数据集，涵盖正规与非正规交通手势。  
  - 实验显示当前 SOTA VLM 在 **句子相似度 < 0.59**、**分类 F1 0.14‑0.39**，远低于专家基准（0.70），凸显 VLM 对动态人体姿态的理解仍然是瓶颈。  

- **[43] QAVA: Query‑Agnostic Visual Attack to Large Vision‑Language Models**  
  - 传统 VLM 攻击针对特定 **(image, question)** 对，QAVA 攻击仅对 **image** 进行扰动，使模型在 **任意未知 question** 上均产生错误答案。  
  - 实验证明 QAVA 与已知问题攻击的成功率相近，提示 VLM 在“图像鲁棒性”层面仍有重大安全隐患。  

- **[14] LVLM_CSP: Accelerating Large Vision‑Language Models via Clustering, Scattering, and Pruning for Reasoning Segmentation**  
  - 提出 **三阶段 token‑pruning（Clustering → Scattering → Pruning）**，专为 “推理分割”(reasoning segmentation) 任务设计；  
  - 在 7B LVLM 上实现 **65% FLOPs** 减少且几乎无精度损失，展示在维持空间‑语义推理能力的同时，大幅压缩算力。  

- **[44] Leveraging LLMs and attention‑mechanism for automatic annotation of historical maps**  
  - 利用 **LLM 生成粗标签 → Attention 细化** 的两阶段管线，对历史地图实现 **> 90% 召回**、**IoU 84.2% (森林) / 72.0% (居住区)**，且完全无需手工细粒度标注。  

**共性**：这些工作均围绕 **“评测‑安全‑效率”** 三大维度展开，并形成 **认知评测 → 攻击/防御 → 高效推理** 的完整研究链路。  

### 2.2 扩散模型的生成、感知与加速  

| 论文 | 关键创新 | 主要任务 | 实验/成果 |
|------|----------|----------|------------|
| **[6] GaSLight** | 使用 **HDR Gaussian Splats** 表示光源，首次将**普通 2D 图像** 直接作 3D 渲染光源；两阶段：Diffusion‑驱动的 HDR 增强 → 3D Gaussian Splats 建模 | HDR 估计、虚拟物体照明 | 在 HDR 基准上取得 SOTA；公开光源数据集。 |
| **[9] OmniVDiff** | 统一 **颜色空间** 内的多模态（RGB、深度、分割、Canny）——通过 **自适应控制策略** 将任一模态作为生成或条件；支持 **文本‑生成、结构‑预测、X‑条件生成** 三大功能 | 视频生成 / 视频结构预测 | 生成质量 SOTA、理解任务竞争力强。 |
| **[24] InterAnimate** | **Region‑aware Diffusion** 捕捉手‑脸交互的空间‑时间接触动力学；引入 **可学习空间/时间 latent** 与 **交互注入模块**；数据集 **InterHF**（90k 手‑脸交互视频） | 人体交互动画（手‑脸） | 对比已有方法提升显著的真实感与姿态一致性。 |
| **[20] Bringing together invertible UNets with invertible attention modules** | **可逆 UNet + 可逆注意力**，实现 3D 医学图像（BraTS2020）一次 GPU 训练时显存与能耗 **均下降 ≈15%**，且质量与 SOTA 持平。 |
| **[42] Defending Against Frequency‑Based Attacks with Diffusion Models** | 将扩散模型用于 **频谱‑空间** 对抗净化，检验 **低‑高频攻击** 的消除能力；证明相较于传统像素‑级净化，**跨频段** 攻击同样可被抑制。 |
| **[73] Autoregressive Distillation of Diffusion Transformers** | **历史轨迹自回归蒸馏**；为每一步提供 **历史时间嵌入**，并在低层 Transformer 使用 **因果注意力掩码**；在 ImageNet‑256 上 **5×** 降低 FID 退化，仅额外 **1.1% FLOPs**。 |
| **[89] ADT: Tuning Diffusion Models with Adversarial Supervision** | 在 **推理路径** 上加入 **对抗鉴别器**（Siamese + 固定 Backbone），并结合原始 diffusion 损失；实现 **分布对齐 + 画质提升**。 |
| **[90] NormalCrafter** | 利用 **视频扩散模型** 产生 **时序一致的法线图**；提出 **Semantic Feature Regularization** 与 **双阶段潜空间/像素空间学习**。 | 法线估计（视频） | 在多个视频基准上显著提升时序连贯性与细节保真。 |
| **[95] SimpleAR** | 0.5 B 参数的 **自回归图像生成**，通过 **SFT + GRPO**（Group Relative Policy Optimization）提升文本对齐与美学；配合 **vLLM** 推理加速，实现 **14 s/图**（1024×1024）。 |
| **[96] Aligning Generative Denoising with Discriminative Objectives** | 对生成式去噪过程进行 **感知任务对齐**：① 早期步对感知贡献最大 → 设计时步加权损失 ② 后期步出现感知退化 → 用 **diffusion‑特定数据增强** 稳定；验证在深度估计、指代分割等任务上 SOTA。 |
| **[65] Focal Split** | 基于 **差分焦平面** 的
