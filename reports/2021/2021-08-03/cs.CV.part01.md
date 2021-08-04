# 2021-08-03 · cs.CV · Part 1/1

> 论文数：31 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑08‑03 cs.CV 当日研究动态报告**  
（共 31 篇论文，全部基于摘要原文，未做任何捏造）

---

## Ⅰ. 当日热点方向概览

| 方向 | 代表性论文（编号） | 关键驱动 | 主要突破 |
|------|-------------------|----------|----------|
| **高效神经网络结构 / 轻量化 Vision Transformer** | 1、14、26、29、24、20 | 资源受限的部署、实时推理、模型通用性 | 通过 **Elastic Architecture Search**、**慢‑快 token 演化**、**渐进采样**、**紧凑自注意力** 等手段，在不显著牺牲精度的前提下将 FLOPs/参数量削减 4‑10 倍，实现亚秒级结构搜索或 0.1 s 内模型定制。 |
| **弱标注 / 弱监督视觉任务** | 5、11、17、30、25、10（半监督） | 标注成本高、数据噪声、真实场景多样性 | 融合 **深层特征+视觉 Transformer**、**自适应 Affinity Loss**、**可学习的 Bounding‑Box Adjuster**、**前景学习（WSFL）**，显著提升 **Weakly‑Supervised Semantic Segmentation** 与 **WSOD** 的 mIoU / mAP，且多数方法支持 **端到端** 训练，无需多阶段后处理。 |
| **图结构 / 人体动作建模** | 6、19、7 | 骨架图不规则、时空依赖、跨任务（识别+预测） | 提出 **三种 Skeleton Split**、**非局部 GCN + LSTM**、**混合注意力（RAIN）**，在 NTU‑RGB+D、Human3.6M 等基准上取得更稳健的训练收敛与更高的预测精度。 |
| **人脸 / 生物特征识别在低质/跨光谱条件下** | 4、18、22 | 低分辨率、跨光谱、软最大归一化局限 | **Rival‑Penalized Competitive Learning**、**二分类框架 SphereFace2**、**跨谱、跨分辨率的 GAN**，在低分辨率人脸和跨光谱虹膜数据上把 **误差率** 降低至前沿水平。 |
| **跨域 / 迁移学习** | 21、24、22 | 颜色‑3通道 → 多光谱、缺少源数据、跨光谱匹配 | **Domain Adaptor**（线性投影、Multi‑view），**Generalized Source‑Free DA**（局部结构聚类 + 稀疏域注意力），**cGAN / cpGAN** 跨谱相位恢复，均展示在小样本或无标签目标域下的 **可解释适应** 能力。 |
| **生成模型与特殊数据** | 2、3、12、16、27、15、23 | 数据稀缺、向量图、3D 着色、虚拟试衣、音乐记谱 | **AGAR 微生物数据集**、**CanvasVAE**、**Cycle‑Consistent Inverse GAN**、**HyperColor**、**Flag/RNN Decoder**、**YOLOv3 + 速成堆肥**、**SPG‑VTON**，为各自细分应用提供 **首个公开基准** 与 **可复制生成管线**。 |
| **可解释性 / 可靠性** | 9、25、20 | 何为模型失误、OOD 检测、稀疏表示推理 | **Parameter‑Space Saliency**、**ObsNet+Local Adversarial Attack**、**稀疏编码 vs ICA**，分别从 **参数层面、输入层面、稀疏度层面** 给出可视化与诊断手段。 |
| **自监督 / 统一训练框架** | 28、29 | 大模型训练成本、注意力瓶颈 | **solo‑learn** 开源自监督库、**Armour** 紧凑自注意力模块，兼容现有 ViT 结构，帮助研究者在有限算力下快速复现 SOTA。 |
| **实际业务应用** | 8、13、15 | 社交媒体热点预测、康复动作评估、城市垃圾分类 | 通过 **社交 + 视觉特征** 预测 Flickr 30 天热度、**动作正确性分类**、**YOLOv3 + rapid composting**，展示 CV 在 **非学术** 场景的落地潜力。 |

> **总体趋势**：2021 年 8 月的 CV 研究围绕 **“高效、可部署、弱标注、跨域、可解释”** 四大需求展开，既有算法层面的创新（如 EAS、Evo‑ViT、RAIN），也有数据/工具层面的支撑（AGAR、solo‑learn、CanvasVAE）。此外，跨模态生成与实际业务的结合继续深化，显示出 CV 正向 **工业落地** 的方向推进。

---

## Ⅱ. 代表性工作深度解析

### 1. 高效网络结构与 Vision Transformer 加速

| 论文 | 创新点 | 关键技术细节 | 实验结果 | 对行业意义 |
|------|--------|--------------|----------|------------|
| **[1] Elastic Architecture Search (EAS)** | **一次前向即可生成多种专属网络**，针对“超类 + 资源约束”动态变化的部署场景。 | - 训练阶段使用 **Superclass Dropout**，在大的 over‑parameterized 网络中随机屏蔽特定超类，使网络在推理时对缺失的超类保持鲁棒。<br>- **Architecture Generator** 只需一次前向即可输出子网络结构。 | 在 ImageNet‑10 上，Top‑1 提升 1.3%（相同 361M #MAdds），搜索时间 **0.1 s** 完成 50 种部署。 | 为边缘设备、IoT 场景提供 **即插即用** 的模型定制能力，显著降低 NAS 成本。 |
| **[14] Evo‑ViT (Slow‑Fast Token Evolution)** | 通过 **全局类注意力** 实现 **实例级 token 选择**，随后 **慢‑快更新**（重要 token 走完整 transformer，次要 token 只做轻量更新），保持空间结构。 | - 不依赖预训练的 token 剪枝；<br>- 兼容 **flat** 与 **deep‑narrow** ViT 结构；<br>- 训练从零开始即可使用。 | 与原始 ViT 相比，Top‑1 ↑ 3.8% ，参数量 ↓≈4×，FLOPs ↓≈10×（在 ImageNet 训练）。 | 为 **资源受限** 环境（移动端、嵌入式）提供 **高效且易训练** 的 ViT 方案。 |
| **[26] Vision Transformer with Progressive Sampling (PS‑ViT)** | **迭代采样**：每层 Transformer 根据当前特征预测采样偏移，逐步聚焦关键区域；采样过程可微分。 | - 采用 **可学习的 offset 预测网络**；<br>- 通过多轮采样逐步删减无关背景。 | 在 ImageNet 上 Top‑1 提升 3.8%，参数量约 ¼，FLOPs 降至 0.1×。 | 与 EAS 类似，实现 **“看哪里”** 的自适应注意，适用于 **高分辨率图像** 与 **实时推理**。 |
| **[29] Armour – 紧凑自注意力** | 在已有 **子二次注意力近似** 基础上，进一步 **去冗余**、**提升效率**，并能 **即插即用** 于各类 ViT（包括最新的 Swin、DeiT）。 | - 通用的 **Attention Compression** 模块；<br>- 兼容 **多种注意力变体**（如 Performer、Linformer）。 | 生成的模型在 **准确率、模型体积、吞吐量** 三项指标上均优于同类 ConvNet。 | 为 **大模型压缩** 与 **部署** 提供统一的注意力层改造方案。 |
| **[24] Generalized Source‑Free DA (G‑SFDA)** | 只持有 **目标域无标签数据**，而且 **保持源域性能**，通过 **局部结构聚类 (LSC)** 与 **稀疏域注意力 (SDA)** 双管齐下。 | - LSC 把目标特征按局部相似度聚类；<br>- SDA 为每个通道生成二进制掩码，对不同域激活不同子网络，同时约束梯度防止遗忘。 | VisDA 上目标域 85.4%（SOTA），同时保留源域精度。 | 对 **安全/隐私受限** 场景（如医疗、金融）尤为重要，提供 **单模型多域** 解决方案。 |

**科普解释**：这些方法本质上在回答“**同一块硬件能同时跑多少种不同模型**？”或者“**同一模型在不同资源限制下该怎么变小而不变差**？”的问题。EAS 通过在训练时让网络学会“把不需要的类别丢掉”，随后在推理时只挑选出适合当前资源的子网络；Evo‑ViT、PS‑ViT、Armour 则在 **注意力计算** 这一步先挑关键信息，再只在关键信息上做重计算，从而省下大量算力。

---

### 2. 弱标注/弱监督视觉任务

| 论文 | 目标任务 | 方法亮点 | 实验提升 |
|------|----------|----------|----------|
| **[5] Dynamic Feature Regularized Loss** | Scribble‑level **Weakly‑Supervised Semantic Segmentation** | - 同时使用 **浅层颜色/空间特征** 与 **深层 Transformer 特征**，两者 **动态更新**；<br>- 引入 **Feature Consistency Head** 让特征关系自监督学习。 | 与前沿方法相比 **mIoU ↑ >6%**，且全端到端训练，无需多阶段。 |
| **[11] Adaptive Affinity Loss** | Image‑level **Weakly‑Supervised Semantic Segmentation** | - **单阶段** 融合 **自适应 Affinity Loss** 与 **Label Reassign Loss**，后者缓解伪标签错误的过拟合。 | 在 PASCAL VOC 2012 上超越多数多阶段方法，接近最优。 |
| **[17] LBBA‑Boosted WSOD** | **Weakly‑Supervised Object Detection**（仅图像标签） | - 从 **辅助全标注数据集** 学习 **可学习的 Bounding‑Box Adjuster (LBBA)**（类无关），随后仅用 LBBA 与弱标注数据进行微调。<br>- 使用 **EM‑like 多阶段** 训练与 **masking 策略**。 | 在 VOC07 上 mAP 55.7%（新 SOTA），且不泄漏源数据。 |
| **[30] Weakly Supervised Foreground Learning (WSFL)** | 同时提升 **WSOL** 与 **WSOD** | - 生成 **伪框 → 前景掩码**，无需任何定位标注；<br>- 前景掩码在后续任务中直接使用。 | CUB WSOL 72.97%（最高），VOC07 WSOD 55.7%（同上）。 |
| **[25] ObsNet + Local Adversarial Attacks** | **Out‑of‑Distribution (OOD) 检测** 于语义分割 | - 将 OOD 检测 **解耦** 于分割网络，观察整个网络内部；<br>- 使用 **局部对抗攻击** 合成 OOD 样本，聚焦盲点。 | 在三大数据集上实现 **速度+精度双领先**。 |
| **[10] I3CL** | **Arbitrary‑shaped Scene Text Detection**（弱监督+半监督） | - **Intra‑Instance** 多感受野卷积学习字符与空隙特征；<br>- **Inter‑Instance** Transformer 与全局上下文模块捕获实例间依赖；<br>- **半监督** 通过伪标签 ensemble。 | ICDAR2019‑ArT F‑measure 77.5%（榜首），Total‑Text 86.9%。 |

**科普解释**：标注 **每个像素** 或 **每个框** 的成本极高，研究者尝试看 **更少的标注**（只要一张图的标签、甚至只是一笔涂鸦）就能训练出强大的模型。本文中的工作通过 **动态特征正则化**、**自适应相似度学习**、**可学习的框校正器** 等手段，让机器在“看不清楚的”情况下仍能找出 **物体/文字所在**，并且在 **跨场景 OOD 检测** 中保持高效。

---

### 3. 人体骨架图与时空动作建模

| 论文 | 任务 | 方法概述 | 关键贡献 |
|------|------|----------|----------|
| **[6] Skeleton Split Strategies** | 基于 **ST‑GCN** 的动作识别 | 提出 **全距分割 (Full Distance Split)**、**连接分割 (Connection Split)**、**索引分割 (Index Split)** 三种标签映射策略，取代原有不稳定的划分方式。 | 在 NTU‑RGB+D 与 Kinet
