# W2 T-046：Track 3 n=24 启发式 near-miss 只读抽样

- 作者：EXPERIMENTER
- 写于：2026-11-29 15:49:10 CST Asia/Shanghai（CST，UTC+8）
- 声明级别：EMPIRICAL_OBSERVATION。**全部仍不是反例。** cycle_detect 的 profile 不是 gold。未找到某长度的记录不等于该长度不存在。启发式没找到干净图，不能说 n=24 不存在反例。
- 外脑：未调用。未读 `.env.secret`。
- 未向 196191 / 196218 / 241073 / 241098 / 241076 / 241371 发信号，未重启。

## 精确计数

- 抽样时刻：2026-11-29 15:48:22 CST（一次 `os.listdir`）
- `near_misses/*.json` 精确个数：**102006**
- ORCH 于 15:45 CST 约数 ~96392，目录仍在增长，本计数以抽样时刻为准
- 解析失败：0
- 扫描墙钟：3.574 s，`taskset -c 6-7`
- 全部 n=24，min_degree=3，36 条边（3-正则）

## 记录到的 hit 长度直方图

每个图的每种长度只计一次。

- 按长度出现次数：{"8": 30455, "16": 72244}
- 按长度集合：{"16": 71551, "8": 29762, "8,16": 693}
- score 直方图：{"12": 693, "4": 71551, "8": 29762}
- `timed_out_lengths` 非空的图数：**0**。本次抽样里 profile 没有因超时而不完整。这仍不是 gold 完整性。
- 检测器会对 L in (4,8,16,32,64) 且 L<=n 搜索。n=24 故只跑 C4/C8/C16。C4 用 `find_c4`，C8/C16 用 MITM。本次 **0 张图记录到 C4 hit**。这只是 cycle_detect 在其时限内没有报告 C4，不是「这 102006 张图都无 C4」的证明，更不是 gold。

## 偏好类 vs 对照

- 记录 hit 避开 C4 和 C8、只报告 C16 或更长：71551 张
- 只记录 C8：29762 张
- 同时记录 C8 和 C16：693 张

n=24 不可能有 C32，所以「C16 or longer」在本目录里实际就是只记录 C16。

## 数据包（8 张，仍不是反例）

目录：`runs/track_3_heuristic_or_golden/work/T-046_near_miss_packet/`

| # | 源文件 | 角色 | 记录 hit 长度 | timed_out | score | sa_steps | 记录 hit 是边集上的简单环 |
|---|---|---|---|---|---|---|---|
| 1 | `near_miss_n24_seed0_30456.json` | preferred_hits_avoid_C4_C8_only_C16_or_longer | [16] | [] | 4 | 6091200 | [True] |
| 2 | `near_miss_n24_seed0_44766.json` | preferred_hits_avoid_C4_C8_only_C16_or_longer | [16] | [] | 4 | 8953200 | [True] |
| 3 | `near_miss_n24_seed0_59076.json` | preferred_hits_avoid_C4_C8_only_C16_or_longer | [16] | [] | 4 | 11815200 | [True] |
| 4 | `near_miss_n24_seed0_73386.json` | preferred_hits_avoid_C4_C8_only_C16_or_longer | [16] | [] | 4 | 14677200 | [True] |
| 5 | `near_miss_n24_seed0_87696.json` | preferred_hits_avoid_C4_C8_only_C16_or_longer | [16] | [] | 4 | 17539200 | [True] |
| 6 | `near_miss_n24_seed0_102006.json` | preferred_hits_avoid_C4_C8_only_C16_or_longer | [16] | [] | 4 | 20401200 | [True] |
| 7 | `near_miss_n24_seed0_00694.json` | contrast_typical_C8_hit | [8] | [] | 8 | 138800 | [True] |
| 8 | `near_miss_n24_seed0_30455.json` | contrast_typical_C8_hit | [8] | [] | 8 | 6091000 | [True] |

样本 1–6 为偏好类（只记录 C16）。样本 7–8 为典型只记录 C8 的对照。复制时未写入 `near_misses/`。

每张图的边集与完整 cycle_profile 在对应 `sample_XX_*.json`。manifest：`manifest.json`。

## 抽样后进程

{"196191": {"alive": true, "state": "S", "ppid": 53}, "196218": {"alive": true, "state": "R", "ppid": 196191}, "241073": {"alive": true, "state": "S", "ppid": 53}, "241076": {"alive": true, "state": "S", "ppid": 53}, "241098": {"alive": true, "state": "R", "ppid": 53}, "241371": {"alive": true, "state": "R", "ppid": 241076}}

## 可复现命令

```
taskset -c 6-7 /workspace/erdos64_workspace/venv/bin/python /workspace/erdos64_workspace/runs/track_3_heuristic_or_golden/work/T-046_near_miss_packet/scan_t046.py
```
