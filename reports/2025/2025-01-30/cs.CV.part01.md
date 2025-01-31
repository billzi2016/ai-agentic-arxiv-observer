# 2025-01-30 · cs.CV · Part 1/1

> 论文数：52 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑01‑30 cs.CV 每日研究动态报告  

**数据来源**：本日 arXiv cs.CV 类别共收录 52 篇论文（标题+摘要）。  
**撰写原则**：全部基于摘要原文，未加入任何推测；保留所有专有名词、模型、数据集英文原文。  

---

## 一、总体热点概览  

| 方向 | 代表性论文（序号） | 关键问题 | 主流技术趋势 |
|------|-------------------|----------|--------------|
| **1. 多模态大语言模型（LLM / VLM）与 Prompt‑Engineering** | 1、23、29、32、41 | 如何在无需专门多模态微调的情况下让 LLM / VLM 获得感知、生成与安全推理能力？ | *训练‑自由的迭代提示（MILS）*、*基于进化的 cue 生成（CLEAR）*、*多图安全 CoT（MIS）*、*LoRA 参数高效微调（LLaMA 3.2）*、*基于 VLM 的 OOD 基准（ImageNet‑X / FS‑X）* |
| **2. 鲁棒性、威胁模型与安全细粒度控制** | 2、23、31、32 | 传统 ℓₚ‑norm 威胁模型忽视方向、局部信息；视觉安全微调往往破坏有用能力。 | *Projected Displacement（PD）* 区分 safe / unsafe 扰动；*频域先验用于 UDC 炫光抑制（SFIM）*；*多图安全 Chain‑of‑Thought（MIS）*；*对比学习+跨域查询（IROAM）* |
| **3. 动作 / 姿态生成与控制** | 7、44、45、51、30 | 生成的动作常缺乏物理连贯性或实时性；难以在语义层面精准控制。 | *频域层级一致性（Free‑T2M）*；*Flash‑Linear‑Attention + Motion‑ControlNet（Strong‑and‑Controllable Motion）*；*属性可编辑的 Diffusion AutoEncoder（Motion‑Diffusion‑AE）*；*音乐驱动的动画（MuseDance）*；*语言引导的对比学习（RefDense）* |
| **4. 医学/生命科学多模态融合与缺失模态补全** | 4、8、15、16、22、24、41、6 | 多模态（影像、信号、文本）不统一；标注成本高；公平性偏差显著。 | *多模态视觉特征学习（REMOTE）*；*把所有测量想象成图像并用 ViT 统一（ViTiMM）*；*Region‑level全栈代码预测（CodeBrain）*；*多帧上下文的外科工具关键点追踪（Video‑based Surgical Tracker）*；*热像关键点的迁移学习（Thermal‑TUG）*；*测试时点提示的自监督训练（VFSS‑Test‑time）*；*LoRA 微调 LLaMA 3.2 实现 ECG 图像解释*；*首次评估 EEG 抑郁检测公平性* |
| **5. 大规模 3D 点云 / 远程感知** | 9、28、31、35、42、48、39 | 点云稀疏、局部特征难捕获；跨域标注困难；缺少统一基准。 | *相对高程特征提升全局上下文（Ground‑Awareness）*；*空间‑光谱状态空间模型（HSRMamba）*；*空间‑频域融合 (SFIM) 处理 UDC 失真*；*真实 UDC 视频基准（UDC‑VIT）*；*扩散模型完成模拟‑实验点云映射（Unpaired Translation）*；*可逆展开网络对掩码+RGB 双域进行迭代优化（RUN）*；*系统性综述（Foundational Models for 3D Point Clouds）* |
| **6. 高效 Transformer / Diffusion 结构与可扩展性** | 18、19、20、38、31、45 | 计算/显存瓶颈限制高分辨率或大模型部署。 | *Mamba‑Transformer 结构混合（MatIR）*；*轻量化 Restormer 结构及频率损失（Efficient Transformer for Deblurring）*；*线性 Diffusion Transformer 规模化训练/剪枝（SANA‑1.5）*；*仅依赖 Diffusion L2 损失的可扩展图像 tokenizer（DiTo）*；*频域‑空间注意力融合（SFIM）*；*在频域中对齐低频/高频阶段（Free‑T2M）* |
| **7. 合成数据、模拟与弱标注** | 12、13、17、30、52 | 真实标注昂贵或不可得，导致模型泛化差。 | *基于随机几何模型生成微结构图像（Simulation of microstructures）*；*CAD‑Mesh + 贝叶斯滤波实现缺陷检测（Surface Defect Identification）*；*半合成 3D 裂缝数据 + RieszNet（Cracks in concrete）*；*多视图几何 Diffusion 直接像素‑深度生成（MVGD）* |
| **8. 任务特定的轻量化 / 知识蒸馏** | 33、25、46、21 | 部署资源受限，需压缩模型或实时检测。 | *ResEmoteNet 通过蒸馏得到 Mini‑ResEmoteNet*；*深度+RGB‑D 融合实现轻量多视角姿态估计（SimpleDepthPose）*；*实例负采样提升 Promptable 分割（INT）*；*实时室内导航目标检测算法对比（YOLO/SSD/Faster‑RCNN/Mask‑RCNN）* |

> **总体趋势**  
> 1. **“训练‑自由 + 迭代提示”** 正在成为跨模态任务的主流思路（MILS、Free‑T2M、CLEAR）。  
> 2. **安全/鲁棒性模型化正在从全局 ℓₚ 向局部/方向感知迁移**（Projected Displacement、MIS、SFIM）。  
> 3. **频域视角的再度崛起**，尤其在运动生成、图像去模糊、UDC 恢复中表现出显著优势。  
> 4. **统一视觉‑文本／视觉‑信号大模型的 Prompt‑Engineering** 被用于医学、航空、体育等高成本领域，降低“无代码”门槛。  
> 5. **大模型的可扩展与高效化**（SANA‑1.5、DiTo、MatIR）仍是硬件受限环境下的关键技术。  

---

## 二、代表性工作与细分对比  

### 1. 多模态大语言模型与 Prompt‑Engineering  

| 论文 | 核心贡献 | 关键技术 | 实验/数据集 | 亮点 |
|------|----------|----------|-------------|------|
| **[1] MILS** | 完全 **training‑free** 的多模态能力注入方式；在**零样本**图像、视频、音频字幕上创下 SOTA。 | 利用 LLM 的多步推理，在每一步产生候选输出→评分→反馈的**迭代循环**；梯度‑自由优化。 | 零样本 **image / video / audio captioning**、文本‑to‑image 生成改写、跨模态算术。 | 简单、可直接嫁接任意大型 LLM；提示重写实现风格迁移。 |
| **[23] OOD‑X Benchmarks** | 构建 **ImageNet‑X / ImageNet‑FS‑X / Wilds‑FS‑X** 三套更贴近真实分布的 OOD 基准。 | 大规模语义/协变量/真实世界 OOD 场景；使用 CLIP‑based 检测方法评估。 | 包含数十万张图像；对比多种最新 OOD 方法。 | 揭示 CLIP‑family 在真实 OOD 仍不稳定；提供更具挑战性的评测平台。 |
| **[29] CLEAR** | 通过 **进化计算 + LLM** 自动生成任务‑特定 **cue**，提升图像识别的准确率。 | 先用 LLM 生成领域表示 → 基因算法优化 cue 长度/内容 → 反馈到 LLM 提示。 | **建筑可持续性**图像数据集；对比专家手工提示，误差下降两位数数量级。 | 完全自动化提示工程，展示 LLM + 进化的协同潜力。 |
| **[32] MIS** | 为多图安全推理提供 **Multi‑Image Safety (MIS)** 数据集，加入 **Chain‑of‑Thought** 细粒度标注。 | 采用 **InternVL2.5‑8B** 在 MIS 上微调；在 5 项通用基准保持或提升性能。 | 评估 **Attack Success Rate (ASR)**、准确率提升 0.83%。 | 同时提升安全性和通用能力，提出**多图安全 CoT** 新范式。 |
| **[41] LoRA‑Fine‑Tuned LLaMA 3.2 for ECG** | 用 **LoRA** 高效微调 **LLaMA 3.2**，实现 ECG 图像解释的 **70+** 病理分类。 | 只更新除 `lm_head` 与 `embed_tokens` 外的少量参数；使用 **ECGInstruct**（1M 合成 ECG‑Q&A）进行指令微调。 | 在 **PTB‑XL**、MIMIC‑IV ECG 上对比 CNN，显著提升准确率。 | 展示大语言模型在医学影像**指令式**推理的可行性。 |

**共性**：均围绕 **prompt / cue** 的自动化或高效化展开，目标是 **降低多模态微调成本**、**提升安全/鲁棒性**。  

**差异**：  
- MILS 通过 **迭代评分反馈** 的优化循环，强调 **gradient‑free**；  
- CLEAR 侧重 **进化搜索** 与 **cue 长度**；  
- MIS 引入 **多图安全 CoT**，重点是 **视觉安全推理**；  
- OOD‑X 着眼于 **评测基准**，为模型安全提供检验平台；  
- LoRA‑ECG 聚焦 **参数高效微调** 与 **医学指令**。

---

### 2. 鲁棒性、威胁模型与安全微调  

| 论文 | 主要创新 | 评价范围 | 实验亮点 |
|------|
