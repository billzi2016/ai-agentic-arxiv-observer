# 2018-12-26 · cs.CV · Part 1/1

> 论文数：22 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2018‑12‑26 cs.CV 每日研究动态报告**  
（共 22 篇论文，覆盖食物识别、指纹/手部/面部生物特征、医学影像、视频人重识别、对抗攻击、数据集/基准、三维/光场重建、视觉描述等方向）

---

## 1. 当日热点方向概览  

| 热点方向 | 代表性论文（编号） | 研究动机 | 关键技术 | 实验验证 |
|----------|-------------------|----------|----------|----------|
| **半监督/弱标签生成模型** | 1（Food GAN） | 标注成本高，食品图片类内差异大 | Deep Convolutional GAN + 部分标记的监督学习 | 在公开食物数据集上即使只用部分标记也超越最先进方法 |
| **生物特征增强与去噪** | 2（FPD‑M‑net）、4（End‑to‑End Latent Fingerprint Search） | 指纹/潜在指纹受噪声、缺陷影响，传统方法鲁棒性差 | M‑net + 结构相似性损失；两路细节‑纹理模板 + 量化描述子 | 3rd in ChaLearn LAP (FPD‑M‑net)，在 4 个真实潜在指纹库中 Rank‑1 达 65% 以上 |
| **对抗鲁棒性** | 5（Adversarial Attack on Detectors） | 现实场景中目标检测器易受对抗样本攻击 | FIR＋ERG 方案的隐藏攻击，嵌套‑AE 的出现攻击 | 对 YOLO‑v3、Faster‑RCNN 成功率 92.4%，跨模型可迁移 |
| **视频人重识别（Re‑ID）** | 6（3D PersonVLAD）、9（Spatial‑Temporal Mutual Promotion） | 单帧特征受遮挡、模糊，需充分利用时空信息 | 3D ConvNet + Part‑alignment‑soft‑attention + VLAD 聚合；RRU‑STIM 双向时空互促 | 在 MARS、iLIDS‑VID、PRID‑2011 均刷新 SOTA |
| **医学/生物显微图像** | 7（Cervical Cancer Whole‑Slide Benchmark），13（Organ detection with protocol‑aware RPN），16（Fluorescence Microscopy Denoising Dataset） | 病理诊断/器官定位噪声大、标注稀缺 | 基于形态特征的宫颈上皮分级；上下文选择注意力加入 RPN；真实 Poisson‑Gaussian 噪声数据集 & 深度去噪基准 | 7 中给出交叉评估并量化观察者差异；13 中 Dice 增 >7%，处理时间降 27%；16 中深度去噪模型取得最佳 PSNR/SSIM |
| **姿态/手部/面部 3D 重建** | 11（Structure‑aware 3D Hourglass），19（Skeleton‑based 3D Action），21（Deception Detection via 2D‑to‑3D Face） | 从单幅深度/2D 视频恢复 3D 结构，提升姿态/情感判别 | 3D voxel‑hourglass + 树形骨骼约束；彩色编码骨架→RGB + ResNet；2D‑to‑3D 立体面部重建 + RNN 时序模型 | 手势关键点 MAE 7.4 mm（MSRA）；动作识别在 NTU‑RGB+D 上领先；欺骗检测 ACC 72.8% 超越人工特征 67.6% |
| **数据偏差/终身学习/知识迁移** | 14（Learning Not to Learn），17（Lifelong Fact Learning），15（Informative Object Annotations） | 训练数据往往带有偏见或长尾分布，模型需避免记忆偏差并持续学习 | 互信息正则化 + 对抗 bias 预测网络；大规模事实图谱（906k 图像/165k 事实）+ 视觉‑语义嵌入；信息熵‑减法的标签重要度排序 | 14 在多种偏差任务上显著提升泛化；17 提供两套 1M+ 图像新基准，评估 LLL 方法的规模化能力；15 与人工标注 65% 一致 |
| **三维/光场重建** | 18（Unified Light‑Field Reconstruction） | 传统光场相机分辨率受空间‑角度权衡限制 | 三阶段网络（ViewNet → DisparityNet → RefineNet）统一处理三类编码（heterodyne、coded aperture、focus‑defocus） | 在三种方案上均达到 SOTA，尤其 focus‑defocus 方案接近多视图合成水平 |
| **视觉语言生成** | 22（Hierarchical LSTMs with Adaptive Attention） | 注意力模型对非视觉词不必要，导致噪声 | 层次 LSTM + 自适应注意力（决定是否使用视觉信息） | 在 COCO‑Caps 与 MSR‑Video‑Caption 上取得多数指标 SOTA |
| **其他** | 3（RegNet – learned Jacobian），8（Facial Attribute Survey），10（Micro‑Expression Spotting baseline），12（Group Activity Recognition multi‑stream），20（Archaeological Puzzle） | … | … | … |

> **总体趋势**：  
> 1. **深度生成模型**（GAN、编码‑解码）被用于**弱标注学习**（食物识别）以及**数据恢复**（指纹、光场）。  
> 2. **时空特征联合学习**在**视频人重识别**、**动作/姿态识别**中继续占据核心地位，尤其是通过**软注意力**或**递归单元**提升对遮挡/噪声的鲁棒性。  
> 3. **对抗安全**从静态图像扩展到 **真实世界目标检测**，并通过**特征干扰强化**与**嵌套对抗样本**实现远距离、宽视角攻击，显示出攻击技术的实用化趋势。  
> 4. **医学图像**方向出现三大创新：① **全切片分级基准**与交叉评估；② **利用成像协议的上下文注意力**提升器官检测效率；③ **专门的 Poisson‑Gaussian 噪声数据集**推动深度去噪的实用化。  
> 5. **数据偏差与终身学习**逐步从“小规模玩具实验”走向 **大规模、长尾、结构化事实**的真实场景，配套提供 **新基准** 与 **互信息正则化** 等方法。  
> 6. **三维重建** 通过 **深度体素‑hourglass**、**2D‑to‑3D 面部重建** 与 **光场统一恢复** 展示了从单视图到高分辨率 3D 信息的跨模态进展。  

---

## 2. 方向细分与代表性工作

### 2.1 半监督/弱标注视觉分类  
- **[1] Deep Convolutional GAN‑Based Food Recognition Using Partially Labeled Data**  
  - **核心贡献**：在传统 GAN 基础上加入 **部分标注监督**，使生成‑判别网络同时学习数据分布与分类边界。  
  - **方法亮点**：修改 Goodfellow 等 2014 年的 **unsupervised GAN** 架构，引入 **分类损失** 与 **特征对抗**；在仅使用部分标记的情况下仍实现 **超越全标记基准** 的准确率。  
  - **实验**：在公开食物数据集（如 Food‑101）上，相比最先进的 CNN（如 ResNet）在同等标注比例下 **提升 3‑5%** 的 Top‑1 准确率。

### 2.2 生物特征去噪、重建与搜索  
| 论文 | 任务 | 方法 | 关键创新 | 实验结果 |
|------|------|------|-----------|----------|
| **[2] FPD‑M‑net** | 指纹去噪 & Inpainting（分割视角） | 基于 **M‑net** 的端到端 CNN + **结构相似性（SSIM）损失** | 将去噪/填补视作前景分割，利用 SSIM 强化细节保留 | 在 ChaLearn LAP 2018 第 3 轨道 **排名第 3** |
| **[4] End‑to‑End Latent Fingerprint Search** | 潜在指纹全流程搜索 | 两路 **细节点提取模型**（真实 + 虚拟 minutiae）+ **96‑维描述子** → **PQ‑16** 量化 | 虚拟 minutiae 构建纹理模板，极大提升低质量区域的匹配 | 对 4 套数据库（NIST‑SD27、MSP、WVU、N2N）在 100K 参考指纹上 **Rank‑1 ≈ 66%**（N2N 7.6% 受库规模影响）， **1 ms/比较**（24 核心） |

### 2.3 对抗攻击与模型安全  
- **[5] Seeing isn’t Believing: Practical Adversarial Attack Against Object Detectors**  
  - **两类攻击**：  
    - **隐藏攻击（HA）**：采用 **Feature‑Interference Reinforcement (FIR)** 与 **Enhanced Realistic Constraints Generation (ERG)** 提升对光照、角度的鲁棒性。  
    - **出现攻击（AA）**：**Nested‑AE** 把近距离与远距离两种 AE 叠加，使目标检测器在 **1‑25 m**、**±60°** 范围内保持 **>90%** 成功率。  
  - **迁移性**：对另外 3 种黑盒模型（未列名）同样保持高成功率，显示攻击的 **跨模型可转移** 特性。  

### 2.4 视频人重识别（Person Re‑ID）  
| 论文 | 关键模块 | 亮点 |
|------|----------|------|
| **[6] 3D PersonVLAD** | **3D ConvNet + VLAD** 全局聚合 + **3D Part Alignment (soft‑attention)** | 同时捕获外观与运动动力学，克服 2D ConvNet 的时间信息漏失；在 **MARS、iLIDS‑VID、PRID‑2011** 上刷新 SOTA。 |
| **[9] Spatial‑Temporal Mutual Promotion** | **Refining Recurrent Unit (RRU)** + **Spatial‑Temporal Integration Module (STIM)** + 多层监督 | RRU 用历史帧修复当前帧特征，STIM 再融合时空线索；在 **iLIDS‑VID、MARS** 上取得 **最佳或接近最佳** 结果，验证“时空互促”有效。 |

### 2.5 医学图像诊断与检测  
- **[7] Whole Slide Image Grading Benchmark for Cervical Cancer Precursors**  
  - **贡献**：提供 **全切片（WSI）分级基准**，并提出 **相对 BM‑核轴方向** 的形态特征用于组织分类。  
  - **价值**：揭示 **不同病理专家之间的标注差异**，对自动化诊断系统的可靠性评估提供基准。  

- **[13] Region Proposal Networks with Contextual Selective Attention for Real‑Time Organ Detection**  
  - **创新**：将 **成像协议的位置信息、尺度信息** 注入 RPN，使用 **选择性注意力** 缩小搜索空间并提供 **器官‑特定的回归参考**。  
  - **性能**：在 768 张胸片上 **Dice 提升 >7%**，并 **降低 27.5%** 推理时间。  

- **[16] A Poisson‑Gaussian Denoising Dataset with Real Fluorescence Microscopy Images**  
  - **数据**：12 k 条真实荧光显微图（多显微镜、多样本），配 60 k 条不同噪声水平的噪声图，使用 **帧平均** 产生干净真值。  
  - **基准**：10 种去噪算法（包括 BM3D、DnCNN 等）对比，**深度学习方法**（如 DnCNN）在 **PSNR/SSIM** 上显著领先。  

### 2.6 3D/姿态/动作重建  
- **[11] Structure‑Aware 3D Hourglass Network for Hand Pose Estimation**  
  - **输入**：单幅深度图的 **3D voxel**。  
  - **网络**：3D Hourglass + **树形骨骼约束（loss）**，实现 **端到端** 关节热图回归。  
  - **结果**：在 **MSRA**（7.4 mm）和 **NYU**（8.9 mm）关节误差上达到 SOTA。  

- **[19] Learning to Recognize 3D Human Action from a New Skeleton‑based Representation**  
  - **表示**：将每帧 **3D 关节点坐标** 按解剖顺序划分 5 部分，颜色编码为 **RGB 图像**，实现时空序列的 **固定尺寸图像化**。  
  - **模型**：基于 **ResNet** 的多层 D‑CNN 在该图像上训练，省去时序模型的复杂性。  
  - **数据**：MSR‑Action3D、NTU‑RGB+D；**准确率** 优于先前方法且 **训练/推理成本更低**。  

- **[21] Deception Detection by 2D‑to‑3D Face Reconstruction from Videos**  
  - **特征**：通过 **2D‑to‑3D** 重建得到 **3D 形状、皮肤反射、表情、头部姿态、场景光照**。  
  - **时序模型**：这些特征送入 **RNN** 学习欺骗与真话的时序差异。  
  - **结果**：在 **Real‑Life Trial (RLT)** 数据集上 **准确率 72.8%**，超过手工特征 67.6%。  

### 2.7 数据偏差、终身学习与信息论标注  
- **[14] Learning Not to Learn: Training Deep Neural Networks with Biased Data**  
  - **目标**：在训练集出现 **无关偏差** 时，防止网络记忆偏差特征。  
  - **方法**：基于 **互信息** 的正则化，**对抗式** 训练一个 **bias‑predictor** 与 **feature‑embedding** 网络，使后者的特征与 bias 信息的互信息最小化。  
  - **实验**：在多种带偏数据集上实现 **显著的泛化提升**（具体数值
