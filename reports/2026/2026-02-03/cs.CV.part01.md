# 2026-02-03 · cs.CV · Part 1/1

> 论文数：120 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑02‑03 cs.CV 每日研究动态报告**  
（共 120 篇论文，按主题归类并给出核心贡献、技术要点、实验平台和公开资源）

---

## 1️⃣ 当日热点研究方向概览  

| 方向 | 代表论文 | 关键问题 | 主流技术趋势 |
|------|----------|----------|--------------|
| **① 医学影像‑合成/标注‑半监督分割** | SRA‑Seg【1】、SKELEX【19】、Fully Kolmogorov‑Arnold Deep Model【28】、A3‑TTA【44】、VOILA【10】 | 合成数据与真实数据分布差异、标注成本高、跨域鲁棒性 | ① 采用 **特征对齐 loss**（如 DINOv2 冻结特征）<br>② 多尺度/软标签结合 EMA Teacher<br>③ 大规模自监督预训练（1.2M 影像）<br>④ 测试时自适应 **anchor‑guided pseudo‑label** |
| **② Vision‑Language 模型 (VLM/LLM) 与视觉 Token 剪枝** | N\"uwa【2】、IVC‑Prune【16】、SwiftVLM【25】、N\"uwa 与 IVC‑Prune 均关注 **空间完整性**，SwiftVLM 引入 **跨层 bypass** 防止提前删 token | 在保持 **细粒度空间信息** 的前提下降低推理成本 | ① 两阶段/两层 **空间锚点保留**（N\"uwa）<br>② 利用 **Rotary Position Embedding (RoPE)** 隐式坐标发现 (IVC‑Prune)<br>③ **跨层逆向传递**（SwiftVLM）|
| **③ 时序放射报告 & 可解释变化检测** | TRACE【3】、Temporal Video Grounding (Video‑OPD【9】、GBO【18】) | 需要 **同时完成时间比较、变化分类、空间定位** | ① **联合学习** 时间对比 + 空间 grounding 构成新任务（TRACE）<br>② **On‑policy Distillation** 替代稀疏 RL（Video‑OPD）<br>③ **闭式高斯边界优化**（GBO）实现 **训练无关** 推断 |
| **④ 高频/小目标检测 & 动态卷积** | Dynamic High‑frequency Convolution (DHiF)【4】 | 红外小目标与大量高频干扰混杂 | 将 **Fourier‑驱动的可调滤波** 直接嵌入卷积核，兼容主流 SIRST 检测网络 |
| **⑤ 3D 场景/姿态/动作生成与重建** | SceneLinker【6】、SharpTimeGS【8】、Hand3R【33】、ConsisDrive / InstaDrive【35、40】、SharpTimeGS（lifespan‑aware Gaussian） | **跨模态、跨时间、跨视角** 的统一表示 | ① **图‑VAE** + 语义场景图（SceneLinker）<br>② **寿命参数** 控制 4D Gaussian 的活跃时段（SharpTimeGS）<br>③ **实例‑Mask & Flow Guider** 保证身份一致性（ConsisDrive、InstaDrive） |
| **⑥ 新型数据增强 / 生成式 Aug** | EvoAug【21】、BinaryDemoire【30】、AnyStyle【113】、EvoAug → **生成模型驱动** 的自动增强 | 传统几何增强已达上限，需 **内容级、语义级** 多样性 | ① **进化搜索** 与 **条件扩散 / NeRF** 组合（EvoAug）<br>② **二值化 + 频率感知 gate**（BinaryDemoire）<br>③ **多模态（文本+图像）风格控制**（AnyStyle） |
| **⑦ 表征学习的新视角** | Global Geometry Is Not Enough【43】、Entropy‑revealed Block Importance【111】、Spiral RoPE【38】、Semantic Routing【67】 | 传统 **全局几何、单层 LLM 表征** 已不够解释 **组合、层次** 语义 | ① 引入 **功能敏感度 (Jacobian)** 评估局部组合能力<br>② **信息熵** 对 Transformer Block 进行无数据剪枝<br>③ **多方向 RoPE (Spiral RoPE)** 解决轴向限制 |
| **⑧ 多模态大模型的效率 & 可靠性** | VOILA【10】、Video‑OPD【9】、Fast‑Slow Training (DualSpeed)【97】、QL‑VLA【93】、REPA‑G【90】 | 大模型推理成本、信息冗余、出现 **幻觉** | ① **价值‑信息驱动** 动态检索分辨率（VOILA）<br>② **On‑policy Distillation** 兼顾分布和稀疏奖励（Video‑OPD）<br>③ **双模训练**：快速剪枝 + 慢速全视图蒸馏（DualSpeed）<br>④ **超网络 + LoRA** 动态生成解耦权重（UnHype）|
| **⑨ 应用层面：城市交通、法律、金融、教育等** | 纽约拥堵定价视觉分析【12】、FinMTM 金融多轮多模态基准【24】、Socratic‑Geo 几何推理数据生成【61】、SpatiaLab 空间推理基准【110】 | 将 CV 与社会系统、金融、法律等紧密结合，强调 **可解释、跨域、低资源** | 大模型 + **结构化语义图**（FinMTM）<br> 多语言（中英）双向检索<br> **任务驱动数据生成**（Socratic‑Geo）|

> **科普小结**：  
> - **合成‑真实对齐**：把电脑渲染的医学图像“搬进”真实特征空间，使得只需要少量真实标注也能得到高质量分割。  
> - **视觉 Token 剪枝**：把原始图像切成成千上万的“tokens”，只保留对当前任务重要的那一小部分，从而加速推理。  
> - **时序变化捕捉**：不单看一张胸片，而是把“前后两张”喂进模型，模型既能说“更好/更差”，还会给出**框框**定位。  

---

## 2️⃣ 代表性工作深度拆解  

### 2.1 **SRA‑Seg：Synthetic‑to‑Real Alignment for Semi‑Supervised Medical Segmentation**（【1】）  
- **核心贡献**  
  - 引入 **Similarity‑Alignment (SA) loss**，基于冻结的 **DINOv2** 嵌入，将合成图像的特征向最近的真实特征拉拢。  
  - **软边缘混合 (soft edge blending)**：在拷贝‑粘贴增强中使用梯度平滑，使得混合区域的标签从硬二值变为连续概率。  
  - **EMA Teacher + Soft‑Seg Loss**：教师网络生成伪标签，针对混合区域采用 **不确定性感知的交叉熵**。  
- **实验**：仅使用 10% 标注真实数据 + 90% 合成未标注数据，在 **ACDC**（心脏 MRI）上 Dice 89.34%，在 **FIVES**（肝脏 CT）上 84.42%，超越所有半监督基线并匹配使用真实未标注的上限。  
- **资源**：代码已公开，数据集使用公共合成库，示例模型可直接迁移到其他器官分割任务。

### 2.2 **N\"uwa：Mending the Spatial Integrity Torn by VLM Token Pruning**（【2】）  
- **问题**：VLM 在 **视觉问答 (VQA)** 中剪枝后仍保持精度，但在 **视觉定位 (VG)** 任务上出现显著下跌，根因是 **全局空间参考帧丢失**。  
- **技术**  
  1. **分离‑对齐‑聚合 (Separation‑Alignment‑Aggregation)**：受群体智能启发，提取全局“空间锚点”并保持其在剪枝过程中的可达性。  
  2. **文本引导剪枝**：在 LLM 层依据任务指令再一次筛选 token，确保保留与文本强相关的视觉 token。  
- **结果**：在 VQA 基准上 SOTA（94%→95%），在视觉定位上提升 **7%→47%**——首次在剪枝框架中兼顾**全局空间完整性**。  

### 2.3 **TRACE：Temporal Radiology with Anatomical Change Explanation**（【3】）  
- **任务创新**：**时序 X‑光 + 变化解释 + 空间 grounding**（三合一），对应临床医师“先看前后对比，再标记病灶”。  
- **模型**：双编码器‑解码器结构，输入 **prior X‑ray** 与 **current X‑ray**；采用 **时序注意力** 捕获差异；利用 **bbox 回归** 进行定位。  
- **发现**：仅在 **联合学习**（时间对比+空间 grounding）条件下，模型才会自然出现 **change detection** 能力——空间 grounding 为时间推理提供了显式的注意力指引。  
- **性能**：空间定位精度 > 90%，为后续医院自动化报告提供可解释的结构化输出。  

### 2.4 **Dynamic High‑frequency Convolution (DHiF)**（【4】）  
- **背景**：红外小目标往往是图像 **高频成分 (HFC)**，但现有深度网络对 HFC 的显式建模不足。  
- **方法**：基于 **Fourier 变换** 动态生成局部滤波器组，滤波器参数在 **零中心对称** 范围内可调，使其对不同 HFC 区域自适应增强/抑制。  
- **兼容性**：可直接替换标准卷积层，无显著计算开销。实验在 **SIRST** 多个真实数据集上均超过最新卷积算子。  

### 2.5 **SharpTimeGS：Lifespan‑aware 4D Gaussian Splatting**（【8】）  
- **难点**：动态场景的 **静态点** 与 **短时动态点** 在同一表示里容易相互干扰。  
- **创新**  
  - 引入 **可学习 lifespan 参数**：将 Gaussian 的时间衰减从 “高斯‑形” 改为 **平顶形**，保证在预定时间段内激活且不产生冗余密化。  
  - **寿命‑速度耦合**：寿命长的点保持低运动尺度，寿命短的点则自由运动，从而 **解耦运动幅度与时间长度**。  
- **效果**：在多个动态‑渲染基准上实现 **4K / 100 FPS**（RTX‑4090），实时渲染质量超过所有先前 4D Gaussian 方法。  

### 2.6 **IVC‑Prune：Revealing Implicit Visual Coordinates in LVLMs**（【16】）  
- **发现**：LVLM 在 **Rotary Position Embedding (RoPE)** 中隐式形成 **视觉坐标 (IVC tokens)**，这些 token 对空间推理至关重要。  
- **策略**  
  - **理论分析**：通过 RoPE 的旋转矩阵接近 **单位矩阵** 或 **90° 旋转** 时的 token 位置即为 IVC。  
  - **两阶段前景筛选**：先在 **semantic seed** 中找到语义显著 token，再用 **value‑vector 相似度** 进行上下文细化。  
- **表现**：在 4 大 LVLM 上 **削减约 50% token**，保持 ≥ **99%** 原始性能，部分基准甚至有提升。  

### 2.7 **SceneLinker：Compositional 3D Scene Generation via Semantic Scene Graph**（【6】）  
- **输入**：普通 **RGB 视频序列**（无需深度传感器）。  
- **核心模块**  
  1. **Cross‑check Feature Attention**：在图网络预测语义场景图时进行双向特征校验，提升关系捕获。  
  2. **Graph‑VAE**：将 **形状** 与 **布局** 融合于同一潜在空间，实现 **joint shape‑layout generation**。  
- **实验**：在 **3RScan / 3DSSG / SG‑FRONT** 上相较于 SOTA
