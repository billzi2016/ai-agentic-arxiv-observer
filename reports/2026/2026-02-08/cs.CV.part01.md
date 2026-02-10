# 2026-02-08 · cs.CV · Part 1/1

> 论文数：45 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑02‑08 计算机视觉（cs.CV）每日研究动态报告  

**总体概览**  
本日共收录 45 篇论文，涵盖 **视觉‑语言模型（VLM）评估与安全、长时程视频生成与一致性、扩散/逆渲染在医学成像中的创新、3D 与几何基础模型的可扩展学习、结构化空间推理基准、复杂指令图像编辑以及多模态感知系统的效率与鲁棒性** 等多个热点方向。  
以下按照主题进行归类、共性概括，并在每篇论文后指出其独特贡献、实验设置及当前的技术意义，帮助非专业读者快速把握当日的前沿脉络。

---  

## Ⅰ. 视觉‑语言模型（VLM）评估、应用与安全  

| 论文 | 主要贡献 | 任务/场景 | 实验/数据 |
|------|----------|-----------|-----------|
| **[5] How well are open sourced AI‑generated image detection models out‑of‑the‑box** | 首次对 16 种最先进的生成‑图像检测器进行 **零样本**（不调参）评估，覆盖 12 套公开数据集、291 种生成模型（包括最新的 Flux Dev、Firefly v4、Midjourney v7） | AI‑生成图片的真实‑伪检测 | 2.6 M 样本，统计显著性检验（Friedman、Kendall W），发现检测器排名极不稳定、现代商业生成模型几乎“躲避”检测 |
| **[6] Out of the box age estimation through facial imagery** | 对 **34** 款模型（22 传统架构 + 12 VLM）在 8 大公开年龄数据集进行统一零样本评估，首次展示 **VLM 零样本 MAE=5.65 yr** 超过所有专用模型 | 人脸年龄估计（含成年‑未成年二分类） | 1 100 张测试图/模型，报告细粒度年龄段误差、阈值误判率 |
| **[9] SPD‑Faith Bench** | 构建 **SPD‑Faith Bench** 用细粒度图像差异推理检验多模态大语言模型（MLLM）“思维链”可信度，揭示 **感知盲点** 与 **感知‑推理脱钩** 两大系统性失误 | 多模态 CoT 可信度评估 | 对多模型进行注意力衰减分析，提出 **SAGE**（无训练的视觉证据校准框架） |
| **[15] Scalable Adaptation of 3D Geometric Foundation Models via Weak Supervision from Internet Video** | 首次利用 **原始互联网视频**（无标签）对几何基础模型进行大规模 **弱监督适配**，通过稀疏几何锚点、3D 高斯渲染实现多视图约束 | 3D 重建零样本泛化（7Scenes、TUM‑RGBD、Matterport3D） | Chamfer Distance 降 20‑42 % |
| **[16] Rethinking Practical and Efficient Quantization Calibration for Vision‑Language Models** | 针对 VLM 中视觉、文本 token 激活分布差异提出 **Token‑level Importance‑aware Layer‑wise Quantization (TLQ)**，实现多 GPU 分层校准，降低对 A100 大内存的依赖 | PTQ（后训练量化）在 VLM 上的稳健性 | 在 2 种模型、3 种规模、2 种量化设置上均显著提升精度 |
| **[17] Which private attributes do VLMs agree on and predict well?** | 零样本评估 **开源 VLM** 对 **隐私属性**（如是否佩戴口罩、是否出现敏感场景等）的检测一致性与准确性，发现 VLM 往往 **高估** 隐私属性出现概率，可在标注缺失时补充人类标注 | 隐私属性检测 | 人类‑VLM 标注对比，分析高一致性属性的补标潜力 |
| **[20] D‑ORCA** | 构建 **DVD**（40 k 多语言对话视频）并提出 **对话‑中心的奖励函数**（说话者归属、内容准确、时序对齐）用于 **音视频字幕** 生成的强化学习 | 多方对话视频的音‑视字幕 | 参数 8 B，性能接近商业 Qwen3‑Omni |
| **[31] Vanilla Group Equivariant Vision Transformer** | 提出最简 **群等变 ViT** 框架，使 Patch Embedding、Self‑Attention、Positional Encoding 等模块全程等变，兼容 Swin，提供 **开箱即用** 的等变插件 | 多种视觉任务（分类、检测、分割） | 大幅提升数据效率，实验遍及 CV 基准 |
| **[42] Robustness of Vision Language Models Against Split‑Image Harmful Input Attacks** | 发现 VLM 在 **拆分图像**（即把完整语义分散在多片图像）上的安全漏洞，提出 **SIVA** 攻击系列以及 **Adv‑KD** 提升跨模型迁移性 | VLM 安全对抗 | 对 3 大 VLM（CLIP‑based）实现最高 60 % 转移成功率 |
| **[45] Evaluating the Impact of Post‑Training Quantization on Reliable VQA with Multimodal LLMs** | 首次系统评估 **PTQ**（int4/int8）对 **VQA** 可靠性的双重影响，提出 **Selector** 置信度估计器减轻精度‑可靠性损失 | VQA（视觉问答） | 在 Qwen2‑VL‑7B、Idefics3‑8B 上验证，int4 MBQ+Selector 近压缩原模型 75 % 内存 |  

**共性趋势**  
1. **零样本 / 开箱即用评估** 成为主流。多篇工作（[5],[6],[9],[16],[45]）直接使用预训练模型，评估其在新任务或新数据上的表现，凸显 **模型即服务（Model‑as‑a‑Service）** 的现实需求。  
2. **安全/可靠性** 越来越受到关注。SIVA 对 VLM 的拆分图像攻击、SPD‑Faith 对 CoT 可信度、以及 PTQ 对 VQA 可靠性的研究，均表明 **“高准确度 ≠ 高安全性”**，需要专门的防御或校准机制。  
3. **跨模态大模型与专用模型的竞争**：VLM 在年龄估计、隐私属性检测等任务上已 **超越** 大多数专用网络，提示未来的 **知识蒸馏** 与 **轻量化** 方向（如 PAND 在 FGVC 中的成功）极具潜力。  

---  

## Ⅱ. 长时程视频生成、理解与一致性  

| 论文 | 关键技术 | 应用场景 | 实验亮点 |
|------|----------|----------|----------|
| **[2] Rolling Sink** | 分析 AR 视频扩散的 **缓存维护**，提出 **Rolling Sink**（训练‑无关）把 5 s 训练窗口扩展至 5‑30 min 超长视频 | 超长视频合成、影视特效 | 在 16 FPS 下实现颜色、结构、运动的长时程一致性，优于 SOTA |
| **[4] VideoTemp‑o3** | **统一的 agentic‑thinking 框架** 将 **视频定位 + 问答** 融合，提出 **统一掩码机制** 与 **奖励防止 reward hacking** | 长视频问答、检索 | 新建长视频 Grounded QA 数据集，并在多时长基准上显著提升 |
| **[11] Geometry‑Aware Rotary Position Embedding (ViewRope)** | 将 **相机射线方向** 注入自注意力，取代像素‑级位置信息，配合 **帧稀疏注意力** 提升 3D‑一致性 | 可交互世界模型、机器人仿真 | 在 **ViewBench** 上显著降低几何漂移，计算成本下降 |
| **[28] FlashVID** | **Attention & Diversity‑based Token Selection (ADTS)** + **Tree‑based Spatiotemporal Token Merging (TSTM)**，训练‑免费压缩 VLLM 的视觉 token 至 10 % | VLLM 长视频推理加速 | 仅牺牲 0.9 % 性能即可实现 10× 输入帧数，适配 Qwen2.5‑VL |
| **[35] ReRoPE** | 将 **相对相机位姿** 注入 **Rotary Positional Embedding** 的低频带，实现 **相机控制** 的相对不变性 | 图像‑到‑视频、视频‑到‑视频的视角控制 | 兼容现有扩散模型，训练成本极低，控制误差显著降低 |
| **[29] MIND** | 公开 **Memory‑Consistency & Action‑Control** 基准，250 条 1080p 视频，提供 **MIND‑World** 交互式基线 | 世界模型的记忆与行动评估 | 首次量化长时程记忆一致性难点，显露现有模型在视角切换时的记忆崩塌 |
| **[26] ForecastOcc** | 同时预测 **占用体素 + 语义**，直接从视频图像输出未来语义占用地图 | 自动驾驶长时程规划 | 首创多视角 & 单目两套基准，超越基线 2‑5 % mIoU |
| **[30] Enhanced Mixture 3D CGAN** | 将 **Mixture‑of‑Experts** 与 3D‑CNN GAN 结合，加入 **Dynamic Capacity Constraint (DCC)** 促进专家自适应 | 3D 形体生成与补全 | 在缺失区域 30‑80% 场景下仍保持视觉逼真度，优于普通 3D‑GAN |
| **[38] MMLSv2** | 新建 **火星滑坡** 多模态数据集（RGB + DEM + 热、坡度等），提供 **跨区域** 测试集评估模型泛化 | 行星遥感灾害检测 | 多模型在隔离测试集上表现骤降，凸显跨域挑战 |
| **[41] Fields of The World** | 1.6 M 多国田地多边形基准 + 预训练分割模型、命令行工具套件 | 农业田块提取、作物监测 | 分辨率从 0.06‑0.28 ha，提供云端推理示例 |
| **[43] MeCSAFNet** | 双 ConvNeXt 编码器 + **CBAM** 融合、**ASAU** 激活，支持 4c 与 6c 多光谱输入 | 多光谱土地覆盖分割 | 在 FBP 与 Potsdam 上分别提升 14‑19 % mIoU，兼顾轻量化 |
| **[44] Multimodal Information Fusion for Chart Understanding (Survey)** | 系统梳理 MLLM 在图表理解中的 **视觉‑文本融合** 进展，提出 **认知增强** 方向 | 商业报告、科学文献解析 | 归纳数据集、基准、局限，为后续模型设计提供路线图 |
| **[45] Post‑Training Quantization on VQA**（同上） | 同时分析 **压缩与可靠性**，提供 **Selector** 置信度估计；对 VQA 场景的量化影响进行首个系统性探讨 | VQA 部署到边缘 | 量化 4‑bit 大幅削减内存，可靠性损失被 Selector 抹平 |

**共性趋势**  
* **长时程一致性仍是瓶颈**：Rolling Sink、ViewRope、FlashVID 等方法均围绕 **缓存/几何编码** 与 **冗余 token 去除** 进行创新，表明 **“不随时间漂移”** 是视频生成、世界模型与 VLLM 推理的共同需求。  
* **统一框架与多任务融合**：VideoTemp‑o3 与 ForecastOcc 把 **定位**、**推理**、**语义占用预测** 融为一体，体现 **代理思考 (agentic thinking)** 与 **端到端预测** 的趋势。  
* **效率‑可靠性并重**：FlashVID、ReRoPE、MIND、TLQ 等工作强调 **训练‑免费或轻量化** 的实现方式，适配 **资源受限部署**（边缘、实时交互）。  

---  

## Ⅲ. 医学成像与高精度重建  

| 论文 | 方法核心 | 成像类型 | 关键实验 |
|------|----------|----------|----------|
| **[7] Back to Physics: Operator‑Guided Generative Paths for SMS MRI Reconstruction** | 将 **已知采集算子** 融入 **扩散逆向**（Operator‑conditional Dual‑Stream Interaction 网络）实现 **slice‑separation + in‑plane completion** | 同时多层（SMS）MRI + 失真 k‑space | 在 fastMRI 脑部和前瞻性扩散 MRI 数据上显著降低切片泄漏 |
| **[12] Recovering 3D Shapes from Ultra‑Fast Motion‑Blurred Images** | **快速重心坐标求解器** 使前向渲染 4.57× 加速，构建 **可微分逆渲染** 框架恢复极端运动模糊下的 3D 形状 | 超高速运动物体（运动模糊） | 对快速平移与旋转两类实验均成功恢复形状 |
| **[13] Thinking in Structures: Evaluating Spatial Intelligence through Reasoning on Constrained Manifolds** | 新建 **SSI‑Bench**（1 000 条 3D 结构 VQA）评估 VLM 空间推理能力 | 实体结构（几何
