# 2026-02-11 · cs.CV · Part 1/1

> 论文数：86 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑02‑11 cs.CV 当日研究动态报告  

**全文结构**  
1. 当日热点研究方向概览  
2. 代表性工作详解（按方向划分）  
3. 新颖方法与技术趋势  
4. 数据集、基准与评测工具的最新进展  
5. 对非专业读者的科普提示  

> 本报告严格依据每篇论文的标题与摘要撰写，所有技术细节均直接来源于摘要，未进行任何推断或捏造。专有名词、模型名称、数据集名称等均保留英文原文，以便检索与复现。

---

## 1. 当日热点研究方向概览  

| 方向 | 关键问题 | 主要贡献趋势 |
|------|----------|--------------|
| **（A）Vision‑Language / Multi‑Modal 大模型的可靠性、推理与对齐** | • 幻觉（Hallucination）与输出重复<br>• 跨模态推理、空间/时间一致性<br>• RL 与 SFT 的泛化差距<br>• 多语言/多任务统一评估 | • 通过**对抗数据（Hallucination‑Inducing Images）**、**双模态检测基准**、**强化学习/奖励建模**提升对齐<br>• 引入**C²RoPE、Rotary Positional Encoding 改进**、**图像‑文本交互（Chatting with Images）**等新型位置/时序建模手段<br>• 开放式 **自我进化（Active‑Zero）**、**跨域自适应（OmniVL‑Guard）** 框架 |
| **（B）遥感与地图/地理空间智能** | • 大尺度变化检测的长程依赖<br>• 地图问答的深度空间推理<br>• 真实场景伪造（MLLM）导致的风险 | • **ChangeTitans、VTitans** 通过神经记忆与分段注意实现高效长程建模<br>• **MapVerse、CyclingVQA** 建立大规模真实地图 QA 基准，揭示空间推理缺口<br>• **RSHallu、OmniVL‑Guard** 对遥感多模态大模型的幻觉进行系统化检测与缓解 |
| **（C）医疗影像、诊断公平性与可解释性** | • 细粒度分割模型的“黑箱”<br>• 跨人群/跨设备数据分布迁移<br>• 医疗数据的标注困难与隐私限制 | • **Med‑SegLens** 通过**模型‑diffing**定位数据偏移根因，提供潜在干预<br>• **DermFM‑Zero** 实现**零样本皮肤科诊断**并给出可解释的概念分解<br>• **Stride‑Net** 引入**公平感知的判别/对抗学习**，兼顾整体准确率与子群公平性 |
| **（D）3D 感知、几何建模与跨视角局部化** | • 稀疏点云、稀疏视图下的重建<br>• 多尺度/多视角几何对齐<br>• 实时约束下的多任务感知 | • **VTitans‑Adapter、TS‑CBAM** 为遥感变化检测提供分层特征融合<br>• **MHE / Rotated MHE** 通过 **Point Spread Function** 理论解释 Hash 编码的空间行为<br>• **MGS²‑Net、FGAA‑FPN** 融合宏观几何结构与微观尺度自适应，实现跨视角定位<br>• **LaSSM、AurigaNet** 用轻量化查询初始化和层次化任务网络实现 **实时多任务城市驾驶感知** |
| **（E）生成模型（Diffusion / Flow‑Matching / VAE）加速、控制与质量评价** | • 单步/少步采样的速度‑质量折衷<br>• 高分辨率生成的显存瓶颈<br>• 生成细节的频谱调控 | • **DE‑CM**、**Dual‑End Consistency Model** 通过子轨选取与噪声‑噪声映射实现 **1‑step 生成**（FID = 1.70）<br>• **GenDR‑Pix** 用 **pixel‑shuffle** 替代 VAE，显存降低 60%，1 s 生成 4K 图像<br>• **Dynamic Frequency Modulation**、**Latent Forcing** 通过频谱权重与显式噪声排序实现 **结构保持 + 语义调控**<br>• **FastUSP**、**FlowCache** 针对 **大模型分布式推理** 优化 kernel 启动、缓存压缩，提升 1.1‑1.3× 效率 |
| **（F）数据集、基准与评测平台** | • 真实‑场景数据稀缺<br>• 评价指标与安全隐私的统一标准缺失 | • **Garbage Dataset (GD)**、**RealHD**、**MapVerse**、**TwiFF‑2.7M**、**RSHalluEval**、**Chart‑Specification**、**DeepImageSearch**、**Footstep‑StepUP**、**AMAP‑APP** 等新数据集提供 **跨模态、跨任务、跨域** 大规模标注；<br>• **MOH**, **RSHalluCheck**, **TS‑CBAM** 等 benchmark 为 **幻觉、伪造、变化检测** 等设定统一评测协议。 |

---

## 2. 代表性工作详解（按方向划分）

### 2.1 Vision‑Language / Multi‑Modal 大模型的可靠性与对齐  

| 编号 | 论文标题 | 任务场景 | 方法亮点 | 实验/结果要点 |
|------|----------|----------|----------|----------------|
| **[1] HII‑DPO** | 消除 VLM 幻觉：利用 **Hallucination‑Inducing Images**（HIIs） | 大规模 Vision‑Language Model（VLM）在多模态任务中的 **对象幻觉** | ① 合成 **HIIs** 以捕捉“场景‑条件幻觉” ② 建立 **Masked‑Object‑Hallucination (MOH)** 基准 ③ 用 HIIs 生成 **偏好数据集** 进行细粒度对齐 | 在标准幻觉基准上 **提升 38%**，即现有 SOTA 的 **38%** 改进，且保留通用能力 |
| **[9] MapVerse** | **Geospatial Question Answering**（真实世界地图） | 大规模地图阅读、空间推理 | ① 11 837 条 **人工** 生成的 QA，覆盖 10 种地图类型 ② 评估 10 种 SOTA VLM/VLM 组合，细粒度错误分析 | 发现模型在 **分类类** 任务仍可竞争，但在 **复杂空间推理**（多步、跨尺度）上表现显著不足 |
| **[10] RealHD** | AI‑生成图像检测 | 区分真实与 AI 合成图像 | ① 730 000+ 高质量图像（文本‑to‑image、inpainting、face‑swap 等） ② 每张生成图像都有 **生成方法标签** 与 **掩码**（inpainting） ③ 基于 **Non‑Local Means noise entropy** 的轻量检测器 | 在跨模型、跨分辨率的通用检测任务上 **显著优于** 现有数据集，且提供 **噪声熵特征** 作为基线 |
| **[11] 文本驱动弱监督视频异常检测** | 多模态视频异常检测 | 异常事件定位 | ① **In‑context Learning** 生成 **多阶段文本增强** 数据 ② **多尺度 Bottleneck Transformer** 融合模态 | 在 **UCF‑Crime、XD‑Violence** 上达到最新 SOTA |
| **[12] C²RoPE** | 3D 大模型的 **Rotary Positional Encoding** 改进 | 跨模态 3D 场景推理、3D VQA | ① 将时间索引与 **Cartesian 空间坐标** 组合为三元位置索引 ② **Chebyshev Causal Masking** 解决长序列衰减 | 在 3D 场景推理与 3D VQA 基准上 **显著提升** |
| **[13] MetaphorStar** | 图像隐喻理解与推理 | 需要 **多跳推理、文化常识、ToM** 的视觉任务 | ① **TFQ‑Data**（细粒度隐喻数据） ② **TFQ‑GRPO**（强化学习） ③ 开源 32B‑参数模型在 **Multiple‑Choice、Open‑Style、True‑False** 三类问答上 **领先 20%+** | 通过 **RL + RL‑style reward** 对隐喻推理进行端到端学习 |
| **[18] DermFM‑Zero** | 皮肤科 **零样本** 诊断与概念发现 | 大规模 4 M 多模态皮肤图像，零样本检索 | ① **Masked Latent Modeling + Contrastive Learning** ② 零样本在 **20** 项基准上 SOTA ③ 临床实验显示 **普通医师准确率翻倍**，皮肤癌评估上 **超越资深皮肤科医生** | 同时通过 **稀疏自编码器** 将隐空间划分为 **可解释概念**，可抑制偏差 |
| **[20] VideoSTF** | 视频大模型输出重复（repetition）评估 | Video‑LLM 生成质量 | ① 三种 **n‑gram 重复度量** ② 10 000 条视频 & 10 种时间扰动 | 发现 **轻微时间变换** 即能触发重复，输出重复是 **安全漏洞** |
| **[26] OmniVL‑Guard** | **统一视觉‑语言伪造检测 & 定位** | 文字、图像、视频多模态伪造 | ① **Self‑Evolving CoT Generation** ② **Adaptive Reward Scaling Policy Optimization (ARSPO)** 平衡检测与定位梯度 | 在跨域伪造检测中 **提升 21.6%** 幻觉率，保持任务性能 |
| **[41] Why RL > SFT?** | VLM **后训练** 泛化差距的 **数据视角** 解释 | RL‑based 对齐 vs SFT‑based 对齐 | ① 难度筛选（Difficulty‑Curated SFT） ② 证明 **中等难度样本** 有助 OOD 泛化 | **DC‑SFT** 在多项 OOD 基准上 **超过 RL**，且更稳定 |
| **[59] Chatting with Images** | LVLM **图像交互式思考**（“与图像对话”） | 多图/视频跨区域推理 | ① **ViLaVT**：语言‑驱动的 **动态视觉编码器**，支持 **特征再编码** ② 两阶段 **监督+RL** 训练 | 在 8 项基准上 **显著提升**，尤其在 **多图空间推理** |
| **[69] Active‑Zero** | **自我进化的 VLM**：主动探索视觉环境 | 通过 **搜索器‑提问‑求解** 循环生成自适应训练任务 | 在 Qwen2.5‑VL‑7B‑Instruct 上 **整体准确率提升 5.7%**，推理能力更均衡 | 证明 **主动式 Curriculum** 对 VLM
