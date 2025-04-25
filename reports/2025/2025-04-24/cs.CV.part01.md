# 2025-04-24 · cs.CV · Part 1/1

> 论文数：71 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑04‑24 cs.CV 每日研究动态报告  

**数据来源**：本日收集的 71 篇 arXiv 计算机视觉（cs.CV）论文的标题与摘要。  
**编写原则**：全部基于摘要原文，严格保留模型、数据集、方法名称的英文原形；不进行任何捏造或推断；按照研究主题划分，先概述共性，再逐篇阐释核心贡献、技术亮点、实验场景及值得关注的趋势。  

---

## Ⅰ. 热点方向概览

| 研究方向 | 代表性论文（数量） | 关键技术趋势 |
|----------|-------------------|--------------|
| **多模态大语言模型（VLM / MLLM）在视频、情感、空间推理等任务的扩展** | PhysioSync、MASR、Perspective‑Aware Reasoning、TimeChat‑Online、TimeSoccer、FRAG、Visual & Textual Prompts in VLLMs、TRACE、V​EU‑Bench、UniME、Token‑Shuffle 等（≈15） | ① **跨模态对齐**：对比学习、跨模态一致性对齐（CM‑CA）<br>② **时间冗余削减**：Differential Token Drop、帧选择（FRAG）<br>③ **视角/透视推理**：抽象视角变换（APC）<br>④ **高分辨率生成**：Token‑Shuffle 通过通道合并实现 2048×2048 生成 |
| **基础模型（Foundation/Geospatial）在遥感与地理信息的适配与高效微调** | A Genealogy of Foundation Models in Remote Sensing、Fine‑tune Smarter, Not Harder、S2S‑Net、DeepScenario、DARai、DynPose‑100K（≈7） | ① **多传感器融合**：从单传感器向多传感器、跨模态 foundation models 转移<br>② **参数高效微调（PEFT）**：在保持预训练特征的同时降低显存/算力需求<br>③ **数据采集创新**：无人机单目轨迹、动态互联网视频姿态标注 |
| **扩散模型与神经符号/几何控制的生成任务** | NeuS‑E、GTF、3DV‑TON、Step1X‑Edit、DPMambaIR、Token‑Shuffle、EDIF (DIVE) 等（≈8） | ① **零训练/后处理强化**：NeuS‑E 通过神经符号反馈实现零训练视频提升<br>② **噪声几何控制**：GTF 通过噪声几何关系实现多模态、无训练的语义编辑<br>③ **高效解码**：Token‑Shuffle 把视觉码转为低维 token，大幅降低 AR 生成成本 |
| **深度伪造检测 & 图像安全防护** | Towards Generalizable Deepfake Detection、Tangible Attack (TBA)、JPEG Fixed Points、DCT‑Shield、Adversarially‑Robust Dehazing、Fine‑tune Smarter…等（≈6） | ① **空间‑频率协同**：多尺度 DCT 与差分累计捕获频域伪造特征<br>② **对抗鲁棒**：在频域添加对抗噪声（DCT‑Shield）或在像素域做微小扰动（TBA）<br>③ **可验证的篡改痕迹**：JPEG 固定点提供无损篡改指示 |
| **3D 感知、点云/ LiDAR 表示与压缩** | Range Image‑Based Implicit Neural Compression、I‑INR、DiMeR、PICO、LiDPM、S2S‑Net、DeepScenario 等（≈8） | ① **隐式神经表示（INR）+ 迭代细化**：I‑INR 在保留高频细节上提升 PSNR<br>② **跨视角/多传感器数据**：利用多 LiDAR 传感器的 Sensor2Sensor 域适应（S2S‑Net）<br>③ **Sparse‑view mesh 重建**：DiMeR 通过几何‑纹理解耦实现更稳健的网格恢复 |
| **医学影像分割、诊断与质量评估** | Advanced Segmentation of Diabetic Retinopathy Lesions、Mamba‑Sea、SPIPS、Xception‑NGBoost for Monkeypox、E‑SVI 等（≈5） | ① **深层语义 + 低层感知融合**：SPIPS 把高层语义与传统 IQA 指标结合<br>② **Mamba（状态空间）模型**：在医学分割中捕获长程依赖并实现 >90% Dice<br>③ **轻量化且高准确度的关键点描述**：EdgePoint2 在嵌入维度与效率之间取得平衡 |
| **新数据集与基准** | DeepScenario、DynPose‑100K、DARai、HR‑VVT、StreamingBench、OvOBench、Video‑MME、MLVU、VCBENCH 等（≈10） | ① **从“云端”到“现场”**：街景视角的无监督城市地类聚类、动态视频的实时交互基准<br>② **跨模态标注**：DARai 提供 20 种传感器的层次标注，支持多层次行为预测<br>③ **长视频/文档理解**：FRAG、TimeChat‑Online 通过帧/片段筛选实现长时上下文的高效推理 |
| **模型压缩、量化与高效推理** | Adaptive Step Size Quantization (ASQ)、EdgePoint2、Token‑Shuffle、Fast Autoregressive (FAR)、Token‑Sequence Compression 等（≈5） | ① **自适应步长量化**：ASQ 在保持 4‑bit 量化的同时在 ImageNet 上实现正向提升<br>② **轻量关键点描述子**：EdgePoint2 用低维 (32/48/64) 向量保持 SOTA 精度<br>③ **视觉 token 结构压缩**：Token‑Sequence Compression 通过聚类层级合并显著降低跨模态计算开销 |
| **其他综述与评测** | 1) **YOLO 十年回顾**；2) **KB‑VQA 综合调查**；3) **RNA 亚细胞定位预测综述**（≈3） | 对已有技术进行系统梳理，为后续研究指明缺口（如在 VQA 中知识检索的高效实现、YOLO 在嵌入式实时场景的演进） |

---

## Ⅱ. 代表性工作详解（按主题分块）

### 1️⃣ 多模态大语言模型（VLM / MLLM）在视频与跨模态推理的突破

| 编号 | 论文 | 核心贡献 / 方法亮点 | 任务场景 | 实验/数据集 |
|------|------|-------------------|----------|--------------|
| **[2]** | **PhysioSync** | ① **跨模态对比学习**（CM‑CA）对齐 EEG 与外周生理信号（PPS）<br>② **长短期时间对比学习**（LS‑TCL）捕获情绪的多尺度时间同步 | EEG‑中心情绪识别（单模/跨模） | DEAP、DREAMER |
| **[5]** | **Perspective‑Aware Reasoning via Mental Imagery Simulation** | 引入 **Abstract Perspective Change (APC)**：基于对象检测、分割、姿态估计构建抽象场景，再进行视角变换；实现从 3D 场景抽象到 2D 视觉语言推理的桥接 | 视觉‑语言模型的透视感知（人工监督视角切换） | 合成与真实图像基准，超越细调的空间推理模型 |
| **[6]** | **MASR** | **Multimodal Coarse‑to‑fine Relevance Sensing (MCRS)** + **Dilated Temporal Expansion (DTE)**，实现对关键视频片段的自适应聚焦；自我反思循环提升对长视频的查询响应 | Agent‑based 视频问答（EgoSchema、Next‑QA、IntentQA、Video‑MME） | 在四个数据集上取得 0.2‑0.3% SOTA 增益，EgoSchema 上提升 5% |
| **[8]** | **Visual and Textual Prompts in VLLMs for Enhancing Emotion Recognition** | **Set‑of‑Vision‑Text Prompting (SoVTP)**：将边框、关键点、面部动作单元、身体姿态、场景上下文等多模态信息并入统一 Prompt，提升 VLLM 的零样本情感识别能力 | 视频情感识别（真实社交场景） | 通过显著提升对比基线的准确率验证 |
| **[17]** | **TimeChat‑Online** | **Differential Token Drop (DTD)**：受“Change Blindness”启发，剔除冗余视觉 token，仅保留时间上有意义的变化；实现 82.8% token 减少且性能损失 <1% | 在线直播流实时交互（StreamingBench、OvOBench） | 通过 139K 帧流数据集展示 “Proactive Response” 能力 |
| **[20]** | **TimeSoccer** | **端到端单锚点密集视频字幕（SDVC）** + **MoFA‑Select**（基于运动感知的帧压缩）实现长达 45‑minute 全场足球视频的时间定位 + 文本生成 | 足球赛全场评论生成 | 在公开赛季数据集上获得 SOTA（统一模型） |
| **[29]** | **FRAG** | **帧选择增强生成**：先独立打分每帧，再 Top‑K 选取；无需长上下文 LMM，直接使用 LLaVA‑OneVision / InternVL2 进行推理 | 长视频 & 多页文档理解 | 在 MLVU、Video‑MME、MP‑DocVQA 上分别提升 5.8% / 3.7% / 20% |
| **[31]** | **Enhanced Sample Selection with Confidence Tracking** | 通过 **Mann‑Kendall 趋势检验** 追踪标注标签的置信度增长速度，识别 “正确但难学” 样本，提升噪标签学习的 **Precision‑Recall** 权衡 | 图像分类（噪标签） | 与多种基线组合提升整体准确率 |
| **[34]** | **TableCenterNet** | **一阶段并行回归** 同时输出表格的空间坐标与逻辑结构，摆脱两阶段解码的繁琐与延迟 | 表格结构识别 | 在 TableGraph‑24k 上达 SOTA |
| **[48]** | **CLIPSE** | 轻量化 **CLIP**‑驱动的图像检索引擎，提供开箱即用的向量索引与文本查询接口 | 研究型图像检索 | 支持小规模数据集，提供分布式扩展思路 |
| **[66]** | **DCT‑Shield** | 直接在 **DCT** 系数层面加入对抗噪声，兼容 JPEG 压缩，降低视觉可见性；防止使用扩散模型进行恶意编辑 | 图像安全防护 | 在多任务编辑基准上保持与像素空间对抗相近的保护效果且视觉失真更低 |
| **[67]** | **TRACE** | 采用 **视觉上下文增强** + **Caption‑Scoring** + **CLIP 文本编码器层级微调**，实现对 **Memes** 中隐蔽仇恨信息的高效检测 | 社交媒体仇恨 MEME 检测 | 在 Hateful‑Memes 与 MultiOFF 上分别达到 0.807/0.673 的 SOTA |

> **趋势提示**：  
> - **跨模态对齐与时间冗余消除** 正在成为实用化的关键；  
> - **Prompting 体系化**（视觉、文本、结构化提示）提升零样本与少样本能力；  
> - **轻量化、无需大规模微调** 的方法（如 Neuro‑Symbolic Feedback、FRAG）在资源受限场景具备显著优势。

### 2️⃣ 基础模型与参数高效微调在遥感/地理空间的落地

| 编号 | 论文 | 关键技术 | 适用场景 | 评测 |
|------|------|----------|----------|------|
| **[3]** | **A Genealogy of Foundation Models in Remote Sensing** | 梳理单传感器 → 多传感器 foundation model 演进；讨论 **计算资源** 与 **跨模态学习** 的权衡 | 远程感知特征学习 | 为后续研究指明“多传感器融合”是主流趋势 |
| **[23]** | **Fine‑tune Smarter, Not Harder: Parameter‑Efficient Fine‑Tuning for Geospatial Foundation Models** | 系统评估 LoRA、Adapter、Prefix 等 PEFT 在 5 类 EO 数据集的表现；推荐 **UNet** 解码器 + **无 metadata** 微调配置 | EO 图像分割、土地覆盖、灾害监测 | PEFT 与全微调在准确率、泛化、显存占用上均有优势；实现 TerraTorch 开源集成 |
| **[24]** | **S2S‑Net** | 针对 **Sensor2Sensor** 域差异的 **鲁棒网络**，在 SCOPE 三 LiDAR 传感器之间实现 **跨域适配**；对比 SOTA 方法差距 **44%** | V2V 车间协同感知 | 在 SCOPE 数据集上显著领先 |
| **[21]** | **DeepScenario Open 3D Dataset** | **单目无人机摄像头追踪** 生成 6‑DOF 轨迹、14 类交通参与者，覆盖 5 个城市多样场景 | 自动驾驶轨迹预测、规划、场景生成 | 提供在线可视化平台，已被多项运动预测/生成工作采用 |
| **[58]** | **Dynamic Camera Poses and Where to Find Them** | **DynPose‑100K**：大规模动态互联网视频标注相机姿态；结合点跟踪 + 动态遮挡 + SfM | 视频生成、动作捕捉、虚拟摄像机路径 | 公开数据与基准，对姿态估计方法提供新测评标准 |
| **[40]** | **Unsupervised Urban Land Use Mapping** | **街景对比聚类 + 地理先验**（Tobler 法则）实现无监督土地利用划分 | 城市规划、资源管理 | 在两个城市的街景数据集上展示可定制的聚类结果 |
| **[51]** | **Hierarchical and Multimodal Data for Daily Activity Understanding** | **DARai**：200h、20 传感器、多层级标注的日常活动数据集 | 多模态行为识别、预测、跨传感器迁移 | 通过单／多模态基线揭示传感器间互补性与挑战 |

> **趋势提示**：  
> - **跨传感器、跨模态的基金模型** 正在从“单一光谱”向 “全光谱、多视角
