# 2024-08-21 · cs.CV · Part 1/1

> 论文数：82 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑08‑21 cs.CV 当日研究动态报告  

**报告撰写原则**  
- 仅依据论文标题与摘要中的信息进行阐述，严禁增添或推测未出现的内容。  
- 所有模型、数据集、方法、指标等专有名词均保留原英文写法。  
- 采用层次分明的结构，兼顾专业深度与科普可读性，帮助非专业读者快速把握核心贡献。  

---

## 1️⃣ 今日热点方向概览

| 方向 | 关键关键词 | 代表性论文（编号） |
|------|------------|-------------------|
| **缺陷/质量检测与工业视觉** | crack detection, Irregularity inspection, anomaly detection, rolling‑shutter correction, SAR despeckling | 1, 2, 48, 24, 40 |
| **多模态大语言模型（MLLM）在视觉任务中的突破** | video emotion recognition, few‑shot LVLM classification, fashion retrieval & generation, geo‑localization agents, geometric reasoning, facial emotion, efficient vision‑language alignment | 7, 9, 10, 12, 19, 26, 69, 73 |
| **生成式扩散模型的“修复‑编辑‑合成”** | blind image restoration, video inpainting, controllable video generation, diffusion‑based shadow detection, prompt weighting, object‑count control, adversarial attack on diffusion | 8, 21, 34, 68, 58, 60, 71 |
| **半监督／自监督学习的提升** | LiDAR semantic segmentation, 3D scene completion, anomaly refinement, rolling‑shutter self‑supervision, test‑time adaptation, positional prompting in 3D, low‑light tracking, synthetic‑image lifespan | 6, 47, 48, 24, 33, 50, 31, 43 |
| **联邦学习、知识蒸馏与公平/偏差缓解** | parameter skew, FedSA, bias‑mitigation by feature addition, fairness in biometric quality, knowledge‑distillation with activation mapping, rotated equivariance | 5, 28, 18, 35, 66 |
| **3D 重建、视图合成与新颖表示** | indoor panorama → 3D, Gaussian splatting, rain‑scene reconstruction, distractor‑robust GS, 3D occupancy prediction, point‑cloud transformers, BEV occupancy, test‑time adaptation | 25, 56, 42, 29, 32, 33, 31 |
| **特殊任务（医学、情感、车辆、人体）** | chest‑X‑ray cross‑disease transfer, facial emotion LLM, speech‑driven 3D talking face, vehicle‑color recognition, human‑layered 3D generation | 37, 26, 39, 52, 16 |
| **可解释性、评估基准与公平性研究** | prototypical parts benchmark, CHOTA cell‑tracking metric, video‑foundation model evaluation, graph analysis benchmark, depth‑height perception, lookism bias | 20, 51, 13, 75, 64, 30 |
| **视觉定位与地图匹配** | geo‑localization multi‑agent, visual‑localization across map types, global‑local descriptor fusion | 12, 78, 80 |
| **交互式与多感官生成** | multi‑sensory film director, auto‑scheduling agents, immersive 3D storytelling, synthetic aerial‑human data | 49, 70, 74 |

> **总体趋势**：  
> 1. **多模态大语言模型（MLLM）** 正从“视觉理解”向“几何推理、情感辨识、跨模态检索”等更深层次任务渗透。  
> 2. **生成式扩散模型** 正迈向“通用盲图像恢复”“视频完形填补”等更强的逆向推理能力，同时出现针对模型安全的攻击/防御研究。  
> 3. **半监督/自监督** 与 **知识蒸馏** 继续在资源受限场景（低标注、边缘设备）中发挥价值，尤其在 LiDAR、3D 占用预测、低光跟踪等方向。  
> 4. **公平性与偏差** 议题在视觉任务中获得更多关注，出现针对人种、外观（lookism）以及生物特征公平性的度量与缓解方案。  

---

## 2️⃣ 代表性工作细分与核心贡献

### 2.1 缺陷检测与工业质量检测
| 编号 | 核心贡献 | 方法亮点 | 任务场景 |
|------|----------|----------|----------|
| **1** | 提出 **CNN‑based crack detection**，在 Additive Manufacturing (AM) 表面实现 99.54% 的检测精度。 | 完全摆脱传统 IPT 的特征工程，使用 **LabelImg** 进行快速标注，结合 **OpenCV** 预处理提升鲁棒性。 | 高精度的工业裂纹检测，可直接用于现场自动化质检。 |
| **2** | 基于 **Neural Radiance Field (NeRF)** 构建 3D 双模型，对大型机械（如塔式结构）进行缺陷比对检测。 | 通过两套数字 twins 的 3D 接口差异完成自动化缺陷定位，解决高空、难以人工检测的问题。 | 大型工业设施（塔、桥梁等）远程无接触缺陷监测。 |
| **48** | **Iterative Refinement Process (IRP)**，一种循环式自迭代的异常检测框架，专为工业质量控制设计。 | 在 **Kolektor SDD2** 与 **MVTec AD** 上通过循环剔除误导样本提升鲁棒性，尤其在噪声严重的场景。 | 适用于多种工业产品的异常检测，降低误报率。 |
| **24** | **SelfDRSC++**：全自监督双向滚动快门畸变校正网络。 | 引入 **bidirectional correlation matching** 与 **cycle‑consistency**，将 RS 到 GS 的映射视作帧插值问题；支持任意扫描时间的监督。 | 消除消费级摄像头滚动快门导致的运动畸变，提升后续视觉算法的质量。 |
| **40** | **MuChaPro**：多通道 SAR 去斑框架，通过 **投影‑恢复‑重组** 方式将单通道去斑技术迁移至极化/干涉 SAR。 | 支持自监督学习，无需大量标注 SAR 数据。 | SAR 极化/干涉图像的后处理，为后续分类与测高提供干净输入。 |

### 2.2 多模态大语言模型（MLLM）系列
| 编号 | 核心贡献 | 方法亮点 | 任务/应用 |
|------|----------|----------|-----------|
| **7** | **MER‑OV**：在 MER2024 挑战中使用 MLLM 生成 **开放词汇情感标签**，克服传统情感数据集标签固定的问题。 | 整合 **框架、数据生成、训练、结果融合** 四阶段流水线。 | 视频情感理解，支持细粒度情绪变化检测。 |
| **9** | 探讨 **LVLM 在 Few‑Shot Classification (FSC)** 中的局限，提出 **Meta‑learning + label‑augmentation + candidate‑selection** 三重提升。 | 使用 **字符扰动** 防止模型记忆响应格式；通过属性描述筛选候选，提升无调参少样本分类效果。 | 小样本图像分类（通用与细粒度），展示 LVLM 作为少样本学习者的潜力。 |
| **10** | **UniFashion**：统一的视觉‑语言框架，整合 **Diffusion + LLM** 实现时尚领域的 **检索 + 生成** 双任务。 | 通过 **embedding‑generation 统一体**，实现高保真、可控的时尚图像生成并同时提升检索性能。 | 时尚电商、创意设计领域的多模态检索与内容生成。 |
| **12** | **smileGeo**：基于多代理的 **LVLM** 集群协同进行 **视觉地理定位**，利用互联网‑enabled LVLM 互补知识。 | 动态学习策略降低冗余交互；在三大数据集上显著超越 SOTA。 | 无需外部 Geo‑tag 数据库的全球定位任务。 |
| **19** | **EAGLE**：针对几何推理任务的 **视觉‑中心增强框架**，分为 **Geometric Knowledge Injection** 与 **Geometric Knowledge Refinement**。 | 通过 LLM‑驱动 Chain‑of‑Thought 细化视觉注意力，显著提升几何图形理解与推理精度。 | 学术或工业中的几何图形分析、CAD 自动化审查。 |
| **26** | **EMO‑LLaMA**：面向 **Facial Emotion Recognition (FER)** 的指令微调 LLM，加入 **Face Info Mining** 与 **年龄‑性别‑种族** 提示。 | 融合 **预训练人脸分析网络** 的局部/全局特征，使用 **Gemini** 生成指令数据，达 SOTA 可比表现。 | 多模态情感理解、交互式系统中的情感感知。 |
| **69** | **EE‑MLLM**：提出 **Composite Attention** 替代传统自注意力，显著降低计算开销并复用 LLM 权重实现 **数据‑效率**。 | 训练‑free 变体 **EE‑MLLM‑F** 进一步削减计算；在 **MMBench**、**SeedBench** 等通用与细粒度任务上均领先。 | 大规模多模态推理平台，适用于资源受限部署。 |
| **73** | **SEA**：通过 **Token‑Level Supervised Embedding Alignment** 对视觉‑语言对齐进行细粒度约束。 | 在小模型（如 **Gemma‑2B**）上提升 7.6% 以上，解决大模型对齐容易、 小模型受限的痛点。 | 任何需要视觉‑语言融合的下游任务（检索、问答、生成）。 |

> **共性**：这些工作都把 **LLM 的语言理解能力** 与 **视觉感知** 通过 **适配器 / 轻量微调** 进行融合，侧重点从**情感、几何推理、跨语言检索**到**公平性**不等，但普遍遵循“**少量标注、指令微调、语言驱动视觉**”的趋势。

### 2.3 生成式扩散模型的修复、编辑与安全

| 编号 | 核心贡献 | 方法亮点 |
|------|----------|----------|
| **8** | **BIR‑D**：在盲图像恢复中引入 **可优化卷积核** 作为可学习的退化模型，并在每一步 Diffusion 动态更新。 | 提供 **自适应 guidance scale 经验公式**，免去网格搜索；在真实与合成降解上均优于无监督基线。 |
| **21** | **FFF‑VDI**（First Frame Filling Video Diffusion Inpainting）：把图像‑to‑video Diffusion 预训练模型的第一帧生成能力迁移至 **视频修补**。 | 通过噪声潜码传播和细致的 **first‑frame 填充**，克服光流不准导致的时序噪声累积。 |
| **34** | **TrackGo**：使用 **自由形状遮罩 + 运动箭头** 控制视频生成，并提出轻量 **TrackAdapter** 注入时间自注意力层。 | 在 **FVD、FID、ObjMC** 上取得 SOTA，兼顾灵活性与效率。 |
| **58** | **FRAP**：**Adaptive Prompt Weighting**，在每一步 Diffusion 中为不同 token 动态分配权重，以提升 **prompt‑image 对齐** 与图像真实性。 | 4 s 超越 **D&B** 的 Latency，兼容 **Prompt‑Rewriting LLM** 进一步提升对齐。 |
| **60** | **Detection‑Driven Object Count Optimization**：利用 **预训练计数模型 + 检测器** 引导 Diffusion，首次在 **外推 token** 复用上实现“一次优化，多次生成”。 | 解决计数模型在噪声图像上的不鲁棒、视角变化等问题，显著提升多类别计数准确性。 |
| **68** | **TBGDiff**（Timeline‑and‑Boundary Guided Diffusion）：把 **时序导引（past‑future）** 与 **阴影边界注意力** 融入 Diffusion，解决视频阴影检测的时空建模难题。 | 引入 **双尺度聚合（DSA）** 与 **Shadow Boundary Aware Attention**，在多个数据集上领先 SOTA。 |
| **71** | **AtkPDM**：针对 **Pixel‑Domain Diffusion Models** 的有效 **逃逸攻击**，通过 **特征表示攻击损失** 与 **潜码优化** 破坏编辑过程。 | 在 **SDEdit** 等主流 PDM 上实现高成功率且保持视觉自然感，展示了 PDM 的安全隐患。 |

> **趋势洞察**：  
> 1. **盲恢复** 正在从“固定退化假设”转向 **learnable degradation kernels**，实现更通用的图像修复。  
> 2. **视频生成/修补** 趋向 **Diffusion + 控制信号（遮罩、运动、边界）** 的组合，以实现细粒度时空控制。  
> 3. 随着 **Diffusion** 被广泛用于生成与编辑，**安全攻击与防御**（如 71）成为新兴的研究热点。  

### 2.4 半监督 / 自监督学习的提升

| 编号 | 核心贡献 | 方法亮点 |
|------|----------|----------|
