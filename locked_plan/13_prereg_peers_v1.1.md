# 预注册 v1.1（锁定）— PEERS 004395：逐词 EEG 与后续自由回忆

状态：**v1.1（锁定；纠正 v1.0 的 PSD 参数占位笔误，仍未看 EEG 结果）**；2026-12-27。主数据：PEERS ds004395；复现：ds004706 ReadOnly；辅助：ds006801。

## 1. 问题
在健康成人词表学习中，一个词呈现时（0–1.5 s）的 EEG 频谱，能否预测该词随后在同一词表后的自由回忆中被正确复述？

## 2. 先验与假设
2026 预印本 Falkenburg, Broitman & Kahana 报告：在大量编码事件中，后来被回忆的词有 theta 增强、alpha 抑制；该效应在较差学习者中更明显（仅读到摘要，具体窗口/通道待取全文后再锁定）。
- **H1a（theta）**：随后被正确回忆的词，词呈现后 theta（4–8 Hz）功率高于未被回忆的词。
- **H1b（alpha）**：随后被正确回忆的词，词呈现后 alpha（8–13 Hz）功率低于未被回忆的词。
- 次要：3–5 Hz 低 theta、gamma、不同时间窗、序列位置；不做主要确认结论。

## 3. 数据与样本（预注册前需再核实）
- 数据：OpenNeuro ds004395（PEERS），CC0；主分析只用 **ltpFR** 的 `task-ltpFR` session。每个受试取第一个合格 session 作为主样本（不同 session 的非独立性问题留作次级分析）。
- 主分析尚未统计总纳入人数；看到 EEG 前只做 metadata/events 检查。已抽查 sub-LTP063/ses-0：16 个列表×16 词，正确回忆 109/256（42.6%），3 个入侵词。
- 标签：对每条 `WORD`（按 trial 分组），若同一 trial 的 `REC_WORD` 中有同名 item → 正确回忆=1；否则 0。跨词表入侵不算正确回忆。重复词/重复回忆、缺失 onset 或缺失 EEG 的 trial 按预定规则排除。
- 被试排除：无 EEG、无有效事件、EEG 质量不过关、全部回忆或全未回忆的异常 session。不因结果方向逐人删除。

## 4. 预处理（EEG 数据尚未查看；v1.0 锁定前确认 MNE 实现）
- 读取 125 个 EEG 通道 + EOG；重参考：全 EEG 平均（原参考 Cz）；带通 0.5–30 Hz（6 dB，零相位）；60 Hz notch；降采样 250 Hz。
- 以 WORD 的 onset 切段：-0.5 至 +1.5 s；基线 -0.2 至 0 s；log power 相对基线。
- 伪迹：逐 epoch 峰峰值 >150 µV 的通道标坏；>20% 坏通道的 epoch 丢弃；坏通道按 epoch 用相邻好通道插值。若需 ICA，只离线检查眼动成分，规则在看结果前写死。

## 5. 主统计检验
- 主特征：trial-level 的 4–8 Hz theta、8–13 Hz alpha 的全 EEG 通道平均 log-power（0–1.5 s，基线校正）。
- 每个受试内，对每个 trial 的 log-power 计算“回忆 vs 未回忆”的标准化均值差（Hedges g，或标准化 logistic 系数）；对 30+ 个受试的成对效应做单侧 t/ Wilcoxon，并报告 95% CI。θ 的零=0，α 的零=0。
- 对 theta 与 alpha 各设单侧 α=0.025（两检验 Bonferroni，总 α=0.05）。只报不显著就如实停，不换特征救。
- 同时拟合 `recalled ~ theta_z + alpha_z + serial_position_z + (1|subject)` 的 logistic 混合模型；serial position 用 1–16 线性、二次项；报告系数、CI、p。

## 6. 排除/敏感性（次要，不作主要宣称）
- 排除 primacy/recency（序列位置 1–2 和 15–16）；按总回忆率/年龄/性别分层；用 3–5 Hz 低 theta；用后一半 session 或不同 session；被试平均 beta。
- 多重比较：探索性结果用 FDR；所有分析次数和 N 写入报告。
- 004706 `NiclsCourierReadOnly` 作预注册的独立概念复现；**排除 ClosedLoop**（刺激污染）。其具体 outcome/事件匹配在 v1.0 补写。
- 006801 仅作辅助：只有 pre/post 静息态与 group，无公开逐题 quiz 分数；不用于验证 H1。

## 7. 偏差记录 / 锁定
- 本文件是 v0.1 草稿；在看到任何 EEG 数值前 → 补全预注册细节 → 定稿 v1.0 → 记 SHA256 并提交 git。此后所有改动进 deviations log。
- 已看过：仅 events/behaviour 计数（WORD/REC_WORD）、channels/eeg.json 元数据；未看 EEG 数值、未看频谱。
- 作者无利益冲突；不使用公司资金；无预注册资金。

## 8. 参考文献
- Falkenburg B, Broitman A, Kahana MJ. Spectral Correlates of Encoding Distinguish Good from Poor Learners. bioRxiv 2026. DOI 10.64898/2026.07.29.741612.
- Kahana MJ et al. PEERS dataset. OpenNeuro ds004395.


## 9. v0.2 修订（轮2；只看 events/元数据，未看 EEG）

- 可行性：ltpFR 237 人；同时存在 events+EDF 的 session 231 人（229 人最早为 ses-0，2 人 ses-1）；6 人（LTP334–339）无匹配 EDF。
- 把主样本定义锁定为：**每名受试最早一个同时存在 events 和 EDF 的 ltpFR session**。
- 在查看任何 EEG 前新增行为可行性门槛：该 session 需至少 30 个 recalled 且 30 个 not-recalled。排除 sub-LTP331（244/256 recalled=95.3%，只有 12 个未回忆）→ **230 人、58,816 个 WORD、30,910 正确回忆（52.55%）**。v0.1 原只写了“全部回忆/全部未回忆”异常；此门槛是看 label 后的 pre-EEG 修订，需在最终 v1.0 保留说明。
- 230 人中 sub-LTP255 只有 12 lists/192 words；其余 16 lists/256 words。
- 全 237 份 events：WORD item_name 缺失 0；同 trial 重复 WORD 0；重复 REC_WORD 1216 条（按“至少一次”计）；入侵词 1305 个不计入正确回忆。
- 仍未见 EEG 数值，未做任何 EEG–回忆统计。

## 10. v1.0 锁定（轮4，2026-12-27；看 EEG outcome 前）

**主样本**：`data_peers/sample_primary_230.tsv`（230 人，58,816 WORD，30,910 seen recalled；52.55%）。没有 outcome-dependent 选择。

**预处理（每受试最早一个有 events+EDF 的 ltpFR session）**
- 用 channels.tsv 设 4 个 EOG（E8,E25,E126,E127）；EDF 末道 E129↔channels.tsv 的 Cz，按位置同义后 drop Cz（在线参考，方差0）；其余 124 EEG。
- 0.5–30 Hz 零相位滤波；resample 250 Hz；对 124 EEG 做 common average reference。
- Epoch: WORD onset −0.5…+1.5 s；baseline −0.2…0 s；trials 只用 WORD（每词一次）。
- 用未滤波前?否：用滤波后 epoch。通道坏：epoch peak-to-peak>150µV 的 trial 比例 >50% → 该通道 bad；bad 通道不参与平均值/不插值。若 bad 通道>20% → 整被试排除。
- 剩余通道中，若某 epoch >20% 通道 peak-to-peak>150µV → 丢该 epoch。若一名被试 >50% epoch 被丢 → 整被试排除（敏感性包含这些被试）。只看 outcome 前完成这些规则。
- 不强制 ICA；若某被试排除率异常，只记录，不改规则。

**Features（primary）**
- 对 0–1.5 s 的每个 trial，在 good EEG 通道取 Hann-window Welch PSD（nperseg=256, noverlap=128, nfft=512, detrend=constant, density scaling）；θ=4–8、α=8–13 Hz 取频带内 PSD 的平均后 log10；用 −0.2–0 s 的基线（nperseg=50, noverlap=25, nfft=512）同频段 log10 相减。
- 先在同一被试内 z 标准化 features（仅描述性；test effect不依赖）。
- Per-subject effect Dθ = (mean recalled − mean not)/pooled SD of trial-level θ；Dα同理。H1a: Dθ>0；H1b: Dα<0。One-sided one-sample t-test on 230 D values；α=.025 each (Bonferroni over two primary bands). 报告均值、95% CI、Cohen dz、n。

**Secondary / replication**
- logistic mixed: recall ~ θz + αz + serial_position + (1|subject) 作为次要。
- 3–5Hz low theta，gamma 30–50Hz（若采样/滤波允许）、prestim (−0.2–0s)、不同时间窗、按序列位置、按受试回忆率分层、不同 session（之后）。
- ds004706 ReadOnly：概念复制，不与主数据合并；ClosedLoop 不用；细节在下轮锁定。
- ds006801：仅辅助 pre/post rest group，不是主假设。
**停止**：若 H1a/H1b 不显著，写阴性，不做散弹枪；不把 exploratory 当 primary。

**已知的偏离/澄清**：v0.1 写插值；v1.0 因无坐标/避免插值依赖改“bad 通道排除”。一切在看到 outcome 前改。此前已看：events/标签、raw SD、滤波后 epoch PTP 的 QC（全部不按回忆标签分组）。

- v1.0 SHA256: 7eecab5d49c159aed58a9aa85da7331df870040105275c769e921e11e0bc3f88
- sample file SHA256: b25f5a0306a788d0e471f649fe83ed97adc1cd4727aa22b64ec9aa097e666e0f


## 11. v1.1 纠错（仍在 EEG 结果前）
- v1.0 的特征参数含 `nperseg=375?` 占位笔误，v1.1 已明确为主窗口 nperseg=256/noverlap=128/nfft=512，基线 nperseg=50/noverlap=25/nfft=512。未看任何结果对比，仅修参数；哈希见 .sha256。
