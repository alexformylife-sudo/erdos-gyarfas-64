# T-034 — T-032 独立哈希核对与自测重跑（一致性与边界抽检，不是引理 PASS）

- 任务：T-034（continues T-032，P1，claim_level_cap = EMPIRICAL_OBSERVATION）
- 角色：VERIFIER
- 报告时间：2026-11-29 09:56:50 CST（Asia/Shanghai）
- 结论：`verdict=PASS`，`lemma_verdict=NONE`，`submitted_bound=False`，`replaces_t033=False`
- 本 PASS 只覆盖独立哈希核对、官方自测重跑、以及五项边界抽检的一致性。不签发定理 2.3 / 定理 2.5 的引理通过，不写入 `verified_results`，不替代 T-033 的审稿。

## 1. 范围与红线

按信封 `inbox/VERIFIER_T-034.json` 执行。未调用外脑，未读取 `.env.secret`，未把任何语句编进 T-020 或 n=60，未修改 T-016 / T-018 原文、T-020 / T-011 / T-012、活授权、黄金验证器或锁定编码器。未启动 n=62、g450 或第二份 n=60。未向 T-020 进程发信号。T-033 是 REFEREE 对写稿的行审，本任务不签发数学 ACCEPT，也不做提升。

## 2. 独立哈希核对

全部在云电脑上对文件内容做 SHA-256，不沿用回执里的现成值作为唯一证据。结果如下（均为 MATCH）：

| 文件 | 期望 sha256 | 实测 | 大小 | mtime（CST） |
| --- | --- | --- | ---: | --- |
| `proofs/R06_THEO_T-032_dd_residuals.md` | `90f5a3b26e375f10972dfc5e2a1aba62b723698bc4e817ee4202c22796d80a4e` | MATCH | 22202 | 2026-11-29 09:51:34 |
| `proofs/R06_THEO_T-032_selftest.py` | `fdc1e3dd44a166c976c9547671e8a7d3fcfc4a6a81dfdf655174811b5056eed9` | MATCH | 2960 | 2026-11-29 09:51:34 |
| `brain_io/T032_gpt62sol_high_out.md` | `9556af1461d1c2b0b921a6f278a10d33b410ac1bb8e2b0e19e97b23d102b84dc` | MATCH | 7582 | 2026-11-29 09:48:58 |
| `proofs/R04_THEO_T-016_dd_thm23_q3.md` | `4b8a2a9dc5111e27cb5a3beee0bd97c5cc5e4e63afc54492202ef8adef81556c` | MATCH | 12945 | 2026-11-29 07:06:42 |
| `proofs/R05_THEO_T-018_dd_thm25.md` | `046dd370258b51545f50ee3b3934eeeb8352cdaab72d08278035de436a5b40dd` | MATCH | 19845 | 2026-11-29 07:06:42 |

T-016 与 T-018 原文仍在原路径，内容哈希与信封一致。它们的 mtime 落在 07:06 簇，来自此前云电脑刷新，不是本次被改写。自测重跑前后，T-032 文稿与自测脚本哈希不变。黄金验证器哈希仍为 `3a0da8d366fc10b0b62acc3ec471b68e4f8f528f6475759bd3b2968e6d142aef`，锁定编码器 `code/cubic_bipartite_cegar.py` 仍为 `bb57032505bc400bc7524fd1f2d84c19c2feaa0f75999498850bba9917687e2c`，均未改动。

## 3. 官方自测独立重跑

精确命令：

```
/workspace/erdos64_workspace/venv/bin/python /workspace/erdos64_workspace/proofs/R06_THEO_T-032_selftest.py
```

- 解释器：venv Python 3.13.5（`/workspace/erdos64_workspace/venv/bin/python`）
- NetworkX：3.7
- 开始 / 结束：2026-11-29 09:55:40 CST
- 退出码：0
- 标准输出：`ALL_ASSERTIONS_PASSED on NetworkX 3.7`
- 日志：`verifiers/t034_repro/selftest_rerun.log`（sha256 `e91c96f71ba057d5c3e28958dc14b5165e9c30effff36d5a756970078f74257b`）

`ALL_ASSERTIONS_PASSED` 只表示脚本内断言成立，不是定理 2.3 或定理 2.5 的引理通过。

## 4. 独立重建的五项边界抽检

独立脚本 `verifiers/t034_repro/independent_t032_audit.py`（sha256 `6958422f0832e065e755f982e5d532faedb15e551a01255c874fd2e3799b7149`）按文稿 A.4 / B.5 的数学描述从零重建，不 import `proofs/` 或 `code/`。运行结果：退出码 0，`ALL_INDEPENDENT_CHECKS_PASSED`，NetworkX 3.7。JSON：`verifiers/t034_repro/independent_t032_audit.json`（sha256 `477cb4174c40075a960ba5ab7b162527d74c5107e2837c20bab981731b5e7687`）。

这些图都含 \(K_4\) 块，因此含 \(C_4\)，只是非 CE 上的一致性抽检，不是反例，也不是证明。

1. **附着 \((1,2)\)。** 两个不相交 \(K_4\) 加apex \(c\)，一侧 1 个邻点、另一侧 2 个邻点：\(n=9\)，\(m=15\)，\(\delta=3\)，\(\deg(c)=3\)，\(G-c\) 恰有两个连通分支，附着数为 \((1,2)\)。\(c\) 到 1-邻点侧的唯一边 \(cx=\{0,8\}\) 是桥，并且是全图唯一的桥。删掉任一侧后 \(\deg(c)\) 分别变为 2 和 1，均 \(\le 2\)。图含 \(C_4\)，不是 CE。
2. **附着 \((2,2)\)。** 同样两份 \(K_4\)，\(c\) 各连两侧两个顶点：\(n=9\)，\(\deg(c)=4\)，\(\delta=3\)。删掉任一侧后 \(\deg(c)=2\)。\(c\) 的四条关联边都不是桥（每条都与同侧另一邻点构成三角形），全图无桥，并且是 2-边连通的。图仍含 \(C_4\)，不是 CE。
3. **附着 \((1,1)\)。** \(\deg(c)=2\)，\(\delta=2\)，已经落在 \(\delta\ge 3\) 之外。
4. **Model C 握手。** 方程 \(2|E(A)|=3|A|-1\) 的右端仅当 \(|A|\) 为奇数时为偶数（抽检奇数 \(|A|=1,3,\dots,19\)）；偶数阶 \(|A|=2,4,\dots,20\) 无法给出整数边数。给定 \(|A|\) 后 \(|E(A)|\) 唯一确定，故等阶蕴涵等边数。
5. **两桥中间块算术。** 方程组 \(|L|=|M|+|R|\) 与 \(|R|=|L|+|M|\) 相加得 \(0=2|M|\)，故 \(|M|=0\)，进而 \(|L|=|R|\)。在 \(1\le |M|\le 29\)、\(0\le |L|,|R|\le 39\) 内未找到正解；\(|M|=0\) 且 \(|L|=|R|\) 成立，\(|M|=0\) 且 \(|L|\ne|R|\) 不成立。

## 5. 明确不是什么

- 不是定理 2.3、定理 2.5 或推论 2.2 的引理 PASS，也不是锁定。
- 不替代 T-033（REFEREE 对写稿的行审）。
- 不是 n=60 提交下界，也不是对 T-020 运行结果的判决。
- T-020 的 PID 11428 / 11450 在本任务结束时仍在，VERIFIER 未向其发任何信号，也未重启 T-011 / T-012。

## 6. 复现命令

```
/workspace/erdos64_workspace/venv/bin/python /workspace/erdos64_workspace/proofs/R06_THEO_T-032_selftest.py
/workspace/erdos64_workspace/venv/bin/python /workspace/erdos64_workspace/verifiers/t034_repro/independent_t032_audit.py
```

回执：`inbox/ORCH_T-034_receipt.json`。
