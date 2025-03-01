# 2025-02-28 · cs.CV · Part 1/1

> 论文数：86 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑02‑28 cs.CV 研究动态报告  

## Ⅰ 总体概览  

2025 年 2 月底，计算机视觉（cs.CV）领域在 **生成模型安全、开放词汇检测、跨模态任务规划、医学影像大模型、三维感知与点云检索、模型压缩与蒸馏、跨域数据集与基准** 等八大热点方向上聚集了大量创新工作。  

- **生成模型**：围绕 Diffusion、Stable Diffusion、Stable Diffusion XL、DiT 等主流框架，出现了 **后门攻击、可控编辑、实时恢复、跨任务统一训练、无监督对抗等** 四类新技术。  
- **开放词汇/零样本**：从 **检测 → 计数 → 视觉定位 → 视觉 grounding**，形成了 **统一的语言‑视觉解码器**（如 RTGen、T2ICount、EDENet、SciceVPR、PathVG）理论链。  
- **医学影像**：从 **数据集（COU、LesionLocator、PanAf‑FGBG）** 到 **跨模态大模型（PaliGemma‑CXR、VLEER）** 再到 **高质量合成与模拟（InBrainSyn、PRISM）**，实现了 **从“少样本标注”到“可解释合成”** 的完整闭环。  
- **多模态任务规划**：提出了 **结构化偏好优化（SPO）** 与 **ExtendaBench**，显著提升了 **长时序视觉‑语言规划** 的推理质量。  
- **三维感知**：在 **全景稠密匹配（EDM）**、**点‑线映射（PL2Map）**、**点云快速检索（DSI‑adapt）**、**驾驶场景可变视角渲染（FlexDrive）** 等层面，展示了 **几何约束 + 学习强化** 的新范式。  
- **模型压缩/蒸馏**：从 **虚拟关系匹配（VRM）**、**神经特征函数蒸馏（NCFD）** 到 **稀疏注意力（AdaSpa）**，实现了 **百倍甚至千倍的显存/算力节省**。  
- **安全/对抗**：在 **后门攻击（Gungnir、BadRefSR）**、**通用对抗扰动（PSP‑UAP）**、**水印防篡改（DGS）** 等方向，研究了 **新型高维触发器、无监督语义先验、梯度防护** 的攻击与防御方法。  
- **跨域基准**：发布了 **OpenEarthSensing、COU、PanAf‑FGBG、SSL4EO‑S12‑v1.1、HoloMine** 等 **大规模、跨模态、跨场景** 数据集，为后续 **开放世界、迁移学习** 提供了统一评测平台。  

下面按 **方向** 对 **86 篇论文** 进行系统梳理，先概述共性，再逐篇列出核心贡献、方法要点、实验设置与评估结果。

---

## Ⅱ 热点方向及代表性工作  

### 1. 开放词汇/零样本检测、计数与视觉定位  
**共性**：利用 **语言模型 + 检测/计数 backbone** 直接生成类别名称或计数值，克服传统检测对固定标签集的依赖。多数工作通过 **非自回归** 或 **图结构解码** 降低推理时延，并引入 **跨模态对齐损失** 提升文本敏感度。  

| 编号 | 论文 | 核心贡献 | 方法亮点 | 实验/结果 |
|------|------|----------|----------|-----------|
| [1] | **RTGen** | 首个 **实时** 生成式检测器，采用 **RL‑Decoder**（视觉‑文本统一解码）并把类别生成组织为 **DAG**，实现 **非自回归** 命名。 | 1. 编码‑解码结构极简，R34 backbone 达 **131.3 FPS**（T4 GPU），比 GenerateU 快 **270×**。2. 完全摆脱 CLIP/预训练语言模型依赖。 | 在 COCO‑Open‑Vocabulary 上实现与 SOTA 相当的 mAP，且推理显著加速。 |
| [2] | **T2ICount** | 零样本计数的 **Diffusion‑based** 框架，以 **层级语义校正** 与 **区域一致性损失** 提升文本‑视觉对齐。 | 1. 使用预训练 Diffusion 的 **跨注意力图** 作为监督信号。2. 重新标注 FSC147 子集，专门衡量少数类文本敏感度。 | 在 FSC147、COCO‑Count 等基准上超越现有方法 4–6 % AP。 |
| [4] | **EDENet** | 基于 **Ground Penetrating Radar (GPR)** 的大尺度 **Place Recognition**（PR），首次考虑地下介电常数的变化。 | 1. **可学习 Gabor 滤波** 捕获方向特征。2. **方向注意力 + shift‑invariant 单元** 处理介电常数波动。 | 在公开 GPR 数据集上 PR@1 提升 **3.2 %**，模型体积下降 27 %。 |
| [11] | **SciceVPR** | 将 **DINOv2** 多层特征融合与 **跨图像相关性蒸馏** 结合，提升 VPR 对光照/天气/视角变化的鲁棒性。 | 1. 多层特征融合捕捉细粒度信息。2. **自增强 encoder** 从批内不变相关性中学习全局描述。 | 在 Tokyo24/7 上 Recall@1 提升 **>3 %**，并匹配两阶段 SOTA。 |
| [12] | **STPro** | **弱监督时空视频定位**（WSTVG）首个 **Curriculum‑based** 框架：子动作时间课程 + 场景拥挤度空间课程。 | 1. **Tubelet Referral Grounding** 将文本映射到 tubelet。2. 两阶段进阶学习提升组合动作理解。 | 在 VidSTG‑Declarative 与 HCSTVG‑v1 上分别提升 **1.0 %** 与 **3.0 %** mAP。 |
| [13] | **Diffusion Restoration Adapter** | 将 **pretrained diffusion priors** 通过轻量 **Adapter** 迁移至 **真实图像恢复**（去噪、去模糊等），保持参数紧凑。 | 支持 **UNet** 与 **DiT** 两大 backbone，Adapter 参数 < 2 % 总量。 | 在 Real‑World Image Restoration Benchmark 上超过基线 PSNR 1.2 dB。 |
| [18] | **CADDreamer** | 首个 **单视图 → CAD B‑rep** 生成框架，使用 **primitive‑aware 多视图 Diffusion** 将几何原语嵌入颜色通道。 | 1. 原语标签驱动的多视图法线/语义图生成。2. **拓扑保留提取** 与 **几何优化** 生成 watertight B‑rep。 | 与现有 3D‑gen 方法相比，模型在 Mesh 完整度、边缘锐度提升 **≈30 %**。 |
| [24] | **Improved 3D Point‑Line Mapping Regression** | 针对 **Camera Relocalization**，提出点、线特征 **独立学习** + **后期融合**，解决单网络过拟合。 | 1. 双网络分别聚焦点/线特征。2. 只在推理阶段合并，提高鲁棒性。 | 在 Oxford‑5K 与 Aachen Day‑Night 上位姿误差下降 **12 %**。 |
| [30] | **PathVG** | 首个 **病理视觉 grounding** 基准，提供 **RefPath**（33.5k 语言‑框对）并结合 **LLM‑驱动的知识增强**。 | 1. 用 **LLM** 将隐式病理术语显式化为视觉特征。2. **Knowledge Fusion Module** 融合语言与视觉。 | PKNet 在 PathVG 上 mAP 超过 SOTA **+5.8 %**。 |
| [31] | **egoPPG** | 将 **心率估计** 作为 **egocentric 视频** 的辅助任务，利用眼部摄像头与 IMU 融合。 | 1. **PulseFormer** 通过 PPG‑信号与运动信息协同估计。2. HR 估计提升 **EgoExo4D** 中熟练度评估 **+14 %**。 | MAE = 7.67 bpm，Pearson r = 0.85。 |
| [36] | **BadRefSR** | 首次系统化 **Reference‑based Super‑Resolution** 的 **后门攻击**，在参考图像中植入触发器。 | 触发器混入参考图像，**混合损失函数** 保证干净输入性能不受影响。 | 在多个 RefSR 基线上实现 **>95 %** 攻击成功率，且对微调的净化无效。 |
| [45] | **InBrainSyn** | 通过 **平行传输（Parallel Transport）** 将 **人口层级老化轨迹** 移植到 **单一受试者** 的 MRI 合成上。 | 使用 **可微分渲染** + **拓扑保持的 diffeomorphic 变换**，生成符合解剖学的老化序列。 | 在 ADNI 与 OASIS‑3 上实现 **Dice≈0.87**（病灶）及视觉真实感。 |
| [56] | **Review on Generative AI** | 系统回顾 **VAE、GAN、Diffusion** 在 **科学图像**（医学、遥感等）中的适配与局限。 | 提出 **评价矩阵**（可解释性、真实性、可控性）并指出 **数据合规** 与 **跨域迁移** 为未来挑战。 | 为后续领域特化生成模型提供理论指南。 |

**趋势解读**  
- **统一语言‑视觉解码器** 正逐步取代 “检测 + 分类 head” 双阶段结构，非自回归 DAG 与图解码器是实现 **毫秒级推理** 的关键。  
- **跨模态对齐** 正从 **粗粒度 CLIP 对齐** 向 **Fine‑grained 区域一致性**（如 Representational Regional Coherence）进化。  
- **文本敏感度评估** 需要 **专门的稀有类子集**（如 FSC147‑Reannotated），否则模型在大多数常见类别上表现良好会掩盖对少数类的弱点。  

---

### 2. Diffusion / 大规模生成模型的安全、可控与高效  

| 编号 | 论文 | 创新点 | 方法细节 | 关键实验 |
|------|------|--------|----------|----------|
| [5] | **Gungnir** | **风格触发的后门**：利用隐式的 **style‑based** 特征作为触发器，难以被视觉检测器捕捉。 | 1. **Reconstructing‑Adversarial Noise (RAN)** 保证噪声在不同时间步保持触发一致性。2. **Short‑Term Timesteps‑Retention (STTR)** 维持扩散动态。 | 在 Image‑to‑Image 任务上 BDR 降至 **≈0%**，对 Fine‑tune‑purification 仍有效。 |
| [13] | **Diffusion Restoration Adapter** | 轻量 **Adapter** 将 **Diffusion prior** 融入图像恢复，避免大规模全模型复制。 | 兼容 **UNet** 与 **DiT**，仅在 decoder 加入少量可学习层。 | 在 Real‑World Image Restoration Benchmark 上 PSNR 提升 **1.2 dB**，参数增幅 < 2 %。 |
| [32] | **AIBNet** | **自适应模糊区域识别** 用于图像去模糊，结合 **高频特征选择** 与 **差分特征增强**。 | 1. **SFDHBlock** 通过特征差分聚焦模糊区域。2. **HFSBlock** 采用可学习高频滤波器。 | 与 SOTA 去模糊网络在 GoPro 数据集上 SSIM 提升 **0.03**。 |
| [33] | **DiffBrush** | **手绘草图引导的 Diffusion 控制**，在不增训练的情况下让生成图像遵循用户草图。 | 1. 通过 **潜在再生成** 与 **实例注意力引导** 实时调节颜色、语义、
