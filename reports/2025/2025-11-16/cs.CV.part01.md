# 2025-11-16 · cs.CV · Part 1/1

> 论文数：59 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑11‑16 计算机视觉 (cs.CV) 当日研究动态报告**  
*信息来源：当日 arXiv cs.CV 类别全部 59 篇论文标题与摘要*  

---

## 一、整体概览

本日 cs.CV 版面呈现出 **“高效适配 + 多模态融合 + 大模型安全 + 新视角评估”** 四大热点。  
1. **参数‑高效适配 & 冻结骨干**：从 MSLoRA、MFI‑ResNet、MaskAnyNet、RedVTP 等工作可见，研究者倾向通过 **低秩投影、注意力重加权、残差融合** 等轻量模块，在保持预训练权重冻结的前提下实现跨架构、跨任务的迁移提升。  
2. **多模态/视觉‑语言 (VL) 大模型的开放世界与鲁棒性**：VLA‑R、CoTBox‑TTT、MOON2.0、MdaIF、Backdoor TrAP 等聚焦 **开放域感知、跨域对齐、对抗防护**，并引入 **Prompt‑Tuning、Mixture‑of‑Experts、语言驱动的语义先验** 来提升通用性与安全性。  
3. **扩散模型的加速与细粒度生成**：RedVTP、HiGFA、MDiTFace、DHGM 等通过 **视觉 token 剪枝、层次化 Guidance、Diffusion‑Prior 融合** 在保持或提升图像质量的同时显著压缩推理成本。  
4. **评估、标注与数据集创新**：DenseAnnotate、SoccerNet‑GAR、Appreciate the View、BridgeEQA、FSDAM 等提供 **新颖的标注范式、跨模态 benchmark、任务感知评估指标**，为后续模型的公平比较提供基准。  

下面按照上述四个主题，对每篇论文的核心贡献、技术要点、实验设置与应用场景进行细致梳理，并在每个主题下对共性与差异进行对比。

---

## 二、主题一：参数‑高效适配 & 冻结骨干

| 编号 | 论文 | 核心贡献 | 方法亮点 | 实验与结果 |
|------|------|----------|----------|------------|
| 1 | **MSLoRA: Multi‑Scale Low‑Rank Adaptation via Attention Reweighting** | 首个 **骨干‑无关** 的低秩适配器，直接 **重新加权空间/通道注意力**，而不对 backbone 参数进行微调。 | - 低秩线性投影 + 多尺度非线性变换  <br> - 点乘 + 残差融合实现 **<5%** 参数占比 <br> - 同时适用于 **CNN 与 ViT** | 在分类、检测、分割三大任务上 **持续提升**，收敛快，优化稳定；跨架构迁移表现优于传统 LoRA。 |
| 6 | **MFI‑ResNet: Efficient ResNet Architecture Optimization via MeanFlow Compression and Selective Incubation** | 将 **生成式 Flow（MeanFlow）** 融入 ResNet， **压缩‑扩展** 双阶段实现 **≈46% 参数削减**，并在 CIFAR‑10/100 上略微提升精度。 | - 将同一 stage 的多层 residual 视作 **多步 ODE**，用 **MeanFlow 单步** 替代 <br> - 前三 stage “孵化”回到原始残差块，保持细粒度特征 <br> - 兼顾生成式视角与判别式性能 | 参数削减 46% 之余，Acc 提升 0.23%（CIFAR‑10）/0.17%（CIFAR‑100），验证了 **流模型可解释** ResNet 变换的假设。 |
| 14 | **MaskAnyNet: Rethinking Masked Image Regions as Valuable Information in Supervised Learning** | 将 **Mask‑Image‑Modeling** 的 “mask‑reconstruction” 思路引入监督任务，利用 **掩码分支** 再学习被遮挡区域的语义，从而提升细粒度特征。 | - 额外 **Mask‑Relearning 分支** 与主干共享特征 <br> - 通过 **masked‑region 重构** 丰富语义多样性 <br> - 可无缝装配至 **CNN / Transformer** 任意 backbone | 在多项分类、检测基准上均有 **显著提升**（+0.5%~+1.2%），尤其在小目标 / 细粒度任务中表现突出。 |
| 7 | **RedVTP: Training‑Free Acceleration of Diffusion Vision‑Language Models Inference via Masked Token‑Guided Visual Token Pruning** | 第一次在 **Diffusion‑based VLM** 中提出 **无训练的视觉 token 剪枝**，利用 **masked response token attention** 评估 token 重要性并在首轮后直接裁剪。 | - 通过 **masked token attention** 生成跨步骤一致的 importance scores <br> - **点乘 prune** 后的 token 少至 30% 仍保持或提升精度 <br> - 对 **LLaDA‑V、LaViDa** 分别提升 **186%** 与 **28%** 吞吐量 | 推理 latency 降低 64.97%（LLaDA‑V）/21.87%（LaViDa），实现 **训练‑免费** 的加速方案。 |
| 8 | **Text‑Guided Channel Perturbation and Pretrained Knowledge Integration for Unified Multi‑Modality Image Fusion (UP‑Fusion)** | 提出 **统一** 跨模态融合框架，通过 **语义感知通道剪枝 (SCPM)**、**几何仿射调制 (GAM)** 与 **文本驱动通道扰动 (TCPM)** 在保持共享参数的同时抑制模态冲突。 | - 利用大模型 **预训练语义** 过滤冗余通道 <br> - **原始模态特征** 对 **融合特征** 施加仿射调制 <br> - **文本** 在解码阶段扰动通道分布，使模型不依赖固定模态通道 | 在多模态融合基准（红外‑可见、医学‑多光谱）及其 **下游任务** 中均取得 **SOTA** 表现。 |
| 18 | **MdaIF: Robust One‑Stop Multi‑Degradation‑Aware Image Fusion with Language‑Driven Semantics** | 将 **大语言模型 (LLM)** 与 **Mixture‑of‑Experts** 结合，实现一次性处理 **多种天气/噪声降解** 的红外‑可见融合。 | - **MoE** 为不同降解场景路由 <br> - **语言模型** 提供 **语义先验**，驱动 **DCAM**（degradation‑aware channel attention） <br> - **Prototype‑decomposition** 实现渠道交互 | 在雨、雾、雪三大降解场景下均超过现有 SOTA，证明 **语言驱动的融合路由** 可提升鲁棒性。 |

**共性分析**  
- **低秩/低维** 仍是高效适配的核心手段（MSLoRA、MFI‑ResNet）。  
- 大多数方法 **不修改 backbone 权重**，而是 **在特征层面** 加入 **可学习的轻量模块**（注意力重加权、通道扰动、混合流）。  
- **跨架构通用性** 成为评价指标：MSLoRA 明确宣称 **CNN 与 ViT 兼容**，RedVTP 在不同 Diffusion VLM 上均有效。  

**差异点**  
- MSLoRA 侧重 **attention 重加权**，适用于 **迁移学习**；MFI‑ResNet 则从 **生成流** 视角压缩网络结构；MaskAnyNet 把 **mask‑reconstruction** 用于 **监督学习**；RedVTP 关注 **推理加速** 而非 **精度提升**。  
- 在 **模块融合方式** 上，MSLoRA 用 **点乘+残差**；MFI‑ResNet 用 **压缩‑扩展 + selective incubation**；MaskAnyNet 用 **双分支重学习**，体现了 **设计空间的多样化**。  

---

## 三、主题二：多模态/视觉‑语言大模型的开放世界与安全

| 编号 | 论文 | 任务 / 场景 | 核心方案 | 实验关键点 |
|------|------|-------------|----------|------------|
| 2 | **VLA‑R: Vision‑Language Action Retrieval toward Open‑World End‑to‑End Autonomous Driving** | 开放世界端到端自动驾驶（OW‑E2EAD） | - 冻结 **Vision‑Language model** 进行**多尺度、prompt‑guided** 感知 <br> - **Q‑Former** 跨模态聚合 <br> - **Vision‑action contrastive** 对齐动作嵌入 | 在真实机器人平台上未见环境表现 **强鲁棒性**，即使数据极少亦能完成任务。 |
| 3 | **Self‑Supervised Visual Prompting for Cross‑Domain Road Damage Detection (PROBE)** | 道路裂缝跨域检测（零样本/少样本） | - **SPEM** 自动生成 **defect‑aware prompts** <br> - **DAPA** 对齐 source‑target 表示（prompt‑conditioned） | 四大基准均超越 **监督 / 自监督 / 适配** 基线，零样本迁移准确率提升 **≈10%**。 |
| 10 | **CoTBox‑TTT: Grounding Medical VQA with Visual Chain‑of‑Thought Boxes During Test‑time Training** | 医疗 VQA 在 **domain shift** 下的 **test‑time training**（不改 backbone） | - 只更新 **soft prompts** <br> - 利用 **visual chain‑of‑thought** 盒子定位关键区域 <br> - **答案一致性** 约束 | 在 **pathVQA** 上加入 CoTBox‑TTT → **+12.3%** 闭式答题准确率，证明 **测试时微调 prompt** 的有效性。 |
| 11 | **MOON2.0: Dynamic Modality‑balanced Multimodal Representation Learning for E‑commerce Product Understanding** | 电商产品多模态理解（视觉＋文本） | - **Modality‑driven MoE** 动态分配专家 <br> - **Dual‑level Alignment** 捕获商品内部对齐 <br> - **Image‑text co‑augmentation** + **Dynamic Sample Filtering** | 在新发布的 **MBE2.0** 基准以及公开电商数据集上 **零样本** 超越 SOTA；热图显示 **跨模态对齐** 更显著。 |
| 12 | **DenseAnnotate: Enabling Scalable Dense Caption Collection for Images and 3D Scenes via Spoken Descriptions** | 大规模 **稠密** 文本标注平台（音频驱动） | - **语音‑对齐** 区域标注，实时转写 + 区域注意力 <br> - 多语言（20 种）+ 3D 场景标注 <br> - 构建 **3,531** 图像、**898** 3D 场景数据集 | 在 **多语言、文化对齐、3D 空间** 三项任务上模型提升 **5% / 47% / 54%**，为 **MLLM** 训练提供高质量稠密数据。 |
| 13 | **Co‑Layout: LLM‑driven Co‑optimization for Interior Layout** | 室内布局自动生成（文本→布局） | - LLM 提取 **约束** → **网格整数规划** <br> - **粗‑细两阶段** 优化提升效率 | 在多场景基准上比两阶段流水线 **方案质量提升 12%**，计算成本降低 40%。 |
| 25 | **Beyond Pixels: Semantic‑aware Typographic Attack for Geo‑Privacy Protection** | 对抗 **LVLM** 地理位置泄露的 **文字攻击** | - 两阶段 **语义感知** 文本生成 <br> - 将文字放置在图像外部 (typographic) | 在 3 大数据集上显著降低 5 大商业 LVLM 的定位精度，且视觉失真极小。 |
| 49 | **Backdoor Attacks on Open Vocabulary Object Detectors via Multi‑Modal Prompt Tuning (TrAP)** | 开放词汇目标检测的 **后门攻击** | - **Prompt‑tuning**（图像+文本）注入触发器 <br> - **Curriculum** 缩小触发器大小 | 达到 **>90%** 攻击成功率，同时 **clean** 性能仍优于零样本基线。 |
| 45 | **HEDGE: Hallucination Estimation via Dense Geometric Entropy for VQA with Vision‑Language Models** | VQA **幻觉检测** 框架 | - **视觉扰动 + 语义聚类 + 不确定度指标** <br> - 多模型（LLaVA‑Med, Med‑Gemma, Qwen2.5‑VL）评估 | **VASE** 指标在所有配置下表现最稳，表明 **几何熵** 是可靠的幻觉度量。 |
| 44 | **R²Seg: Training‑Free OOD Medical Tumor Segmentation via Anatomical Reasoning and Statistical Rejection** | 医疗分割的 **OOD** 检测（无训练） | - LLM‑驱动 **解剖推理** 生成 ROI <br> - 基于 **两样本统计检验** 的 **Reject** 步骤 | 在多中心、多模态肿瘤分割基准上 Dice、Specificity、Sensitivity 全面提升。 |
| 46 | **X‑VMamba: Explainable Vision Mamba** | 为 **Mamba**（SSM）提供 **可解释性框架** | - **Jacobian** 与 **Gramian** 两种控制性度量 <br> - 单次前向传播取得 **线性** 复杂度解释 | 在三种医学影像任务上揭示 **层级特征聚焦**，验证 SSM 与卷积/Transformer 的差异。 |

**共性与趋势**  
1. **Prompt / Soft‑Prompt 作为微调入口**：VLA‑R、CoTBox‑TTT、MOON2.0、TrAP 等均展示了 **在不改动 backbone** 的前提下，仅通过 **语言或视觉 prompts** 实现跨任务、跨域适配，预示未来 “Prompt‑First” 将成为大模型微调的主流。  
2. **语言模型与视觉模型的** **双向融合** 越来越紧密：UP‑Fusion、MdaIF 与 DenseAnnotate 均把 **LLM 语义先验** 融入视觉特征处理，对 **多模态对齐** 起到关键作用。  
3. **安全/隐私议题升温**：Beyond Pixels、TrAP 与 HEDGE 分别对应 **隐私保护、后门安全、模型幻觉检测**，表明在 LVLM 大规模部署前，**防护技术** 已成为不可或缺的研究方向。  
4. **测试时学习 (Test‑time Training) 与自监督 Prompt**：Co
