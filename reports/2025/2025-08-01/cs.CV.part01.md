# 2025-08-01 · cs.CV · Part 1/1

> 论文数：92 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑08‑01 cs.CV 每日研究动态报告**  
（共 92 篇论文，全文基于摘要，未做任何推断）  

---

## 一、热点概览  

| 方向 | 关键技术/模型 | 代表性论文（篇号） | 主要创新点 |
|------|-------------|-------------------|------------|
| 多模态语言‑视觉 & 持续学习 | Visual Projector、Instruction‑grounded、Prompt‑Engineered LVLM | 3、4、15、21、24、68 | 将视觉投射器与指令对齐、统一的多模态引用分割框架、基于 **PromptEngineer+VisionReasoner** 的多图推理、利用大语言模型做长期动作预测、跨图像注意力平衡降低幻觉 |
| 3D 感知、点云与姿态重建 | Mamba、Mixture‑of‑Experts、Diffusion‑guided生成、跨视图融合 | 1、2、8、19、33、48、70、77、88 | 将 **Mamba** 状态空间模型用于深度图 SR 与水下实例分割、Mixture‑of‑Experts‑ViT 跨物种姿态‑形状估计、PointGauss 的点云驱动 Gaussian Splatting 分割、SparseRecon 的特征/深度一致性、CoST 的统一时空协作感知、IGL‑Nav 的增量 3D‑Gaussian 定位、MASIV 的材料无关系统辨识 |
| 扩散模型控制、加速与个性化 | TITAN‑Guide、Sortblock、DC‑AE 1.5、Steering Guidance、AutoDebias | 7、30、31、13、38 | 训练‑free 引导的 **TITAN‑Guide** 解决显存瓶颈、**Sortblock** 通过相似度自适应块缓存实现 2× 推理加速、**DC‑AE 1.5** 通过结构化潜空间提升收敛、**Steering Guidance** 用弱模型+权重插值实现文本‑图像个性化平衡、**AutoDebias** 自动检测并中和 T2I 后门偏见 |
| 图像/视频增强与复原 | Fourier‑Prior→Event、低光增强、夜光延伸、视频颜色分级、VSR、去雾 | 10、59、49、41、66、67 | **Fourier‑Prior + 动态对齐** 将事件相机与帧图像分阶段融合、**EVAL** 通过两阶段深度学习恢复 1986‑2024 人工夜光、基于 **LUT + Diffusion** 的视频色彩分级、**SeTe‑VSR** 融合语义＋时空引导的潜空间 VSR、探索 **预训练深度模型** 对去雾的迁移能力、**D3** 使用二阶差分捕获 AI‑生成视频的时间伪迹 |
| 医学图像与科学文献理解 | DocTron‑Formula、LesiOnTime、SAMSA 2.0、MAU‑SIGHT、POOR‑TTA、医疗相对定位 | 11、45、44、80、74、50 | **通用 VLM** 改造实现公式识别、**LesiOnTime** 融合纵向 DCE‑MRI 与 BI‑RADS 信息、**SAMSA 2.0** 用光谱角度提示优化 SAM、眼动特征自动评估专家水平、跨域 TTA 为医学 I2I 提供自适应微调、评估 VLM 在医学相对位置任务的极限 |
| 安全、隐私、对抗 & 可靠性 | 联邦学习 + SSA、后门检测、对抗清洗、数据所有权规避、视频伪造检测 | 6、38、51、83、26、63 | **Spatial Self‑Attention + Federated Learning** 实现驾驶员打瞌睡检测的隐私保护、**AutoDebias** 自动化后门缓解、**DBLP** 通过噪声桥蒸馏实现高效对抗净化、统一的 **evade‑DOV** 框架突破数据所有权验证、结合 **RGB + Optical Flow Residuals** 的视频伪造检测、首次对人脸检测回归任务的后门攻击与防御 |
| 新基准 & 大规模合成数据 | DesktopObjects‑360、CSFormula、iSafetyBench、EVAL、WayMoCo、MIHBench、ROVI | 2、11、27、59、58、68、79 | 真实‑360° 多对象 Gaussian Splatting 数据集、覆盖多学科的公式 OCR 基准、工业安全视频‑语言评估 **iSafetyBench**、1986‑2024 中国夜光扩展数据 **EVAL**、基于 SMPL 的动作‑场景检索 **WayMoCo**、面向多图幻觉的 **MIHBench**、实例‑对齐的合成 **ROVI** |

---

## 二、详细分主题与代表性工作  

### 1. 多模态语言‑视觉模型与持续学习  

| 篇号 | 任务 | 方法概览 | 创新亮点 | 实验与效果 |
|------|------|----------|----------|------------|
| **3** | 视觉‑语言生成模型的指令持续学习 | 在已有的大模型视觉投影器上加入 **Mixture‑of‑Visual‑Projectors**；通过 **Expert Recommendation** 与 **Expert Pruning** 动态复用/删减专用投影器 | 将 **指令** 作为视觉‑语言对齐的锚点，避免新任务对已有语言指令的“忘却” | 在多任务 VLM 基准上，生成的指令遵循度显著提升（相对提升 4‑7%），且参数规模保持不增 |
| **4** | 多模态**Refer**‑Seg（图像/视频/3D） | 系统性综述，提出统一的 **Meta‑Architecture**（编码‑跨模态注意‑解码），并划分 **Generalized Referring Expression (GREx)** 方向 | 首次把 **LLM**、**Transformer** 与 **CNN** 融合进同一框架，提供完整数据表与代码仓库 | 通过对比 12 个公开基准，展示统一架构在所有三类视觉场景上均优于单模态基线 |
| **15** | 多图像视觉‑语言推理 | **PromptEngineer** 自动生成上下文感知提示 + **VisionReasoner**（大型 LVLM）进行无训练推理 | 完全 **training‑free**，实现跨 18 项任务（文档 QA、对比、对话等）的大幅性能提升；Claude 3.7 在 TQA、DocVQA 等任务上几乎达到满分 | 实验表明在 **MIRAGE 2025** 中，单模型在 10+ 任务上保持 95%+ 正确率 |
| **21** | 长期动作预测（视频） | 将 **BiAnt** 中的前向 + 逆向预测与 **Large Language Model** 结合，利用语言模型的因果推理能力 | 首次在 **Ego4D** 长期预测中通过双向序列显著降低 **Edit Distance** | 与单向 LSTM/Transformer 基线对比，误差下降 12% |
| **24** | 自动 Cued Speech 识别 | 四子‑Agent 系统：手势 LLM‑Agent、唇语 Transformer、Hand‑Prompt 解码、Phoneme‑to‑Word 自纠正 | **训练‑free** 融合多模态信息，解决手‑唇时间不同步 | 在新建 14 受试者数据上，相比最优单模态基线提升 8%‑12% |
| **68** | 多图像幻觉评估与缓解 | **MIHBench** 包含对象存在、计数、身份一致三大任务；提出 **Dynamic Attention Balancing** 动态调节跨图像注意力分布 | 揭示图像数量、同类比例、负样本位置对幻觉的显著影响 | 在 7 大 MLLM 上，注意力平衡后幻觉率下降 30%+，整体准确度提升 5% |

> **趋势**：持续混合专家（Mixture‑of‑Experts）与指令/提示驱动的适配，更强调 **无监督/训练‑free** 的跨模态推理能力；LLM 成为跨时序、跨模态逻辑推理的核心。

---

### 2. 3D 感知、点云与姿态/形状重建  

| 篇号 | 目标 | 方法概览 | 关键创新 | 实验与结果 |
|------|------|----------|----------|------------|
| **1** | 指导深度图 SR | **MSF‑UM**：U‑形多尺度融合 + **Mamba** 状态空间模块 + 残差密集通道注意 | **Mamba** 的线性复杂度 + 多尺度交叉模态融合，显著降低参数 | 在 **NYU、Middlebury** 等 4 数据集上，PSNR 提升 0.5‑1.2 dB，参数缩减 30% |
| **2** | Gaussian Splatting 中的多对象分割 | **PointGauss**：点云驱动的 Gaussian 原语解码 + GPU 加速 2D mask 渲染 | 1 min 内完成 3D 实例 mask，提升 **mIoU** 1.89‑31.78% | 新数据 **DesktopObjects‑360**（27k+ 2D mask）验证跨视角一致性 |
| **8** | 跨物种（哺乳动物/鸟类）姿态‑形状估计 | **AniMer+**：Family‑aware ViT + MoE；合成数据 **CtrlAni3D / CtrlAVES3D**（Diffusion 生成） | **Taxa‑specific/共享** MoE 层 + 大规模合成 3D 标注 | 在 **Animal Kingdom** OOD 基准上，关键点误差下降 15%‑20% |
| **19** | 稀疏视图神经隐式重建 | **SparseRecon**：体渲染特征一致性 + 不确定性引导深度约束 | 通过 **uncertainty‑guided depth** 在少量视角（2‑3）仍保持平滑完整 | 超越 **NeuS、COLMAP** 等基线，尤其在 10°‑30° 覆盖低重叠场景 |
| **33** | 水下实例分割 | **UIS‑Mamba**：动态树扫描（DTS）+ 隐状态削弱（HSW） | 解决水下颜色失真、边缘模糊导致的固定‑patch 扫描失效 | 在 **UIIS**、**USIS10K** 达到 2.3%‑4.5% mAP 增益，参数仅 3.2M |
| **48** | 水下鱼检测 | **EPANet**：EPA‑FPN 长程跳连 + 多尺度多分支瓶颈 | **轻量化路径聚合** 同时提升特征互补性 | 在 **Fish4Knowledge** 上 F1 提高 3.5%，FPS 超 45 |
| **70** | 轻量 LiDAR 3D 检测 | **Dense Backbone**（密集层）取代 ResNet/VGG | 同时降低 29% 参数、28% 延迟，仅牺牲 2% mAP | 集成于 **PillarNet**、**CenterPoint** 均实现实时 |
| **77** | 图像‑目标导航（3D‑Gaussian） | **IGL‑Nav**：增量 3D‑Gaussian 表示 + 离线 6‑DoF 粗定位 + 细化可微渲染 | 解决 3DGS 优化高开销问题，实现 **real‑world robot** 部署 | 在 **Habitat** 环境下成功完成 95% 目标定位，速度提升 3.2× |
| **88** | 材料无关系统辨识 | **MASIV**：可学习神经本构模型 + 密集几何轨迹约束 | 摒弃手工本构律，实现 **物理可解释** 同时保持高几何精度 | 在 **PartNet‑Mobility** 上几何误差下降 12%，动画连贯性提升 18% |

> **趋势**：  
- **Mamba** 与 **State‑Space** 模型正从序列建模扩展到视觉任务，提供 **线性时空复杂度**，在深度图、海底分割、甚至 3D‑Gaussian 视觉导航中崭露头角。  
- **Mixture‑of‑Experts** 与 **Family‑aware** 设计解决跨类目（动物、场景）共享特征与特化特征的冲突。  
- **合成大规模 3D 数据**（CtrlAni3D、DesktopObjects‑360、EVAL 等）成为弥补真实标注稀缺的关键手段。  

---

### 3. 扩散模型控制、加速与个性化  

| 篇号 | 场景 | 方法 | 关键技术 | 性能提升 |
|------|------|------|----------|----------|
| **7** | Text‑to‑Video 条件扩散 | **TITAN‑Guide**：前向梯度下降 + 记忆‑轻量潜在优化（无反向传播） | 解决显存 O(Δ) 与粗糙估计两难 | 在 **T2V‑Bench** 上 1.8‑2.4× 内存削减，生成质量提升 4‑6% |
| **13** | 文本‑图像个性化 | **Personalization Guidance**：弱模型 (null‑prompt) + **权重插值** 在推理阶段动态调节 | 通过 **unlearning‑control** 兼顾保持原模型通用性 | 与 **DreamBooth**、**LoRA** 相比，文本遵循度 ↑ 5%，主题保真度 ↓ 3% |
| **30** | Diffusion 推理加速 | **Sortblock**：相似度感知的块缓存 + 线性残差预测 | 动态决定 **重算比例**，保持细粒度语义 | 2.1× 推理加速，FID 下降 <0.02 |
| **31** | 采用更大 latent 空间的 Diffusion | **DC‑AE 1.5**：结构化潜空间 + 增强扩散训练 | 前置通道捕捉结构，后端捕捉细节；加速收敛 | 在 **ImageNet‑512** 上比 **DC‑AE** 生成质量提升 0.04 FID，训练速度 4× |
| **37** | 交互式抠图 | **SDMatte**：将 Diffusion 文本交互转为 **视觉 Prompt**（坐标+不透明度嵌入） + **Masked Self‑Attention** | 首次在 Diffusion U‑Net 中加入 **Region‑Modulated Attention** | 在 **Adobe Matting** 基准上 S‑MSE 降低 12% |
| **38
