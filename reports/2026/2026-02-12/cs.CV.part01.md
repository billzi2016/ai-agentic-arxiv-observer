# 2026-02-12 · cs.CV · Part 1/1

> 论文数：75 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑02‑12 cs.CV 研究动态报告  
**（共 75 篇论文，约 17 k 字）**  

> 本报告严格依据各篇摘要撰写，所有结论均直接来源于论文原文，未进行任何杜撰或推断。  
> 为帮助非专业读者理解，每个技术细节后均附有通俗解释。专有名词、模型、数据集、方法名称均保留原英文写法。

---

## 一、热点概览

| 主题 | 关键趋势 | 代表性工作 |
|------|----------|------------|
| **医学影像自监督与重建** | ① 融入解剖先验的 Masked Image Modeling（VasoMIM）<br>② 多模态扩散/高斯表示（MFdiff、GR‑Diffusion）<br>③ 边界感知、噪声感知的生成压缩（GSPM、感知压缩） | 4、5、6、10、15、22、23、39、41、43、68 |
| **大规模多模态模型的高效训练/推理** | ① 任意比特特征压缩（ARFC）<br>② 训练‑免费数据选择（ScalSelect）<br>③ 参数高效域适应（FlowAdapt、SToRM）<br>④ 轻量化 Segment‑Anything（Depth‑Fusion SAM） | 2、12、16、27、28、29、31、32、55、56、58 |
| **时空生成与高分辨率合成** | ① 超高分辨率视频（LUVE）<br>② 3D/4D 动态场景的高斯/离散流模型（GR‑Diffusion、RI‑Mamba、MonarchRT、WorldTree、Light4D）<br>③ 视觉‑语言‑动作统一（JEPA‑VLA、LLaMo、UniDFlow） | 7、15、21、30、31、35、57、61、56 |
| **机器人感知与交互** | ① 开放词汇 HOI（ImagineAgent）<br>② 稀视图 3D 实例分割（Clutt3R‑Seg）<br>③ 高效 SLAM 与 Gaussian Splatting（GSO‑SLAM）<br>④ 视觉‑语言‑行动模型的预测嵌入（JEPA‑VLA、GigaBrain‑0.5M\*) | 3、8、18、24、34、40、48、61 |
| **遥感/环境监测** | ① 语义变化检测（DBTANet）<br>② 野火扩散预测（TD‑FusionUNet）<br>③ 城市/交通安全的视觉因果分析（街景因果、砖窑监测） | 1、9、20、71、75 |
| **鲁棒性、可解释性、安全** | ① 对抗鲁棒性评估（BrainNet 系列）<br>② 单语义表示学习（MonoLoss）<br>③ 通过 CLIP 的合成图像检测（SynthCLIC）<br>④ 贝叶斯校准（CUB‑Loss） | 14、66、62、43 |
| **数据合成与自监督** | ① 公式驱动的 3D 分形生成（Targeted Smart Filtering）<br>② 生命科学多传感器 Tokenizer（EO‑VAE）<br>③ 纹理增强（TexSpot） | 33、54、52 |

> **总体趋势**：从**“更大”**向**“更学”**转变——模型规模仍在增长（如 4 B–80 B Uni‑Diffusion），但**压缩、少量标注、可解释性**成为关键突破点；**医学与工业场景的跨模态生成**继续深化；**时空高分辨率合成**正从 2D/3D 向 4D/动态世界扩展。

---

## 二、医学影像自监督与高质量重建

### 2.1 结构化自监督：VasoMIM 与 XA‑170K  
- **核心贡献**：提出 **VasoMIM**（Vascular anatomy‑aware Masked Image Modeling），通过 **anatomy‑guided masking**（专门遮盖含血管的 patch）和 **anatomical consistency loss**（保持原、重建图像血管结构一致）来提升自监督学习的语义质量。  
- **数据**：新建 **XA‑170K**，迄今最大 X‑ray angiogram 预训练集（170 k 张）。  
- **实验**：在 4 个下游任务（血管分割、病灶检测等）上均超越 SOTA，证明该框架是 **X‑ray 领域的 foundation model**。  

> **通俗解释**：在医学图像上进行“遮住再猜”时，先让模型盲猜血管所在的区域，然后再强迫它在恢复后保持血管形状不变，训练出来的模型对血管了解得更深。

### 2.2 多模态扩散：MFdiff（PET 恢复）  
- **方法**：利用 **多模态特征融合模块** 将 MR 的解剖信息与低剂量 PET（LPET）特征融合为 **fusion feature**，再在 **diffusion模型** 中以该特征为条件逐步生成标准剂量 PET（SPET）。  
- **两阶段监督**：① 在模拟的内部数据上学习 **通用先验**；② 用真实 OOD（体内）数据微调 **特定先验**。  
- **结果**：在多个公开数据集上显著优于同类方法，恢复的图像在结构细节和放射计量上均接近全剂量 PET。  

> **通俗解释**：把 MRI 当作“结构蓝图”，把低剂量 PET 当作“模糊颜料”，先把两者混合，再用扩散“画出”清晰的 PET 图。

### 2.3 感知驱动的去噪与压缩（Perception‑based Denoising）  
- **框架**：先对噪声图像进行 **生成压缩**（将图像压成低比特率潜在），再用 **conditional WGAN** 或 **conditional diffusion** 解码，显式控制 **率‑失真‑感知（RDP）** 权衡。  
- **理论**：给出 **非渐近最大似然去噪** 的误差上界，证明在高噪声或分布漂移时仍能保持感知质量。  
- **实验**：在合成噪声和真实噪声基准上，LPIPS、FID 均超越传统去噪方法，且失真指标保持竞争力。  

### 2.4 低剂量 CT 预处理：PLOT‑CT 与 TG‑Field  
- **PLOT‑CT**：在 **pre‑log sinogram** 上做 **Voronoi 分解**，把不同几何成分映射到独立 latent 空间，随后对每个 latent 进行重建。对极低光子数 (1e4) 场景提升 **PSNR+2.36 dB**。  
- **TG‑Field**：将 **3D Gaussian Splatting** 与 **tomographic geometry field** 结合，使用 **multi‑resolution hash encoder** 捕获稀疏视角的空间先验，并加入 **时空注意力块** 处理呼吸运动。两者均在 **稀疏‑视角 CT** 任务中刷新 SOTA。  

### 2.5 3D PET 重建：GR‑Diffusion  
- **创新**：利用 **离散 3D Gaussian Representation (GR)** 生成几何先验图像，再在 **diffusion** 迭代中提供 **双层引导（粗‑细）**，实现低剂量全身 PET 的细粒度恢复。  
- **指标**：在 UDPET 与 Clinical 数据集上, 与最新基线相比提升 **SSIM/PSNR** 超过 10%。  

### 2.6 其他医学‑AI 工作  

| 编号 | 任务 | 关键技术 | 主要发现 |
|------|------|----------|----------|
| 14 | 脑肿瘤分类的对抗鲁棒性 | ResNet/ResNeXt/Dilation 变体 + FGSM/PGD | BrainNeXt 在黑盒攻击下最稳，但在转移攻击下弱；数据分辨率降低显著削弱鲁棒性。 |
| 22 | Cerebral DSA 合成 | 语义条件 LDM + 文本嵌入（解剖+姿态） | 生成的 DSA 在专家评分 3.1–3.3（5 分制）且 FID 15.27，适用于下游算法研发。 |
| 23 | CT 重建的几何感知 Gaussian Field | 动态 Gaussian deformation + 多分辨率 hash | 在极稀疏视角下恢复细节显著优于传统方法。 |
| 39 | CT 环形伪影消除（SynthRAR） | 反卷积网络 + 合成环形伪影数据 | 用自然图像合成的训练数据即可在真实 CT 上超越 SOTA。 |
| 41 | LGE 心肌瘢痕合成 | Implicit Neural Representations + Diffusion | 用 200 条合成 LGE 数据提升纤维化分割 Dice 0.509→0.524。 |
| 43 | 医学影像贝叶斯校准 | CUB‑Loss + Dual Temperature Scaling | 在肺炎、糖尿病视网膜病变、
