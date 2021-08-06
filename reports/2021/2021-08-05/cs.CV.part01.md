# 2021-08-05 · cs.CV · Part 1/1

> 论文数：52 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑08‑05 cs.CV 研究动态报告  
（共 52 篇论文，全文基于论文摘要撰写，未加入任何推测性内容）

---

## 一、整体热点概览  

1. **Transformer 与多模态推理**：大量工作把 Transformer 引入 3D、视频、图像‑文本等任务（如 **TransRefer3D、HybridNet、Dual‑GCN‑Transformer、SMCA‑DETR、Token‑Shift Transformer、VCLR**），体现了 “全局自注意力” 已成为跨模态、跨时空建模的主流工具。  
2. **域适应 / 泛化与长尾/开放集**：针对数据分布差异与类别不均衡，出现了 **GTR/LTR 纹理随机化、M2IOSR、ACE、WebFG‑496／WebiNat‑5089、MS‑KD、IDM** 等方法，显示社区正从“收集更多标注”转向“提升模型对未知域/少样本的鲁棒性”。  
3. **高效与轻量化**：**SMCA、Token‑Shift、GMPQ、Low‑Rank Prior (LORAC)、统一非局部块** 等方案在保持或提升精度的同时显著降低计算成本，表明在实际部署场景（移动端、边缘设备）中的需求越来越迫切。  
4. **安全、隐私与公平**：**Gait‑Crypto、Chroma‑Shift 攻击、Face Anti‑Spoof、Face‑Obfuscation Fairness** 等工作聚焦生物识别与对抗安全，凸显 AI 伦理与可解释性正在进入 CV 研究的核心议题。  
5. **3D 感知与重建**：**HAIS、VoxelTrack、Object‑Augmented RGB‑D SLAM、MFuseNet、Object‑Wake‑up、SimpModeling** 等覆盖点云实例分割、姿态估计、深度估计、单图三维建模等全链路，展现从“感知”到“交互/动画”一体化的趋势。  
6. **视频与时序建模**：**VCC (视觉填空)、HybridNet (common‑sense caption)、Token‑Shift、VCLR、SLAMP、Elaborative Rehearsal (ZSAR)** 等在异常事件检测、常识生成、动作预测等方向提出新颖的时序推理机制。  

下面按技术主题逐篇展开，先概括同类工作共性，再逐篇指出各自亮点与创新点。

---

## 二、3D 感知、重建与姿态估计  

| 论文 | 核心贡献 | 方法特点 | 任务/实验 |
|------|----------|----------|-----------|
| **Hierarchical Aggregation for 3D Instance Segmentation (HAIS)** | 首次在 ScanNet v2 达到 69.9% AP50，速度 410 ms/帧，无 NMS | 两阶段层级聚合：点聚合 → 集合聚合；后置子网络完成噪声点过滤与 mask 质量打分 | 点云实例分割（ScanNet、S3DIS） |
| **TransRefer3D** | 首个在 3D 细粒度视觉定位中使用 Transformer，提升 10.6% | 实体注意力 (EA) 与关系注意力 (RA) 结合的 Entity‑and‑Relation Contextual Block (ERCB) | 3D 视觉定位 (Nr3D、Sr3D) |
| **VoxelTrack** | 采用体素表示直接进行 3D 多人姿态估计与跟踪，摆脱 2D 关键点跨视图匹配 | 多分支网络同时输出 3D 姿态 + Re‑ID 特征；体素特征由多视图热图平均得到 | 多摄像头 3D 姿态估计（Shelf、Campus、CMU Panoptic） |
| **Object‑Augmented RGB‑D SLAM** | 用检测到的物体 6‑DoF 位姿构建对象地图，实现宽视角重定位 | 通过概率模型累计对象位姿，重定位时基于对象质心匹配 + PnP + ICP | 室内 SLAM、跨视角重定位 |
| **MFuseNet** | 多视差 (multiscopic) 深度估计系统，利用低价单目相机捕获同视差序列 | 两种融合方式：启发式 + 学习式；局部/全局一致性正则 (CGL) | Middlebury、真实机器人深度估计 |
| **Object‑Wake‑up** | 单张图片生成可动画的 3D 通用对象并自动绑定骨骼 | 先重建 3D 网格 → 基于多头隐式函数预测骨骼概率场 | 合成与真实数据集上的 3D 重建与骨架预测 |
| **SimpModeling** | 基于草图的 3D 动物头部建模系统，分两阶段实现形状与细节控制 | 粗形状阶段：草图→全局约束；细节阶段：草图→表面雕刻；全程使用隐式场 | 动画艺术家交互建模，提供高质量 3D 动物头模型 |

**共性与趋势**  
- **层级/融合思路**：HAIS 的点→集合层级聚合、MFuseNet 的局部/全局纹理随机化、SimpModeling 的粗/细两阶段，都在尝试把“细粒度信息”与“全局上下文”以层级方式组合，从而提升对复杂 3D 结构的鲁棒感知。  
- **Transformer 取代传统图网络**：TransRefer3D 用纯 Transformer 实现实体‑关系跨模态对齐，说明在点云这类排列不敏感的数据上，Transformer 正逐步取代动态图网络。  
- **从感知到交互**：Object‑Wake‑up、SimpModeling 把 3D 重建与后续动画/交互功能直接对接，标志着“感知 → 生成 → 交互”一体化的研究路线正在萌芽。  

---

## 三、视频理解与时序建模  

| 论文 | 核心贡献 | 方法特点 | 任务/实验 |
|------|----------|----------|-----------|
| **Video Abnormal Event Detection by Learning to Complete Visual Cloze Tests (VCC)** | 将教育中的 cloze test 引入视频异常检测，实现精确且全局的事件定位 | 通过在时空立方体 (STC) 中随机遮挡帧块并预测其外观+光流；多层次（定位‑事件‑模型‑决策）提升 | 异常事件检测（多数据集） |
| **Hybrid Reasoning Network (HybridNet) for Video‑based Commonsense Captioning** | 同时生成事件描述及属性/效果/意图三类常识性句子 | 语义层多任务学习 + 记忆‑路由多头注意力 (MMHA) 实现单网络生成所有信息 | 大规模 Video‑to‑Commonsense 基准 |
| **Token Shift Transformer** | 零参数、零 FLOPs 的时间建模模块，显著降低 Transformer 对视频的计算量 | 将部分 class token 在相邻帧间来回位移，实现隐式时间关联 | Kinetics‑400、EGTEA‑Gaze+、UCF‑101 |
| **Video Contrastive Learning with Global Context (VCLR)** | 引入全局段落级对比学习并加入时间顺序正则，克服短时局部对比的局限 | 以视频段 (segment) 为正样本；全局上下文提高鲁棒性 | 动作分类、定位、检索（5 数据集） |
| **Elaborative Rehearsal for Zero‑shot Action Recognition** | 用自然语言描述（ELABORATIVE DESCRIPTION）和对象概念提升 ZSAR 语义对齐 | 将每个动作类展开为句子；引入视频中对象概念作为辅助 | 三个 ZSAR 基准 + 新 Kinetics ZSAR 协议 |
| **SLAMP (Stochastic Latent Appearance and Motion Prediction)** | 将运动历史显式建模为随机过程，同时预测外观 & 动作 | 运动历史的显式嵌入提升多帧一致性；在两大自动驾驶数据集上显著领先 | 视频预测（通用 + 自动驾驶） |

**共性与趋势**  
- **利用遮挡/填空构造学习信号**：VCC 首创视觉 Cloze Test，显示通过主动“缺失”信息来强化模型对时空语义的学习是一条可行路径。  
- **轻量化时序建模**：Token Shift 通过几乎不增加计算成本的 token 位移实现时间建模，为视频 Transformer 的实用化提供了新思路。  
- **跨模态常识生成**：HybridNet 的语义层‑词层双重推理、Elaborative Rehearsal 的文本‑视频联合表示，均体现了“从单一动作标签向更丰富的语义描述迁移”的趋势。  

---

## 四、图像/文本生成与多模态推理  

| 论文 | 核心贡献 | 方法特点 | 任务/实验 |
|------|----------|----------|-----------|
| **Dual Graph Convolutional Networks with Transformer and Curriculum Learning for Image Captioning** | 首次将对象层 GCN 与图像层 GCN 结合，并配合 curriculum learning | 对象图捕获空间关系，图像层捕获相似图像上下文；交叉审阅模块决定难度 | MS‑COCO（BLEU‑1 82.2，BLEU‑2 67.6） |
| **HybridNet**（见上） | 端到端生成电影级通用常识描述 | 多常识联合学习 + 记忆‑路由注意力 | Video‑to‑Commonsense 基准 |
| **Sketch Your Own GAN** | 通过用户绘制的草图对已有 GAN 权重进行局部调节，实现“一键定制” | 跨域对抗损失 + 多种正则保持原始多样性 | 生成符合草图约束的图像（形状/姿态） |
| **Alleviating Mode Collapse in GAN via Diversity Penalty Module (DPM)** | 可插拔的多样性惩罚模块，显著抑制模式崩溃 | 在特征空间用归一化 Gram 矩阵度量相似度；在多任务（生成、数据增广、域翻译）上验证 | 2D 合成、MNIST、Fashion‑MNIST、CIFAR‑10、CelebA 等 |
| **Webly Supervised Fine‑Grained Recognition (WebFG‑496 / WebiNat‑5089)** | 发布两套大规模 web‑labelled细粒度数据集；提出 Peer‑learning 方法 | 利用免费网络图片并通过对比学习进行噪声过滤 | 鸟类、航空器、汽车等 200–5089 类 |
| **Attention‑based Fusion of Semantic Boundary and Non‑Boundary Information** | 首次把边界特征直接嵌入分割主干，通过注意力门实现信息融合 | 双流 Y‑model + 语义融合门 | CityScapes、CamVid、Pascal Context、Mapillary Vistas |

**共性与趋势**  
- **图结构与 Transformer 融合**：Dual‑GCN、HybridNet、SMCA‑DETR 等把图卷积的局部结构信息与 Transformer 的全局自注意相结合，形成了 “图‑Transformer” 混合架构的热点。  
- **从大数据到弱监督/网络自适应**：WebFG 数据集的推出以及 Peer‑learning 的轻量化方案，展现了社区对 “少标注、低成本” 训练的浓厚兴趣。  
- **用户可交互生成**：Sketch‑GAN 与 DPM 直接让用户或下游任务控制生成多样性，预示生成模型正向更可控、可编辑方向发展。  

---

## 五、域适应 / 泛化 / 长尾 / 开放集  

| 论文 | 核心贡献 | 方法特点 | 任务/实验 |
|------|----------|----------|-----------|
| **Global and Local Texture Randomization (GTR / LTR) for Synthetic‑to‑Real Semantic Segmentation** | 两种纹理随机化 + 一致性正则 (CGL) 有效提升 SRSS 泛化 | GTR 随机化全局纹理；LTR 在局部区域局部随机化 | GTA5 / SYNTHIA → Cityscapes / BDDS / Mapillary |
| **M2IOSR (Maximal Mutual Information Open Set Recognition)** | 仅用编码器通过最大化输入‑特征互信息实现开放集识别 | 多尺度互信息最大化 + KL‑约束使特征服从类条件高斯 | 多个 OSR 基准（实现 SOTA） |
| **ACE (Ally Complementary Experts) for Long‑Tailed Recognition** | 单阶段多专家训练，消除 “
