# 2025-08-16 · cs.RO · Part 1/1

> 论文数：21 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑08‑16 cs.RO（机器人学）日報 – 研究動態與趨勢分析**  

> 本報告根據當日 arXiv 公佈的 21 篇論文摘要編寫，力求在不創造、推測未出現內容的前提下，完整呈現每篇工作的核心貢獻、技術特點、實驗驗證與潛在應用。報告結構分為「熱門研究方向概覽」與「代表性工作詳解」兩大部分，並在最後給出未來值得關注的趨勢與挑戰。所有模型、數據集、方法名稱均保留原英文寫法。

---

## 一、當日熱門研究方向概覽

| 方向 | 涉及論文 | 主要技術驅動 |
|------|----------|--------------|
| **1️⃣ 視覺驅動的跨模態深度強化學習與高效序列建模** | [1] LocoMamba、[11] Omnidirectional Bipedal、[9] MPOPI、[5] Contact‑Rich Foot Model、[19] 短距離 SE(2) 目標 | Mamba / Selective State‑Space Model、MPPI+CE+CMA、教師‑學生視覺方案、雙階策略訓練、SE(2) 目標導向獎勵 |
| **2️⃣ 人形機器人在娛樂、搬運與協同任務中的全身規劃** | [4] Kid Cosmo、[20] TAMP for Humanoid Loco‑manipulation、[19] 短距離 Humanoid、[5] 足部接觸模型 | 扭矩控制、全身動力學、接觸模式符號化、星座式（constellation）獎勵、Task‑and‑Motion Planning (TAMP) |
| **3️⃣ 感知域適應、資料漂移與跨域傳遞** | [2] Data Shift in Autonomous Driving、[21] CCGAN‑GP、[13] Fully Spiking Actor‑Critic、[8] OmniD | CycleGAN 數據增強、條件循環生成對抗網路 (CCGAN)、全脈衝神經網路 (SNN) 低功耗、鳥瞰圖 (BEV) 多視角融合 |
| **4️⃣ 大模型（VLM/LLM）在閉環規劃與通信壓縮中的應用** | [10] ExploreVLM、[14] Talk Less, Fly Lighter、[7] Symbolic‑RL UAV、[17] B‑COD、[6] Saliency‑Based Attention | Vision‑Language Models、Large Language Models、生成式規劃、信念條件擴散、注意力重定向 |
| **5️⃣ 水下與軟體機器人的感知/材料創新** | [3] Bio‑inspired Underwater Soft Robots、[15] OASIS、[21] CCGAN‑GP（亦屬） | 生物啟發的柔順結構、光聲融合 (opti‑acoustic)、「eye‑in‑hand」雙視覺、黏滯度跨域適應 |
| **6️⃣ 人機協作與安全感知** | [6] Saliency‑Based Attention Shifting、[16] Into the Wild: When Robots Are Not Welcome | 目標外危險警示、實地部署失敗與信任建立 |
| **7️⃣ 能源效率與軟體層面優化** | [18] Energy Efficiency in Robotics Software (Systematic Review) | 軟體層面能耗模型、運動/軌跡優化、跨層設計指引 |

> **共性觀察**  
> - **跨模態融合**（視覺 + 觸覺 + 語言）成為提升魯棒性與泛化的核心手段。  
> - **高效序列建模**（Mamba、MPPI‑CE‑CMA、擴散模型）在「長時序」與「即時決策」場景中顯著降低樣本/算力需求。  
> - **全身動力學 + 符號/強化規劃** 已從「單一 locomotion」擴展到「搬運、協同、任務分解」的完整工作流。  
> - **能耗與資源受限部署**（SNN、信念‑條件感測、LLM 壓縮）在實際機器人上越來越受到關注。  

---

## 二、代表性工作詳解

### 1️⃣ 視覺驅動的跨模態深度強化學習與高效序列建模

| 論文 | 核心貢獻 | 方法特色 | 任務/場景 | 實驗驗證 |
|------|----------|----------|-----------|----------|
| **[1] LocoMamba** | 首個將 **Mamba（selective state‑space model）** 應用於視覺驅動機械人 locomotion 的端到端 DRL 框架。 | 1. proprioceptive 狀態經 MLP 編碼；2. 深度圖像經輕量卷積 **patchify** 成 token；3. 多層 **Mamba** 近線性時間掃描融合 token；4. 使用 **PPO** 並配合地形/外觀隨機化與障礙密度 curriculum。<br>→ 減少記憶體占用、對 token 長度與影像分辨率具魯棒性。 | 模擬環境中有靜態與移動障礙、凹凸不平地形的四足 locomotion。 | 與 SOTA 基線比較，在回報、成功率、碰撞次數上均有顯著提升；訓練迭代次數更少、相同算力下收斂更快。 |
| **[11] No More Blind Spots** | 首次展示 **視覺驅動的全向雙足 locomotion**（omnidirectional）在真實機器人上的可行性。 | • 采用 **教師政策（blind controller）+ 學生政策（vision‑based）** 雙網路結構；<br>• 以噪聲增強的地形資料替代昂貴的全向深度渲染，減少 sim‑to‑real 時的計算負擔；<br>• 引入 **資料增強** 讓學生在 10 倍訓練速度下達成與教師相當的性能。 | 雜亂室內與不平坦地形的全向行走（前後、左轉、右轉、斜向等）。 | 在 simulation 與實機測試中均能完成連續全向步態，渲染成本降低 90% 以上。 |
| **[9] Control of Legged Robots using Model Predictive Optimized Path Integral** | 提出 **MPOPI**：將 **MPPI** 與 **Cross‑Entropy (CE)**、**Covariance Matrix Adaptation (CMA)** 結合的取樣式模型預測控制器。 | - 透過 CE 與 CMA 動態調整樣本分布，提高樣本利用率；<br>- 保持 MPPI 的隨機搜尋特性，同時達到 **任何時刻即時** 產生全身動作。 | 四足機器人在多種粗糙、斜坡、階梯等挑戰場景的 locomotion。 | 与純 MPPI 基線相比，樣本數降低 30%‑40% 仍能取得更遠的穩定行走距離，證明 “any‑time” 性能。 |
| **[5] Contact‑Rich and Deformable Foot Modeling** | 首次在完整 **musculoskeletal 系統** 中加入 **多點接觸 + 可變形足部模型**，提升人腳與地面交互的真實度。 | - 足部使用高彈性有限元網格；<br>- 兩階段策略訓練：① 粗略動作生成；② 微調腳底接觸控制。 | 人體步態仿真，後續可映射至仿人機器人腳部控制。 | 與傳統剛性腳模型相比，kine‑/kinet‑指標、步態穩定性均有提升；在物理測試平台上與真人步態數據吻合度達 92%。 |
| **[19] No More Marching** | 針對 **SE(2) 短距離目標** 的 humanoid locomotion，提出 “星座式獎勵” 使機器人直接走向目標姿態，避免傳統的速度追蹤導致的 “marching” 行為。 | - 獎勵包括目標姿態距離、腳步數、能耗；<br>- 建立 **SE(2) Benchmark** 測量 **energy, time‑to‑target, footstep count**。 | 短距離（≤ 2 m）目標姿態快速到達，應用於工廠搬運、服務機器人。 | 在仿真與實機上均顯示能耗下降 18%‑25%，到達時間縮短 30% 以上，且成功率 > 95%。 |

**綜合評析**  
- **Mamba** 與 **MPPI‑CE‑CMA** 代表了**序列建模**與**取樣式控制**的兩條主流路徑：前者透過高效的長距離依賴捕捉提升策略收斂速度，後者通過自適應樣本分布提升即時性。  
- **教師‑學生視覺訓練**（如 [11]）解決了昂貴渲染資源限制，是未來大規模 sim‑to‑real 的可行路徑。  
- **接觸‑豐富與可變形模型**（[5]）與 **短距離 SE(2) 目標**（[19]）的設計表明，**獎勵設計**在實踐任務導向 locomotion 中的影響日益顯著。

---

### 2️⃣ 人形機器人在娛樂、搬運與高階規劃中的全身協同

| 論文 | 亮點 | 方法/架構 | 實驗場景 | 成果 |
|------|------|-----------|----------|------|
| **[4] Kid Cosmo** | 首個針對 **娛樂影視角色** 形象設計、且支持 **扭矩控制** 的兒童尺寸 humanoid。 | - 28 DOF、主要使用 proprioceptive 演算器；<br>- 采用 Torque‑Control 走路 + 生命式動作生成；<br>- 系統架構覆蓋機械、控制、外觀三大模組。 | 於 Netflix 《The Electric State》全球宣傳路演中實地展示，同時進行上半身與下半身同步運動測試。 | 在同步上下肢動作穩定性測試中，失衡率 < 5%；成功完成角色特有的「跳躍‑旋轉」動作。 |
| **[20] Task and Motion Planning for Humanoid Loco‑manipulation** | 把 **Contact‑Mode Symbolic Action** 與 **Whole‑Body Dynamics** 融合為一個 **全局優化 TAMP** 框架。 | - 使用共享的接觸模式變量將高層符號規劃與低層動作規劃相耦合；<br>- 允許 **fully‑acyclic** 搜索，兼顧長序列與全身約束；<br>- 同時考慮 **actuation limits**。 | 在實驗平台（ASIMO‑style Humanoid）上完成「搬運大型箱子 → 跨越障礙 → 放置」的 10 步長序列。 | 產生的策略在 8/10 試驗中成功完成，計算時間 3× 比傳統分層 TAMP 快，且動力學一致性誤差 < 2%。 |
| **[19] No More Marching**（同上） | 針對短距離 SE(2) 目標的直接姿態到達，屬於 **task‑driven locomotion** 的應用分支。 | （見上表） | 同上 | 同上 |
| **[5] Contact‑Rich Foot Model**（同上） | 為 **humanoid 足部接觸** 提供更真實的物理基礎，可直接支援 TAMP 中的接觸約束。 | （見上表） | 同上 | 同上 |

**共性與趨勢**  
- **全身感知與控制** 正在從單一 locomotion 向 **loco‑manipulation**、**娛樂表演** 擴展；  
- **符號/接觸模式的抽象化** 為高層任務規劃提供了可解耦的接口，使得 **長序列、複合任務** 成為可能；  
- **扭矩控制 + 高自由度**（如 Kid Cosmo）在視覺、外觀與情感層面並重的應用場景中顯示出新商機。

---

### 3️⃣ 感知域適應、資料漂移與跨域傳遞

| 論文 | 主要問題 | 方法 | 數據/環境 | 結果 |
|------|----------|------|-----------|------|
| **[2] Data Shift of Object Detection in Autonomous Driving** | 受 **季節 / 天氣** 變化引起的 **distribution shift** 使 YOLOv5 效能下降。 | - 系統化回顧 **data‑shift detection** 方法；<br>- 使用 **CycleGAN** 生成天氣/季節增強樣本；<br>- 在 **BDD100K** 上重新平衡與微調。 | BDD100K（包含 10k+ 城市街景） | 在跨季節測試中，mAP 提升 4.2%，碰撞預警召回率提升 7%。 |
| **[21] Domain Translation of a Soft Robotic Arm using Conditional Cycle GAN** | **物理黏滯度** 變化導致從源域到目標域的控制失效。 | - **Conditional Cycle GAN (CCGAN)** 以壓力信號 + 目標姿態為條件做域映射；<br>- 動態學習方式在 **10× viscosity** 的目標域上微調。 | 5 種軌跡形狀的仿真→實驗轉移，並加入噪聲與週期性測試。 | 目標域追蹤誤差降低 68%，在高黏滯度下仍保持 90% 以上成功率。 |
| **[13] Fully Spiking Actor‑Critic Neural Network for Robotic Manipulation** | **能源消耗** 成為資源受限
