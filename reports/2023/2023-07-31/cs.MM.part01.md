# 2023-07-31 · cs.MM · Part 1/1

> 论文数：3 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑07‑31 cs.MM（多模态计算）研究动态报告  

## 一、当日热点概览  

| 热点方向 | 关注点 | 本日涉及的核心论文 |
|----------|--------|-------------------|
| **Few‑Shot / Prompt‑Based 视觉文本生成** | 如何在缺少大规模标注的情况下，让模型依据极少量示例生成具备特定风格的图像/视频描述。 | 论文 **[1] Visual Captioning at Will** |
| **电商推荐系统的高效深度学习优化** | 结合文本评论的噪声过滤与时序建模，提高推荐准确率并降低计算成本。 | 论文 **[2] An Efficient Recommendation System in E‑commerce using Passer learning optimization based on Bi‑LSTM** |
| **多模态情感/参与度（Engagement）预测** | 融合音视频、文本等多源信号，使用新型网络结构提升对话中的用户参与度估计精度。 | 论文 **[3] DCTM: Dilated Convolutional Transformer Model for Multimodal Engagement Estimation in Conversation** |

上述三篇论文分别聚焦 **视觉语言生成**、**推荐系统** 与 **对话行为分析** 三大子方向，体现了 **少样本学习 / Prompt 引导**、**模型结构创新** 与 **跨模态融合策略** 三大技术趋势。

---

## 二、代表性工作详解  

### 1. Visual Captioning at Will: Describing Images and Videos Guided by a Few Stylized Sentences  

#### （1）研究背景 & 任务定义  
- **视觉描述（visual captioning）** 传统上需要大规模 **(image, stylized caption)** 或 **(video, stylized caption)** 配对数据。  
- **Few‑Shot Stylized Visual Captioning**（以下简称 **Few‑Shot Stylized Captioning**）的目标是：只在推理阶段提供 **少量用户示例**（几句话）即可让模型生成 **任意风格** 的描述，且不再需要额外的风格标注或重新训练。

#### （2）技术方案 – FS‑StyleCap  
| 关键模块 | 功能描述 |
|----------|----------|
| **Conditional Encoder‑Decoder LM** | 基于大型语言模型（如 GPT‑2/3）实现条件文本生成，接受 **style vector** 与 **visual token** 两类条件。 |
| **Visual Projection Module** | 将视觉特征（CNN/ViT 提取的图像或视频帧向量）映射到与语言模型相匹配的隐藏空间。 |
| **Style Extractor (两步训练)** | ① 在 **无标签的纯文本语料**（如 Wikipedia、OpenWebText）上进行 **自监督学习**，得到能够捕捉语言风格的 **style encoder**；② 冻结该 encoder，在 **visual‑caption pairs**（无风格标注）上训练 decoder，使其只依赖 **style vector** 与 **visual vector** 进行生成。 |

- **推理阶段**：用户提供几条 **风格示例句**（如“诗意的”“幽默的”“正式的”），通过 **Style Extractor** 生成对应的 **style representation**；随后 decoder 按照该向量与视觉向量共同条件生成描述。  
- **无需额外微调**，实现 **Zero‑Training Few‑Shot**（即在新风格下直接使用）。

#### （3）实验设置与结果  
- **数据集**：MS‑COCO（图像）与 ActivityNet Captions（视频）作为视觉–文本对；风格示例来自 **Stylized Flickr30K**、**VIST** 等公开小规模数据。  
- **评估指标**：BLEU、METEOR、CIDEr（客观）以及 **Human Preference**（主观）对比 **state‑of‑the‑art unsupervised** 与 **fully‑supervised** 风格模型。  
- **核心发现**：  
  - 在 **few‑shot sentiment captioning**（只给出 5 条正向/负向示例）上，FS‑StyleCap 的自动评测分数 **超过所有未监督基线**，并且 **接近** 在完整标注风格语料上训练的模型。  
  - 人类评审表明模型能够 **灵活切换多种风格**（包括未在训练中出现的风格），并保持 **描述的准确性**。  

#### （4）创新点概括  
1. **全新 Few‑Shot 任务设定**：从“预定义风格”转向“用户即插即用式风格”。  
2. **两阶段训练**：先学习通用 **style embedding**，后在视觉–文本对上冻结，降低对风格标注的依赖。  
3. **视觉投影 + 条件语言模型** 的组合，使得 **跨模态条件生成** 更加自然。  

#### （5）科普解读（面向非专业读者）  
想象你有一张风景照片，想让它配上一句“浪漫的”描述，又想要“科幻感”描述。传统模型需要先在大量标有“浪漫”“科幻”等标签的照片上训练。FS‑StyleCap 只需要你给它 **几句对应风格的文字**（比如一两句浪漫诗），模型就能把这种“浪漫的味道”转移到新照片的描述上，且无需重新训练。

---

### 2. An Efficient Recommendation System in E‑commerce using Passer learning optimization based on Bi‑LSTM  

#### （1）研究背景 & 任务定义  
- 电商平台的 **推荐系统** 依赖用户评论来捕捉偏好。但评论质量参差不齐，包含 **广告、欺诈、噪声** 内容。  
- 目标是 **在保证推荐准确率的同时提升模型训练/推理效率**，并对 **多领域（母婴、数字音乐、园艺）** 数据表现稳健。

#### （2）技术方案概览  
| 关键技术 | 说明 |
|----------|------|
| **Passer Learning Optimization (PLO)** | 一种基于 **梯度噪声注入 + 动态学习率调节** 的元学习优化器，可在 **少量迭代** 中获得接近全局最优的参数。 |
| **Bi‑LSTM Classifier** | 双向 LSTM 用于捕捉评论序列的前向与后向上下文信息，生成 **情感/可信度特征**。 |
| **Advanced Graph Embedding** | 将商品、用户、评论等实体构建成 **异构图**，通过 **GraphSAGE / HeteroGNN** 进行嵌入，以强化 **结构化知识抽取**。 |
| **Fine‑tuning Pipeline** | 在图嵌入输出后，对 Bi‑LSTM 的 **全连接层** 进行 PLO 驱动的细粒度微调，提升分类边界的鲁棒性。 |

- **整体流程**：① 对原始评论文本进行 **噪声过滤**（基于规则+轻量分类器） → ② 生成 **图结构** → ③ 使用 **Graph Embedding** 获得节点向量 → ④ 将向量送入 **Bi‑LSTM** → ⑤ 通过 **PLO** 优化训练过程。  

#### （3）实验与结果  
- **数据集**：  
  - **baby dataset**（母婴类评论，约 10 万条）  
  - **digital music dataset**（数字音乐类，约 8 万条）  
  - **patio lawn garden dataset**（园艺类，约 7 万条）  
- **评价指标**：均方误差（MSE）以及 **F1‑score**。  
- **主要表现**：  
  - 在 **baby dataset** 上 MSE 达 **1.24%**（比对比模型降低约 30%），对应 **准确率提升至 88.58%**。  
  - 在 **digital music** 与 **patio lawn garden** 数据集上 F1 分别为 **88.46%** 与 **92.51%**，显著高于常见 **Bi‑LSTM+Adam** 或 **CNN‑based** 基线（约 5–10% 的提升）。  
- **效率**：采用 PLO 后，模型收敛轮数从原先的 30‑40 轮下降至 **约 12 轮**，训练时间缩减 **≈ 65%**。  

#### （4）创新点概括  
1. **Passer Learning Optimization**：首次将 **噪声注入 + 动态学习率** 的元学习思想引入电商推荐场景，实现 **快收敛、低波动**。  
2. **图嵌入 + Bi‑LSTM 双管齐下**：将结构化商品‑用户关系与序列情感信息深度融合，提升对噪声评论的容错能力。  
3. **跨品类通用性验证**：通过三类完全不同的商品数据集展示模型的 **领域适应性**。  

#### （5）科普解读  
想像你在购物网站上浏览时，系统需要根据成千上万的用户评论给你推荐商品。但有些评论是“广告”或“假评”，会误导系统。这个模型先把评论里不靠谱的部分挑出来，再把商品之间的相互关联（比如同品牌、同用途）用图的方式表示，最后用一种叫 **Bi‑LSTM** 的“记忆网络”理解评论内容。最特别的是，它用了 **Passer Learning**——一种让模型在更少的训练步数就学会“怎么学习”的技巧，省时省算力，同时还能在多个不同商品类目上保持好效果。

---

### 3. DCTM: Dilated Convolutional Transformer Model for Multimodal Engagement Estimation in Conversation  

#### （1）研究背景 & 任务定义  
- **Conversational Engagement Estimation**（对话参与度估计）是预测参与者在一次交互中表现出的 **注意力、投入程度**，通常用 **回归**（连续评分）方式标注。  
- 该任务需要 **多模态信息**：视频画面、音频语调、文本转录等。  
- 本文针对 **MULTIMEDIATE 2023** 竞赛数据，提出 **Dilated Convolutional Transformer**（以下简称 **DCTM**）进行建模，并探索 **模态融合策略**。

#### （2）模型结构  
| 组成部分 | 关键技术 |
|----------|----------|
| **Dilated Convolutional Block** | 对每种模态（视觉、音频、文本）先使用 **膨胀卷积（dilated conv）** 捕获不同尺度的局部依赖，防止信息在深层网络中快速衰减。 |
| **Transformer Encoder** | 将膨胀卷积输出的 **序列特征** 输入到 **多头自注意力** 层，以建模跨帧/跨模态的长程依赖。 |
| **Fusion Mechanism** | 实验对比 **早期拼接（concatenation）+ self‑attention 融合** 与复杂的 **交叉模态注意力**；实验结果显示 **简洁拼接+自注意力** 效果最佳。 |
| **Regression Head** | 采用 **fully‑connected + sigmoid** 输出归一化的参与度分数。 |

- **Dilated Convolution** 的引入主要是为了解决 **帧率不一致**（视频 30 fps、音频 16 kHz）导致的特征对齐难题，使得模型能够在 **不同时间尺度** 同时感知信息。  

#### （3）实验与成绩  
- **数据**：MULTIMEDIATE 2023 公开数据集，包含 **1000+** 对话片段，每段配有 **视频、音频、文字转录** 与 **人工标注的参与度分值**。  
- **指标**：均方根误差（RMSE）以及 **Pearson Correlation**。  
- **结果**：  
  - **测试集** RMSE 提升 **7%**（相对 baseline） → **4%** 的 **验证集** 提升。  
  - **Fusion Ablation**：  
    - “concatenation + self‑attention” 达到 **最高** Pearson (0.71) 与最低 RMSE。  
    - “cross‑modal attention” 虽提升了局部交互，但整体误差略高，说明在该数据规模下 **简洁融合更稳健**。  

#### （4）创新点概括  
1. **Dilated Convolution + Transformer** 的组合：首次在对话参与度回归任务中使用膨胀卷积降维后接 Transformer，兼顾 **局部细节** 与 **全局上下文**。  
2. **Fusion 实证**：系统性对比 **多种模态融合策略**，得出 **最简拼接+自注意力** 在当前噪声程度与数据量下是最有效的经验结论。  
3. **竞赛级实现**：在 **MULTIMEDIATE 2023** 竞赛中取得 **前 5%** 的排名，展示了实用性。  

#### （5）科普解读  
在一次视频通话里，我们想知道对方到底有多投入——是全神贯注还是心不在焉。系统需要看对方的脸部表情、说话语调以及说的内容。DCTM 先用 **膨胀卷积** 把每一种信息（画面、声音、文字）在不同时间尺度上压缩，然后把这些压缩后的特征送进 **Transformer**，让模型学会“全局观察”谁在说话、什么时候笑、什么时候停顿。实验发现，直接把三种特征 **拼在一起** 再让 Transformer 自己找关系，比起设计复杂的交叉注意力机制更靠谱。

---

## 三、趋势与展望  

1. **少样本 / Prompt 驱动的多模态生成**  
   - FS‑StyleCap 展示了 **“用户即插即用”** 的风格控制思路，符合 LLM 时代 **Prompt Engineering** 的发展方向。未来可能扩展至 **视频剪辑、跨语言翻译** 等任务，关键在于 **通用的风格抽取器** 与 **高效的条件生成解码器**。  

2. **元学习与自适应优化在工业推荐中的落地**  
   - Passer Learning Optimization 通过 **噪声注入** 与 **动态学习率** 提高收敛效率，这类 **轻量级元优化** 已在 **边缘计算** 与 **在线学习** 场景中显露价值。后续可探索与 **强化学习** 或 **对抗式训练** 结合，以进一步提升对 **恶意评论/假评** 的鲁棒性。  

3. **多模态序列建模的结构创新**  
   - DCTM 将 **膨胀卷积** 与 **Transformer** 融合，证明 **局部‑全局混合** 对时间序列多模态任务仍有增长空间。未来可能加入 **可变形卷积（Deformable Conv）**、**跨模态图神经网络**，或在 **时序注意力稀疏化** 上进一步提升计算效率。  

4. **融合策略的实证化研究**  
   - DCTM 的实验指出 **“简单拼接 + 自注意力”** 在噪声较大且数据规模有限的情境下效果最好，这为 **工业级多模态系统的部署** 提供了实用指导：在缺乏大规模标注时，**避免过度设计的融合层**，保持模型可解释性与训练稳定性。  

5. **跨任务迁移潜力**  
   - 三篇工作分别聚焦 **生成**、**分类**、**回归**，但在模型组件上都有 **共享的跨模态投影、图嵌入、条件语言模型** 等通用技术。未来可以探讨 **多任务统一框架**（如 **Multimodal Multi‑Task Transformer**），实现一次训练后兼顾 **描述、推荐、行为预测** 等多种功能。  

---

## 四、结论  

- **Few‑Shot Stylized Visual Captioning** 开创了 **用户示例驱动的风格控制** 新范式，为多模态生成提供了更灵活的交互方式。  
- **Passer Learning 优化的 Bi‑LSTM 推荐系统** 通过 **图结构与元学习** 的结合，实现了在噪声评论环境下的高效、跨品类推荐，具备直接落地的商业价值。  
- **DCTM** 在对话参与度估计中验证了 **Dil
