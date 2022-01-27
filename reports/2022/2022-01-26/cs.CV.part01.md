# 2022-01-26 · cs.CV · Part 1/1

> 论文数：40 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑01‑26 计算机视觉（cs.CV）每日研究动态报告  
**类别**：cs.CV（共 40 篇论文）  

---

## 一、热点方向概览  

| 方向 | 关键技术/模型 | 代表性论文（#） |
|------|--------------|----------------|
| **Transformer 在视觉任务中的新探索** | Vision Transformer（ViT）轻量化、Shift‑ViT、Class‑aware Transformer、CASTformer、DamFormer、TransPPG、ShiftViT、ShiftCNN 替代注意力 | 6、15、9、22、20、9、15 |
| **少样本 / 数据受限学习** | 参数实例判别、逆向蒸馏、少量图像训练 ViT、单目 3D 检测蒸馏、半监督目标检测 | 6、3、7、16、32 |
| **多模态融合与图像融合** | 红外‑可见图像融合（JCAE、MCHMM）、自像素归一化（SPN）、音视频情感融合、跨模态检索 DS2L、图像加密可学习 | 5、8、10、31、40、27 |
| **对抗鲁棒性与异常检测** | 逆向蒸馏异常检测、频率导向 3D 对抗攻击、零样本学习鲁棒性、噪声标签学习（PARS） | 3、21、24、17 |
| **特定应用的视觉算法** | 皮肤光谱属性重建、雷达 STAP 数据驱动、远程光电容积描记（rPPG）、深度估计比较、TrueDepth 传感器评估、森林碳储量遥感、建筑损毁评估、手部 3D 重建 | 1、4、20、18、19、36、22、35 |
| **系统/工具/数据集** | 大规模雷达热图数据集、RIVAL10 前景‑背景‑属性标注、ReforesTree 森林碳库数据、基于螺旋码的试卷自动评测、Factify 多模态事实验证、CLIP‑prompt 组合情感分类 | 12、4、21、36、38、39、23 |
| **模型可解释与可编辑** | MILAN 语言描述神经元、Self‑Attention Neural‑Bag‑of‑Features、Momentum Capsule Networks、Auto‑Compressing Subset Pruning (ACOSP) | 34、30、29、33 |
| **Survey / 综述** | 深度图像去模糊综述 | 2 |

> **科普说明**  
> - **Transformer**：最初用于自然语言处理的注意力网络，近年来被搬到图像识别、分割、检测等任务，研究重点在于是否必须保留注意力层、如何降低计算量、以及如何在少量数据上仍保持性能。  
> - **少样本 / 数据受限**：传统深度模型往往需要数万张图片，本文集合展示了利用 **逆向蒸馏、实例判别、教师‑学生蒸馏** 等技巧，使模型在仅有千张甚至数百张图像的情况下仍能获得竞争力。  
> - **多模态融合**：把 **红外 + 可见光**、**音频 + 视频**、**文本 + 图像** 等多源信息合并，以提升检测、分割或情感识别的鲁棒性。  

---

## 二、代表性工作与核心贡献  

### 1. 皮肤光谱属性重建  
- **论文 #1** 《Estimation of Spectral Biophysical Skin Properties from Captured RGB Albedo》  
- **贡献**：首次在仅有 **RGB 反照率** 的条件下，利用 **Monte Carlo** 光传输仿真与 **生物物理皮肤层模型**（包含血红素、色素、散射等关键参数）进行逆向映射学习，实现 **光谱属性**（如血氧、色素浓度）可视化与编辑。  
- **创新点**：  
  - 将光学模拟的 **高维光谱空间** 与低维 **RGB** 直接桥接，构建 **端到端的逆向映射网络**。  
  - 通过平滑的参数映射实现 **面部细节（唇部、瑕疵）** 的自然编辑。  

### 2. 深度图像去模糊 Survey  
- **论文 #2** 《Deep Image Deblurring: A Survey》  
- **贡献**：系统梳理近几年基于 **CNN** 的去模糊网络，按照 **网络结构、损失函数、应用场景（人脸、文字、立体）** 三大维度进行分类，并指出 **数据集（GoPro、REDS）** 与 **评价指标（PSNR、SSIM）**。  
- **价值**：为后续研究提供了完整参考框架，明确了 **端到端学习 vs. 迭代优化** 的趋势，并强调了 **真实运动模糊** 与 **合成模糊** 的差距。  

### 3. 逆向蒸馏异常检测  
- **论文 #3** 《Anomaly Detection via Reverse Distillation from One-Class Embedding》  
- **贡献**：提出 **教师‑学生（Encoder‑Decoder）** 结构的 **逆向蒸馏**：学生网络不直接接收原图，而是接收 **教师的单类嵌入（One‑Class Embedding）**，并尝试恢复教师的多尺度特征。异常在 **特征恢复误差** 中显露。  
- **创新点**：  
  - 引入 **One‑Class Bottleneck Embedding (OCBE)**，压缩正常模式信息、过滤异常扰动。  
  - 与传统 **相同结构蒸馏** 对比，显著提升 **AD** 与 **novelty detection** 基准（如 **MVTec AD**）。  

### 4. 数据驱动 STAP 雷达  
- **论文 #4** 《Toward Data‑Driven STAP Radar》  
- **贡献**：将 **Faster R-CNN** 思路迁移到 **雷达回波热图**（range‑azimuth‑elevation 3D 张量）上，构建 **目标检测回归网络** 用于 **目标定位**。使用 **RFView** 生成大规模模拟数据，类似 **COCO** 的雷达版。  
- **意义**：首次以 **视频‑式热图序列** 训练卷积检测器，实现 **自适应波束形成**（MVDR）后的目标检测，大幅提升雷达信号处理的端到端学习潜力。  

### 5. 自像素归一化（SPN）提升 GAN  
- **论文 #5** 《Image Generation with Self Pixel‑wise Normalization》  
- **贡献**：提出 **Self Pixel‑wise Normalization (SPN)**，在 **GAN** 中无需外部 **mask**，通过 **自学习的潜在掩码（self‑latent mask）** 将特征图划分为前景/背景，实现 **像素自适应仿射变换**。  
- **实验**：在 **FFHQ、LSUN** 等数据集上显著降低 **FID**（约 10%）并提升 **IS**。  

### 6. 小样本 Vision Transformer 训练  
- **论文 #6** 《Training Vision Transformers with Only 2040 Images》  
- **贡献**：针对 ViT 对 **数据量** 的敏感性，提出 **参数实例判别（Parametric Instance Discrimination）** 作为自监督预训练目标，使模型能够在 **2040 张图像** 上实现 **SOTA** 表现。  
- **发现**：在小数据集上学到的特征 **还能提升大规模 ImageNet 预训练** 的收敛速度，验证了 **小样本特征的迁移价值**。  

### 7. CrossRectify：利用检测器分歧的半监督目标检测  
- **论文 #7** 《CrossRectify: Leveraging Disagreement for Semi‑supervised Object Detection》  
- **贡献**：通过 **双检测器（不同初始化）** 的 **分歧** 来识别 **自错误标签（self‑errors）**，并在 **Cross‑Rectifying** 机制中纠正伪标签，显著提升 **2D/3D** 半监督检测基准（如 **COCO‑unlabeled、KITTI‑3D**）。  

### 8. 红外‑可见图像融合（两种新模型）  
- **论文 #8** 《A Joint Convolution Auto‑encoder Network for Infrared and Visible Image Fusion》  
- **论文 #10** 《Infrared and visible image fusion based on Multi‑State Contextual Hidden Markov Model》  
- **共性**：均聚焦 **红外与可见光** 融合，针对 **冗余 vs. 互补特征** 进行建模。  
- **差异**：  
  - **JCAE**（#8）采用 **双支路编码器**（私人 + 共享）+ **融合规则**，兼顾 **特征提取** 与 **端到端解码**。  
  - **MCHMM**（#10）在 **非下采样 Shearlet（NSST）** 域上，引入 **多状态上下文隐马尔可夫模型**，对 **高频子带** 实现细粒度统计建模，结合 **局部能量差异** 的低频融合策略。  
- **实验**：两者均在 **主观视觉** 与 **客观指标（EN、SF、Qabf）** 上超越传统 **IHS、CNN‑Fusion** 方法。  

### 9. CASTformer：医学图像分割的类感知对抗 Transformer  
- **论文 #9** 《Class‑Aware Adversarial Transformers for Medical Image Segmentation》  
- **贡献**：结合 **金字塔多尺度特征**、**类感知 Transformer 模块** 与 **对抗训练**（生成器‑判别器），实现 **2D 医学图像分割** 在 **Dice** 上比前沿模型提升 **2.5‑5.9%**。  
- **亮点**：  
  - **类感知注意力** 能够显式聚焦 **解剖结构** 与 **语义上下文**。  
  - 对抗判别器帮助网络学习 **高层语义** 与 **低层纹理** 的一致性，提升分割细节。  

### 10. MonoDistill：单目 3D 检测的 LiDAR 蒸馏  
- **论文 #16** 《MonoDistill: Learning Spatial Features for Monocular 3D Object Detection》  
- **贡献**：在 **训练阶段** 将 **LiDAR** 投影到图像平面，训练一个 **LiDAR‑Net（教师）**，再通过 **蒸馏** 将空间信息传递给 **单目检测基线**，实现 **KITTI** 单目排行榜 **第 1 名**。  
- **关键点**：蒸馏仅在 **训练** 时使用，**推理** 仍保持 **纯单目**，无额外计算负担。  

### 11. PARS：噪声标签学习的混合鲁棒框架  
- **论文 #17** 《PARS: Pseudo‑Label Aware Robust Sample Selection for Learning with Noisy Labels》  
- **贡献**：引入 **伪标签感知的样本筛选**，将数据划分为 **模糊子集** 与 **噪声子集**，并针对不同子集设计 **噪声感知损失**。在 **CIFAR‑10/100**（高噪声 90%）与 **Clothing1M** 上显著超越 SOTA（最高提升 **12%** 准确率）。  

### 12. RIVAL10：前景‑背景‑属性敏感度大规模分析  
- **论文 #12** 《A Comprehensive Study of Image Classification Model Sensitivity to Foregrounds, Backgrounds, and Visual Attributes》  
- **贡献**：为 **ImageNet** 子集标注 **前景/背景分割** 与 **18 种视觉属性**（RIVAL10），系统评估 **ResNet、ViT、CLIP、SimCLR、DeiT、Adversarial‑trained** 等模型在 **噪声、属性、前景/背景** 变换下的鲁棒性。  
- **发现**：对抗训练意外增加 **背景敏感度**，对比学习（SimCLR）降低 **前景相对敏感度**；Transformer 在 **高腐蚀水平** 下能自适应提升 **前景关注度**。  

### 13. AutoFAE 与 ASFD：面部检测的自动可伸缩设计  
- **论文 #13** 《ASFD: Automatic and Scalable Face Detector》  
- **贡献**：使用 **可微分架构搜索（DAS）** 自动寻找最优 **特征聚合与增强（FAE）** 模块（AutoFAE），并在 **超网络** 上训练得到一系列 **不同复杂度** 的检测器（ASFD‑D0~D6）。在 **WIDER Face** 与 **FDDB** 达到 **AP 96.7%**（D6）以及 **>320 FPS**（D0）水平。  

### 14. 视觉‑语言导航的 3D 语义自监督  
- **论文 #14** 《Self‑supervised 3D Semantic Representation Learning for Vision‑and‑Language Navigation》  
- **贡献**：设计 **region query** 预任务，预测 **3D voxel** 中是否出现特定类别，从而学习 **3D 语义表示**，并与 **BERT** 文本特征共同输入 **LSTM** 导航器。相较仅使用 **RGB**，在 **R2R** 验证集上提升 **成功率** 达 **68% → 66%**。  

### 15. ShiftViT：用 **Shift** 操作替代注意力  
- **论文 #15** 《When Shift Operation Meets Vision Transformer: An Extremely Simple Alternative to Attention Mechanism》  
- **贡献**：把 ViT 中的 **self‑attention** 完全替换为 **零 FLOP、零参数** 的 **Shift** 操作（相邻通道信息交换），构建 **ShiftViT**。在 **ImageNet、COCO、ADE20K** 上的分类、检测、分割均达到或超过 **Swin Transformer** 基准。  
- **启示**：注意力并非 ViT 成功的唯一因素，**局部信息交互** 也能提供足够的特征表达。  

### 16. 3D 对抗攻击频率导向（
