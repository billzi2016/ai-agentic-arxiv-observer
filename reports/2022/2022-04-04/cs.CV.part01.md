# 2022-04-04 · cs.CV · Part 1/1

> 论文数：59 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑04‑04 计算机视觉 (cs.CV) 当日研究动态报告  
**共计 59 篇论文**（第 1/1 部分），涵盖了 **生成模型、跨域适应、轻量化检测、稀疏/低位数网络、三维感知、视觉‑语言、多模态交互、时序建模、以及工业/社会应用**等多个前沿方向。以下报告遵循 **“热点方向 → 代表性工作 → 方法细节 → 实验与趋势”** 的结构，对每篇论文的核心贡献、方法特点、任务场景以及实验设置进行完整归纳，并在可能的情况下对同一方向的多篇工作进行对比分析。

---

## 1. 热点方向概览  

| 序号 | 方向 | 代表性工作（论文编号） | 关键技术关键词 |
|------|------|------------------------|----------------|
| 1 | **概率/距离度量在图像生成与比较中的新表述** | 1、11 | Convolution‑Sliced Wasserstein (CSW)、Generative Cellular Automata、稀疏 voxel embedding |
| 2 | **轻量化网络与算力‑效率平衡** | 4、7、47、36、57 | 标准卷积 vs depthwise、软阈值 ternary、Multi‑Axis Attention、Fog‑invariant特征、轻量化YOLO/Faster‑RCNN |
| 3 | **跨域/跨模态自监督及无标签学习** | 2、5、12、24、31、44、52 | 重建损失变换、Co‑Teaching、记忆‑关联桥、Transferability Metrics 稳定性、Domain‑Generalization、对象永存记忆 |
| 4 | **三维感知、场景完成与姿态估计** | 6、11、14、15、20、35、37、53、54、58 | 神经渲染、概率隐式完成、深度‑辅助 VO、姿态‑硅影适配、Ray‑based MVS、对象级深度恢复 |
| 5 | **稀疏/低位数网络与模型压缩** | 7、18、38、39 | Soft‑Threshold Ternary、Capsule‑Entropy‑剪枝、CapsNet‑EEG、Implicit Periodic Field |
| 6 | **Transformer 与注意力在稠密/时序任务中的扩展** | 8、9、21、28、41、42、46、47、40 | 动态焦点查询、BatchFormerV2、几何鲁棒阈值、常识感知跨模态对齐、长记忆 TALLFormer、S4‑Transformer、手部交互热点、MaxViT、Multi‑Modal MAE |
| 7 | **多任务/多模态统一学习** | 13、22、30、33、34、45、48、49、50、55、56 | FoV‑Extrapolation、PID‑tiny 计数、无监督 Siamese 跟踪、上下文‑元学习跟踪、层次‑Transformer DVAE、Hand‑Implicit LISA、视觉‑音频记忆、Lip‑to‑Speech GAN、解释性 Meme 检测、模拟‑真实作物行检测、轻量行人过街预测 |
| 8 | **视觉语言、个性化和可解释性** | 44、50、51、52 | Personalized V&L 词向量、 hateful meme 解释、儿童人脸纵向研究、对象永存记忆自监督 |
| 9 | **应用导向的工业/社会系统** | 43、58、59 | 单张图深度‑估计社交距离、Monocular Badminton 轨迹、液压挖掘机全景监控 |

> **总体趋势**  
> 1. **自监督与无标签学习** 正在向“单帧、单模态”甚至“无任何标注”延伸（如 2、5、12、30、52），体现了对数据成本的深度关注。  
> 2. **轻量化+高效注意力**（如 4、7、47、41、42）成为部署关键，尤其在移动端/嵌入式场景获得显著进展。  
> 3. **生成式模型的概率化**（11）与 **多视角/稀疏体素的高效深度推断**（20、35）共同推动了大尺度三维感知的可扩展性。  
> 4. **跨模态记忆桥接**（12、48）以及 **多模态预训练**（40）揭示了在语言、音频、视觉之间共享表征的潜在价值。  
> 5. **Transformer 结构的多维扩展**（8、9、41、42、47）依旧是推动视觉任务突破的主力，尤其是对 **稠密预测、长时序、跨图像尺度** 的适配。  

---

## 2. 代表性工作详细剖析  

### 2.1 概率/距离度量新方法  

| 论文 | 核心贡献 | 方法细节 | 实验场景 |
|------|----------|----------|----------|
| **[1] Revisiting Sliced Wasserstein on Images** | 将 **Sliced Wasserstein (SW)** 从向量化改为基于 **卷积算子** 的切片方式，提出 **Convolution‑Sliced Wasserstein (CSW)** 以及 **stride、dilation、非线性激活** 等变体。 | - 通过卷积滤波器直接在图像上进行切片，避免向量化导致的空间信息丢失。<br>- 分析 CSW 的 **度量性、样本复杂度、计算复杂度**，并与传统 SW 进行理论关联。 | 在 **图像概率测度比较** 与 **深度生成模型（GAN/Flow）训练** 上，CSW 展现出比传统 SW 更佳的度量与生成质量。 |
| **[11] Probabilistic Implicit Scene Completion** | 首次把 **生成 Cellular Automata** 迁移到 **大尺度 3D 场景** 的 **连续几何** 完成任务，提出 **稀疏体素嵌入 (Sparse Voxel Embedding)** 进行多模态生成。 | - 每个被占据体素携带 **潜在代码**；<br>- 通过变分下界 (ELBO) 最大化证明生成过程是合法的概率模型；<br>- 逐块增量生成，支持 **大规模稀疏场景**。 | 在有大量缺失的真实扫描上生成 **多样化、可信** 的场景，整体性能超越确定性完成模型，即使在缺失程度低时仍有优势。 |

**共性分析**：两篇工作均强调 **概率建模** 与 **高效计算**（CSW 用卷积降低向量维度；稀疏 voxel 采用局部嵌入），并在 **大规模图像/场景** 上验证了 **比传统方法更好的可解释性与鲁棒性**。

---

### 2.2 轻量化网络 & 低位数模型  

| 论文 | 关键创新 | 细节实现 | 实验性能 |
|------|----------|----------|----------|
| **[4] EResFD** | 重新评估 **标准卷积**（channel‑pruned ResNet）在 **人脸检测** 中的效果，挑战了当前 **depthwise separable** 为主的轻量化趋势。 | - 大幅 **channel‑prune** 标准卷积，保持相似参数量；<br>- 伴随 **特征聚合模块** 提升检测头的表达。 | 在 **WIDER FACE Hard** 子集上获得 **80.4% mAP**，CPU 推理仅 **37.7 ms**（VGA），快于 MobileNet‑V1/V2/V3 系列。 |
| **[7] Soft Threshold Ternary Networks (STTN)** | 将 **硬阈值** 替换为 **软阈值**，在训练时使用 **两个二值核的加和** 来实现 **三值** 量化；推理时合并为单一三值核。 | - 训练阶段两路 **binary kernel**，自动学习量化区间；<br>- 在 **ImageNet** 上 ResNet‑18 达 **68.2% Top‑1**（比现有 ternary 更优）。 | 在 **ImageNet**、**CIFAR‑10/100** 上均创下 ternary 网络新纪录，显著缩小了 **全精度‑极低位** 的性能差距。 |
| **[47] MaxViT** | 提出 **Multi‑Axis Attention**（blocked local + dilated global）实现 **线性复杂度**；融合 **卷积** 与 **Transformer** 的 **混合块**，形成 **层次化 MaxViT** 主干。 | - 多轴注意力在每一阶段均保持 **全局视野**；<br>- 兼容多尺度特征，能够在高分辨率阶段仍保持全局感受野。 | **ImageNet‑1K** Top‑1 **86.5%**（不使用外部数据），预训练后 **88.7%**（ImageNet‑21K），在目标检测与美学评估等下游任务均表现优异。 |
| **[36] FIFO** | 将 **雾** 视作 **图像风格**，通过 **Fog‑Pass Filter** 在 **style space** 中抽取雾相关因素，实现 **雾‑不变特征** 学习。 | - 交替优化 **style‑gap** 及 **segmentation**；<br>- 只需 **RGB** 输入，无额外传感器。 | 在 **三大真实雾数据集** 中显著超越前沿方法；对清晰图像同样不降性能。 |
| **[57] Truck Axle Detection** | 对比 **YOLO、Faster‑RCNN、SSD** 三种检测器在 **卡车轴数检测** 任务上的精度、速度、参数消耗。 | - 构建专属 **轴数数据集**；<br>- 通过统一的 **5 项指标**（Precision、Recall、mAP、F1、FPS）评估。 | YOLO 与 SSD 在 **96%+ mAP** 与 **实时 FPS** 上表现相当，提供开源数据与代码供社区复现。 |

**共性与差异**  
- **共性**：均围绕 **“性能‑效率”** 进行权衡，采用 **结构裁剪、低位量化或高效注意力** 来降低计算/存储成本。  
- **差异**：[4] 强调 **标准卷积** 的 **domain‑specific** 优势；[7] 则在 **全精度‑极低位** 间提供自动阈值学习机制；[47] 通过 **attention‑conv 融合** 实现 **全局感受野** 与 **线性复杂度** 的兼顾；[36] 聚焦 **天气条件** 对 **语义分割** 的影响，展示了 **style‑domain** 的轻量适配思路。  

---

### 2.3 跨域/跨模态自监督 & 无标签学习  

| 论文 | 任务 | 方法亮点 | 实验重点 |
|------|------|----------|----------|
| **[2] Unsupervised Change Detection Based on Image Reconstruction Loss** | **变化检测**（bi‑temporal） | – 只需 **单帧** 无标签图像进行 **重建训练**（原图 + 光度变换）；<br>– 推断时让模型重建 **其中一帧**，变化区域呈现 **高重建误差**。 | 在多个公开 **change detection benchmark** 上取得 **显著提升**，且代码、模型计划公开。 |
| **[5] Co‑Teaching for Unsupervised Domain Adaptation and Expansion** | **UDA / UDE**（分类 & 驾驶场景分割） | – 引入 **Cross‑Domain Visual Ambiguity** 概念；<br>– **Co‑Teaching** 采用 **双教师 + 学生**，包括 **kdCT**（基于知识蒸馏）与 **miCT**（mixup）两种实现。 | 在 **图像分类** 与 **驾驶场景分割** 两大基准上验证了 **兼顾源域性能** 与 **目标域适应** 的优势。 |
| **[12] Multi‑modality Associative Bridging through Memory** | **音频‑视觉桥接**（口型阅读、沉默视频语音重建） | – **记忆网络** 存储 **source（视觉）** 与 **target（音频）** 表征；<br>– **关联桥** 学习两种记忆间的关系，实现 **单模态**（仅视觉）时检索 **音频** 表征。 | 在 **lip reading** 与 **speech reconstruction from silent video** 两任务上取得 **SOTA**，并通过消融验证桥接的关联性。 |
| **[24] How stable are Transferability Metrics evaluations?** | **Transferability Metrics**（模型/任务选择） | – 构造 **715k** 种实验设置变体，系统评估 **指标波动**；<br>– 提出 **聚合评估** 方法，得到更稳健的结论。 | 发现 **LogME** 在 **语义分割** 场景上表现最佳，**NLEEP** 在 **图像分类** 上最佳，**GBC** 在 **任务收益** 判定上最佳；无单一指标能覆盖全部情形。 |
| **[31] Adaptive Network Combination for Single‑Image Reflection Removal** | **单图反射去除**（Domain Generalization） | – 对每个 **source 数据集** 训练专属 **domain expert**；<br>– **RTAW** 模块预测 **专家权重**；<br>– **AdaNEC**（输出融合 / 网络插值）实现 **跨域自适应**。 | 在 **多种 SIRR 基准** 上表现显著提升；提供 **代码 & 预训练模型**。 |
| **[44] “This is my unicorn, Fluffy”: Personalizing frozen vision‑language representations** | **个性化视觉‑语言**（检索、分割） | – 在 **预训练 V&L 模型** 上 **扩展词表**，为 **用户特定概念** 学习
