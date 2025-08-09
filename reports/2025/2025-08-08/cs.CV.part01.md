# 2025-08-08 · cs.CV · Part 1/1

> 论文数：95 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑08‑08 计算机视觉（cs.CV）当日研究动态报告  
**数据来源**：当天 arXiv cs.CV 类别共 95 篇论文（标题 & 摘要）  
**报告目标**：概览当日热点研究方向，梳理代表性工作，解析新颖方法与实验设置，指出值得关注的趋势，并为非专业读者提供科普式理解。  

---  

## Ⅰ. 热点方向概览  

| 序号 | 方向 | 代表性主题 | 关键技术 / 模型 | 主要应用场景 |
|------|------|------------|----------------|--------------|
| 1 | **神经场 (Neural Fields) 与计算摄影** | 用神经场紧凑表示手机拍摄的多模态数据 | Neural Field、Stochastic Gradient Descent、Self‑regularized models | 深度估计、层分离、图像拼接 |
| 2 | **3D 场景与几何重建** | 3D Gaussian Splatting (3DGS) + Diffusion、虚拟相机采样、光照建模 | 3DGS、Diffusion、3DGS‑Diffusion、3DGS‑Splatting、Physics‑aware Gaussian Splatting | 场景探索、AR/VR、动画合成 |
| 3 | **多模态大模型（MLLM / VLM） 与视觉生成** | 跨模态生成、文本驱动图像/视频编辑、图像质量评估 | Bifrost‑1、InstantEdit、DreamVE、Q‑CLIP、VQAThinker、SIFThinker、CLIPin、Prompt‑DINO | 文本‑图像编辑、可解释 VQA、视觉问答 |
| 4 | **深度完成 / 传感器融合** | 测距、深度补全、噪声鲁棒 | ETA、Fusion of LiDAR & RGB, HybridEVS | 自动驾驶、移动端深度感知 |
| 5 | **计算高效与轻量化** | Token 压缩、Bayer‑Domain 推理、动态剪枝、运动估计 | Fourier Compressor、AdaptInfer、Fast Motion Estimation、TSANet、Lightweight Quad Bayer HybridEVS Demosaicing | 移动设备、实时视觉、边缘计算 |
| 6 | **机器人操作与几何语义结合** | 几何原语抽取、语义锚定、任务推理 | PASG、Primitive‑Aware Semantic Grounding、Qwen2.5VL‑PA | 机器人抓取、装配 |
| 7 | **医学影像 & 健康诊断** | 病灶分割、肿瘤形状建模、皮肤疾病解释 | LV‑Net、MPF‑KANSC、VL‑MedGuide、DBIF‑AUNet | MRI、CT、皮肤病辅助诊断 |
| 8 | **安全、鲁棒与检测** | Deepfake 检测、对抗攻击、版权水印、异常检测 | GenD、VeSCA、ClusterMark、AnomalyMoE、UGD‑IML | 媒体安全、工业检测 |
| 9 | **情感、行为与情绪识别** | 多模态情绪识别、情感驱动动作合成 | ECMF、More‑Is‑Better MoE, E‑React, MER‑SEMI 系列 | 人机交互、影视分析 |
| 10| **遥感与自然科学** | 卫星影像表征、气象事件、海表温度 | Learning Representations of Satellite Images、WGAST、DSConv、Fourier Optics & Deep Learning | 环境监测、气象预报 |
| 11| **基础模型评测与基准** | 数学推理、真实场景基准、对齐度评估 | MathReal、BioMotion Arena、SDEval、Trust、ContextGuard‑LVLM | AI 可信度、通用能力测评 |

> **科普提示**：  
> - **神经场**是一类小型神经网络，以连续坐标为输入，直接输出颜色、深度等信号，可视作“无限分辨率的图像”。  
> - **3D Gaussian Splatting** 用高斯分布代替传统网格点，能够在渲染时实现极快的实时显示。  
> - **VLM / MLLM**（Vision‑Language Model / Multimodal Large Language Model）是把语言大模型和视觉特征对齐的模型，支持“一句话”指令式的图像/视频编辑。  
> - **Token 压缩** 与 **AdaptInfer** 属于在推理阶段降低视觉特征数量的技术，显著减少算力和延迟。  

---  

## Ⅱ. 代表性工作详述（按主题分组）

### 1️⃣ 神经场与移动计算摄影  
| 论文 | 核心贡献 | 方法亮点 | 实验对象 / 评估 |
|------|----------|----------|----------------|
| **[1] Neural Field Representations of Mobile Computational Photography** | 将**神经场**用于手机拍摄的多模态原始数据，直接从原始传感器测量（包括深度、陀螺仪等）进行几何/光照建模，完成深度估计、层分离、图像拼接。 | ① 端到端 SGD 在原始度量上拟合；② **Self‑regularized** 模型无需标注或复杂前处理；③ 只依赖手机硬件。 | 在真实手机拍摄数据上超越最新基准，特别是在**无标签、无预处理**条件下。 |

### 2️⃣ 3D 场景重建、Gaussian Splatting 与 Diffusion  
| 论文 | 核心贡献 | 方法亮点 | 实验对象 / 评估 |
|------|----------|----------|----------------|
| **[3] A 3DGS‑Diffusion Self‑Supervised Framework for Normal Estimation** (SINGAD) | 首次把**3D Gaussian Splatting (3DGS)** 与**Diffusion** 结合，用于单图像法线估计，实现自监督梯度回传。 | ① 通过光照交互驱动的 3DGS 重参数化；② 跨域特征融合的条件 Diffusion；③ **可微分 3D 重投影损失** 直接映射几何误差到法线网络。 | 在 **Google Scanned Objects** 数据上各指标均领先 SOTA。 |
| **[12] ExploreGS** | 通过**信息增益驱动的虚拟相机**生成额外视角，再用**视频 Diffusion** 对生成视图进行细化，提升 3DGS 在任意视角的渲染质量。 | ① 虚拟相机优化覆盖度；② Diffusion 提取细节；③ **Wild‑Explore** 基准评估。 | 在 **Wild‑Explore**（挑战性探索场景）上显著提升 PSNR/SSIM。 |
| **[48] UW‑3DGS** | 将 **3DGS** 与物理水下光学模型结合，实现 **水下 3D 重建**，并引入 **Physics‑Aware Uncertainty Pruning (PAUP)** 自动剔除漂浮噪声。 | ① 可学习的水下成像模块（体素回归衰减+回散射）；② 不确定性剪枝；③ 兼容渲染/去雾两种输出。 | 在 **SeaThru‑NeRF** 与 **UWBundle** 上 PSNR 27.6，漂浮噪声降低约 65%。 |
| **[58] Depth‑Jitter** | 提出基于深度图的 **数据增强**，在深度扰动下保持结构完整性，提高模型在水下、机器人等深度敏感任务的**鲁棒性**。 | ① 深度方差阈值驱动的自适应偏移；② 与 **ColorJitter** 对比实验表明在 **FathomNet**、**UTDAC2020** 上提升模型稳定性。 | 对比传统增强，提升 **深度感知模型** 的泛化。 |

### 3️⃣ 多模态大模型（MLLM / VLM） 与 文本‑驱动生成  
| 论文 | 核心贡献 | 方法亮点 | 实验对象 / 评估 |
|------|----------|----------|----------------|
| **[4] Bifrost‑1** | 用 **Patch‑level CLIP latents** 作为桥梁，连接预训练 **Multimodal LLM** 与 **Diffusion**，实现高质量、低成本的图像生成。 | ① CLIP 图像 patch 嵌入天然对齐 MLLM 编码器；② 轻量 **ControlNet** 调整；③ 维持原有推理能力。 | 在 **MS‑COCO**、**LAION** 等数据上视觉质量 ≥ 现有方法，训练 FLOPs 大幅下降。 |
| **[15] InstantEdit** | 基于 **RectifiedFlow** 的 **几步** 文本引导编辑，提出 **PerRFI** 逆向策略与 **Inversion Latent Injection**，实现 **快速且细节保留** 的编辑。 | ① 直线采样轨迹；② 结构化 **Canny‑Conditioned ControlNet** 抑制伪影；③ **Disentangled Prompt Guidance** 平衡编辑强度。 | 在 **PIE** 编辑数据集上相较于 SOTA **Few‑step** 方法提升定量指标约 4%。 |
| **[16] More Is Better (MoE‑based) – MER‑SEMI** | 在情绪识别 MER‑SEMI 赛道使用 **Mixture‑of‑Experts** 融合 **VLM**、动作单元（AU）等多模态特征，结合 **伪标签共识** 与 **投票‑重排**，实现 2‑位排名。 | ① 多专家融合多源信号；② **共识伪标签** 提升无标注数据利用；③ **规则‑基重排** 对齐人类偏好。 | 在 MER‑2025‑SEMI 测试集上 F1=0.8772，排名第 2。 |
| **[24] BioMotion Arena** | 创立 **Turing Test** 评估 LLM/MLLM 在 **点光源生物运动** 上的表现，收集 45k+ 人类投票对 53 种模型进行细粒度比较。 | ① 利用点光源动画放大模型差异；② 通过 **配对比较 + 人类投票** 量化感知质量。 | 结果显示 90%+ 模型（包括 InternVL3、Claude‑4）无法生成基本的点光源人物运动。 |
| **[25] Towards MR‑Based Trochleoplasty Planning** | 首次使用 **Implicit Neural Representation (INR)** + **Wavelet Diffusion** 生成亚毫米级 **MR** 伪健康股骨沟形态，帮助膝盖手术规划。 | ① **INR** 完成体素超分辨率；② **Wavelet Diffusion** 生成解剖结构；③ 不需要 CT 只用 MR。 | 在 25 例患者上显著改善 **Sulcus Angle**、**Groove Depth**。 |
| **[27] SwiftVideo** | 统一的 **Few‑step 视频生成** 蒸馏框架，结合 **Trajectory‑Preserving** 与 **Distribution‑Matching** 双视角，保持质量的同时将采样步数降至几步。 | ① **Continuous‑time Consistency Distillation**；② **Dual‑Perspective Alignment**（分布 + 轨迹）。 | 在 **OpenVid‑1M** 基准上显著超越现有 **few‑step** 视频生成。 |
| **[28] AdaptInfer** | **动态文本引导的 Vision Token Pruning**，在推理阶段利用 **层级文本‑token 注意力** 生成软先验，实现 61% 延迟降低且保持 93%+ 精度。 | ① 细粒度文本‑导向重要性评分；② **Cross‑modal attention shift** 分析驱动剪枝调度。 | 在 **LLaVA‑1.5‑7B** 上验证。 |
| **[29] Q‑CLIP** | 首个 **全 VLM** 框架用于 **Video Quality Assessment**，通过 **Shared Cross‑Modal Adapter** 与 **5 条质感 Prompt** 轻量微调显著提升感知质量评估。 | ① 仅训练少量适配器参数；② **帧差采样** 改进跨数据集泛化。 | 在 **LIVE‑VQC**, **KoNViD‑1k** 等 VQA 数据上表现领先。 |
| **[30] E‑React** | 将 **情绪先验 (Emotion Prior)** 注入 **Actor‑Reactor Diffusion**，实现 **情感驱动的人类反应生成**（如惊讶、愤怒）。 | ① 半监督学习提取短序列情绪；② **空间交互 + 情感响应** 双重条件。 | 在合成与真实动作数据上比 SOTA 反应生成模型更自然。 |
| **[31] UGD‑IML** | 首个 **Diffusion‑based 统一框架** 同时处理 **Constrained Image Manipulation Localization (CIML)** 与 **Unconstrained IML**，通过 **类嵌入 & 参数共享** 实现两种模式无额外组件切换。 | ① 生成式学习降低对标注需求；② 端到端消除繁琐注释管线。 | 在 **CASIA**, **Columbia** 等数据集上 IML F1 提升 9.66%，CIML 提升 4.36%。 |
| **[32] MCA** | 对 **2D‑3D 跨模态检索** 中的 **噪声标签** 采用 **多层自适应校正 + 对齐**，使用 **多模态历史自预测** 进行标签纠正。 | ① **Multimodal Joint label Correction (MJC)**；② **Multi‑level Adaptive Alignment (MAA)**。 | 在 **ModelNet40‑Noise**、**ShapeNet55‑Noise** 上 SOTA 表现。 |
| **[33] Mask & Match** | **自监督注意力网络** 通过 **全局/局部对比损失** 与 **渐进空间遮挡** 学习手写数学表达的结构特征，随后 **Transformer Decoder** 解码为 LaTeX。 | ① 逐层遮挡训练提升鲁棒性；② 无需标注的自监督预训练。 | 在 **CROHME** 基准上击败全部全监督模型。 |
| **[36] SynSeg** | **Joint SOD 与 COD 学习**，在共享网络中插入 **任务特定均值/方差参数** 来解耦两类任务的分布差异，实现一次网络同时检测显著与伪装目标。 | ① **Distribution‑Specific Learning**；② **Saliency‑Based Sampling Strategy (SBSS)** 平衡训练集规模。 | 在 **SOD** 与 **COD** 公共测试集上竞争性表现，推出 **JoNet**。 |
| **[39] SAM Encoder Breach (VeSCA)** | 只利用 **SAM Encoder** 构建 **可转移对抗样本**，通过 **参数化 Simplicial Complex** 与 **Vertex‑Refining** 迭代定位跨模型的共享脆弱区域。 | ① 通过 **域适配** 扩展到下游；② 多领域 **12.7%** 攻击成功率提升。 | 在 5 种下游分割模型上评估。 |
| **[41] DiffCap** | **稀疏 IMU + 单目相机** 融合的 **Diffusion‑based** 人体动作捕捉系统，使用 **序列视觉嵌入 + 帧级 IMU 拼接** 实现对遮挡的鲁棒性。 | ① 视觉特征整体编码降低遮挡敏感度；② IMU 帧级注入捕获时间信息。 | 在 **Human3.6M**, **MPI‑INF** 上实现 SOTA 位姿估计。 |
| **[45] VISTAR** | 基于 **Delphi 调研** 的 **用户‑角色多维度** 评估框架，结合 **可脚本化指标** 与 **层级加权问答 (HWPQ)**，为 **文本‑图像生成** 提供细粒度人类对齐测评。 | ① 9,845 条 prompts、15,000+ 人类对比；② 角色权重改变模型排行榜
