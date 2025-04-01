# 2025-03-31 · cs.CV · Part 1/1

> 论文数：108 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑03‑31 Computer Vision (cs.CV)  Daily Research Dynamics Report  

**总览**：本日 108 篇论文集中体现了三个大趋势  

1. **3‑D / 点云 / 几何重建的高效、轻量化和跨模态融合**（如 STFT‑KAN、LiM‑Loc、Bijective‑SDF、GLane3D、ExScene、Free360 等）。  
2. **多模态大语言模型（MLLM）与视觉‑语言推理的深化与评测**（DeepDubber‑V1、Context‑Independent OCR、STI‑Bench、XLRS‑Bench、KOFFVQA、Hint‑GRPO、Boost‑MLLM 等）。  
3. **基础模型、压缩与自监督技术在遥感、医学及资源受限场景的落地**（FlexiMo、Pan‑LUT、WaveFormer、AirCache、Expanding‑and‑Shrinking BNN、CIBR、Plasticity‑aware CSSL、Self‑Supervised Road Extraction 等）。  

以下分别从 **热点方向**、**代表性工作**、**新颖方法与值得关注的趋势** 进行系统梳理，并在最后对每篇论文的核心贡献作简要列举，确保信息完整、未出现捏造。

---

## 1. 热点方向及共性分析  

| 方向 | 关键技术要点 | 代表性论文（编号） | 共性洞察 |
|------|--------------|-------------------|----------|
| **1）轻量化 3‑D 点云/几何建模** | - 将频域或数学变换（STFT、Kolmogorov‑Arnold 网络、短时傅里叶）嵌入图卷积；<br>- 直接利用 LiDAR 点云生成稠密 3‑D 参考图，避免特征匹配错误；<br>- 双射表面参数化 + 网格变形学习连续 SDF；<br>- 多视图稠密特征融合、细节保留的 MVS 网络；<br>- 通过层次图结构或稀疏/稠密混合实现高分辨率分割（MGD‑SAM2、MGD‑SAM2）。 | 1、3、5、7、8、31、32、69、81 | - **降低算力/参数** 是首要目标（如 87% 参数削减的 STFT‑KAN、50%/75% 参数削减的混合 MLP‑KAN）。<br>- **稠密几何信息的直接获取**（LiDAR‑Keypoint 对齐、双射映射）取代传统图像‑图像匹配，显著提升定位/重建精度。<br>- **跨模态融合**（视觉+LiDAR、RGB+深度+稀疏点）是提升稠密度与精度的共识。 |
| **2）多模态大语言模型（MLLM）与推理** | - Multi‑modal Chain‑of‑Thought (CoT) 引导视觉‑语言推理；<br>- 通过记忆库、场景图、类别感知检索提升零样本视频字幕生成；<br>- 设计专用评测基准（STI‑Bench、XLRS‑Bench、KOFFVQA、H2VU、SEED‑Bench‑R1）。<br>- 发现模型仍在空间‑时间、分辨率、语言偏差等细节上表现不足。 | 2、4、6、14、15、22、23、35、84、107 | - **显式记忆/检索**（多粒度记忆库、图库）对提升零样本/少样本生成质量至关。<br>- **评测细化**：从单一 QA 到细粒度空间‑时间、超高分辨率遥感等多维度。<br>- **误差来源**：分辨率、视觉复杂度、语言偏置（4）以及跨模态信息冗余（6）被系统化量化。 |
| **3）基础模型在遥感 / 医学 / 医疗的高效适配** | - 参数‑自由或轻量的分辨率感知模块（FlexiMo、Pan‑LUT）；<br>- 频谱‑自适应混合卷积‑自注意力（SPAM‑Mixer → SPANetV2、WaveFormer）；<br>- 通过 KV‑Cache 压缩、层跳、频率缩放降低推理延迟（AirCache、Layer‑Skipping、Frequency‑Scaling）。<br>- 大模型蒸馏或扩展（DELETE、CIBR）提升特定任务（不忘记、保持保留）. | 21、26、40、42、50、51、66、57 | - **计算与存储瓶颈**：大模型在嵌入式/边缘设备（如手机、车载）仍受限，方案普遍采用 **模块化、稀疏化、缓存压缩**。<br>- **对齐现有大模型的物理先验**（如光谱、物理光照、雷达波）提升实际业务（ULR RS、医学扫描）。 |
| **4）自监督 / 领域适应 / 无标签学习** | - 进阶的伪标签过滤与 Curriculum（ElimPCL）；<br>- 两阶段自监督深度完成（DenseFormer）；<br>- 通过注意力层的伪标签解耦实现 4‑D 重建（Easi3R）。 | 10、13、19、24、48、90 | - **噪声累积** 与 **伪标签不可靠** 是自监督的核心难点，论文 10 通过原型一致性过滤、Dual‑MixUP 显著缓解。<br>- **跨域/跨模态**（图像‑LiDAR、卫星‑光学）自监督学习日益被验证为可行路径。 |
| **5）视频/图像生成与编辑的训练‑免费或低算力方案** | - Diffusion‑based **Training‑Free** 生成（On‑device Sora、InstructRestore、Any2Caption、JointTuner、STEP）。<br>- 通过 **Prompt‑Free / 训练‑免费** 的噪声缓存、 token‑合并、局部微调实现 **移动端** 高质量视频/图像生成。 | 27、34、41、75、85 | - **去除大模型再训练** 通过 **推理层技巧**（LPL、TDTM、CI‑DL、VAR）完成，表明行业正向 **“模型即服务”** 迁移。 |
| **6）新数据集 / 评测基准** | - HOIGen‑1M（HOI 视频）<br>- XS‑Video (短视频传播网络) + NetGPT<br>- H2VU (层次化视频理解) <br>- STI‑Bench、XLRS‑Bench、KOFFVQA、UniOcc、RailGoerl24 等。 | 11、18、49、22、23、15、86、100 | - **跨模态、跨语言、大规模标注** 成为推动模型能力提升的关键资源。 |

---

## 2. 代表性工作深度解读  

### 2.1 **STFT‑KAN：轻量且高效的 3‑D 树种分类网络**  
- **创新点**：将 **Short‑Time Fourier Transform** 直接用于 **Kolmogorov‑Arnold 网络（KAN）** 的激活层，取代传统线性层；与 DGCNN 的轻量版 **liteDGCNN** 深度结合。  
- **优势**：相较于 MLP‑based 与其他 KAN 变体，参数削减 **50%‑75%**，在 TLS/ALS 点云上保持与 **PointMLP‑lite** 同等分类精度。  
- **意义**：展示频域特征在 **稀疏点云** 上的激活表达能力，为资源受限的林业监测提供可部署方案。  

### 2.2 **DeepDubber‑V1：多模态 CoT 引导的电影配音**  
- **核心流程**：① 用 **多模态 Chain‑of‑Thought** 对视觉内容推断配音风格、说话人属性（年龄、性别）；② 通过大规模 **语音生成模型** 在多模态条件下合成高质量配音。  
- **实验亮点**：在 V2C Animation、Grid、V2C‑Movie‑Dubbing 三个数据集上，**SPK‑SIM** 提升至 **89.74%**，**EMO‑SIM** 至 **78.88%**，并在 **WER** 上降至 **23.20%**。  
- **贡献**：首次系统化处理 **对话/旁白/独白** 三类电影配音场景，提供了可扩展的多模态 CoT 框架。  

### 2.3 **LiM‑Loc：直接将 LiDAR 点云映射到 2‑D 关键点**  
- **方法**：利用已校准相机的外参，将 **LiDAR 点云** 直接投影到图像关键点上，构建 **稠密且高精度的 3‑D 参考图**，避免传统特征匹配的误差累积。  
- **结果**：在室内外数据集上显著提升基于 **state‑of‑the‑art local features** 的 **6‑DOF** 位姿估计精度。  

### 2.4 **Bijective Surface Parameterization (BSP) + Grid Deformation (GDO)**  
- **任务**：从 **稀疏点云** 推断 **Signed Distance Functions (SDF)**。  
- **技术**：构建 **双射表面参数化**，将稀疏点映射到局部 3‑D Patch，从而在全局拼接；随后引入 **Grid Deformation Optimization** 对网格点进行细化。  
- **实验**：在合成与真实扫描数据上均显著超越当前 SOTA，证明稀疏点云也能支撑高质量连续表面学习。  

### 2.5 **STI‑Bench 与 XLRS‑Bench：MLLM 空间‑时间及超高分辨率评测**  
- **STI‑Bench**：聚焦 **精确距离、姿态、位移、运动** 四项空间‑时间量化，覆盖机器人、车辆多场景；发现即便是最新 MLLM 在 **距离估计** 与 **运动分析** 上仍有显著差距。  
- **XLRS‑Bench**：首个 **超高分辨率（≈8500×8500）** 遥感图像评测基准，提供 16 子任务覆盖感知与推理，使用 **半自动字幕生成** 保证标注质量。实验表明 **通用 MLLM** 与 **遥感‑专用 MLLM** 均未能完全满足实际 RS 需求。  

### 2.6 **FlexiMo：可自适应空间分辨率的遥感基础模型**  
- **核心**：**参数‑自由对齐嵌入**（alignment embedding）在输入分辨率变化时动态校正 patch embeddings；**轻量通道适配** 兼容不同波段数。  
- **结果**：在场景分类、城市建筑分割、云检测等下游任务中显著提升 **泛化性**，展示了 **一次预训练、多分辨率即用** 的潜力。  

### 2.7 **AirCache：视觉‑语言模型 KV‑Cache 压缩**  
- **发现**：视觉 token 在 KV‑Cache 中存在 **高度冗余**，通过 **elite observation window** 评估重要性，仅保留 **10%** 视觉缓存即可保持性能。  
- **加速**：解码延迟下降 **29%‑66%**，对大模型推理成本具有直接帮助。  

### 2.8 **DELETE：通用类中心任务的 **Unlearning** 方法**  
- **理论**：将 **unlearning loss** 分解为 **forgetting + retention** 两项；利用 **dark knowledge** 为保留项提供软监督。  
- **实现**：**Mask Distillation** 将要忘记的 logits 与保留
