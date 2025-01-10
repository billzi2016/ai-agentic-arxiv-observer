# 2025-01-09 · cs.CV · Part 1/1

> 论文数：70 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑01‑09 cs.CV 研究动态报告  
*汇总 70 篇最新 arXiv 论文，围绕视觉模型、生成模型、跨域适应、三维感知、医学影像、可解释性与安全、机器人感知等七大热点展开。报告严格依据摘要，不做任何推断或杜撰，专有名词、模型名、数据集名均保留英文原文。*  

---

## Ⅰ. 全局概览  

| 序号 | 方向（关键词） | 主要贡献 |
|------|----------------|----------|
| 1‑4  | **人群安全 / 场景变化检测** | 基于 LBP、DISep、MTCM 的密度/实例分离与实时预警 |
| 5‑7  | **多模态大模型与嵌入式认知** | ECBench、LongViTU、SwPC 等评估/不确定性框架 |
| 8‑9  | **跨域适应 / 数据稀缺** | MORDA、IADA、CKPD‑FSCIL 等在真实/合成域的迁移 |
| 10‑13| **生成/扩散模型高效化** | ResPanDiff、Zero‑1‑to‑G、Decentralized Diffusion、SC‑Pro |
| 14‑18| **三维感知与动作理解** | MambaHSI、SEGS‑SLAM、3DIS‑FLUX、Motion‑X++、3D‑RES、ST‑VGCN |
| 19‑23| **医学影像与生物特征** | Fingerprint‑Mosaicking、ECR 分割、FaceMe、CellViT++、Atlas、ALS‑预训练 |
| 24‑27| **可解释性 / 安全检测** | OOD‑Detection（LLM+VLM）、ShapleyCAM、XAI 调查、Quantum VAE |
| 28‑30| **机器人感知与控制** | SwPC（基于 Conformal Prediction）、MMTFRU、相对姿态估计 |
| 31‑35| **数据集 / 基准** | ECBench、LongViTU、Motion‑X++、OVO‑Bench、ECEval、Multi‑modal VLMs 评估等 |
| 36‑40| **专项应用** | 牙冠自动生成（DMC）、CAD 逆向（Image2CADSeq）、自动化指纹检测、厨房安全检测、道路场景理解、无人船距离估计等 |

> **整体趋势**：① **多模态大模型**（LVLM、LLM+VLM）正从“单视角图像理解”向“连续、嵌入式、带不确定性”的真实场景迁移；② **生成式扩散模型**在 **效率（线性/残差推理）、跨模态（2D→3D）** 方向取得突破；③ **跨域适应 + 数据合成** 成为缓解标注昂贵的主要手段；④ **三维感知** 与 **时空一致性**（Mamba/SEGS‑SLAM/3DIS‑FLUX）持续提升；⑤ **可解释性、O​OD、内容安全** 议题在大型模型落地前被频繁提出。  

下面分别对每一热点方向展开，先概括共性，再逐篇阐述核心贡献、技术特点、实验设置与数据集。

---

## Ⅱ. 热点方向一：多模态大模型与嵌入式认知评估  

### 共性概述  
- **目标**：让模型在 **自然语言 ↔ 视觉** 双向交互中具备长期记忆、时间感知与可解释性。  
- **技术手段**：使用 **大语言模型（LLM）**、**视觉语言模型（VLM）**、**结构化提示（prompt）**、**不确定性度量**（Conformal Prediction、YOLO‑style 置信度）以及 **多模态基准** 来检验模型的 **egocentric/online** 能力。  
- **数据集**：Matterport3D、Matterport3D‑aug、EgoSchema、VideoMME‑Long、LVBench、ECBench、LongViTU。

### 代表性论文  

| 编号 | 题目 | 核心创新 | 任务/场景 | 实验/数据 |
|------|------|----------|-----------|-----------|
| 7 | **Seeing with Partial Certainty** (SwPC) | 将 **Conformal Prediction** 融入 VLM‑based 场景识别，使模型能够在“缺乏信心”时请求人工帮助。无需微调 VLM，直接在 **Matterport3D** 上提升成功率并降低人类干预次数。 | 室内助残机器人位姿/场所识别 | Matterport3D |
| 15 | **ECBench** | 首个 **egocentric LVLM** 综合基准，覆盖 30 维嵌入式认知能力（自我认知、动态场景感知、幻觉检测等），并提供 **ECEval** 统一评分体系。 | LVLM 在头戴式相机（egocentric）视频问答 | 30 维评估 + 13 视频来源 |
| 17 | **LongViTU** | 生成 **~121k QA 对**（约 900h 视频），采用层次树结构 + 自我审校，确保 **长时上下文（平均 4.6 min）** 与 **浓缩推理**（因果、规划）。提供 **LongViTU‑Benchmark**，对比 LongVU、Gemini‑1.5‑Pro 与人类的 GPT‑4 打分。 | 长时段视频理解、跨事件推理 | 121k QA + 时间戳标注 |
| 31 | **Global Compression Commander** (GlobalCom²) | 对 **高分辨率 LVLM** 采用 **thumbnail‑as‑commander** 的 token 压缩策略，保持 90%+ 性能同时压缩 90% 视觉 tokens，显著降低 FLOPs 与显存。 | 高分辨率多视角视觉语言任务 | 多视角 HR‑LVLM 实验 |
| 41 | **Towards Balanced Multi‑Modal Learning in 3D Human Pose Estimation** | 引入 **Shapley value‑based 贡献评估** 判定 **RGB、LiDAR、mmWave、WiFi** 四模态的相对重要性，针对 **模态不平衡** 采用 **学习速率调节**。 | 多模态 3D 姿态估计（MM‑Fi） | MM‑Fi 数据集 |
| 55 | **EMMA** | 首个针对 **跨模态（文本+图像）深度推理** 的基准，覆盖数学、物理、化学、编码四大领域，提供 **多步、跨域** 任务。实验显示即使是 SOTA MLLM 也在 **复杂多模态推理** 上存在明显缺陷。 | 多模态推理基准 | 4 学科多模态题库 |
| 62 | **OVO‑Bench** | 关注 **在线(video‑LLM) 时间感知**，提供 12 任务、644 视频、2800 时间标注，区分 **回溯、实时、前瞻** 三类时序需求。 | 在线视频理解（实时） | OVO‑Bench 数据集 |

> **值得关注的趋势**：  
> - **不确定性度量**（SwPC）将成为嵌入式机器人系统的安全护栏。  
> - **多视角 token 压缩**（GlobalCom²）为高分辨率视觉语言模型在边缘设备上部署提供了可行路径。  
> - **长时视频大规模 QA**（LongViTU）为“记忆‑推理”模型提供了训练和评估的统一标准。  

---

## III. 热点方向二：扩散模型的高效化与新场景应用  

### 共性概述  
- **核心难题**：扩散模型采样步骤多（quadratic），导致 **实时/大型数据** 应用受限。  
- **主要方向**：① **残差推理**（ResPanDiff） ② **跨模态 2D→3D 生成**（Zero‑1‑to‑G、3DIS‑FLUX） ③ **去中心化训练**（Decentralized Diffusion） ④ **安全对抗防御**（SC‑Pro） ⑤ **优化的采样流**（CFD） ⑥ **轻量化的混合精度**（1 Mb 编码器）  

| 编号 | 题目 | 关键技术 | 场景/任务 | 关键实验结果 |
|------|------|----------|-----------|--------------|
| 22 | **ResPanDiff** | **残差‑Diffusion**：在噪声残差空间执行 Markov 链，仅 15 步采样即可完成 **pan‑sharpening**，使用 **Shallow Cond‑Injection** 与 **残差生成损失**。 | 高光谱/多光谱图像融合 | 超过 SOTA，速度提升 >90% |
| 31 | **Zero‑1‑to‑G** | 把 **Gaussian splats** 视作多视图图像，加入 **Cross‑View/Attribute Attention**，实现 **单视图→3D 直接生成**，无需专门 3D 数据。 | 单图 3D 生成 | 在合成与真实数据上均优于传统 3D‑GAN |
| 59 | **Decentralized Diffusion Models** | 把训练数据划分到 **多个独立“计算岛屿”**，每个岛屿训练完整的专家模型，推理时 **轻量路由** 将它们集成，彻底摆脱中心化高带宽同步。 | 大规模图像生成（ImageNet、LAION‑Aesthetic） | FLOP‑匹配单模型；24B 参数在 8 GPU 节点 1 周内训练完成 |
| 47 | **SC‑Pro** | “**球面/圆形探测**” 通过单步扩散模型检测 **NSFW**，利用对抗样本的 **局部不稳性**，实现 **无训练防御**。 | Diffusion 生成内容安全 | 对已知攻击 99% 检出率，计算开销极低 |
| 56 | **Consistent Flow Distillation (CFD)** | 在 **SDS** 基础上，引入 **多视角一致的噪声流**，通过**视角一致性**约束提升 **文本‑3D** 生成质量。 | Text‑to‑3D | 与原 SDS 相比，视觉质量提升显著，细节更连贯 |
| 54 | **Progressive Growing of Video Tokenizers** | 先低压缩再 **高压缩** 递进训练，利用 **Cross‑Level Feature‑Mixing** 保留细节，提升 **4× 以上时间压缩**。 | 视频潜空间压缩/视频生成 | 在多个视频基准上重建 PSNR / SSIM 明显提升 |
| 24 | **1 Mb Mixed‑Precision Quantized Encoder** | 采用 **3 b/2 b/1 b** 量化与 **结构化剪枝**，结合 **层共享 Bit‑Shift Normalization**。两任务（分类 + 补丁压缩）仅 1 Mb 参数。 | 边缘 ASIC 推理 | CIFAR‑10 分类 87.5%；无块状伪影的图像块压缩 |
| 57 | **Relative Pose via Affine Corrections** | 在经典关键点基础上，显式建模 **单目深度的仿射尺度/偏移**，提供 **标定/未标定** 两套求解器，兼容 **metric** 与 **relative** 深度。 | 相对姿态估计 | 多数据集上相对误差显著下降，兼容多种特征匹配器 |
| 65 | **Approximate Supervised Object Distance Estimation on USVs** | 在目标检测网络上添加 **距离回归分支**，用少量标注数据实现 **水面目标距离估计**，替代昂贵的雷达/激光。 | 无人水面船（USV）安全感知 | 实际系统实现快速距离预测，误差可接受 |

> **趋势洞察**  
> - **残差‑Diffusion** 与 **跨视角一致性** 成为提升 **高分辨率/3D** 生成的两大核心思路。  
> - **去中心化训练** 打破了大模型只能在巨型算力中心训练的瓶颈，对学术资源有限的团队尤为重要。  
> - **安全防御**（SC‑Pro）显示出扩散模型在内容过滤方面仍需轻量级、可直接部署的防护手段。  

---

## IV. 热点方向三：跨域适应、稀缺数据与增量学习  

### 共性概述  
- **挑战**：真实世界中标注成本高且分布漂移（地区、设备、疾病模态）。  
- **技术**：① **合成‑Real 跨域融合**（MORDA） ② **不平衡‑感知对齐**（IADA） ③ **连续层适配**（CKPD‑FSCIL） ④
