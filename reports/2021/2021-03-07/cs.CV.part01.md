# 2021-03-07 · cs.CV · Part 1/1

> 论文数：21 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑03‑07 计算机视觉（cs.CV）每日研究动态报告**  
（共 21 篇论文，依据摘要严格提炼，未加入任何推断）

---

## 一、热点研究方向概览

| 方向 | 代表性主题 | 关键技术关键词 |
|------|-----------|----------------|
| 1️⃣ 单目深度估计 & 3D 点云配准 | 高精度深度预测、几何约束、点云配准、鲁棒目标去除 | *Virtual Normal loss*、*Deep Graph Matching*、*Invariant‑based registration (IRON)*、*RANSIC*、*ERASOR* |
| 2️⃣ 无监督跨域适应 & 图像‑图像翻译 | 类别感知对抗、记忆引导注意力、能量模型‑潜在变量协同、循环一致性 | *MeGA‑CDA*、*Cooperative Networks*、*MCMC teaching* |
| 3️⃣ 医疗影像公平性、精细分割 & 小缺陷检测 | 对抗公平学习、牙根模糊边缘分割、Sim2Real 小缺陷分割、脑肿瘤分割 | *Adversarial multi‑task*、*HS‑PCL*、*SSDS*、*TransBTS* |
| 4️⃣ 视频理解：去模糊 & 行人再识别 | 全范围特征对应、全局‑局部特征融合、时序逆向学习 | *ARVo*、*GRL* |
| 5️⃣ 表示学习、少标注与无监督分割 | 学生‑教师特征金字塔、层次自注意力、GAN 迁移、标签亲和回归 | *Student‑Teacher Feature Pyramid Matching*、*Hierarchical Self‑Attention Autoencoder*、*Repurposing GANs*、*Affinity Regression loss* |
| 6️⃣ 其它创新 | 红外‑可见图像融合、SAR 目标识别、真实数据驱动场景文字识别、卡尔曼滤波目标追踪 | *RFN‑Nest*、*DistSTN*、*STR‑Fewer‑Labels*、*Optimized Kalman Filter* |

> **科普提示**：上述方向基本覆盖了 2021 年初计算机视觉研究的两大脉络——**几何/3D 理解的精度与鲁棒性提升**，以及**在缺少标注或跨域情况下的自监督/对抗学习**。同时，医疗图像、视频处理以及少标注任务的交叉创新也在快速增长。

---

## 二、方向 1：单目深度估计与三维点云配准

### 1）共性与趋势  
- 传统深度网络多关注像素层面的 **相对误差**，忽视 **全局几何一致性**。  
- 新方法普遍在 **空间约束层面**（法线、尺度、拓扑）加入显式或隐式损失，以提升 **形状恢复** 与 **跨场景泛化**。  
- 点云配准从 **基于局部特征匹配** 向 **全局结构匹配** 转变，利用图结构或不变量来抑制大量外点。

### 2）代表性工作  

| 编号 | 论文标题 | 主要贡献 & 方法 | 任务场景 / 数据集 | 亮点 |
|------|-----------|----------------|------------------|------|
| **[1]** | *Virtual Normal: Enforcing Geometric Constraints for Accurate and Robust Depth Prediction* | - 提出 **Virtual Normal loss**：随机抽取 3 点生成虚拟法线，约束重建 3D 空间的高阶几何形状。 <br>- 可在缺少度量深度标注的情况下学习 **affine‑invariant depth**。 <br>- 构建 **DiverseDepth** 大规模多场景数据集用于跨域零样本测试。 | 单目深度估计（NYU‑Depth‑V2、KITTI），跨数据集零样本评估（5 个数据集） | 同时提升 **尺度信息分离** 与 **形状信息**；实现无需额外点云/法线模型即可直接恢复高质量三维结构。 |
| **[4]** | *Robust Point Cloud Registration Framework Based on Deep Graph Matching* | - 将点云转为 **图结构**，对每个点提取深特征。 <br>- 采用 **Deep Graph Matching** 生成 **软对应矩阵**，考虑局部几何与全局拓扑。 <br>- 引入 **Transformer‑based edge generation** 提升图构造质量。 <br>- 训练目标直接基于对应关系；测试时通过 **SVD** 完成刚性变换求解。 | 各类点云配准（干净、噪声、部分、未见类别），对比 SOTA 方法 | 软对应 + 图匹配显著提升对 **大量外点** 的鲁棒性；代码已公开。 |
| **[13]** | *ERASOR: Egocentric Ratio of Pseudo Occupancy‑based Dynamic Object Removal for Static 3D Point Cloud Map Building* | - 引入 **Pseudo Occupancy**（单位空间占用率）衡量点云稠密程度。 <br>- 基于 **R‑GPF（Region‑wise Ground Plane Fitting）** 区分与地面接触的动态物体。 <br>- 只需单帧 LiDAR 扫描，无需复杂光线追踪或可见性检测。 | 城市道路 LiDAR（SemanticKITTI） | 对 **动态目标** 去除快速且对 **运动模糊** 不敏感；在复杂城市环境中实现稳定静态地图构建。 |
| **[16]** | *IRON: Invariant‑based Highly Robust Point Cloud Registration* | - **RANSIC**：利用不变量兼容性在随机抽样中直接筛选内点并估计 **scale**。 <br>- 通过 **SOS（Sum‑of‑Squares）** 将全局配准问题松弛为 **凸 SDP**，并证明松弛紧致。 <br>- 提出 **RT‑GNC**（Rough Trimming + Graduated Non‑Convexity）提升传统 GNC 的鲁棒性与效率。 | 各类真实点云数据集，外点比例高达 **99%** | 在极端噪声下仍保持 **全局最优** 与 **实时**（相对轻量）表现；兼容有/无尺度情况。 |
| **[8]** | *Robust Reflection Removal with Reflection‑free Flash‑only Cues* | - 利用 **Flash‑only** 图（Flash – Ambient）在原始 RAW 空间中直接提供 **无反射** 信息。 <br>- 设计专用网络在利用该 cue 的同时抑制因闪光产生的噪声与伪影。 | 实拍带反射的室内/室外照片 | 通过 **物理光照差分** 获得强约束，显著提升 **PSNR/SSIM/LPIPS**（分别提升 5.23 dB、0.04、0.068）。 |

> **总结**：本方向的创新点在于 **将几何不变量（法线、比例、占用率）直接嵌入学习目标**，并通过 **图结构、变换不变性、对抗优化** 实现对极端噪声/外点的鲁棒配准与深度恢复。这类方法在自动驾驶、机器人建图以及 AR/VR 场景中有直接落地价值。

---

## 三、方向 2：无监督跨域适应与图像‑图像翻译

### 1）共性与趋势  
- 大多数跨域检测/翻译方法仍采用 **对抗训练**，但 **类别信息缺失** 导致 **负迁移**。  
- 新思路通过 **记忆机制、显式能量模型** 或 **循环一致性** 引入 **类别感知** 或 **概率分布显式建模**，从而提升 **特征对齐的细粒度**。

### 2）代表性工作  

| 编号 | 论文标题 | 方法要点 | 评估数据集 | 结果亮点 |
|------|-----------|----------|------------|----------|
| **[2]** | *MeGA‑CDA: Memory Guided Attention for Category‑Aware Unsupervised Domain Adaptive Object Detection* | - 为每个类别设置 **独立判别器**（category‑wise discriminator）。 <br>- 通过 **Memory‑Guided Category‑Specific Attention Maps** 将目标特征路由至对应判别器，克服目标领域缺失标签的问题。 | 多个目标检测基准（如 Cityscapes → Foggy Cityscapes、SIM10K → Cityscapes） | 在所有基准上 **超越现有方法**，验证了 **类别感知对齐** 的有效性。 |
| **[10]** | *Learning Cycle‑Consistent Cooperative Networks via Alternating MCMC Teaching for Unsupervised Cross‑Domain Translation* | - 将每个域建模为 **Cooperative Network**：**Energy‑Based Model (EBM)** + **Latent Variable Model (LVM)**。 <br>- **MCMC teaching**：EBM 通过 Langevin 动力学生成更真实样本，LVM（Encoder‑Decoder）学习映射。 <br>- 同时训练 **双向** 网络并加入 **循环一致性**。 | 图像‑图像翻译任务（如 Horse↔Zebra、Photo↔Van Gogh） | 在未配对数据下实现 **高质量翻译**，并证明 **能量‑潜变量协同** 能更好捕获目标分布。 |

> **趋势展望**：未来的跨域适应将更加注重 **细粒度（类别）对齐** 与 **显式概率建模**，而不是单纯的全局特征混合。记忆机制与能量模型的结合为 **可解释、可控制** 的域适配提供新思路。

---

## 四、方向 3：医疗影像中的公平性、精细分割与小缺陷检测

### 1）共性与趋势  
- 医疗 AI 正在从“高精度”转向 **公平、可解释、少标注** 的方向。  
- 对 **少量真实标注** 与 **模拟数据** 的充分利用成为提升模型可迁移性的关键。  
- **多任务对抗训练** 与 **形状约束** 被用于提升对 **敏感属性**（如皮肤色、性别）的鲁棒性。

### 2）代表性工作  

| 编号 | 论文标题 | 关键技术 | 任务/数据 | 主要发现 |
|------|-----------|----------|-----------|-----------|
| **[3]** | *Estimating and Improving Fairness with Adversarial Learning* | - **Adversarial multi‑task**：在基准分类网络上并行引入 **bias discriminator** 与 **unfairness predictor**。 <br>- **Orthogonality regularization** 保证两个模块互相独立。 | 皮肤病变图像（公开大规模皮肤病变数据集） | 能 **检测** 与 **缓解** 因性别、肤色产生的偏差；公平性评分可对未知敏感属性样本进行估计。 |
| **[6]** | *High‑Resolution Segmentation of Tooth Root Fuzzy Edge Based on Polynomial Curve Fitting with Landmark Detection* | - **Landmark detection** 在牙根边缘均匀采样。 <br>- 使用 **Polynomial Curve Fitting** 生成平滑分割。 <br>- **MNSDA**（Maximum Number of Shortest Distances Algorithm）抑制错误标记的负面影响。 | 牙根 X‑ray（小规模数据集） | 与 SOTA 方法相比 **HD95** 降低 33.9%，**ASD** 降低 42.1%，展示在 **模糊边缘** 场景的实用性。 |
| **[12]** | *Learn to Differ: Sim2Real Small Defection Segmentation Network* | - 基于 **Phase Correlation** 的 **小缺陷检测层** 捕捉两图像间的姿态敏感差异。 <br>- **Outlier masking** 过滤噪声。 <br>- 训练仅使用 **随机生成的简单形状模拟数据**，实现 **一次训练、全场景迁移**。 | 真实工业缺陷检测（实际采集的缺陷图像） | 即使只在 **廉价模拟** 上训练，也能在真实工业图像中精确定位微小缺陷，打开 **Sim2Real 小缺陷检测** 的可能性。 |
| **[19]** | *TransBTS: Multimodal Brain Tumor Segmentation Using Transformer* | - 3D **CNN** 捕获局部体素特征，后将特征重组为 **Transformer token** 进行全局长程建模。 <br>- **Encoder‑Decoder** 结构实现细粒度分割。 | BraTS 2019/2020（多模态 MRI） | 在 3D 医疗分割上达到或超过现有 SOTA，验证 **Transformer + 3D CNN** 的协同效应。 |
| **[18]** | *What If We Only Use Real Datasets for Scene Text Recognition? Toward Scene Text Recognition With Fewer Labels* | - 汇聚公开 **真实标注** 数据，使用 **数据增强**、**半监督/自监督** 技术弥补标签不足。 | 多语言、手写、艺术体文本（真实数据） | 仅靠真实标注即可训练出 **可竞争** 的 STR 模型，首次展示 **少标签** 场景下的可行性。 |

> **科普说明**：公平性模型通过 **对抗学习** 把“不公平” 信息从主任务中剥离；牙根分割利用 **几何曲线** 代替像素级卷积预测，以克服边缘模糊；Sim2Real 小缺陷检测则是 **在模拟世界学会对比**，再直接搬到真实世界——这在工业质检中意味着大幅降低标注成本。

---

## 五、方向 4：视频理解——去模糊与行人再识别

| 编号 | 论文标题 | 方法亮点 | 数据集 & 结果 |
|------|-----------|----------|----------------|
| **[7]** | *ARVo: Learning All‑Range Volumetric Correspondence for Video Deblurring* | - 在 **特征空间** 构建 **Correlation Volume Pyramid**，实现 **任意范围像素对** 的对应。 <br>- **Correlative Aggregation Module** 通过体积金字塔强化参考帧特征。
