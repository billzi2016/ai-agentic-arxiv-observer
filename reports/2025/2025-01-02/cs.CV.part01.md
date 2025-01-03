# 2025-01-02 · cs.CV · Part 1/1

> 论文数：67 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑01‑02 cs.CV（计算机视觉）每日研究动态报告**  

**报告撰写依据**：本报告全部依据当天 67 篇论文的标题和摘要，未加入任何未出现的信息或推断。所有模型、数据集、方法名称均保留英文原词。  

---

## Ⅰ. 本日热点研究方向概览

| 序号 | 方向 | 涉及论文（题目） | 关键技术关键词 |
|------|------|-------------------|----------------|
| 1 | **3D 场景重建与高效渲染** | EasySplat、Deformable Gaussian Splatting for Surgical Scenes、TS‑SatMVSNet、Sparis、PanopticRecon++、3D‑LLaVA、ViGiL3D、JOG3R、EHCTNet、HybridTrack | 3D Gaussian Splatting、点云/点图、视角自适应、稠密化、层级变形、坡度感知 MVS、超点云 Transformer、跨模态 3D‑VG |
| 2 | **对抗样本与安全** | Boosting Adversarial Transferability with Spatial Adversarial Alignment、AIM、Transferability of Adversarial Attacks in Video‑based MLLMs、AIM、AIM（同上）、AIM、AIM（重复）、AIM（同上） | 空间对齐 SAA、语义注入 SIM、跨模态 I2V‑MLLM、概念擦除 DuMo |
| 3 | **拓扑感知实例分割 / 结构保持** | Efficient Connectivity‑Preserving Instance Segmentation with Supervoxel‑Based Loss、Evidential Calibrated Uncertainty‑Guided Interactive Segmentation、InDeed、PatchRefiner V2、LayeringDiff | 超体素拓扑、证据不确定性、可解释分解、轻量化深度回归、层次化生成‑分解 |
| 4 | **多模态大语言模型（MLLM）‑视频/3D** | Transferability of Adversarial Attacks in Video‑based MLLMs、RAGPT、TexAVi、3D‑LLaVA、GPT‑4Scene、MERV、VideoAnydoor、Unifying Specialized Visual Encoders for Video Language Models | 跨模态对齐、检索增强动态 Prompt、文本‑VR 视频、3D‑LLM、视觉‑语言跨帧对齐、 多视觉编码 |
| 5 | **生成式模型的控制与可编辑性** | EliGen、DuMo、BatStyler、Nested Attention、Object‑level Visual Prompts、Test‑time Controllable Image Generation、Free‑Form Motion Control、SeedVR、DynamicLip | 区域注意、概念擦除、跨类风格、层次化注意、对象级视觉 Prompt、实时控制、6D 位姿控制 |
| 6 | **医学影像质量提升与评估** | GradProm、Generalized Task‑Driven Medical Image Quality Enhancement、HarmonyIQA、EUGIS、nnY‑Net、Model Checking in Medical Imaging | 梯度促进、任务驱动增强、和谐度评价、证据不确定性、跨模态解耦 |
| 7 | **连续学习与无梯度优化** | ZeroFlow、Zero‑Flow（同上） | 前向传播梯度‑自由优化 |
| 8 | **数据稀缺 / 稀疏视角** | Sparis、SeFAR、ZeroFlow、A3MDA、RAGPT、PatchRefiner V2 | 稀疏视图、半监督细粒度动作、硬度驱动自适应增强 |
| 9 | **视觉‑语言对齐/解释性** | Large Vision‑Language Model Alignment and Misalignment、CLIP‑UP、Multi‑Head Explainer、ARM、Face‑Human‑Bench | 对齐/误差分析、不可答检测、解释性加强 |
| 10| **压缩/编码** | Exploiting Latent Properties to Optimize Neural Codecs、LightningDiT、VA‑VAE | 向量量化、熵梯度、潜在对齐 |

> **总体趋势**：2025 年 1 月的 CV 论文聚焦在 **“高质量 3D 表达 + 多模态交互 + 安全可控生成”** 三大核心需求上，既有对传统渲染/重建技术的高效改进，也有针对大模型安全、可解释、可编辑的系统性研究，同时出现了 **“无梯度学习”** 与 **“稀疏/少标签学习”** 等面向实际部署的轻量化趋势。

---

## Ⅱ. 代表性工作及对比（按方向划分）

### 1. 3D 场景重建与渲染  
| 论文 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|----------|----------|-----------|
| **EasySplat** | 首次摆脱 SfM 的初始化限制，使用大规模 point‑map 与视角相似性分组获得高质量点云与相机位姿；创新 KNN‑驱动的 Gaussian 稠密化。 | 1）视角自适应分组；2）基于相邻 Gaussian 椭球形状的自适应拆分。 | 在 Novel View Synthesis 上超过所有 SOTA。 |
| **Deformable Gaussian Splatting (EH‑SurGS)** | 处理外科手术场景的不可逆形变（组织剪切），并引入层次运动模型降低渲染成本。 | 1）Gaussian 生命周期建模；2）静‑动区域自适应层级划分。 | 在手术场景数据集上对比现有 3DGS，质量 & 速度均更佳。 |
| **TS‑SatMVSNet** | 将地形坡度（Slope）显式引入学习式 MVS，提出高度‑坡度两阶段模块提升大尺度遥感高程估计。 | 1）Height‑based slope 计算；2）微观坡度导向区间划分 + 宏观高程校正（Gaussian smoothing）。 | WHU‑TLC 与 MVS3D 数据集上 SOTA。 |
| **Sparis** | 在极稀疏视角下使用 **inter‑image matching priors** 替代单纯单目深度先验，配合角度滤波与极线匹配权重抑制误匹配。 | 1）匹配信息驱动的深度先验；2）角度滤波 + 极线权重。 | 在公开稀疏视图基准上显著优于已有稠密方法。 |
| **PanopticRecon++** | 通过 **跨注意力 (cross‑attention)** 将 3D 实例查询（learnable Gaussian）与 3D embedding field 关联，实现端到端开放词汇全景重建。 | 1）实例查询即 3D Gaussian；2）查询‑关键点对齐实现跨帧 open‑vocab ID 关联。 | 在仿真 & 真实数据集上 3D/2D 分割与重建均具竞争力。 |
| **3D‑LLaVA** | 首个仅使用点云输入即可进行 **3D‑LLM** 对话、推理、分割的统一框架；核心 **Omni Superpoint Transformer (OST)** 融合视觉特征选择、视觉 Prompt 编码与指涉掩码解码。 | 1）轻量化点云‑LLM 接口；2）统一指令调优。 | 在多项 3D‑VQA 与分割基准上取得显著提升。 |
| **ViGiL3D** | 构建 **语言多样性** 诊断集，通过语言学分析提升 3D‑VG 对不常见描述的鲁棒性。 | 1）语言多样性评估基准；2）展示现有模型 OOD 失效。 | 实验表明 SOTA 3D‑VG 在多样化语言上仍有较大提升空间。 |
| **JOG3R** | 探索视频生成器的 3D 一致性，提出 **统一生成‑姿态估计** 结构，使生成视频自然具备相机位姿可估计性。 | 1）共享特征库；2）摄影测量误差纳入生成损失。 | 生成视频同时具备高质量 & 可用于姿态估计。 |

> **对比**：  
- **EasySplat** 与 **Deformable Gaussian Splatting** 均基于 3DGS，但前者侧重 **初始化** 与 **稠密化**，后者关注 **动态图形的不可逆变形** 与 **层级建模**。  
- **TS‑SatMVSNet** 与 **Sparis** 均针对 **稀疏/低视角** 场景，前者通过坡度信息提升高程精度，后者通过跨图匹配提升深度先验质量。  
- **PanopticRecon++** 与 **3D‑LLaVA** 都在 **点云‑语言** 接口上突破，前者聚焦 **全景实例重建**，后者聚焦 **对话式 3D 理解**，二者在查询机制上均采用 **learnable 3D Gaussian/超点**，展示了点云与大模型的融合新范式。

### 2. 对抗样本 & 安全  
| 论文 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|----------|----------|-----------|
| **Boosting Adversarial Transferability with Spatial Adversarial Alignment (SAA)** | 引入 **空间对齐 loss** 并使用 **witness model** 细调 surrogate，使其聚焦公共特征，显著提升跨架构（CNN→ViT）转移率。 | 1）全局+局部特征对齐；2）自对抗约束。 | 在 ImageNet 多模型上转移成功率明显提升。 |
| **AIM** (Additional Image Guided Generation of Transferable Adversarial Attacks) | 通过 **Semantic Injection Module (SIM)** 使用额外指导图像的语义注入，提升 **针对性**（targeted）可迁移攻击。 | 1）额外图像语义注入；2）新损失兼容目标/非目标攻击。 | 在多种网络和目标类上实现更高的目标转移成功率。 |
| **Transferability of Adversarial Attacks in Video‑based MLLMs** | 首次系统评估 **视频‑MLLM** 的黑盒攻击可转移性，提出 **Image‑to‑Video MLLM (I2V‑MLLM)** 攻击框架，利用图像‑MLLM 生成跨帧扰动。 | 1）跨模态 & 时空信息融合扰动；2）扰动传播处理未知帧抽样。 | 在 MSVD‑QA、MSRVTT‑QA 上 AASR ≈ 58%，接近白盒水平。 |
| **DuMo** (Dual Encoder Modulation Network) | 通过 **Eraser with PRior knowledge (EPR)** 在 U‑Net skip‑connection 中仅修改高频细节，实现 **概念擦除** 时对非目标概念的最小破坏。 | 1）冻结主干，仅调制细节；2）时层调制 (TLMO) 自动平衡擦除强度。 | 在 Explicit Content Erasure、Cartoon Concept Removal、Artistic Style Erasure 上均为 SOTA。 |
| **ARM** (Asymmetric Reinforcing against Multi‑modal Representation Bias) | 动态 **条件互信息** 约束弱模态，同时不削弱强模态的表达，缓解多模态表示偏置。 | 1）不对称强化；2）理论分析信息流失。 | 在多模态分类基准上显著提升。 |

> **对比**：  
- **SAA** 与 **AIM** 都关注 **提升转移率**，但 **SAA** 基于 **特征对齐**（空间层面），而 **AIM** 通过 **语义注入**（额外图像）实现 **目标定向**，二者可相互结合。  
- **I2V‑MLLM** 将 **图像‑MLLM** 迁移至视频场景，探索 **跨模态+跨时空** 的黑盒攻击，开启了对 **视频‑LLM** 安全性的全新视角。  
- **DuMo** 与 **ARM** 均是 **多模态安全** 的不同侧面：前者聚焦 **生成模型的概念删除**，后者聚焦 **输入模态不平衡** 的表示偏置。

### 3. 结构保留的实例分割与交互式分割  
| 论文 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|----------|----------|-----------|
| **Efficient Connectivity‑Preserving Instance Segmentation** | 将 **数字拓扑的 simple points** 推广到 **supervoxel**，提出 **拓扑感知网络**，在神经形态 3‑D 显微图像上显著降低连通错误。 | 超体素拓扑约束、低计算开销。 | 在 3‑D 小鼠脑光学显微镜数据、DRIVE、ISBI12、CrackTree 上验证。 |
| **Evidential Calibrated Uncertainty‑Guided Interactive Segmentation (EUGIS)** | 基于 **Dempster‑Shafer 证据理论** 与 **主观逻辑** 估计不确定性，优先对高不确定区进行交互采样，显著降低提示次数。 | 1）证据不确定性估计；2）可学习的校准机制。 | 在超声图像上相较传统交互分割减少 30%+ 交互次数，保持高精度。 |
| **InDeed** | 结合 **层次贝叶斯** 与模块化深度网络，实现 **可解释且具广义性的图像分解**，并给出 **测试时自适应** 以应对 OOD。 | 1）理论与实现的统一；2）预测误差上界与自适应。 | 在图像去噪与无监督异常检测两项任务上均优于基线。 |
| **PatchRefiner V2** | 将重型 Refiner 替换为轻量编码器，配合 **Coarse‑to‑Fine** 引导去噪与 **Noisy Pre‑training**，实现 **实时高分辨率深度估计**。 | 1）轻量化 + 去噪；2）Scale‑and‑Shift Invariant Gradient Matching (SSIGM) 促进域转移。 | 在 UnrealStereo4K、CityScape、ScanNet++、KITTI 上兼顾速度（+30% FPS）与精度。 |
| **LayeringDiff** | 先用现成生成模型生成复合图像，再 **通过生成知识** 将图像拆解为前景/背景层；采用 **高频对齐模块** 提升层细节。 | 1）无需单独层生成；2）利用大模型先验。 | 在 COCO‑200k 上层分离质量领先于专用多层生成方法。 |

> **对比**：  
- **Connectivity‑Preserving** 与 **EUGIS** 都关注 **拓扑/边界精度**，前者着眼于 **3‑D 连通性**，后者聚焦 **2‑D 超声不确定
