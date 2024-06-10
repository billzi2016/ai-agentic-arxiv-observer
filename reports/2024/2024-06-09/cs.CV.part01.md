# 2024-06-09 · cs.CV · Part 1/1

> 论文数：49 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑06‑09 cs.CV 研究动态报告  

**数据来源**：本日 arXiv cs.CV 类别共 49 篇论文（标题+摘要）。报告严格依据作者提供的摘要撰写，未对未出现的信息进行推断或捏造。所有模型、数据集、方法名称均保留原文英文，未进行中文翻译。

---

## 1. 本日热点方向概览  

| 方向 | 代表性论文（篇号） | 关键技术/创新点 |
|------|-------------------|----------------|
| **文本‑图像生成、偏见控制与个性化** | 1、7、21、17 | Prompt‑modifier 偏见分析、参数秩约束（PaRa）、高效潜在一致性模型（TLCM）、二值化扩散（BI‑DiffSR） |
| **跨模态检索 / 文本‑图像对齐** | 4、5、32、33、23 | 双向一对多嵌入对齐（Beat）、密集音视觉对齐（DenseAV）、统一生成‑检索框架（TIGeR）、冻结大模型视觉 grounding（F‑LMM） |
| **视频生成与可控合成** | 6、29、31、30 | 目标框运动控制的 Diffusion（Ctrl‑V）、物理世界延迟攻击（SlowPerception、ControlLoc）、时空注意力的 SAM‑PM |
| **3D 重建与场景渲染** | 9、23、39、43、45 | 细粒度几何‑纹理细化（GTR）、视图一致深度‑法向正则化（VCR‑GauS）、反射分离（RefGaussian）、信息驱动动态 Gaussian（InfoGaussian）、点云→可渲染 Gaussian（Bits‑to‑Photon） |
| **医学影像分析** | 2、12、20、27、34 | 半监督时序 OCT（Glaucoma progression）、演化感知 Coreset（EVA）、State‑Space MRI 分类（Vision Mamba）、无卷积‑注意力 Mamba 心脏分割（CAMS‑Net）、多染色乳腺组织分割 |
| **轻量化骨干网络与移动视觉** | 3、36、38 | 资源高效 CNN 骨干对比、Mamba‑YOLO、MobileViGv2（图卷积） |
| **异常检测与少样本学习** | 8、11、22 | 多类异常分类 + Few‑shot（PatchCore+RelationNet）、双时空关系检测（SRC‑Net）、几何一致预训练对应剔除（GeneralPruner） |
| **对抗鲁棒性与安全** | 46、40、29、31 | 均值中心稀疏化（MeanSparse）、自监督对抗训练（单目深度）、物理延迟攻击、全局位置篡改攻击 |
| **数据压缩/蒸馏/合成** | 15、21、45、41 | 分层特征蒸馏（H‑PD）、训练‑高效一致性模型（TLCM）、点云压缩直接解码 Gaussian、指数索引累加器（FP/Posit） |
| **其他** | 13、24、25、26、35、44、48、49 | 多模态 3D 人体姿态、低标注伪标签皮肤检测、二阶导数边缘检测、3D Visual Grounding综述、航空影像标注工具箱、Bangladesh LULC 数据集、天气语义分割挑战、无网格弹性仿真 |

> **总体趋势**：  
> 1. **大模型 + 控制**：在文本‑图像、视频、3D 场景等生成任务中，研究重点从“提升生成质量”转向“可控合成、偏见调节、推理效率”。  
> 2. **跨模态对齐深化**：从单一模态的特征学习，向“音‑视‑文”全对齐（DenseAV）以及 “冻结 LMM + 轻量化 grounding” (F‑LMM) 迁移。  
> 3. **轻量化 & 移动端**：State‑Space (Mamba 系列)、Efficient CNN、MobileViGv2 等在保持性能的同时，大幅降低 FLOPs 与显存。  
> 4. **安全与伦理**：两类工作并行：① 对生成模型偏见进行系统化评估（Paper 1）；② 通过物理世界对自动驾驶感知施加新型攻击（Paper 29、31），以及对应的鲁棒性防御（MeanSparse、Self‑supervised Adversarial Training）。  
> 5. **医学影像深耕**：从结构‑功能关联 (Glaucoma) 到全 3D MRI 分类 (Vision Mamba) 再到高效核心集压缩 (EVA)，体现对数据稀缺、计算资源受限的场景的专注。  

下面对每个热点方向的代表性工作逐篇展开，兼顾方法细节、实验场景以及可能的应用前景。

---

## 2. 代表性工作与核心贡献  

### 2.1 文本‑图像生成的偏见控制 & 个性化  

| 论文 | 关键贡献 |
|------|----------|
| **[1] Can Prompt Modifiers Control Bias?** | - 系统评估 Stable Diffusion、DALL‑E 3、Adobe Firefly 在性别、种族、地域等四类偏见上的表现。<br>- 引入 **Prompt Modifier**（修饰词）与 **Prompt Sequencing** 两个维度，构建 **Bias Sensitivity Taxonomy**，提供量化偏见强度的框架。<br>- 强调 Prompt Engineering 可部分调节偏见，但仍需统一评价标准与伦理治理。 |
| **[7] PaRa: Personalizing Text-to-Image Diffusion via Parameter Rank Reduction** | - 通过 **参数秩约束 (Parameter Rank Reduction)** 将扩散模型的自由度压缩至目标概念的低维子空间，实现 “少样本个性化”。<br>- 与 LoRA 相比，参数学习量下降 2×，且在单/多主题生成与单图编辑上表现更佳。 |
| **[21] TLCM: Training‑efficient Latent Consistency Model** | - **数据‑free** 多步潜在一致性蒸馏（MLCD）将大型 LDM（如 SDXL）压缩至 2‑8 步采样。<br>- 使用 **分布匹配、对抗学习、偏好学习** 兼容无真实数据的情形，70 h 训练即可在 MS‑COCO‑5K 达到 CLIP Score 33.68、Aesthetic 5.97，超过教师模型的人类偏好。 |
| **[17] Binarized Diffusion Model for Image Super‑Resolution (BI‑DiffSR)** | - 设计 **UNet‑Binarized** 架构，配合 **CP‑Down / CP‑Up** 保持像素尺度一致，**CS‑Fusion** 强化跨层特征融合。<br>- **TaR / TaA** 在不同时间步动态调节激活分布，实现二值化后仍保持 SR 细节。 |

> **科普解读**：  
> - **Prompt Modifier** 类似于在画画时加一句“在亚洲的城市”。这种细微的文字变化会让模型在生成图像时倾向于特定地域、性别或肤色，从而**降低或放大偏见**。  
> - **参数秩约束** 把模型的“画笔数量”限制在只需要描绘目标概念的最小集合，既保持原模型的多语言编辑能力，又让模型快速学习新风格。  

### 2.2 跨模态检索与视觉 grounding  

| 论文 | 关键贡献 |
|------|----------|
| **[4] Beat: Bi‑directional One‑to‑Many Embedding Alignment** | - 提出 **双向一对多嵌入范式**，为每个文本/图像样本生成 **多特征**（无额外参数），显式对齐 **一对多** 的正样本关系，显著提升 TPR 数据集 R@1（CUHK‑PEDES 65.61%）。 |
| **[5] DenseAV: Self‑supervised Visual Grounding of Sound and Language** | - **Dual‑encoder** 通过 **多头特征聚合** 对密集图像‑音频特征做对比学习，实现 **无标注** 的词义定位与声音定位。<br>- 在新建的 **Speech‑Prompted**、**Sound‑Prompted** 语义分割基准上超越 ImageBind。 |
| **[32] TIGeR: Unifying Text‑to‑Image Generation and Retrieval** | - 将 **Large Multimodal Model (LMM)** 同时用于 **生成** 与 **检索**，通过 **生成检索自回归** 和 **自动决策机制** 选取生成或检索的最佳图像。<br>- 新建 **TIGeR‑Bench** 覆盖创意与知识密集两大域，实验显示统一框架优于单独检索/生成模型。 |
| **[33] F‑LMM: Grounding Frozen Large Multimodal Models** | - 只在 LMM 上加入 **少量 CNN 层**，把 **注意力权重 → mask logits**，随后使用 **SAM** 细化，既保留对话能力，又实现高质量 **referring expression segmentation**。 |
| **[23] VCR‑GauS: View Consistent Depth‑Normal Regularizer for Gaussian Surface Reconstruction** | - 为 3D Gaussian Splatting 引入 **深度‑法向正则化**，通过 **跨视图置信度** 消除法向不一致，提升表面质量并保持渲染速度。 |

> **科普解读**：  
> - 在 **Beat** 中，“一对多”指的是同一段文字可能对应多张姿态略有差异的图片，模型学习同时匹配这些不同的正样本，避免只捕捉单一映射。  
> - **DenseAV** 类似于让 AI 同时听声音、读文字、观看画面，自己找出“狗叫声对应的画面位置”，不需要人工标注。

### 2.3 可控视频生成与物理世界攻击  

| 论文 | 关键贡献 |
|------|----------|
| **[6] Ctrl‑V: Higher Fidelity Video Generation with Bounding‑Box Controlled Object Motion** | - **三段式**：① 用 **Bounding‑Box** 控制对象位置/姿态；② 专门的 **轨迹预测模型** 预测时序；③ 在 **Stable Video Diffusion (SVD)** 上做 **条件扩散** 生成高保真视频。<br>- 在 KITTI、nuScenes 等自动驾驶数据集上实现精准、可控的合成视频。 |
| **[29] SlowPerception: Physical‑World Latency Attack against Visual Perception in Autonomous Driving** | - 通过 **投影仪生成幻影物体** 增大 **NMS** 与 **MOT** 的计算量，导致感知系统 **秒级延迟**（平均 2.5 s）。<br>- 在真实汽车、工业级 AD 车载平台上实现 97 % 触发率，显著提升攻击成功率。 |
| **[31] ControlLoc: Physical‑World Hijacking Attack on Visual Perception in Autonomous Driving** | - 两阶段 **位置优化 + Patch 生成**，实现对 **目标检测+跟踪** 的同步位置信息篡改，攻击成功率 98.1 %（数字世界）与 77.5 %（真实场景）。 |
| **[30] SAM‑PM: Enhancing Video Camouflaged Object Detection using Spatio‑Temporal Attention** | - 将 **Segment Anything Model (SAM)** 与 **时空交叉注意力** 结合，增添 **Propagation Module**（<1% 参数）实现视频伪装目标的时序一致分割，显著提升 VCOD 基准。 |
| **[20] Vision Mamba: Cutting‑Edge Classification of Alzheimer’s Disease with 3D MRI Scans** | - 虽不是视频生成，却展示 **State‑Space Model (SSM, Mamba)** 在 3D 医学体积数据上兼具 **长程依赖捕获** 与 **线性复杂度**，为高维时空序列提供新思路。 |

> **科普解读**：  
> - **Ctrl‑V** 的核心是先让用户画出「车子从左下角移动到右上角」的框，然后系统自动算出平滑轨迹并把对应的画面填进去，类似于在动画软件里预先绘制关键帧。  
> - **SlowPerception** 与 **ControlLoc** 则把攻击从“改变像素”转向“拖慢感知”。想象街道上投射出成千上万的“幻影”小车，摄像头要花更多时间去过滤这些无用检测，从而导致决策迟缓甚至事故。

### 2.4 3D 场景重建、渲染与几何细化  

| 论文 | 关键贡献 |
|------|----------|
| **[9] GTR: Improving Large 3D Reconstruction Models through Geometry and Texture Refinement** | - 基于 **LRM**（Transformer‑triplane + NeRF）加入 **可微网格提取** 与 **全分辨率几何监督**，随后进行 **4 s** 的 per‑instance 纹理微调，PSNR 从 28.67 → 29.79，显著提升复杂纹理（文字、肖像）重建。 |
| **[23] VCR‑GauS** | - 对 **3D Gaussian Splatting** 加入 **深度‑法向正则化** 与 **置信度项**，解决法向跨视图不一致导致的表面噪声；实现 100+ FPS 渲染并保持高质量外观。 |
| **[39] RefGaussian** | - 将场景分解为 **透射 + 反射** 两个分量，用 **双 Spherical Harmonics** 表示，并通过 **局部平滑正则** 消除反射误差，实现真实感反射渲染与编辑。 |
| **[43] InfoGaussian** | - 引入 **互信息（Mutual Information）** 约束，对 **Gaussian** 运动网络的 Jacobian 进行轻量化对齐，确保同一物体的多个 Gaussian 在运动时保持共振，提升多对象动态一致性与 3D 分割。 |
| **[45] Bits‑to‑Photon** | - 端到端学习 **点云压缩 → 可直接渲染的
