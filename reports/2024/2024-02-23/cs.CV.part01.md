# 2024-02-23 · cs.CV · Part 1/1

> 论文数：39 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑02‑23 cs.CV 每日研究动态报告  
**共 39 篇论文（第 1/1 部分）**  

---

## 一、当日热点研究方向概览  

| 方向 | 代表性论文（篇号） | 关键技术/方法 | 应用场景 |
|------|-------------------|---------------|----------|
| **多模态大模型 & 视觉‑语言模型（VLM）** | 3、4、7、17、18、23、28、39 | 大语言模型（LLM）+视觉编码器、CLIP‑Guided 解码、Transformer‑Vision 融合、低频触发、统一评估框架 | 通用对话代理、视觉问答、视觉语言生成、个性化文本‑图像扩散、视觉推理 |
| **自监督/对比学习 & 生成式数据** | 5、8、10、12、13、20、30、32、36、37 | CycleGAN、Masked AutoEncoder、扩散模型、对比学习、梯度手术 EMA、Optimal Transport、Self‑Supervised Pre‑training | 农业作物分割、医学血管/动脉瘤分割、表格结构识别、自动驾驶感知、病理特征学习 |
| **域适应 / 域泛化（医学 & 监控）** | 9、12、13、14、26、31、32 | 在线无监督域适应（OUDA）、边界感知对比学习、跨视图注意力、噪声因素分析、时序一致性学习 | 人体再识别、脑血管分割、动脉瘤分割、车路协同 3D 检测、全景分割、程序规划 |
| **鲁棒性、异常/离群检测 & 对抗防御** | 6、17、22、34、38 | PUAD（特征空间 OOD 检测）、CLIP‑Guided Decoding、负目标性（negative objectness）、异构教师蒸馏、低频黑盒后门 | 工业缺陷检测、视觉语言模型可信度、图像异常检测、对抗鲁棒模型、防御后门攻击 |
| **轻量/嵌入式推理** | 15、27、33、38 | NAS+硬件协同优化、视网膜中心映射、状态空间模型（SSM）适配可变频率、进化算法低频触发 | 纳米无人机姿态估计、可解释的分类/定位、事件相机视觉、资源受限的后门防御 |
| **专用感知任务的创新** | 1、2、11、16、19、24、25、29、35、40 | Rock‑section 自动描述、焦点增强人脸关键点、字体印象估计、半监督密度分布计数、3D 场景理解挑战、层级不变性、地理定位文献综述、无缝人体动作合成、形状噪声建模 | 地质学、表情分析、字体设计、人群计数、开源基准、视觉解释、打击人口贩运、动作动画 |

> **综合观察**：  
> 1. **多模态大模型仍是核心驱动力**，从基础模型评测（Survey）到细粒度的任务（视觉口语、视觉问答）均出现新方法；同时针对 **LLM‑LLV** 的幻觉问题（CGD）和多概念个性化（Gen4Gen）提出了轻量且训练‑free 的校正策略。  
> 2. **自监督与生成式对齐** 在医学、农业、表格等低标注领域得到广泛验证，**扩散模型** 作为特征提取器或生成器的性能提升尤为显著。  
> 3. **域适应/泛化技术** 越来越关注 **在线/增量** 场景（OUDA、S2P），并结合 **对比学习**、**梯度手术 EMA** 等手段减轻跨机构、跨模态差异。  
> 4. **鲁棒性与安全** 研究从 **异常检测**（PUAD）到 **对抗蒸馏**（DARHT）、**后门攻击**（LFBA）形成完整链路，显示出工业化部署的安全需求在升温。  
> 5. **边缘推理** 与 **生物启发**（foveated retinotopy、视觉‑语言手写）在计算资源受限的场景获得突破，提示未来视觉系统将更加注重 **硬件‑算法协同**。  

---

## 二、方向细分与代表性工作  

### 1. 多模态大模型与视觉‑语言模型（VLM）  

| 论文 | 核心贡献 | 方法细节 | 实验/评估 |
|------|----------|----------|-----------|
| **[3] Large Multimodal Agents: A Survey** | 系统化梳理 LLM 驱动的多模态代理（LMAs），提出四类结构、协同框架、评估方法统一化 | 分析架构（检索‑生成、规划‑执行等），构建评估基准并提供 GitHub 资源库 | 综述性，涵盖近 200 篇工作，制定评估标准，为后续研究提供路线图 |
| **[4] Fine-tuning CLIP Text Encoders with Two-step Paraphrasing** | 提出 **ParaCLIP**：利用大语言模型生成两类 paraphrase，微调 CLIP 文本编码器，提高对同义句的检索能力 | 两步 paraphrase 生成 → 冻结视觉编码器 → 细调文本编码器 | 在检索、Visual Genome、7 项语义相似度任务上提升 2‑5% |
| **[7] VSP‑LLM** | 将视觉语言模型（LLM）引入 **视觉语音识别 & 翻译**，通过自监督视觉语音模型映射到 LLM 潜在空间 | 使用视觉‑语音单元去重 + LoRA 低秩适配，Transformer+CNN 主干 | 在 MuAViC 基准上 30 小时标注即可超越 433 小时模型 |
| **[17] Seeing is Believing** | **CLIP‑Guided Decoding (CGD)**：在生成文本时实时利用 CLIP 相似度约束，显著降低 LVLM 幻觉 | 训练‑free，解码阶段对每个 token 计算 CLIP 相似度并加权 | 在多家 LVLM（LLaVA、InstructBLIP）上显著降低 hallucination，保持生成质量 |
| **[18] Representing Online Handwriting for Recognition in LVLM** | 为 **在线手写** 设计双模态（笔画序列文本 + 图像）表示，使 VLM 能直接处理时序笔迹 | 将笔画序列转为文字 token + 渲染图像，共同输入 VLM，支持细粒度微调或 PEFT | 在两大公开手写数据集上达到或超越 SOTA，且对模型结构无侵入 |
| **[23] ProTIP** | 为 **文本‑图像扩散模型** 提出概率鲁棒性验证框架，利用顺序统计与自适应浓度不等式给出 **统计保证** | 早停规则 + 早期停止的统计检验，动态决定扰动次数 | 在 Stable Diffusion 等主流模型上验证效率，成功对比防御方法的鲁棒性 |
| **[28] Gen4Gen** | 建立 **MyCanvas** 数据集，系统化多概念个性化生成任务；提出 **CP‑CLIP / TI‑CLIP** 双分数评价体系 | 半自动生成 pipeline：先生成单概念图再合成复杂场景；使用 Custom Diffusion 作为基线 | 在 MyCanvas 上实现显著提升（≈30%）而不改模型结构 |
| **[39] VISREAS + LOGIC2VISION** | 新建 **VISREAS** 包含可答/不可答的视觉问答；提出 **LOGIC2VISION** 基于 **伪代码执行** 的模块化推理框架 | 自动生成 2.07M 多样化查询；模型先生成执行代码再解释 | 在该数据集上比 LLaVA‑1.5 提升 4.8%，比 InstructBLIP 提升 12.2% |

> **趋势**：  
> - **解耦式校正**（CGD、ParaCLIP）逐渐成为提升 VLM 可靠性的主流思路；  
> - **多概念个性化** 与 **多任务统一**（VSP‑LLM、Gen4Gen）显露出对 **指令层级** 与 **概念组合** 的更细粒度需求；  
> - **评估标准化**（Survey、VISREAS）在推动该领域从“演示”向“可比”转型。

---

### 2. 自监督 / 对比学习 与生成式数据  

| 论文 | 目标任务 | 方法亮点 | 关键实验 |
|------|----------|----------|-----------|
| **[5] Modified CycleGAN for wheat head segmentation** | 农业作物分割（小麦穗） | 先合成大规模标注仿真图 → 用 GAN（CycleGAN）消除域差距 | 在内部数据集 Dice 83.4%；外部两数据集 79.6% / 83.6% |
| **[8] Attention‑Guided Masked Autoencoders** | 通用视觉表征学习 | 将无监督对象发现得到的注意力图作为 **加权重构损失**，聚焦目标区域 | 在 ImageNet‑Linear、K‑NN 上显著优于 vanilla MAE；ViT 对背景更鲁棒 |
| **[10] Label‑efficient multi‑organ segmentation with a diffusion model** | CT 多器官分割（少标注） | 预训练 **denoising diffusion** on 207k 未标注切片 → 迁移到分割任务（线性分类或 decoder 微调） | 在 FLARE2022 上 1% 标注达 71.6% DSC，10% 标注达 78.5%；仅 4 张切片仍有 51.8% |
| **[12] Unsupervised Domain Adaptation for Brain Vessel Segmentation** | 脑血管跨模态分割（3DRA→MRA） | **Transwarp Contrastive Learning**：在源域 (3DRA) 上学习特征；对目标域 (MRA) 用对比学习对齐 | 在公开脑血管数据集上实现显著提升，尤其在无标签 MRA 场景 |
| **[13] GS‑EMA + BACL for Aneurysm Segmentation** | 脑动脉瘤分割（跨机构域） | **Gradient Surgery EMA**（梯度校正滑动均值）+ **Boundary‑aware Contrastive Learning** → 学习域不变特征 | 在多机构 3DRA 数据上显著降低过分割，提升 Dice 与边界保真度 |
| **[20] Optimal Transport on the Lie Group of Roto‑translations** | 研发 **SE(2)** 上的 OT 框架 | 证明群动作非最优运输映射；提出 **Sinkhorn‑like** 采用左不变度度量 | 在图像插值、方向场插值、Wasserstein 梯度流实验中展示更锐利的结构保留 |
| **[30] Self‑Supervised Pre‑training for Table Structure Recognition Transformer** | 表格结构识别（TSR） | 采用 **SSP** 预训练视觉编码器，弥补线性投影 Transformer 与 CNN‑Hybrid 的性能差距 | 在 PubTabNet、ICDAR‑2019 等基准上恢复或提升 1‑2% 的准确率 |
| **[32] Cohere3D** | 自动驾驶多帧 BEV 表征学习（无监督） | 利用 **LiDAR 点云** 构造长时序实例对应，将其作为监督信号，引导视觉 BEV 特征对齐 | 在 nuScenes、Waymo 等下游检测、预测任务上显著提升数据效率 |
| **[36] DeepSet SimCLR** | 病理图像表示学习（3D） | 在 2D SSL 基础上加入 **DeepSet** 结构捕获体积切片间的集合特性，几乎无额外计算 | 在多个病理分割/分类下游任务上超过原始 SimCLR，保持轻量化 |
| **[37] MambaIR** | 图像恢复（超分、去噪等） | 在 **Mamba**（SSM）基础上加入 **局部增强 + 通道注意**，解决局部像素遗忘与冗余 | 在 SR、去噪基准上超越 SwinIR（最高 +0.45dB）且计算成本相当 |

> **趋势**：  
> - **生成式合成 + 对抗纠正**（CycleGAN + OT）成为解决数据稀缺的主流路径。  
> - **自监督预训练** 正向 **跨模态/跨任务迁移**（扩散、对比学习）倾斜，显现 **少标注、跨域** 的强大潜力。  
> - **结构化对齐**（SE(2) OT、DeepSet）在保留几何/集合信息方面表现突出，对 **三维/医学** 任务尤为关键。

---

### 3. 域适应 / 域泛化（医学与监控）  

| 论文 | 任务 | 方法创新 | 关键结果 |
|------|------|----------|----------|
| **[9] Source‑guided Similarity Preservation (S2P)** | 在线无人监督域适应 Person Re‑ID | 通过 **支持集**（与目标数据相似的源图像）保持特征相似性，兼容多种 UDA 方法 | 在 Real‑to‑Real、Synthetic‑to‑Real OUDA 基准上刷新 SOTA |
| **[12] Transwarp Contrastive Learning** | 脑血管分割跨模态 |
