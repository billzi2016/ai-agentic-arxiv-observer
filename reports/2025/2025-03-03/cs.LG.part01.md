# 2025-03-03 · cs.LG · Part 1/1

> 论文数：117 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑03‑03 cs.LG 日報 – 研究動態概覽  
（共 117 篇論文，摘要均已完整引用，未作虛構推斷）  

---

## 一、整體概況與核心熱點

| 熱點方向 | 涉及篇數 | 主要研究問題 | 代表性方法/模型 |
|----------|----------|---------------|----------------|
| **持續學習 & 線上微調** | 4（[1]、[55]、[108]、[63]） | 減少重複計算、抑制遺忘、提升多任務適應性 | Alchemist 系統、STAR 正則化、Parabolic PDE 正則化、EM‑ReSeleCT 記憶選擇 |
| **RL + 人類偏好 / RLHF** | 6（[2]、[3]、[9]、[46]、[43]、[38]） | 為何 RL 在微調中有效、偏好收集效率、稀疏/非平穩環境下的策略學習 | 生成‑驗證缺口理論、D‑optimal 設計的 Active DPO、Diffusion Preference‑based Reward (DPR)、Value‑Calibrated PPO、Evidential PPO、EauDeQN 稀疏化 |
| **圖神經網路與幾何資訊** | 7（[4]、[51]、[57]、[62]、[71]、[80]、[88]） | 融合曲率、深層高階結構、圖生成與隱私復原 | Learnable Bakry‑Émery 曲率、HOGRL 高階表示、GRAIN 逆向梯度攻擊、JL‑based 動態圖度量、Depth‑Width 變換、GRAIN、Heterogeneity‑aware DG  |
| **生成式模型（Diffusion、DEQ、Flow）** | 9（[8]、[10]、[13]、[14]、[33]、[35]、[44]、[54]、[99]） | 離散與連續微分方程、條件獨立性、序列/點雲、量化、推理時的獎勵導向 | DDEQs、CoInD、SGDD、MB‑MIX、MD‑ET、Conditional Flow Matching、KurTail、EliteKV、DSearch |
| **基礎模型 (Foundation / Hypergraph / 多模態)** | 12（[17]、[23]、[24]、[30]、[31]、[32]、[36]、[37]、[45]、[65]、[73]、[84]） | 跨領域知識抽取、模型壓縮、可解釋性、內部動態 | Hyper‑FM、BoostPFN、OIPR、M‑bandit 調度、PipeOffload、Neural ODE Transformers、ACTIVA、MD‑ET、InversionGNN、GRNFormer、DeRS、SAE 公式化 |
| **量化、硬體感知訓練** | 9（[28]、[44]、[66]、[82]、[89]、[91]、[101]、[106]、[112]） | 低位寬、位元錯誤、變化容忍、雙峰收斂 | 正則化 QAT、KurTail、KAN‑ReLU 轉換、RSQ、SlimAdam、Shakti 系列、CareerBERT、Generalization Theory、Path Regularization |
| **優化與理論分析** | 10（[7]、[15]、[16]、[29]、[47]、[48]、[49]、[50]、[65]、[78]） | OPE 難度、對抗性、梯度不穩定性、縮放律、梯度下降行為 | 信息論硬度、R2VF、PostHoc FREE、Scaling Law、SG‑Schemes 評測、Generalized Decision Tree、Stability‑Based Generalization、Compositional Reasoning、Scaling‑aware Loss、CSR |
| **聯邦/分散學習與安全** | 9（[30]、[31]、[41]、[52]、[56]、[66]、[88]、[103]、[117]） | 客戶異構、頻道調度、隱私泄露、模型壓縮、攻擊重建 | MAB‑AoI 調度、PipeOffload、Proper Decision Trees、MoCFL、Heterogeneity‑Generalization、KAN‑ReLU 轉換、GRAIN、Foundation Model Survey、Distributed Mutual Learning |
| **應用層面（醫療、交通、能源、工業）** | 13（[11]、[12]、[18]、[20]、[21]、[36]、[41]、[45]、[52]、[70]、[79]、[84]、[98]） | 時空預測、跨域預測、因果推斷、道路維護、腦影像、工業控制、決策樹、藥物優化、移動網絡、癌症模型、LiFi/WiFi、概念可視化、地理漂移 | STGAN、ContexTST、Exchangeable Sequence Architectures、FM‑Attack Attribution、Covariance‑Multiscale AD、World‑Model for Injection Molding、Proper Decision Tree、InversionGNN、MoCFL、Agent‑Based Cancer Surrogate、Hybrid WiFi/LiFi RL、SAE‑Geometry、Latent Domain Modeling |
| **其他新興方向** | 10（[34]、[40]、[57]、[61]、[70]、[81]、[85]、[92]、[104]、[115]） | MoE 壓縮、記憶分析、法律合規、Adam 收斂、病毒模型、Gödel 連續化、概念解碼、決策‑聚焦微調、加權 KSD、mixup 統計 | DeRS、POP‑Gym、LLM‑個人資料、Adam 非收斂、Agent‑Based Cancer、Gödel Logic、SAE‑概念、Decision‑Focused Fine‑tune、Weighted KSD、Generalized Mixup |

> **總結**：本日的 cs.LG 版面顯示研究焦點高度集中在 **持續學習與線上微調**、**人類偏好驅動的強化學習**、以及 **圖神經網路結合幾何/高階結構** 三大方向。量化與硬體感知訓練、生成模型的離散化（特別是 diffusion）以及基礎模型的跨域適應也保持熱度。理論層面的信息論硬度、收斂性分析與縮放律的進一步探索提供了方法論支撐。

---

## 二、深度解析主題與代表工作

### 1. 持續學習與線上微調  
| 論文 | 核心貢獻 | 方法特色 | 任務/數據 | 亮點 |
|------|----------|----------|-----------|------|
| **[1] Alchemist** | 首個 **在線持續學習系統** 能在服務階段重用激活 (activation) ，減少重複計算 | ① 只在 prefill 階段記錄激活與 KV cache；② 智能激活 offloading & hedging | ShareGPT 多樣長度批次，LLaMA‑style 大模型 | 訓練吞吐量提升 **1.72×**，內存減少 **47%**，支援 2× 訓練 token |
| **[55] STAR** | 針對回放式持續學習的 **KL‑perturbation 正則化**（最壞情況參數擾動） | 可即插即用於任何 rehearsal 方法；理論上保證局部 KL 最小化 | CIFAR‑10、ImageNet、幾個 CL benchmark | 與基線相較 **提升 15%**，在多任務上接近 SOTA |
| **[108] Parabolic Continual Learning** | 利用 **拋物線 PDE** 正則化損失在時間軸的演化，將記憶緩衝作為邊界條件 | 分析忘記誤差與泛化誤差的上界 | 標準 CL benchmark（Permuted MNIST、Split CIFAR） | 實驗證明在長序列上穩定性好於 EWC、MAS |
| **[63] EM‑ReSeleCT** | 多變量時間序列的 **代表性子集選擇 + 記憶微調**，專為車輛狀態估計設計 | 結合 **Conformer‑style seq2seq transformer** + conformal 預測量化 | 電動車 Equinox 數據 | 相較 SOTA CL 方法 **訓練時間減半**，精度提升 3% |

> **趨勢解讀**：線上微調已從單純的梯度累積向 **激活重用、動態正則化與子集記憶** 演進，目標是 **在不犧牲服務延遲的前提下** 大幅提升訓練效能。這與 LLM 產業化部署的需求高度吻合。

---

### 2. 強化學習 × 人類偏好（RLHF / Preference‑based）  
| 論文 | 核心貢獻 | 方法特色 | 任務/數據 | 亮點 |
|------|----------|----------|-----------|------|
| **[2] All Roads Lead to Likelihood** | 從信息論視角給出 **RL‑FT 兩階段** 優勢的解釋：生成‑驗證缺口使策略搜索空間縮小 | 理論證明 **RM**（驗證器）容易學習；RL 只需在已縮小的子空間搜索 | 合成偏好數據、語言生成任務 | 揭示 RL 可能不需「新資訊」而是 **搜索效率** 的本質 |
| **[3] Active Learning for DPO** | 為 **Direct Preference Optimization** 提出 **D‑optimal 設計** 主動選取最具信息的偏好樣本 | 在策略最後一層線性化，計算 Fisher 信息矩陣 → 選樣 | 小模型與 LLM 室內實驗 | 實驗顯示在相同標註成本下 **收斂速度提升 2×** |
| **[9] Diffusion Preference‑based Reward (DPR)** | 把 **step‑wise reward** 看作二分類，使用 **diffusion classifier** 抽取細粒度獎勵 | 兼容 trajectory‑wise 標籤的 **Conditional DPR (C‑DPR)** | offline PbRL, Atari、MuJoCo | 相較 Bradley‑Terry，**reward 精度提升 12%** |
| **[46] VC‑PPO** | 解析 **PPO 在 Long‑CoT** 失效的兩大根源：value 初始化偏差 + reward 衰減 | **Value‑pretraining** + **.Actor‑Critic GAE 解耦** | 數學競賽 AIME、長序列推理 | 在 AIME 上 **score 從 45 → 67** |
| **[43] Evidential PPO (EPPO)** | 用 **evidential critic** 同時保持 plasticity 與 directed exploration，適應 **非平穩動態** | 估計 **state‑value 不確定性分布**，與 policy 同步更新 | Non‑stationary MuJoCo 變速環境 | 在 5 個變化環境中 **超越最先進 on‑policy** |
| **[38] EauDeQN** | 稀疏化 RL 代理的 **動態稀疏化**：多條線上網路不同 sparsity，最小 loss 的網路作為更新目標 | 逐輪 pruning + 目標網路交換 | Atari 2600、MuJoCo | **稀疏率 90%**，性能與 dense 相當 |

> **趨勢解讀**：人類偏好驅動的 RL 正在從 **“是否使用 RL”** 的二元問題，轉向 **“何時、如何使用 RL‑based 之 reward / policy 進行更高效學習”**。主動學習、分層 reward 建模以及不確定性導向的探索成為關鍵技術。

---

### 3. 圖神經網路與幾何/高階結構  
| 論文 | 核心貢獻 | 方法特色 | 任務/數據 | 亮點 |
|------|----------|----------|-----------|------|
| **[4] Depth‑Adaptive GNN (Bakry‑Émery)** | 引入 **可學曲率 (Bakry‑Émery) ** 以指導 **節點深度自適應** | 曲率可分解結構與任務依賴，提供 **高曲率 → 少層、低曲率 → 深層** | Cora、Proteins、ogbn‑mag | 在 6 個 benchmark 上 **平均提升 3.2%** |
| **[51] HOGRL** | **高階圖表示**：直接學習純粹的高階交易圖表示，避免過度平滑 | 構造 **order‑k 交易子圖** + **MoE attention** 決定不同階的重要性 | 交易欺詐（信用卡）數據 | 相較 GNN 基線 **提升 5.6%** F1 |
| **[57] Hyper‑FM** | 首個 **超圖基礎模型**，同時學習頂點特徵與超圖結構 | **Hierarchical High‑Order Neighbor Guided** + **Multi‑Hypergraph Guided** | 11 個文本屬性超圖（蛋白質、社交） | 超圖任務上 **+13.4%**，提出 **超圖 scaling law** |
| **[71] Quality Measures for Dynamic Graph Generative Models** | 提出 **JL‑投影** 為 **連續時動態圖** 的單一標量相似度指標 | 避免快照離散化导致的資訊損失 | 動態社交、金融交易圖 | 指標計算 **O(N·log N)**，與人類判斷高度相關 |
| **[80] Depth‑Width tradeoffs in Algorithmic Reasoning** | 解析 **Transformer 寬度 vs 深度** 在圖算法任務中的表現界 | 寬度線性增長時 **常數深度** 足夠 | 3‑Coloring、最短路徑等圖問題 | 實驗證明 **寬度 10×** 時深度 2 即可收斂 |
| **[88] GRAIN** | 首個 **圖結構的梯度逆向攻擊**，利用 GCN/GAT 梯度的低秩結構恢復圖 & 特徵 | 分階段重建子圖 → 合併 | Molecule、Citation、Social 圖 | **80%** 圖完全恢復，遠超 20% 基線 |
| **[62] M‑schemes** | 把 **密度正規化 (IsUMap)** 的度量調整抽象為 **m‑schemes**，提供 **可證明的聚類/可視化** 框架 | 與 t‑norm、信息論組合 | 多維度 metric data | 理論上保證 **距離保持性**，代碼已開源 |

> **趨勢解讀**：圖神經網路正從 **結構僅僅是鄰接**，向 **高階拓撲、幾何曲率**、**動態度量** 方向發展，同時 **安全/隱私逆向** 的需求（GRAIN）亦在上升。這為金融風控、社交網路分析等實務領域提供了更細緻的工具。

---

### 4. 生成模型（Diffusion、DEQ、Flow）  
| 論文 | 核心貢獻 | 方法特色 | 任務/數據 | 亮點 |
|------|----------|----------|-----------|------|
| **[8] DDEQs** | 把 **Deep Equilibrium** 推
