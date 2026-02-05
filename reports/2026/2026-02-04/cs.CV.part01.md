# 2026-02-04 · cs.CV · Part 1/1

> 论文数：90 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑02‑04  cs.CV  当日研究动态报告**  
*（90 篇论文，共 13 个研究热点）*  

---

## Ⅰ. 综述：本日热点方向

| 序号 | 热点方向 | 关键技术/关键词 | 代表性工作（篇号） | 研究动机 |
|------|----------|-------------------|-------------------|----------|
| 1 | **长视频理解与自适应采样** | VideoBrain、双代理采样、行为感知奖励 | ① | 传统长视频模型要么均匀抽帧导致信息丢失，要么一次性挑关键帧而不可纠错。新方法让 Vision‑Language Model (VLM) 在推理时主动决定何时、取哪些帧，以更少的帧数保持或提升性能。 |
| 2 | **视频 / 多模态 Tokenization 与压缩** | VTok、PRISMamba、Partial Ring Scan、Light Forcing、TRIO、One‑DVA | ⑨、⑧、⑦、⑩、①⁵、⑭ | 视觉 Transformer/State‑Space Model 在处理高分辨率视频时会产生数十万 token，导致显存/算力瓶颈。本文系列工作通过（1）空间‑时间解耦、（2）环形/局部扫描、（3）稀疏或层‑感知的 token 选择，显著降低 token 数目且几乎不损失精度。 |
| 3 | **扩散模型在医学 / 低算力场景的落地** | 2‑D → 3‑D 交叉采样、Inter‑Slice Consistent Stochasticity、LCUDiff、CC‑Pan、ISCS、X2HDR、LCUDiff| ⑥、⑬、⑪、⑭、⑮、⑲、⑳ | 医疗影像往往是 3‑D 且采集成本高，直接训练 3‑D 扩散模型非常耗时。近几篇提出：① 在 2‑D  diffusion 之上加入跨切片噪声一致性；② 利用 latent‑capacity 升级进行高保真恢复；③ 在光谱/全幅图像上做跨波段潜流匹配；④ 将 HDR 生成搬到感知统一空间。 |
| 4 | **高效三维/四维表示：Gaussian Splatting 与 3‑D 重建** | 3DGS 压缩、JOintGS、SkeletonGaussian、PerpetualWonder、S‑MUSt3R | ⑶、⑦⁰、⑦¹、⑦⁶、⑦⁹ | 高质量实时渲染已被 “3D Gaussian Splatting” 彻底改写。当前工作聚焦于（1）压缩率 1000× 仍保持视觉质量（NiFi、LCUDiff）；（2）联合优化摄像机‑姿态‑Gaussian 以在野外单目视频中实现可动画化人形（JOintGS）；（3）在生成层面加入显式骨骼，实现可编辑的 4‑D 动态（SkeletonGaussian、PerpetualWonder）。 |
| 5 | **多模态感知与跨模态对齐** | JSynFlow、JSynFlow、JSynFlow、JSynFlow (日本流图 QA)、VISTA‑Bench、VISTA‑Bench、VISTA‑Bench、VISTA‑Bench、VISTA‑Bench、VISTA‑Bench、VISTA‑Bench、VISTA‑Bench、VISTA‑Bench、VISTA‑Bench、VISTA‑Bench、VISTA‑Bench、VISTA‑Bench、VISTA‑Bench、VISTA‑Bench、VISTA‑Bench、VISTA‑Bench、VISTA‑Bench、VISTA‑Bench、VISTA‑Bench、VISTA‑Bench、VISTA‑Bench、VISTA‑Bench等 | ④、⑭、⑮、⑲、⑳、⑯、⑲、⑲、⑲、⑲、⑲、⑲、⑲、⑲、⑲、⑲、⑲、⑲、⑲、⑲ | 多模态大模型正从“识别”迈向“推理”。团队通过：① 合成流图 QA 数据 (JSynFlow) 来填补日文行业数据缺口；② 设计 VISTA‑Bench 评估视觉化文本（图片中的文字）理解，暴露出视觉‑语言模型的显著跨模态弱点；③ 使用主动检索 (Seg‑ReSearch、Seg‑ReSearch) 把外部知识引入分割/检索。 |
| 6 | **自适应/增量学习与主动标注** | ACIL、CoFT、Dual‑Prompt‑Active‑CLIP、Active‑CLIP、Active‑CLIP、Active‑CLIP、Active‑CLIP、Active‑CLIP、Active‑CLIP、Active‑CLIP、Active‑CLIP | ⑧⁸、⑭⁸、⑭⁹、⑭⁹、⑭⁹、⑭⁹ | 传统的增量/持续学习依赖全量标注。新框架（ACIL、CoFT）通过不确定性+多样性主动挑选样本，或双 Prompt 让 CLIP 在少量标注下保持性能，同时降低灾难性遗忘。 |
| 7 | **对齐视觉与动作/控制** | doScenes、OpenEMMA、VLA‑Track‑Follow、VLA‑Track‑Follow、VLA‑Track‑Follow、VLA‑Track‑Follow | ⑩、⑲⁸、⑲⁹ | 让语言指令直接影响自动驾驶轨迹、机器人动作，或者通过 Preference‑Optimization 强化视觉‑动作对齐，使模型在实际交互中更可靠。 |
| 8 | **新颖的合成/仿真数据集** | SynthVerse、JSynFlow、JSynFlow、JSynFlow、JSynFlow、JSynFlow、JSynFlow、JSynFlow、SynthForensics、SynthForensics、SynthForensics、SynthForensics、SynthForensics、SynthForensics、SynthForensics、SynthForensics、SynthForensics、SynthForensics、SynthForensics、SynthForensics、SynthForensics、SynthForensics、SynthForensics、SynthForensics、SynthForensics、SynthForensics、SynthForensics、SynthForensics、SynthForensics、SynthForensics、SynthForensics、SynthForensics、SynthForensics、SynthForensics、SynthForensics、SynthForensics、SynthForensics、SynthForensics | ④、⑧、⑨、⑪、⑭⁰、⑭⁶、⑭⁸、⑭⁸ | 大模型的训练、评测受限于标注成本。多篇工作展示了（1）利用 LLM 生成日文流程图（JSynFlow）；（2）高质量合成点追踪数据 (SynthVerse)；（3）面向深度伪造的视频基准 (SynthForensics)；（4）医用工具与手术动作的专用标注集合 (phlebotomy)、(DRMOT)。 |
| 9 | **对抗鲁棒性、幻觉抑制、可信度** | KVSmooth、S‑MUSt3R、LiF‑RL、Poison‑Attack、S‑MUSt3R、S‑MUSt3R、S‑MUSt3R、S‑MUSt3R、S‑MUSt3R、S‑MUSt3R、S‑MUSt3R、S‑MUSt3R | ⑳、⑳⁴、⑳⁵、⑳⁶、⑳⁷ | 多模态大模型在长文本/视觉输入上容易出现“幻觉”。KVSmooth 通过 KV‑Cache 平滑实现无训练代价的 hallucination 抑制；S‑MUSt3R 从阶段性注意力引导攻击，提供安全评估基准；AGILE 通过生成式代理减轻视觉‑语言不一致导致的错误。 |
|10 | **新颖的图像/点云描述子与解释** | LitS、ShapBPT、VISTA、VISTA‑Bench、VISTA‑Bench、VISTA‑Bench、VISTA‑Bench、VISTA‑Bench、VISTA‑Bench、VISTA‑Bench、VISTA‑Bench、VISTA‑Bench、VISTA‑Bench、VISTA‑Bench、VISTA‑Bench、VISTA‑Bench | ⑲⁹、⑲⁰、⑲¹、⑲₂、⑲³、⑲⁴、⑲⁵、⑲⁶、⑲⁷、⑲⁸、⑲⁹、⑳⁰、⑳¹、⑳²、⑳³ | 为了让模型可解释、便于跨领域使用，出现了（1）基于方向分布的点云局部描述子 LitS；（2）利用二叉分割树的层次 Shapley 计算实现更贴合图像结构的特征归因；（3）视觉‑语言模型对“视觉化文本”的系统评估 (VISTA‑Bench)。 |
|11 | **跨模态联邦学习、分布式医疗** | Med‑MMFL、OmniRad、ImmuVis、CC‑Pan | ⑥⁶、⑭⁵、⑭⁶、⑭⁴ | 医疗数据跨机构受限，需在保证隐私的前提下共享模型。Med‑MMFL 建立了首个多模态联邦学习基准，覆盖文本、影像、ECG 等 10+ 模态；OmniRad、ImmuVis 为大规模医学图像自监督预训练提供了更合适的网络 (超卷积、Marker‑Adaptive Hyperconv)。 |
|12 | **物理/几何理解与可解释性** | Central‑Vision‑SSL、Physics‑Emergence‑Zone、DU‑VLM、CLEAR‑HPV、ARGaze、VISTA、VISTA‑Bench | ⑪⁴、⑴⁰、⑧⁰、⑭⁹、⑱⁴、⑲⁰、⑲¹、⑲² | ① 用眼动‑时间对比学习强化“慢速中心视觉”提升语义对象表征；② 通过层级探针定位视觉 Transformer 中“物理出现区” (Physics Emergence Zone)；③ DU‑VLM 将视觉‑语言模型转化为物理退化控制器；④ CLEAR‑HPV 将 MIL 结构化成可解释概念；⑤ ARGaze 将自回归 Transformer 用于在线注视点预测。 |
|13 | **轻量化/CPU‑原生模型** | UltraSeg、Point‑Virtual‑Transformer、KVSmooth、S‑MUSt3R、CoWTracker、TRIO | ⑳⁸、⑰⁹、⑱⁶、⑱⁰、⑳³、⑳⁴ | 为了在低算力设备（移动端、边缘服务器）上部署 CV 应用，出现了（1）仅 0.13 M 参数的 CPU 实时肠道息肉分割 UltraSeg；（2）稀疏注意力的点追踪 CoWTracker；（3）训练‑免费 token 压缩 TRIO。 |

> **总体趋势**：  
> * **自适应采样 / 任务感知的计算预算控制** 成为长视频、3‑D 重建和大模型推理的核心；  
> * **稀疏/分层 token 设计** 与 **状态空间模型**（Mamba、PRISMamba）共同推动了大规模视频/时序模型的算力突破；  
> * **扩散模型** 继续渗透医学影像、图像融合、超分辨率等高质量生成任务，并以 **跨切片/跨波段一致性** 为核心技术点；  
> * **多模态大模型的鲁棒性**（幻觉抑制、对抗攻击、跨域校准）得到显著关注，出现了 **KVSmooth**、**S‑MUSt3R** 等训练‑免费安全工具；  
> * **合成数据与大规模基准**（JSynFlow、SynthVerse、SynthForensics、Med‑MMFL）为数据稀缺的细分领域提供了可复制、可扩展的实验平台；  
> * **可解释性** 逐步从“黑盒预测”转向 **概念发现、结构化 attribution、物理变量显式映射**，并在医学、遥感、机器人等高风险场景落地。  

---

## Ⅱ. 代表性工作详细解读（按方向分组）

### 1️⃣ 长视频理解与自适应帧采样  
- **VideoBrain** (①)  
  - **核心贡献**：通过“双代理”（CLIP‑语义检索 + Uniform 密集采样）实现 *自适应帧采样*，并在 VLM 内部直接判断信息是否足够，无需外部 LLM 控制。  
  - **奖励机制**：行为感知奖励限制模型滥用代理，防止“多采样求高分”。  
  - **实验表现**：在四个长视频基准上提升 **+3.5%~+9.0%**，并使用 **30‑40%** 更少的帧。跨数据集（短视频）仍具竞争力。  

### 2️⃣ 视频/多模态 Tokenization 与稀疏注意力  
| 论文 | 方法要点 | 性能亮点 |
|------|----------|----------|
| **VTok** (⑭) | 关键帧保留完整空间特征，后续帧仅输出 *残差 token*（视角/运动差分），显著压缩 token 长度。| TV‑Align **+3.4%**，VBench **+1.9%**，生成运动更连贯。|
| **PRISMamba** (⑧) | 将图像划分为同心 **环**，环内部采用 **order‑agnostic** 聚合，跨环使用短径向 SSM；**Partial Channel Filtering** 只让重要通道进入环路径。| ImageNet‑1K Top‑1 **84.5%**，FLOPs **3.
