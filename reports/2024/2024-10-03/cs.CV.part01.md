# 2024-10-03 · cs.CV · Part 1/1

> 论文数：65 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑10‑03 cs.CV 当日研究动态报告**  
（共 65 篇论文，全文基于摘要，所有专有名词、模型、数据集均保留原英文）

---

## 一、热点方向概览

| 方向 | 涉及论文（篇） | 关键技术/概念 | 研究动机 |
|------|----------------|--------------|----------|
| 1. **大模型与自监督/预训练的跨模态扩展** | 1、2、7、10、12、18、22、24、26、28、31、32、41、46、47、51、55、58、62、64 | Large‑scale video encoders、ViT、Transformer、Mamba、Flow Matching、Plug‑and‑Play、LoFF‑TA、Contrastive Learning、LLM‑Driven Prompting、Dynamic Sparse Training | ① 挖掘已有大模型在无需或少量标注的场景下的表示能力；② 将视觉大模型与语言大模型深度耦合，以实现零样本/少样本推理；③ 探索高效训练/推理方案降低计算成本。 |
| 2. **生成式模型的可控与安全** | 4、9、29、44、45、53、54、56、63、65 | Diffusion Inversion、DDPM、ControlAR、SteerDiff、FakeShield、GI‑GS、Flash‑Splat、FineXtract、Articulate‑Anything | ① 在生成过程中加入空间/语义控制（prompt、grid、control tokens）；② 通过后置过滤或模型内部约束提升安全性、可解释性；③ 研究模型泄漏与版权风险。 |
| 3. **医学影像专用模型与可解释/安全** | 5、6、13、19、21、30、34、40、60、68 | SAM、EfficientSAM、Hard Negative Mining、Self‑Explainable AI、Mamba、CT‑ARR、Distance‑Metric实现、CTC·IFD、Metric‑Depth‑RSA | ① 在高分辨率 Whole‑Slide Image、CT、内镜等大尺度医学图像上实现精准分割、分类；② 引入自解释或可解释机制提升临床可信度；③ 关注评价指标实现细节、跨域适配。 |
| 4. **3D 点云、几何与场景感知** | 8、15、20、23、25、33、35、38、41、42、48、49、57、71 | Key‑Grid、ProtoSeg、LoGDesc、SuperGS、GI‑GS、Curvature‑Diversity Domain Alignment、Unbalanced OT Completion、Flash‑Splat、Spatial‑Temporal Multi‑Cuts、Learning‑from‑Predictions | ① 强化点云关键点、实例分割、配准、语义分割的精度与实时性；② 将 3D 采集与语义推断联合（Joint Acquisition）；③ 引入语言或几何先验提升跨域鲁棒性。 |
| 5. **鲁棒性、对抗与后门防御** | 3、9、24、45、53、54、58、62 | BadCM、SCA、SynCo、SteerDiff、FakeShield、Hallucination Mitigation、Dynamic Sparse Training | ① 通过隐形触发、合成硬负样本提升攻击隐蔽性或防御效果；② 利用语言模型提供语义约束；③ 发现稀疏训练在鲁棒性上意外优于密集训练。 |
| 6. **低资源/少样本学习与数据合成** | 1、2、11、14、16、18、22、28、31、32、36、39、46、50、55 | Synthetic Videos、HATFormer、SpikeSlicer、EfficientNet+CBAM、Diffusion‑Based Few‑Shot、Pseudo‑Stereo、LOFF‑TA、Improved TV、GI‑GS、LLaVA‑Critic、Caption Hybrid、Vinoground | ① 通过合成数据、迁移学习、跨模态特征共享在资源受限环境取得突破；② 关注“训练‑free”或“仅少量真实样本”方案的有效性。 |

> **整体趋势**：  
> - **跨模态大模型** 正在从“单模态特征提取”转向“统一语言/视觉表示”，大模型的零样本、少样本能力成为核心竞争力。  
> - **可控生成** 与 **安全防护** 并行发展：从控制提示（ControlAR、Dynamic Prompt）到伦理过滤（SteerDiff、FakeShield），并对模型泄漏进行系统性分析（FineXtract）。  
> - **医学影像** 与 **3D 场景感知** 正在借助 **自监督、对比学习、离线特征缓存** 等手段突破标注瓶颈。  
> - **效率‑鲁棒双赢**：轻量化网络（LMIINet、PixelShuffler）、稀疏训练、离线特征缓存（LOFF‑TA）等方案在保持或提升精度的同时显著降低算力消耗。  

---

## 二、代表性工作细分

### 1. 大模型与跨模态学习

| 编号 | 标题 | 任务场景 | 方法亮点 | 实验与数据 |
|------|------|----------|----------|-------------|
| **1** | *An Evaluation of Large Pre‑Trained Models for Gesture Recognition using Synthetic Videos* | 手势识别（视频） | 采用多种最新 video encoder 直接提取特征，用 k‑NN 在仅合成视频上进行 **training‑free** 分类；对比 zero‑shot 文本分类。 | RoCoG‑v2 数据集。发现 **仅合成视频** 的特征分布与真实视频差距显著，fine‑tuned video backbone 仍是 k‑NN 最佳特征源。 |
| **2** | *HATFormer: Historic Handwritten Arabic Text Recognition with Transformers* | 历史手写阿拉伯文 OCR | 在英文 HTR 基础上构建 **ViT‑+‑Transformer 编码‑解码**，加入专门的 Arabic 图像预处理、tokenizer，针对低资源数据进行 **迁移学习**。 | 在公开最大历史阿拉伯手写数据集上 CER 8.6%（提升 51%），非历史私有数据集 4.2%。 |
| **7** | *Efficient Semantic Segmentation via Lightweight Multiple‑Information Interaction Network* | 实时语义分割（Cityscapes、CamVid） | **LFIB** 融合 CNN 局部建模与 Transformer 全局依赖，参数仅 0.72 M，FLOPs 11.74 G，采用 **系数学习** 优化特征交互。 | 100 FPS 达 72.0 % mIoU，160 FPS 达 69.94 % mIoU。 |
| **10** | *Visual Prompting in LLMs for Enhancing Emotion Recognition* | VLLM 零样本情感识别 | **Set‑of‑Vision (SoV)** 用 **bounding box / facial landmarks** 作为空间视觉提示，使 LLM 能够定位情感目标，提高 **面部计数** 与 **情感分类**。 | 在多种商业/开源 VLLM 上评测，显著提升零样本准确率。 |
| **46** | *LLaVA‑Critic: Learning to Evaluate Multimodal Models* | 多模态模型自评估 | 采用 **LLM+Vision** 双模态指令微调生成的 **Critic‑Instruction** 数据集进行训练，可做 **LMM‑as‑Judge** 与 **Preference Learning**。 | 在多项多模态评测基准上匹配或超越 GPT‑4‑style 评估器。 |
| **47** | *LLaVA‑Video: Video Instruction Tuning With Synthetic Data* | 视频大模型（VLM） | 构建 **LLaVA‑Video‑178K** 合成视频指令数据（描述、开放式 QA、选择题），结合已有视觉指令微调，形成首批 **视频 LLM**。 | 在多项视频理解基准取得 **SOTA** 表现。 |
| **51** | *Contrastive Localized Language‑Image Pre‑Training* (CLOC) | 区域级 CLIP | 引入 **region‑text 对比损失** 与 **promptable embeddings**；大规模 **region‑text 伪标签** 自动生成，提升 **细粒度检索、定位** 能力。 | 在大规模区域检索任务上显著优于原始 CLIP，亦可直接替换 CLIP 改进 MLLM。 |
| **55** | *Vinoground: Scrutinizing LMMs over Dense Temporal Reasoning with Short Videos* | 短视频时间推理 | 350 组 3‑图 triplet（premise‑hypothesis‑explanation）覆盖 **物理、功能、逻辑、情感、文化、社会** 6 类推理；对 GPT‑4o、开源 LMM 进行系统评估。 | 结果显示即使是 GPT‑4o 也仅 ~50 % 正确率，显著低于人类 ~90 %。 |
| **58** | *AirLetters: An Open Video Dataset of Characters Drawn in the Air* | 空中手写字符视频识别 | 大规模真实手势视频，要求 **长时序、姿态、运动模式** 的细粒度捕获；对现有视频模型（TimeSformer、ViViT、MViT）进行基准。 | 所有模型均远低于人类水平，凸显 **动作/时序建模** 的瓶颈。 |

#### 共同点与差异

- **共同点**：均利用大模型的 **跨模态对齐能力**（视觉‑语言）或 **自监督特征**；大多依赖 **大规模合成或伪标签** 来弥补标注缺口；评估强调 **零/少样本** 能力。
- **差异**：  
  - **任务差异**：从手势、文字 OCR、情感、视频理解到区域定位、评价生成的全链路覆盖。  
  - **方法差异**：有的侧重 **prompt‑engineering**（SoV、ControlAR），有的通过 **对比学习 + 区域标签**（CLOC），有的通过 **LLM‑driven 数据合成**（LLaVA‑Video、Vinoground）。  
  - **创新点**：BadCM（跨模态后门框架）在攻击层面；CLOC 在 CLIP 区域化；LLaVA‑Critic 首次提供 **开放式多模态评估模型**；AirLetters 定义了全新 **动作‑时序** 基准。

---

### 2. 生成式模型的可控与安全

| 编号 | 标题 | 目标 | 核心技术 |
|------|------|------|----------|
| **4** | *Remember and Recall: Associative‑Memory‑based Trajectory Prediction* | 轨迹预测（自动驾驶） | **Fragmented‑Memory** 将连续轨迹离散化为记忆片段；使用 **语言模型** 学习关联规则，实现高效记忆检索。 |
| **9** | *SCA: Improve Semantic Consistent in Unrestricted Adversarial Attacks via DDPM Inversion* | 无约束对抗攻击 | 结合 **DDPM 逆向映射** + **Multimodal LLM 引导** 生成 **Edit‑friendly noise**，使用 **DPM Solver++** 加速；首次提出 **Semantic‑Consistent Adversarial Examples (SCAE)**。 |
| **29** | *Event‑Customized Image Generation* (FreeEvent) | 事件层面图像定制 | 在 Diffusion 生成图像时加入 **Entity‑Switching** 与 **Event‑Transferring** 两条路径，实现 **实体替换 + 事件迁移**；提供 **SWiG‑Event、Real‑Event** 两大评测。 |
| **44** | *ControlAR: Controllable Image Generation with Autoregressive Models* | AR 模型空间控制 | 设计 **轻量控制编码器** 把边缘、深度、分割等空间提示映射为 **控制 token**；采用 **条件解码** 替代前置填充，提高控制精度并实现 **任意分辨率** 输出。 |
| **45** | *SteerDiff: Steering towards Safe Text‑to‑Image Diffusion Models* | 文本‑图像安全过滤 | **SteerDiff** 作为 **Adaptor** 插入 diffusion 前置，利用 **文本嵌入的概念消除** 引导模型远
