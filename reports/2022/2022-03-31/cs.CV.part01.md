# 2022-03-31 · cs.CV · Part 1/1

> 论文数：65 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑03‑31 CS.CV 当日研究动态报告  

## 一、全局热点概览  

| 方向 | 关键技术/关键词 | 代表性论文（编号） |
|------|----------------|-------------------|
| **1️⃣ 视频建模 & 高效训练** | **Transformer**、**Deformable attention**、**Stochastic Backpropagation (SBP)**、**Mask Atari (POMDP)** | 2、3、14、9 |
| **2️⃣ 多模态检索 / 跨模态学习** | **Vision‑Scene‑Text Aggregation**、**Video‑Text weak temporal alignment**、**Cross‑modal retrieval**、**SimVQA**、**FindIt** | 10、12、45、57 |
| **3️⃣ 3D 点云 / 场景重建** | **Topology‑aware completion**、**Implicit fields**、**Equivariant graph functions**、**BEV transformers**、**NeRF → NeLF** | 8、42、47、54、51 |
| **4️⃣ 隐私、伦理 & 数据集建设** | **匿名化人像**、**街灯监控**、**历史财务 OCR**、**PAVement distress**、**中文短视频（CREATE）** | 17、27、60、11、5 |
| **5️⃣ 领域自适应 / 泛化** | **多粒度对齐**、**Cross‑attention (CADG)**、**Domain‑adaptive MOT**、 **Driving‑oriented lane metrics** | 24、38、4、19 |
| **6️⃣ 计算/存储效率** | **量化**（二进制/三进制、Zero‑shot） 、**动态图像‑模态融合**、**异步 Event‑GNN**、**动态多模态融合**、**Logit Normalization** | 15、33、40、62、35 |
| **7️⃣ 自监督 & 表征学习** | **LoGo**（局部‑全局对比）、**自蒸馏 MAE**、**Transformer‑based对称检测**、**Weak‑supervised WSAL** | 44、32、13、16 |
| **8️⃣ 专用任务创新** | **6‑DoF 全景自由视点**、**视频标题生成**、**老影片修复**、**雨水去除对抗鲁棒性**等 | 3、5、59、28 |

> **总趋势**：Transformer 正在渗透几乎所有视觉子任务（从视频动作识别到 3D 检测、从跨模态检索到隐私保护），并与 **效率提升**（内存/计算、量化、动态推理）以及 **自监督/弱标注学习** 强强联手，形成“**高效‑大模型‑弱标注**”的技术生态。

下面分主题对核心贡献、方法细节以及实验亮点进行细致展开，并在每个主题中指出同类工作之间的共性与差异。

---

## 二、主题详解  

### 1️⃣ 视频建模与高效训练  

#### 1.1 共同挑战  
- **冗余信息**：视频帧之间高度相关，传统全卷积/全注意力模型需缓存大量激活，导致 **GPU 内存** 与 **计算** 成本爆炸。  
- **长时序建模**：6‑DoF、动作识别需要捕捉跨帧运动对应关系。  

#### 1.2 代表性工作  

| 编号 | 论文标题 | 关键创新 | 任务 & 数据集 | 实验结论 |
|------|----------|----------|----------------|----------|
| **2** | *Stochastic Backpropagation: A Memory Efficient Strategy for Training Video Models* | **SBP**：在每一步随机丢弃** backward paths**，保持所有 **forward**，通过 **keep‑ratio** 控制显存削减（最高 80%）并略微牺牲精度 (<1%) | 动作识别 & 时序动作检测 (如 **Kinetics‑400**, **ActivityNet**) | 同等模型下训练速度提升约 10%，准确率降幅 ≤ 1% |
| **14** | *Deformable Video Transformer* | **DVT**：利用 **压缩视频流中的运动信息** 零成本预测查询点的 **deformable attention**，只关注跨帧对应位置，显著降低 FLOPs。 | 四大视频基准（**Kinetics‑400**, **Something‑Something‑V2**, **EPIC‑KITCHENS**, **Diving‑48**） | 在相同算力下精度均优于全局注意力基线，刷新四数据集 SOTA。 |
| **3** | *Casual 6‑DoF: free‑viewpoint panorama using a handheld 360 camera* | 将 **360°全景** 与 **球面深度估计** 结合，实现 **无结构、单手持 360 相机** 的 **6‑DoF** 自由视点；对比传统 100+ 张透视图的采集，捕获效率提升 10× 以上。 | 实场景 360° 采集（室内/室外） | 主观与客观视觉质量均超过最新图像‑基渲染方法。 |
| **9** | *Mask Atari for Deep Reinforcement Learning as POMDP Benchmarks* | 构建 **Mask Atari**：在 Atari 游戏中加入 **可移动、可学习的遮罩**，模拟 **部分可观测 (POMDP)** 环境；提供 **主动信息获取 (AIG)** 场景。 | Atari‑2600 基准 + 新 Mask 变体 | 公开基准，评估多种 DRL 方案的 POMDP 处理能力，展示当前方法在高噪声/遮挡下的脆弱性。 |

#### 1.3 差异与亮点  

- **SBP** 侧重 **训练阶段** 的显存削减，适用于 **任意** 视频网络；**DVT** 则是 **模型结构本身** 的改进，直接在 **注意力采样** 上做运动感知。  
- **6‑DoF** 方法侧重 **数据采集** 与 **深度估计**，而 **Mask Atari** 关注 **环境建模**，为强化学习提供新的评价平台。  
- 共同点在于 **充分利用冗余**（视频帧、运动信息）并 **用更少资源** 达到或超越传统基准。

---

### 2️⃣ 多模态检索、跨模态学习与语言驱动视觉  

#### 2.1 共同挑战  

- **语言‑视觉对齐**：自然语言描述往往涉及细粒度概念（颜色、文字），而视觉特征若仅用卷积难以捕获长程依赖。  
- **数据稀缺 / 合成**：真实跨模态标注昂贵，需 **自监督** 或 **合成** 数据填补。  

#### 2.2 代表性工作  

| 编号 | 论文标题 | 创新要点 | 任务/数据集 | 关键结果 |
|------|----------|----------|---------------|----------|
| **10** | *ViSTA: Vision and Scene Text Aggregation for Cross‑Modal Retrieval* | **全 Transformer** 编码图像块 + **scene‑text 融合 token**；双重对比学习 **image‑text** 与 **fusion‑text**；在有/无文字场景均提升 **Recall@1** ≥ 8.4% | **Flickr30K**, **MSCOCO**，以及文字密集数据 | 同时提升 3× 推理速度。 |
| **7** | *ReSTR: Convolution‑free Referring Image Segmentation Using Transformers* | 完全 **Transformer** 双模态编码 → **自注意力跨模态融合**；抛弃卷积的局部感受野限制。 | Referring Image Segmentation 公共 benchmark（RefCOCO, RefCOCO+） | 超越所有已有卷积‑Transformer 混合模型。 |
| **12** | *Video‑Text Representation Learning via Differentiable Weak Temporal Alignment* | 引入 **可微分 DTW** (weak temporal alignment) 捕获 **非严格同步** 的视频‑文本对应；配合 **对比学习**。 | **HowTo100M** 大规模无标签视频‑文本 | 多项下游任务（检索、动作识别）显著提升。 |
| **45** | *SimVQA: Exploring Simulated Environments for Visual Question Answering* | 使用 **3D/物理模拟** 生成 **大规模合成 VQA** 数据；**Feature Swapping (F‑SWAP)** 随机置换对象特征提升域泛化。 | 合成 VQA 数据 + 真实 VQA 基准 | 合成数据在真实 VQA 上提升 2‑3% 甚至跨域更稳定。 |
| **57** | *FindIt: Generalized Localization with Natural Language Queries* | **统一多任务框架**：通过 **多尺度融合模块** 同时处理 **referring expression comprehension、text‑based localization、object detection**；无需任务‑专用 head。 | RefCOCO、Flickr30K‑Entities、COCO‑Detection | 单模型在 3 项任务均刷新 SOTA，且对 OOD 类别更鲁棒。 |

#### 2.3 差异与亮点  

- **ViSTA** 与 **ReSTR** 都采用 **全 Transformer**，但前者聚焦 **检索**（需兼顾文字信息的有无），后者聚焦 **分割**（语言指代）。  
- **VT‑TWINS** 提供 **时间对齐** 的新视角，解决 **视频‑文本** 对齐的弱同步问题；**SimVQA** 则从 **数据生成** 端切入，提升 VQA 训练数据多样性。  
- **FindIt** 的创新在于 **任务统一**：同一个检测框架兼容 **自然语言** 与 **视觉** 的多种查询形式，证明统一模型的可行性。  

> **科普解释**：这些工作让机器“看图说话”更自然。想象把一本相册里每张照片都配上恰当的标题，或是让机器人只听到一句话就找出对应的物体，这些模型正是实现这些功能的关键。

---

### 3️⃣ 3D 点云、场景重建与隐式表示  

#### 3.1 共同挑战  

- **拓扑缺失**：点云往往只观测到表面，缺少完整的拓扑结构；  
- **几何不变性**：旋转/平移/缩放不变的特征对泛化至关重要；  
- **稀疏/噪声**：真实 LiDAR 点云稀疏且噪声大，需稳健的表达。  

#### 3.2 代表性工作  

| 编号 | 论文标题 | 创新 | 数据集 / 任务 | 成果 |
|------|----------|------|----------------|------|
| **8** | *LAKe‑Net: Topology‑Aware Point Cloud Completion by Localizing Aligned Keypoints* | **三阶段**：关键点定位 → **Surface‑skeleton** 生成 → **递归细化**；显式捕获拓扑。 | **ShapeNet‑Part**, **ModelNet40** 完成任务 | 在所有基准上取得 **SOTA**，尤其在细节恢复方面提升明显。 |
| **42** | *3D Equivariant Graph Implicit Functions* | **等变图卷积** + **隐式函数** 支持 **旋转、平移、尺度** 不变；多分辨率 k‑NN 图。 | **ShapeNet** 重建 | IoU 从 0.69 → **0.89**（显著提升）。 |
| **47**
