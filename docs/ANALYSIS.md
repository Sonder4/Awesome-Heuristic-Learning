# How to tell whether a program learned from feedback

[中文](#zh) · [Project directory](../README.md#projects) · [HL, RUA and RSI](TAXONOMY.md) · [Seven evidence checks](EVIDENCE.md) · [Data manifest](../data/checks.csv)

**A successful program establishes what it can do. To learn whether feedback helped, compare how programs changed under the same budget.** That distinction matters when a coding agent writes a robot controller.

## Two different kinds of feedback

During a grasp, a controller may read a wrist camera and back away. The next frame can change the next action while the code stays fixed. Between trials, a coding agent may find that the controller retreats repeatedly from the same object. It can change the retry logic, preserve the failure as a test, and run a new version. [Jiayi Weng’s essay](https://trinkle23897.github.io/learning-beyond-gradients/) calls this second process Heuristic Learning (HL). The maintained system includes the program, its observations, tests and history.

The components have precedents. [PIRL](https://proceedings.mlr.press/v80/verma18a.html) searched for interpretable program policies. [Code as Policies](https://code-as-policies.github.io/) used a language model to compose robot programs. [Act-Observe-Rewrite](https://arxiv.org/abs/2603.04466) studied rewriting controllers between trials. HL gives a practical way to organize those ideas around a persistent record of failures and repairs. A claim of algorithmic novelty needs a more specific mechanism.

**Where the work happens.** The ability to propose a fix can come from an expensive pretrained model. Candidate rollouts, resets, validation and human corrections also cost time. [RHO](https://arxiv.org/abs/2606.16458) shows how a policy can be developed with an agent and later run without corrective model calls in some settings. [X-Harness](https://arxiv.org/abs/2611.34778) also studies cases where the running policy calls a VLA or other tools. Report development cost separately from execution latency and count the dependencies behind a small program.

## What changed in one repair?

[JEPA-HL](https://github.com/HHFBM/jepa-hl) is a five-task simulation with two PiPER arms. Here JEPA refers to physical letters. The program receives RGB and a task ID. A change in camera gain can erase a color mask. A wrist-camera warning can also make the arm retreat over and over. The authors tried [per-channel normalization](https://github.com/HHFBM/jepa-hl/blob/090defc19af493f9e28f71e0b68d6b7ea2cd863d/round1/W/freeze.md) and [remembering the last rejected letter](https://github.com/HHFBM/jepa-hl/blob/090defc19af493f9e28f71e0b68d6b7ea2cd863d/round2/U/freeze.md).

**Table 1.** Counts recomputed from the published logs. W and U are the names of the first and second selected versions. Compare programs within a row. The samples differ between rows. Some debugging cases are deliberate replays.

| Evidence | Compared programs | Interpretation |
| --- | --- | --- |
| [First selection round](https://github.com/HHFBM/jepa-hl/tree/090defc19af493f9e28f71e0b68d6b7ea2cd863d/round1) | Original 70/120 → W 118/120 | W fixed 49 failures and introduced one new failure. Selecting a winner on these data makes this a development result. |
| [Targeted debugging](https://github.com/HHFBM/jepa-hl/tree/090defc19af493f9e28f71e0b68d6b7ea2cd863d/round2/U/fit) | W 5/10 · relaxed threshold 7/10 · remembered rejection 10/10 | Nine seeds, with two task–seed pairs reused from round one. The cases help explain the proposed fix. |
| [Second selection round](https://github.com/HHFBM/jepa-hl/blob/090defc19af493f9e28f71e0b68d6b7ea2cd863d/round2/ranking.json) | W and all four candidates passed 200/200 | The [tie-breaker](https://github.com/HHFBM/jepa-hl/blob/090defc19af493f9e28f71e0b68d6b7ea2cd863d/judge.py#L151-L159) favored U at 4,856 bytes over W at 4,913. Success did not distinguish them. |
| [Paired holdout](https://github.com/HHFBM/jepa-hl/tree/090defc19af493f9e28f71e0b68d6b7ea2cd863d/heldout) | Original 287/500 → U 500/500 | Both passed 100/100 at normal gain. All 213 recoveries came from the 400 gain-shifted trials. W was absent from this comparison. |

The 500 pairs cover **400 distinct starting vectors**. The two letter tasks share 100 layouts. On those layouts, the original program failed both tasks 69 times and passed both 31 times. A shared error is plausible. This pattern cannot isolate the cause. Compare W and U on fresh matched starts, varying gain and displacement independently. Then freeze the color masks and toggle only the retry rule. That separates memory from the other edits.

The trial records support improved robustness to the tested camera changes. They do not measure transfer to a new camera pose, real contact, or the advantage of feedback over sampling equally many independent candidates. The [recount script](../scripts/recount.py) checks program identifiers, matching initial conditions, gains, disturbance settings and outcomes. It does not rerun the simulator.

## When does a result travel?

- **Change the test.** On [ten Tiny ImageNet classes](https://github.com/xisen-w/hl-imagenet/blob/64cf016273a511edf1b89a8620b2c9dc996c7b11/README.md), the authors report that adding verification rules raised training accuracy from 55.4% to 84.0% while validation moved from 51.9% to 50.5%. The [early correction](https://x.com/learningPikachu/status/2054186951616397583) matters when interpreting the result. [Tiny 2048](https://github.com/neelTheCoder/tiny-2048/blob/5777d6a9ea489d36350f9353a21442c61d4ba4bc/README.md) likewise records one failure in a second batch after a [perfect first batch](https://x.com/neelahuja123/status/2137975408578482280).
- **Change the disturbance.** In [the paired pen records](EVIDENCE.md#pen), smoothing rescued 48 trials and lost none on 64 confirmation drops with a simulated 1.0 N·m per-actuator limit. Under a tap, it rescued one and lost four. A gain under saturation cannot certify robustness to every kind of contact.
- **Change the platform.** The [SO-101 write-up](https://github.com/XuyangZz/xuyangZz.github.io/blob/10e0d7823ec680666616a00d71391c1ff4ccc266/essays/so101-sim-to-real.md) reports 30/30 bar-transfer round trips and 31/36 ring-stacking rounds. It also documents [real-arm tuning and hand-labeled wrist images](https://x.com/sharpricha65871/status/2138002080921161980). [CodeTrack](https://github.com/Huy-Quang-Dao/codeTrack/blob/d8d49ca71bb942029c98166ef3deeb31d15816c5/README.md) uses a learned standing policy before and after the programmed dance. Check which part of each system was transferred unchanged.

## A test that would change the conclusion

In a [controlled study of five simulated manipulation tasks](https://arxiv.org/html/2611.09030v1#S5.T2), the authors report 25% held-out per-object success with episode-level reports, 36% with motion-level reports and 52% with skill-level reports. The order reverses on syringe packing. Episode-level feedback reaches 90% and skill-level feedback reaches 50%. The [spatial comparison](https://arxiv.org/html/2611.09030v1#S5.T3) favors object-relative information on some tasks. The [report specification](https://arxiv.org/html/2611.09030v1#A5.T15) also changes what fields are visible. The [evaluation protocol](https://arxiv.org/html/2611.09030v1#A3.T11) chooses the best validation iterate. Read these numbers as a comparison of report formats and their content.

For an insertion task, start from the same program and compare three search procedures.

1. Generate independent revisions without prior trial logs. Select the best on a fixed validation set.
2. Allow the same feedback and budget as the full editor, but only tune existing constants.
3. Allow the editor to change decision branches and memory as well as constants.

Match the model, allowed observations, tools, candidate count, token and rollout budgets. Run independent searches and freeze one program from each before opening the test set. Reuse starts across programs, vary appearance and contact conditions independently, and record both improvements and regressions. Report wall time, token use, simulator time and intervention count alongside success. Keep the final judge outside the edit loop, a concern examined in [SEAL](https://arxiv.org/abs/2607.24300).

An advantage over independent search supports the value of iterative revision. To isolate the information in the logs, give an extra control the same previous program and the same editing budget but withhold the execution traces. An advantage over tuning supports the value of changing program structure under this budget. If both disappear on new configurations, the evidence supports a local repair. A hybrid controller remains an option when a program can manage task state while a learned policy handles motion, as in [HyMeS](https://arxiv.org/abs/2608.09410).

<a id="zh"></a>

# 怎样判断程序是否从反馈中学到了东西

[中文首页](../README.zh-CN.md) · [七组公开实验复算](EVIDENCE.md#zh) · [项目直达](../README.zh-CN.md#projects) · [HL、RUA 与 RSI](TAXONOMY.md#zh)

**一份成功的程序能证明它在特定条件下有效。要证明反馈帮助了学习，还需要比较相同预算下，智能体读到不同反馈之后会改出什么程序。**

## 把执行和改写分开

机械臂抓取时，腕部相机发现异常，控制器后退并重新拍照。这属于执行期反馈，程序可以保持不变。试验结束后，编程智能体从回放发现机械臂对同一个物体反复退回，于是改写重试逻辑，保存失败样本，再测试下一版。这是[翁家翌原文](https://trinkle23897.github.io/learning-beyond-gradients/)中 HL 关注的更新过程。长期保留下来的还有状态表示、测试和实验历史。

[可解释程序策略搜索](https://proceedings.mlr.press/v80/verma18a.html)、[让语言模型编写机器人策略](https://code-as-policies.github.io/)和[两次试验间重写控制器](https://arxiv.org/abs/2603.04466)已有先例。HL 的实践价值在于把这些方法组织成能保留失败、提出改动、验证并回退的流程。科研上的新意还需要落到具体机制。

**计算代价花在哪里。** 能提出修复方案的编程智能体本身可能依赖昂贵的预训练模型。仿真、重置、筛选和人工纠正也需要成本。[RHO](https://arxiv.org/abs/2606.16458) 展示了开发期间使用智能体，部分环境运行时无需模型再改代码的做法。[X-Harness](https://arxiv.org/abs/2611.34778) 还研究了执行时调用 VLA 或其他工具的策略。应分别报告开发成本、部署延迟和小程序背后依赖的模型。

## 一次修复说明了什么

[JEPA-HL](https://github.com/HHFBM/jepa-hl) 在双 PiPER 仿真中测试五项操作，输入是任务编号和 RGB。这里的 JEPA 指桌面字母。相机增益变化会让颜色掩码失效，腕部误报也会使机械臂反复后退。作者尝试了[逐通道归一化](https://github.com/HHFBM/jepa-hl/blob/090defc19af493f9e28f71e0b68d6b7ea2cd863d/round1/W/freeze.md)和[记住上次被否决的字母](https://github.com/HHFBM/jepa-hl/blob/090defc19af493f9e28f71e0b68d6b7ea2cd863d/round2/U/freeze.md)。

**表 2**　根据公开日志重新统计。W 和 U 是第一轮与第二轮选出的程序代号。同一行内可以配对比较，排错阶段特意复用了部分失败案例。原始数据见上方表 1。

| 阶段 | 记录结果 | 证据边界 |
| --- | --- | --- |
| 第一轮选版 | 原版 70/120 → W 版 118/120 | 修复 49 次，新增 1 次失败。这批数据参与了选版。 |
| 针对性排错 | W 版 5/10，放宽阈值 7/10，记住曾放弃的抓取对象 10/10 | 10 条来自 9 个种子，其中两条复用了第一轮的任务和种子。 |
| 第二轮选版 | W 版和四个候选均为 200/200 | 成功率相同，U 版凭 4,856 字节胜出，W 版为 4,913 字节。 |
| 留出测试 | 原版 287/500 → U 版 500/500 | 正常增益两版均为 100/100。新增的 213 次成功全部来自 400 条增益变化试验。留出集没有 W 版对照。 |

500 对记录只有 **400 种初态向量**。摆字母和受扰恢复共用 100 个布局。原版在 69 个布局中两项都失败，在其余 31 个布局中两项都成功。两项任务可能受同一问题影响，但仅凭这个现象无法定位原因。最值得补的是在同一批新开局中比较 W 和 U，并把相机增益与物体位移分开改变。之后固定颜色掩码，单独开关重试记忆，才能分辨这项改动的作用。

这个结果支持最终程序对所测增益变化更稳健。这组测试没有覆盖相机换位和真机接触。让智能体在同样预算下独立生成多份候选，能否达到相同成绩，也仍待验证。[复算脚本](../scripts/recount.py)核对版本标识、初态、增益、扰动和结果，没有重跑仿真。

## 换个条件，结论还成立吗

- **换数据。** 在 [Tiny ImageNet 十分类实验](https://github.com/xisen-w/hl-imagenet/blob/64cf016273a511edf1b89a8620b2c9dc996c7b11/README.md)中，作者报告增加验证规则后，训练准确率从 55.4% 提高到 84.0%，验证准确率却从 51.9% 变为 50.5%。阅读时需结合[早期更正](https://x.com/learningPikachu/status/2054186951616397583)。[Tiny 2048](https://github.com/neelTheCoder/tiny-2048/blob/5777d6a9ea489d36350f9353a21442c61d4ba4bc/README.md) 在[首批全通过](https://x.com/neelahuja123/status/2137975408578482280)后，第二批也出现了一次失败。
- **换扰动。** [转笔配对复算](EVIDENCE.md#pen)显示，单执行器力矩上限为 1.0 N·m 时，新一批 64 次模拟落笔中平滑策略挽回 48 次，没有新增失败。换成轻碰干扰，平滑策略只挽回 1 次，却损失 4 次。限幅条件下的优势不能直接推到所有接触扰动上。
- **换平台。** [SO-101 实机记录](https://github.com/XuyangZz/xuyangZz.github.io/blob/10e0d7823ec680666616a00d71391c1ff4ccc266/essays/so101-sim-to-real.md)报告槽间移杆 30/30 次往返成功、叠环 31/36 轮成功，也说明了[人工标注和实机调参](https://x.com/sharpricha65871/status/2138002080921161980)。[CodeTrack](https://github.com/Huy-Quang-Dao/codeTrack/blob/d8d49ca71bb942029c98166ef3deeb31d15816c5/README.md) 在编程控制的舞蹈前后使用学习型站立策略。判断迁移能力时，要逐部分核对哪些组件原样保留、哪些经过重新适配。

## 怎样验证 HL 本身的价值

[一项五任务仿真研究的表 2](https://arxiv.org/html/2611.09030v1#S5.T2)报告，研究者按整回合、单个运动或语义技能提供反馈，用[验证集选择版本](https://arxiv.org/html/2611.09030v1#A3.T11)，再在留出集上按物体统计成功率，三组均值分别为 25%、36%、52%。但装注射器任务中，整回合反馈达到 90%，技能反馈只有 50%。[表 3](https://arxiv.org/html/2611.09030v1#S5.T3)显示部分任务能从物体相对关系中受益。[附录 E](https://arxiv.org/html/2611.09030v1#A5.T15)说明不同报告也提供了不同字段，因此这些数字不能单独归因于日志频率。

以插入任务为例，可以从同一初始程序出发，比较三种方法。

1. **独立搜索**。生成多份候选，不给上一轮试验日志，用统一验证集选出最好的版本。
2. **只调参数**。获得与完整改写组相同的反馈和预算，只允许改变已有常数。
3. **允许改写程序**。在调整常数以外，还能改变判断分支、状态记忆和恢复逻辑。

固定模型、可见观测、工具及候选数，统一限制模型用量和仿真回合数。独立重复搜索，冻结各组程序后再开启测试。让不同版本从相同初态出发，分别改变外观和接触条件。报告净增成功、原有成功被破坏的次数、运行时间、模型用量和人工干预。最终裁判独立于改写智能体，[SEAL](https://arxiv.org/abs/2607.24300)讨论了让同一个智能体同时写策略和验收测试的风险。

若完整改写组优于独立搜索组，说明循环改写整体有价值。要单独验证日志信息的作用，可以加一个对照，同样保留上一版程序和修改预算，只隐藏执行记录。只有当完整改写组的成绩也超过只调参数组，才能支持在这一预算下改变程序结构的价值。如果优势在新配置中消失，证据只支持局部修复。需要学习型感知或接触控制时，还可以参考 [HyMeS](https://arxiv.org/abs/2608.09410)，把阶段记忆交给程序，把运动技能留给学习策略。
