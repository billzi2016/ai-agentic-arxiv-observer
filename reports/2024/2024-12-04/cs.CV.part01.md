# 2024-12-04 · cs.CV · Part 1/1

> 论文数：107 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑12‑04 cs.CV 研究动态报告  
**文献量：107 篇**（全部标题+摘要已审阅）  

> **报告结构**  
> 1. 本日热点方向概览  
> 2. 代表性工作细分（按主题聚类）  
> 3. 新颖方法与技术亮点  
> 4. 未来值得关注的趋势与潜在研究机会  
> 5. 科普解读：非专业读者也能懂的核心要点  

---

## 1️⃣ 本日热点方向概览  

| 热点方向 | 涉及篇数（≈） | 关键关键词 | 为什么成为热点 |
|---|---|---|---|
| **① 基于 Diffusion 的多模态生成与控制** | 28 | Panoptic Diffusion, SegSR, PiSA‑SR, RFSR, TASR, DynamicControl, MaterialPicker, TokenFlow, AM‑Adapter, Embedit, Mimir, AdvDreamer, Geometry‑guided Cross‑view Diffusion, Multi‑view Fourier Diffusion, MV‑Adapter | Diffusion 模型已是图像/视频生成的主流，近期研究集中在 **“让生成更可控、更高质量、更快”**（加入分割、语义约束、层级 LoRA、奖励学习、时间感知等），并向 **3D、材料、跨模态** 扩展。 |
| **② 视频大语言模型（Video‑LLM）与长视频时序推理** | 6 | TemporalVLM, DIVE, AIM, SGL, PrefixKV, VidHalluc | 视频数据的时序长度、细粒度动作理解仍是瓶颈。新方案通过 **Bi‑LSTM、时序窗口、Patch 并行、分层 token 合并** 提升长视频推理效率与细致理解。 |
| **③ 大模型幻觉（Hallucination）分析与抑制** | 5 | Causal hallucination probing, VidHalluc, SGL, Embedit, Mimir | 幻觉直接削弱模型可信度，尤其在医疗、工业等安全关键场景。本文献从 **因果分析、评估基准、轻量化 token‑pruning、嵌入编辑** 四条路展开。 |
| **④ 医疗图像分割 / 超分辨率的专用改进** | 9 | MedAutoCorrect, SADA, MONCH, Bro, EchoONE, MRGen, RFSR, PiSA‑SR (medical), SegSR (medical) | 医疗 AI 对 **精准解剖定位、少样本学习、跨模态一致性** 有极高要求，出现了 **错误自纠、背景‑融合原型、双扩散交互、领域对齐** 等新思路。 |
| **⑤ 3D 重建、Gaussian Splatting 与点云网络** | 12 | RoDyGS, UrbanGS, PlanarSplatting, 2DGS‑Room, SGSST, Volumetric‑3DGS, Point‑GR, Point‑GN, TREND, CLAP, CLAS | Gaussian Splatting 成为 **实时、细节丰富的 3D 重建** 的热门工具；同时 **点云图网络** 与 **自监督 LiDAR 表征** 正在突破传统大模型的算力瓶颈。 |
| **⑥ 高效推理、Token/Attention 精简** | 7 | Partially Conditioned Patch Parallelism, SGL, AIM, PrefixKV, Continual Low‑Rank Scaled Dot‑product Attention, DynamicControl, PatchDPO | 生成模型的 **采样/推理成本** 成为实际部署的第一大障碍。文献提供 **GPU 并行、层次缓存、训练‑free token‑pruning、LoRA‑分层控制** 等多维度降算力手段。 |
| **⑦ 多模态融合、跨域检索与任务驱动学习** | 6 | CLAP, CLAS, Task‑driven Image Fusion, Event‑CLIP encoder, Composed Image Retrieval, FLAIR | 从 **跨模态检索** 到 **任务‑导向的融合损失**，体现了 **对下游任务的直接适配** 趋势。 |
| **⑧ 少样本 / 元学习与自监督** | 5 | Bro, MLCN, UniVAD, RWM‑CGAN, MLCN | 在标注稀缺的现实场景（医学、工业异常检测、细粒度分类）中提升 **快速适配能力**。 |

> **总体观察**：2024‑12‑04 的论文聚焦于 **“让大模型更懂场景、懂结构、懂约束、且更省算力”**——从 **Diffusion ↔ Segmentation ↔ 3D** 的全链路协同，到 **视频时序推理 ↔ 幻觉抑制 ↔ 高效推理** 的全方位攻防。  

---

## 2️⃣ 代表性工作细分（按主题聚类）

下面对每个聚类列出 **共性要点** 再逐篇点出 **差异与亮点**。所有专有名词、模型、数据集均保留英文原名。

---

### 🔹 2.1 Diffusion‑based 多模态生成与控制

| 论文 | 主要贡献 | 方法亮点 | 任务/数据 |
|---|---|---|---|
| **[1] Panoptic Diffusion Models (PDM)** | 首次 **同時生成圖像 + 全景分割圖**（panoptic segmentation） | 引入 **segmentation layout** 作為 diffusion 的內建 guidance；提供 **Multi‑Scale Patching** 產生高解析度分割；雙流 Transformer 與統一 Diffusion Transformer 兩種架構 | 文本→圖像+分割，評測於 COCO‑Panoptic 等 |
| **[4] Semantic Segmentation Prior for Diffusion‑Based Real‑World Super‑Resolution (SegSR)** | 把 **語義分割** 作為額外條件，解決 Text‑to‑ISR 中的 **語義歧義** | **Dual‑Diffusion 框架**：圖像 SR Diffusion ↔ Segmentation Diffusion，透過 **Dual‑Modality Bridge** 互相傳遞資訊 | Real‑ISR (DIV2K、RealSR) |
| **[5] Partially Conditioned Patch Parallelism (PCPP)** | 加速 **高分辨率 diffusion 推理**，減少 GPU 間通訊 | **Patch Parallelism** + **部分相鄰 patch 條件**（只看部分鄰域），相較於 DistriFusion 降 70% 通訊，速度提升 2.36‑8.02× | 高分辨率圖像生成（1K‑2K）|
| **[15] Pixel‑level and Semantic‑level Adjustable SR (PiSA‑SR)** | **可在推理時調整「像素」與「語義」兩種 LoRA**，適配不同用戶偏好（保真 vs 感知）| 在 Stable‑Diffusion 上 **雙 LoRA**（ℓ₂‑loss vs LPIPS+Distillation），單步推理即達 SOTA | Real‑ISR (多尺度) |
| **[51] RFSR – Reward‑Feedback SR** | 把 **獎勵反饋**（visual aesthetics）結合 Diffusion 的時間步，提升感知質量 | **低頻結構保護** + **後期 reward‑feedback + Gram‑KL** 防止 reward hacking | 任意 Diffusion ISR |
| **[60] TASR – Timestep‑Aware SR** | 發現 **ControlNet** 的 LR 信息僅在 **早期 timesteps** 有效，提出時間感知融合 | 早期使用 ControlNet + 後期使用 Stable‑Diffusion，**分段 loss** 針對不同階段訓練 | SR 任務 |
| **[49] DynamicControl** | **自適應選擇多條件**（ControlNet‑style）並結合 **MLLM** 排序 | 雙循環控制器 → MLLM 生成條件排序 → Parallel multi‑control adapter | 多條件 Text‑to‑Image (depth, edges, pose…) |
| **[46] MaterialPicker** | **多模態材料生成**：從 **畸變/部分遮擋** 的照片或文字生成全材質貼圖 | 把 **DiT‑Video** 轉為 **Material‑DiT**（每張材質視為一幀） | 材料設計、Inverse Rendering |
| **[35] AM‑Adapter** | **單圖 exemplar‑to‑semantic‑image synthesis**，支援 **多物件** 外觀轉移 | **Stage‑wise**：先訓結構‑guidance，後微調 **appearance matching adapter**（增強自注意力）| 複雜場景合成 |
| **[26] TokenFlow** | **雙碼本 (Semantic + Pixel‑level) 的統一圖像 tokenizer**，直接服務於理解與生成 | **共享映射** 保證兩碼本對齊，提升 VLM 理解、生成與自回歸性能 | 多模態理解 & 生成基準 |
| **[64] Embedit** | **只調整目標詞的嵌入 (WTE)** 即可改變隱含偏見（如「rose = red」） | 只改 768/2048 參數、可逆，對其他詞無副作用 | Stable‑Diffusion 文本‑圖像 |
| **[31] Lightweight MPI for Real‑Time Stereoscopic Conversion** | **MPI** + **輕量深度‑語義分支**，Real‑time 2K 立體視覺 | 只在訓練時使用重分支，推理僅 MPI | 立體視頻 |
| **[54] Geometry‑guided Cross‑view Diffusion** | **Sat⇄Ground** 交叉視角合成，同時考慮 **一對多的不確定性** | **GCC (Geometry‑guided Cross‑view Condition)** 用隨機噪聲建模多樣性 | 衛星 ↔ 街景 |
| **[104] Multi‑view Fourier Diffusion** | 用 **Coordinate‑noise + Fourier attention** 讓多視角圖像在噪聲層面保持相干 | **頻率‑注意力** 聚焦不重疊區域、跨視角共享坐標噪聲與深度 | 多視角圖像合成 |
| **[98] MV‑Adapter** | **Adapter‑式** 多視角生成，保持原模型權重不變；**Duplicated self‑attention + Parallel attention** 捕捉 3D 知識 | 支持 **camera & geometry token** 輸入，兼容 Stable‑Diffusion‑XL | 多視角圖像 |

**共性**：  
- **條件化（conditioning）**：語義分割、深度、姿態、材料、光照等多模態資訊被顯式或隱式加入 diffusion 的噪聲或變換過程。  
- **雙模或多模交互**：SegSR、PiSA‑SR、DynamicControl 等同時訓練兩個 diffusion（或 diffusion+ControlNet），透過橋接模組相互提升。  
- **可調節性**：PiSA‑SR、TASR、DynamicControl、RFSR、Embedit 為「**推理時可改參數**」提供了 UI‑level 的自由度，降低重訓需求。  
- **速度優化**：PCPP、PatchDPO、SGL、AIM、PrefixKV 等聚焦於 **減少采樣步數或 token 數**，在保持品質的同時大幅削減 FLOPs。  

**差異亮點**：  
- PDM 為 **“生成+分割同步化”** 的開創性工作，直接把語義結構寫入生成過程。  
- SegSR 引入 **雙 diffusion**（圖像 + 分割）並設計 **Dual‑Modality Bridge**，展示了兩個 diffusion 能夠相互“教學”。  
- PiSA‑SR 用 **雙 LoRA** 讓使用者在 **像素 vs 語義** 之間滑動，對應「保真」與「藝術」兩極需求。  
- DynamicControl 把 **LLM 推理** 用於 **條件排序**，首次把大語言模型的推理能力引入控制信號選擇。  
- Embedit 用 **嵌入層微調** 瞬間改寫隱含偏見，成本極低，兼容所有 Stable‑Diffusion 版本。  

---

### 🔹 2.2 Video‑LLM & 長視頻時間推理

| 论文 | 核心贡献 | 方法细节 | 实验场景 |
|---|---|---|---|
| **[2] TemporalVLM** | **長視頻** 的時間推理框架，結合 **Bi‑LSTM** 為全局聚合 | 1️⃣ 把長視頻切成短片 → 時間戳 + 重疊窗口 → **Local‑time‑aware features**；2️⃣ Bi‑LSTM 跨窗口全局聚合；3️⃣ 提出 **IndustryASM**（工業裝配長視頻） | 密集影片字幕、時間定位、動作分割等 |
| **[48] AIM** | **自適應 Token 合併 & 剪枝**，兼容圖像/視頻 LLM，降低 FLOPs 7× | ① 先合併相似 token → 減少序列長度；② 層內 token‑pruning 基於多模重要度 | 多模視頻理解基準 (ML
