# 2026-01-08 · cs.CV · Part 1/1

> 论文数：78 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑01‑08 cs.CV 每日研究动态报告**  
（共 78 篇论文）

---

## Ⅰ. 本日热点主题概览  

| 主题 | 涉及篇目（≈） | 主要技术趋势 |
|------|----------------|--------------|
| **视觉‑语言/多模态大语言模型（VLM / MLLM）** | 1、4、10、14、18、29、31、32、34、36、41、42、44、45、50、51、54、58、59、61、66、70、73 | ① **LLM‑驱动的交互式代理**（Forest‑Chat、WebCryptoAgent、AgentCompress）<br>② **多模态推理 + 结构化链式思考**（Re‑Align、Chain‑of‑View、VideoAuto‑R1）<br>③ **跨模态对齐评估与几何度量**（HyperAlign、ProtoScore、HuForDet）<br>④ **面向特定领域的 VLM 适配**（Agri‑R1、RepMD、HUR‑MACL、GeM‑VG） |
| **3D 医学图像分割 / 合成** | 2、5、11、24、55、56、63、64、68 | ① **稀疏 token / 视觉‑语言压缩**（TokenSeg、MoE3D）<br>② **条件生成提升稀缺标注**（3D conditional synthesis、FlowLet）<br>③ **多架构协同学习**（HUR‑MACL、DB‑MSMUNet）<br>④ **量化与混合模型在医学场景的轻量化**（SRU‑Pix2Pix、EdgeLDR） |
| **3D 重建、几何表示与高效渲染** | 19、37、43、49、55、61、65、68、71、78 | ① **Gaussian Splatting 与稀疏/层次表示**（ProFuse、OceanSplat、Sketch&Patch++）<br>② **超曲面/物理约束的几何推理**（HyperAlign、Bi‑Orthogonal Factor Decomposition）<br>③ **跨模态/多视角一致性**（PlenopticDreamer、OceanSplat）<br>④ **从 2D → 3D 的跨域生成**（QNeRF、Mesh4D） |
| **视频理解、生成与长序列推理** | 22、32、41、46、52、58、59、62、71 | ① **对抗性“硬负例”生成提升 VLM 稳定性**（CounterVid）<br>② **工业级长视频推理平台**（Scaling VLMs for Pharma）<br>③ **几何驱动的视频世界模型**（VerseCrafter、PlenopticDreamer）<br>④ **有效的多模态推理框架**（VideoAuto‑R1、Chain‑of‑View） |
| **安全、鲁棒性与对抗防御** | 4、18、38、50、54、55、57、65、70 | ① **从设计概念捕获 meme 演化**（RepMD）<br>② **Adversarial 视觉补丁及其高阶迭代**（Higher‑order patches）<br>③ **基于内部注意头的幻觉根因分析**（Mechanisms of Prompt‑Induced Hallucination）<br>④ **基于自省的双因果校准**（Vision‑Language Introspection） |
| **轻量化、边缘‑云协同与资源感知** | 2、7、16、17、30、66、67、70、73、77 | ① **稀疏 token / 边缘‑云分工**（TokenSeg、AIVD）<br>② **自适应压缩、任务感知路由**（AgentCompress）<br>③ **特化 MCU 与 NPU 网络**（STResNet / STYOLO、EdgeLDR）<br>④ **混合强化学习的安全评估**（Deployment Operational Deviations） |
| **评估基准、数据集与方法论创新** | 12、13、15、21、23、30、33、34、36、40、43、45、47、48、57、69、74、79（未列出） | ① **新数据集驱动新任务**（Forest‑Change、LEVI‑MCI‑Trees、FLIR‑IVSR、SOVABench、MG‑Data‑240K）<br>② **评估指标的几何化或偏差建模**（ProtoScore、HyperAlign、HuForDet）<br>③ **人‑机协同的主动标注/编辑基准**（MiLDEBench、MiLDEEval） |

> **总体趋势**：  
> - **跨模态大模型向任务化、可解释化、交互式**转变，LLM 充当 “调度员/编排器”，负责多模型的协调与自然语言交互。  
> - **稀疏/层次表示 + 物理先验** 成为 3D 医学、几何重建、视频生成的核心加速手段。  
> - **安全/可靠性** 从“后处理检测”走向“模型内部因果可解释”，尤其在 VLM 幻觉、恶意 meme 与对抗补丁上取得突破。  
> - **边缘‑云协同、任务感知压缩、量化** 继续压低算力门槛，使大模型可在真实工业、医疗、无人机等场景部署。  

---

## Ⅱ. 详细论文梳理  

### 1. 视觉‑语言与多模态大语言模型  

| 编号 | 题目 | 任务 / 场景 | 方法亮点 | 数据集 / 实验结果 |
|------|------|--------------|----------|-------------------|
| **1** | **Vision‑Language Agents for Interactive Forest Change Analysis** | 高分辨率卫星影像的像素级变化检测 + 语义变化说明 | ① 多层次变化解释（MCI）视觉‑语言骨干；② LLM 负责任务编排，实现自然语言查询；③ 新建 **Forest‑Change** 数据集（双时相影像 + 像素 mask + 多粒度描述） | 在 Forest‑Change 上 mIoU = 67.10%，BLEU‑4 = 40.17%；在 LEVIR‑MCI‑Trees（树木子集）上 88.13%/34.41%。 |
| **4** | **All Changes May Have Invariant Principles** | 有害 meme 检测（跨类型、跨时间） | 使用 **Design Concept Graph (DCG)** 抽取 meme 设计步骤；在 DCG 上引导 **Multimodal LLM**（MLLM）进行判断 | 最高准确率 81.1%；对新 meme 类型轻微下降；人类标注效率提升至 15‑30 s/条。 |
| **10** | **Agri‑R1: Agricultural Reasoning for Disease Diagnosis** | 农业病害识别与问答（数据稀缺） | 自动合成高质量推理数据（仅 19% 标注量）；使用 **GRPO**（Group Relative Policy Optimization） 进行 RL 微调；奖励函数融合行业词典与模糊匹配 | 3 B 参数模型在 CDDMBench 上相当于 7‑13 B 基线；疾病识别 +26%·识别准确率提升，跨域泛化提升 26.1 分。 |
| **14** | **Forge‑and‑Quench** | 统一 VLM 中的图像生成与理解 | 先让 MLLM 生成 **增强指令** → 通过 **Bridge Adapter** 转化为 **Bridge Feature**（虚拟视觉表征）→ 注入 T2I 主干作为视觉引导 | 在多个 T2I 模型上显著提升图像细节、保留指令语义，且无需重新训练 MLLM。 |
| **18** | **Skeletonization‑Based Adversarial Perturbations on LLM’s Mathematical Text Recognition** | 针对数学公式图像的对抗攻击 | **骨架化** 降维 + 目标式搜索，实现对 **ChatGPT** 等大模型的视觉文本识别进行高效扰动 | 通过字符和语义层面的对比实验，展示攻击成功率与对抗样本的可解释性。 |
| **29** | **SOVABench: Vehicle Surveillance Action Retrieval Benchmark** | 监控视频中车辆行为检索（动作与时序判断） | 基于 **MLLM** 生成描述后构建可解释嵌入；提供 **inter‑pair / intra‑pair** 两种评估协议 | 对比多种 VLM，仍表现出动作区分的显著难度，证明基准的挑战性。 |
| **31** | **DivAS: Interactive 3D Segmentation of NeRFs via Depth‑Weighted Voxel Aggregation** | 对 NeRF 场景进行交互式分割 | 2D SAM mask + NeRF depth 共同细化 → CUDA 快速体素聚合 (<200 ms) | 在 Mip‑NeRF 360 与 LLFF 数据上保持与优化型方法相当的分割质量，但速度提升 2‑2.5×。 |
| **32** | **Scaling Vision Language Models for Pharmaceutical Long Form Video Reasoning** | 制药行业长视频（200k +）的多语言、多模态推理 | ① 大规模工业平台；② 40+ VLM 横向评测；③ **SDPA** Attention 提升 3‑8×效率 | 发现 **多模态** 能显著提升任务 8‑12 条；对 **时间对齐** 与 **关键帧检测** 为瓶颈。 |
| **34** | **Prototypicality Bias Reveals Blindspots in Multimodal Evaluation Metrics** | 评价指标偏向原型导致误评 | 新建 **ProtoBias** 对比 “语义正确但非原型” vs “原型但语义错误”；提出 **ProtoScore** (7 B) 改进误判率 | CLIPScore、PickScore 等广泛误排，ProtoScore 在 7 B 参数下接近 GPT‑5‑级别鲁棒性。 |
| **40** | **From Understanding to Engagement: Personalized pharmacy Video Clips via VLMs** | 药学视频剪辑自动化 | **Cut & Merge** + 角色‑驱动 Prompt 注入；结合 **ALM** 与 **VLM** 形成端到端管线 | 在 16 159 条药学视频上实现 3‑4× 加速、成本 ¼，Clip 质量（coherence 0.348 / informativeness 0.721）优于 Gemini‑2.5‑Pro。 |
| **41** | **Driving on Registers** | 端到端自动驾驶（多摄像头） | **Camera‑aware Register Tokens** 将多视角特征压缩；两层 Transformer 解码轨迹并给出安全/舒适/效率子分数 | 在 NAVSIM‑v1/v2 与 HUGSIM 上超越或匹配最强基线，计算量显著下降。 |
| **42** | **UniLiPs: Unified LiDAR Pseudo‑Labeling with Geometry‑Grounded Dynamic Scene Decomposition** | 无标签 LiDAR 的伪标注 | 利用时间‑几何一致性把 2D/文本模型信号投射至 3D；迭代更新确保几何‑语义相互约束 | 在三大公开数据集上优于现有伪标记方法；仅 1% 的真实标签可提升深度预测 51.5%（近距）/22%（远距）MAE。 |
| **44** | **Re‑Align: Structured Reasoning‑guided Alignment for In‑Context Image Generation and Editing** | In‑Context 图像生成/编辑（多图像） | **IC‑CoT**（In‑Context Chain‑of‑Thought）实现语义目标与参考图像分离；用 RL‑surrogate 奖励对齐结构化推理文本与生成图像 | 在同规模竞争模型上取得明显优势，验证结构化推理对生成质量的贡献。 |
| **45** | **VERSE: Visual Embedding Reduction and Space Exploration** | 文档理解视觉嵌入分析与合成数据增强 | 聚类可视化 + 合成 **MERIT** 数据；在真实 MERIT Secret 上提升 F1，且不牺牲通用性 | 证明可视化嵌入空间诊断对模型提升的直接价值。 |
| **50** | **Vision‑Language Introspection: Mitigating Overconfident Hallucinations in MLLMs via Interpretable Bi‑Causal Steering** | VLM 幻觉抑制 | 两阶段：① **属性内省** 检测冲突 → 定位视觉锚点；② **双因果调节** 对视觉证据进行动态抑制/强化 | 对 MMHal‑Bench 幻觉率下降 12.67%，整体准确率提升 5.8%。 |
| **51** | **CoV: Chain‑of‑View Prompting for Spatial Reasoning** | 3D 环境问答（EQA） | **视角选择代理** + 细粒度视角调整，循环获取新视角直至上下文满足；不需要模型再训练 | 在 OpenEQA、ScanQA、SQA3D 上显著提升，最高 +13.62% LLM‑Match。 |
| **54** | **Mechanisms of Prompt‑Induced Hallucination in Vision‑Language Models** | 解析 Prompt‑Driven 幻觉根因 | 通过注意头消融定位 **PIH‑heads**（负责 Prompt‑Copy），在 3 种 VLM 上削减幻觉 ≥40% | 证明幻觉可通过结构化注意力删减实现低成本缓解。 |
| **58** | **PlenopticDreamer: Plenoptic Video Generation** | 多视角一致的生成式视频（相机控制） | ① 多入单出条件视频模型 + ② 自动检索历史生成帧作 “记忆”；加入 **自调节** 与 **长视频条件** | 在 Basic 与 Agibot 基准上获得 SOTA 视觉质量与视角同步。 |
|
