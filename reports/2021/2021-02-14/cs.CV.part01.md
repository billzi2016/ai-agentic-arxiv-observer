# 2021-02-14 · cs.CV · Part 1/1

> 论文数：8 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑02‑14 cs.CV 当日研究动态报告  

## 一、整体热点概览  

| 热点方向 | 涉及论文 | 关键技术关键词 |
|---------|----------|---------------|
| **基于自注意力（Self‑Attention）提升专用视觉任务的鲁棒性** | 1‑Robust Lane Detection via Expanded Self Attention、4‑Learning Self‑Similarity in Space and Time as Generalized Motion、8‑Image Captioning using Multiple Transformers for Self‑Attention Mechanism | Expanded Self‑Attention (ESA)、Spatio‑Temporal Self‑Similarity (STSS)、grid self‑attention、多‑Transformer 结构 |
| **全 Transformer 架构在生成模型中的突破** | 3‑TransGAN、7‑Naturalizing Neuromorphic Vision Event Streams Using GANs | 纯 Transformer GAN、Pix2Pix、grid self‑attention、数据增强、相对位置编码 |
| **视觉模型轻量化与结构化剪枝** | 5‑ChipNet: Budget‑Aware Pruning with Heaviside Continuous Approximations | Heaviside 连续近似、crispness loss、预算约束、结构化稀疏化 |
| **无需已知相机参数的 novel view synthesis** | 2‑NeRF‑‑: Neural Radiance Fields Without Known Camera Parameters | 联合学习相机内外参、BLEFF 合成数据集、前向场景 |
| **多语言/多模态图像描述** | 6‑Improved Bengali Image Captioning via deep convolutional neural network based encoder‑decoder model、8‑Image Captioning using Multiple Transformers for Self‑Attention Mechanism | 1‑D CNN 语言编码、ResNet‑50 视觉编码、DETR 检测器、MS‑COCO、BanglaLekhaImageCaptions |
| **跨模态事件流可视化** | 7‑Naturalizing Neuromorphic Vision Event Streams Using GANs | 动态视觉传感器（Event Camera）、Pix2Pix、CIFAR‑10、Linnaeus‑5、分类性能提升 |

> **科普注释**：  
> - *自注意力*（Self‑Attention）是一种让网络在处理每个像素/特征时能够“看到”全局信息的机制，类似于人阅读句子时会记住前后文。  
> - *Transformer* 最初用于自然语言处理，近年来被移植到计算机视觉，形成了 Vision‑Transformer（ViT）系列。  
> - *GAN*（生成对抗网络）通过让两网络相互“竞争”，可以学习产生逼真的图像。  
> - *剪枝*（pruning）是把大模型中冗余的参数删掉，以降低算力和存储需求。  

---

## 二、方向深度剖析与代表性工作  

### 1. 自注意力在专用视觉任务中的深化应用  

#### 共同点  
- **目标**：提升在复杂光照、遮挡或长时序交互下的感知能力。  
- **核心思路**：把传统卷积网络难以捕获的全局或长程关联，交给自注意力模块来建模。  
- **实现方式**：在特定任务的特征图上附加轻量自注意力块，保持原有网络的实时性或不增加推理时间。  

#### 1.1 论文 [1] **Robust Lane Detection via Expanded Self Attention**  
- **任务场景**：自动驾驶车辆的车道线检测，尤其在**拥堵道路**和**极端光照**（强光/暗光）条件下。  
- **方法亮点**：  
  - 提出 **Expanded Self Attention (ESA) 模块**，从**垂直**和**水平**两个方向预测车道置信度（confidence map）。  
  - 置信度预测相当于对每条车道在图像中的可见度进行全局估计，从而对被遮挡的车道位置进行推断。  
  - ESA 结构极其**简洁**，可“即插即用”至任何 **Encoder‑Decoder** 网络，且**不增加推理时延**。  
- **实验**：在 **TuSimple、CULane、BDD100K** 三大公开车道检测基准上测试，取得 **CULane 与 BDD100K** 上的 **state‑of‑the‑art**（SOTA）性能，并在 **TuSimple** 上实现显著提升。实验结果验证了对遮挡与极端光照的鲁棒性。  

#### 1.2 论文 [4] **Learning Self‑Similarity in Space and Time as Generalized Motion for Video Action Recognition**  
- **任务场景**：视频动作识别，尤其在**野外（in‑the‑wild）**场景中，需要捕获细粒度的时空运动信息。  
- **方法亮点**：  
  - 引入 **Spatio‑Temporal Self‑Similarity (STSS)**：对每个局部空间块，在 **空间** 与 **时间** 两个维度上计算与邻域块的相似度，得到 **关系特征**。  
  - 通过 **SELFY** 模块（可直接插入任意网络）将外观特征转化为这些关系值，使模型能够学习**结构模式**而非单纯的像素级卷积。  
  - 利用 **大范围的邻域体积** 来捕获 **长程交互** 与 **快速运动**，从而提升对动作的辨识能力。  
- **实验**：在 **Something‑Something‑V1/V2、Diving‑48、FineGym** 四个标准动作识别基准上，取得 **SOTA** 成绩，且表现出对传统卷积特征的**互补性**。  

#### 1.3 论文 [8] **Image Captioning using Multiple Transformers for Self‑Attention Mechanism**  
- **任务场景**：实时图像自动描述（image captioning），要求兼顾 **速度** 与 **语言精度**。  
- **方法亮点**：  
  - 采用 **Multiple Transformers for Self‑Attention Mechanism (MTSM)**：  
    1. 通过 **DETR**（Detection Transformer）获取 **region proposals**。  
    2. 将这些区域的 **视觉特征 + 几何位置信息** 送入第二个 Transformer，完成 **全局与局部的自注意力交互**。  
  - 设计上实现了 **多层次的自注意力**，在使用 **MS‑COCO** 数据集进行评估时，展示了显著的定量与定性提升。  

#### 1.4 小结与趋势  
- **统一思路**：利用自注意力建模“全局/长程/结构”信息，克服卷积感受野受限的缺点。  
- **技术迭代**：从**单一 ESA** 到 **多层 STSS/SELFY** 再到 **多‑Transformer 串联**，明显呈现 **模块化 → 可插拔 → 多层次** 的发展路径。  
- **关注点**：如何在保持 **实时推理** 的前提下进一步扩大注意力范围；以及自注意力特征与传统卷积特征的 **融合策略**（如在 [4] 中的互补实验）。  

---

### 2. 完全基于 Transformer 的生成模型（GAN）  

#### 共同点  
- **目标**：验证 Transformer 能否取代卷积，直接用于 **图像生成**（包括合成真实图像与自然化事件流）。  
- **难点**：Transformer 对 **内存/显存** 的需求极大，需要专门的 **记忆友好** 设计与 **训练技巧**。  

#### 2.1 论文 [3] **TransGAN: Two Pure Transformers Can Make One Strong GAN, and That Can Scale Up**  
- **核心架构**：  
  - **Generator**：基于 **Memory‑friendly Transformer**，逐层提升特征分辨率。  
  - **Discriminator**：**Multi‑scale Transformer**，同时捕获 **语义上下文** 与 **低级纹理**。  
  - 引入 **grid self‑attention** 以降低内存占用，使模型可以 **Scale‑up** 到 256×256 高分辨率。  
- **训练配方**（Training Recipe）：  
  - **Data Augmentation**、**Modified Normalization**、**Relative Position Encoding** 等技术，专门缓解 Transformer GAN 的不稳定性。  
- **实验成果**：  
  - 在 **STL‑10** 上实现 **Inception Score 10.43**、**FID 18.28**，超越 **StyleGAN‑V2**。  
  - 在 **CelebA‑HQ**、**LSUN‑Church**（256×256）上亦能生成 **高保真、纹理细腻** 的图像。  
- **分析**：通过可视化训练动态，作者深入剖析了 Transformer 生成模型与卷积模型在学习行为上的差异。  

#### 2.2 论文 [7] **Naturalizing Neuromorphic Vision Event Streams Using GANs**  
- **任务背景**：**动态视觉传感器（Event Camera）** 产生的是稀疏的 **事件流**（spike‑based），缺乏直观看到的图像，影响可解释性及在医学等领域的应用。  
- **方法亮点**：  
  - 将 **Pix2Pix**（图‑图条件 GAN）迁移到 **event‑stream → natural image** 的转换任务。  
  - 采用 **spike‑converted CIFAR‑10** 与 **Linnaeus‑5** 数据集，训练生成器把事件流“自然化”。  
- **评估方式**：通过在 **自然化后** 的图像上进行 **分类**，与原始图像的分类准确率相比较：  
  - **误差仅差 2.81%**（接近原始图像），且相较未处理的事件流在 **CIFAR‑10** 与 **Linnaeus‑5** 上提升 **13.19%**。  
- **意义**：展示了 GAN 可以在**解释性**层面补足 neuromorphic 传感器的不足，为 **低功耗医学影像** 等场景打开新可能。  

#### 2.3 小结与趋势  
- **全 Transformer GAN 已可与卷积 GAN 相抗衡**，但仍需 **专门的记忆/位置编码** 与 **数据增强** 来稳定训练。  
- **跨模态生成**（事件流 → 图像）显示了 GAN 在**提升感知可解释性**方面的潜力。  
- **未来关注**：  
  - **混合架构**：探索 **卷积‑Transformer** 混合的高效生成模型，以兼顾局部纹理和全局一致性。  
  - **更大尺度与更高分辨率** 的训练技巧（如 **grid attention**）的进一步优化。  

---

### 3. 结构化剪枝与预算感知模型压缩  

#### 论文 [5] **ChipNet: Budget‑Aware Pruning with Heaviside Continuous Approximations**  
- **核心问题**：现有结构化剪枝方法往往（1）需要从头训练、（2）对每个模型需要单独调参、（3）无法在训练时直接加入硬件预算约束、（4）在极限稀疏度下不稳定。  
- **创新方案**：  
  - **连续 Heaviside 函数**：受到 **设计优化**（design optimization）中 **材料分布** 逼近离散 0/1 的启发，构造可导的近似函数来产生 **硬剪枝掩码**。  
  - **Crispness loss**：用于强化掩码的离散化趋势，确保最终得到的网络是真正的 **0/1** 结构。  
  - **预算约束**：在训练过程中直接加入 **budget‑aware** 条件（如 FLOPs、参数量或能耗上限），可灵活适配不同硬件平台。  
- **实验表现**：在多种基准网络上，ChipNet 在 **准确率提升** 上超过最先进的结构化剪枝方法 **最高 16.1%**。此外，得到的掩码在 **跨数据集迁移** 时表现出良好可复用性，某些情况下**教师数据集**（特征丰富）上学习的掩码在学生数据集上效果更佳。  

#### 小结与趋势  
- **从离散化到连续化** 的思路显著提升了剪枝过程的可微性与稳定性。  
- **预算感知** 的训练目标让模型压缩直接面向实际硬件限制，而非后置的“剪枝‑微调”。  
- **未来方向**：将 **Heaviside 连续近似** 与 **自注意力模块** 结合，探索在 **Transformer** 与 **CNN** 双重结构中的统一剪枝框架。  

---

### 4. 无需已知相机参数的 Novel View Synthesis  

#### 论文 [2] **NeRF--: Neural Radiance Fields Without Known Camera Parameters**  
- **背景**：经典 **NeRF** 需要 **已知相机内参 + 6DoF 位姿**（通过 COLMAP 等 SfM 工具预先估计），这在仅有 2D 图像且缺乏标定的场景中不适用。  
- **核心贡献**：  
  1. **相机参数可学习**：在 NeRF 训练过程中，将 **相机内外参** 设为 **可学习的变量**，通过 **光度重建误差** 同时优化。  
  2. **BLEFF 数据集**：发布 **Blender Forward‑Facing Dataset (BLEFF)**，包含路径追踪渲染的前向场景，用于评估相机参数估计与新视角合成质量。  
  3. **系统性分析**：对不同相机运动模式（平移、旋转、混合）下的训练行为进行大量实验，证明大多数情况下 **联合优化** 可恢复 **高精度相机参数** 并实现与使用 COLMAP 预估参数相近的渲染质量。  
- **实验**：在 BLEFF 上与基准方法（使用 COLMAP 参数）对比，渲染误差与视觉效果基本持平，验证了 **无标定** 条件下的实用性。  

#### 小结与趋势  
- **可学习相机模型** 为 **无标定场景**（如手机随手拍、无人机自定位）提供了新路径。  
- **数据集建设**（BLEFF）将促进后续研究在 **相机自标定 + NeRF** 统一框架下的创新。  
- **后续工作**可以探索 **动态场景**（非静态）以及 **更复杂相机运动**（如非刚体）下的联合优化。  

---

### 5. 多语言 / 多模态图像描述  

#### 5.1 论文 [6] **Improved Bengali Image Captioning via deep convolutional neural network based encoder‑decoder model**  
- **任务**：为 **孟加拉语（Bengali）** 图像生成自然语言描述。  
- **模型结构**：  
  - **视觉端**：使用 **预训练 ResNet‑50** 提取 **区域视觉特征**（region‑based）。  
  - **语言端**：引入 **一维卷积神经网络（1‑D CNN）** 作为序列编码器，负责捕捉 **局部词序列信息**。  
  - **端到端** 训练的 **Encoder‑Decoder** 框架。  
- **实验数据**：**BanglaLekhaImageCaptions** 数据集。  
- **评价指标**（全部为 **SOTA**）：  
  - **BLEU‑1**：0.651  
  - **CIDEr**
