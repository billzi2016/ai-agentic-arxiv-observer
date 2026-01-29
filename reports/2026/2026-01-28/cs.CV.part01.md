# 2026-01-28 · cs.CV · Part 1/1

> 论文数：70 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑01‑28 cs.CV 当日研究动态报告  
**数据来源**：本日 cs.CV 板块共 70 篇论文（标题 + 摘要）。报告严格依据摘要撰写，未进行任何捏造或推断，所有模型、数据集、方法名称均保留原文英文。

---

## 一、热点方向概览  

| 方向 | 代表性论文（篇号） | 关键技术关键词 |
|------|-------------------|----------------|
| **1️⃣ Diffusion + 大模型的高效推理 & 细粒度控制** | 1、4、5、8、9、17、25、58、69 | token‑pruning、dense‑reward、结构化采样、可逆扩散、梯度感知、一步‑扩散、流匹配、光谱量化 |
| **2️⃣ 多模态（视觉‑语言）模型的适配、对齐与可靠性** | 2、10、11、14、15、21、23、24、29、38、40、45、48、64、68、70 | style‑transfer、跨模态对齐、空间智能、因果推理、提示学习、结构化对齐、变分不确定性、跨域鲁棒 |
| **3️⃣ 视频生成 / 超分辨 / 压缩（扩散/Transformer）** | 16、17、34、43、55、59 | 多先验扩散、一步‑视频超分、Dummy‑Head、实时视频压缩、去偏差、非马尔可夫对话生成 |
| **4️⃣ 3D/点云/几何生成与重建** | 19、30、58、60 | 高斯可视化、对称／部件引导、Fine‑tune‑Free、RGB‑to‑RAW 逆 ISP |
| **5️⃣ 视觉模型的压缩、鲁棒性与安全** | 12、39、41、49、63、69 | C‑SAM、零‑样本异常检测、开放式世界模型、频域残差、后门攻击、频谱量化 |
| **6️⃣ 领域自适应 / 多模态迁移** | 3、10、13、20、28、31、36、57、62 | 多视图变换、稀疏‑稠密奖励、双域学习、拓扑‑OT、层次‑交互、并行解码、运动先验、相机‑IMU 融合 |
| **7️⃣ 医疗 / 工业 / 专业场景视觉** | 13、15、34、46、51、54、66、67 | 膀胱分割、低剂量 CT‑血管造影、显著性检测、眼底血管、遥感 Prompt、压缩‑智能、微创手术评估、ADL 识别 |
| **8️⃣ 基准/评测与数据集** | 11、23、34、37、41、50、55、58、70 | GenVID、SpatialGenEval、OSD‑Marathon、Portrait‑Collection、WorldVQA 等 |

> **整体趋势**：  
> 1. **Diffusion 为核心**——从文本‑图像、文本‑视频到 3D 生成，几乎所有子方向都在围绕 “如何让 diffusion 更快、更细粒、更低成本” 进行创新。  
> 2. **跨模态对齐走向结构化、因果化**——通过显式的结构约束（ETF、图谱、空间‑语言拼接）或梯度/注意力可解释性，提升模型在 OOD、Hallucination、零样本任务中的可靠性。  
> 3. **高效推理与压缩并行**——在大模型部署痛点上，出现 **低秩+频域量化**（LLaVA‑FA）和 **Prompt‑Evolution**（PAE）等轻量化方案，兼顾 FLOPs 与精度。  
> 4. **评测体系日益完善**：细粒度的 **artifact‑aware video eval**（DVAR）、**spatial‑intelligence**（SpatialGenEval）以及 **world‑knowledge** 基准（WorldVQA）为模型能力提供更细致的度量。  

---

## 二、代表性工作详细解读  

### 1️⃣ Efficient Token Pruning for LLaDA‑V （篇 1）  
- **任务**：大规模多模态（视觉‑语言）扩散模型 LLaDA‑V 的推理加速。  
- **核心发现**：LLaDA‑V 在 **中后层** 才完成视觉‑语言语义对齐，早期层的视觉信息冗余。  
- **方法**：在 **第一步去噪的中后层** 对视觉 token 进行结构化裁剪（受 FastV 启发），一次裁剪即可在后续全部迭代步骤中省去对应 token 的计算。  
- **效果**：在多个基准上最多 **降低 65% FLOPs**，且 **保持 95%** 任务性能。此次工作是 **首个在 diffusion‑based 大模型上研究结构化 token‑pruning**。  

### 2️⃣ TeleStyle: Content‑Preserving Style Transfer in Images and Videos （篇 2）  
- **任务**：图像/视频的内容保持式风格迁移。  
- **创新**：基于 **Qwen‑Image‑Edit** 构建轻量框架；提出 **Curriculum Continual Learning** 融合 **clean+synthetic** 数据，实现对 **未见风格** 的良好泛化；加入 **video‑to‑video** 模块提升时序一致性。  
- **指标**：在 **风格相似度、内容一致性、审美质量** 三大指标上实现 SOTA。  

### 3️⃣ Automated Marine Biofouling Assessment（篇 3）  
- **场景**：船体上生物污垢（biofouling）等级评估（LoF）。  
- **方法**：对比 **CNN、Transformer‑segmentation** 与 **zero‑shot 大规模多模态 LLM**（通过结构化 Prompt）在 **New Zealand Ministry for Primary Industries** 官方标注数据集上的表现。  
- **结论**：CV 模型在 **极端 LoF** 类别表现优异，但对 **中间等级** 受数据不平衡影响；LLM 零样本方法虽不需要训练，却提供 **可解释的推理**，两者互补。  

### 4️⃣ DenseGRPO: From Sparse to Dense Reward for Flow Matching Model Alignment（篇 4）  
- **问题**：GRPO‑based 人类偏好对齐仅使用 **全局稀疏奖励**，忽视每一步去噪贡献。  
- **方案**：  
  1. **Step‑wise reward gain**：利用 ODE 对中间生成图像进行奖励估计，实现 **dense reward**。  
  2. **Reward‑aware exploration**：根据时间步噪声强度自适应调节 SDE 采样器的随机性，避免不匹配的探索空间。  
- **实验**：在多项文本‑图像生成基准上验证了 dense reward 对 **人类偏好对齐** 的显著提升。  

### 5️⃣ Feature Projection Learning for Better Vision‑Language Reasoning（篇 5）  
- **目标**：在 **CLIP** 之上实现低参数、快速的下游适配。  
- **技术**：将 **类原型特征** 投影到 **查询图像特征空间**，使用 **负均方重构误差** 作为类得分，等价于把分类转化为 **特征投影匹配**。  
- **性能**：在多任务评测中 **显著超越** 现有 SOTA，且参数量、训练时间均大幅削减。  

### 6️⃣ Visual Prompt‑Agnostic Evolution（篇 6）  
- **背景**：Visual Prompt Tuning (VPT) 在不同层出现 **梯度振荡** 与 **停滞**。  
- **创新**：  
  - 从 **频域** 发现网络已有的 **shortcut patterns**，在此方向上对 Prompt 初始化进行 **任务感知**。  
  - 使用 **共享 Koopman operator** 对所有层的 Prompt 进行统一线性演化，避免层间不协调。  
  - 引入 **Lyapunov 稳定正则** 限制误差放大。  
- **收益**：收敛速度 **提升 1.41×**，准确率提升 **1‑3%**，且可即插即用于任意 VPT 变体。  

### 7️⃣ BLENDER: Blended Text Embeddings and Diffusion Residuals for Intra‑Class Image Synthesis in Deep Metric Learning（篇 7）  
- **任务**：在 **Deep Metric Learning (DML)** 中通过合成数据提升 **类内多样性**。  
- **方法**：对 **diffusion residuals** 施行 **集合论的 union / intersection** 操作，分别引入跨 Prompt 的属性组合与共同方向（主成分近似），实现 **可控的类内属性组合**。  
- **结果**：在 CUB‑200、Cars‑196 等 DML 基准上 **Recall@1** 提升 **3.7% / 1.8%**。  

### 8️⃣ Reversible Efficient Diffusion for Image Fusion（篇 8）  
- **任务**：多模态图像融合（如红外‑可见）  
- **挑战**：传统 diffusion 生成会因 **噪声累计** 丢失细节，端到端监督计算成本高。  
- **提出**：**Reversible Efficient Diffusion (RED)**，一种 **显式监督** 的训练框架，保留 diffusion 强生成能力的同时规避 **分布估计** 的高开销。  

### 9️⃣ Hallucination Begins Where Saliency Drops（篇 9）  
- **问题**：LVLMs 在生成时出现 **幻觉**，现有仅基于 **前向注意力** 的诊断不够。  
- **框架**：**LVLMs‑Saliency** 融合 **注意力权重 + 输入梯度** 形成 **视觉 grounding strength**；发现 **低 saliency** 的前置 token 常导致后续幻觉。  
- **两大干预**：  
  1. **Saliency‑Guided Rejection Sampling (SGRS)**：在自回归解码时过滤 saliency 低于自适应阈值的候选 token。  
  2. **Local Coherence Reinforcement (LocoRE)**：增强当前 token 对最近前置 token 的注意力，抵消记忆衰减。  
- **效果**：显著降低幻觉率且保持流畅度。  

### 10️⃣ A Source‑Free Approach for Domain Adaptation via Multiview Image Transformation and Latent Space Consistency（篇 10）  
- **场景**：无需源域数据，仅利用 **目标域多视图增强** 与 **潜空间一致性** 学习领域不变特征。  
- **实现**：基于 **ConvNeXt** 编码器，强化 **分类 + 一致性** 两项损失；在 Office‑31、Office‑Home、Office‑Caltech 上分别获得 **90.72% / 84.00% / 97.12%** 的分类精度。  

### 11️⃣ Artifact‑Aware Evaluation for High‑Quality Video Generation（篇 11）  
- **贡献**：提出 **GenVID**（80k 生成视频、10 类 artifact 注释）并开发 **DVAR**（Dense Video Artifact Recognition）框架，对 **Appearance、Motion、Camera** 三大感知维度进行细粒度评估。  
- **意义**：提供比传统整体质量评分更具可解释性的 **artifact 检测**，便于生成模型的审计和改进。  

### 12️⃣ Towards Compact and Robust DNNs via Compression‑aware Sharpness Minimization（篇 12）  
- **难点**：直接对 **SAM**（Sharpness‑Aware Minimization） 训练的模型进行裁剪会破坏鲁棒性。  
- **核心**：提出 **C‑SAM**，在 **mask perturbation** 上做 sharpness 优化，使 **模型结构** 本身的 loss landscape 变平，进而得到兼具 **紧凑度 + 认证鲁棒性** 的网络。  

### 13️⃣ Bridging the Applicator Gap with Data‑Doping：Dual‑Domain Learning for Precise Bladder Segmentation in CT‑Guided Brachytherapy（篇 13）  
- **挑战**：带有放射源棒（applicator）的 CT 图像稀缺且存在显著形变。  
- **策略**：**Data‑Doping**——在主要使用 **无 applicator（NA）** 数据的同时，少量加入 **有 applicator（WA）** 数据（10‑30%），显著提升分割表现（Dice ≤ 0.94、IoU ≤ 0.92）。  

### 14️⃣ Physically Guided Visual Mass Estimation from a Single RGB Image（篇 14）  
- **任务**：从单张 RGB 图像估计物体质量（体积 × 密度）。  
- **方法**：  
  1. **Monocular深度估计** 提取体积；  
  2. **Vision‑Language Model**（如 CLIP）提供 **材质语义**；  
  3. 三路特征经 **实例自适应 gating** 融合；  
  4. 两个 **物理导向的回归头** 在仅有 **质量标签** 的监督下预测体积和密度因子。  
- **实验**：在 image2mass 与 ABO‑500 上均 **显著超越** 现有 SOTA。  

### 15️⃣ Structure‑constrained Language‑informed Diffusion Model for Unpaired Low‑dose CT Angiography Reconstruction（篇 15）  
- **目标**：从低剂量造影 CT 生成 **普通剂量** 图像，解决 **配对不足** 与 **结构一致性** 的难题。  
- **技术**：  
  - **结构先验** 引导扩散过程；  
  - **语言‑智能**（语言模型）提供 **空间推理** 与 **语义监督**；  
  - 最后 **subtraction angiography** 模块增强 ICM 区域对比。  
- **结果**：在多项视觉/结构指标上优于同类无配对方法。  

### 16️⃣ TPGDiff: Hierarchical Triple‑Prior Guided Diffusion for Image Restoration（篇 16）  
- **任务**：统一图像恢复（去噪、去模糊、超级分辨等）  
- **先验层次**：  
  1. **结构先验**（浅层） → 提供细节；  
  2. **语义先验**（深层） → 高层内容；  
  3. **降解先验**（全程） → 控制噪声强度。  
- **实现**：基于 **distillation‑driven 语义提取器** 与 **degradation extractor**，在扩散轨迹上实现 **阶段自适应** 控制。  
- **评测**：在单/多降解基准上均取得 **SOTA**。  

### 17️⃣ Taming Real‑World Space‑Time Video Super‑Resolution with One‑Step Diffusion（篇 17）  
- **挑战**：实时 **STVSR**（时空超分）在真实退化下仍不稳。  
- **核心**：**OSDEnhancer** 采用 **一次扩散**（One‑Step）并引入两组 **LoRA**：  
  - **Temporal Coherence (TC)** → 捕获跨帧动态；  
  - **Texture Enrichment (TE)** → 提升纹理细
