# 2026-04-08 · cs.CV · Part 1/1

> 论文数：109 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑04‑08 cs.CV 日度研究动态报告  

## Ⅰ 本日热点概览  

| 方向 | 关键技术/概念 | 代表性工作（本日出现） |
|------|--------------|------------------------|
| **单目/视频深度估计** | 提升几何子空间、边缘感知提升、后处理模块、RGB‑Free 轻量化 | LiftFormer、VDPP、Video Depth Post‑Processing (VDPP) |
| **医学影像恢复与分析** | 金属伪影消除、全息 CT、OCTA 自监督、云检测、MRI 采样‑重建联合、器官分割、姿态‑驱动 3D 重建 | MARMamba、WeatherRemover（天候去噪在医学成像中的迁移）、CloudMamba、PASS、GPAFormer |
| **多模态大语言模型（MLLM）与推理** | 检索增强语义推理、工具调用、交互式提示、对抗隐蔽攻击、跨模态事实推理 | RASR、LAST、MAPO、IST​S、MLLM Blind、HEAD‑Wise Modality Specialization |
| **全景图像/视频恢复与压缩** | 多天气去噪、生成式视频压缩、可控生成、查询感知感知、视频流式新视角合成 | WeatherRemover、CGVC、FlowInOne、LiveStre4m、Q‑Zoom、CGVC |
| **3D 高效表示（Gaussian Splatting）** | 双域观察‑校准、锚点对齐、可靠性驱动裁剪、稀疏视图重建 | DOC‑GS、AnchorSplat、From‑Blobs‑to‑Spokes、3D Gaussian Splatting 系列 |
| **实时/流式 3D 重建** | 动态记忆+测试时训练、快速空间记忆、无姿态参数估计、跨帧一致性 | Mem3R、Fast Spatial Memory (FSM)、LiveStre4m、Elastic Test‑Time Training |
| **高效轻量化模型** | Mamba 块、混合量子‑经典、查询感知、跨模态稀疏、能量掩码 | MARMamba、HQF‑Net、Q‑Zoom、Energy‑Regularized Spatial Masking (ERSM) |
| **自监督/弱监督 & 迁移学习** | Vessel‑aware遮罩、部分标签 Prompt 学习、特征子空间压缩 | VAMAE、HopS、ModuSeg、VAR‑Feature Compression |
| **跨域/联邦学习** | 域感知原型、跨域通用性、极端不平衡情形 | FedDAP、Domain‑Aware Prototype (DAP) |
| **安全、隐私与公平** | 内容水印、对抗扰动‑放大、特征压缩以防重用、去标识、人口偏差审计 | ISTS、Compression as Adversarial Amplifier、Feature‑Specific Variational Compression、UPDP、Demographic‑Bias audit、Adversarial Smuggling Attacks |

> **总体趋势**  
> 1. **几何子空间化**：从 LiftFormer、HopS、VAMAE 再到 DOC‑GS；把原始颜色或特征映射到更具物理解释的子空间，提升鲁棒性。  
> 2. **自监督与任务无关的预训练**：Mask‑aware、Mask‑R-CNN、VAMAE 等在医学稀疏结构上取得突破，标志着自监督正从自然图像跨向专业影像。  
> 3. **“一体化”生成**：FlowInOne、RefineAnything、VersaVogue 等把多模态输入统一为视觉流，引发“视觉中心化”范式。  
> 4. **轻量化+可解释**：Mamba、Quantum‑Skip、ERSM、Q‑Zoom 等展示了在保持精度的同时，显著削减显存/计算需求，适配端侧和实时场景。  
> 5. **安全/公平意识升温**：从水印到对抗压缩放大、从隐私去标识到人口偏差审计，隐私防护、模型解释与公平已进入核心讨论。

下面分别对每一篇论文进行**核心贡献、方法要点、实验对象/数据集、可能的影响**的完整梳理。每篇均严格依据摘要内容撰写，未出现的信息不作假设。

---

## Ⅱ 单目与视频深度估计  

| # | 论文 | 核心贡献 | 方法要点 | 实验数据集 & 结果 |
|---|------|----------|----------|-------------------|
| 1 | **LiftFormer** | 提出基于 **lifting theory topology** 的两层子空间：① Depth‑Oriented Geometric Representation (DGR) 将彩色特征映射到深度子空间；② Edge‑Aware Representation (ER) 强化边缘处的深度特征。 | – 通过 **frame theory** 构造线性相关的深度 bin 向量，实现冗余且稳健的 DGR 子空间。<br>– 对图像特征先投到 DGR，再投到 ER，实现深度预测的几何约束。<br>– 两个升维模块可拆卸、可相互独立进行消融。 | 在 **KITTI、NYU‑Depth V2** 等主流单目深度基准上取得 **SOTA**；消融实验验证两层 lifting 模块均显著提升。 |
| 10 | **VDPP (Video Depth Post‑Processing)** | 将视频深度估计 **后处理** 体系化，克服端到端模型对新单帧深度估计器的适配滞后。 | – 仅在 **低分辨率几何空间** 中进行 **稠密残差学习**，避免全景重建的高成本。<br>– 完全 **RGB‑Free**，只依赖输入的单帧深度图做几何细化。<br>– 支持即插即用：任何最新的单帧深度网络都可作为前端。 | 在 **NVIDIA Jetson Orin Nano** 上实现 **>43.5 FPS**，并在 **TUM‑RGB‑D** 等视频深度数据集上匹配端到端系统的时间一致性与精度。 |

> **影响**：LiftFormer 为深度估计提供了“从颜色到几何”的明确桥接，后处理框架 VDPP 为实际部署（自动驾驶、AR）提供了 **即插即用** 的兼容路径，预示深度估计的 **模块化** 趋势。

---

## III 医学影像恢复与分析  

| # | 论文 | 贡献 | 方法要点 | 关键实验 |
|---|------|------|----------|----------|
| 4 | **MARMamba**（Metal Artifact Reduction） | 第一次在 **UNet** 主干中引入 **Multi‑scale Mamba (MS‑Mamba)** 块，兼顾 **金属伪影抑制** 与 **解剖结构保持**，且不需要 sinogram。 | – **Flip‑Mamba** 通过多方向扫描捕获全局上下文。<br>– **Average‑Maximum Feed‑Forward Network** 将平均特征与最大特征融合，强化伪影抑制。 | 在公开 **CT‑MetalArtifact** 数据集上显著优于传统 sinogram‑based 方法，参数/显存占用低，代码已开源。 |
| 5 | **WeatherRemover** | **全气候**（雨、雪、雾）图像恢复“一体化”模型，兼顾 **参数效率** 与 **高质量重建**。 | – UNet‑like 结构 + **门控机制**（在 Feed‑Forward 与 Down‑Sample 阶段）<br>– **多尺度金字塔视觉 Transformer (PVT)** 捕获全局天气特征。<br>– **通道注意力** + **线性空间压缩** 降低显存。 | 在 **RainDS、Snow100K、Foggy Cityscape** 等天气数据集上取得更高 PSNR/SSIM，同时参数仅 **~30 M**。 |
| 12 | **Specializing Large Models for Oracle Bone Script** | 通过 **Vision‑Language Model + LLM‑agent** 结合 **结构化组件图谱** 完成古文字（OBS）解读，解决 **闭集图像识别** 的“解释鸿沟”。 | – VLM 提供字符的 **视觉定位**；LLM‑agent 执行 **组件识别 → 知识检索 → 关系推理** 三步链。<br>– 新数据集 **OB‑Radix**（1 022 张字符，1 853 组件）提供稀有组件标注。 | 在 **三大解读基准**（字符识别、组件分割、语义解释）上均超过传统分类基线，显著提升解释细粒度。 |
| 13 | **Variational Feature Compression** | 为 **云端/共享推理** 场景提供 **输入特征压缩**，抑制跨模型的特征重用（Input Re‑purposing）且保持目标分类准确率。 | – **变分潜在瓶颈** + 任务交叉熵，无像素重构损失。<br>– **动态二进制掩码** 依据 **KL 散度** 与 **梯度显著性** 过滤与目标任务无关的维度。 | 在 **CIFAR‑100** 上目标模型精度不降，非目标模型 **<2 %** 正确率（抑制 45×），对 **CIFAR‑10、Tiny‑ImageNet、Pascal VOC** 展示可迁移性。 |
| 15 | **VDPP**（已列） | 同上（视频深度后处理） |
| 18 | **DOC‑GS** | 为 **稀疏视图 3D Gaussian Splatting (3DGS)** 引入 **双域观察与校准**，显式建模 “高置信 Gaussian” 与 “低置信 Gaussian”。 | – **Optimization‑Domain**：基于 **连续深度‑引导 Dropout (CDGD)** 让深度约束弱的 Gaussians 被 dropout。<br>– **Observation‑Domain**：利用 **Dark Channel Prior (DCP)** 检测 “雾状” 伪影，跨视图聚合后执行 **几何剪枝**。 | 在 **Sparse‑View** 重建任务上相比 Dropout‑only 基线降低 **≈30 %** 雾样伪影，视觉质量提升明显。 |
| 20 | **From Static to Interactive** | 将 **DeLVM**（视觉 in‑context 学习）转为 **交互式**，通过将 **用户交互信号**（笔画、点击、框）直接嵌入 **示例对** 中实现 **无需微调** 的交互控制。 | – 通过 **示例对编码** 让模型感知交互意图；不改变模型架构，仅修改输入格式。 | 在 **交互式分割、超分辨率、目标去除** 三任务上分别提升 **IoU +7.95%**, **PSNR +2.46**, **LPIPS ‑3.14%**。 |
| 21 | **How Well Do Vision‑Language Models Understand Sequential Driving Scenes?** | 首个系统性 **敏感性分析** 框架 **VENUSS**，评估 **VLM** 在 **连续驾驶画面** 中的表现并揭露 **时间/分辨率/帧间隔** 对精度的影响。 | – 从 **驾驶视频** 中抽取 **时间序列**，生成 2 600+ 场景，覆盖 25+ VLM。<br>– 分析 **对象检测** 与 **动态关系** 两大子任务的差异。 | 最高模型仅 **57 %** 正确率，仍低于 **65 %** 人类水平，暴露 VLM 在 **动态理解** 与 **运动推理** 上的短板。 |
| 22 | **FlowInOne** | 将 **多模态生成** 统一为 **“图像‑输入 → 图像‑输出”** 的 **视觉流匹配** 框架，所有模态（文本、布局、编辑指令）均 **视觉化为 Prompt**。 | – 引入 **VisPrompt‑5M**（5 M 对视觉 Prompt）和 **VP‑Bench**（多任务评测）。<br>– 单一 **flow‑matching** 网络取代传统 **跨模态对齐** 与 **噪声调度**。 | 在 **文本‑图、布局‑编辑、指令遵循** 三大任务上均实现 **SOTA**，显著超越开源模型和商业系统。 |
| 23 | **FlowExtract** | 针对 **ISO‑5807** 标准工业 **流程图**，提供 **目标检测 + 边缘连通性** 两阶段管线，实现 **图结构** 的自动抽取。 | – 背景检测使用 **YOLOv8** + **EasyOCR** 提取节点文本。<br>– 新颖 **箭头方向检测** 通过逆向追踪线段定位源节点。 | 在 **工业故障排除手册** 上的节点检测 **>95%**，边缘抽取显著优于 VLM 基线。 |
| 24 | **Walk the Talk** | 提出 **MAPO (Multimodal Agentic Policy Optimization)**，解决 MLLM 在 **Multi‑modal Chain‑of‑Thought (MCoT)** 中的 **推理‑行动差距**。 | – 强制模型在 **使用视觉工具** 后输出 **文本描述**，再基于 **文本‑观察一致性** 与 **任务回报** 计算 **优势估计**。<br>– 理论证明 **梯度方差下降**，实验显示在多模态推理基准上显著提升。 | 在 **VCR、NLVR2、VQA‑X** 等多模态推理基准上超过先前强化学习方案。 |
| 25 | **EventFace** | 首个 **事件相机** 人脸识别框架，构建 **EFace** 数据集并利用 **LoRA** 把 RGB 面部先验迁移到事件域。 | – **Motion Prompt Encoder (MPE)** 编码事件时间流；<br>– **Spatiotemporal Modulator (STM)** 融合空间结构与运动特征。 | 在 **EFace** 上实现 **Rank‑1 94.19%**, **EER 5.
