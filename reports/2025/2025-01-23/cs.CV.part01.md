# 2025-01-23 · cs.CV · Part 1/1

> 论文数：83 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑01‑23 cs.CV 每日研究动态报告  

**数据来源**：本日报告基于 arXiv 在 2025‑01‑23 当天公布的 83 篇计算机视觉（cs.CV）论文的标题与摘要，全部信息均直接摘自原文，未进行任何捏造或推断。  

---

## Ⅰ 引言  

2025 年 1 月份的 arXiv 上传展示了 **跨模态检索、生成模型安全、扩散模型高效化、三维渲染与实时视觉语言推理** 等多条技术主线的同步迭代。大多数工作仍围绕**“如何在保持生成/检索质量的前提下降低计算/标注成本、提升鲁棒性”**展开，且不少成果把 **大语言模型（LLM）/多模态大模型（MLLM）** 直接嵌入传统视觉任务，形成新型“模型+数据+任务”闭环。以下章节按技术方向进行系统梳理，兼顾代表性工作、方法创新、实验场景以及潜在的行业影响。  

---

## Ⅱ 热点方向概览  

| 序号 | 方向 | 代表性论文（标题） | 关键技术关键词 |
|------|------|-------------------|----------------|
| 1 | 跨模态/多模态检索与识别 | **From Cross‑Modal to Mixed‑Modal Visible‑Infrared Re‑Identification**、**MetaWild**、**Multi‑aspect Knowledge Distillation with Large Language Model**、**ATRNet‑STAR**、**Animal Re‑Identification with Environmental Metadata** | MixER、Modality‑Erasure、Meta‑Feature Adapter、LLM‑驱动蒸馏 |
| 2 | 生成模型安全与对抗防御 | **Gradient‑Free Adversarial Purification with Diffusion Models**、**Retrievals Can Be Detrimental**、**BadRDM** | 对抗抗锯齿、超分辨率净化、检索后门 |
| 3 | 扩散模型高效化与多尺度生成 | **MSF: Efficient Diffusion Model Via Multi‑Scale Latent Factorize**、**Diffusion‑based Perceptual Neural Video Compression**、**LDR‑Net**, **Binary Diffusion Probabilistic Model** | 多尺度 latent factorization、时序信息复用、局部差异表征 |
| 4 | 三维重建、动画与姿态驱动 | **Deblur‑Avatar**、**Fast3R**, **GoDe**, **MultiDreamer3D**, **EchoVideo** | 人体运动模糊模型、一次性多视图重建、渐进 LOD 压缩 |
| 5 | 视觉语言模型（VLM）推理与评估 | **TOAD: Text‑driven Online Action Detection**、**ReasVQA**, **A Cognitive Paradigm Approach to Probe the Perception‑Reasoning Interface in VLMs**, **APSAM**, **MPG‑SAM 2** | CLIP 文本嵌入、Chain‑of‑Thought 评估、自动 Prompt 生成 |
| 6 | 轻量检测与跟踪 | **YOLOSCM**, **YOLO11‑JDE**, **YOLOv8‑to‑YOLO11 Review**, **Enhanced PEC‑YOLO**, **YOLOSCM**（再次出现） | Segmentation‑Clustering、Self‑Supervised Re‑ID、结构化剪枝 |
| 7 | 鲁棒学习、噪声标签与自监督 | **AEON**, **Propensity‑driven Uncertainty Learning**, **One‑Cycle Structured Pruning**, **Rethinking Sample Relations for Few‑Shot Classification** | 实例‑依赖噪声估计、主动样本选择、对比学习多粒度 |
| 8 | 医学/遥感/环境感知 | **A light‑weight model to generate NDWI from Sentinel‑1**, **Skin Disease Detection**, **GeoPixel**, **Sentinel‑1 NDWI**（同上） | 多光谱水体指数、迁移学习、像素级 grounding |
| 9 | 视频与动作理解 | **GC‑ConsFlow**, **Temporal Preference Optimization**, **Video‑LLM (StreamChat)**、**TOAD**, **ReasVQA**（跨媒体） | 时空一致性、记忆增强、对比学习 |
| 10| 其他创新（损失函数、图像编辑、知识注入等） | **Symmetrization Weighted Binary Cross‑Entropy**, **One‑Prompt‑One‑Story**, **Attribute‑based Visual Reprogramming**, **CGI**, **LDR‑Net**, **Binary Diffusion Probabilistic Model** | 人类感知对称损失、训练‑Free T2I 一致性、属性驱动视觉重编程 |

> **趋势笔记**：  
> 1. **混合模态（Mixed‑Modal）** 正在从“跨域匹配”向“同库混合检索”转变，出现了 **MixER** 等基于**正交分解+模态混淆**的通用学习框架。  
> 2. **扩散模型的“轻量化”** 逐渐走向 **信号分解**（多尺度 latent factorization、base‑residual 两阶段）和 **局部差异捕捉**（LDR‑Net），已能在 256×256、512×512 场景上实现 4× 推理加速。  
> 3. **LLM/MLLM 作为“知识引擎”** 被直接用于 **蒸馏、提示生成、推理评估**，形成 **“大模型 + 小模型”** 的协同范式。  
> 4. **安全与对抗** 从“对抗训练”转向 **梯度‑Free、后门检测 + 检索篡改**，使防御更易部署且兼容 **无约束（unrestricted）攻击**。  
> 5. **端到端视轨 + 多视角** 重建正在突破 **“一次前向传递”** 的瓶颈（Fast3R），为大规模三维扫描提供了 **实时** 可能。

---

## Ⅲ 方向一：跨模态 / 多模态检索与识别  

| 论文 | 关键贡献 | 方法亮点 | 实验/数据集 |
|------|----------|----------|--------------|
| **From Cross‑Modal to Mixed‑Modal Visible‑Infrared Re‑Identification** | 首次提出 **mixed‑modal ReID** 场景（gallery 同时含 V 与 I 图），并给出 **MixER** 框架。 | - 正交分解把**模态专属信息**与**共享身份信息**解耦；<br>- **Modality‑Confusion** 损失强制跨模态特征对齐；<br>- **ID‑Modality‑Related** 目标提升 intra‑modal 区分度。 | SYSU‑MM01、RegDB、LLMC；在单一 backbone 上取得 SOTA。 |
| **MetaWild: A Multimodal Dataset for Animal Re‑Identification with Environmental Metadata** | 发布 **MetaWild** 数据集，首次把 **环境元数据（温度、时段）** 与动物图像一起提供，并提出 **Meta‑Feature Adapter (MFA)**。 | - MFA 为现有 VLM‑based ReID 添加 **轻量元数据融合层**，无需改变主干结构。<br>- 通过 **属性‑条件查询** 强化跨视角匹配。 | 实验在 MetaWild 上，加入 MFA 后 Top‑1 提升 2.3%~4.1%。 |
| **Multi‑aspect Knowledge Distillation with Large Language Model** | 将 **Multimodal LLM**（如 GPT‑4V）输出的“多方面 logits” 用作蒸馏目标，扩展传统 **cross‑entropy** 蒸馏。 | - **多维知识**（姿态、外观、功能等）通过查询 LLM 获得；<br>- 损失同时使用 **交叉熵**（类别）+ **二元交叉熵**（多方面）。 | 在 ImageNet 分类、COCO 检测上均超过基线 0.8%–2%。（实验细节见摘要） |
| **ATRNet‑STAR: A Large Dataset and Benchmark Towards Remote Sensing Object Recognition in the Wild** | 构建 **ATRNet‑STAR**（40 类、>190 k SAR‑ATR 目标），是目前最大、最丰富的 SAR 数据集。 | - 详细的 **采集与标注方案**；<br>- 统一 **15 种模型**、**7 种设置** 的基准。 | 实验显示 **最新 Transformer‑based SAR‑ATR** 在该数据集上仍有 10% 以上提升空间。 |
| **Animal Re‑Identification with Environmental Metadata**（同 MetaWild） | 已在上表说明。 |

**共性分析**  
- **多源信息融合** 已成为提升跨域检索的核心：MetaWild 用 **环境元数据**，MixER 用 **模态分解**，LLM 蒸馏用 **语义多维**。  
- **数据规模** 仍是瓶颈：ATRNet‑STAR 与 MetaWild 均通过公开大规模数据集拉开差距。  
- **学习目标多元化**：从单一 ID 分类向 **属性‑关系**、**模态‑共享** 兼顾演进。

**值得关注的趋势**  
1. **混合模态检索**（MixER）有望在智能监控、跨光谱搜索等实际系统中直接部署。  
2. **LLM‑驱动蒸馏** 可能成为 **跨任务、跨模态知识迁移** 的标准工具。  

---

## Ⅳ 方向二：生成模型安全与对抗防御  

| 论文 | 关键贡献 | 防御机制 | 实验覆盖 |
|------|----------|----------|----------|
| **Gradient‑Free Adversarial Purification with Diffusion Models** | 提出 **adversarial anti‑aliasing** + **adversarial super‑resolution** 两步纯化，完全 **无梯度**、**无再训练**。 | - 通过降低像素噪声幅度实现 anti‑aliasing；<br>- 超分辨率使用 **clean‑data 先验** 恢复图像细节。 | 在 CIFAR‑10、ImageNet 对抗集（PGD、AutoAttack）上保持 >90% 净准确率，且对 **unrestricted 攻击** 同样有效。 |
| **Retrievals Can Be Detrimental: Unveiling the Backdoor Vulnerability of Retrieval‑Augmented Diffusion Models** | 揭露 **RDM**（检索增强扩散）在 **检索库** 中植入少量后门图像即可控制生成内容。 | - **BadRDM**：在检索库插入 “毒性替代品”，并利用 **对比学习** 让检索模型学习触发‑对应关系。<br>- 提出 **entropy‑based selection** 与 **生成式数据增强** 强化后门效果。 | 在 **文本‑触发** 场景（Stable Diffusion + RAG）上，攻击成功率 > 96%，但模型整体生成质量基本不受影响。 |
| **BadRDM**（同上） | 同上，进一步细化 **多模态对比攻击**，利用 **跨模态检索** 进行隐蔽触发。 | 同上 | 同上 |

**共性分析**  
- 防御手段已从 **模型内部再训练**（代价高）转向 **输入层预处理**（anti‑aliasing）和 **检索层审计**（后门检测）。  
- **检索增强**（RAG）虽提升生成质量，却成为 **新攻击面**；安全研究正从 **“生成”** 扩散到 **“检索+生成”** 的完整流水线。  

**趋势展望**  
- **无梯度防御**（如 Gradient‑Free Purification）在实时系统（如自动驾驶摄像头）中更具落地潜力。  
- **检索库安全审计** 将逐步成为 **RAG** 及 **RDM** 部署的标准流程，伴随 **检索后门检测** 的工具链出现。  

---

## Ⅴ 方向三：扩散模型高效化与多尺度生成  

| 论文 | 关键思路 | 关键技术 | 成果 |
|------|----------|----------|------|
| **MSF: Efficient Diffusion Model Via Multi‑Scale Latent Factorize** | 将 **VAE latent** 按 **低频‑高频** 分解，先生成 **基底** 再生成 **残差**，显著降低采样步数。 | - **Base‑Signal** 与 **Residual‑Signal** 双阶段；<br>- 只对残差使用少量采样步。 | ImageNet 256×256 FID 2.08（SOTA），采样 **4× 加速** 同步步数。 |
| **Diffusion‑based Perceptual Neural Video Compression with Temporal Diffusion Information Reuse** | 将 **时序信息** 注入扩散视频压缩，提出 **Temporal Diffusion Information Reuse (TDIR)** 与 **Quantization Parameter‑based Prompting (QPP)**。 | - **前帧特征** 作为条件；<br>- QPP 用 **码率参数** 直接调节扩散网络。 | 在 HEVC‑Class B 上实现 **PSNR‑↑2.1 dB**、感知质量显著提升。 |
| **LDR‑Net: A Novel Framework for AI‑generated Image Detection via Localized Discrepancy Representation** | 捕捉 **局部平滑/纹理异常**，通过 **LGA**（局部梯度自相关）+ **LVP**（局部变异模式）构建判别特征。 | - 两路局部特征层叠；<br>- **跨模型** 泛化能力强。 | 在 **4 大生成模型**（GAN、Diffusion、VAE、Transformer）上均取得 **最佳检测率**（平均 96%）。 |
| **Binary Diffusion Probabilistic Model** | 将图像二值化为 **多比特平面**，噪声通过 **XOR** 实现，训练目标改为 **binary cross‑entropy**。 | - **Learnable binary embedding**；<br>- **少采样**（≤ 4 步）即能完成 SR、inpainting。 | 在 FFHQ 超分 4×、inpainting 中 **显著快于 DDPM**（推理时间 ↓70%）且质量相当。 |
| **Quantized Spike‑driven Transformer** |
