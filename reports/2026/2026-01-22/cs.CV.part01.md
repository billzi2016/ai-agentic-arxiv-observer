# 2026-01-22 · cs.CV · Part 1/1

> 论文数：67 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑01‑22 cs.CV 每日研究动态报告  

**概览**  
本日共收录 67 篇计算机视觉（Computer Vision）论文，覆盖 **视频大模型、生成与扩散模型、医学/脑电多模态分析、遥感与 SAR、低标注/持续学习、系统安全、评估基准以及面向实际场景的轻量化实现** 等七大研究热点。下面按照技术主题对共性进行归纳，再分别列出每篇工作的核心贡献、方法要点、实验设置与主要发现，力求让非专业读者也能把握每项创新的实质意义。

---

## 1️⃣ 视频理解与多模态大语言模型（MLLM / VideoLLM）

### 1.1 热点共性  
- **“在‑上下文学习” 与 **“工具增强推理”** 成为突破长视频时效与记忆瓶颈的关键。  
- **事件/片段检测** 与 **记忆库** 结合，以避免冗余帧处理和信息遗失。  
- **跨模态检索 + 语言引导** 的交互式工具（如时间检索、空间/时间放大）被系统化为 **agentic**（具有工具使用能力）的 VideoLLM。  
- **评估层面**：构建合成视频基准、细粒度时空判断任务，以揭示现有模型在“情境感知”和“空间感知”上的不足。

### 1.2 代表性工作  

| 编号 | 论文标题 | 主要贡献 & 方法 | 任务 / 场景 | 关键实验与结论 |
|------|----------|-------------------|--------------|----------------|
| **[1]** | **VIOLA: Towards Video In-Context Learning with Minimal Annotations** | 将 **密度‑不确定性加权抽样** 与 **置信度感知检索/提示** 融合到 MLLM 的 **视频 ICL** 流程，实现在仅 1 % 标注预算下的跨域适应。 | 多模态大模型在 **工业 / 手术** 视频领域的低资源适配。 | 在 9 个基准、4 种 MLLM 上显著优于基线，验证了“最小注释 + 大量未标注”策略的有效性。 |
| **[7]** | **Event‑VStream: Event‑Driven Real‑Time Understanding for Long Video Streams** | 将连续视频抽象为 **离散事件序列**，通过 **密度‑置信度混合检索** 与 **持久记忆库** 实现低延迟、多步推理。 | 实时长视频（OVO‑Bench‑Realtime、Ego4D） | 相比 VideoLLM‑Online‑8B 提升 **+10.4**，在 2 小时 Ego4D 流上保持 **~70 % GPT‑5 胜率**，展示了事件驱动的记忆管理效益。 |
| **[14]** | **VideoThinker: Building Agentic VideoLLMs with LLM‑Guided Tool Reasoning** | 使用 **合成工具交互轨迹**（将视频转换为序列化字幕 → 生成工具序列 → 再映射回帧）构建 **大型合成数据集**，无需真实长视频理解能力即可训练 **agentic** VideoLLM。 | 长视频（视频问答、时间定位） | 在多项长视频基准上超过仅凭字幕的语言模型与强视频模型，验证了 **合成工具轨迹** 的训练价值。 |
| **[23]** | **Assessing Situational and Spatial Awareness of VLMs with Synthetically Generated Video** | 发布 **合成视频基准**，分别检测 **情境判断**（暴力 vs. 正常）和 **空间关系推理**（角色绑定、轨迹对齐），并提供 **颜色线索** 作为浅层提示。 | VLM 零-shot 视频分类 | 所有 evaluated VLM 仅略高于随机水平，说明当前模型缺乏细粒度时空理解；颜色线索可部分缓解，却不足以根本提升。 |
| **[54]** | **HVD: Human Vision‑Driven Video Representation Learning for Text‑Video Retrieval** | 受人类视觉“宏‑微感知”启发，提出 **帧特征选择 (FFSM)** + **补丁特征压缩 (PFCM)** 两阶段对齐机制，显著提升文本‑视频检索的噪声抑制与语义匹配。 | 文本‑视频检索（5 大基准） | 在所有基准均实现 SOTA，特别是在噪声帧比例高的场景下表现更稳健。 |
| **[55]** | **360Anything: Geometry‑Free Lifting of Images and Videos to 360°** | 将 **透视 → 球面** 转换建模为 **序列‑到‑序列** 的 **diffusion transformer**，不依赖相机标定，使用 **循环潜在编码** 消除全景接缝。 | 图片/视频全景化 | 在无相机信息的公开数据上超越几何依赖的先验方法，展示了 **纯数据驱动** 的 360° 生成潜力。 |
| **[57]** | **PyraTok: Language‑Aligned Pyramidal Tokenizer for Video Understanding and Generation** | 在 **多尺度离散化** 上加入 **语言对齐量化**，实现 **跨尺度、跨模态** 的紧耦合，显著提升零样本视频分割、动作定位等任务。 | 视频重构、文本‑视频生成、零样本理解 | 在 10 项基准实现 SOTA，且在 4K/8K 超高分辨率下仍保持稳定。 |
| **[59]** | **CamPilot: Improving Camera Control in Video Diffusion Model with Efficient Camera Reward Feedback** | 通过 **3D Gaussians 解码** 将相机位姿嵌入视频 latent，利用 **几何失真产生的奖励** 强化相机一致性。 | 视频‑相机对齐（RealEstate10K、WorldScore） | 与现有 ReFL 方法相比，显著提升相机控制精度且计算开销更低。 |

#### 1.3 趋势解读  
- **事件‑驱动记忆**（Event‑VStream）和 **工具‑增强合成数据**（VideoThinker）是当前突破 *长视频记忆遗忘* 的两条互补路径。  
- **跨模态语言对齐**（PyraTok、HVD）正在从 **“帧‑特征联合”** 向 **“语言‑引导离散化”** 迁移，提升了 **零样本/跨模态** 能力。  
- **安全评估**（Assessing Situational and Spatial Awareness）揭示了 VLM 在细粒度时空推理方面的系统性缺陷，提示后续工作需要在 **空间几何先验** 与 **时序约束** 上投入更多研究。  

---

## 2️⃣ 生成模型与扩散技术的扩展

### 2.1 共性趋势  
- **几何/结构先验 + 扩散**：采用 **超二次体 (superquadric)**、**高斯 Splatting**、**隐式函数** 等显式几何表示，提升稀疏场景的表达与渲染效率。  
- **轻量化与跨域对齐**：通过 **低秩适配**（HyperAlign）、**隐式分辨率编码**（ARDIS）或 **稀疏表示**（LL‑GaussianMap/LL‑GaussianImage）实现 **低算力 / 零标注** 生成与增强。  
- **对抗生成与一致性正则**：在 **少样本 SAR**、**神经元分割**等任务中，引入 **双分支判别器**、**循环一致性** 与 **特征插值** 来缓解数据匮乏。  

### 2.2 关键论文  

| 编号 | 论文标题 | 方法亮点 | 任务 | 实验与成绩 |
|------|----------|----------|------|------------|
| **[6]** | **SuperOcc: Toward Cohesive Temporal Modeling for Superquadric‑based 3D Occupancy Prediction** | **双时序线索（视图‑中心）** + **多‑超二次体解码** + **稀疏‑到‑体素 splatting** | 自动驾驶 3D 占用预测（SurroundOcc、Occ3D） | 获得 SOTA，且推理效率提升约 2×。 |
| **[20]** | **LL‑GaussianMap: Zero‑shot Low‑Light Image Enhancement via 2D Gaussian Splatting Guided Gain Maps** | 将 **2D Gaussian Splatting** 用作 **结构感知增益图**，实现 **无配对数据** 的低光增强。 | 低光图像增强 | 在多数据集上超越像素‑域方法，且模型体积极小（< 10 MB）。 |
| **[21]** | **LL‑GaussianImage: Efficient Image Representation for Zero‑shot Low‑Light Enhancement with 2D Gaussian Splatting** | **压缩‑即‑增强**：在 2DGS 压缩域直接完成增亮，使用 **Mixture‑of‑Experts** 与 **多目标协同损失**。 | 同上 | 保持 2DGS 高压缩比的同时实现 > 2 dB PSNR 提升。 |
| **[41]** | **HyperAlign: Hypernetwork for Efficient Test‑Time Alignment of Diffusion Models** | 训练 **Hypernetwork** 生成 **低秩适配权**，在 **推理时** 对 **Stable Diffusion / FLUX** 进行语义对齐，兼顾 **计算效率** 与 **防奖励滥用**。 | 文本‑图像生成对齐 | 在语义一致性与视觉质量双指标上超过所有已有 test‑time 对齐方法。 |
| **[52]** | **DistSeal: Learning to Watermark in the Latent Space of Generative Models** | 在 **扩散/自回归模型的潜空间** 直接植入 **可逆水印**，并可 **蒸馏** 至生成器或解码器，实现 **20× 加速** 与 **高鲁棒性**。 | AI 生成图像版权追踪 | 与像素‑域基准相当的不可感知度，且水印检测速度大幅提升。 |
| **[53]** | **ActionMesh: Animated 3D Mesh Generation with Temporal 3D Diffusion** | 将 **3D Diffusion** 延伸至 **时间轴**，并配套 **时序 3D 自动编码器** 将独立形状映射至参考网格变形，实现 **端到端动画生成**。 | 3D 动画（文本、视频、网格驱动） | 在 Consistent4D 与 Objaverse 上取得几何准确度与时间一致性双 SOTA。 |
| **[56]** | **Scaling Text‑to‑Image Diffusion Transformers with Representation Autoencoders** | 通过 **RAE‑Decoder** 在 **高维语义潜空间** 训练大规模 **Diffusion Transformer**，并系统化消除 ImageNet‑scale 设计冗余，显著提升 **收敛速度** 与 **生成质量**。 | 大模型 T2I（0.5B‑9.8B 参数） | 在 9.8B 规模上 RAE 明显优于 FLUX VAE，且后期微调不易过拟合。 |
| **[58]** | **Why Can't I Open My Drawer? Mitigating Object‑Driven Shortcuts in Zero‑Shot Compositional Action Recognition** | 通过 **共现先验正则** 与 **时序顺序正则** 抑制动词预测的 **object‑shortcut**，提升 **ZS‑CAR** 对未见动词‑对象组合的泛化。 | 零样本动词‑对象组合识别（Sth‑com、EK100‑com） | RCORE 在两数据集上显著降低 shortcut 诊断分数，提升 6‑12 % mAP。 |
| **[62]** | **FeTTL: Federated Template and Task Learning for Multi‑Institutional Medical Imaging** | 在联邦学习中 **同步学习全局模板** 与 **任务模型**，实现跨机构 **分布对齐** 与 **性能提升**。 | 眼底光盘分割、组织学转移分类 | 对比 SOTA 联邦基线提升 2% Dice 且通信费用降 90%。 |
| **[63]** | **Where is the multimodal goal post? On the Ability of Foundation Models to Recognize Contextually Important Moments** | 构建 **足球高亮片段** 基准，评测模型对 **关键子事件** 的辨识能力，发现大模型仍接近随机。 | 视频‑关键时刻检索 | 揭示多模态视频模型在 **重要性判别** 上的根本短板。 |
| **[66]** | **A Mechanistic View on Video Generation as World Models: State and Dynamics** | 从 **状态构建** 与 **动力学建模** 两大视角重新审视视频生成，提出 **显式状态压缩** 与 **因果推理** 评估方向。 | 视频生成理论 | 提出未来评估从“视觉保真度”向“功能/因果一致性”转移的路线图。 |

#### 2.3 趋势解读  
- **显式几何+扩散**（SuperOcc、ThermoSplat、ActionMesh）正在取代纯像素‑空间的稠密表征，解决 **稀疏场景** 与 **跨模态几何对齐** 的瓶颈。  
- **低秩适配 / Hypernetwork**（HyperAlign、DistSeal）展示了 **test‑time 对齐** 与 **版权保护** 的高效路径，提示未来生成模型的 **实时可调** 与 **可监管** 将成为标准需求。  
- **数据压缩域直接处理**（LL‑GaussianMap / Image）和 **多模态离散化**（PyraTok）表明 **“压缩即推理”** 的范式正在成熟，对边缘设备与高帧率需求尤为关键。  

---

## 3️⃣ 医学影像、脑电 & 脑功能成像

### 3️⃣1 共性要点  
- **基础模型迁移** 与 **多模态融合**（SAM、Foundation Models）是提升 **跨机构、跨任务** 适应性的核心。  
- **区域/子结构感知**（Sub‑
