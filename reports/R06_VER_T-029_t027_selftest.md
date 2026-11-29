# T-029 独立重跑 T-027 自检并核对修补稿哈希

- 任务：T-029（P1）。这是对 T-027 修补稿与自检脚本的**一致性检查**，不是对 PC1–PC4 的引理验收，也不替换 T-028（REFEREE 对修补后 PC1 S2 的行文复查）。
- 声明级别：EMPIRICAL_OBSERVATION。lemma_verdict=NONE，submitted_bound=False。**自检 ALL_ASSERTIONS_PASSED 不得写成引理 PASS，不得把 PC1–PC4 写入 verified_results，不得锁定，不得编进 n=60。**
- 实测时间：2026-11-29 06:57–07:00 CST（Asia/Shanghai）
- Python：`/workspace/erdos64_workspace/venv/bin/python`；NetworkX 3.7
- 未调用外脑；未修改黄金验证器或锁定编码器；未启动 T-020 续跑、n=62 或第二个 n=60；未停、未重启、未改写 T-011 / T-012 及其现场授权。
- 本任务结束时 T-011 PID 753859 / 753862 与 T-012 PID 769199 / 769202 仍在运行。只读观察到已有监视进程 PID 979333（`watch_t011_expiry_then_launch.py`，启动于 2026-11-29 06:51:01 CST，早于本任务），本任务既未启动也未停止它；现场没有 `launch_n60_resume` / `run_n60_resume` 求解进程。
- 未把 THEORIST 的 T-027 回执当作本任务结果；官方自检与三项构造均由本角色独立重跑或独立重建。

## 1. 独立哈希核对

对磁盘文件重新计算 SHA256，与信封声明逐项一致：

| 文件 | 大小 | mtime（Asia/Shanghai） | SHA256 | 与信封一致 |
| --- | ---: | --- | --- | --- |
| `proofs/R06_THEO_T-027_planar_minimal_ce_constraints.md` | 34373 | 2026-11-29 06:49:43 CST | `1113f04cf2e035f7170e8bfd02dd486b6f7261631cd0b7200979af498c90a2ec` | 是 |
| `proofs/R06_THEO_T-021_planar_minimal_ce_constraints.md` | 29149 | 2026-11-29 06:28:23 CST | `bfccf5a671cdb1ff6b92892a6952733dccb3f6ce6a6eb7d77ed7ec856aee14e6` | 是（原件仍在，inode=416600，与修补稿 inode=416539 不是同一文件） |
| `proofs/R06_THEO_T-027_selftest.py` | 7963 | 2026-11-29 06:49:43 CST | `9c98042c2b6818f6f0dcbf61956e16319bb343b88c87833d73faae101faaa8f6` | 是 |
| `verifiers/independent_eg_verifier.py` | — | 2026-11-28 23:51:19 CST | `3a0da8d366fc10b0b62acc3ec471b68e4f8f528f6475759bd3b2968e6d142aef` | 本任务未改；仍为 T-007 登记值 |

## 2. 独立重跑官方自检

命令（未改脚本、未写回 `proofs/`）：

```
/workspace/erdos64_workspace/venv/bin/python \
  /workspace/erdos64_workspace/proofs/R06_THEO_T-027_selftest.py
```

- 开始：2026-11-29 06:58:27 CST；结束：2026-11-29 06:58:28 CST
- 退出码：0
- NetworkX：3.7
- 标准输出第一行：`ALL_ASSERTIONS_PASSED`
- 日志：`verifiers/t029_repro/selftest_rerun.log`（SHA256 `e764f5e465158c0935be690fb89859d888cf39e22b7d4be82a1a646509e81034`）

官方自检中与信封三项新测试对应的实测输出：

- `three_K4_share_u_plus_bridge_K4`：`n=14`，`m=25`，`planar=True`，`delta=3`，`n_bridges=1`，`is_bridge_uw=True`，`no_path_a_b_in_G_minus_u=True`，`u_is_cut=True`，`girth=3`
- `c4free_triangle_contract`：`n=10`，`m=16`，`planar=True`，`delta=3`，`C4=False`，`girth=3`，`common_nbrs_01=[2]`，收缩前 `deg(2)=3`，收缩边 01 后 `deg(2)=2` 且 `delta=2`
- `cubic_comparison`：`4: False`，`6: False`，偶数 `n=8..20` 均为 `True`

这只说明脚本断言在本机复现成立，不是对修补后 PC1–PC4 行文的数学验收。

## 3. 独立重建三项构造（不 import `proofs/` 或 `code/`）

脚本：`verifiers/t029_repro/independent_t027_audit.py`（SHA256 `b687f2584977fe61b908a94aa79b544a4d59ae9ef40f356543739b6f348b2a32`）。

命令：

```
/workspace/erdos64_workspace/venv/bin/python \
  /workspace/erdos64_workspace/verifiers/t029_repro/independent_t027_audit.py
```

退出码 0，`INDEPENDENT_AUDIT PASSED`。结果：`verifiers/t029_repro/independent_t027_audit.json`（SHA256 `5c86aaf2b022879b93ff812f245a01191b6fdbd35ef5d8b4909dbdfdf2847154`）。

1. **三份 \(K_4\) 共顶点 \(u\)，再加第四份 \(K_4\) 用一座桥接到 \(u\)。** 图是平面的，\(\delta=3\)，恰有一座桥且就是 \(uw\)。删掉 \(u\) 后，分属不同块的残余邻居之间没有任何路径（不仅是自检里抽到的一对，独立脚本检查了所有跨块对）。这与修补稿 §2 自检第 7 条及修理注记一致：它反的是已撤回的 T-021 步骤，不是 Euler 结论本身。
2. **显式 \(C_4\)-free 平面图 \(n=10\)、\(m=16\)（边集与修补稿 PC2 自检第 4 条及官方自检相同）。** 平面，\(\delta=3\)，无 4-环，边 01 的唯一公共邻居是度数为 3 的顶点 2；简单收缩 01 并消除重边后，\(\deg(2)=2\) 且最小度降为 2。因此「在每个 \(\delta\ge 3\) 的 \(C_4\)-free 图上，简单收缩自动保持 \(\delta\ge 3\)」这一断言与该例矛盾。本检查只确认该反例图具有所声称的局部性质。
3. **不等式 \(\tfrac{3}{2}n < \tfrac{15}{7}(n-2)\)。** 代数上等价于 \(n>20/3\)。因此对偶数 \(n\)：在 \(n=4,6\) 不成立，对所有偶数 \(n\ge 8\) 成立。独立脚本把偶数阶核到 \(n=40\)，与自检在 \(n=4,6,8,\ldots,20\) 上的真值表一致。这只是数值比较，不是把 Dowden 界锁定为团队定理。

修补稿原文与上述三项构造的描述相符；本任务不对其 S2 二分法做行文或证明级 ACCEPT（那是 T-028 的范围）。

## 4. 护栏与未做事项

- 未锁定 PC1–PC4，未写入 verified_results，未把本 PASS 写成引理通过。
- 未把任何平面约束编进正在运行的立方二部 \(n=60\) 任务，未授权 \(n=62\)，未启动第二个 \(n=60\)，未启动 T-020 续跑求解。
- 黄金验证器、`gold_accept.py`、`cubic_bipartite_cegar.py` 的 mtime 与 T-025 审查时一致，本任务未改。
- 未调用外脑，未读取 `.env.secret`。

## 5. 结论

独立哈希核对通过，官方自检独立重跑为退出码 0、`ALL_ASSERTIONS_PASSED`、NetworkX 3.7，三项声称构造在独立实现下全部成立。verdict=PASS 只覆盖这次一致性检查。lemma_verdict=NONE。T-028 的行文复查不在本任务范围内，PC1–PC4 不得据此锁定或编进 n=60。
