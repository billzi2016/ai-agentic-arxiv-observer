# 2020-01-23 · cs.CV · Part 1/1

> 论文数：23 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2020‑01‑23 计算机视觉（cs.CV）每日研究动态报告**  
*共收录 23 篇论文（第 1/1 部分）*  

---

## 一、当日热点方向概览  

| 热点方向 | 代表性论文（篇号） | 主要任务 / 应用场景 |
|----------|-------------------|----------------------|
| **少样本/跨域学习** | ①、⑯ | 少样本图像分类、跨域Few‑Shot泛化 |
| **医学影像检测与分割** | ②、③、④、⑦、⑨、⑩、⑭、⑲、⑳ | 乳腺癌检测、结直肠镜覆盖度、病灶分割、观察者变异、跨任务记忆、MRI 定量、云/云影分割 |
| **模型压缩与剪枝** | ⑥、⑧ | 过滤器/通道层级的结构化剪枝 |
| **数据集与新型传感器** | ⑤、⑧、⑪ | 事件相机检测数据、自动化动物姿态、自动化剪枝搜索 |
| **图像去雨与复原** | ④ | 半监督单幅图像去雨 |
| **跨模态/多媒体感知** | ⑦、⑮、⑲、⑳、②３、⑱ | 融合视觉‑语言解释、音视频协同、音频‑视觉统一特征、手写文档恢复 |
| **持续学习/记忆网络** | ①、⑭ | 通过局部替换或三值特征掩码实现无遗忘学习 |
| **人脸/行为识别、姿态估计** | ⑬、⑱ | 口唇阅读、音视频联合动作识别 |
| **人群再识别** | ⑫ | 相机间分布对齐的 BN 方法 |
| **其它新颖网络结构** | ⑲、⑲、⑲（重复） | 强化全局稠密特征流的字符识别网络等 |

> **总体趋势**：  
> 1. **从“单一模态”向“跨域、跨模态”转变**——大量工作聚焦于如何把在大规模成熟数据上学到的模型迁移到数据稀缺或新传感器（如 DBT、事件相机、动物模拟图）上。  
> 2. **弱监督与半监督技术的快速发展**——利用大规模未标注或仅有粗标注（如 RECIST、松散边框）来提升医学影像检测与分割的鲁棒性。  
> 3. **压缩与高效推理成为核心需求**——通过信息保持的矩阵 Sketch、自动结构搜索等方法，在不牺牲精度的前提下显著削减 FLOPs 与参数量。  
> 4. **解释性与可靠性并重**——在 VQA、视觉问答生成、视觉解释和不确定性估计等方向，引入 Bayesian、协同学习、强化 loss 等手段提升模型解释的可信度。  
> 5. **“数据先行”策略**——大量工作先发布大规模标注或半标注数据集（事件相机、真实雨图、手写文档），为后续算法提供基准。  

下面按研究方向对每篇论文进行详细解读。

---

## 二、详细工作解读

### 1. 少样本学习（Few‑shot Learning）  

| 论文 | 核心贡献 | 方法亮点 | 任务/数据集 | 结果 |
|------|----------|----------|--------------|------|
| **① Continual Local Replacement for Few-shot Learning** | 提出 **continual local replacement** 策略，用未标记图像的语义相似样本实时替换标记样本，扩大监督信号。 | 1）利用伪标签持续挑选相似未标记图像；2）在每个 epoch 中局部替换原有标记图像，使模型直接学习新语义；3）结构简单、易实现。 | 面向 **few‑shot 图像分类**（常用 benchmark 如 mini‑ImageNet 等），关注特征表示与决策边界的双重挑战。 | 在多个 few‑shot 基准上实现 **state‑of‑the‑art**。 |
| **⑯ Cross‑Domain Few‑Shot Classification via Learned Feature‑Wise Transformation** | 针对 **域迁移** 的 few‑shot 分类，学习 **特征仿射变换层** 来模拟不同域的特征分布，并用 meta‑learning 搜索变换超参数。 | 1）在训练阶段引入多种仿射变换，扩展特征分布；2）学习‑to‑learn 机制自动调节变换参数；3）可无缝嵌入各类 metric‑based few‑shot 方法。 | 5 大数据集（mini‑ImageNet、CUB、Cars、Places、Plantae）下的 **domain generalization** 场景。 | 在所有基准上均提升，验证变换层对跨域 few‑shot 的通用性。 |

**共性**：两篇均侧重 **特征空间的扩展**：① 通过未标记图像直接增大监督空间，⑯ 通过仿射变换在训练阶段造出多域特征，以提升泛化。  

**差异**：① 更关注 **数据层面的增强**（利用 unlabeled data），实现方式是 “局部替换”。⑯ 更关注 **模型层面的变形**（特征变换层），实现方式是 **meta‑learning**。  

---

### 2. 医学影像检测与分割（Breast / Colonoscopy / Lesion / MRI / Cloud 等）

| 论文 | 任务 | 关键技术 | 数据来源 | 主要成果 |
|------|------|----------|----------|----------|
| **② Adaptation of a deep learning malignancy model from full‑field digital mammography to digital breast tomosynthesis** | 将在 **FFDM** 上训练的恶性识别模型迁移到 **DBT**（2‑D MIP）上 | 1）**Histogram Matching** 缩小域差异；2）**DL Fine‑tuning** 在 MIP 上微调 | 受限于 DBT 标注稀缺，使用已有大量 FFDM 数据 | ROC‑AUC：FFDM ≈ 0.90，MIP ≈ 0.85（直接在 MIP 上测试仅 0.75） |
| **③ A Hypersensitive Breast Cancer Detector** | 极高灵敏度的 **乳腺癌检测**（FFDM） | 基于 **Hourglass** 架构，输出 2‑D 高斯热图；自研 **weak‑supervision loss** 对 FP/ FN 进行不对称惩罚 | 大规模 FFDM，配有松散的 bounding box | **灵敏度 0.99**，每张图仅 **4.8 FP**；可作为二阶段检测的 proposal 生成器 |
| **④ Semi‑DerainGAN: A New Semi‑supervised Single Image Deraining Network** | **单幅图像去雨**（真实雨天场景） | 半监督 **GAN**：① 监督路径使用合成雨图；② 无监督路径利用真实雨图；共享 **SSRML** 参数；引入 **paired discriminator**；并公布 **Real200** 真实雨图数据集 | 合成数据 + 自建 Real200（200 张） | 在公共数据集上尤其在真实雨图上取得竞争性能 |
| **⑦ Observer variation‑aware medical image segmentation** | 处理 **观察者变异** 的医学图像分割（前列腺 MRI） | 1）将数据自动划分为不同风格子集（遗传算法搜索）；2）为每个子集训练独立网络；3）在测试时自动匹配 | 开源前列腺 MRI，模拟不同观察者的标注差异 | 对比单一网络提升 **最高 23%** Dice & surface Dice |
| **⑨ Detecting Deficient Coverage in Colonoscopies** | **结肠镜检查覆盖度** 检测，降低漏检率 | 双模块：① **深度估计**（无标定、无监督）；② 基于深度的 **局部覆盖率计算**；实时提示医生回访 | 合成与真实结肠镜视频，大规模评估 | 在合成序列上比人类专家 **2.4×** 更准确；真实序列上 **93.0%** 与专家一致 |
| **⑩ Weakly‑Supervised Lesion Segmentation on CT Scans using Co‑Segmentation** | **CT 病灶分割**（利用 RECIST 标记） | 两阶段：① 由 RECIST 生成粗分割；② **Attention‑based Co‑Segmentation** 利用相似病灶对齐细化 | NIH DeepLesion 数据库 | Dice 从 **85.8% → 89.8%**（+4%） |
| **⑭ Ternary Feature Masks: zero‑forgetting for task‑incremental learning** | **任务增量学习**（已知任务标签） | 在 **特征（激活）层** 使用 **三值掩码**；引入 **Task‑specific Feature Normalization**，实现 **无遗忘**；掩码仅占两位/特征 | 多个细粒度分类数据集 + ImageNet | 超越当前 SOTA，记忆占用降低 **3 量级** |
| **⑲ Dense Residual Network: Enhancing Global Dense Feature Flow for Character Recognition** | **字符识别**（文本识别） | 新的 **Fast Dense Residual Block (f‑RDB)** 与 **Global Dense Block (GDB)**，兼顾局部特征融合与全局稠密流 | 未明公开数据集（字符/文本） | 与同类模型相比识别率明显提升 |
| **⑳ Cloud and Cloud Shadow Segmentation for Remote Sensing Imagery** | **遥感图像的云/云影分割**（Landsat‑8） | 改进版 **Cloud‑Net+** + **Filtered Jaccard Loss**（前景缺失敏感）；**光照方向感知的数据增强** | 四个公开云/阴影数据集 + Pascal VOC 验证 | 在所有数据集上显著优于已有方法，且 loss 对前景缺失更友好 |
| **⑲（第 19 篇） Compressive MRI quantification using convex spatiotemporal priors and deep auto‑encoders** | **定量 MRI 参数映射**（加速采样） | 两阶段：① 基于 **压缩感知 + 时空正则化** 的凸优化重建；② **残差块 Auto‑Encoder** 直接从模拟 Bloch 数据学习参数映射，避免字典匹配 | 多种 2D/3D 定量 MRI 序列 | 在极短扫描时间下恢复准确、稳健的定量信息 |
| **⑲（第 22 篇） Text Extraction and Restoration of Old Handwritten Documents** | **古手稿文本提取与背景恢复** | 两方案：① 深度网络 + 高斯混合模型（GMM）做背景重建；② 完全基于深度网络的 **前景/背景联合恢复**；小规模 26 张手稿数据集 | 手写遗产文档（严重退化） | 在小数据下仍实现良好恢复，适用于数字文献保存 |

**共性**：多数工作 **弱监督/半监督**（利用未标记、粗标注或物理模拟），并 **强调可解释/可部署**（如实时提示、低误报率、跨域迁移）。  

**创新点对比**：

- **① 与 ②**：① 用 **局部替换** 直接增强少量标记样本；② 用 **Histogram Matching + Fine‑tuning** 把大规模 2D 乳腺 X 线模型迁移到 3D DBT MIP，解决标注稀缺。  
- **③**：通过 **weak‑supervision loss** 让模型“几乎不漏检”，在医疗 CADe 中突破了传统系统的敏感度瓶颈。  
- **⑦**：首次将 **遗传算法** 用于自动发现观察者风格分区，针对医学图像标注的异质性提供系统化解决方案。  
- **⑨**：提出 **无标定深度估计** 与 **局部覆盖率计算** 双管齐下的实时覆盖缺陷检测，是第一种大规模评估的方案。  
- **⑭**：与传统基于权重的掩码不同，**特征掩码** 大幅削减记忆开销，同时实现“零遗忘”。  

---

### 3. 模型压缩与结构化剪枝  

| 论文 | 方法 | 关键技术 | 实验与效果 |
|------|------|----------|------------|
| **⑥ Filter Sketch for Network Pruning** | 将 **网络权重的二阶信息** 通过 **矩阵 Sketch**（Frequent Direction）压缩，实现 **信息保持的剪枝** | 1）不需要从头训练；2）不依赖数据驱动的迭代优化；3）一次性完成剪枝后仅需短暂 Fine‑tune | CIFAR‑10：FLOPs ↓63.3%，参数 ↓59.9%，精度几乎不变；ImageNet：FLOPs ↓45.5%，参数 ↓43.0%，Top‑1 下降 0.69% |
| **⑧ Channel Pruning via Automatic Structure Search** | 将 **通道数配置** 的全局搜索视作组合优化问题，使用 **Artificial Bee Colony (ABC)** 算法自动寻找最优 **剪枝结构** | 1）提前限定搜索空间（通道数限制）；2）ABC 进行全局搜索，降低人工设计成本；3）端到端 Fine‑tune 高效 | 在多个网络上表现优于传统重要性/正则化剪枝，代码已公开 |  

**共性**：两篇都把 **剪枝视为结构搜索**，不同之处在于 **信息保持的矩阵 Sketch**（⑥）侧重保留权重信息，**ABC 搜索**（⑧）侧重直接寻找最优通道配置。  

**趋势**：剪枝从 **手工规则** 向 **自动化、信息理论驱动** 迁移，兼顾 **速度** 与 **精度**。

---

### 4. 数据集与新型传感器  

| 论文 | 贡献 | 特色 |
|------|------|------|
| **⑤ A Large Scale Event‑based Detection Dataset for Automotive** | 首个 **事件相机**（ATIS）大规模检测数据集，39 小时、255K+ 标注框（车、行人），多场景、多光照 | 为事件视觉的 **目标检测、光流、SfM、跟踪** 提供自监督学习的丰富原始数据 |
| **⑪ Deformation‑aware Unpaired Image Translation for Pose Estimation on Laboratory Animals** | **无配对** 图像域转移框架，独立建模 **外观、形状、姿态**，将简易模拟动物模型转为真实影像，实现 **零标注** 的姿态估计 | 在 Drosophila、C. elegans、Danio rerio 上显著提升关键点定位，数据、代码同步发布 |
| **⑳ Cloud and Cloud Shadow Segmentation**（虽为方法，但亦提供 **四个公共云/阴影数据集**） | 通过 **Filtered Jaccard Loss** 与 **光照方向感知增强**，提升在多源遥感影像上的表现 | 为遥感领域提供 **更精准的云/阴影分割基准** |

**趋势**：研发 **大规模、跨域、跨模态** 数据集已成为推动新算法（尤其在事件相机、医学模拟、遥感）的关键。

---

### 5. 跨模态/多媒体感知  

| 论文 | 任务 | 方法要点 |
|------|------|----------|
| **⑱ Audiovisual SlowFast Networks** | **视听统一感知**（视频动作分类与检测） | 结构上 **Slow‑Fast** 视觉通路 + **Faster Audio** 通路，多层次融合；引入 **DropPathway** 随机丢弃音频通路，防止模态不平衡；层级同步学习 audiovisual 同步特征 | 在 6 大视频数据
