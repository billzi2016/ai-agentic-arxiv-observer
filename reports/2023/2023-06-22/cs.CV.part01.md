# 2023-06-22 · cs.CV · Part 1/1

> 论文数：33 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2023‑06‑22 cs.CV 科研动态报告  
（共 33 篇论文，全部基于原始摘要撰写，未加入任何推测）

---

### Ⅰ. 当日热点方向概览  

| 方向 | 主要研究问题 | 典型代表 |
|------|--------------|----------|
| **对抗鲁棒性与安全** | ① 通过训练或梯度技巧提升模型对 **adversarial patch / adversarial example** 的抵抗力<br>② 评估与提升 **语义分割**、**人脸识别**、**图像分类** 的鲁棒性<br>③ 逆向利用模型漏洞进行 **属性‑条件对抗生成** | 1‑Revisiting Image Classifier Training for Improved Certified Robust Defense、9‑Rethinking the Backward Propagation for Adversarial Transferability、17‑Towards Reliable Evaluation and Fast Training of Robust Semantic Segmentation、25‑Evading Forensic Classifiers with Attribute‑Conditioned Adversarial Faces |
| **多模态融合与跨模态学习** | ① 跨传感器（RGB‑NIR、RGB‑Depth、SAR‑EO）信息融合<br>② **未见模态组合** 的推理能力<br>③ 将 **光学 PSF**、**文本** 等视作额外模态，联合学习 | 2‑RXFOOD、4‑MultiEarth SAR→EO、14‑Learning Unseen Modality Interaction、18‑Minimalist and High‑Quality Panoramic Imaging with PSF‑aware Transformers |
| **基础模型适配 / 高效微调** | ① 让 **CLIP、SAM、ViT** 等大模型在下游任务上 **“热插拔”**，无需全网重训<br>② 只调节 **少量参数**（adapter、额外 CNN、decoder）以降低算力需求 | 5‑TaCA、11‑Ladder Fine‑tuning for SAM, 10‑FlowFace++（使用预训练 MAE） |
| **可控生成与编辑** | ① **主题（subject）驱动** 图像编辑（替换 / 添加）<br>② **文本‑驱动** 3D **NeRF** 编辑与对象混合<br>③ **布局编辑** 、**属性‑条件对抗** 生成 | 3‑DreamEdit、12‑Blended‑NeRF、23‑Continuous Layout Editing of Single Images with Diffusion Models、25‑Attribute‑Conditioned Adversarial Faces |
| **模型/数据压缩与高效推理** | ① **数据自由** 的模型微调、**无数据** 蒸馏<br>② **数据浓缩**（生成少量合成样本）<br>③ **剪枝**、**稀疏图**、**预算感知** 训练提升推理速度<br>④ **自监督/伪监督** 解决标注稀缺 | 15‑Data‑Free Backbone Fine‑tuning, 26‑SRe²L, 30‑Neural Network Pruning for Real‑time Polyp Segmentation, 27‑Sparse Graph Spectral Segmentation, 31‑Budget‑Aware Black‑Box Approximation |
| **感知感知与 3D 场景理解** | ① **体素概率** 的多步扩散学习<br>② **多摄像头相对姿态** 低标记求解<br>③ **非刚性手势捕获**、**运动目标追踪** | 8‑One‑at‑a‑Time VPD, 19‑Affine Correspondences for Multi‑Camera Pose, 7‑UltraGlove, 22‑Deep‑ExpansionIoU for Sports MOT |

> **科普说明**  
- **对抗鲁棒性**：模型在面对有意篡改的像素（如贴纸、噪声）时仍能保持正确预测。  
- **多模态融合**：将来自不同传感器或不同数据形式（图像、文本、深度、SAR）的信息合并，使模型在更复杂环境下工作。  
- **基础模型适配**：像 CLIP、SAM 这类“通用”模型已被预训练好，研究者只需要加一层小适配器，即可把它们塞进新任务，而不必从头再训练。  
- **可控生成**：传统生成模型很难让用户指定“把这只猫换成这只狗、放在左上角”。本日的工作提出了新数据集、方法或框架，让这种细粒度控制成为可能。  
- **模型/数据压缩**：在边缘设备或隐私受限场景，原始大模型或完整训练数据往往不可用，研究者通过合成数据、剪枝或“无数据微调”等手段，让模型更小更快，同时仍保持性能。

---

### Ⅱ. 方向细分与每篇论文核心贡献

#### 1. 对抗鲁棒性与安全  

| 编号 | 核心贡献 | 方法要点 | 实验/结果 |
|------|----------|----------|-----------|
| **[1]** | 提出 **Greedy Cutout**（两轮贪心遮挡）生成近似 **worst‑case mask**，提升 **PatchCleanser** 认证防御的鲁棒性。 | 通过在训练时寻找导致最大分类损失的遮挡位置（而非随机 Cutout），用两轮贪心快速近似，计算量大幅降低。 | 在 ImageNet 上，ViT‑B16‑224 的认证鲁棒准确率从 **58.1% → 62.3%**（针对任意 3% 正方形补丁）。 |
| **[9]** | **Backward Propagation Attack (BPA)**：修改 ReLU 与 Max‑Pooling 的梯度传播，使得输入梯度更贴合损失函数，提升 **对抗样本的跨模型迁移率**。 | - 将 ReLU 的导数换为非单调函数；<br>- 对 Max‑Pooling 引入带温度的 Softmax 平滑梯度。 | 在 ImageNet 上显著提升迁移成功率，并可与现有转移攻击（如 MI‑FGSM、DI‑FGSM）结合使用。 |
| **[17]** | 系统性评估 **语义分割** 的对抗鲁棒性，提出 **SEA**（Semantic‑segmentation Ensemble Attacks）攻击集合，发现多数现有防御被高估。 | - 设计多目标（Accuracy、mIoU）最小化攻击;<br>- 通过 **Robust ImageNet backbone**（已在分类任务上防御）快速训练出鲁棒分割模型，训练时间比传统对抗训练减少 **6 倍**。 | 在 PASCAL‑VOC、ADE20K 上实现 **可验证的鲁棒分割**，代码与模型已开放。 |
| **[25]** | 首次实现 **属性条件的对抗人脸**：在 StyleGAN 潜在空间搜索，使生成的对抗假脸同时满足指定属性（如发色、种族）并能欺骗取证分类器。 | - 使用 **StyleGAN** 的可解耦潜在向量；<br>- 搜索目标可由 **文本提示** 或 **参考图像** 驱动；<br>- 采用 **元学习** 优化，使攻击能迁移到未知取证模型。 | 实验显示对抗假脸在视觉上仍自然，且在多个取证模型上成功率高，且不易被人类肉眼辨认。 |
| **[29]** | 改进 **SAR** 图像中 **$\mathcal{G}^0$** 分布粗糙度估计的 **对数累积量** 方法，使其 **常数时间** 计算并提升鲁棒性。 | - 通过 **贝叶斯建模** 构造更可靠的估计；<br>- 使用 **Trigamma 函数近似** 实现 O(1) 计算。 | 使基于粗糙度的信息在 SAR 图像分析（如目标检测）中更快、更可靠。 |

#### 2. 多模态融合与跨模态学习  

| 编号 | 核心贡献 | 方法要点 | 实验/结果 |
|------|----------|----------|-----------|
| **[2]** | **RXFOOD**：一种可插拔的 **RGB‑X** 融合模块，能够在 **不同尺度** 与 **跨模态** 上进行注意力交互。 | - **Energy Exchange Module** 计算每个特征图的 **能量矩阵**（位置·通道关系），在同尺度与跨尺度之间进行信息交换；<br>- 可直接嵌入任意双分支 Encoder‑Decoder 网络。 | 在 **RGB‑NIR**、**RGB‑D** 突出目标检测以及 **RGB‑Frequency** 图像篡改检测上均显著提升检测性能。 |
| **[4]** | 夺冠方案 **MultiEarth SAR→EO**：使用 **Clean Collector Algorithm (CCA)** 预处理云‑干扰的 SAR，随后 **pix2pixHD** 完成 SAR→EO 翻译，再用 **Restormer** 做后期增强。 | - CCA 充分利用 **无云 SAR**，去除学习过程中的噪声因素；<br>- 两步流水线：先生成光学图像，再提升视觉质量。 | 在 **MAE = 0.07313** 下获得排行榜第一（第 1 名）。 |
| **[14]** | 首次系统化 **未见模态交互**（Unseen Modality Interaction）问题：模型在推理时可处理 **训练时未出现的模态组合**。 | - 使用 **Common Space Projection Module** 将不同模态特征投射到信息丰富的统一空间；<br>- 通过 **特征求和** 实现跨模态信息累积；<br>- 引入 **伪监督**（模态可靠性指示）防止在训练时过度依赖某单一模态。 | 在 **多模态视频分类、机器人状态回归、跨媒体检索** 等任务上均取得显著提升。 |
| **[18]** | **PCIE/PART**：在 **极简光学系统**（≤3 球面透镜）上实现高质量全景成像，核心是 **PSF‑aware Transformer**（PART）。 | - 将 **光学点扩散函数（PSF）** 通过 **PSF‑map** 作为额外模态输入 Transformer；<br>- 两条处理流水线：**Aberration Correction (AC)** 与 **Super‑Resolution & AC (SR&AC)**，分别适配小/大像素感光元件。 | 在自建 **PALHQ** 数据集上展示显著的去畸变与超分效果，概念验证了 **“少镜头 + 学习‑后端”** 的可行性。 |
| **[12]** | **Blended‑NeRF**：实现 **零样本** 3D 场景中 **对象生成 / 替换 / 混合**，仅需 **文本提示** 与 **3D ROI 框**。 | - 预训练 **语言‑图像模型** 引导生成目标对象；<br>- 在原有 NeRF 基础上加入 **3D MLP** 负责新对象合成；<br>- **体积混合** 技术实现新旧对象的自然融合，并利用 **几何先验 + 3D 增强** 提升视角一致性。 | 在真实场景和各种文本提示下，生成的多视角对象既真实又保持原场景一致性，优于现有基线。 |
| **[13]** | **增量式 SfM**（Structure from Motion）专为 **球形全景图像** 设计，提供 **相对/绝对定向** 与 **BA 优化** 的全新代价函数。 | - 基于球面相机成像模型推导 **球面对应点**；<br>- 采用 **增量式** 结构恢复流程，适配消费者级与专业级球形相机。 | 在三套不同球形数据集上成功实现 **复杂城市/室内** 场景的 3D 重建，代码计划开源。 |

#### 3. 基础模型适配 / 高效微调  

| 编号 | 核心贡献 | 方法要点 | 实验/结果 |
|------|----------|----------|-----------|
| **[5]** | **TaCA**：任务无关的 **Adapter**，让下游系统无缝切换至更强的视觉基础模型（如更大 CLIP）而无需 **重新训练** 整个下游网络。 | - 只添加 **轻量级参数**（adapter）于上游模型输出与下游网络输入之间；<br>- 通过 **任务‑无关的兼容性训练** 保证新基础模型的特征仍能被下游模块使用。 | 在 **视频‑文本检索、视频识别、视觉问答** 等 3 大任务上，使用最高 **1B 参数** 的 CLIP，TaCA 均实现 **显著性能提升**，且仅需微调少量参数。 |
| **[11]** | **Ladder Fine‑tuning (LST)**：在 **Segment Anything Model (SAM)** 上只微调 **额外 CNN** 与 **SAM decoder**，不触碰其海量主干权重。 | - 将 **CNN** 作为补充视觉特征来源，形成 **Ladder**（梯形）结构；<br>- 只针对 **CNN** 与 **decoder** 进行训练，大幅降低显存/时间需求。 | 在公开医学影像分割数据集上，与全模型微调相比，保持竞争力的同时 **训练时间** 与 **资源消耗** 均大幅下降。 |
| **[10]** | **FlowFace++**：引入 **显式语义流监督**（shape discriminator + 语义流引导）实现 **形状感知** 的端到端人脸换脸。 | - 预训练 **Facial Shape Discriminator** 检测源‑目标人脸形状差异；<br>- 主干采用 **MAE**（Masked Auto‑Encoder）提供高分辨率特征；<br>- **Cross‑Attention Fusion** 在潜在空间完成面部特征迁移，保留表情、姿态等属性。 | 与最新换脸方法相比，在 **光照不均/角度偏移** 场景下显著提升人脸真实感
