# 2021-08-25 · cs.CV · Part 1/1

> 论文数：46 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑08‑25 cs.CV 研究动态报告**  
（共 46 篇论文，涵盖对象检测、持续学习、NAS、少样本学习、生成模型、深度估计、跨模态翻译、医学影像、视觉安全等热点方向）

---

## 1. 持续学习与真实在线检测基准  

### 1.1 代表性工作  
- **Wanderlust: Online Continual Object Detection in the Real World**  
  - **贡献**：首次提供面向 **在线持续学习** 的目标检测基准——**Objects Around Krishna (OAK)**，来源于 9 个月、约 17.5 小时的 egocentric 视频（KrishnaCAM），含 105 类、80 条视频片段、完整的边界框标注。  
  - **创新点**：  
    1. 数据分布随时间自然漂移，模拟真实生活中“先见”与“新类别出现”的情形。  
    2. 引入 **catastrophic forgetting** 与 **online performance** 两类全新评价指标。  
    3. 基准配备多种在线学习基线（如基于经验回放的检测器），为以后算法提供可比对的起点。  
  - **实验**：在 OAK 上，现有在线检测方案仍出现显著遗忘，表明该基准对算法鲁棒性提出了更高要求。  

### 1.2 趋势解读  
- **从离线、固定数据集转向“流式‑非平稳”** 场景；研究者需要在 **记忆‑适应** 与 **实时推理** 之间取得平衡。  
- 未来可能出现 **轻量级记忆模块**、**不依赖显式回放的正则化**（如基于假设空间约束）的持续学习方法。

---

## 2. 神经体系结构搜索（NAS）与轻量化模型  

| 论文 | 关键技术 | 数据集/任务 | 亮点 |
|------|----------|------------|------|
| **iDARTS: Improving DARTS by Node Normalization and Decorrelation Discretization** | 在搜索阶段加入 **Node Normalization** ，在离散化阶段依据 **输出相似度 + 去相关操作** 进行近似 | CIFAR‑10 / ImageNet | 解决 DARTS 随训练 epoch 增多出现的 **不稳定/性能退化**，在 0.2 GPU‑day（CIFAR‑10）和 1.9 GPU‑day（ImageNet）内取得 2.25 % 与 24.7 % 错误率，展示更强的 **鲁棒性** 与 **泛化**。 |
| **LiDNAS: Lightweight Monocular Depth with a Novel Neural Architecture Search Method** | 基于 **Assisted Tabu Search** 的高效搜索；在预定义 backbone 上限定搜索空间规模 | NYU‑Depth‑v2、KITTI、ScanNet | 在搜索时间与 **模型体积**（7%‑500% 更小）之间实现最佳折中，深度估计精度超越已有 NAS 方法。 |
| **Transformer for Single Image Super-Resolution (ESRT)** | **Hybrid** 结构：轻量级 CNN Backbone (LCB) + 轻量 Transformer Backbone (LTB)；引入 **Efficient Multi‑Head Attention (EMHA)** | 多个 SR 基准（包括 DIV2K） | 在保持 **竞争力的 PSNR/SSIM** 的同时，把显存占用从 16,057 MB 降至 4,191 MB，展示 Transformer 在 **计算/显存友好** 方向的可行路径。 |

### 趋势解读  
- **效率‑鲁棒并重**：iDARTS 通过节点归一化解决搜索不稳定；LiDNAS 通过搜索策略降低搜索成本；ESRT 通过轻量 Transformer 兼顾性能与资源。  
- **未来方向**：结合 **持续学习** 与 **NAS**（搜索能够适应数据流的结构），以及 **多任务/多模态** 统一搜索空间的探索。

---

## 3. 目标检测的进阶设计  

### 3.1 统一主题  
多数工作聚焦 **检测精度‑尺度/不确定性/属性分离** 三大难点：  
- **尺度自适应**（SCWS + AIoU、DDSSD）  
- **不确定性建模**（UADET）  
- **属性/特征解耦**（Feature Entanglement Reduction、GlassNet）  
- **弱监督/伪标签提升**（PGTRNet）  

### 3.2 论文概览  

| 编号 | 标题 | 核心方法 | 数据集/指标 | 关键成果 |
|------|------|----------|--------------|----------|
| **3** | Layer-wise Customized Weak Segmentation Block and AIoU Loss for Accurate Object Detection | **SCWS** （像素层级弱分割块）+ **AIoU**（自适应 IoU loss） | PASCAL VOC / MS‑COCO | 在 COCO 上取得显著 AP 提升，尤其对 **小目标** 与 **尺度不均** 场景表现更佳。 |
| **5** | Localization Uncertainty-Based Attention for Object Detection | 预测 **四向高斯不确定性** + **UAM**（不确定性注意力模块） | MS‑COCO | 采用 ResNeXt‑101‑DCN 作为骨干，单模型单尺度 **AP=48.3%**，创下当时 *anchor‑free* 检测器的 SOTA。 |
| **16** | Detecting Small Objects in Thermal Images Using Single-Shot Detector | **DDSSD**：膨胀卷积 + 反卷积的特征融合 | PASCAL VOC‑2007 / MS‑COCO / FLIR Thermal | 对 **小目标**（尤其热成像）提升 10.5% AP，保持 41 FPS，展示了轻量化设计与多尺度融合的协同效应。 |
| **19** | GlassNet: Label Decoupling‑based Three‑stream Neural Network for Robust Image Glass Detection | **标签解耦**（内部‑扩散、边界‑扩散）+ **三流网络**+ **多尺度交互扩张** | 专用玻璃检测数据集 | 在透明玻璃检测上显著提升边界清晰度，克服 “背景‑前景混淆”。 |
| **40** | PGTRNet: Two‑phase Weakly Supervised Object Detection with Pseudo Ground Truth Refinement | 多框伪标注 + **在线 PGT 精炼**（无需额外参数） | PASCAL VOC‑2007 | 在 WSOD 基线上提升 **2.1 % mAP**，实现了 **弱监督** 与 **全监督检测器** 的更好耦合。 |
| **43** | Improving Object Detection and Attribute Recognition by Feature Entanglement Reduction | **双流**（类别流 + 属性流）共享 ROI，特征解耦 | VG‑20（Visual Genome 子集） | 同时提升 **检测** 与 **属性** 预测，证实 **特征分离** 对多任务检测的价值。 |
| **5**（同上） | UADET 方案（已列） |
| **41**（补充） | A Riemannian Framework for Analysis of Human Body Surface | 并非检测，但提供 **形状空间度量**，可为 **姿态‑检测** 提供几何先验。 |

### 3.3 共同趋势  

1. **从“anchor‑hard”向 ****特征‑自适应**、**不确定性‑感知** 转变。  
2. **小目标/热成像** 仍是实用场景的瓶颈，特征融合（膨胀 + 反卷积）与 **像素级弱分割** 是提升手段。  
3. **弱监督** 通过 **伪标注精炼** 与 **特征解耦** 正在缩小与全监督的差距。  

---

## 4. 对抗样本与模型鲁棒性  

| 编号 | 论文 | 方法 | 主要发现 |
|------|------|------|----------|
| **4** | Improving Visual Quality of Unrestricted Adversarial Examples with Wavelet‑VAE | 使用 **Wavelet‑VAE** 重建图像，修改潜在向量产生 **无约束**（不受 Lp 限制）对抗样本 | 在 ImageNet 上生成的对抗样本视觉质量高、对人类几乎不可感知。 |
| **25** | Adversarially Robust One‑class Novelty Detection | **PrincipaLS**：在潜在空间中学习增量式 **主成分**，对潜在向量进行 **purify**，抑制对抗噪声 | 在 8 种攻击、5 个数据集、7 种检测器上均显著提升鲁棒性，证明 **潜在空间约束** 对单类检测尤为有效。 |

### 趋势  
- 对抗研究正从 **扰动‑受限**（L∞、L2）向 **生成‑感知**（VAE/Flow）迁移，强调 **视觉自然度**。  
- 对 **单类/异常检测** 的防御逐步从 **输入层** 移向 **特征/潜在层**，利用 **主成分**、**正则化** 加强模型稳健性。

---

## 5. 视频与时序视觉：超分辨、去噪、姿态预测  

| 编号 | 论文 | 关键技术 | 任务 |
|------|------|----------|------|
| **6** | Memory‑Augmented Non‑Local Attention for Video Super‑Resolution | **跨帧非局部注意力**（无需对齐）+ **记忆‑增强模块** | 从 LR 视频生成 HR 视频，尤其对 **大运动** 视频表现出色。 |
| **30** | Multiscale Spatio‑Temporal Graph Neural Networks for 3D Skeleton‑Based Motion Prediction | **多尺度时空图** + **图‑注意力门控 GRU** | 预测 3D 骨骼未来姿态，短/长时段均超过 SOTA。 |
| **45** | Robust High‑Resolution Video Matting with Temporal Guidance | **循环网络** 捕获时序信息 + **双任务（matting + segmentation）** 训练 | 4K 76 FPS、HD 104 FPS 的实时人像抠图，显著提升 **帧间一致性** 与 **鲁棒性**。 |
| **34** | Automatic Feature Highlighting in Noisy RES Data With CycleGAN | **CycleGAN**（无配对）在 **噪声‑RES** 与 **清晰‑RES** 两域上学习 | 自动突出冰层边界，降低手工滤波对结构信息的破坏。 |
| **38** | Blind Image Decomposition | **BIDeN**（通用盲分解网络）+ 多任务基准（雨、阴影、反射等） | 将混合图像分解为未知成分，为雨天图像、阴影等后处理提供新思路。 |
| **35** | Fully Non‑Homogeneous Atmospheric Scattering Modeling with CNN for Single Image Dehazing | **FNH‑ASM**（像素级 ALF 与 ASC）+ **beta‑Loss / D‑Loss** 针对关键像素 | 在浓雾/非均匀雾环境下显著提升去雾质量。 |

### 趋势解读  
- **时序信息的显式建模**（非局部注意力、图神经网络、循环结构）正成为提升 **视频 SR**、**姿态预测**、**视频抠图** 的关键。  
- **跨域生成（CycleGAN）** 与 **盲分解** 为 **噪声‑强** 场景提供了无需精确配对的解决方案。  
- **物理模型的深度融合**（如 FNH‑ASM）在去雾、去噪等低层视觉任务中展现出更好的泛化。

---

## 6. 模型可解释性  

| 编号 | 论文 | 方法 | 结论 |
|------|------|------|------|
| **7** | Understanding of Kernels in CNN Models by Suppressing Irrelevant Visual Features in Images | 通过 **保持目标 kernel 激活 / 抑制同层其它 kernel** 的优化，使输入仅保留与目标 kernel 相关的视觉信息 | 与 Grad‑CAM、DeepDream 等工具相比，能够更 **精准**、**独占** 地展示单个 kernel 的感受野，帮助研究者解读网络内部特征。 |

### 趋势  
- 解释方法从 **后置可视化** 向 **主动干预**（抑制干扰特征）转变，提供更具 **因果解释** 的视角。

---

## 7. 少样本 / 原型学习  

| 编号 | 论文 | 方法 | 数据集 | 亮点 |
|------|------|------|--------|------|
| **9** | Learning Class‑level Prototypes for Few‑shot Learning | **Episodic Prototype Generator**，学习生成对 **离群样本** 鲁棒的原型 | miniImageNet、tieredImageNet、cross‑domain (CUB) | 与传统平均原型相比提升 2‑3% 以上，展示 **原型生成** 的潜力。 |
| **33** | Deep few‑shot learning for bi‑temporal building change detection | **Monte Carlo Dropout** + **Few‑shot** 设定，对建筑变化检测进行小样本学习 | 小规模双时相高分辨率遥感数据 | 证明 **few‑shot** 在遥感变化检测中可大幅降低标注成本。 |
| **34**（CycleGAN）| — | — | — | 为噪声 RES 提供 **跨域** 学习思路，虽非少样本但涉及 **数据不足** 场景的跨域补全。 |

###
