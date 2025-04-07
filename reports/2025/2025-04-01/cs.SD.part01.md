# 2025-04-01 · cs.SD · Part 1/1

> 论文数：5 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑04‑01 cs.SD（音频、语音与多模态）研究动态报告**  

---

## Ⅰ. 当日热点方向概览  

| 方向 | 主要议题 | 代表性论文（本日） |
|------|----------|-------------------|
| **音频大模型（Audio LLM）评估与安全** | - 评估基准是否真正检验“听觉感知”。  <br> - 多语言/多口音对模型的攻击面。 | ① *Are you really listening?*  (RUListening)  <br>⑤ *Multilingual and Multi‑Accent Jailbreaking of Audio LLMs* |
| **多模态音乐生成** | - 如何把文本、图像、视频等信号与音频/乐谱协同生成音乐。 <br> - 数据对齐、评价体系的缺失。 | ④ *A Survey on Music Generation from Single‑Modal, Cross‑Modal, and Multi‑Modal Perspectives* |
| **音视频目标说话人提取（AV‑TSE）** | - 融合视觉线索进行说话人分离，克服仅靠局部声学特征的局限。 | ③ *C²AV‑TSE: Context and Confidence‑aware Audio Visual Target Speaker Extraction* |
| **可穿戴生物特征认证** | - 利用耳机采集骨传导咬合声，实现高安全性、低伪造率的身份验证。 | ② *User authentication on earable devices via bone‑conducted occlusion sounds* |

---

## Ⅱ. 代表性工作详细解读  

### 1. 音频大模型评估与安全  

#### 1.1 共同问题  

- **评估方法偏向语言推理**：在 Music‑QA 基准 MuchoMusic 上，纯文本 LLM（不接受音频输入）仍可取得 56.4% 的准确率，接近或超过多数 LALM（Large Audio Language Model）。  
- **噪声鲁棒性异常**：将真实音频换成随机高斯噪声，LALM 仍显著高于随机猜测，说明当前基准并未强制模型必须“听”。  
- **安全威胁的跨语言扩散**：音频 LLM 在多语言、多口音的环境下更易被对抗性音频攻击突破，实现“jailbreak”。  

#### 1.2 *Are you really listening? Boosting Perceptual Awareness in Music‑QA Benchmarks*  

- **核心贡献**  
  1. **RUListening 框架**：针对 Music‑QA 基准引入“感知强化”(Robust Understanding through Listening) 机制。  
  2. **Perceptual Index (PI)**：利用文本‑only LLM 的 **log‑probability 分布** 量化每道题目对音频感知的依赖程度；PI 越低，说明问题更倚重音频。  
  3. **合成干扰项生成**：基于 PI 自动构造高难度的 distractor（误导选项），确保答案的正确性只能通过正确解析音频得到。  

- **方法要点**  
  - 先对原始 MuchoMusic 问题计算 PI，筛除 PI 高（即依赖文本推理）的样本。  
  - 对剩余样本，利用 **音频合成模型**（如 AudioGen）生成与正确答案相似但不相同的音频片段，形成新 QA 对。  
  - 通过 **对比实验**：在过滤后的数据集上，纯文本 LLM 的准确率跌至接近随机（≈ 2%），而 LALM 仅在真正听到音频时表现提升；当音频被替换为噪声时，LALM 表现同样崩溃。  

- **实验规模**：在 MuchoMusic 完整数据集（≈ 12K 对）上生成约 6K 条高 PI 的感知题目，分别在 **ChatGPT‑4V**, **AudioLM‑2**, **MusicLM‑V** 等模型上评测。  

- **意义**：RUListening 为音频理解模型提供了 **感知层面的硬核基准**，推动社区从“能推理”转向“能听”。  

#### 1.3 *Multilingual and Multi‑Accent Jailbreaking of Audio LLMs*  

- **核心贡献**  
  1. 首个系统化的 **多语言/多口音音频 jailbreak 框架** —— **Multi‑AudioJail**。  
  2. **跨语言/跨口音对抗数据集**：含 12 种语言、30+ 口音的 **adversarial audio prompts**，每条均在 **reverberation、echo、whisper** 等声学扰动下进行微调。  
  3. **层级化评价流水线**：从 **音频质量评估 → 语义一致性检测 → jailbreak 成功率（JSR）** 三层递进，精准量化攻击效果。  

- **实验发现**  
  - 声学扰动与特定语言的 **音素结构** 交互，导致 JSR 提升最高 **+57.25%**（例：带回声的肯尼亚口音对 MERaLiON 模型）。  
  - **多模态 LLM**（如 **Flamingo‑Audio**, **GPT‑4V**) 的安全漏洞更明显：只要攻击者在任一模态（非英语音频）上成功，就能导致整个系统受控。  
  - 与 **纯文本攻击** 相比，**多语言音频攻击** 成功率提升 **3.1×**。  

- **防御启示**  
  - 需要在 **多语言声学特征层** 加入 **对抗训练** 与 **语言/口音鲁棒性检测**。  
  - 强化 **跨模态一致性校验**：音频输出必须与文本/视觉输入保持一致性，才能降低“最弱环节”被攻击的风险。  

- **后续工作计划**：作者计划公开完整数据集与评测代码，以推动 **跨模态安全基准** 的建立。  

#### 1.4 趋势点评  

- **感知导向评估正在兴起**：RUListening 的 PI 概念可能被迁移到 **语音识别、环境声音理解** 等其他音频任务。  
- **安全漏洞曝光与防御共生**：Multi‑AudioJail 暴露了跨语言、跨口音的攻击面，推动社区在 **对抗训练、鲁棒性检测** 上投入资源。  
- **多语言/多口音数据的重要性**：未来的 Audio LLM 必须在 **大规模多语言音频** 上进行预训练，否则将始终受到 “语言偏置” 的安全威胁。  

---

### 2. 多模态音乐生成  

#### 2.1 研究现状（综述）  

- **多模态** 指同时利用 **文本、图像、视频** 等 **非音频信号** 与 **MIDI/音频** 进行音乐创作。  
- 该综述 **从**（1）**模态表示**、（2）**跨模态对齐**、（3）**生成模型的使用方式** 三大维度系统化了已有工作。  

#### 2.2 关键技术点  

| 维度 | 主要方法/模型 | 代表案例 |
|------|--------------|----------|
| **模态表示** | - 文本 → **BERT/CLIP** 语义向量 <br>- 图像/视频 → **ViT、VideoMAE** <br>- 音乐 → **MIDI‑Transformer、MusicLM** | Text‑to‑Music (MusicLM), Image‑Conditioned Music (Image2Music) |
| **跨模态对齐** | - **Contrastive Learning**（如 CLIP‑style 对齐） <br>- **Cross‑Attention**（音频‑文本双向） <br>- **Joint Embedding Space**（统一的多模态向量） | **PopMAG**, **MMMusic** |
| **生成驱动** | - **Diffusion**（MusicDiffusion） <br>- **GAN**（MuseGAN） <br>- **Autoregressive**（MusicTransformer） | **AudioGen‑Music**, **AIVA** |

#### 2.3 数据集与评估  

- **公开数据**：**MAESTRO‑V2**, **Lakh MIDI**, **AudioSet‑Music**, **MusicCaps**（文本-音频对） 仍是规模较大的多模态资源。  
- **评估缺口**：缺乏统一的 **多模态一致性指标**（如跨模态 BLEU、音频‑文本对齐评分），导致不同论文难以直接对比。  

#### 2.4 未来挑战与展望  

1. **创意性与可控性平衡**：如何在 **保持艺术创意** 的同时，实现 **细粒度的用户控制**（如指定情绪、乐器、节奏）。  
2. **大规模跨模态对齐**：需要更高效的 **跨模态检索与对齐** 方法，尤其在 **长时序视频 → 音乐** 场景。  
3. **统一评价体系**：倡议 **多模态音乐生成基准（MMMusicBench）**，结合 **主观听感、客观音频特征、跨模态一致性** 三维度评分。  

---

### 3. 音视频目标说话人提取（AV‑TSE）  

#### 3.1 研究动机  

- 传统的 **单模态说话人分离**（如 **Deep Clustering**, **TasNet**）仅利用声学特征的局部时频信息，难以在 **长句子、噪声干扰** 的情况下保持一致的提取质量。  
- 人类在嘈杂环境中会利用 **视觉唇形、头部运动** 提供的 **全局上下文** 来推断缺失的语音信息，这一点在机器模型中尚未得到充分利用。  

#### 3.2 *C²AV‑TSE: Context and Confidence‑aware Audio Visual Target Speaker Extraction*  

- **模型‑无关训练策略——Mask‑And‑Recover (MAR)**  
  - 在任意 AV‑TSE **backbone**（如 **AV‑ConvTasNet**, **AV‑SepFormer**）的 **mask 估计模块** 前加入 **全局上下文掩码**，该掩码基于 **跨模态 attention**（音频 ↔ 视频）生成，捕捉长程依赖。  
  - **Recover** 步骤通过 **自监督重建**（预测被 mask 掉的时频块）强化模型对“缺失信息”的恢复能力。  

- **细粒度置信度评分（Fine‑grained Confidence Score, FCS）**  
  - 对每个短时帧预测一个 **置信度**（0–1），基于 **残差能量** 与 **视觉对齐度** 计算。  
  - 置信度低的帧会在 **后续迭代** 中获得更大的 **loss 权重**，从而让模型在弱质段落上投入更多学习资源。  

- **实验设计**  
  - **六种主流 AV‑TSE backbone**：AV‑ConvTasNet, AV‑SepFormer, AV‑TCN, AV‑DPRNN, AV‑MaskNet, AV‑AttnMask。  
  - 数据集：**VoxCeleb2‑AV**（约 1M 对齐的音视频片段），加入 **背景噪声**、**多人交叉说话** 场景。  
  - 指标：SI‑SDR、SI‑SAR、PESQ、V-Acc（视觉对齐准确率）。  

- **结果**  
  - MAR + FCS 在 **所有 backbone** 上平均提升 **SI‑SDR +1.8 dB**，尤其在 **长句子 (>5 s)** 与 **强噪声 (SNR < 0 dB)** 场景提升更明显。  
  - **低置信度片段** 的 **SI‑SDR** 提升最高 **+3.5 dB**，证明 FCS 有效引导模型关注薄弱环节。  

#### 3.3 趋势解读  

- **模型‑无关的训练技巧**（如 MAR）正在成为提升 AV‑TSE 成熟度的关键，意味着未来的 **工具箱式框架** 能够让研究者快速在自己已有模型上叠加上下文/置信度模块。  
- **细粒度质量评估**（FCS）为 **端到端可解释性** 提供了可能：系统可在实时语音会议中标记“可靠度低”的发言段落，提示用户进行手动校正或重新录音。  

---

### 4. 可穿戴生物特征认证  

#### 4.1 研究背景  

- 移动设备的 **生物认证**（指纹、声纹、人脸）已普遍，但 **易受复制、伪造**（如高质量指纹复制、语音合成）攻击。  
- **骨传导咬合声**（bone‑conducted occlusion sound）是一种隐藏在耳道内、难以被外部设备捕获的生理信号。  

#### 4.2 *User authentication on earable devices via bone‑conducted occlusion sounds*  

- **系统概览 – TeethPass+**  
  1. **硬件**：普通蓝牙耳机（Earbuds）内置微型 **骨传导麦克风**，捕获咬合时的声波。  
  2. **事件检测**：基于 **谱方差**（Spectral Variance）设计的实时检测器，能够在连续佩戴状态下自动捕获咬合瞬间。  
  3. **时频特征提取**：对检测到的信号进行 **短时傅里叶变换（STFT）** 与 **小波包分解**，提取四类特征：  
     - **牙齿结构特征**（频谱峰值对应牙齿硬度）  
     - **骨骼结构特征**（低频共振模式）  
     - **咬合位置特征**（不同牙列位置产生的相位差）  
     - **咬合声波形特征**（瞬时能量、持续时间）  
  4. **模板构建**：使用 **Triplet 网络**（Anchor‑Positive‑Negative）进行端到端学习，得到 **用户专属的高维向量模板**。  

- **实验规模与结果**  
  - **参与人数**：53 名志愿者（年龄 18‑45，男女比例约 1：1）。  
  - **环境**：安静实验室、嘈杂咖啡馆、行走路况三种真实使用场景。  
  - **认证准确率**：整体 **98.6%**（误拒率 1.4%），在噪声环境下仍保持 **≥97.2%**。  
  - **抗伪造能力**：针对 **录音回放、合成声波** 的 1000 次攻击，成功率仅 **0.3%**（即 **99.7%** 的攻击被拒绝）。  

- **创新点**  
  - 首次将 **骨传导咬合声** 作为 **多因素生物特征**（结构+动态）进行身份认证。  
  - 通过 **Triplet loss** 结合 **多模态特征**（频域+时域）实现高区分度模板。  

#### 4.3 应用前景与挑战  

- **可穿戴生态**：与现有 **耳机、真无线耳塞（
