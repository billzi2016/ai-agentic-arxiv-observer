# 2026-05-03 · cs.CV · Part 1/1

> 论文数：48 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑05‑03 计算机视觉（cs.CV）每日研究动态报告  

> **数据来源**：本日 48 篇 cs.CV 预印本的标题与摘要（arXiv）。  
> **撰写原则**：全部基于摘要原文，严格不造假；保留模型、数据集、方法的英文原名；尽可能覆盖每篇论文的核心贡献、技术要点、实验对象与潜在应用；相同或相近方向的工作先归纳共性，再逐篇点评差异与亮点。  

---  

## 1. 本日热点方向概览  

| 热点方向 | 关联论文（编号） | 主要技术/概念 | 典型应用场景 |
|----------|-------------------|----------------|---------------|
| **A. 视觉‑语言模型的主动感知（Active Perception）** | 2, 4, 5, 6, 14, 26, 47 | *在推理过程中主动请求/生成视频帧、检索关键帧、或动态调节自生成字幕的使用*；采用 **Chain‑of‑Thought (CoT)**、**FiLM/AdaGN**, **GEASS**, **CSteer**, **Self‑Captioning + Interaction Gate** 等训练‑或 **零‑shot** 模块。 | 视频问答、长时段视频推理、跨模态检索、降低模型“语言捷径”依赖。 |
| **B. 可控/高效扩散模型（Diffusion）** | 1, 28, 41 | *瓶颈激活控制（SteeringDiffusion）*、*解耦解剖‑疾病扩散（DADD）*、*数据‑自由 LoRA 迁移（CASA）*。 | 文生图、医学影像进展合成、跨任务 LoRA 重用。 |
| **C. 效率‑可伸缩的 Transformer / ViT** | 10, 17, 30, 31, 46 | *动态参数化代替显式 Attention*、*多轴（架构‑Token‑Bitwidth）联合压缩*、*本地 Blendshape 剪枝*、*KV Cache 按流式拆解*、*点云裁剪策略*。 | 移动端推理、长视频流、点云大规模语义分割、嵌入式视觉。 |
| **D. 多模态世界模型与嵌入式导航** | 8, 15, 35, 43, 48 | *检索增强生成（TrajRAG）*、*Gaussian‑Language 3D map (GLMap)*、*多模态表示对齐（M²‑REPA）*、*3D Gaussian Splatting 可靠性评估*、*VT‑Bench 跨模态基准*。 | 零‑shot目标导航、自动驾驶仿真、数字孪生、跨模态推理。 |
| **E. 公平/鲁棒的自监督与主动学习** | 9, 42, 44, 45 | *加权熵（Weighted Entropy）主动学习*、*ProtoFair 对比学习的伪反事实对*、*跨脚本阿拉伯手写识别*、*Segmentation‑driven SignMAE*。 | 医学分割公平性、去偏自监督特征、低资源语言/手语识别。 |
| **F. 医学影像特化模型** | 6, 16, 22, 24, 27, 38 | *Fisher Vector 编码 + Hybrid CNN‑ViT*、*自适应纹理‑感知遮罩（ATMask）*、*基于证据的 CT 报告（MedScribe）*、*GAN 数据增强*、*几何先验 Sparse Autoencoder (GeoSAE)*、*动态卷积的红外‑可见融合（EAPFusion）*。 | 病理分类、牙科 CBCT、放射报告、数据稀缺环境的合成。 |
| **G. 交互式/机器人感知** | 13, 23, 25, 32, 39, 40, 48 | *运动感知缓存（MotionCache）*、*4D 世界模型 Embody4D*、*混合视觉遥测（HEVC+JPEG ROI）*、*羽毛球姿态‑GRF 数据集*、*同步 2D/3D 检测（SimPB++）*、*CAD 生成框架（CADFS）*、*视觉‑表格统一基准（VT‑Bench）*。 | 自动驾驶、机器人操作、遥感/航拍、体育生物力学、工业 CAD 生成。 |

> **趋势解读**：  
> 1. **训练‑免费/零‑shot 结构** 成为主流。多个工作（2、4、14、26、31）在不改动基础模型的前提下，通过轻量化的“查询‑调度‑门控”机制实现显著提升。  
> 2. **扩散模型的细粒度可控化**（1、28）突破了“全局噪声调节”的粗粒度限制，首次在 **内容‑风格**、**解剖‑疾病** 两个正交维度上实现连续、单标量控制。  
> 3. **效率与可伸缩性** 从 **算子层面（动态参数化）** 到 **体系结构层面（多轴联合压缩）** 再到 **数据流层面（流式 KV 缓存、运动感知缓存）**，形成完整技术栈。  
> 4. **公平/鲁棒的自监督** 方向从 **分类** 延伸到 **细粒度分割**（9）和 **跨脚本识别**（44），显示出对资源受限与社会责任的双重关注。  
> 5. **多模态世界模型** 通过 **检索‑增强生成**（8）和 **几何‑语言双模接口**（15）实现了 **跨任务、跨模态的零样本迁移**，为 Embodied AI 与自动驾驶提供了通用底座。  

---  

## 2. 代表性工作细述（按热点划分）

### 2.1 主动感知与视觉‑语言协同（Active Perception for VLMs）

| 论文 | 关键创新 | 实验/数据集 | 结果亮点 |
|------|----------|------------|----------|
| **[2] Act2See** | 将 **视频帧检索/生成** 均纳入 **Chain‑of‑Thought**，通过 **Supervised Fine‑Tuning (SFT)** 学得高质量推理轨迹；模型在推理时自行决定何时调用帧。 | 通过前沿 VLM 产生的推理轨迹，验证集 *VideoEspresso*、*ViTIB*、*Video‑MME*、*EgoNormia*、*VCR‑Bench*。 | 在所有基准上实现 **新 SOTA**，显著超过同等规模或更大模型。 |
| **[4] Video Active Perception (VAP)** | **训练‑免费** 框架，视为 **数据获取的主动感知**；使用轻量文本条件视频生成模型作为 “先验世界模型”。 | 长时段视频 QA 数据集：*EgoSchema、NExT‑QA、ActivityNet‑QA、IntentQA、CLEVRER*。 | 在 **零‑shot** 场景下提升 **5.6×** 帧使用效率，答案准确率超 GPT‑4o、Gemini‑1.5 Pro。 |
| **[5] IMPACT‑HOI** | **混合‑initiative** 标注框架，针对 **egocentric 程序视频** 的 **HOI 事件图**；通过 **信任校准控制器** 在 **直接查询 / 人类确认 / 保守完成** 三种策略间平衡。 | 用户实验（9 人） → 手动标注动作降低 **13.5%**，事件匹配率 **46.67%**，无违规。 | 代码公开，提供了用于机器人学习的高质量结构化监督。 |
| **[14] GEASS** | **训练‑免费** 的 **证据自适应章节**，对每条查询决定 **字幕（caption）** 的使用比例：依据 **干净路径置信度**、**熵降低**、**证据冲突** 三维度动态门控。 | 在 **HallusionBench** 与 **POPE** 上对 **Qwen2.5‑VL‑3B、LLaVA‑OV** 等四种 VLM 进行评测。 | 统一提升 **≈10%** 准确率，仅额外 **2 次前向**。 |
| **[26] CSteer** | **训练‑免费** 的 **Contextual Latent Steering**：先在离线阶段预计算 **上下文向量**（捕获跨区域差异与全局上下文），推理时对 LMM 表征做 **表示编辑**。 | 多数据集（未在摘要中列明），对比专门的 **Referring LMM**。 | 在大多数评测上 **超越** 专门调优模型，设定新 SOTA。 |
| **[47] Self‑Captioning Multimodal Interaction Tuning** | 提出 **Multimodal Interaction Gate** 将 **独有交互** 转化为 **冗余交互**，通过 **自生成字幕** 放大共享信息，提高鲁棒性。 | 实验显示 **视觉错误下降 38.3%**，一致性提升 **16.8%**。 | 为未来提升 VLM 抗噪与抗歧义提供新思路。 |

**共性**：  
- **“推理‑时”** 主动取证（视频帧、字幕、外部检索）取代传统的 **“一次性输入‑后”**。  
- 采用 **轻量门控/置信度** 机制完成 **训练‑免费** 或 **极少微调**，显著降低算力门槛。  
- 在 **长时段视频 QA / 多区域指代** 等任务上，框架带来的 **帧/查询效率提升** 超过 **4–5×**，且准确率同步提升。  

### 2.2 可控/高效扩散模型  

| 论文 | 核心方法 | 关键技术细节 | 评估 |
|------|----------|-------------|------|
| **[1] SteeringDiffusion** | **Bottlenecked activation control**（S‑BEC），冻结 U‑Net Backbone，学习 **prompt‑conditioned latent code → FiLM/AdaGN** 参数。 | 零初始化保证 **scale=0 时等价原模型**；**timestep‑aware gating** 限制调制到后期噪声去除阶段；**单标量** 在推理时平滑遍历 “内容‑风格” 曲面。 | 在 **Stable Diffusion 1.5 / SDXL** 多风格实验中，实现 **单调、平滑的内容‑风格折衷**；相同参数预算下比 **LoRA** 更稳健；**ControlNet**、**Rank‑1 Adapter** 不具备可比控制面。 |
| **[28] DADD** | **Disentangled Anatomy‑Disease Diffusion**：使用 **双嵌入**（解剖编码+疾病 ordinal 编码），并加入 **Feature Purifier**（交叉注意力抹除疾病通道）以及 **Triple‑Pathway Cross‑Attention** 与 **Delta Steering**。 | **Resolution‑dependent gating** 在 U‑Net 各层注入不同粒度信息；**Delta Steering** 通过 **ordinal embedding 差分** 实现 **一次前向​** 完成疾病阶段转移。 | 在 **LIMUC** 数据集上实现 **全分级高保真** 合成，显著提升下游 **分级分类** 性能。 |
| **[41] CASA** | **Cluster‑Aware Spectral Arbitration**：在 **无数据** 条件下分析 LoRA 与 **Video Diffusion**（step‑distillation / causal‑distillation）权重谱干涉；动态调节 **光谱密度** 以恢复 LoRA 效果。 | 通过 **奇异子空间** 识别 **冲突路由**（constructive overload / destructive cancellation），在 **频谱层面** 做仲裁。 | 实验表明 **风格/结构崩塌** 大幅抑制，LoRA 在视频扩散模型上的迁移成功。 |

**共性与差异**  
- **共性**：均聚焦 **“细粒度可控”**，把 **高维噪声空间** 映射为 **少量调节变量**（单标量、Delta、光谱权重），从而在 **保持基模型完整性的同时** 实现 **可解释、连续的属性调节**。  
- **差异**：SteeringDiffusion 侧重 **内容‑风格** 双向权衡，适用于 **通用图像生成**；DADD 针对 **医学内镜** 场景，必须 **分离解剖结构与病变纹理**；CASA 则是 **跨模型 LoRA 兼容性** 的 **权重空间** 研究，提供 **数据‑自由** 的迁移方案。  

### 2.3 高效 Transformer / ViT 系列  

| 论文 | 目标/方法 | 关键技术 |
|------|-----------|----------|
| **[10] Linear‑Time Global Visual Modeling** | 用 **动态参数化** 替代显式 **Attention**，实现 **线性复杂度**。 | 将 Attention 视为 **MLP** + **动态预测参数**；多种 **参数预测策略** 融入标准层；实验在视觉模型上验证等价性。 |
| **[17] Joint Architecture‑Token‑Bitwidth Optimization** | **三轴联合压缩**：NAS（AutoFormer）+ Token‑merging（ToMe）+ fp16 混合精度。 | 在 **ImageNet‑1K** 与 **IC 封装 X‑ray 缺陷** 数据集上，参数/ FLOPs/ 能耗 **10×** 降低，吞吐 **10×** 增加，精度维持工业需求。 |
| **[30] Pruned Local Blendshapes** | 对 **Mobile 端 3D Avatar** 使用 **局部线性 Blendshape 剪枝**；仅保留 **变化显著** 的局部高斯。 | 通过 **WebGPU** 实现 **120 FPS**、2K 分辨率渲染；对比全局 Blendshape 方案，细节保持更好。 |
| **[31]
