# 2025-03-13 · cs.CV · Part 1/1

> 论文数：152 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑03‑13 计算机视觉（cs.CV）每日研究动态报告**  
**共计 152 篇论文（第 1 / 1 部分）**  

> 本报告严格依据每篇摘要撰写，所有技术细节均取自原文。为便于阅读，依据研究主题对论文进行归类，每类先给出热点概览、代表性工作及其共性，再按编号逐篇列出核心贡献、方法亮点、实验场景与使用的数据集。  

---

## Ⅰ. 长视频生成与时序一致性
**热点概述**  
- 随着 Diffusion‑based 视频生成模型的质量提升，**长视频**（>30 s）仍受限于训练成本、固定时空尺寸以及长期时序一致性。  
- 两条主线：① **无训练（training‑free）** 方法直接拼接短片；② **扩展上下文窗口** 以实现多‑shot 生成。  

### 代表性工作
| 编号 | 题目 | 关键创新 |
|------|------|----------|
| **1** | **VideoMerge: Towards Training‑free Long Video Generation** | 利用已有短视频扩散模型的输出，**无需再训练**即可拼接生成更长视频；通过**平滑、连贯、动态变化**的正交策略，实现跨段时序一致性。 |
| **102** | **Long Context Tuning for Video Generation** | 在单 shot 扩散模型上 **扩展注意力窗口**，加入 **三维位置嵌入** 与 **异步噪声**，实现多 shot 场景的统一生成，且在不增参数的情况下支持自动回归采样。 |
| **103** | **CameraCtrl II: Dynamic Scene Exploration via Camera‑controlled Video Diffusion Models** | 通过 **相机参数注入** 与 **多段动态场景扩展**，实现大幅视角变化下的长视频合成。 |

### 细分论文
| 编号 | 核心贡献 |
|------|----------|
| **1** | 训练‑free 方法将 **预训练短视频 diffusion 模型** 生成的片段进行拼接；保持原模型表现力，解决平滑与动态多样性问题。 |
| **102** | 将 **全局注意力** 从单 shot 扩展至整个场景，多 shot 之间共享上下文；提出 **异步噪声** 与 **3D 位置嵌入**；可双向或因果采样。 |
| **103** | 构建大运动幅度的 **相机控制数据集**，轻量化 **相机注入模块** 用于保持原有动态内容；支持用户迭代指定相机轨迹，实现 **连续场景探索**。 |

---

## Ⅱ. 情感与情绪连续估计
**热点概述**  
- Affective Computing 继续围绕 **Valence‑Arousal (VA) 空间** 与 **面部表情 / 动作单元 (AU)** 任务展开。  
- 关键技术：**大模型微调（CLIP、Mamba）** + **时序建模（TCN、Transformer）**。  

### 代表性工作
| 编号 | 题目 | 关键创新 |
|------|------|----------|
| **2** | **Emotion Recognition with CLIP and Sequential Learning** | CLIP 在 **aff‑wild2** 上微调后作为视觉特征提取器；后接 **Temporal Convolutional Network (TCN)** 与 **Transformer Encoder** 提升连续情感回归。 |
| **34** | **Mamba‑VA: A Mamba‑based Approach for Continuous Emotion Recognition in Valence‑Arousal Space** | 使用 **MAE** 提取视觉特征 → **TCN** 捕获局部时序 → **Mamba**（State‑Space 模型）建模全局情感趋势；在 ABAW‑8 赛道取得显著提升。 |
| **106** | **Technical Approach for the EMI Challenge in the 8th ABAW Competition** | 双阶段 **CLIP‑对比学习** + **TCN + 双向 LSTM** 捕获宏观面部变化与微观声学变化；采用 **质量引导融合** 在噪声下提升稳健性。 |
| **95** | **Lightweight Models for Emotional Analysis in Video** | 采用 **MobileNetV4** + **多尺度 3D MLP‑Mixer** 进行时空特征抽取，兼顾 **移动端实时** 与 **ABAW‑8** 竞赛表现。 |

### 细分论文
| 编号 | 核心贡献 |
|------|----------|
| **2** | 将 **CLIP** 在标注的 **aff‑wild2** 表情数据上微调，以强化视觉特征的情感鲁棒性；结合 **TCN** 与 **Transformer** 形成 **序列模型**，在 VA、Expression、AU 三大挑战上均超过基线。 |
| **34** | **MAE** 提供强视觉特征；**TCN** 捕获短时依赖；**Mamba**（基于 SSM）实现 **长程情感趋势**建模；在 Valence‑Arousal 估计上取得 0.5362/0.4310（验证集） 的分数。 |
| **106** | 首先构建 **CLIP‑对比学习** 的跨模态对齐；随后用 **TCN** 与 **双向 LSTM** 进行 **时序感知**；引入 **质量引导融合** 以在遮挡/噪声场景下动态调节模态权重。 |
| **95** | 设计 **MobileNetV4‑UIB** 主干 + **三层级 3D MLP‑Mixer** 处理多分辨率特征，实现 **轻量且高效** 的情感识别，适用于端侧部署。 |

---

## Ⅲ. 视觉‑语言导航（VLN）与全景环境生成
**热点概述**  
- VLN 受限于 **训练数据稀缺** 与 **全景场景多样性**。  
- 两大方向：① **文本驱动全景生成**（PanoGen++）；② **利用大模型合成多模态指令**（如 VLM、LLM 辅助的规划）。  

### 代表性工作
| 编号 | 题目 | 关键创新 |
|------|------|----------|
| **3** | **PanoGen++: Domain‑Adapted Text‑Guided Panoramic Environment Generation for Vision‑and‑Language Navigation** | 采用 **参数高效微调（LoRA）** 的 **预训练 diffusion** 生成 **masked inpainting** 与 **recursive outpainting** 两种全景场景；在 **R2R、R4R、CVDN** 任务上均提升成功率或路径进度。 |
| **48** | **LVAgent: Long Video Understanding by Multi‑Round Dynamical Collaboration of MLLM Agents** | 虽非 VLN，但提出 **多轮协作 MLLM** 处理长视频问答，可视为 **复杂导航指令** 的语言理解框架；在 **LongVideoBench** 上取得 80% 正确率。 |
| **112** | **OVTR: End‑to‑End Open‑Vocabulary Multiple Object Tracking with Transformer** | 虽聚焦跟踪，但在 **开放词汇** 场景下通过 **Transformer** 同时建模 **运动、外观、类别**，对 VLN 中的 **动态目标追踪** 提供思路。 |

### 细分论文
| 编号 | 核心贡献 |
|------|----------|
| **3** | 在 **Stable Diffusion** 基础上加入 **低秩适配（LoRA）** 进行 **领域微调**；两种生成模式：① **遮挡区域填充**（最大化新环境创造），② **递归外推**（帮助代理学习全景空间关系）；实验显示在 R2R 成功率提升 2.44%。 |
| **48** | 通过 **Agent 预选 → 感知 → 行动 → 反思** 四步循环，形成 **动态协作**；对每轮对话进行 **质量评估** 并动态调整 Agent 组合，显著超越 GPT‑4o 等闭源模型。 |
| **112** | 引入 **Category Information Propagation (CIP)** 与 **双支路 Transformer**，在 **开放词汇 MOT** 中实现 **类别、外观、运动** 同时估计，提升精度并降低前处理需求。 |

---

## Ⅳ. 3D 环境感知、占用预测与点云/体素融合
**热点概述**  
- **3D 语义占用（Semantic Occupancy）** 和 **点云分割** 已从纯体素或点云方法向 **混合表示** 转变，以兼顾 **空间定位** 与 **体素结构**。  
- **高效匹配、稀疏点、3D‑Gaussian** 与 **Transformer** 成为常用组合。  

### 代表性工作
| 编号 | 题目 | 关键创新 |
|------|------|----------|
| **4** | **TGP: Two‑modal occupancy prediction with 3D Gaussian and sparse points for 3D Environment Awareness** | 采用 **3D Gaussian 集合** + **稀疏点** 双模态输入，Transformer‑based 跨层查询增强，提出 **自适应融合** 与 **动态点云细化**。 |
| **99** | **TARS: Traffic‑Aware Radar Scene Flow Estimation** | 通过 **交通级刚体假设** 替代传统实例级刚体，结合 **检测‑流** 联合学习，构建 **Traffic Vector Field** 以提升稀疏雷达场景流估计。 |
| **44** | **Unlocking Generalization Power in LiDAR Point Cloud Registration** | 通过 **去除跨帧交叉注意力**、**渐进自注意力** 与 **BEV 语义特征**，显著提升跨距离与跨数据集的 **Registration Recall**。 |
| **99** 与 **4** 同属**稀疏感知**的不同传感器（雷达 vs. LiDAR）组合；**74** 与 **73** 关注 **视频/运动评估**，虽不直接 3D，但提供跨模态评估思路。 |

### 细分论文
| 编号 | 核心贡献 |
|------|----------|
| **4** | 将 **3D Gaussian**（提供体积结构） 与 **稀疏点**（高精度位置） 作为双输入；使用 **Transformer** 对 **查询、Gaussian、点云** 进行多层交互；引入 **自适应融合机制** 与 **层级点云细化**，在 **Occ3D‑nuScenes** 上提升 IoU。 |
| **99** | 为稀疏雷达点云设计 **Traffic‑aware Scene Flow**：先做 **目标检测**，再基于 **Traffic Vector Field** 在特征空间中强化刚体一致性；在自建数据集以及 **View‑of‑Delft** 上分别提升 23% 与 15%。 |
| **44** | **UGP** 通过 **去除跨帧交叉注意力**，把注意力聚焦在 **帧内特征**；加入 **渐进自注意力** 与 **BEV 语义特征**，在 **KITTI / nuScenes** 跨距离、跨数据集上的 **Registration Recall** 分别达到 94.5% / 91.4% / 90.9%。 |
| **108** | 在 3D Occupancy 预测中加入 **不确定性量化**，对相机恶劣天气或传感器失效情形进行 **Epistemic Uncertainty** 估计，提高 OOD 检测与置信度校准。 |

---

## Ⅴ. 人体姿态、手势与多模态动作生成
**热点概述**  
- **Co‑speech 手势合成**、**自监督运动表示** 与 **3D 颜色点云编码** 成为提升自然交互与视觉合成质量的关键。  

### 代表性工作
| 编号 | 题目 | 关键创新 |
|------|------|----------|
| **5** | **Cosh‑DiT: Co‑Speech Gesture Video Synthesis via Hybrid Audio‑Visual Diffusion Transformers** | 两阶段 **Diffusion Transformer**：音频‑to‑motion（离散 VQ‑VAE） + motion‑to‑video（连续 Diffusion）实现语音同步手势；引入 **音频 Diffusion Transformer (Cosh‑DiT‑A)** 与 **视觉 Diffusion Transformer (Cosh‑DiT‑V)**。 |
| **31** | **A Self‑supervised Motion Representation for Portrait Video Generation** | 提出 **Semantic Latent Motion (SeMo)**，通过 **Mask Motion Encoder** 将运动压缩为 **1‑D token**；再用 **Audio‑driven Temporal Reasoning** 生成运动序列，最后 **Motion Decoder** 合成高质量人像视频。 |
| **68** | **DreamInsert: Zero‑Shot Image‑to‑Video Object Insertion from A Single Image** | **Training‑free** 方法使用 **轨迹预测 + diffusion 融合** 在目标视频中插入单张图片对象，保持空间‑时间一致性。 |
| **70** | **Object detection characteristics in a learning factory environment using YOLOv8** | 针对 **工业学习工厂** 场景，系统性评估背景、材质、反射等因素对 **YOLOv8** 检测的影响，提供 92 种配置的 **大规模实验数据**。 |
| **41** | **Deep Learning‑Based Direct Leaf Area Estimation using Two RGBD Datasets** | 利用 **Mask‑RCNN** 与 **双路 RGB‑D** 融
