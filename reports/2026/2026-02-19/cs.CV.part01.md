# 2026-02-19 · cs.CV · Part 1/1

> 论文数：56 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑02‑19 计算机视觉（cs.CV）日度研究动态报告  
**共计 56 篇论文**（第 1/1 部分），涵盖生成模型高效化、**多模态大模型**（MLLM / MLLM）在缺失模态与推理安全中的新进展、**3D 重建/SLAM 与可编辑 3D Gaussian Splatting**、医学影像与手术场景感知、**异常检测与后门攻击防御**、**遥感 / 地理空间大模型**、以及**视频理解、跨模态生成与新基准**等多个热点方向。以下按照主题进行聚类、共性概括，再逐篇阐述核心贡献、技术要点、实验设置与主要发现，并给出趋势解读与后续关注点。

---

## 1. 生成模型效率与可编辑性（Diffusion / Transformer / 3D Gaussian）

### 1.1 共同挑战与技术趋势
- **计算成本高**：Diffusion Transformers（DiT）在图像/视频生成及 3D 生成任务中已是 SOTA，但层数、token 数导致 **GPU‑hour** 与 **推理时延** 成为部署瓶颈。  
- **可编辑性需求提升**：交互式编辑、局部细化、部件替换等使用场景要求 **局部可控、无需全局重生**。  
- **动态/层次式调度**：通过 **内容感知的 Patch 大小/层深度** 动态调整，或 **外部检索库** 注入真实几何信息，成为提升效率与多样性的主流思路。  

| 论文 | 关键技术 | 目标任务 | 主要实验结果 |
|------|----------|----------|--------------|
| **DDiT** | 动态 Patch 大小随 denoising timestep 调整 | 图像/视频生成 | 最高 3.52×（FLUX‑1.Dev）/3.2×（Wan 2.1）加速，感知质量不降 |
| **Amber-Image** | 时间步敏感的深层剪枝 + 双流‑单流混合 | 文本‑图像 T2I 轻量化 | 参数削减 70%，GPU‑hour < 2000，DPG‑Bench/LongText‑Bench 上保留“大模型”质量 |
| **PartRAG** | 检索增强的 Part‑level 3D 生成（层次对比检索）+ Masked 部件编辑器 | 单图像 3D 生成 + 局部编辑 | Chamfer Distance 从 0.1726→0.1528，F‑Score 0.747→0.844，推理 38 s，编辑 5‑8 s |
| **NRGS‑SLAM** | 3D Gaussian + 可学习位形概率 + 贝叶斯自监督 | 内镜非刚性 SLAM | 相机位姿 RMSE ↓≈50%，重建逼真度领先 SOTA |
| **B³‑Seg** | 解析 Expected Information Gain + Beta‑Bernoulli Bayesian 更新，实现 **相机‑自由、无训练** 的 3DGS 分割 | 交互式 3D 资产编辑 | 仅几秒完成全局分割，精度逼近有监督方法 |
| **3D Scene Rendering with Multimodal Gaussian Splatting** | 融合稀疏雷达/汽车雷达深度信息引导 GS 初始化 | 多模态 3D 场景渲染 | 在低光、雨雾等视觉不佳环境下保持高质量渲染 |
| **GASS** | Geometry‑Aware Spherical Sampling（在 CLIP 嵌入空间上分离 Prompt‑dependent 与 Prompt‑independent 变异） | 提升 T2I 生成多样性 | 在 DiT、U‑Net、Flow 等多种 backbone 上实现显著多样性提升，图像保真度基本不变 |
| **CORAL** | 通过显式的 Query‑Key 对齐 loss 与 Entropy Minimization，强化 DiT 中人物‑服装对应 | 虚拟试衣（VTON）| 对齐度提升，局部细节保持更好，客观与主观评测均优于基线 |

#### 趋势解读
1. **动态 Token 化/层裁剪**（DDiT、Amber‑Image）正成为 **推理时自适应** 的核心手段，可在保持感知质量的同时显著降低 FLOPs。  
2. **检索增强**（PartRAG）和 **外部传感器融合**（Multimodal GS）提供 **物理可行的多样性**，突破学习先验的长尾瓶颈。  
3. **可编辑 3D 表示**（NRGS‑SLAM、B³‑Seg、PartRAG）趋向 **局部编辑、无全局重生**，为影视、游戏、医学手术导航提供了实用路径。  

---

## 2. 多模态大模型：缺失模态、推理偏差与安全防护

### 2.1 共同挑战与技术趋势
- **模态缺失**：真实场景往往只有部分模态可得（音频、视觉、临床记录），传统 MLLM 需要全部输入。  
- **语言偏差 / 视觉依赖**：LVLM/MLLM 在大量文本信息主导的数据上倾向 “语言先验”，导致 **视觉 grounding** 不足。  
- **安全风险**：对比学习、CLIP 等跨模态模型易受 **后门触发**（BadCLIP++），且在 **对抗/伪造视频** 环境中表现脆弱。  

| 论文 | 关键技术 | 任务 | 重要发现 |
|------|----------|------|----------|
| **PRIMO** | 监督潜在变量建模把缺失模态视作 latent，利用多次抽样得到边缘预测 & 影响度度量 | 多模态预测（Audio‑Vision MNIST、MIMIC‑III） | 当模态缺失时表现接近单模态基线；全模态时接近多模态基线；提出基于方差的**实例级影响度**指标 |
| **VIG** (Focusing Where Vision Matters) | 基于 perplexity 的 **Visual Information Gain**（VIG）度量，指导 **高 VIG 样本/Token** 的选择性训练 | LVLM 视觉 grounding 提升 | 训练成本显著降低（仅聚焦视觉有效样本），语言偏差显著削减 |
| **EntropyPrune** | 矩阵熵视角寻找 “Entropy Collapse Layer”，在该层进行 **信息价值量化** 与 token 剪枝 | MLLM 推理加速 | 最高 64× 理论速度提升，LLaVA‑1.5‑7B FLOPs ↓68.2%，性能保持 96% |
| **BadCLIP++** | 语义‑融合 QR 微触发 + 半径收缩、中心对齐、曲率控制、弹性权重合并，提供 **隐蔽且持久** 的后门 | 多模态对比学习安全 | 0.3% 注入率下 ASR 达 99.99%，在 19 种防御下仍保持 > 99.90% |
| **EA‑Swin** | 完全 **Embedding‑Agnostic** 的 Swin Transformer，在预训练视频嵌入上直接建模时空依赖 | AI‑生成视频检测 | 在 130K EA‑Video 数据集上准确率 0.97‑0.99，跨生成器泛化显著提升 |
| **EAGLE** | 结合专家检测器阈值引导 Prompt 选择 + Confidence‑Aware Attention Sharpening，实现 **tuning‑free** MLLM 异常检测 | 工业异常检测 | MVTec‑AD 上准确率提升至 94.4%，接近微调方案，保持语义推理能力 |
| **GraphThinker** | 用 Event‑based Video Scene Graph (EVSG) 约束 MLLM 生成，强化 **视觉‑时间 grounding**，并加入视觉注意力奖励 | 视频推理（RexTime、VidHalluc） | 对时间幻觉降低 9.8%（Seq Hall）/7.6%（Binary QA） |
| **Counterfactual Action Guidance (CAG)** | 双分支：标准 VLA 与 **Vision‑only** 模块对比，抑制语言缺失时的视觉捷径 | VLA 机器人指令执行 | LIBERO‑CF 上语言遵循提升 9.7%，任务成功率提升 3.6%（无额外训练） |

#### 趋势解读
1. **缺失模态的潜变量推断**（PRIMO）提供了 **统一的概率框架**，使模型能在训练/推理阶段灵活利用不完整数据。  
2. **量化视觉贡献**（VIG、EntropyPrune）帮助研究者把 **稀疏的视觉信息** 变成可决策的训练信号，缓解 LVLM 的语言‑bias。  
3. **后门防御与检测**正向 **可解释性** 与 **鲁棒性** 双向推进：BadCLIP++ 展示了“微触发+宽谷”策略的极端持久性，而 EA‑Swin 则通过 **Embedding‑agnostic** 结构提升模型对合成视频的检测能力。  
4. **交叉模态推理**（GraphThinker、CAG）通过显式的 **结构化图** 与 **双分支对比**，在视频/机器人任务中显著降低幻觉与误判。

---

## 3. 医学影像、手术感知与生物医学应用

### 3.1 关键技术与临床价值
- **结构感知评分**：StructCore 用结构化异常分布取代 max‑pool，实现更稳健的 **UAD 图像级判别**（MVTec‑AD AUROC 99.6%）。  
- **手术场景几何标注**：Cholec80‑port 为腹腔镜手术中 **套管口** 提供几何一致的分割，用于 SLAM 与图像拼接的 **噪声抑制**。  
- **内镜非刚性 SLAM**（NRGS‑SLAM） 与 **4D 单目重建**（Local‑EndoGS）分别突破 **姿态‑变形耦合** 与 **无深度先验** 的难题。  
- **组织抓取点预测**（Attachment Anchors）通过 **几何‑机械锚点** 表征提升 **结直肠手术** 中抓取点的鲁棒性。  
- **HER2 评分**（LGD‑Net）利用 **跨模态潜在空间映射** 与 **任务‑特定正则化**（核分布、膜强度）在仅 H&E 切片上实现 **高效、无像素级生成** 的 HER2 预测。  

| 论文 | 方法亮点 | 数据/实验 | 结果要点 |
|------|----------|----------|----------|
| **StructCore** | 结构化特征 φ(S) + Mahalanobis 校准（无需训练） | MVTec‑AD / VisA | 图像级 AUROC 99.6% / 98.4% |
| **Cholec80‑port** | SOP 明确定义袖口掩码，去除中心腔体 | 公开 Cholec80 + 统一清洗 | 跨数据集鲁棒性提升（定量对比未给出） |
| **NRGS‑SLAM** | 可学习变形概率 + 贝叶斯自监督 | 多公开内镜数据 | 位姿 RMSE ↓≈50%，重建逼真度领先 |
| **Attachment Anchors** | 将组织‑附着几何映射为统一坐标系 | 90 例结直肠手术 | OOD 场景下显著提升抓取准确率 |
| **LGD‑Net** | 跨模态 latent‑guided 双流，加入核分布/膜强度约束 | BCI HER2 公共数据集 | 超越所有基线，推理仅 H&E 单模态 |
| **Depth‑augmented Liver AR** | 结合深度+轮廓的 Rigid 初始化 + 统计形变模型 | 公共腹腔镜肝脏数据 | 均值 TRE 14.73 mm，深度提升 Rigid 对齐 |
| **PESTGAN** | 物理编码 PhyCell（近似涡度方程）+ 双判别 | Digital Typhoon 4× 超分 | 结构保真度显著提升，保持像素误差竞争力 |
| **QuPAINT** | 物理‑信息合成数据 Synthia + Physics‑Informed Attention | 多种 2D 光学显微镜 | 在 QF‑Bench 上实现跨材料、跨平台泛化 |

#### 趋势解读
- **物理约束嵌入（PESTGAN、PhyCell）** 与 **几何一致的标注** 正在推动医学影像从“纯数据‑驱动”向 **模型‑物理耦合** 转变。  
- **跨模态潜在对齐**（LGD‑Net、QuPAINT）显示了 **无需像素级生成** 的高效路径，为资源受限地区的临床决策提供可行方案。  
- **非刚性 SLAM 与 4D 重建**（NRGS‑SLAM、Local‑EndoGS）通过 **贝叶斯自监督** 与 **窗口化全局表示**，显著提升 **真实手术环境** 的鲁棒性。

---

## 4. 遥感、地理空间与环境监测

### 4.1 共同主题
- **多模态卫星时序学习**（Tree crop mapping、AlphaEarth 高度预测）利用 **光学 + SAR** 或 **Earth Embedding** 抽取隐含的地形信息。  
- **工具化地理智能体**（OpenEarthAgent）与 **在线元学习**（Relevance‑guided Meta‑learning）建立 **概念‑驱动的主动采样** 框架。  
- **大模型零样本分割**（Training‑free Remote Sensing Seg）通过 **SAM** + **CLIP** 实现 **纯推理** 的遥感语义分割。  

| 论文 | 核心方法 | 任务/数据 | 关键结果 |
|------|----------|-----------|----------|
| **Tree crop mapping** | Sentinel‑1/2 多模态时序 DL | 10 m 树作物全南美映射 | 约 11M 公顷树作物，23% 与 2000‑2020 森林损失关联 |
| **Inferring Height from Earth Embeddings** | 使用 AlphaEarth 10 m 嵌入 + U‑Net++ | DSM 高度回归 | R²=0.84（U‑Net++），测试 RMSE≈16 m |
| **OpenEarthAgent** | 统一工具库 + 轨迹‑基策略学习 | 14.5k 任务，107k 工具调用 | 多模态遥感、灾害监测等场景表现领先 |
| **Relevance‑guided Online Meta‑Learning** | 概念加权不确定采
