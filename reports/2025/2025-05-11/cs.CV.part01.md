# 2025-05-11 · cs.CV · Part 1/1

> 论文数：36 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑05‑11 cs.CV 研究动态报告  

> **报告撰写原则**  
> - 仅依据摘要内容撰写，严禁推断未出现的信息。  
> - 专有名词、模型、数据集、算法名称均保留原英文形式。  
> - 兼顾科研人员与非专业读者的理解需求，提供适度科普解释。  
> - 结构化展示：热点方向 → 代表性工作（分专题） → 方法亮点 → 未来值得关注的趋势。  

---

## Ⅰ 本日热点方向概览

| 方向 | 关键技术关键词 | 代表性论文数量 |
|------|----------------|----------------|
| **多模态/跨模态学习** | 多模态假新闻检测、医学指令视频 QA、视觉‑语言大模型、跨谱热图像、红外‑可见融合、视觉指令调优、跨模态医疗解释 | 10 |
| **域泛化 & 跨域迁移** | 神经启发归一化（NeuRN/NeuGen）、深度辐射场（NeRF）泛化、深度视觉皮层对齐、深度+光谱域适配、深度·RGB‑D 软抑制、跨域自监督 | 9 |
| **模型效率 & 轻量化** | 参数/算力削减（KDC‑Diff、SAMSR、AMSR、LoRA+联邦学习、压缩‑IoT VAD、可微NMS、双向自注册） | 8 |
| **自监督/对比学习** | Masked Image Modeling 多遮挡、Momentum‑Distillation 对比、目标信号约束因子分解、对比学习‑Ballot Mark 检测 | 5 |
| **可解释/可信 AI（尤其医疗）** | XMedGPT 多模态解释、CheXLearner 文本‑图像细粒度、Human‑LLM 诊疗数据集、Hallucination‑Aware GI VLM、微表情 LLM | 5 |
| **特殊任务创新** | 手术安全边界预测、单目高度估计校正、3D 编辑扩散、微表情流估计、远程生理信号捕获、Fabric Defect End‑to‑End | 6 |

> **总体趋势**：  
> 1. **多模态融合**持续向更细粒度、跨语言、跨任务扩展；  
> 2. **神经科学启发的归一化层**（NeuRN、NeuGen）被广泛用于提升跨域鲁棒性；  
> 3. **效率驱动**的轻量化（LoRA、参数蒸馏、稀疏掩码）与 **可解释性** 并行发展，以满足工业部署和临床可信需求；  
> 4. **自监督+对比学习**在缺少标注的文本/图像场景中证明了强大的特征提取能力；  
> 5. **大模型的任务适配**（如视觉指令调优、微表情 LLM）正从“通用”迈向“专业化”。  

---

## Ⅱ 代表性工作（按研究方向细分）

### 1️⃣ 多模态/跨模态学习

| 编号 | 论文标题 | 核心贡献 | 方法特点 | 任务/数据集 | 实验亮点 |
|------|----------|----------|----------|------------|----------|
| 1 | **Multimodal Fake News Detection: MFND Dataset and Shallow‑Deep Multitask Learning** | 发布 **MFND**（含 11 种操纵手法的多模态假新闻数据）并提出 **SDML** 双层任务学习框架。 | - **浅层**：动量蒸馏‑对比学习实现细粒度图文语义对齐；自适应跨模态融合增强互补特征。<br>- **深层**：双支网络分别强化图像、文本单模特征并与互模特征合并，输出检测+定位四路预测。 | 假新闻检测+伪造区域定位；评测在公开主流数据集及新建 MFND 上均显著优于基线。 | 代码 & 数据已公开，实验展示了在高真实性伪造新闻上的稳健定位能力。 |
| 2 | **Overview of the NLPCC 2025 Shared Task 4: Multi‑modal, Multilingual, and Multi‑hop Medical Instructional Video QA** | 推出 **M4IVQA** 挑战，聚焦**医学教学视频**的**多模态‑多语言‑多跳**问答。 | 任务分三条轨道：<br>① M4TAGSV（单视频时序答案定位）<br>② M4VCR（视频集合检索）<br>③ M4TAGVC（跨视频时序答案定位） | 视频+文本输入、跨语言查询、层级推理。 | 提供官方数据、基准评价脚本，旨在推动医疗紧急响应与多语言医学教育系统。 |
| 5 | **Visual Instruction Tuning with Chain of Region‑of‑Interest (CoRoI)** | 通过 **CoRoI** 在高分辨率图像上仅处理“关键区域”，显著降低 MLLM 推理成本。 | - 受人类视觉系统启发，先检测并排序 ROI；<br>- 只对高信息区进行 token 化，避免对整幅 HR 图像进行冗余计算。 | 多模态大语言模型（如 LLaVA‑NeXT）视觉指令微调；在 11 项基准（参数 7B~34B）上均优于 LLaVA‑NeXT 与 Gemini Pro 1.0，甚至在 MMB、SEED‑I、MME 上超过 GPT‑4V。 |
| 11 | **Multi‑Modal Explainable Medical AI Assistant (XMedGPT)** | 首个面向临床的**多模态可解释**大模型，提供视觉‑语言解释、置信度指数、预后预测。 | - 通过跨模态注意力将解剖区域投影到图像上（IoU 0.703）；<br>- 采用一致性‑问答方式量化不确定性（AUC 0.862）。 | 四大评测：多模态解释、可靠性评估、预后建模、跨 40 种成像模态的大规模基准。 | 在 347 个数据集上整体性能提升 20.7%（域内）/16.7%（内部数据），显著超越 GPT‑4o。 |
| 14 | **Building a Human‑Verified Clinical Reasoning Dataset via a Human‑LLM Hybrid Pipeline** | 构建 31 247 条**带专家验证的链式思考（CoT）**医学 QA 数据，填补 LLM 透明推理的标注空白。 | - LLM 先生成答案与 CoT；<br>- 医疗专家依据结构化 rubric 评分、修正；<br>- 低质量输出重新交由 LLM 生成直至专家一致。 | 多领域医学问答（含诊疗、药物、影像等）。 | 数据公开，为提升医学 LLM 透明度提供高质量训练/评测资源。 |
| 24 | **Hallucination‑Aware Multimodal Benchmark for Gastrointestinal Image Analysis (Gut‑VLM)** | 建立 **Gut‑VLM**，标注 **幻觉句子** 与其纠正，用于评估与微调 VLM 的幻觉检测能力。 | - 两阶段构建：ChatGPT 生成报告 → 医生审校纠错；<br>- 采用“幻觉感知微调”（rather than report generation）提升模型纠错能力。 | 胃肠镜图像 + 文本描述（Kvasir‑v2 基础），涉及 7‑10 类结构与病变。 | 实验证明幻觉感知微调在降低生成错误方面优于传统微调；提供了统一的幻觉评价基准。 |
| 15 | **Bi‑directional Self‑Registration (B‑SR) for Misaligned Infrared‑Visible Image Fusion** | 设计 **自监督双向配准** 框架，利用 **代理数据生成器（PDG）** 与 **逆向 PDG** 消除红外‑可见图像的空间错位。 | - 全局‑局部配准通过伪全局差异与局部差异一致性实现；<br>- **邻域动态对齐损失** 抑制模态间边缘差异。 | 红外‑可见图像融合（包括大量自然错位对） | 在多组基准上相较于传统配准‑融合方法显著提升配准精度与融合质量，代码即将公开。 |
| 16 | **Transformer‑Based Dual‑Optical Attention Fusion Crowd Head Point Counting (TAPNet)** | 引入 **双光学注意力融合** （红外+可见）并配合 **自适应两光特征分解**，解决 UAV 视角下低光、遮挡的人群计数难题。 | - 红外提供结构信息；<br>- 通过 **AFDF** 纠正光学对齐误差。<br>- 使用 **空间随机偏移** 数据增强提升鲁棒性。 | 人群计数（DroneRGBT、GAIIC2） | 在密集、低光场景下显著超越现有方法，尤其在计数误差（MAE）上有 15%‑20% 提升。 |
| 21 | **BridgeIV: Test‑Time Autoregressive Identity Propagation for Customized Video Generation** | 首次将 **结构‑纹理传播模块（STPM）** 与 **测试时奖励优化（TTRO）** 结合，实现 **定制化文本‑到‑视频** 的跨帧一致性。 | - 自动提取参考主体的结构/纹理特征并在每帧自回归注入；<br>- TTRO 在推理阶段通过 CLIP‑I 与 DINO 指标细调细节。 | 定制化文本‑到‑视频（CT2V） | 在 CLIP‑I 与 DINO 一致性上分别提升 7.8 与 13.1 分，证明对比图像‑视频一致性有显著帮助。 |

**小结**：多模态方向已从“单一模态特征拼接”向**细粒度对齐、跨语言推理、可解释性、以及效率优化**演进。医学领域尤其强调 **可信解释** 与 **多语言** 兼容，工业场景则关注 **配准‑融合** 与 **低光/红外** 两模态的互补。

---

### 2️⃣ 域泛化 / 跨域适配（神经科学启发）

| 编号 | 论文标题 | 核心创新 | 方法细节 | 任务/评测 | 关键结果 |
|------|----------|----------|----------|-----------|----------|
| 8 | **NeuRN: Neuro‑inspired Domain Generalization for Image Classification** | 提出 **Neural Response Normalization (NeuRN)** —— 模仿哺乳动物视觉皮层的 **兴奋‑抑制** 机制；并用 **Needleman‑Wunsch** 算法度量网络结构相似性，筛选实验模型。 | 将 NeuRN 作为额外归一化层嵌入 ResNet、ViT、NAS‑derived 网络；在源域训练后直接在目标域（未见）测试。 | 跨域图像分类（多种公开数据集） | NeuRN 在所有跨域基线上提升 2‑5% 准确率，证明神经启发归一化的有效性。 |
| 9 | **Mice to Machines: Neural Representations from Visual Cortex for Domain Generalization** | 通过 **功能对齐** 将 **小鼠视觉皮层表征** 与深度网络映射关联；再加入 **NeuRN** 加强相似性。 | - 用 **硬混淆矩阵** 描述细粒度类‑条件分布；<br>- 对齐后在 DG 任务中加入 NeuRN；<br>- 在 **单细胞** 与 **群体** 两层次验证对应关系。 | 目标检测/分类的跨域泛化 | 加入 NeuRN 后模型在跨域鲁棒性提升显著，且提供了 **神经-人工** 表征比对的分析框架。 |
| 10 | **NeuGen: Amplifying the ‘Neural’ in Neural Radiance Fields for Domain Generalization** | 将 **NeuGen**——基于神经科学的归一化模块——嵌入 **NeRF**（MVSNeRF、GeoNeRF）提升 **新场景渲染** 的泛化。 | - NeuGen 抽取 **域不变特征** 并在体积渲染前进行归一化；<br>- 兼容多种 NeRF 架构（无额外训练成本）。 | 新视角合成（多场景） | 在多个 NeRF 基准上实现 **渲染误差 (PSNR)** 和 **结构相似性** 的双位提升，证明归一化对场景多样性有显著缓冲作用。 |
| 18 | **Boosting Cross‑spectral Unsupervised Domain Adaptation for Thermal Semantic Segmentation** | 提出 **Masked Mutual Learning**（跨光谱互学习）以及 **原型自监督损失**，专为 **RGB→热像素** 迁移设计。 | - 只在可信区域进行跨谱信息传递（遮罩不确定区域）；<br>- 夜间增强通过原型聚类强化热图特征。 | 热图语义分割（无标注目标域） | 与传统 UDA 方法相比，在夜间/低光热图上实现 **+4‑6% mIoU**，接近有监督上限。 |
| 31 | **Depth‑Sensitive Soft Suppression with RGB‑D Inter‑Modal Stylization Flow (DSSS)** | 首次在 **Domain Generalization** 场景下使用 **深度图**，通过 **RGB‑D 风格化流** 生成“敏感”深度图并软抑制噪声。 | - 使用 RGB 驱动的风格化流产生带噪 / 缺洞的深度图；<br>- 类别级软抑制聚焦 **非敏感**（更域不变）深度特征；<br>- 加入 **RGB‑D 软对齐损失**。 | 多类 DG 语义分割（多种 backbone） | 在多域基准上提升 **+3‑5% mIoU**，并兼容不同视觉 Transformer/卷积骨干网。 |
| 27 | **Efficient and Robust Multidimensional Attention in Remote Physiological Sensing (TSFM)** | 引入 **Target Signal Constrained Factorization (TSFM)**——将生理信号本身作为因子分解约束的多维注意力。 | - 融合 RGB 与热视频；<br>- 双支 3D‑CNN（MMRPhys）同步估计 rPPG 与 rRSP；<br>- TSFM 强化信号相关特征，提升跨数据集鲁棒性。 | 远程光学/热式 rPPG、rRSP 估计（5 大公开数据集） | 在跨域评测中分别提升 **rPPG** 与 **rRSP** 的 **MAE / SNR**，且推理时延 < 30 ms，满足实时需求。 |
| 32 | **DAPE: Dual‑Stage Parameter‑Efficient Fine‑Tuning for Consistent Video Editing** | 两阶段 PEFT：① **Norm‑Tuning** 强化时序一致性；② **Vision‑Friendly Adapter** 提升画质。 | - 首阶段调节 LayerNorm/BatchNorm 参数；<br>- 次阶段加入轻量 Adapter；<br>- 同时构建 232 条视频＋6 k 标注的 **大规模编辑基准**。 | 文本驱动视频编辑（Consistency‑Focused） | 在 **BalanceCC / LOVEU‑TGVE / RAVE** 以及
