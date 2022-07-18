# 2022-07-16 · cs.CV · Part 1/1

> 论文数：43 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022‑07‑16 cs.CV 每日研究动态报告**  
（共 43 篇论文，全文基于摘要，未添加任何未经确认的信息）

---

## 一、核心热点概览

| 热点方向 | 涉及篇数 | 主要技术亮点 |
|---|---|---|
| **对抗鲁棒性 & 安全评估** | 1、3、6、16、40 | ① **MMAT** 在对抗训练中通过“适度‑margin”降低自然‑对抗样本交叉；② **CARBEN** 提出复合扰动（Composite Adversarial Attack, CAA）并构建基准排行榜；③ **MSSA** 用遮盖式时空自监督 auto‑encoder 增强高光谱图像防御；④ **NeFSAC** 用轻量神经网络提前过滤 RANSAC 最小样本，提高速度与精度；⑤ **Progress and limitations…** 系统评估常规网络在异常姿态下的鲁棒性，发现大规模数据仍是唯一有效的提升手段。 |
| **图像恢复 / 去噪 / 超分辨率** | 2、4、10、28、31、41、42 | ① **RCRN** / **CharFormer** 引入**字符骨架**与**glyph‑fusion + attention**，针对真实字符去噪；② **SPGAT** 使用结构先验驱动的 GAN‑Transformer 进行低光照增强；③ **Dual‑Regression** 框架通过正向/逆向映射压缩 SR 搜索空间并实现轻量化；④ **Stochastic Attribute Modeling** 为人脸 SR 引入确定‑随机两条属性流；⑤ **GLSGN** 与 **Blur‑Diffusion** 分别在超高清（4K）恢复和频率感知的扩散生成上实现了显著提升。 |
| **跨模态检索 & 多模态预训练** | 5、11、17、19、36、39、43 | ① **LGUR** 用词典对齐与原型统一消除文字‑图像粒度差异；② **TS2‑Net** 通过 token‑shift + selection 动态抽取关键时空信息；③ **Clover** 引入三模态对齐任务（视觉‑语言‑语义掩码）实现统一视频‑语言模型；④ **Surgical OR 多模态自监督** 把不同传感器视为“视图”进行聚类学习；⑤ **SVGraph** 通过多模态交叉注意力学习可解释的教学视频语义图；⑥ **LAVA** 将语言‑音频‑视觉三模态对齐用于大规模对比学习；⑦ **RSG‑Net** 用图卷积预测道路场景中语义关系，为自动驾驶提供可解释的行为描述。 |
| **少样本 / 跨域学习** | 9、12、14、22、24、33、34 | ① **stabPA** 把原型‑紧凑表示用于 **CD‑CS‑FSL**（跨域跨集 Few‑Shot）取得显著提升；② **Lottery Ticket Hypothesis for Self‑attention** 证明自注意力网络内部存在稀疏子网；③ **CLOSE** 通过“共享程度递进” curriculum 训练超参搜索网络；④ **SPSN** 用超像素原型和可靠性选择缓解 RGB‑Depth SOD 的跨模态差距；⑤ **DHL** 双分支（粗/细）与分阶段课表平衡长尾与主流谓词；⑥ **CDNet** 通过级联分解学习实现跨域少样本复合表情识别；⑦ **Knowledge‑guided Bidirectional Attention** 为 HOI 检测引入自上而下的知识驱动注意力。 |
| **3D 重建、姿态估计 & 多任务感知** | 7、15、20、23、30、35、46（未列出） | ① **Neural Inverse Rendering** 用渐进式高光谱基底解决 **un‑calibrated photometric stereo**；② **CA‑SpaceNet** 通过因果反事实分析消除背景干扰，实现空间目标 6 DoF 定位；③ **JPerceiver** 同时预测 **深度、VO、BEV**，通过跨视图几何变换传递尺度信息；④ **Mutual Adaptive Reasoning** 通过前向‑逆向循环实现单目多人 3 DoF 姿态的统一估计；⑤ **Consistency of Implicit & Explicit Features** 引入局部射线注意力和高斯位置编码，使单目 3D 检测的姿态表示保持一致；⑥ **DiffuStereo** 将扩散模型嵌入稀疏多视角立体匹配，达到几乎密集相机阵列的重建质量。 |
| **检测框架、特征金字塔改进 & 高效推理** | 8、18、27、34、41、44（未列） | ① **BagCAMs** 以区域局部分类器集合加权产生更完整的 CAM；② **You Should Look at All Objects** 通过辅助目标或改进金字塔结构让每层 backbone 能“看到”所有尺度；③ **QDMN** 用质量感知记忆动态筛选高质量帧，解决长视频分割漂移；④ **HOI** 中的 **Knowledge‑guided Top‑Down Attention** 与 **Bottom‑Up** 融合提升交互推理；⑤ **GLSGN** 通过局部/全局四路协同恢复实现 4 K 超高清图像修复。 |
| **网络结构创新、NAS 与轻量化** | 12、14、25、31、45（未列） | ① **Lottery Ticket for Self‑Attention** 揭示只需少量 SAM 连接即可保持性能；② **CLOSE** 通过共享程度递进的 Curriculum 学习更好地评估 One‑Shot NAS；③ **PlantXViT** 结合轻量卷积和 Vision Transformer，实现 0.8 M 参数的植物病害辨识并提供可解释的 Grad‑CAM 与 LIME；④ **Stochastic Attribute Modeling** 在人脸 SR 中将确定‑随机属性解耦，提升细节保真度。 |

> **总体趋势**  
> 1. **对抗安全** 与 **防御自监督** 的结合日趋成熟，尤其在高光谱、视频以及跨模态场景中出现。  
> 2. **跨模态融合** 不再局限于双模（视觉‑语言），出现 **三模态**（语言‑音频‑视觉）与 **因果/反事实** 推理的显性应用。  
> 3. **少样本 & 跨域** 研究正从“单一域迁移”转向 **跨域‑跨集**（CD‑CS‑FSL）与 **原型‑字典** 统一特征空间的更系统方法。  
> 4. **自注意力/Transformer** 已渗透至 **图像恢复、特征金字塔、RANSAC**、**视频异常检测** 等传统 CV 子领域，推动结构轻量化与计算效率提升。  
> 5. **因果推理、反事实分析** 开始在 6 DoF 目标姿态、HOI、道路场景图等任务中显现，用于消除干扰、提升鲁棒性与可解释性。  

以下对每篇论文进行**详细解读**，按上述热点分组展开。

---

## 二、对抗鲁棒性与安全评估

### 1. Towards the Desirable Decision Boundary by Moderate‑Margin Adversarial Training  (MMAT)  
- **问题**：传统对抗训练（AT）把决策边界向外拓宽过度，导致自然样本与对抗样本交叉(over‑lap)，自然准确率下降。  
- **方法**：引入 **Moderate‑Margin** 概念，只在自然样本上保持“适度”间距；生成更细粒度的对抗样本（通过更小扰动）并使用 **teacher‑logits** 进行软标签引导。  
- **结果**：在 **SVHN** 上实现同类最好 **自然准确率 + 对抗鲁棒性**（黑盒/白盒均优），说明中等边界能够兼顾两者。  

### 2. CARBEN: Composite Adversarial Robustness Benchmark  
- **问题**：现有鲁棒性评测多基于单一 **Lp** 范数扰动，忽略 **复合扰动（Composite Adversarial Attack, CAA）** 带来的更大搜索空间。  
- **贡献**：① 说明攻击顺序会显著影响最终图像；② 提供 **实时推理** 与参数配置工具；③ 搭建 **CAA leaderboard**，便于社区统一测试。  
- **意义**：推动评估从单一威胁模型向更真实的 **复合威胁** 迁移。  

### 3. Masked Spatial‑Spectral Autoencoders Are Excellent Hyperspectral Defenders (MSSA)  
- **任务**：高光谱图像（HSI）分类在面对对抗噪声时脆弱。  
- **技术**：  
  - **Mask‑sequence attention** 在光谱维度上随机遮掩，强化模型对缺失波段的鲁棒性。  
  - **Graph Convolutional Network**（可学习图结构）在空间上混合像素，扩散攻击冲击。  
  - 采用 **光谱重建** 为自监督前置任务，增强 **迁移防御** 能力。  
- **实验**：在三大 HSI 基准上超越现有防御方法，且对未见攻击仍具竞争力。  

### 4. NeFSAC: Neurally Filtered Minimal Samples  
- **场景**：RANSAC 需要在大量**最小样本**中估计几何模型，计算代价高且常出现噪声样本。  
- **创新**：训练轻量神经网络直接预测 **样本有效概率**（仅基于像素坐标），实现 **提前过滤**。采用 **不平衡训练** 与 **最小样本不变性** 设计。  
- **效果**：在 **USAC** 中嵌入后，运行时间 **提升 10 倍**，准确率仍保持或提升，且跨领域（自动驾驶 ↔ PhotoTourism）迁移无失效。  

### 5. Progress and limitations of deep networks to recognize objects in unusual poses  
- **研究**：构建合成 “异常姿态” 数据集，对比 38 种最新分类网络（CNN、ViT、对比学习等）。  
- **发现**：平均准确率下降 **≈30%**；只有在 **JFT‑300M** 规模训练的 **Noisy Student EfficientNet‑L2** 能将下降控制在 **14.5%**。  
- **结论**：单纯网络结构改进对姿态鲁棒性贡献有限，**数据规模** 与 **姿态多样性** 才是根本。  

---

## 三、图像恢复、去噪与超分辨率

### 1. RCRN: Real‑world Character Image Restoration Network via Skeleton Extraction  
- **关注**：真实场景字符图像的混合噪声（噪点、模糊、遮挡）不同于通用图像。  
- **模块**：  
  - **SENet**：提取字符 **骨架**（Skeleton），保持结构连贯并规范噪声分布。  
  - **CiRNet**：基于原图 + 骨架联合重建干净字符。  
- **数据**：自建 **1,606 张** 实际退化字符集。  
- **结果**：在该数据集上超越所有 SOTA 方法（定量 PSNR/SSIM、定性视觉）。  

### 2. CharFormer: A Glyph Fusion based Attentive Framework for High‑precision Character Image Denoising  
- **不足**：传统像素‑级去噪破坏字符 **glyph**，导致 OCR 下降。  
- **方案**：  
  - **Glyph‑Fusion**：并行任务学习 **glyph 特征** 并注入去噪主干。  
  - **Attention‑based global‑local** 交互提升盲去噪。  
- **实验**：在多公开字符降噪数据集上取得 **最高 PSNR/SSIM**，且 OCR 准确率提升明显。  

### 3. Structural Prior guided Generative Adversarial Transformers (SPGAT)  
- **目标**：低光照图像增强。  
- **架构**：  
  - **U‑Shaped Transformer**（全局非局部特征捕获）。  
  - **Structural Prior Estimator (SPE)**：提取图像结构，引导生成器细节恢复。  
  - **双判别器 + 跳连**：结构先验在判别器侧也参与对抗学习。  
- **创新**：**Parallel windows‑based Swin Transformer block** 进行层级特征聚合。  
- **性能**：在合成与真实低光数据集上均领先最新 SOTA。  

### 4. Dual Regression Learning for Lightweight Super‑Resolution  
- **挑战**：SR 任务映射空间极大，且高性能模型往往计算昂贵。  
- **双回归**：  
  - **正向**：LR → HR（传统 SR）。  
  - **逆向**：HR → LR（学习下采样核），形成 **闭环约束**，显著压缩搜索空间。  
- **压缩**：在 **通道层级** 与 **层数** 上使用 **dual‑regression loss** 指导剪枝，得到更轻量模型而不牺牲 PSNR。  

### 5. Stochastic Attribute Modeling for Face Super‑Resolution  
- **核心**：低分辨率面部图像对应多种可能的高分辨细节（不确定性）。  
- **设计**：  
  - 将 LR 信息分为 **确定属性** 与 **随机属性**。  
  - **Input Conditional Attribute Predictor** 只用 LR 预测部分 **活跃的随机属性**。  
- **效果**：在多人脸 SR 基准上显著提升细节保真度，避免常见的模糊输出。  

### 6. Global‑Local Stepwise Generative Network (GLSGN) for Ultra‑High‑Resolution Image Restoration  
- **难点**：4K 以上图像的恢复面临 **显存爆炸** 与 **标注稀缺**。  
- **策略**
