# 2025-06-22 · cs.CV · Part 1/1

> 论文数：41 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑06‑22 cs.CV 研究动态报告  
**数据来源**：当日 arXiv cs.CV 类别共 41 篇论文的标题与摘要。  
**撰写原则**：全部基于摘要内容，严格不捏造信息；专有名词、模型、数据集等保持原英文；面向非专业读者提供科普式解释，兼顾学术深度。

---

## 一、热点方向概览  

| 方向 | 关键技术/模型 | 主要任务/应用 | 代表性论文 |
|------|--------------|---------------|------------|
| **跨模态视觉‑语言模型 (MLLM) 与大语言模型在视觉任务中的迁移** | 多模态对齐、视觉‑语言链式思考、阶段式注意力 | 视频理解、图像‑语言对齐、问答、细粒度推理 | SurgVidLM、PostAlign、CLGRPO、MUPA、ShareGPT‑4o‑Image、From Pixels and Words to Waves |
| **多源（RGB + 热、光学 + SAR、LiDAR + 4D Radar）数据融合的高效分割/检测** | 跨模态状态空间建模、Selective‑scan、特征层次融合、State‑Space Model (Mamba) | 语义分割、目标检测、工业缺陷检测、油污检测 | CM‑SSM、OSDMamba、CmFNet、ELMAR、BeltCrack |
| **面向医疗的视觉任务：分割、问答、可解释性** | 区域感知链式思考、概念瓶颈、跨模态微调、强化学习奖励 | 病灶分割、医学 VQA、解释性诊断 | GEMeX‑RMCoT、CEDO、Pre‑Trained LLM as Segmentation Booster、CMFNet、See‑in‑Pairs |
| **三维感知与点云/动作捕捉** | 超点聚合、对比学习、逆运动学网络、运动代币化 | 点云实例分割、姿态估计、动作捕捉、姿势预测 | Relation3D、Fast Neural Inverse Kinematics、PlanMoGPT、TEM³‑Learning |
| **高效模型结构（State‑Space、Mamba、Fourier）** | 线性复杂度状态空间、Selective‑scan、FFT‑自注意力 | 实时分割、SLAM、动作生成、全局语义捕获 | CM‑SSM、OSDMamba、TEM³‑Learning、FMF‑SLAM、Enhancing VICReg |
| **合成数据、隐私安全与分布式鲁棒性** | 扩散模型多样性、PSO‑安全、负样本合成、随机游走配对 | 隐私‑安全数据共享、假阳性合成、领域迁移 | Enabling PSO‑Secure Synthetic Data Sharing、Targeted False Positive Synthesis、On the Robustness of Human‑Object Interaction Detection、IDAL |
| **工业/建筑安全监控与自动化** | 鸟瞰视角融合、GNSS‑RTK、全景 SLAM | 塔吊安全、施工现场监控、自动驾驶感知 | Bird’s‑eye View Safety Monitoring、Multimodal Fusion SLAM with Fourier Attention、Fast Neural Inverse Kinematics、ShareGPT‑4o‑Image |
| **自监督/对比学习与特征提升** | VICReg、随机游走配对、跨模态对齐、MAE | 表征学习、跨视角对应、特征通用性 | Enhancing VICReg、SAG‑VICReg、CDG‑MAE、BP‑CLIP |
| **细粒度视频理解与多任务学习** | 多路径推理、阶段式规划、全局‑局部融合 | 视频问答、情感/行为识别、驾驶辅助 | MUPA、PlanMoGPT、TEM³‑Learning、SurgVidLM |

> **总体趋势**：  
> 1. **跨模态融合向更轻量、线性复杂度迁移**（CM‑SSM、OSDMamba、FMF‑SLAM），兼顾资源受限平台（现场机器人、无人机）。  
> 2. **大语言模型从文本迁移至视觉/视频任务**，并通过两阶段或多路径设计克服“全局‑局部冲突”（SurgVidLM、MUPA、PlanMoGPT）。  
> 3. **可解释性与安全性并重**：医学 VQA 引入显式区域链路、概念瓶颈；工业安全引入负样本合成、PSO‑安全合成数据。  
> 4. **自监督与对比学习继续深化**，强调全局语义捕获和跨域通用性（SAG‑VICReg、CDG‑MAE）。  
> 5. **多模态数据（RGB‑thermal、LiDAR‑Radar、光学‑SAR）融合模式日益成熟**，实现了在特定任务上（油污检测、工业裂纹）超越传统 CNN/Transformer 方法。

---

## 二、主题细分与代表性工作  

### 1. 跨模态语义分割与工业检测  

| 论文 | 任务 | 创新点 | 关键数据集 & 结果 |
|------|------|--------|-------------------|
| **CM‑SSM** | RGB‑thermal 野外场景语义分割 | ① **CM‑SS2D** 建立跨模态时序状态空间；② **CM‑SSA** 融合全局状态与局部卷积特征；计算复杂度随分辨率线性 | 在 **CART** 数据集上取得 SOTA，参数更少；在 **PST900** 上验证泛化 |
| **OSDMamba** | 油污（Oil Spill）遥感分割 | 首个基于 **Mamba**（Selective‑Scanning State‑Space）的大模型；使用 **asymmetric decoder + ConvSSM + deep supervision** 解决小目标感受野不足 | 在两公开油污数据集上提升 **8.9% / 11.8%** F1，显著超越 CNN 基线 |
| **CmFNet** | 医学弱监督分割（CT + MR） | 三段式跨模态特征学习 + **混合监督**（scribble + intra‑modal 正则 + inter‑modal 一致性） | 在 NPC 与 WORD 数据集上超过 SOTA，甚至在全监督设置下亦优于同类方法 |
| **BeltCrack** | 工业输送带裂纹检测（序列图像） | 首个真实工业输送带裂纹数据集；提出 **Triple‑domain（时‑空‑频）特征层次融合** 基线 | 在新数据集上显著优于同类检测器，数据 & 代码已公开 |
| **PostAlign** | 多模态大语言模型（MLLM）视觉对齐与幻觉抑制 | **多模态 grounding** + **负样本拒绝**（视觉） + **选择性推理**（文本） | 在 POPE、HaloQuest、VQAv2、MME、MMBench 上显著提升细粒度视觉理解与幻觉抑制 |

**共性**：均围绕 **跨模态特征对齐** 与 **轻量化/计算友好** 两大需求展开；通过 **状态空间模型**、**跨模态注意力** 或 **多域融合** 实现 **全局信息捕获 + 局部细节保留**。  

**差异**：  
- CM‑SSM 侧重 **RGB‑thermal** 低成本机器人；  
- OSDMamba 采用 **Mamba 状态空间** 解决遥感 **小目标** 检测；  
- CmFNet 重点在 **弱监督**、跨模态医学图像；  
- BeltCrack 提供 **工业级真实数据**，并把 **时间‑空间‑频率** 三域特征引入。

### 2. 大语言模型在视觉/视频任务的迁移  

| 论文 | 任务 | 方法亮点 | 实验突破 |
|------|------|----------|----------|
| **SurgVidLM** | 手术视频全局 & 细粒度理解 | 两阶段 **StageFocus**（全局程序上下文 → 高频局部）+ **Multi‑frequency Fusion Attention** | 在自建 **SVU‑31K**（31K 视频‑指令对）上显著超越同规模 Vid‑LLM |
| **MUPA** | Grounded VideoQA（视觉证据 + 文本答案） | **Multi‑Path Agentic** 结构：三条不同顺序的推理路径 + **Reflection Agent** 进行聚合 | 参数 2 B 时即胜 7 B 竞争者；7 B 版本在 NExT‑GQA / DeVE‑QA 上创纪录 |
| **PlanMoGPT** | 文本‑to‑运动生成 | **Progressive Planning**（从稀疏全局计划到细粒度补全）+ **Flow‑enhanced Tokenizer / Decoder**（8×码本扩大、双倍下采样） | 长序列 FID 降 63.8%（0.380 → 0.141），多样性提升 49.9% |
| **CLGRPO** | 小型视觉‑语言模型推理能力提升 | 四阶段 **Incremental Training**（SFT → GRPO‑Format → GRPO‑Format+Accuracy → ClipLow GRPO）+ 自监督 COT 数据 | 在 EMOSet‑118K 上将 1 B SVLM 的准确率提升 2.77%，接近 8 B 级模型 |
| **ShareGPT‑4o‑Image** | 开放式文本‑图像 & 文本‑图像‑to‑图像生成 | 构建 **45K + 46K** 合成数据集（GPT‑4o 生成）+ **Janus‑4o** 多模态 LLM；仅 91 K 样本、6 h 训练即可实现 **text‑and‑image‑to‑image** | 与 Janus‑Pro 对比，显著提升生成质量，填补开源高质量多模态生成空白 |
| **From Pixels and Words to Waves** | 高效 VLM（消除卷积 & 自注意） | **Spectral Dictionary Token Mixer**（稀疏频率原子）+ **O(L log L)** 复杂度 | 1.1 B 参数模型在 COCO、VQAv2 上接近 BLIP‑2（仅 60% 参数，显著省显存） |

**共性**：利用 **大语言模型的自回归或自监督能力** 来组织视觉信息，常见 **两阶段/多阶段** 结构来分别捕获全局上下文与细粒局部。  

**差异**：  
- SurgVidLM 关注 **手术** 细粒度视频，需要专门的 **SVU‑31K** 数据。  
- MUPA 侧重 **视觉证据对齐** 与 **多路径推理**，参数更紧凑。  
- PlanMoGPT 解决 **动作生成** 中的 **粒度‑语义冲突**。  
- CLGRPO 关注 **小模型推理**，通过 **链式思考数据** 与 **增量训练** 提升。  
- ShareGPT‑4o‑Image 与 **From Pixels and Words to Waves** 则把 **生成** 放在核心，前者创建大规模合成数据，后者通过 **频谱字典** 替代卷积/自注意。

### 3. 医疗视觉任务：分割、问答、可解释性  

| 论文 | 任务 | 创新技术 | 数据/实验 |
|------|------|----------|-----------|
| **CEDO** | 医学 VQA 语言偏差抑制 | **MHO**（模态自适应学习率）+ **GMS**（Pareto + 梯度正交）+ **DLR**（分布自适应损失重标） | 在传统与偏置敏感基准上均显著提升鲁棒性 |
| **GEMeX‑RMCoT** | Region‑aware Multimodal Chain‑of‑Thought 医学 VQA | 新建 **RMCoT 数据集**（显式区域链式思考）+ **可验证奖励**（RL） | 仅使用 1/8 训练数据即可达到竞争性能 |
| **Pre‑Trained LLM as Segmentation Booster** | 医学图像分割（超声、皮肤、结肠镜、CT） | **冻结 LLM 层** 融入 CNN 编码‑解码器（LLM4Seg） | 在多模态医学分割上提升性能，参数增幅极小 |
| **See‑in‑Pairs** | 医疗诊断的跨患者对比 VLM | 使用 **查询 + 健康对照** 双图像 + **比较提示**；评估多种参考图像检索策略 | 在多个医学诊断数据集上显著提升，且对参考图像选择鲁棒 |
| **Targeted False Positive Synthesis** | 病灶检测（结肠息肉）假阳性生成 | **负样本聚焦扩散模型** + **Detector‑guided Adversarial Diffusion Attacker (DADA)** | 合成负样本提升检测器 F1 ≥ 2.6%/2.7%，首次将对抗扩散用于病灶检测 |
| **Deep Learning‑based Alignment Measurement in Knee Radiographs** | 膝关节对齐角度自动测量 | 基于 **Hourglass** + **Attention Gate** 的 100+ 关键点定位网络 | 平均误差约 1°，ICC 0.97（术前）/0.86（术后） |

**共性**：围绕 **降低语言偏差、提升解释性、利用稀缺标注** 三大难点展开；通过 **跨模态对齐、链式思考、冻结 LLM** 等手段，使模型在医学场景更可信、更高效。  

### 4. 三维感知、点云与动作捕捉  

| 论文 | 任务 | 方法要点 | 数据/成绩 |
|------|------|----------|-----------|
| **Relation3D** | 点云实例分割 | **自适应超点聚合** + **对比学习‑驱动的超点细化** + **关系感知自注意**（加入位置、几何） | 在 ScanNetV2/++/200、S3DIS 上取得 SOTA |
| **ELMAR** | LiDAR + 4D Radar 融合检测 | **Dynamic Motion‑Aware Encoding** 捕获雷达速度信息 + **实例不确定性估计** 矫正跨模态错位 | VoD 数据集 mAP 74.89%（全区）/88.70%（车道）@30 FPS |
| **Fast Neural Inverse Kinematics** | 3D 关键点到人体姿态逆运动学 | 高效神经网络实现 **实时**（毫秒级）IK 推断，详细结构与消融实验支撑 | 定性/定量评估显示实时捕捉能力 |
| **PlanMoGPT**（亦属动作
