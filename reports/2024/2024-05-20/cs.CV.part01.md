# 2024-05-20 · cs.CV · Part 1/1

> 论文数：57 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑05‑20 cs.CV 论文每日研究动态报告**  
（共 57 篇、全部来自 arXiv）

---

## 一、热点概览

| 方向 | 关键技术/趋势 | 代表性工作（篇号） |
|------|----------------|-------------------|
| **医疗影像质量保证与分割** | ① 一类分类+残差网络实现自动轮廓质量检测 ② 多模态知识增强的基金模型 ③ 边缘信息注入提升多粘膜病灶分割 ④ 基于 CLIP 的位置引导提示学习 ⑤ 自监督 MRI 分类与集成 | 1、6、13、26、41 |
| **跨域/自监督目标检测** | ① 类‑感知伪标签选择（CAPS） ② 类‑原型对齐 + 数据集级对齐（DATR） ③ DETR‑family 检测器的轻量化与蒸馏‑剪枝 ④ 基于均值教师的自训练 ⑤ 对实例层对齐的扩展到单阶段检测器 | 2、4、8、14、15（虽是字符定制，但涉及类‑感知伪标签） |
| **文档/表格结构解析** | ① 统一关系预测的端到端 Transformer（DLAFormer） ② 键点偏移回归实现快速表格分割线检测（SEMv3） ③ 粗‑细策略提升图形对象定位 | 3、16 |
| **少样本计数 & 计数分布建模** | 4D 相似度金字塔 + 中心‑枢轴 4D 卷积捕获空间分布（SSD） | 5 |
| **多模态/跨语言大模型** | ① 基金模型的图文知识注入（MM‑Retinal + KeepFIT） ② 轻量化 LMM（Imp） ③ 数据/指令效率的系统性分析（Rethinking Overlooked Aspects） ④ 多语言文本‑图像问答基准（MTVQA） | 6、38、14、29 |
| **生成式视频 / 虚拟试衣** | ① 扩散模型＋姿态/时序模块实现视频虚拟试衣（ViViD） ② 时空切片驱动的零‑Shot 视频编辑（Slicedit） ③ 基于 Diffusion 的视频背景音乐生成（Diff‑BGM） ④ 3DGS‑驱动的服装合成（GarmentDreamer） | 7、47、21、55 |
| **3D 重建 & 高保真渲染** | ① 镜像对称双渲染（MirrorGaussian） ② Co‑正则化稀疏视图 3DGS（CoR‑GS） ③ 原子化高密度 Gaussian（AtomGS） ④ 通用 MVS‑驱动 3DGS（MVSGaussian） ⑤ 全身 Gaussian Avatar（GGAvatar、Gaussian Head & Shoulders） ⑥ 光场视频重建（Stereo‑Knowledge Distillation） ⑦ 基于 SDF 的结构光深度估计 | 23、39、53、49、30、35、11、32 |
| **深度感知 & 传感器适配** | ① 深度 Prompt 以摆脱传感器偏差 ② 双像素暗知识蒸馏 ③ 无监督体积恢复（GuidedRec） | 17、11、28 |
| **视觉‑语言/解释 XAI** | ① 加入非线性层提升 Explain‑Any‑Concept（EAC） ② 基于 SAM 的概念解释 ③ 对 LVLM 进行数据使用效率分析（Rethinking Overlooked Aspects） | 12、14 |
| **新数据集与基准** | UAV 视觉定位（UAV‑VisLoc） ① 大规模无人机‑卫星配准 ② 多语言 VQA（MTVQA） ③ Nasca 遗产遥感监测 ④ Bangladeshi Vehicle（BNVD） | 24、29、9、43 |
| **高效网络结构 & 轻量化** | ① 知识蒸馏 + 剪枝实现实时立体匹配（Distill‑then‑prune） ② Mamba‑in‑Mamba 在高光谱分类 ③ CNN‑Spatio‑Temporal Attention 进行视频摘要（CSTA） ④ 中心化 Mamba‑Cross‑Scan  改进 HSI 分类 | 8、31、20、15（EpicEvo 中的对抗字符对齐可视为轻量化） |
| **其他前沿** | ① 签名验证的稳定性调制 DTW（SM‑DTW） ② 自动 3D 姿态分析的 Soccer 数据集（AutoSoccerPose） ③ 端到端全页光学乐谱识别（OMR） ④ 自监督点云 Masked AutoEncoder（GeoMask3D） | 28、36、37、54 |

> **总体趋势**  
> 1. **Transformer 与 Diffusion 双轮驱动**：从目标检测（DETR、DATR）到文档布局（DLAFormer）再到视频编辑（ViViD、Slicedit）皆采用纯 Transformer 或交叉 Transformer‑Diffusion 结构。  
> 2. **跨模态基金模型与知识注入**：MM‑Retinal、Imp、KeepFIT 把大模型的视觉-语言预训练与专业领域知识（眼底、医学、移动端）深度融合。  
> 3. **高效推理与轻量化**：蒸馏‑剪枝（Distill‑then‑prune）、Mamba‑in‑Mamba、CoR‑GS 等在保持或提升精度的同时，大幅削减 FLOPs、显存，面向边缘部署。  
> 4. **自监督/无监督域适应**：Class‑Prototype Alignment、Dataset‑level Alignment、Mean‑Teacher、Prompt‑Based Depth 等方法通过伪标签或提示工程降低对标注数据的依赖。  
> 5. **3D Gaussian Splatting 生态化**：从原始 3DGS 到 MirrorGaussian、CoR‑GS、AtomGS、MVSGaussian、GGAvatar、Gaussian Head & Shoulders，围绕“实时渲染 + 高质量几何”形成完整技术链。  

---

## 二、代表性工作细分解读（按方向）

### 1. 医疗影像质量保障与分割

| 论文 | 核心贡献 | 方法亮点 | 任务/实验 |
|------|----------|----------|-----------|
| **1. Quality assurance of organs‑at‑risk delineation in radiotherapy** | 首次将 **一类 SVM** 与 **ResNet‑152** 结合，用于自动 OAR（肺、心脏、食管、脊髓）轮廓质量自动评估。 | - 引入 **残差网络+注意力机制** 的一类分类框架；<br>- 通过随机轮廓误差模拟检测极限；<br>- 与二分类基线在 **balanced accuracy、AUC** 等多指标上明显优势。 | 使用 AAPM Thoracic Auto‑Segmentation Challenge 标准数据，评价对医生审查负担的削减。 |
| **6. MM‑Retinal & KeepFIT** | 构建 **MM‑Retinal** 多模态图文基金数据集（专业眼底图谱 + 文本），并提出 **KeepFIT** 进行 **图像相似度引导的文本修订 + 混合训练**，实现眼底影像的 **zero/few‑shot** 泛化。 | - 通过 **图像‑文本匹配** 注入医学知识；<br>- 在 6 项下游任务上刷新 SOTA；<br>- 开源数据与模型。 | 基于 Fundus 图像，评测糖尿病视网膜病变、黄斑水肿等任务。 |
| **13. EPPS** | 通过 **Edge Mapping Engine** 与 **Edge Information Injector** 将显式边缘信息注入解码器，同时 **Selective Feature Decoupler** 抑制噪声特征，实现多基准 **polyps** 分割的显著提升。 | - 边缘先验的显式建模；<br>- 特征解耦抑制背景干扰。 | 在 3 大公开结肠镜数据集上验证，指标均超 SOTA。 |
| **26. Position‑Guided Prompt Learning for Anomaly Detection in Chest X‑Rays** | 把 **CLIP** 迁移到胸片异常检测，使用 **位置‑引导的可学习文本/图像提示** 以及 **结构保留的异常合成**，在 3 个胸片数据集上超过现有方法。 | - 通过 **位置提示** 对齐 CLIP 视觉特征与局部解剖；<br>- 结构保留的合成提升异常区分度。 | 零/少样本异常检测，指标包括 AUROC、AUPRC。 |
| **41. Alzheimer’s MRI Classification** | 将多种 **CNN**（ResNet、DenseNet 等）单模型与 **集成（stacking、投票）** 结合，取得 **90%** 的测试精度，证明深度模型在 AD 早期检测中的可行性。 | - 细粒度模型集成提升 Recall/Precision；<br>- 对比多种集成策略。 | 使用公开 ADNI MRI 数据，评估二分类（AD vs NC）。 |

**趋势**：从纯像素分割向 **知识/提示驱动**、**质量评估** 与 **集成学习** 迁移，逐步降低对大量标注的依赖，提升跨医院、跨设备的鲁棒性。

---

### 2. 跨域/自监督目标检测

| 论文 | 核心贡献 | 方法亮点 | 任务/实验 |
|------|----------|----------|-----------|
| **2. Versatile Teacher** | 在 **teacher‑student** 框架中加入 **类感知伪标签自适应选择（CAPS）**，并用 **伪标签显著图** 引导 **判别器** 做实例级对齐，首次将该机制扩展到 **单阶段检测器**（无 RPN）。 | - 类别难度感知的伪标签筛选；<br>- 伪标签→显著图→判别器的闭环；<br>- 兼容 **YOLO、FCOS** 等单阶段模型。 | 三个跨域检测基准（Cityscapes→FoggyCityscapes、KITTI→BDD100K 等），显著提升 mAP。 |
| **4. DATR** | 基于 **DETR**，提出 **Class‑wise Prototypes Alignment (CPA)** 与 **Dataset‑level Alignment Scheme (DAS)**（对全数据集进行对比学习），并结合 **mean‑teacher** 自训练，实现 **无监督跨域检测**。 | - 类原型对齐实现 **类‑感知** 域适应；<br>- DAS 用 **全局对比学习** 缓解小批量局限；<br>- 统一的 **teacher‑student** 框架。 | 在 **Cityscapes→FoggyCityscapes、Sim10k→Cityscapes、Synthia→Cityscapes** 等场景上均创记录。 |
| **8. Distill‑then‑prune** | 首次将 **知识蒸馏 + 系统化剪枝** 组合用于 **实时立体匹配**，在 **SceneFlow** 与 **KITTI** 两大基准上保持实时（>30 FPS）并提升精度。 | - 通过 **模块贡献比较** 设计轻量骨干；<br>- 教师网络提供 **蒸馏信号**；<br>- 多阶段剪枝保证结构完整性。 | 与 **Census‑Transform、GANet** 等方法对比，显著提升 **EPE** 与 **D1**。 |

**趋势**：跨域检测从 **特征对齐** 向 **类‑原型** 与 **全局数据分布** 融合；同时 **轻量化** 与 **自监督** 结合，满足边缘或嵌入式部署需求。

---

### 3. 文档 / 表格结构解析

| 论文 | 核心贡献 | 方法亮点 | 实验 |
|------|----------|----------|------|
| **3. DLAFormer** | 将 **文档布局分析**（文本检测、角色分类、阅读顺序）统一为 **关系预测**，使用 **type‑wise queries** 扩展 DETR，端到端一次性完成全部子任务。 | - 统一标签空间 → 单一 **relation prediction** 头；<br>- **Coarse‑to‑fine** 机制提升图形对象定位。 | 在 **DocLayNet** 与 **Comp‑HRDoc** 两大基准上均优于多分支/多阶段方案。 |
| **16. SEMv3** | 提出 **Keypoint Offset Regression (KOR)** 在 **split‑stage** 直接回归分割线偏移，**merge‑stage** 用一系列合并动作恢复表格网格，实现 **快速、鲁棒** 的表格线检测。 | - 直接回归偏移避免复杂候选框生成；<br>- 合并动作简化结构化后处理。 | 在 **WTW、ICDAR‑2019 cTDaR Historical、iFLYTAB** 上均达到 SOTA。 |

**趋势**：从 **多模型流水线** 向 **单模型统一预测** 迁移，尤其是 **Transformer** 的查询机制为复杂布局提供了灵活的编码方式。

---

### 4. 少样本计数

| 论文 | 核心贡献 | 方法亮点 | 实验 |
|------|----------|----------|------|
| **5. Learning Spatial Similarity Distribution (SSD)** | 引入 **4D 相似度金字塔** 保存 **exemplar** 空间结构，使用 **中心‑枢轴 4D 卷积** 的 **Similarity Learning Module** 将不同相似度分布映射到密度预测，配合 **Feature Cross Enhancement** 实现更精准的 **few‑shot** 计数。 | - 4D 结构捕获 **点‑对‑点** 相似度分布；<br>- 高效 **4D 卷积** 降低计算；<br>- 交叉特征增强提升匹配。 | 在 **FSC‑147** 与 **CARPK** 上分别提升 **MAE** 与 **RMSE** 超过所有已有方法。 |

**趋势**：计数任务正从 **二维相似度** 向 **高维相似度分布** 迁移，以更充分利用少量示例的空间信息。

---

### 5. 多模态/跨语言大模型

| 论文 | 核心贡献 | 方法亮点 | 实验 |
|------|----------|----------|------|
| **6. MM‑Retinal + KeepFIT** | 建立 **MM‑Retinal**（高质量眼底
