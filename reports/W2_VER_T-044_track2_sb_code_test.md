# T-044 — Track 2 C4 cut 与 sb_pin_maxdeg_n0 独立代码测试

- 任务：T-044（P1，claim_level_cap = CANDIDATE_RESULT，本回复 claim_level = EMPIRICAL_OBSERVATION）
- 角色：VERIFIER
- 实测窗口：2026-11-29 15:54:34–15:59:49 CST（Asia/Shanghai），n=4 冗余补测与 JSON 更正 16:01:22 CST
- 结论：`verdict=PASS`（代码测试），`lemma_verdict=NONE`，`submitted_bound=False`，`search_pass=False`，**不是 n=16 无损性证明，不是界，不是对正在跑的搜索的自证**

三项分判：

| 主张 | 实测范围 | 分判 |
| --- | --- | --- |
| (1) C4 cut 被违反 iff 简单图有 4-环 | n=4..16 子句集与全部简单 C4 边四元组集合恒等；标记图穷举 n=4..7；n=8..16 抽样+结构对照 | **PASS** |
| (2) CardEnc 度约束等价于 deg(0)≥deg(v) | 编码器 CardEnc 与独立重建 kmtotalizer 相对度数，穷举标记图 n=4,5,6；n=7..16 抽样；互补文字微测试 n=4..7 穷举、n=8..11 抽样 | **PASS** |
| (3) C4-free、δ≥3 的无标号图存在满足 SB+C4 的标号 | n=6,7 标记穷举 + geng；n=8,9,10 无标号穷举（geng 与 A000088 计数一致，再独立滤 δ 与 C4） | n=6,7,8,9 **PASS（空集，真空成立）**；n=10 **PASS（5/5）**；**n=16 = INCONCLUSIVE，不是证明** |

## 1. 范围与红线

按信封 `inbox/VERIFIER_T-044.json`（sha256 `bd49e81686b8fb96ae2d05a9ca87d79e7d7ca865ecf286479ec075c2965f62f8`）执行。

- 活脚本复制到 `runs/track_2_targeted_search/work/T-044_audit/general_n16_cegar.py`，**未编辑活文件**。活文件与副本与信封哈希均一致：`37140090028b830a173c65d68b6a6967a4a897b517bc264674733f82b1cf3e94`（size 14248，mtime 2026-11-29 14:36:58 CST，inode 5530390）。测试结束后再次哈希，仍 MATCH。
- `/proc/241098/cmdline` 在测试前、测试后均指向该活脚本：`--n 16 --timeout-sec 69732 --seed 0 --workdir …/track_2_targeted_search/work --json-out …/n16_cegar_result.json`。lstart 仍为 2026-11-29 14:45:40 CST。`n16_cegar_result.json` 仍不存在。未启动第二个 n=16 CEGAR。
- **未向 241098 发送 SIGTERM/SIGKILL/SIGINT/SIGSTOP/SIGCONT。** 测试中及之后的存活确认走 `/proc`。有一次偏差：约 16:00 CST 曾执行一次 `kill -0 241098` 做存活检查。信号 0 不终止、不停、不继续该进程；其后 PID 仍在，cmdline 与 lstart 不变。未动 standing 列表中的其他 PID（196191, 196218, 241073, 241076, 241371 测试结束时均仍在）。
- 测试只绑定 **taskset 6-7**，**prlimit AS 900MB**。RSS 峰值约 405 MB（n=10 读入 geng 全部 12,005,168 张无标号图时）。未使用核 0–5。未写入活目录的 `_gold_graph_*.json`。未调用外脑，未使用 `--emergency`，未读 `.env.secret`，未打印 `EXT_API_KEY`。
- 独立测试脚本**不 import `code/`**、不 import `gold_accept` / `cubic_bipartite_cegar`、不以模块方式 import 活脚本。只从哈希已核对的副本中 `exec` 出 `class GeneralDelta3Encoding`（该类体不含 `sys.path.insert`），pysat 的 CardEnc / Cadical195 与独立环/度 oracle 分开。

## 2. (1) C4 cut iff 简单 4-环

编码器在 `forbid_c4` 下相对纯 δ≥3 基 CNF 多出的子句，全部是 4 个负边文字。独立枚举所有简单 4-环的边四元组 `{ab,bc,cd,da}`，取排序后的 `(-e,… )` 集合。对 n=4..16，两集合**恒等**。原始子句数是集合大小的 2 倍（每个 C4 的两组对顶各写一次），语义不变。n=16：原始 10920，集合 5460。

独立 4-环 oracle 不是编码器的「对顶两点有两个公共邻点」循环，而是：每个 4 点组合上三种可能的 4-环边模式，外加 a-b-c-d-a 走步。两者在全部测评图上零分歧。

标记图穷举（C4 子句在边上直接求值，无 SAT）：

| n | 标记图数 | 有 C4 | cut 与 C4 分歧 |
| --- | --- | --- | --- |
| 4 | 64 | — | 0 |
| 5 | 1024 | — | 0 |
| 6 | 32768 | — | 0 |
| 7 | 2097152 | — | 0 |

n=8..16 各 3003 张（结构对照含空图、C4、K4 以及随机），分歧 0。因 n=4..16 子句集已与全部 C4 边四元组恒等，(1) 对编码器在这些 n 上的 C4 cut 成立，包括 n=16 的子句生成器本身。这不使 (3) 在 n=16 上自动成立。

阳性对照：K_{3,3} 的 720 种标号全部触发 C4 cut；n=4 的 C4 触发；P5（无 C4）不触发。

## 3. (2) CardEnc 度约束 ⇔ deg(0)≥deg(v)

脚本对每个 v=1..n-1 编码 `CardEnc.atleast(d0 + ~deg(v), bound=n-1, kmtotalizer)`。文字表含互补对 `e(0,v)` 与 `~e(0,v)`。代数上真值个数 = deg(0)+(n-1-deg(v))，≥ n-1 当且仅当 deg(0)≥deg(v)。互补对永远贡献 1，不破坏等价。

实测：把边文字固定为单位子句，aux 自由，Cadical195 判定编码器中多出的 CardEnc 子句是否可满足，再与独立度数比较；同时在全新 IDPool 上按同一文字模式重建 kmtotalizer。

| n | 模式 | 图数 | 编码器分歧 | 独立重建分歧 |
| --- | --- | --- | --- | --- |
| 4 | 标记穷举 | 64 | 0 | 0 |
| 5 | 标记穷举 | 1024 | 0 | 0 |
| 6 | 标记穷举 | 32768 | 0 | 0 |
| 7..16 | 抽样+结构对照各 3003 | 3003 | 0 | 0 |

互补文字 kmtotalizer 微测试（将 `e(0,v)` 与 `e(v,0)` 视为同一边）：n=4,5,6,7 穷举 32/128/512/2048 种一致赋值，n_bad=0；n=8..11 各抽样 4000，n_bad=0。

SB 的强制边与链：n=5..16，`[e(0,1)],[e(0,2)],[e(0,3)]` 在 SB CNF 中且**不**在 δ≥3 基 CNF 中；`(~e(0,i) ∨ e(0,i-1))` 对 i=4..n-1 全部在 SB CNF 中。n=16 有 12 条链。

**n=4 首轮 `forced_match=False` 是测试夹具假失败，不是编码器缺陷。** 夹具用 `extra = sb.clauses − base.clauses` 认强制单位子句。n=4 时 δ≥3 的 `atleast(deg,3)` 已强制每个顶点的全部 3 条边（δ≥3 的标号图只有 K4，64 张中唯一使 δ≥3 CNF 可满足的就是那一张），所以三条强制边已在基 CNF 中，SB CNF 里同样存在。`range(4,4)` 链为空。补测见 `verifiers/t044_repro/n4_forced_redundancy.json`。CardEnc 对 n=4 的 64 张图 deg 等价分歧本就是 0。脚本随后改为检查强制单位子句是否出现在 SB CNF 中。首轮 stdout 仍记录为 REJECT，以 JSON addendum 更正为准。

阳性对照：deg(0) < deg(1) 时 CardEnc UNSAT；deg(0)=n−1 时 SAT。

## 4. (3) SB+C4 存在性无损（无标号）

无标号生成器用 nauty 2.7r4 的 `geng`，在 T-044_audit 内用 gcc 按 makefile 规则手编（箱上无 `make`），sha256 `eb205430a665f27a27b0b4dd4ffbc35c4419beea47cf23588c07c12b1547eb76`。`geng n`（含不连通）计数与 A000088 一致。再独立滤 δ≥3，计数与 `geng -d3 n` 一致。再独立 C4 滤，集合与 `geng -d3 -f n` 一致。三种 C4 oracle 零分歧。

| n | geng 全部 | 独立 δ≥3 | 其中有 C4 | C4-free δ≥3 | 有 SB+C4 标号 | 分判 |
| --- | --- | --- | --- | --- | --- | --- |
| 6 | 156 | 19 | 19 | **0** | — | PASS（真空）。标记穷举 32768 张，δ≥3 共 1858，C4-free 0 |
| 7 | 1044 | 150 | 150 | **0** | — | PASS（真空）。标记穷举 2097152 张，δ≥3 共 236926，C4-free 0 |
| 8 | 12346 | 2590 | 2590 | **0** | — | PASS（真空）。未做 2^28 标记穷举；无标号空间已穷举 |
| 9 | 274668 | 84245 | 84245 | **0** | — | PASS（真空）。未做标记穷举；无标号空间已穷举 |
| 10 | 12005168 | 5203135 | 5203130 | **5** | **5/5** | PASS。不是 n=16 的证明 |

n=10 五张图（graph6）均找到组合 SB 标号（0 为最大度点，N(0)={1..d}，d≥3），该标号上独立 C4 cut 不违反、仍 δ≥3、副本编码器全 CNF（δ≥3+C4+SB）Cadical SAT：

- `I?qa``eeO` 度 [3,3,3,3,3,3,3,3,4,4]，perm `[8,1,2,5,6,0,3,4,7,9]`
- `ICOf@pSb?` 全 3 度，perm `[0,3,6,9,1,2,4,5,7,8]`
- `ICOedPKL?` 全 3 度，perm `[0,3,6,7,1,2,4,5,8,9]`
- `ICOedO[X?` 全 3 度，perm `[0,3,6,7,1,2,4,5,8,9]`
- `ICOedO[X_` 度 [3,3,3,3,3,3,4,3,3,4]，perm `[6,0,1,3,9,2,4,5,7,8]`

未把这些图画成反例。本测试不运行 n=16 CEGAR，也不把 T-040 的搜索状态写成 UNSAT 或界。**n=16 的 SB+C4 存在性无损仍是 INCONCLUSIVE**：小 n 与子句恒等不构成 n=16 证明。

## 5. 一键复现

```
taskset -c 6-7 prlimit --as=900000000 -- /workspace/erdos64_workspace/venv/bin/python \
  /workspace/erdos64_workspace/verifiers/t044_repro/independent_t044_sb_code_test.py \
  --out-json /workspace/erdos64_workspace/verifiers/t044_repro/independent_t044_sb_code_test.json
```

独立脚本 sha256 `48f649d96df3c5bf5e11c3518d260fc6a65c9e6a22f5e5f121e8b794b4f95184`（含 n=4 夹具更正）。本次实测 JSON sha256 `5e3284f2442100c69c94497fd43e2689456d6fd2ba6a7c1dec80e488690380e9`。n=4 补测 `verifiers/t044_repro/n4_forced_redundancy.json` sha256 `e9e76ef4b1804523b1ccaa5d1bcae680d5369a641852b69fda112b0d54b728da`。工作副本与 g6 缓存在 `runs/track_2_targeted_search/work/T-044_audit/`。首轮 stdout（更正前 verdict 字符串为 REJECT）在 `T-044_audit/t044_run.stdout`。geng 若需重编：无 make，按 nauty27r4/makefile 的 geng 规则用 gcc 在 taskset 6-7 下编译到该 scratch，不要写活 work/gold。

## 6. 残留

- 一次 `kill -0 241098`（见第 1 节）。之后只用 `/proc`。
- 首轮 JSON 因 n=4 夹具把 CardEnc 总分打成 FAIL、总 verdict REJECT；已用补测更正。未重跑 n=6..10 穷举（那些结果未依赖该夹具字段）。
- n=8,9,10 未做全部标记图 2^{C(n,2)} 扫描；无标号空间经 geng+A000088+独立过滤穷举。
- n=7..16 的 CardEnc 标记评估是抽样，不是穷举。n=4..6 穷举，且子句形式对 n=4..16 已核对。
- 本 PASS 不得写入 verified_results 作为 n=16 无损引理，不得当作 Track 2 搜索 PASS，不得当作下界。
