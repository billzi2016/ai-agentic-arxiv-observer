# 2021-04-17 · cs.CV · Part 1/1

> 论文数：20 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑04‑17 cs.CV 日研动态报告**  
（共 20 篇论文，全文基于摘要信息撰写，未进行任何捏造）

---  

## 1. 当日热点方向概览  

| 方向 | 涉及篇数 | 代表性关键词 |
|------|----------|--------------|
| **3D 几何建模与深度感知** | 3（① FiG‑NeRF、⑤ Surface Geometry Model、⑨ PARE） | NeRF、深度补全、姿态/形体恢复、前景‑背景分离 |
| **Transformer 在视觉任务中的深化与轻量化** | 4（⑥ Vision Transformer Pruning、⑩ TransVG、⑦ AMnet、⑳ HORST） | 参数稀疏、跨模态注意力、时空自回归 |
| **分割技术的鲁棒化与细粒度提升** | 5（② FashionAdv、⑬ RefineMask、⑪ Objective‑Dependent Uncertainty、⑧ SVM‑FAF、⑭ Fuzzy Clustering SPECT/CT） | 对抗纹理、细致特征、不确定性加权、经典‑深度混合 |
| **自监督 / 对比学习驱动的特征学习** | 3（⑦ AMnet、⑮ Contrastive SSL Fashion、⑱ 自动方程发现） | Motion Embedding、颜色抖动、生成式搜索空间 |
| **多模态感知与时空预测** | 3（⑦ AMnet、⑳ HORST、⑫ Re‑ID 校准） | 音视融合、视频动作预测、基于人物的跨视点对应 |
| **新数据集与工具** | 1（⑲ IUPUI Driving Videos） | 全天候驾驶视觉数据 |

从数量与影响力来看，**Transformer 技术**与**几何/深度先验**两大主题是本日最活跃的研究趋势；与此同时，**对抗安全**、**自监督**以及**高精度分割**仍保持强劲的创新动力。

---  

## 2. 代表性工作细分与核心贡献  

### 2.1 3D 几何建模与深度感知  

| 论文 | 核心贡献 | 方法特点 | 任务场景 / 实验数据 |
|------|----------|----------|-------------------|
| **① FiG‑NeRF** | 首次在 **NeRF** 框架中实现 **前景‑背景双组件** 学习，能够从随意拍摄的图片中 simultaneously **恢复类别级 3D 模型** 并得到 **amodal（不可见）分割**。 | 2‑component NeRF：① 背景被约束为几何常数，② 前景对象以可形变方式建模。仅使用光度监督，无需显式标注。 | 在合成数据、实验室捕获数据以及 “in‑the‑wild” 图像上完成 view‑synthesis 与图像保真度评估，表现优于现有方法。 |
| **⑤ A Surface Geometry Model for LiDAR Depth Completion** | 提出 **非学习** 的深度补全方案，利用 **局部表面几何**（最近的 LiDAR 点所在平面）和 **残差误差** 公式直接计算缺失像素的深度。加入专用 **异常点剔除** 模块，处理遮挡导致的错误映射。 | 只需相机内参、估计的法向量、像素平面位移，计算公式即可得到深度；无需大量标注数据或重训练。 | 在 KITTI 深度补全基准上实现 **非学习方法的最佳误差**，且与最强的自监督 / 有监督学习方法相当。 |
| **⑨ PARE: Part Attention Regressor for 3D Human Body Estimation** | 引入 **软注意力机制**，为每个身体部位学习 **可视性‑驱动的注意力掩码**，从而在 **局部遮挡** 环境下仍能稳健估计全身姿态与形体。 | 基于 Part‑Attention 生成的 mask，网络可聚焦可见部位并利用邻近部位信息推断被遮挡部位；克服全局特征对遮挡的敏感性。 | 在遮挡专门基准及常规 3D 人体姿态数据集上均显著提升精度；代码公开。 |

**共性**：三篇工作均围绕 **几何约束**（NeRF 场景分解、表面平面假设、部位可见性）来降低对大规模标注的依赖；不同的是 FiG‑NeRF 侧重**双组件分离**、Surface Geometry 侧重**纯几何推算**、PARE 侧重**注意力驱动的局部推断**。这表明在 3D 感知领域，**显式几何先验 + 可学习模块** 的组合已成为提升鲁棒性的主流路线。

---

### 2.2 Transformer 在视觉任务中的深化与轻量化  

| 论文 | 核心贡献 | 方法亮点 | 数据集 / 评测 |
|------|----------|----------|----------------|
| **⑥ Vision Transformer Pruning** | 通过 **维度稀疏正则化** 自动识别低重要性的线性投影维度，实现 **高比例剪枝**（参数、FLOPs）而几乎不损失精度。 | 两阶段流程：① 稀疏训练 → ② 维度剪枝 → ③ 微调。稀疏正则直接在 **Transformer** 每层的 **query/key/value/MLP** 维度上施加。 | 在 ImageNet 上验证剪枝比例与精度的平衡，显示出显著的模型压缩潜力。 |
| **⑩ TransVG** | 将 **视觉‑语言定位（visual grounding）** 完全建模为 **Transformer 编码器堆叠 + 直接坐标回归**，摒弃传统的候选框、模块化注意力图或场景图等繁杂组件。 | 统一的跨模态注意力层取代手工设计融合；输出为 **四坐标回归**（左上、右下），省去后处理。 | 在 RefCOCO、Flickr30k‑Entities、ReferItGame 等 5 大基准上刷新 **SOTA** 记录；代码开源。 |
| **⑦ Visually Guided Sound Source Separation and Localization (AMnet)** | 采用 **两阶段 Appearance‑Motion 网络**，并提出 **Audio‑Motion Embedding (AME)** 与 **Audio‑Motion Transformer** 实现 **自监督** 的音视分离与定位，**无需** 预训练关键点或光流。 | - Appearance 分支捕获静态视觉特征；- Motion 分支通过自监督学习捕获与声音相关的运动；- 两者在 Transformer 中融合。 | 在 MUSIC‑21 与 AVE 两个公开数据集上达到 **SOTA**（不使用任何外部运动检测器）。 |
| **⑳ Higher Order Recurrent Space‑Time Transformer (HORST)** | 在 **视频动作预测** 中引入 **高阶递归空间‑时间注意力层**，把 **自注意力** 按空间‑时间解耦并在递归结构中实现更强的时间建模。 | 递归高阶设计提升对长时序信息的捕获；在 **Something‑Something** 早期动作识别以及 **EPIC‑Kitchens** 动作预见任务上取得 **SOTA 竞争** 表现。 | 主要在动作识别/预判数据集验证，展示了 Transformer 在时序预测中的可行性。 |

**共性**：四篇工作均把 **Transformer** 视为跨模态或跨任务的统一表示器，分别从 **模型压缩**（⑥）、**任务简化**（⑩）、**自监督跨模态融合**（⑦）和 **时空递归增强**（⑳）四个角度推进其在视觉领域的落地。显而易见，**去除手工设计模块、让注意力层自行学习跨域对应** 已成为当前的研究热点。

---

### 2.3 分割技术的鲁棒化与细粒度提升  

| 论文 | 任务 & 场景 | 创新点 | 实验/评价 |
|------|------------|--------|-----------|
| **② Fashion‑Guided Adversarial Attack (FashionAdv)** | 针对 **人像实例分割**（person segmentation）网络的 **对抗攻击**，生成 **时尚纹理** 覆盖在衣物上，使网络失效而对人眼仍自然。 | - 自动定位 “可攻击区域” 减少视觉破坏；- 使用 **时尚风格图片** 学习纹理；- 联合攻击多个网络组件并加入 **鲁棒训练**。 | 在多种数据增强与存储环境下表现稳健，代码已公开。 |
| **⑬ RefineMask** | 将 **Mask R-CNN** 的两阶段实例分割提升至 **细粒度**，通过 **多阶段细化** 融合更高分辨率特征，实现精细边缘恢复。 | - 在每个 stage 中注入 **细粒化特征**；- 采用轻量级特征金字塔与实例级 pooling；- 在 COCO、LVIS、Cityscapes 上分别提升 **2.6‑3.8 AP**。 | 在 LVIS Test‑dev 上超越 2020 年冠军 1.3 AP，展示高质量 mask 生成的可行性。 |
| **⑪ Objective‑Dependent Uncertainty Driven Retinal Vessel Segmentation** | 同时学习 **整体血管** 与 **细小血管** 两个目标，利用 **同态不确定性（homoscedastic）** 加权 loss，提升对极细血管的检测。 | - 引入 **血管权重图辅助 loss** 增强细血管连通性；- 改进 **Encoder‑Decoder** 结构提升定位；- 在 CHASE_DB1、DRIVE、STARE 三大公开数据集上 **敏感度提升 8.3 %**，AUC 超越现有方法。 |
| **⑧ Efficient Screening of Diseased Eyes (FAF‑SVM)** | 使用 **Fundus Autofluorescence (FAF)** 图像与 **Support Vector Machine**（线性 & RBF）进行 **健康/病变眼筛查**，帮助光学技术人员预筛选。 | - 采用 ETDRS 网格统计特征；- RBF‑SVM 达 **90.55 %** 准确率（80/20 训练‑测试），并提供类条件成本分析。 | 实验表明浅层机器学习在资源受限的眼科筛查场景仍具竞争力。 |
| **⑰ Learning Fuzzy Clustering for SPECT/CT Segmentation** | 针对 **QBSPECT/CT** 骨代谢图像，提出 **基于 Fuzzy C‑means（FCM）目标函数的深度网络损失**，实现 **无监督 / 半监督 / 完全监督** 三种训练模式。 | - 从经典聚类目标衍生 **新型损失**；- 兼顾 **Lesion、Bone、Background** 三类分割；- 在模拟与真实 SPECT/CT 上取得高 Dice 与其它指标。 | 方法在缺少标注的医学图像分割场景中展示了极高的实用价值。 |

**共性**：上述工作均围绕 **提升分割精度、鲁棒性或可解释性** 展开。  
- **对抗安全**（②）提供了“攻击而不易觉察”的新视角；  
- **细粒度特征融合**（⑬）直接针对 **大目标精细边缘**；  
- **不确定性加权**（⑪）和 **模糊聚类损失**（⑰）通过 **多目标/多模式** 机制提升对 **细小结构** 的检测能力；  
- **传统机器学习**（⑧）在资源受限场景仍保持竞争。
