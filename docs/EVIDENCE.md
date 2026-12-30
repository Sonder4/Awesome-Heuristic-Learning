# Recounting published trials · 公开实验复算

[Home](../README.md) · [中文](#zh) · [127-file manifest](../data/checks.csv) · [Recount script](../scripts/recount.py) · [How HL works](ANALYSIS.md) · [Five-task challenge](CHALLENGE.md)

These are **independent counts from published files**. The upstream authors ran the experiments. This review checks the recorded outcomes, matching keys and denominators without running their programs. The seven experiments differ in their tasks, simulators and observations.

<a id="wuji"></a>

## What changed on identical starts?

**Table 1.** Paired simulation records. Matched trials can share an initial layout across tasks. A recovery is a failure of the first program and a success of the second on the same recorded start. A regression is the reverse.

| Program change | Matched starts | First | Second | Recoveries | Regressions |
| --- | ---: | ---: | ---: | ---: | ---: |
| [Wuji Hand, Clock → Pinky](https://github.com/ImDipsy/heuristic-hands/blob/45ec5ddd429d387a174d81a9b6acdc2f13886058/results/baoding/trials.csv) | 512 | 489 | 505 | 16 | 0 |
| [JEPA-HL](https://github.com/HHFBM/jepa-hl/tree/090defc19af493f9e28f71e0b68d6b7ea2cd863d/heldout), unchanged gain | 100 | 100 | 100 | 0 | 0 |
| JEPA-HL, shifted gain | 400 | 187 | 400 | 213 | 0 |

- **Wuji Hand.** Matched seed, offsets, yaw, spacing, friction and mass. Seven trials failed with both programs. The two versions differ in their use of finger feedback. This comparison concerns those starts in MuJoCo.
- **JEPA-HL.** Joined task and seed, checking identical initial states, fixed targets, gains and scheduled disturbances. The 500 common trials have 400 starting vectors. See [the two selection rounds](ANALYSIS.md) for what changed. The 5,000 final rows contain 4,000 distinct recorded starting vectors. The changes include both color normalization and retry behavior. Their individual effects are unresolved.

## What does each headline count?

**Table 2.** Counts and evaluation boundaries in four other releases. These rows do not share a test set.

| Evidence | Count from the files | What the number measures |
| --- | --- | --- |
| [ARISE](https://github.com/YolandaXZhu/ARISE-harness/tree/e339d7017951f79d4791a711f29cad19252d5ab1/programs) | 26,818 / 27,000 (99.33%) | 54 task-specific programs × 500 simulation episodes. 24 programs passed all 500. The score does not describe one universal policy. |
| [PiPER Heuristics](https://github.com/LIHUA919/piper-heuristics/tree/ef6c4ae88a89514ee3686ba79dee8634691d3392/evidence/holdout-fresh) | 2,500 / 2,500 | Five tasks × 500. The controller reads simulator state. No conclusion about a vision-only system follows. |
| [2265](https://github.com/brian-muen/2265/blob/b1e4271737ced929d0bee74a064f362596ab4372/benchmark/results/confirm.json) | 3,498 / 3,500 | Five sets of 700. One failure in disturbed letters and one in earbud insertion. Wider object rotations were discussed [separately](https://x.com/brianmuen/status/2138197753528254863). |
| [RoboDojo HL · historical](#robodojo) | 65 / 126 development, 47 / 126 validation | Recounted all development outcomes and checked 42 task file digests. The validation summary gives an aggregate for the same policy identifier. Only three episodes per task per split. |

<a id="pen"></a>

## When does smoothing help?

**Table 3.** [Pen-spinning evaluation](https://github.com/Chrisbryan17/pen-spin-robustness-evaluation/blob/479f07dd26135512b36d214618437d9bec7c2b5a/REPORT.md). Successful simulated drops per controller, with identical seeds within each row. The torque cap is an artificial simulator setting. The phase-feedback controller observes the pen after release, unlike the other two.

| Limit per actuator | Evaluation | Original | Four-frame smoothing | Phase feedback |
| --- | --- | ---: | ---: | ---: |
| 1.00 N·m | Discovery | 10/64 | 57/64 | 52/64 |
| 1.00 N·m | Fresh confirmation | 9/64 | 57/64 | 50/64 |
| 0.75 N·m | Sensitivity | 0/32 | 0/32 | 0/32 |
| 1.25 N·m | Sensitivity | 29/32 | 30/32 | 29/32 |

The discovery and confirmation seed sets are disjoint. The two sensitivity rows reuse the same 32 seeds under different limits. The data support a large change at the middle limit. They cannot establish a universal benefit or real motor performance.

**The same edit can lose cases.** On the 64 new drops at 1.00 N·m, smoothing recovered 48 failures and lost no previous successes. In the [separate tap condition](https://github.com/Chrisbryan17/pen-spin-robustness-evaluation/blob/479f07dd26135512b36d214618437d9bec7c2b5a/disturbance_bank.jsonl), it recovered one case and lost four, moving from 59/64 to 56/64. This small difference warrants further testing. It does not establish that smoothing generally hurts.

<a id="robodojo"></a>

## Availability of RoboDojo HL · 历史数据

On 30 December 2026 UTC, GitHub returned 404 for `tonyzhu163/robodojo-hl` and its numeric repository ID. The reason is unknown. We retained the original [44 manifest entries](../data/checks.csv) from `7a35322f2884124e7aa619f791bb04068c12124c`. The cached data passed the original size, hash and result checks. This index does not redistribute the upstream files. A complete cache remains necessary to reproduce that row while the source is unavailable.

2026 年 12 月 30 日 UTC 复查时，原地址及仓库编号均返回 404，原因未确认。保留了原提交对应的 44 条文件路径、大小与摘要。已有缓存可复核，本索引不分发上游原始文件。开发集结果逐任务重计，验证集只能核对汇总值。

## Run the checks

Run these commands from the repository root with Python 3.10 or later. They use only the standard library.

```bash
python3 scripts/recount.py --public-only
python3 scripts/recount.py --public-only --offline
```

These commands check **83 file paths across six public sources**. The first fetches missing data by commit and checks size and SHA-256. The second uses cached bytes only. With a complete prior cache, `python3 scripts/recount.py --offline` also checks the historical group and covers all **127 paths across seven sources**. Identical files in different tasks can share one cached object. Recounting labels does not validate the simulator, test-set independence, byte accounting or the physical feasibility of the behavior.

<a id="zh"></a>

## 中文复算说明

**以下统计基于作者公开的实验文件。** 我们重新统计了数据，没有运行上游程序、仿真或真实机器人。[另见程序改写与选版过程](ANALYSIS.md#zh)。文件路径、提交号、字节数和 SHA-256 见[复算清单](../data/checks.csv)。

**表 1 说明同一初态下的变化。** Wuji Hand 按种子、位置、转角、间距、摩擦和质量配对。加入小指反馈后，489 次成功变成 505 次，16 次得到挽回，7 次两版均失败。JEPA-HL 按任务和种子配对后再检查原始初态及相机增益。500 对试验覆盖 400 种初态向量。正常增益组两版均为 100/100，增益变化组从 187/400 提高到 400/400。两版同时改变了颜色处理和重试策略，无法区分各自贡献。新版的 5,000 行记录只含 4,000 种不同的初态向量。

**表 2 核对另外四组数据的分母。** ARISE 的 26,818/27,000 来自 54 个任务各自的程序，每项 500 回合。PiPER Heuristics 的 2,500/2,500 允许读取仿真状态。2265 的 3,498/3,500 中，字母受扰和耳机插入各失败一次，作者还报告了扩大初始转角后的退步。RoboDojo HL 的开发集 65/126 已逐条复算，验证集 47/126 来自同一策略标识的汇总文件，每个任务每组仅三回合。

**表 3 检查转笔动作平滑的适用范围。** 在仿真里给各执行器设置 1.00 N·m 上限，独立确认组的原版为 9/64、四帧平滑版为 57/64。降至 0.75 N·m，三种策略都为 0/32。升至 1.25 N·m 时，原版和平滑版只差一次。两档敏感性测试复用同一批 32 个种子。这些是人为设置的仿真条件，不能代替真实电机测试。

**同一次改动也可能带来退步。** 在 1.00 N·m 的独立确认组中，平滑版挽回了 48 次失败，没有损失原本的成功。在另一组轻碰干扰中，它只挽回 1 次，却损失了 4 次，成绩从 59/64 变为 56/64。这个小样本差值不足以证明平滑普遍有害。

在仓库根目录执行 `python3 scripts/recount.py --public-only` 可下载并复核仍公开的 6 组、83 条文件路径。已有完整缓存时运行 `python3 scripts/recount.py --offline` 可复算全部 7 组、127 条路径，包括[RoboDojo HL 的历史记录](#robodojo)。脚本不执行上游代码。日志自洽仍无法证明任务设计公平、测试集完全独立或结果可以迁移到真机。
