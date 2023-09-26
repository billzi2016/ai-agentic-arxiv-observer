# 2023-09-25 · cs.CV · Part 1/1

> 论文数：68 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑09‑25 计算机视觉（cs.CV）每日研究动态报告**  
*共 68 篇论文（第 1/1 部分）*  

---

## 1️⃣ 本日热点方向概览  

| 热点方向 | 主要研究议题 | 代表性工作（论文编号） |
|----------|--------------|----------------------|
| **多模态感知 & 视觉‑语言/音视融合** | 视频‑语言、图文提示、音‑视对齐、跨模态鲁棒性、跨模态生成 | 5、13、15、16、28、33、42、48、57、61 |
| **自监督与对比学习新范式** | 软信息‑NCE、硬负样本、跨视角对齐、残差式遮挡学习、部件‑中心对比 | 3、11、12、15、29、40、41、45 |
| **高效/轻量模型与压缩** | 轻量视频超分、层级渐进剪枝、二进制网络、稀疏蒸馏、可训练 GAN‑逆、GAN‑编辑 | 14、31、32、44、50、65、66、67 |
| **3D/几何感知 & NeRF 进化** | 多模态 3D 检测、对象中心化 3D 学习、NAS‑NeRF、分块多平面图像、点云自监督 | 20、43、44、51、60、66 |
| **安全、鲁棒性与对抗** | 视频对象分割攻击、文本‑图像安全过滤绕过、GAN‑逆编辑鲁棒性、BNN 稳健性基准 | 7、28、65、68 |
| **新数据集/任务定义** | 视频章节、监控视–文、细粒度物种、手术场景图、对象‑状态组合、文档 QA、车辆测速、洪涝测绘 | 13、16、34、36、52、53、54、58 |
| **医疗/手术视觉** | 手术点云匹配、放疗对应、手术场景图、组织变形追踪 | 8、39、51、63 |
| **基础模型评估与解释** | 低层视觉基准 Q‑Bench、CAM 综述、可解释多解释、LLM‑only 文档 QA、事实增强 RLHF | 33、46、47、53、61、62 |

> **科普小结**：  
> - **多模态**指把图像/视频同文字、语音、深度等其他信号一起处理，目标是让模型“看到”和“听到”同一件事，从而更好地推理。  
> - **自监督**不需要人工标注，模型自己设计“任务”（比如把被遮挡的像素恢复），学习有用的特征。  
> - **高效/压缩**关注在资源受限的设备（手机、AR/VR、车端）上运行同样强大的视觉模型。  
> - **鲁棒性/安全**探讨模型在被轻微干扰或恶意攻击时会否失效，尤其在自动驾驶、安防等高风险场景。  

---

## 2️⃣ 代表性工作细节（按主题展开）

### 2.1 多模态感知与跨模态生成  

| 论文 | 核心贡献 | 方法亮点 | 实验/应用 |
|------|----------|----------|-----------|
| **5 – “Tuning Multi‑mode Token‑level Prompt Alignment across Modalities”** | 首次在 **token 级别** 发现并对齐 **多模态**（图像‑文本）提示，实现多样化语义表示 | 采用 **Optimal Transportation** 将一组跨模态提示映射为层级传输问题；同时进行 **多模态 Prompt Discovery** 与 **Token‑Level Alignment** | 在多个图像识别基准上显著提升 **few‑shot** 能力；可视化证明 learned prompts 捕获丰富视觉概念 |
| **13 – “Towards Surveillance Video‑and‑Language Understanding”** | 构建首个 **监控视频‑语言** 数据集 **UCA**（对 UCF‑Crime 进行细粒度事件句子标注，23 542 条句子，110 h 视频） | 统一 **四任务基准**（检索、定位、生成、异常检测）并提供公开代码 | 结果显示现有多模态模型在监控视频上表现不佳，突出现有模型对真实监控语义的缺乏理解；多模态学习还能提升传统异常检测 |
| **15 – “Speed Co‑Augmentation for Unsupervised Audio‑Visual Pre‑training”** | 引入 **速度共增强**（同时改变音频与视频的播放速率）扩大 **音‑视对** 多样性 | 设计 **SoftInfoNCE** 损失，对部分失真的正负对进行软约束 | 在音‑视对比学习基准上显著提升表示质量，证明了速度同步扰动的有效性 |
| **16 – “VidChapters‑7M: Video Chapters at Scale”** | 大规模 **视频章节** 数据集（817 K 视频、7 M 章节），全自动从用户标注抓取，几乎无人工标注成本 | 定义 **三大任务**：章节分段 + 标题生成、给定分段生成标题、章节定位；提供 **零样本/微调** 基准 | 在 **YouCook2**、**ViTT** 上迁移学习显著提升密集视频字幕生成；展示数据规模与预训练的正相关性 |
| **28 – “SurrogatePrompt: Bypassing the Safety Filter of Text‑to‑Image Models via Substitution”** | 首次系统化 **Prompt Attack** 于闭源文本‑图像模型（Midjourney），成功规避安全过滤 | **LLM 生成攻击提示 → 图像‑文本 ↔ 图像‑图像** 的三段式自动化管线；实现 **88%** 成功率 | 生成大量 NSFW、政治暴力伪造图像，指出当前安全过滤的薄弱环节 |
| **33 – “Q‑Bench: A Benchmark for General‑Purpose Foundation Models on Low‑level Vision”** | 为 **LLM + Vision** 基础模型提供 **低层视觉**（感知、描述、质量评估）三维评测框架 | 包含 **LLVisionQA**（2 990 张问答）、**LLDescribe**（499 张专家长描述）以及 **IQA** 质量预测 | 发现主流 MLLM 在低层任务上仍不稳定，提供方向性改进（如加入专门的低层感知头） |
| **42 – “CLIP‑DIY: CLIP Dense Inference Yields Open‑Vocabulary Semantic Segmentation For‑Free”** | **Zero‑training** 方案，直接将 **CLIP** 分类能力扩展至 **像素级** 分割 | 多尺度 **patch‑level CLIP** 推理 + **无监督目标定位** 引导；不需要任何标注 | 在 **PASCAL VOC**、**COCO** 上实现 SOTA 零样本分割，展示 CLIP 在密集任务的潜在价值 |
| **48 – “DeepSpeed‑VisualChat: Multi‑Round Multi‑Image Interleave Chat via Multi‑Modal Causal Attention”** | 解决 **多轮多图** 对话中 **图文交叉注意** 的算力与数据瓶颈 | 引入 **Multi‑Modal Causal Attention** 与 **数据混合**；支持最高 **70B** 参数的 LLM 进行图文交互 | 与现有多模态聊天框架相比，显著提升可扩展性与对话流畅度，适用于搜索、客服等实际应用 |
| **57 – “Free‑Bloom: Zero‑Shot Text‑to‑Video Generator with LLM Director and LDM Animator”** | 完全 **零样本** 文本‑到‑视频生成管线，采用 **LLM** 生成语义连贯的 **prompt 序列**，**LDM** 负责帧渲染 | 关键技术：**Joint Noise Sampling**、**Step‑Aware Attention Shift**、**Dual‑Path Interpolation**，保证 **时序一致性** 与 **高清画质** | 在无任何视频数据训练的前提下，可生成复杂场景（如花开过程），展示大模型协同生成的可行性 |

### 2.2 自监督、对比学习与特征重构  

| 论文 | 核心创新 | 关键技术 | 实验/结果 |
|------|----------|----------|-----------|
| **3 – “PARTICLE: Part Discovery and Contrastive Learning for Fine‑grained Recognition”** | 通过 **部件发现 + 对比学习** 改进细粒分类与分割 | ① 像素表征聚类发现部件；② **Part‑Centric** 对比学习；③ 对 **CNN** 与 **ViT** 表征进行比较 | 在 **CUB**, **FGVC‑Aircraft**, **Stanford Cars** 上线性评估提升 6‑9%；在少样本分割任务也有显著增益 |
| **11 – “Subspace‑Guided Feature Reconstruction for Unsupervised Anomaly Localization”** | **子空间引导** 的特征重构，克服记忆库容量限制 | 构建 **低维子空间**，使用 **自表达模型** 线性组合重构异常样本；稀疏采样降低内存 | 在三大异常定位基准实现 SOTA，尤其在稀疏记忆情况下鲁棒性更强 |
| **12 – “Recursive Counterfactual Deconfounding for Object Recognition”** | 通过 **递归对抗事实因子** 消除特征中的混淆变量 | 构建 **Factual Graph** 与 **Counterfactual Graph**，递归更新；加入 **负相关约束** | 在闭集与开放集识别上均超过 11 种 SOTA 基线，提升 2‑4% 精度 |
| **29 – “Masked Image Residual Learning for Scaling Deeper Vision Transformers”** | 发现 **深层 ViT** 在 **Masked Image Modeling** 中出现 **退化**，提出 **残差学习** 缓解 | 将 MIM 目标改为 **恢复残差图像**，让深层特征专注细节 | 训练 **ViT‑S‑54**（4.5× 深）与 **ViT‑B‑48**（2× 深）在 ImageNet 达 **86.2%** top‑1，且在检测、分割上通用性强 |
| **40 – “SINCERE: Supervised Information Noise‑Contrastive Estimation REvisited”** | 指出经典 **SupCon** 损失会导致 **同类内部排斥**，提出 **SINCERE** 消除该问题 | 采用 **信息论** 推导的 **对称 KL** 边界；理论上保证同类靠拢 | 在多个迁移学习基准上提升分类准确率，证实消除 intra‑class repulsion 的有效性 |
| **41 – “Calibration‑based Dual Prototypical Contrastive Learning (CDPCL)”** | 在 **领域泛化分割** 中对 **原型不一致** 进行校准 | **不确定性引导 PCL** 与 **硬权重 PCL** 双层对比学习；使用 **不确定性概率矩阵** 调整原型权重 | 在 GTA5→Cityscapes 等跨域分割任务上取得 SOTA；展示原型校准对跨域鲁棒性的关键作用 |
| **45 – “Dataset Diffusion: Diffusion‑based Synthetic Dataset Generation for Pixel‑Level Semantic Segmentation”** | 使用 **Stable Diffusion** 直接生成 **像素级分割标签**（而非仅图像标签） | 三大技术：**Class‑Prompt Appending**、**Class‑Prompt Cross‑Attention**、**Self‑Attention Exponentiation**；加入 **不确定区域忽略** | 在 **PASCAL VOC**、**MSCOCO** 上显著超越同类合成数据方案，证明 diffusion 可作为高效的标注工具 |
| **46 – “Overview of Class Activation Maps for Visualization Explainability”** | 系统回顾 **CAM** 发展，梳理评估指标与提升手段 | 总结 **Grad‑CAM、Score‑CAM、Layer‑CAM** 等变体；讨论 **可解释性指标**（IoU、pointing game） | 为后续解释方法提供理论与实用参考，推动 XAI 在 CV 中的标准化 |

### 2.3 高效/轻量模型、压缩与加速
