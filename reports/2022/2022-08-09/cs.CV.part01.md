# 2022-08-09 · cs.CV · Part 1/1

> 论文数：27 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022‑08‑09 cs.CV 研究动态报告**  
（共 27 篇论文，覆盖视觉生成、时空理解、跨域适应、医学影像、模型压缩等多个子方向）

---

## 一、热点方向概览

1. **视觉生成与美学控制**  
   - 将 **强化学习（RL）** 与生成对抗网络、生成式 VAE、StyleGAN2 等结合，探索 **“让机器懂美”** 的可能性。  
   - 代表工作：  
     *《Attribute Controllable Beautiful Caucasian Face Generation by Aesthetics‑Driven Reinforcement Learning》*（论文 4）  
     *《Aesthetic Attributes Assessment of Images with AMANv2 and DPC‑CaptionsV2》*（论文 5）  
     *《Aesthetic Language Guidance Generation of Images Using Attribute Comparison》*（论文 17）

2. **Transformer 与跨域迁移**  
   - Vision‑Transformer（ViT）在 **非自然图像**、**表格结构**、**体育视频** 等新领域的迁移性能得到系统评估。  
   - 代表工作：  
     *《How Well Do Vision Transformers Transfer To The Non‑Natural Image Domain?》*（论文 15）  
     *《TSRFormer: Table Structure Recognition with Transformers》*（论文 23）  
     *《Sports Video Analysis on Large‑Scale Data》*（论文 21）

3. **跨模态 / 多源信息融合**  
   - 通过 **图像 + 向量**、**光谱反射**、**多光谱 UAV** 等多源数据进行预测或重建，提升鲁棒性与精度。  
   - 代表工作：  
     *《VectorFlow: Combining Images and Vectors for Traffic Occupancy and Flow Prediction》*（论文 6）  
     *《Visual Heart Rate Estimation from RGB Facial Video using Spectral Reflectance》*（论文 24）  
     *《Generative models‑based data labeling for deep networks regression: application to seed maturity estimation from UAV multispectral images》*（论文 12）

4. **跨域适应与半监督学习**  
   - 采用 **图结构匹配、对比学习、无监督特征对齐** 等手段，在 **点云语义分割**、**高通量筛选质量控制**、**恶性皮肤病 OOD 检测** 等任务中显著提升无标签数据的利用率。  
   - 代表工作：  
     *《Unsupervised Domain Adaptation for Point Cloud Semantic Segmentation via Graph Matching》*（论文 2）  
     *《Comparison of semi‑supervised learning methods for High Content Screening quality control》*（论文 11）  
     *《Efficient Out‑of‑Distribution Detection of Melanoma with Wavelet‑based Normalizing Flows》*（论文 14）

5. **3D 场景理解与动态建图**  
   - 从 **点云/体素** 到 **神经辐射场（NeRF）**、**实例特征融合**，实现更精细的 **三维分割、姿态重建与动态图像合成**。  
   - 代表工作：  
     *《Cascaded and Generalizable Neural Radiance Fields for Fast View Synthesis》*（论文 16）  
     *《Semantic Segmentation‑Assisted Instance Feature Fusion for Multi‑Level 3D Part Instance Segmentation》*（论文 18）  
     *《Learning to Complete Object Shapes for Object‑level Mapping in Dynamic Scenes》*（论文 27）

6. **轻量化与模型压缩**  
   - 从 **敏感度（sensitiveness）** 视角进行 **卷积层重要性评估**，实现不依赖完美预训练模型的高效剪枝。  
   - 代表工作：*《SBPF: Sensitiveness Based Pruning Framework For Convolutional Neural Network On Image Classification》*（论文 10）

7. **强化学习在视觉任务中的新尝试**  
   - 除了传统的语音适配，RL 被用于 **唇读模型的说话人自适应** 与 **目标检测的主动定位**。  
   - 代表工作：*《Speaker‑adaptive Lip Reading with User‑dependent Padding》*（论文 1）  
     *《Object Detection with Deep Reinforcement Learning》*（论文 3）

---

## 二、代表性工作详解

### 1. 视觉生成与美学控制（4、5、17）

| 论文 | 核心贡献 | 方法亮点 | 实验/结果 |
|------|----------|----------|-----------|
| **4** “Attribute Controllable Beautiful Caucasian Face Generation by Aesthetics‑Driven Reinforcement Learning” | 将 **RL** 融入 **EigenGAN**，使生成器能够主动调整语义属性（如光照、色彩、姿态）以提升 **美学评分**。 | *自定义奖励函数*：利用训练好的 **美学打分模型** 直接给生成图像打分；提出 **新型 RL 变体**（融合近年 RL 进展），解决直接使用 off‑the‑shelf RL 失效的问题。 | 与原始 EigenGAN 生成的图像相比，修改后在 **MindSpore** 实验中美学分显著提升，视觉上更具吸引力。 |
| **5** “Aesthetic Attributes Assessment of Images with AMANv2 and DPC‑CaptionsV2” | 首次提出 **属性层级的美学描述（composition、lighting、color、subject）**，并构建大规模标注数据集 **DPC‑CaptionsV2**（半自动方式从摄影网站采集）。 | 采用 **BUTD** 与 **VLPSA** 融合的 **AMANv2** 网络，利用 **小规模 PCCD 完整标注** 与 **大规模 DPCCaptionsV2** 的协同学习。 | 在 DPC‑CaptionsV2 上的 caption‑style 评测指标上，显著优于 **CNN‑LSTM** 与原 **AMAN**，生成的属性描述更贴合人类审美语言。 |
| **17** “Aesthetic Language Guidance Generation of Images Using Attribute Comparison” | 提出 **ALG（Aesthetic Language Guidance）** 系统，依据 **模板（ALG‑T）** 或 **示例图（ALG‑I）** 生成自然语言指导，帮助用户在拍摄时改善 **颜色、光照、构图**。 | 利用 **属性差异比较** 生成对应的文字提示；针对 **风景 vs 人像** 两类场景分别设计指导规则；实现 **端到端生成**，不依赖手工特征。 | 在公开摄影数据集上进行定性评估，生成的指导内容能够准确反映属性差异，具备实际拍摄辅导价值。 |

> **趋势解读**：美学评估正从单纯数值回归向 **语义解释 + 可调生成** 跨越，尤其是利用 **RL** 与 **语言模型** 让系统能够“主动”提升美感。

### 2. Transformer 与跨域迁移（15、23、21）

| 论文 | 研究对象 | 关键设计 | 主要发现 |
|------|----------|----------|----------|
| **15** “How Well Do Vision Transformers Transfer To The Non‑Natural Image Domain?” | 三个艺术分类数据集（绘画、雕塑等） | 对比 **ViT‑B/16、ViT‑L/16、DeiT‑B、Swin‑Transformer** 与四类主流 **CNN**（ResNet、DenseNet 等）在 **微调 / 线性探针** 两种 TL 场景的表现。 | ViT 系列在 **特征提取** 与 **迁移学习** 上整体优于 CNN，尤其在 **少量标注** 环境下保持更高的 **泛化能力**。 |
| **23** “TSRFormer: Table Structure Recognition with Transformers” | 表格结构识别（含形变、空白、跨页等） | 将 **分割线预测** 视作 **回归任务**，提出两阶段 **DETR**‑Based **Separator REgression Transformer (SepRETR)**；加入 **先验匹配** 与 **高分辨率特征交叉注意力** 加速收敛。 | 在 **SciTSR、PubTabNet、WTW** 等基准上刷新 SOTA，特别是对 **无边框、弧形** 表格保持高定位精度。 |
| **21** “Sports Video Analysis on Large‑Scale Data” | NBA 视频自动描述（字幕、动作识别、球员突出） | 构建 **NSVA** 大规模数据集；使用 **Transformer** 对统一特征堆栈进行 **跨模态建模**（视觉 + 文字），并在 **细粒度动作识别 / 关键球员检测** 上进行迁移实验。 | 在 **自动字幕生成** 与 **动作识别** 两任务上均显著优于传统 CNN‑RNN 基线；展示了 **大规模体育视频** 的可行处理流水线。 |

> **趋势解读**：Transformer 已从 **图像分类** 向 **结构化文档理解、体育多模态分析** 拓展，**DETR** 及其变体在 **精准定位**（如表格分割线）上展现强大潜力。

### 3. 跨模态 / 多源信息融合（6、12、24）

| 论文 | 任务 | 融合方式 | 成果亮点 |
|------|------|----------|----------|
| **6** “VectorFlow: Combining Images and Vectors for Traffic Occupancy and Flow Prediction” | **Waymo** 车辆占用网格 + 流场预测 | **图像编码器**（处理栅格图） + **向量编码器**（处理连续轨迹 & 地图信息） → 多层 **Attention** 融合 | 在 Waymo **Occupancy & Flow Challenge** 中排名第 3，尤其在 **遮挡占用** 任务取得最高分。 |
| **12** “Generative models‑based data labeling for deep networks regression: application to seed maturity estimation from UAV multispectral images” | 种子成熟度回归 | 使用 **参数模型 + 非参数核密度估计** 为大量 UAV 多光谱图像生成 **弱标签**，随后训练 **CNN** 回归网络。 | 非参数标签提升模型 **泛化性**，在实地实验中对 **欧芹种子成熟度** 估计误差显著降低。 |
| **24** “Visual Heart Rate Estimation from RGB Facial Video using Spectral Reflectance” | 心率估计 | 利用 **光谱反射模型** 抑制运动/光照噪声；面部检测采用 **Faster‑RCNN** 替代传统 Viola‑Jones；在 **MAHNOB‑HCI** 上实现 **更高准确率**。 | 对比已有方法在 **运动干扰** 条件下误差下降约 15%，展示了 **光谱信息** 在生理信号提取中的价值。 |

> **趋势解读**：利用 **多模态特征**（图像 + 向量 / 光谱 / 多光谱）已成为提升鲁棒性的主流思路，尤其在 **自动驾驶**、**农业遥感**、**生理监测** 三大应用场景中取得实质突破。

### 4. 跨域适应与半监督学习（2、11、14）

| 论文 | 场景 | 方法关键点 | 实验表现 |
|------|------|------------|----------|
| **2** “Unsupervised Domain Adaptation for Point Cloud Semantic Segmentation via Graph Matching” | 合成→真实、真实→真实点云 | 动态构建 **局部特征图**，使用 **Optimal Transport** 生成 **图匹配对**；引入 **类别引导对比损失** 保持语义判别。 | 在 **SynLiDAR→SemanticKITTI**、**Paris‑Lille3D→Semantic3D** 等多场景中实现 **SOTA**，显著降低跨域语义混淆。 |
| **11** “Comparison of semi‑supervised learning methods for High Content Screening quality control” | HCS 图像质量检测 | 评估 **自监督** 与 **迁移学习** 两类基模型（如 SimCLR、MoCo、ImageNet‑pretrained）作为 **特征编码器**；后接 **轻量分类头** 检测异常。 | **迁移学习** 在准确率、稳健性上均优于自监督，且对 **超参数** 敏感度低，推荐为快速 QC 方案。 |
| **14** “Efficient Out‑of‑Distribution Detection of Melanoma with Wavelet‑based Normalizing Flows” | 病理图像 OOD 检测 | 将 **小波变换** 融入 **Normalizing Flow**（精确密度估计），利用 **域级先验** 强化对恶性图像的异常判别。 | 与标准 NFs 相比，AUC 提升 **9%**，模型参数量显著下降，适合 **边缘设备** 部署。 |

> **趋势解读**：**局部图结构对齐** 与 **频域先验** 正成为 **无标签/弱标签学习** 的关键技术，帮助模型在 **数据分布差异** 与 **类别不平衡** 场景下保持高性能。

### 5. 3D 场景理解与动态映射（16、18、27）

| 论文 | 目标 | 创新模块 | 实验结论 |
|------|------|----------|----------|
| **16** “Cascaded and Generalizable Neural Radiance Fields for Fast View Synthesis” (CG‑NeRF) | 通用且高速的 **新视角合成** | 两阶段：① **粗糙辐射场预测**；② **卷积式神经渲染器**；在 **DTU** 多场景上预训练，支持 **单 GPU** 实时渲染。 | 在 **未知真实/合成数据** 上的 PSNR / SSIM 超越所有 **通用 NeRF** 方法；密集参考图时仍保持 **高渲染速度**。 |
| **18** “Semantic Segmentation‑Assisted Instance Feature Fusion for Multi‑Level 3D Part Instance Segmentation” | 3D 点云 **部件实例分割** | 通过 **语义分割** 提供 **非局部实例特征** 融合；引入 **语义区域中心
