# 2026-02-21 · cs.CV · Part 1/1

> 论文数：48 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑02‑21 计算机视觉（cs.CV）每日研究动态报告**  
（共 48 篇论文，全文基于摘要，未进行任何推断）

---  

## 一、全局概览

本日的 cs.CV 版块呈现出 **“大模型+高效适配”** 与 **“多模态推理+可解释安全”** 的双重热点。  
1. **参数压缩、LoRA/LoRA‑style 适配、无标签量化** 成为提升大模型可部署性的主流技术路线。  
2. **多模态推理、跨模态 grounding、层次化反馈** 在视频理解、视觉问答、医学诊断等任务中被系统性强化。  
3. **三维/场景建模** 继续向 **压缩 token 表示 + 物理约束** 迁移，构建更高效、更真实的 3D 生成与 SLAM 系统。  
4. **数据合成、基准构建**（GeoCode、TwG‑51K、MiSCHiEF、BIMO 等）为新任务提供了“源头活水”。  
5. **安全、可靠性、可解释性**（Motion‑blur 检测、Forgery 检测、SafeDrive）与生成模型的对齐、去幻觉同步推进。

下面按照主题对每篇论文进行细致梳理，并在每个主题内部先概述共性，再对个别工作进行差异化解读。

---  

## 二、热点方向一：大模型高效适配与参数压缩  

### 1. 共有技术趋势  
- **低秩适配（LoRA）**：在保持基模型权重不变的前提下，引入轻量级适配层完成任务专化。  
- **自监督/无标签量化**：利用生成模型（Stable Diffusion）或 MAE 产生伪标签，实现 **数据自由** 的 PTQ。  
- **避免全网重训练**：通过 **模型编辑**（HIME、CRAFT‑LoRA）或 **预训练知识保留**（NSVQ、TransVQ）实现 **训练‑free** 或 **极轻量微调**。  
- **压缩 token 表示**：从视觉 Transformer 的稠密 token 到 **Permutation‑Invariant Token Set**（SceneTok）或 **双阶段 Token 削减**（DUET‑VLM），显著降低显存与计算成本。

### 2. 代表性工作与创新点  

| 序号 | 论文 | 关键创新 | 适用任务/场景 | 实验亮点 |
|------|------|----------|----------------|----------|
| **[1]** | **Deep LoRA‑Unfolding Networks for Image Restoration (LoRun)** | 将 **单一预训练去噪器 + 轻量 LoRA 适配** 注入每个展开阶段，实现 **阶段感知的噪声调节** 与 **N 倍参数削减** | 多类图像恢复（光谱重建、压缩感知、超分辨） | 在三项 IR 任务上保持或超越基线，参数压缩最显著 |
| **[28]** | **DUET‑VLM: Dual stage Unified Efficient Token reduction** | **两阶段压缩**：①视觉 encoder 输出冗余感知压缩；②语言 backbone 按层级 **文本引导** 删除视觉 token。 | 通用 VLM（LLaVA‑1.5‑7B、Video‑LLaVA） | 最高 89% token 削减仍保持 >97% 准确度，视频模型还能实现 100%+ 超越基线 |
| **[30]** | **Joint Post‑Training Quantization of Vision Transformers with Learned Prompt‑Guided Data Generation** | **数据自由校准**：利用 **Stable Diffusion Turbo + 多模态 Prompt 生成** 合成标记‑free 校准样本；端到端 **全层 joint PTQ** | ViT‑small/DeiT/Swin‑T | 达到 **W4A4 / W3A3** 级别的 SOTA 量化精度，单 GPU 1 小时完成 |
| **[39]** | **Beyond Stationarity: Rethinking Codebook Collapse in Vector Quantization** | 提出 **非平稳 VQ (NSVQ)** 与 **Transformer‑based VQ (TransVQ)**，通过 **编码器漂移传播** 与 **轻量变换** 防止码本“沉睡”。 | VQ‑VAE、VQ‑GAN、Latent Diffusion | 在 CelebA‑HQ 上几乎全部码向量被使用，重建质量提升 |
| **[42]** | **CRAFT‑LoRA: Content‑Style Personalization via Rank‑Constrained Adaptation and Training‑Free Fusion** | **秩约束微调＋专家 Encoder** 将 LoRA 权重解耦为 **内容/风格子空间**；融合时使用 **时间步‑dependent CFG** 实现 **无再训练** 稳定生成 | 文本‑条件图像个性化 | 显著提升内容‑风格分离度，生成质量在不增加训练成本的情况下提升 |
| **[4]** | **HIME: Mitigating Object Hallucinations in LVLMs via Hallucination Insensitivity Model Editing** | 通过 **Hallucination Insensitivity Score (HIS)** 定量每层对幻觉的敏感度，**层级加权编辑** 抑制幻觉且不破坏预训练知识 | 大型视觉‑语言模型（Qwen、LLaMA、Vicuna） | 在 CHAIR、MME、GPT‑4V 评测上平均 **61.8%** 幻觉下降，无额外参数或推理开销 |
| **[19]** | **Rethinking Preference Alignment for Diffusion Models with Classifier‑Free Guidance** | 将 **Preference Model** 视作 **CFG** 引导信号，**正‑负模型对比** 形成 “contrastive guidance”。 | 文本‑to‑image Diffusion (Stable Diffusion 1.5 / XL) | 在 Pick‑a‑Pic v2 与 HPDv3 上实现显著定量/定性提升，无需重新微调主模型 |

### 3. 细节对比  

- **LoRun vs. DUET‑VLM**：前者专注于 **单一任务（图像恢复）** 的 *可变噪声* 适配，仅在 **PMM**（去噪器）层加入 LoRA；后者是 **通用 VLM** 的 **全模型 token** 压缩框架，针对 **视觉‑语言交叉** 进行结构化削减。两者都实现 **大幅参数/算力削减**，但适用范围相差明显。  
- **CRAFT‑LoRA** 与 **HIME** 都是 **模型编辑** 方向。CRAFT‑LoRA 更关注 **content‑style 解耦** ，通过秩约束确保 LoRA 权重在子空间中可控；HIME 则聚焦 **幻觉抑制**，利用层级 HIS 决定编辑力度。二者的 **编辑粒度**（风格/内容 vs. 幻觉）以及 **评估指标**（FID、SSIM vs. hallucination rate）形成互补。  
- **NSVQ/TransVQ** 与 **PTQ‑Prompt** 都在 **量化/离散化** 层面提供 **训练‑free** 方案。NSVQ 通过 **码本活化** 解决向量不均衡；PTQ‑Prompt 则通过 **生成式数据** 解决标注匮乏。两者共同展示了 **无监督/少监督** 在高效部署中的重要性。

### 4. 趋势解读  

- **低秩适配 + 细粒度层级编辑** 正在成为 **“训练‑free 细调”** 的核心范式。未来可能出现 **自动化 HIS/LoRA‑Scheduler**，在推理时动态决定哪一层需要适配。  
- **全层联合量化** 与 **生成式校准数据** 的结合，让 **Edge‑Deploy** 成为现实；预计 2026‑后期会出现 **“一键量化”** 框架，支持多种 Transformer 架构。  
- **VQ 码本活化** 的理论解释（非平稳性）为 **离散潜空间学习** 提供新思路，可能推动 **离散生成**（如 VQ‑GAN）在高分辨率任务上的突破。

---  

## 二、热点方向二：多模态推理、跨模态 Grounding 与可解释性  

### 1. 共同技术脉络  

| 技术要点 | 代表论文 | 说明 |
|----------|----------|------|
| **Curriculum‑reinforced Grounding** | Video‑TwG（[2]） | 先在短视频上学会 “think‑with‑grounding”，再迁移至长视频 QA。 |
| **层级编辑/感受度量** | HIME（[4]） | 通过 **Hallucination Insensitivity Score** 对每层进行编辑，抑制幻觉。 |
| **迭代反思（Reflection）** | MIRROR（[11]） | Draft‑Critique‑Region‑Verification‑Revision 循环，显式在视觉区域上进行二次检验。 |
| **结构化中介（Action Unit）** | TAG（[15]） | 强制推理过程要 **AU‑grounded**，通过 AU
