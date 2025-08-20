# 2025-08-19 · cs.CV · Part 1/1

> 论文数：87 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑08‑19 cs.CV 每日研究动态报告**  
（共 87 篇论文，约 13 个技术热点）

---

## Ⅰ. 热点方向概览

| 序号 | 方向 | 关键技术/模型 | 代表性论文（数量） |
|------|------|----------------|-------------------|
| 1 | **视觉‑语言模型（VLM / MLLM）** | Easy‑Options Bias、结构化提示、知识蒸馏、跨模态对齐、攻击与防御 | 1、2、4、18、39、42、43、60 |
| 2 | **隐式神经表示（INR）及其硬件实现** | 参数共享、分层量化、频率‑局部激活、鲁棒损失 | 7、8、10、20 |
| 3 | **3D 高效渲染与 Gaussian Splatting** | 轻量化蒸馏、噪声‑自由扩散、语言‑驱动的开放词汇查询、在线视图选择 | 16、19、57、66、70、72、82 |
| 4 | **自动驾驶与交通感知** | 多模态 VLM、时空分解、异构融合、域适应、长距感知、6D 姿态、路网提取 | 2、5、6、12、26、29、30、31、44、64 |
| 5 | **医疗影像与生物信息** | ViT vs CNN、微表情、异常分割、半监督 Mamba、解释型癌症分割、HDR 捕获、牙科 CBCT、面部关键点 | 5、11、14、24、25、40、47、55、59、80、81 |
| 6 | **生成式头部 / 说话人合成** | 完全解耦控制、表达感知的几何先验、跨语言多模态 Vlog、全身配音 | 3、34、38、49、68、69 |
| 7 | **视频动作理解与检索** | 生成注意力、噪声‑自由扩散的分割头、稀疏标注的主动学习、密集修改检索 | 27、28、62、71 |
| 8 **跨域通用表示学习** | 多视图聚类、字典查询、几何一致性、分布校准 | 13、17、23、53 |
| 9 **安全与鲁棒性** | 目标式对抗攻击、信息泄漏抑制、后门防御、软硬件安全 | 42、43、48、67 |
| 10 **新数据集与基准** | AI City、HumanPCR、RotBench、RICO、ResPlan、ROVR、TalkVid‑Bench、AGM  等 | 26、39、60、53、65、61、34 |

> **总体趋势**  
1. **从“大模型”向“轻量+蒸馏”迁移**——如 VISTA、VLM‑Distillation、VLM‑小模型 3B‑scale、VLM‑轻量化道路交通分析（2），以及 3DGS‑蒸馏（70）。  
2. **对 VLM/MLLM 的偏差与安全进行系统化诊断**——Easy‑Options Bias（1）、Cross‑Image Leakage（43）、Targeted Attack（42）以及 Human‑Centric 基准（39）形成闭环。  
3. **INR 生态向硬件友好、鲁棒、频率可控演进**——层共享（7）→分布感知 Hadamard 量化（8）→频率‑局部激活（20）→鲁棒损失（10）。  
4. **3D Gaussian Splatting 成为跨模态 3D 重建的核心**，从纯渲染（16）到语言驱动的 Open‑Vocabulary（82）再到实时在线建模（66）以及轻量蒸馏（70）。  
5. **多模态大模型在真实系统中的落地**——交通风险推理（2、6、30、31）、医疗解释（47、59）、VR 凝视预测（21）等，展示了 **“模型‑边缘‑系统”** 的闭环闭环。  

下面对每篇论文进行精炼归纳，按方向分组，以便科研人员快速捕捉核心贡献。

---

## Ⅱ. 方向 1 – 视觉‑语言模型（VLM / MLLM）

### 1.1 偏差诊断与基准构建  

| 论文 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|----------|----------|-----------|
| **[1] Mitigating Easy Option Bias in Multiple‑Choice QA** | 首次发现 **Easy‑Options Bias (EOB)**：仅凭视觉+选项即可猜对 VQA 题目。 | GroundAttack 自动生成视觉上难以区分的硬负例；对 NExT‑Q‑A、MMStar 重标注，EOB‑free。 | 在 EOB‑free 数据上，现有 VLM 仅接近随机 (V+O)；(V+Q+O) 精度下降，评估更真实。 |
| **[39] HumanPCR** | 建立 3 级（感知‑理解‑推理）的人体场景任务库，6 k+ 多选题，附带 CoT 解释。 | 人类‑标注的 CoT 与视觉证据；覆盖姿势、情感、交互等 9 大维度。 | 30+ SOTA MLLM 评测，显示在细粒度空间感知和时序推理上仍严重落后。 |
| **[60] RotBench** | 评估 MLLM 对图像旋转（0°/90°/180°/270°）的辨识能力。 | 350 张手工筛选的多场景图像；提供 **caption / depth map** 辅助信息的对照实验。 | GPT‑5、Gemini‑2.5‑Pro 等在 90°/270° 区分几乎随机，提示细粒度空间推理仍是盲点。 |
| **[42] Enhancing Targeted Adversarial Attacks via Intermediate Projector** | 利用 Q‑Former 细粒度查询提升 **黑盒目标攻击** 的成功率与细粒度控制。 | 在未微调的 Q‑Former 上对齐查询向量；RQA 模块约束非目标查询保持原样。 | 对 Google Gemini、OpenAI GPT‑4 等实现显著攻击提升，展示投影层在安全攻击中的关键作用。 |
| **[43] Mitigating Cross‑Image Information Leakage** | 发现 LVLM 在多图输入时信息泄漏导致性能骤降，提出 **FOCUS** 解码策略。 | 逐图遮挡、噪声对照、对数聚合 → 训练‑无依赖、模型‑无改动。 | 四个多图基准均显著提升，证明解耦推理可直接在现有 LVLM 上使用。 |

### 1.2 知识蒸馏与结构化提示  

| 论文 | 贡献 | 关键技术 | 结果 |
|------|------|----------|------|
| **[2] Structured Prompting & Multi‑Agent Knowledge Distillation** | 用 **GPT‑4o + o3‑mini** 生成多视角交通场景标注，蒸馏到 3 B‑scale **VISTA**。 | Structured Chain‑of‑Thought (CoT) 提示 → 伪标签 → 小学生 VLM。 | 在低分辨率交通视频上，BLEU‑4/E‑CIDEr 等接近教师模型，展示轻量 VLM 可实现风险感知。 |
| **[6] STER‑VLM** | 通过 **Caption Decomposition**、**Best‑View Frame Selection** 与 **Reference‑Driven Understanding** 提升时空细粒度。 | 对空间/时间信息进行独立建模，配合专属视觉/文本 Prompt。 | 在 WTS、BDD 上 AI City Challenge 2025 Track 2 取得 55.655 分，显著领先基线。 |
| **[30] MaMe** | 为 Vision‑State‑Space‑Models (SSM) 设计 **Token‑Merging** 策略，保持序列信息。 | 使用状态转移矩阵 Δ 评估 token 重要性 → 合并；兼容离线/在线模型。 | 在图像、视频、音频三类任务中实现 30%‑40% 推理加速，性能几乎不降。 |
| **[31] FoundationSSC** | 双源解耦 (语义‑几何) → **Axis‑Aware Fusion**，实现 3D 语义场景补全。 | 基础编码器提供语义特征 & 立体成本体；两条专用路径分别细化。 | SemanticKITTI + 2.03 IoU、SSC‑Bench‑KITTI‑360 + 0.23 mIoU 领先 SOTA。 |

### 1.3 任务专项与跨模态对齐  

| 论文 | 任务 | 方法 |
|------|------|------|
| **[18] VLMs for FER** | 将 **Phi‑3.5 Vision**、**CLIP** 与传统 CNN 对比，提出 GFPGAN‑pre‑restore + VLM pipeline。 | 结果表明 VLM 在低分辨率噪声 FER‑2013 上远不如 CNN (EfficientNet‑B0 86.44% vs CLIP 64.07%)。 |
| **[21] GazeProphet** | **软件‑Only** 预测 VR 凝视位置，替代硬件眼动仪。 | 球面 ViT + LSTM + 多模态融合 → 中位角误差 3.83°，比基线提升 24%。 |
| **[46] VisionLaw** | 用 LLM（LLMs‑driven）产生 **可解释的本构模型**，二层优化：LLM 生成/修正物体本构方程 → 视觉仿真评估。 | 在合成与真实数据集上均显著超越传统方法，提供可解释的动力学表达式。 |
| **[52] RED.AI Id‑Pattern** | 多代理系统（Lithologist、Pathologist 等）协同识别 **石材老化模式**。 | 5‑agent 认知架构 + 多任务学习，28 张难例提升至几乎完美。 |
| **[71] Beyond Simple Edits – Dense‑WebVid‑CoVR** | 组合视频检索，查询为 **视频 + 稠密文本修改**。 | 数据集 1.6 M 样本；跨模态 **Cross‑Attention** 融合，Recall@1=71.3%。 |

---

## Ⅲ. 方向 2 – 隐式神经表示（INR）与硬件加速

| 论文 | 核心创新 | 技术细节 | 实验亮点 |
|------|----------|----------|----------|
| **[7] MINR** | **层共享** + **投影层** 实现多图 INR 高效编码。 | 中间层权重跨图相似 → 共享；每图独立输入/输出层 + 投影层。 | 100 张图 34 dB PSNR，参数削减 60%。 |
| **[8] DHQ** | **Distribution‑Aware Hadamard Quantization** 同时量化权重 & 激活。 | 利用 Hadamard 变换统一不同层分布 → 标准量化器。 | FPGA 实现 32.7% 延迟、40.1% 能耗、资源占用 ↓98.3%。 |
| **[10] Robust INR** | **鲁棒损失**：最小化 **带噪/无噪** 重建误差差异，约束梯度。 | 通过显式正则化梯度对权重扰动的敏感度。 | 在噪声条件下 PSNR 提升最多 7.5 dB。 |
| **[20] FLAIR** | **Band‑Localized Activation (BLA)** + **Wavelet‑Energy‑Guided Encoding (WEGE)**，解决 **光谱偏差**。 | BLA 同时控制频率和空间局部性；WEGE 用离散小波能量做频率导向。 | 在图像、3D 形状、Novel View Synthesis 上均领先 1‑2 dB。 |
| **[16] 2D Gaussians Meet Visual Tokenizer** | 引入 **2D Gaussian 码本** 为 VQ‑GAN‑类 tokenizer 注入几何信息。 | 每个 token 记录 (x, y, θ, s) → 结构化视觉 token。 | ImageNet 256×256 rFID 降至 0.556，PSNR 24.93。 |

> **趋势**：INR 正从“高精度但资源密集”向 **共享层、分布感知量化、频率‑空间解耦** 方向演进，为边缘部署奠定基础。

---

## Ⅳ. 方向 3 – 3D Gaussian Splatting（3DGS）与跨模态扩展

| 论文 | 创新点 | 细节 | 成果 |
|------|--------|------|------|
| **[19] EAvatar** | **Expression‑aware** 3DGS，稀疏表达控制 + 生成几何先验** | 少量关键 Gaussian 控制局部变形；利用预训练生成模型提供几何约束。 | 表情可控、细节保
