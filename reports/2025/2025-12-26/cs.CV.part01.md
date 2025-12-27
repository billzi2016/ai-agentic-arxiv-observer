# 2025-12-26 · cs.CV · Part 1/1

> 论文数：47 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑12‑26 cs.CV 每日研究动态报告**  
（共 47 篇论文，全文依据摘要撰写，专有名词、模型、数据集、方法均保留英文原文）

---

## 一、整体概览

本日的 cs.CV 版面呈现出 **四大研究热点**：

| 序号 | 热点方向 | 涉及篇目（≈） | 关键技术关键词 |
|------|----------|----------------|----------------|
| 1 | **视觉‑语言模型（VLM）鲁棒性、对齐与安全** | 1、19、21、22、24、28、31、32 | Entropy‑Guided Attack、IMC、LVLM‑VA、ALEAHallu、LongFly、StreamAvatar、ProEdit、BiPS |
| 2 | **多模态协同感知与跨域融合** | 2、4、6、14、30、36、45 | V2X‑Collaboration、TPS‑SCL、DIOR、PAN、TDLP、MoFu、iOSPointMapper |
| 3 | **高效生成模型（自回归 / Diffusion）与加速推理** | 5、9、44、46、38、31、28、36、25、34 | ADT‑Tree、DPAR、Self‑E、DeFloMat、SpotEdit、ProEdit、MoFu、GenDF、Attack‑aware Deepfake Detector |
| 4 | **医学影像基础模型、诊断与安全** | 10、16、40、41、42、46、47 | SLIM‑Brain、Disentangled Anatomy Learning、Multi‑View VAE、ViT‑based HER2 scoring、Human‑like Pseudo‑colouring、DeFloMat、Pediatric Pneumonia detection |

此外，**增量学习、轻量化模型、3D 视觉、智能 GUI 代理、机器人导航、口腔/食品营养、深伪检测** 等细分方向也拥有若干代表性工作，显示出跨模态、跨任务、跨硬件的**端到端一体化**趋势。

下面按热点方向展开，先总体归纳共性，再逐篇解析核心贡献、方法亮点、实验设置与结果。

---

## 二、热点一：视觉‑语言模型（VLM）鲁棒性、对齐与安全

### 2.1 共性与趋势

1. **不确定性（Entropy）与攻击关联**  
   - 高熵 token 在 VLM 生成过程中往往是“脆弱点”。利用 entropy 进行稀疏攻击（论文 [1]）可在不提升扰动规模的前提下，实现与全局攻击相近的语义破坏。  
2. **跨模态对齐缺失**  
   - 大多数 VLM 仍然依赖 **手动对齐数据**（如 RGB‑T SOD 中的配准），导致在真实场景的**空间错位**下性能骤降（论文 [4]）。  
3. **模型自身的去噪/校准能力**  
   - 通过 **感知‑校准（perceive‑calibrate）** 或 **激活‑定位‑编辑（AL‑E）** 机制，直接调动 VLM 内部的自我纠错路径，而不是额外微调（论文 [19]、[22]）。  
4. **从对齐转向 **“alignment‑free”** 与 **可解释对齐** 方向**  
   - LVLM‑VA（论文 [21]）使用大模型生成语言解释，将“小模型”行为映射到自然语言，从而实现 **人类知识层面的对齐**。  
5. **长时空交互**  
   - LongFly（[24]）把 **历史记忆压缩** 融入 VLM，实现在 UAV 视觉‑语言导航中对 **长时序上下文** 的有效建模。  
6. **生成式交互式 Avatar 与实时渲染**  
   - StreamAvatar（[28]）与 **双阶段自回归蒸馏 + 对抗细化** 的方法，实现了 **低延迟、持续交互的数字人**，展示了 VLM 在实时人机交互中的新可能。

### 2.2 逐篇解析

| 编号 | 标题 | 任务 / 场景 | 方法核心 | 关键实验 / 结果 | 亮点 |
|------|------|-------------|-----------|-------------------|------|
| **[1]** | *High‑Entropy Tokens as Multimodal Failure Points in Vision‑Language Models* | 揭示 VLM 生成中的薄弱环节；提出稀疏 adversarial 攻击 | **Entropy‑Guided Attack (EGA)**：先计算每一步的 token entropy，只在前 20% 高熵 token 上施加扰动；构建 **Reusable Token Bank** 提升跨模型迁移性 | 对 3 大开源 VLM（多架构）实现 93‑95% 攻击成功率，危害率 30‑38%；验证高熵 token 在不同模型间的可转移性 | 首次量化“高熵 token”在 VLM 稳定性中的贡献，提供稀疏攻击新思路 |
| **[19]** | *Perceive and Calibrate: Analyzing and Enhancing Robustness of Medical Multi‑Modal Large Language Models* | 医疗 VLM 对噪声的鲁棒性评估与提升 | **IMC 框架**：<br>• **PDC**（视觉）利用 VLM vision encoder 进行噪声感知并基于原型进行特征校准；<br>• **SMS**（文本）通过自评估的多代理系统对噪声文本进行自我纠正 | 构建 11 种噪声（图像 + 文本）基准，实验表明在所有噪声下均刷新 SOTA；对齐后模型在临床安全阈值内表现更稳 | 首次在 **跨模态**（图像+文本）层面使用 **training‑free** 校准手段，大幅提升医学 MLLM 的鲁棒性 |
| **[21]** | *LVLM‑Aided Alignment of Task‑Specific Vision Models* | 将 **大视觉‑语言模型** 用作“解释‑校准”桥梁，使小模型行为符合人类领域知识 | **LVLM‑VA** 双向接口：① 把小模型的预测映射为自然语言解释；② 将专家提供的 **类级文字规范** 转化为图像层面的批评信号，反馈给小模型 | 在合成与真实数据集上验证，显著降低对 **spurious features** 与 **group bias** 的依赖，且无需细粒度标签 | 创新性把 **LVLM** 直接用于 **模型对齐**，而非仅做生成或检索 |
| **[22]** | *Look Closer! An Adversarial Parametric Editing Framework for Hallucination Mitigation in VLMs* | 缓解 VLM 生成时的 **Hallucination**（内容与图像不匹配） | **ALEAHallu**：① 构建 **positive / negative** 激活数据集；② 通过 **差分隐藏层** 找出易产生幻觉的参数簇；③ 用 **adversarial tuned prefixes** 强制模型在这些簇上更依赖视觉证据 | 在多模态生成与判别任务上均实现显著下降幻觉率；代码已开源 | 将 **参数层面的对抗编辑** 与 **激活分析** 相结合，提供对抗式幻觉抑制新范式 |
| **[24]** | *LongFly: Long‑Horizon UAV Vision‑and‑Language Navigation with Spatiotemporal Context Integration* | UAV 在灾后搜索等场景的 **长时序视觉‑语言导航** | **Slot‑based Historical Image Compression**：把多视角历史观测压缩为固定长度向量；**Spatiotemporal Trajectory Encoding** 捕获时间‑空间动态；**Prompt‑guided Multimodal Integration** 实现时序推理 | 在 **V2X‑Seq‑SPD** 以及两套仿真基准上成功提升 **Success Rate** +7.89%，**SPL** +6.33%；对未见环境同样有效 | 首次将 **历史压缩 + 多模态融合** 引入 UAV VLN，突破了传统短视窗限制 |
| **[28]** | *StreamAvatar: Streaming Diffusion Models for Real‑Time Interactive Human Avatars* | 实时、交互式 **全身** 虚拟人物生成（含姿势、手势、口型） | 两阶段 <br>① **自回归蒸馏** 将高质量扩散模型压缩为 **AR** 结构；② **对抗细化** 加强细节保真；加入 **Reference Sink**、**Reference‑Anchored Positional Re‑encoding (RAPR)** 与 **Consistency‑Aware Discriminator** 确保长时序一致性 | 在公开人物视频基准上 **质量** 超过所有现有方法，且 **帧率** 达到实时（>30 FPS） | 把 **非因果扩散** 转化为 **流式 AR**，实现高保真、低延迟的人体 Avatar |
| **[31]** | *ProEdit: Inversion‑based Editing From Prompts Done Right* | 基于 **文本提示** 对图像/视频进行 **局部编辑**，保持整体一致性 | **KV‑mix**：在注意力层将源‑目标 KV 特征混合，降低源信息对编辑区域的干扰；**Latents‑Shift**：在 latent 空间中对编辑区域进行扰动，防止逆向隐向量锁定 | 在多项图像/视频编辑基准上刷新 SOTA，且可 **plug‑and‑play** 到已有逆向模型（RF‑Solver、FireFlow、UniEdit） | 通过 **注意力 + latent** 双层解耦，实现编辑目标的“精准控制” |
| **[32]** | *See Less, See Right: Bi‑directional Perceptual Shaping For Multimodal Reasoning* | 改善 VLM 对 **细粒度视觉证据** 的依赖，防止 “文字捷径” | **BiPS** 双向感知：① **KL‑consistency** 强化“保留关键区域”视图；② **KL‑separation** 强化“去除关键区域”视图，使模型必须依赖视觉信息 | 在 8 大多模态推理数据集上提升 Qwen2.5‑VL‑7B 平均 **8.2%**，跨域泛化显著 | 首次用 **双视图 KL 约束** 同时提升 **覆盖完整性** 与 **细节排除** |
| **[33]** | *Real‑Time In‑Cabin Driver Behavior Recognition on Low‑Cost Edge Hardware* | 在 **Raspberry Pi 5** 与 **Coral Edge‑TPU** 上实现 **低功耗、实时** 驾驶员行为监测 | 三段式管线：① 轻量 per‑frame 视觉模型；② **Confounder‑aware taxonomy** 减少相似行为混淆；③ **Temporal decision head** 只在置信且持续的预测上触发警报 | 16 FPS（Raspberry Pi） / 25 FPS（Coral） 实现 17 类行为；在 800k+ 标注帧上达 **98%+** 正确率 | 为 **车载边缘 AI** 提供完整的软硬件协同方案 |
| **[34]** | *Attack‑Aware Deepfake Detection under Counter‑Forensic Manipulations* | 在 **对抗性后期处理**（如 re‑compression、颜色偏移）下仍保持 **高检测鲁棒性** 与 **概率校准** | **双流结构**：① 语义流（预训练 backbone）提取内容特征；② 法医残差流捕获细微篡改；三段式 **随机测试时防御**（resize、crop、gamma、JPEG‑phase）提升鲁棒性 | 在 17 种对抗干预下保持 **AUC >0.98**，校准误差接近零；可输出 **面部热图** 供人工审计 | 把 **红队训练 + 随机化防御** 融合到同一检测网络，形成实用的 **部署级** 深伪检测器 |
| **[35]** | *PortionNet: Distilling 3D Geometric Knowledge for Food Nutrition Estimation* | 仅凭 **RGB** 图像估计食物体积、能量（克服手机缺少深度传感器的局限） | **跨模态知识蒸馏**：训练时使用点云（真实 3D）指导轻量 **adapter** 学习隐式几何；推理时仅需 **RGB** 输入 | 在 **MetaFood3D** 上体积误差、能量误差均刷新 SOTA；跨数据集 **SimpleFood45** 表现亦佳 | 为 **移动端营养估计** 提供 “点云‑教练 + RGB‑学生” 的低成本方案 |
| **[36]** | *MoFu: Scale‑Aware Modulation and Fourier Fusion for Multi‑Subject Video Generation* | 文本驱动的 **多主体视频生成**，解决 **尺度不一致** 与 **参考顺序敏感** 两大痛点 | **Scale‑Aware Modulation (SMO)**：LLM 提取文中尺度暗示并调节特征；**Fourier Fusion**：在频域融合多参考特征；**Scale‑Permutation Stability Loss** 同时约束两者 | 在自建基准上显著提升尺度一致性（PSNR ↑ 0.6 dB）及对参考顺序的鲁棒性 | 创新 **频域融合** 与 **尺度调制** 双管齐下，提升多主体视频生成的可控性 |
| **[38]** | *SpotEdit: Selective Region Editing in Diffusion Transformers* | 针对 **局部编辑** 场景，避免对未改动区域的冗余计算 | **SpotSelector** 检测 **稳定区域** 并复用预先生成的条件特征；**SpotFusion** 动态融合已编辑与未编辑 token，保持整体连贯 | 相比全局 Diffusion
