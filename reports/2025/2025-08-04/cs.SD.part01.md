# 2025-08-04 · cs.SD · Part 1/1

> 论文数：11 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑08‑04 cs.SD（语音与音频）每日研究动态报告**  
（共 11 篇论文，全文来源于摘要，未作虚构或推断）

---

## Ⅰ. 当日热点方向概览

| 热点方向 | 主要技术趋势 | 代表性任务 | 关键创新点 |
|---|---|---|---|
| **音频深度伪造（Deepfake）检测、定位与来源归属** | ‑ 多模态（音‑视）特征融合 <br>‑ 层次化边界建模 <br>‑ 注意力增强的自动编码器 <br>‑ 开放集合（open‑set）判别 | 深度伪造片段定位（[1]）<br>深度伪造来源/模型归属（[9]） | Hierarchical Boundary Modeling (HBMNet)、Layered Architecture for Voice Attribution (LAVA) |
| **扩散模型在音频生成/增强中的应用** | ‑ 用扩散模型作为强先验 <br>‑ 后验采样 + 多通道一致性约束 <br>‑ 推理时尺度扩展（多轨迹搜索） | 多通道盲去混响（[2]）<br>音频超分辨率（[7]） | USD‑DPS、Inference‑time scaling + verifier‑guided搜索 |
| **音频大语言模型（Audio‑LLM）安全** | ‑ 隐蔽声学触发器 <br>‑ 基于噪声/语速等细粒度特征的后门 | ALLM 后门攻击（[3]） | Hidden in the Noise (HIN) 框架、AudioSafe 基准 |
| **基于大模型的语音质量（Speech Quality）评估** | ‑ 利用 Whisper/ASR 编码器特征 <br>‑ 无参考（非侵入式）预测 | 语音质量预测（[4]） | WhiSQA 通过 Whisper 编码特征实现更高 MOS 相关性 |
| **语音健康诊断** | ‑ 轻量化特征（openSMILE、x‑vector） <br>‑ 自监督咳嗽特征学习 <br>‑ 不确定性驱动的图分割 | COPD 远程筛查（[6]）<br>咳嗽诊断特征学习（[11]）<br>语言障碍（口吃）分割（[5]） | StutterCut 的不确定性引导归一化切割、CoughViT 的自监督 Vision Transformer |
| **语音情感识别（SER）** | ‑ 大规模复现实验 <br>‑ 关注模型规模与性能关系 | SER 15 年进展评估（[8]） | 证实 transformer 之后收益趋于平缓 |
| **设备导向语音检测（DDSD）** | ‑ 自适应知识蒸馏 <br>‑ 任务适配器 | DDSD 的二分类（语音助理唤醒） | Adaptive KD 用大模型声学编码器做教师、冻结并加适配器的学生网络 |

> **整体趋势**：  
> 1. **多模态与层次化建模**在深度伪造定位和来源归属中显著提升定位精度与召回率。  
> 2. **扩散模型**从生成任务延伸到逆向任务（去混响）与质量提升（超分），并通过后验采样、推理时多轨迹搜索等手段突破传统采样步数的瓶颈。  
> 3. **安全风险**已从文本/视觉扩展到音频 LLM，声学后门利用极细微的噪声模式即可实现高成功率，提示防御需要关注更低层次的声学特征。  
> 4. **自监督预训练（Whisper、Vision Transformer）**与 **大模型特征迁移** 正成为非侵入式评估、健康诊断、口吃检测等任务的通用特征提取器。  
> 5. **模型规模提升的收益出现饱和**（SER 研究），提示未来研究更应聚焦于数据多样性、跨模态融合与任务特定的评估指标。

---

## Ⅱ. 代表性工作细分

### 1. 音频深度伪造（Deepfake）系列

#### 共同点
- **目标**：不仅检测伪造，更要定位伪造片段或追溯其生成模型。  
- **核心思路**：利用 **音‑视多模态特征** 或 **注意力增强的潜在表征**，在时间或频率维度上捕获细粒度差异。  
- **评估数据**：均在公开的 **ASVspoof、FakeOrReal、CodecFake** 等基准上验证，强调跨数据集的鲁棒性。

#### (1) *Localizing Audio-Visual Deepfakes via Hierarchical Boundary Modeling*  
- **模型结构**：**HBMNet** 包含三大模块  
  1. **Audio‑Visual Feature Encoder**：分别对音频、视频帧进行专属编码，再融合得到区分度高的帧级表示。  
  2. **Coarse Proposal Generator**：产生候选的时间边界（粗定位）。  
  3. **Fine‑grained Probabilities Generator**：利用 **双向边界‑内容概率** 对候选进行精细化，体现“前后边界相互约束”。  
- **创新点**：  
  - **多尺度时间线索** 与 **双向关系** 在定位任务中互补，显著提升 **precision**（编码‑融合）和 **recall**（帧级监督）。  
  - 通过 **层次化** 方式将粗提案与细概率解耦，便于在更多训练数据上扩展。  
- **实验结论**：相较于 **BA‑TFD** 与 **UMMAFormer**，在多个公开数据集上实现 **显著提升**（具体数值在原文），且随训练数据增大表现仍可提升。

#### (2) *Towards Reliable Audio Deepfake Attribution and Model Recognition: A Multi-Level Autoencoder-Based Framework*  
- **框架**：**LAVA**（Layered Architecture for Voice Attribution）  
  - 训练 **卷积自动编码器**（仅使用假音频）提取 **attention‑enhanced latent** 表征。  
  - 两个 **专用分类头**：  
    - **ADA**（Audio Deepfake Attribution）负责识别生成技术（如 TTS、VC、GAN）。  
    - **ADMR**（Audio Deepfake Model Recognition）进一步辨别具体生成模型实例（六类）。  
  - **开放集合** 通过 **置信度阈值** 实现拒绝机制，提升对未知攻击的稳健性。  
- **实验表现**：在 **ASVspoof2021、FakeOrReal、CodecFake** 上 **ADA** F1 > 95%，**ADMR** macro‑F1 = 96.31%。在 **ASVspoof2019 LA** 未见攻击上仍维持高鲁棒性。  
- **贡献**：首次在公开基准上系统评估 **深度伪造归属** 与 **模型识别**，并提供 **开源代码**，为后续防御与溯源研究设立基准。

#### 对比与亮点
- **HBMNet** 聚焦 **时序定位**（何时被篡改），**LAVA** 则聚焦 **来源辨识**（谁造的），两者互补。  
- **HBMNet** 采用 **音‑视融合**，适用于视频内容的深伪造；**LAVA** 纯音频管线，针对更广泛的语音生成模型。  
- **HBMNet** 通过 **多尺度‑双向** 边界建模提升细粒度定位的准确性；**LAVA** 通过 **attention‑enhanced latent** 与 **开放集合阈值** 实现对未知伪造的检测鲁棒性。

---

### 2. 扩散模型在音频任务中的创新应用

#### 共同点
- **使用扩散模型** 作为 **强先验**（干净语音、频谱等），并通过 **后验采样** 或 **多轨迹搜索** 进行任务驱动的逆向推断。  
- **跨模态约束**（多通道混响一致性）或 **任务专属验证器**（超分辨率）在采样阶段提供 **导向信号**，显著提升质量或收敛速度。

#### (1) *Unsupervised Multi-channel Speech Dereverberation via Diffusion*  
- **方法**：**USD‑DPS**（Unsupervised Speech Dereverberation via Diffusion Posterior Sampling）  
  - **无条件干净语音扩散模型** 预训练得到 **强先验**。  
  - 在每一步采样时 **估计所有麦克风通道的房间冲激响应（RIR）**，并利用 **多通道混响一致性约束** 引导扩散。  
  - **RIR 估计**：参考通道通过 **子带 RIR 信号模型 + Adam 优化** 获得；非参考通道利用 **前向卷积预测（FCP）** 解析求解。  
- **优势**：在 **采样效率** 与 **RIR 先验建模** 之间找到平衡，超越现有 **无监督去混响** 方法。  
- **资源**：提供在线演示（https://usddps.github.io/USDDPS_demo/）。

#### (2) *Inference-time Scaling for Diffusion-based Audio Super-resolution*  
- **思路转变**：不单纯增加 **采样步数**，而是在采样过程中 **并行探索多条解轨迹**，并使用 **task‑specific verifiers** 对每条轨迹进行质量评估。  
- **实现**：两类搜索算法  
  - **随机搜索**（Random Search）  
  - **零阶搜索**（Zero‑order Search）  
- **验证器**：针对不同音频类型（语音、音乐、音效）和目标频率范围设计，能够量化 **美学、说话人相似度、WER、光谱距离** 等指标。  
- **实验结果**：在 **4 kHz→24 kHz** 语音超分实验中，提升 **美学 9.70%**、**说话人相似度 5.88%**、**WER 下降 15.20%**、**光谱距离下降 46.98%**。  
- **意义**：展示 **推理时尺度扩展** 能在保持合理计算成本的同时，突破传统采样噪声的质量上限。

#### 对比与亮点
- **USD‑DPS** 侧重 **多通道物理约束**（RIR）与 **无监督** 训练，适用于真实房间录音的去混响。  
- **Inference‑time Scaling** 聚焦 **生成质量提升**，通过 **后验搜索 + 验证器** 把“采样多样性”转化为 **可度量的音质提升**。  
- 两者均证明 **扩散模型的灵活性**：既可作为 **先验**（去混响），也可通过 **后采样控制** 实现 **高保真重建**（超分）。

---

### 3. 音频大语言模型（Audio‑LLM）安全风险

#### (1) *Hidden in the Noise: Unveiling Backdoors in Audio LLMs Alignment through Latent Acoustic Pattern Triggers*  
- **研究动机**：ALLM（Audio Large Language Model）在语音理解、对话等场景快速发展，但其 **安全性** 尚未系统评估。  
- **攻击框架**：**HIN**（Hidden in the Noise）  
  - 对原始波形施加 **微小声学改动**（如时间动力学变化、特定频谱噪声注入），形成 **潜在声学触发器**。  
  - 这些模式在 ALLM 的 **声学特征编码器** 中被捕捉，从而在模型推理时触发预设后门行为。  
- **评估基准**：**AudioSafe**，覆盖 **9 种风险类型**，并在 **3 个公开安全数据集** 上做对比。  
- **实验发现**：  
  1. 环境噪声、语速变化等自然音频特征可实现 **>90%** 的攻击成功率。  
  2. 对不同声学特征的敏感度差异显著——**音量** 触发几乎无效。  
  3. 中毒样本对训练损失曲线影响微弱，表明攻击 **高度隐蔽**。  
- **启示**：防御机制必须关注 **细粒度声学模式**，而非仅检测异常音量或明显噪声。

---

### 4. 基于大模型的非侵入式语音质量预测

#### (1) *WhiSQA: Non-Intrusive Speech Quality Prediction Using Whisper Encoder Features*  
- **背景**：传统 **SQ（Speech Quality）** 评估依赖 **主观 MOS**，需要参考信号或人工标注，成本高。  
- **核心思路**：利用 **Whisper**（大规模自监督 ASR）编码器输出的 **帧级特征** 作为 **SQ 预测器** 的输入。  
- **实现细节**：  
  - 构建 **神经网络回归头**，直接映射 Whisper 特征到 MOS 预测。  
  - 使用 **大规模带 MOS 标注的训练集**（如 DNS‑MOS、NISQA）进行端到端学习。  
- **实验优势**：  
  - 在 **所有 NISQA 测试集** 上与现有方法相比 **相关系数更高**。  
  - 与 **DNS‑MOS** 相比，**域适应能力显著提升**（对不同语言/噪声场景的鲁棒性更好）。  
- **实际价值**：可在 **语音增强、通信系统** 中嵌入，实时评估输出语音质量而无需参考信号。

---

### 5. 语音健康诊断与障碍检测

| 论文 | 任务 | 数据集 | 方法亮点 | 主要结果 |
|---|---|---|---|---|
| **Detecting COPD Through Speech Analysis** | COPD 远程筛查 | 丹麦 96 人（阅读、咳嗽、持续元音） | - openSMILE 手工特征 <br> - 学习型 x‑vector 语音嵌入 <br> - Logistic Regression + XGBoost 等基线 | openSMILE + LR 达 **67%** 分类准确率；证明语音可作非侵入式筛查的可行性 |
| **CoughViT** | 咳嗽音频表征学习 | 3 大咳嗽分类任务（包括 COVID‑19 之外） | - **自监督 Masked Data Modeling** <br> - **Vision Transformer** 处理 1‑D 音频谱图 <br> - 预训练后微调 | 在下游咳嗽分类任务上 **匹配或超越** 现有监督预训练模型，提升小样本任务性能 |
| **StutterCut** | 口吃（Dysfluency）分段 | 扩展自 **FluencyBank**（加入帧级标签） | - **图切分（
