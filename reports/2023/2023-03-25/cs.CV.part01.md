# 2023-03-25 · cs.CV · Part 1/1

> 论文数：67 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑03‑25 cs.CV 研究动态报告  
（共 67 篇论文，概括全部核心贡献、方法特点、任务场景及实验验证）

---

## Ⅰ 热点方向概览  

| 热点 | 代表性子方向 | 关键技术/关键词 | 代表论文（编号） |
|------|--------------|-----------------|-------------------|
| **1. 对抗鲁棒与自适应模型** | 黑盒攻击、模型校准、少样本压缩 | Ensemble‑based attacks、Retrieval‑based adaptation、Post‑training quantization、Calibration loss、Few‑shot task‑aware compression | 1、7、8、27、30 |
| **2. 多模态感知与跨模态对齐** | 音视语音、视觉‑语言、视频‑文本、跨模态检索、文本‑图像偏好 | Audio‑Visual Speech Recognition、Transformer‑based cross‑modal tokenization、Hierarchical Banzhaf Interaction、Prompt‑Guided OVD、Human Preference Score、Equivariant similarity | 2、10、15、23、33、38 |
| **3. 域适应 / 跨域学习** | 无监督/源自由适应、时空域自适应、遥感、LiDAR、主动微调、公平性评估 | Dual‑Path UDA、Source‑Free Video Seg., LiDomAug、ActiveFT、Fairness‑Cross‑Domain benchmark、Pixel‑level discriminator | 5、12、13、19、21、31、53 |
| **4. 3D 重建 & 神经辐射场 (NeRF) 系列** | 动态人类、镜面材质、城市规模、通用 NeRF、体素‑隐式表示 | FlexNeRF、NeRF‑DS、DBARF、SUDS、HQ3DAvatar、VisCo Grids、UnScene3D、SDF‑inference | 14、36、42、55、40、60、56、47 |
| **5. 高效轻量模型** | 大卷积核替代、稀疏卷积、查表网络、二值网络、压缩 | Neighborhood Attention、Adaptive Sparse Conv、MuLUT、Compact BNN、Task‑aware compression | 3、6、30、39、48、44 |
| **6. 目标检测 / 目标跟踪 / 分割** | 多目标追踪不确定性、实例分割、稀疏标签、校准、记忆网络 | MOT‑CUP、DoNet、RHMNet、BPC‑Calibration、OVeNet、Prompt‑OVD | 9、16、22、27、49 |
| **7. 图神经网络 & 空间网络** | 遥感土地利用、流驱动空间网络、3D 场景图 | STAG‑NN‑BA、GAV、VL‑SAT | 5、46、29 |
| **8. 生成模型与布局合成** | 免标注图像合成、自由风格布局、文本‑图像偏好 | Freestyle Layout‑to‑Image、Masked Diffusion Transformer、Human Preference Score、Spatial‑Latent GAN | 24、32、33、58 |
| **9. 人体/动作识别** | 多视角蒸馏、骨骼动作、开放集动作 | MKDT、3Mformer、PSL | 11、41、65 |
| **10. 其他创新** | 视觉‑触觉、低光红外再识别、主动学习、旋转不变特征、动量‑S4  长视频、图像模糊不变特征等 | VTacO、DEEN、Deep Active Learning、Learning Rotation‑Equivariant Features、Selective S4、Image Moment Invariants | 45、43、35、67、52、59 |

> **趋势判断**  
> 1. **跨模态自监督** 仍是提升鲁棒性和数据利用率的核心手段；  
> 2. **NeRF 系列快速扩展** 到城市规模、镜面材质、无监督 SDF 等多方向，标志着 3D 感知从“单场景 → 大场景、通用”转变；  
> 3. **轻量化与高效推理** 越来越依赖 **结构化替代**（如 NA、Sparse Conv、查表 LUT）而非单纯剪枝；  
> 4. **域适应** 正在从 **有源** 向 **源‑Free / 只用外部检索样本** 迁移，对真实部署更友好；  
> 5. **公平性与可解释性** 正式进入 CV 主流议题，出现专门的评估基准（HF score、EqSim）和可视化手段。  

---

## Ⅱ 代表性工作详述（按热点方向归类）

### 1️⃣ 对抗鲁棒与自适应模型  

| 编号 | 核心贡献 | 方法要点 | 任务/数据集 | 关键实验 |
|------|----------|----------|-------------|----------|
| **1** | **Ensemble‑based Blackbox Attacks on Dense Prediction (EBAD)** | 通过对多个 surrogate 模型进行 **权重归一化** 与 **可调权重**，生成可通用的扰动；一次扰动可同时欺骗多种 **object detector / segmentation** 黑盒模型。 | 目标检测 & 语义分割（COCO‑DET、Cityscapes 等） | 在所有基线黑盒攻击上显著提升成功率，单一次扰动可攻击多模型。 |
| **7** | **Train/Test‑Time Adaptation with Retrieval (T³AR)** | 引入 **外部检索池**，在训练/测试时用检索到的真实样本生成 **伪标签** 与 **对比自监督目标**；能够在 **少量适应数据** 场景下提升细粒度分类及跨域鲁棒性。 | DomainNet‑126、VISDA‑C | 在 13%‑8% 相对提升（取决于适应数据量）上超越无检索的自监督方法。 |
| **8** | **Accurate Post‑training Quantization for Vision Transformer (APQ‑ViT)** | **Bottom‑elimination Blockwise Calibration** 估计低比特量化误差；为 **Softmax** 设计 **Matthew‑effect Preserving Quantization**，保持注意力权重的幂律分布。 | ImageNet‑1K、COCO detection（W4A4 量化） | 在 4‑bit 量化下分类提升 5.17%，检测提升 24.43%，兼容多种 ViT 变体。 |
| **27** | **Bridging Precision and Confidence: Train‑Time Calibration for Object Detection** | 基于 **TP / FP 计数的可微代理 loss**，在训练阶段同步优化 **检测精度** 与 **置信度校准**；可与任意检测 head 兼容。 | MS‑COCO、Cityscapes、Sim10k、BDD100k | 在校准误差（mECE）上显著低于基线，且 in‑domain / out‑of‑domain 检测 AP 基本保持。 |
| **30** | **Few‑Shot Task‑Aware Compression (TACO)** | 只需 **少量 task‑specific 样本**，结合 **梯度‑mask** 与 **低秩投影** 将大型通用模型压缩至 1/20 参数；保持专门任务的精度。 | ImageNet‑22K 预训练模型 → 车辆/动物子任务 | 参数削减至 5% ~ 7% 时，专用任务精度保持在原模型 95% 以上，推理加速 3×。 |

### 2️⃣ 多模态感知与跨模态对齐  

| 编号 | 核心贡献 | 方法要点 | 任务/数据集 | 关键实验 |
|------|----------|----------|-------------|----------|
| **2** | **Auto‑AVSR**：利用自动转录扩增训练集 | 使用公开 ASR 模型自动标注 **AVSpeech / VoxCeleb2**，与 LRS2/LRS3 合并训练 **ASR / VSR / AV‑ASR**；证明噪声转录仍能显著降低 WER。 | LRS2、LRS3 | AV‑ASR WER 降至 **0.9%**（30% 相对提升），超过使用 26× 数据的私有模型。 |
| **10** | **Zero‑Shot Everything SBIR**（解释性草图检索） | **Transformer‑based cross‑modal网络**；三大组件：① 学习型 tokenizer 的 **自注意力** 生成局部视觉 token，② **跨模态注意力** 对齐 token，③ **核‑关系网络** 汇聚局部匹配得到全局相似度；可视化 token 对应实现可解释性。 | Sketch‑Image 检索（多种跨‑类、跨‑库设置） | 在所有 ZS‑SBIR 基准上领先，且通过 token 可视化展示匹配区域。 |
| **15** | **Hierarchical Banzhaf Interaction (HBI)** | 将 **视频‑text** 看作 **多玩家合作博弈**，利用 **Banzhaf Interaction** 评估帧‑词对应重要性；通过 **层级 token 合并** 实现多粒度交互。 | Video‑Text 检索、Video‑QA | 在 MSR‑VTT、MSVD 等检索与 QA 基准上取得 SOTA，且交互热图可解释细粒度对应。 |
| **23** | **Prompt‑OVD**：Open‑vocabulary 检测 | 使用 **CLIP 类嵌入** 作为 **decoder prompt**，配合 **RoI‑masked attention** 与 **RoI pruning**，在 **OV‑COCO / OV‑LVIS** 上实现 **21.2×** 推理加速并提升 AP。 | 开放词汇检测 | 相比 OV‑DETR，推理速度提升 21.2×，AP 超过四个两阶段基线。 |
| **33** | **Human Preference Score (HPS)** | 通过收集 **Stable Diffusion** 生成图片的 **人类偏好对**，训练 **偏好分类器**；使用 HPS 替代 CLIP 进行 **模型对齐**，并在 **Stable Diffusion** 上微调以提升生成质量。 | 人类偏好数据（Discord） | HPS 在预测人类选择上优于 CLIP，微调后图像更受偏好（定性/定量评估）。 |
| **38** | **EqSim & EqBen**（等变相似度） | 引入 **Equivariant Similarity** 正则：对任意两对匹配的 (img, txt) 计算 **相似度差** 与 **语义变换量**；构建 **EqBen** 基准聚焦“视觉最小变化”。 | Image‑Text 检索 | 发现多数 VLM 缺乏等变性，EqSim 训练后显著提升在 EqBen 上的鲁棒性。 |

### 3️⃣ 域适应 / 跨域学习  

| 编号 | 核心贡献 | 方法要点 | 任务/数据集 | 关键实验 |
|------|----------|----------|-------------|----------|
| **5** | **STAG‑NN‑BA**：基于图神经网络的遥感土地利用变化检测 | 以 **SLIC 超像素** 为节点，构建 **Region Adjacency Graph (RAG)**；采用 **Hybrid Attention** 学习不规则邻居重要性；时间轴上使用 **Block Adjacency Matrix** 合并多时相 RAG。 | Asia14、C
