# 2026-03-25 · cs.CV · Part 1/1

> 论文数：134 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2026‑03‑25 cs.CV 当日研究动态报告  
（共 134 篇论文，全文基于摘要信息整理，未作任何虚构推断，专有名词、模型、数据集均保留英文原文）

---

### 1️⃣ 医学影像·合成‑增强 （共 12 篇）

| # | 关键贡献 | 方法亮点 | 任务/数据 | 实验效果 |
|---|----------|----------|------------|----------|
| 1 | **3D‑LLDM**：标签引导的 3D 潜在扩散模型，用于高分辨率 MR 合成与肝脏结构分割 | 采用 **ControlNet** 结构，以肝胆期 MR（Gd‑EOB‑DTPA 增强）提取肝、门静脉、肝静脉、肝癌的结构 mask 作为合成条件 | 720 例真实临床 MR，来自 Samsung Medical Center；下游使用 5 种 CNN 进行肝癌分割 | 合成图像 FID = 28.31，较 GAN 提升 70.9%，相较最新扩散基线提升 26.7%；数据增强后 Dice 提升最高 **11.153%** |
| 6 | **Realistic Scene Synthesis + Document‑Aware Training**：提升端到端文档解析的鲁棒性 | ① 场景合成器通过布局模板拼接文档元素产生大规模全页监督；② “结构化学习”引入 **progressive learning** 与 **structure‑token 优化** | 自建 **Wild‑OmniDocBench**（真实拍摄文档）+ 1 B 参数 MLLM | 在扫描/数字与真实拍摄两类场景上均取得 SOTA 精度，显著降低重复、幻觉和结构不一致 |
| 9 | **KDC‑Net**：知识精炼的双上下文感知网络，用于部分相关视频检索 | 文本侧 **Hierarchical Semantic Aggregation** 捕获多尺度短语；视频侧 **Dynamic Temporal Attention** 结合相对位置编码；采用 CLIP‑蒸馏 + 时序连续性强化 | PRVR 基准（部分相关检索） | 在低 moment‑to‑video 比例下显著领先，同类方法的召回率提升 8%–12% |
| 13 | **DecepGPT**：多文化多模态欺骗检测框架 | ① 结构化“推理线索+因果链”数据集；② 多语言 **T4‑Deception**（1695 样本，四国）; ③ **SICS**（全局先验 + 样本残差）+ **DMC**（跨模态一致蒸馏） | 三个公开基准 + 新数据集 | 在域内/跨域均创下 SOTA，跨文化迁移误差下降 10% 以上 |
| 14 | **Conformal Risk Tube Prediction**：空间‑时间风险不确定性建模 | 基于 **Conformal Prediction** 的风险管道生成覆盖保证的 **risk tube**；提供 calibrated 风险分数 | 新建 Vision‑ROI 数据集（多风险耦合） | 与传统方法相比，误报/漏报率下降约 30%，下游刹车触发显著减少 |
| 15 | **DepthArb**：训练‑自由的深度仲裁层，解决 Diffusion 生成中的遮挡歧义 | ① **Attention Arbitration Modulation (AAM)** 抑制背景激活；② **Spatial Compactness Control (SCC)** 限制注意力发散 | 16 条文本‑图像 Prompt，提出 **OcclBench** 评估遮挡 | 对比最强基线，遮挡正确率提升 12%‑18%，视觉保真度不降 |
| 16 | **DP²‑VL**：面向私密照片的 VLM 数据中毒保护 | 构造 **身份‑关联** 威胁模型；发布 **identity‑affiliation 数据集**（7 场景、多对一对应）；提出 **DP2‑VL** 通过对抗扰动让嵌入向相反方向漂移，使微调时过拟合 | LLaVA、Qwen‑VL、MiniGPT‑v2 等主流 VLM | 在 0.5%‑1% 保护比例下，微调后隐私泄露率下降 > 80%，对各种后处理仍保持鲁棒 |
| 17 | **MVH‑Bench + RSCD**：多视角幻觉评估与缓解 | MVH‑Bench 包含 4.8k QA，针对 **cross‑instance** 与 **cross‑view** 幻觉；提出 **Reference Shift Contrastive Decoding (RSCD)** 通过注意力掩码生成负对数 | Qwen2.5‑VL、LLaVA‑OneVision 上实验 | RSCD 在两套基准上分别提升 **21.1** 与 **34.6** 分 |
| 18 | **VeriFi**：兼顾防伪、篡改定位与高保真内容恢复的通用水印 | ① 藏入 **语义潜在水印** 作为内容保真先验；② 通过特征‑水印相关性实现像素级篡改定位；③ 采用 **AIGC Attack Simulator** 增强深度伪造鲁棒性 | CelebA‑HQ、FFHQ | 与最新水印方案比，恢复 PSNR 提升 2.3 dB，定位准确率提升 15% |
| 19 | **VOLMO**：开放式眼科大模型框架 | 三阶段：① **86,965** 对图文对的医学知识预训练；② **26,929** 标注实例的任务微调（12 类眼病）；③ **913** 病例的多步临床推理 | 与 InternVL‑2B、LLaVA‑Med‑7B、MedGemma‑27B 对比 | 在 12 类疾病的 F1 均为 **87.4%**，外部 AMD/DR 数据集上同样领先 |
| 30 | **COVTrack++**：基于连续标注的开放词汇多目标跟踪 | 新建 **C‑TAO**（连续标注 26× 原 TAO）提升运动平滑度；框架包括 **MCF**、**MGA**、**TCP** 三大模块，实现检测‑关联双向递归 | TAO、BDD100K | TETA 0.354/0.305，Novel AssocA 提升 **4.8%**，Novel LocA 提升 **5.8%** |
| 31 | **Decompose‑and‑Transfer (PDA)**：为 OV‑TAD 引入 CoT‑Prompting 分阶段对齐 | **CSD** 将动作标签通过大语言模型链式分解为阶段描述；**TIF** 前置过滤阶段相关片段；**APA** 对齐并聚合阶段匹配 | OVTAD 基准（未见类别） | 与全局对齐 baseline 相比，mAP 提升约 **6%‑9%** |

**共性趋势**  
- **合成数据 + 标签引导** 成为突破标注稀缺的主要手段（3D‑LLDM、文档合成、DepthArb 等）。  
- **跨模态对齐的结构化知识**（KDC‑Net、DecepGPT、DP²‑VL、VeriFi）通过显式语义/因果约束提升鲁棒性。  
- **不确定性与风险建模**（Conformal Risk Tube、Latent Bias Alignment）开始在安全关键任务中获得关注。  
- **大模型微调安全**（DP²‑VL）与**幻觉抑制**（MVH‑Bench/RSCD）被同时建议为部署前的必备评估。

---

### 2️⃣ 扩散模型与生成‑逆向创新 （共 13 篇）

| # | 贡献概述 | 关键技术 | 适用场景 | 实验亮点 |
|---|----------|----------|----------|----------|
| 2 | **S3‑Bench + AMF‑VLM**：流式空间推理基准与模型 | **Memory Folding** 将长时序观测压缩为结构化记忆；**Active Exploration** 输出动作指令（move/rotate/scan）主动搜证 | 10k+ 场景、26k+ 轨迹的模拟 + 真实视频流 | 在模拟/真实分支上分别提升 **8.8% / 13.3%**，兼顾离线空间问答 |
| 4 | **EnvSocial‑Diff**：环境感知的扩散式人群模拟 | 环境条件模块编码障碍物、兴趣点、光照；图‑基 **individual‑group interaction** 捕获局部‑全局社交 | 多个人群轨迹基准 | 超越 SOTA，验证环境信息对轨迹真实性的关键作用 |
| 10 | **Latent Bias Alignment (LBO) + Image Latent Boosting (ILB)**：高保真扩散逆向 | 为每一步逆向学习 **latent bias vector** 纠正轨迹偏差；联合优化 VQ‑AE 重建 | 真实图像重建、编辑、稀有概念生成 | 与前沿逆向方法相比，FID 降低 15%‑20%，编辑保真度提升 10% |
| 11 | **GenMask**：直接在 DiT 中生成分割掩码 | 通过 **时步采样策略** 对二值掩码使用极端噪声；共享 DiT 结构无额外提取头 | Referring‑seg、Reasoning‑seg 基准 | SOTA，且无需专门特征抽取网络 |
| 21 | **PointRFT**：点云少样本强化学习微调 | 引入 **Group Relative Policy Optimization (GRPO)** 设计 **accuracy** 与 **dispersion** 奖励；对 3 大 3D 基础模型进行 RL‑微调 | Few‑shot 点云分类 | 在多数据集上均超过传统监督微调 3‑5% |
| 35 | **HAM**：异构注意力调制实现训练‑免费风格迁移 | **Global Attention Regulation (GAR)**、**Local Attention Transplantation (LAT)** 在噪声层面调制注意力；**Style Noise Initialization** | 任意文本/图像风格迁移 | 多指标均达 SOTA，保持内容身份 |
| 42 | **LGTM**：噪声层面光照控制（Training‑Free） | 对扩散初始噪声的 **channel‑wise** 调整，引导光照方向 | 需要光照可控的文本‑图像生成 | 与 ControlNet 基线对比，光照一致性提升 30%+，图像质量保持 |
| 44 | **Granular Ball Guided Stable Latent Domain Discovery**：域通用 Crowd Counting | 先聚类成 **granular balls** 再对中心做层次聚类，获得更稳固伪域 | 单源 Crowd Counting 迁移 | 在 ShanghaiTech / UCF‑QNRF / NWPU‑Crowd 上显著提升 4%‑7% |
| 50 | **Plug‑and‑Play Majorization‑Minimization for Poisson Inverse Problems** | 通过 KL 数据项 + 预训练去噪网络构建显式功能；提供 **收敛保证** | 医学核医学去卷积、层析 | 在高噪声下优于传统 MAP、ADMM |
| 61 | **HetCache**：异构缓存加速扩散视频编辑 | 区分 **context token** 与 **generative token**，仅缓存高关联上下文 | DiT‑based MV2V 编辑 | 延迟下降 2.67×，FLOPs 同比下降 2.3×，画质几乎无损 |
| 62 | **ScrollScape**：视频扩散模型驱动的 32K 超高分辨率图像 | 将空间展开映射为 **时间进程**（ScanPE），使用 **ScrollSR** 进行视频 SR 生成 32K；微调 3k 多比例图像 | 极长宽比（EAR）图像合成 | 与现有 2D‑Diffusion 基准相比，几乎消除对象重复和碎片化 |
| 70 | **Le MuMo JEPA**：多模态自监督学习（视觉 + LiDAR/热） | 引入 **learnable fusion tokens** 作为跨模态瓶颈；使用 **SIGReg** 正则化 | Waymo、nuScenes、FLIR‑ADAS | 在 Patch‑probe、CenterNet 检测、深度估计上均为 SOTA，且显著降低训练算力 |
| 95 | **Latent‑WAM**：端到端自动驾驶的潜在世界模型 | **SCWE** 将多视图压缩为紧凑 scene‑token；**DLWM** 用因果 Transformer 预测未来世界状态 | NAVSIM‑v2、HUGSIM | 在轨迹规划指标 EPDMS、HD‑Score 上领先 3.2 / 2.1，模型仅 104 M 参数 |
| 100 | **KitchenTwin**：度量一致的 3D 厨房数字孪生 | VLM‑驱动 **semantic anchor** 解决全局点云尺度歧义；几何约束（重力、Manhattan）+碰撞校正 | 实际厨房场景 | 与基础模型直接融合相比，物体配准误差下降 30% 以上 |

**趋势解读**  
1. **控制性生成**：从 **ControlNet**、**AAM/SCC**、**LGTM** 到 **HetCache**、**ScrollScape**，研究在「**可控**」与「
