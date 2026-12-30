# How to classify a project · 如何判断一个项目属于哪一类

[Home](../README.md#projects) · [中文](#zh) · [Author labels](hl.md) · [Agent revisions](loops.md) · [RUA cross-check](rua.md) · [Method](METHOD.md)

**Follow one change from feedback to the next version.** If the gripper slips and the controller increases force, the controller has reacted. If a coding agent diagnoses the slip from the log, edits the recovery branch and saves a new version, the software has changed. Only a separate comparison can tell whether that edit helped.

[Jiayi Weng’s essay](https://github.com/Trinkle23897/learning-beyond-gradients/blob/7cff1ca13f6e41c63ac283e3c4ba5c10cb850b15/learning-beyond-gradient.en.md#L38-L47) anchors the meaning of Heuristic Learning (HL) in this collection. The software can include perception, policy, configuration, tests and memory. We record the author’s language separately from our assessment of the mechanism.

## Three questions for a robot project

- **Robot-use agent (RUA)** — how does the agent use the robot? [Phillip Isola’s description](https://web.mit.edu/phillipi/www/writing/robot-use-agents.html) covers a robot acting as a tool available to an agent. The controller may be fixed, learned or generated.
- **Heuristic Learning (HL)** — what software does a coding agent revise after seeing outcomes? Locate the old program, feedback, edit and the artifact used on a later trial. An ordinary sensor loop, a one-shot program or a low byte count alone leaves that question open.
- **Recursive self-improvement (RSI)** — what can improve again, and what survives the reset? Look for a skill, an editing procedure or a reusable starting point that carries over. [RUA-RSI §3.6](https://arxiv.org/html/2612.43061v1#S3.SS6) is one concrete example. We retain each paper’s own terminology.

**Table 1.** Read the classification at the level of a phase or experiment. The evidence column identifies the boundary of the claim. These are editorial readings of primary sources.

| Case | What changes | How to read the evidence |
| --- | --- | --- |
| [ENPIRE](https://github.com/NVlabs/ENPIRE) | A coding agent revises skills for [Push-T](https://arxiv.org/html/2606.19980v1#S3.SS1). It can also train policies for [pin insertion](https://arxiv.org/html/2606.19980v1#S3.SS2). | Explicit HL in one branch. Separate the gradient-based branch and its runtime dependencies. |
| [X-Harness](https://github.com/google-research/x-as-policies) | An agent sees failed training episodes, revises the program and retains a selected version. [Selection code](https://github.com/google-research/x-as-policies/blob/186e18bf75d792a01da38efa4f39855a9c30db14/x_harness/harness/evolution.py#L14-L40) | The evolution phase fits the revision mechanism. [Online rescue](https://arxiv.org/html/2611.34778v1#S5.SS3) can complete one episode without a retained change. We found no explicit HL attribution for the mechanism in the reviewed paper. |
| [RUA-RSI](https://github.com/RUA-RSI/RUA-RSI) | Simulation rehearsal produces a [guide and tested skills](https://arxiv.org/html/2612.43061v1#S3.SS4). A new agent uses them on hardware. | The [versioned skills](https://github.com/RUA-RSI/RUA-RSI/blob/07e5c33ca566e1078cfd23cf9a808532e1c3799f/rua_rsi/meta/evolve.py#L1-L8) justify a mechanism match. The [simulation limitations](https://arxiv.org/html/2612.43061v1#S5) limit transfer claims. |
| [RUA-Rule](https://github.com/WeiminWu2000/RUA-Rule) | The repository description names HL. Its [report](https://github.com/WeiminWu2000/RUA-Rule/blob/43c4edcedcba06729926c448d9ddf9ee2ff8bf6d/REPORT.md#L45-L57) describes two rule changes and an editor environment. | Both starts informed development. Independent coverage is 0/630, which is a count of layouts tested. There is no 630-trial success rate. The agent’s role in each patch remains unclear. |
| [Fast-RUA](https://arxiv.org/abs/2612.06021) | Supervised fine-tuning and RL update weights. | RUA by use. Training alone gives no evidence of an agent rewriting the policy program. |
| [Pixel Code Policy](https://arxiv.org/html/2611.40331v1#S3.SS3) | An agent checks and revises code against recorded demonstrations. | Offline evidence. The [real-robot release](https://github.com/Jianghanxiao/PixelCodePolicy/blob/5ff98aa107f3326cef1c5fc96ab97d45a1784c9f/real_world/README.md#L3-L7) describes picking one of three programs by validation, then freezing it. |
| [GraspByCode](https://github.com/yusenthebot/GraspByCode/blob/ebdc0f6c91a42e4d35952a57df42e5c37912d294/docs/heuristic-learning.md#L26-L51) | Engineering notes describe rule edits. A separate LinUCB scorer changes statistics after a grasp. | The scorer can change the next ranking without editing source. The release lacks a complete mapping between trials and patches. |
| [ARISE](https://github.com/YolandaXZhu/ARISE-harness/blob/e339d7017951f79d4791a711f29cad19252d5ab1/README.md#L40-L46) | The coding agent rewrites a program per task from development failures. | The [release post](https://x.com/YolandaXZhu/status/2138079670637940921) mentions HL. The related [neural student](https://arxiv.org/abs/2612.06252) has a separate training objective. |

[Compare the two RUA lists](rua.md) for line-level matches. A shared repository can be a benchmark, toolkit or secondary index. The overlap count measures links. It cannot estimate the prevalence of HL among robot-use agents.

## Before the name

The chronological reference is [7 May 2026](https://trinkle23897.github.io/learning-beyond-gradients/), the publication date of the essay used here. That date is a convenient reference for this collection. It does not settle historical priority for the phrase or the underlying ideas.

| Date | Original work | Relevant idea |
| --- | --- | --- |
| 2018 | [PIRL](https://proceedings.mlr.press/v80/verma18a.html) | Search over interpretable program policies with a neural guide. |
| 2022 | [SayCan](https://arxiv.org/abs/2204.01691) · [Code as Policies](https://arxiv.org/abs/2209.07753) | Selecting feasible skills and composing control code address different parts of robot behavior. Neither by itself requires persistent rewriting. |
| 2023 | [Voyager](https://arxiv.org/abs/2305.16291) · [FunSearch](https://doi.org/10.1038/s41586-023-06924-6) | Compare execution feedback and skill reuse with program selection by an evaluator. |
| 2023–24 | [Eureka](https://arxiv.org/abs/2310.12931) · [EoH](https://arxiv.org/abs/2401.02051) | Reward code can be edited while a policy is trained. EoH evolves descriptions and executable heuristics together. |
| 2026, January–April | [Digital Red Queen](https://arxiv.org/abs/2601.03335) · [Act-Observe-Rewrite](https://arxiv.org/abs/2603.04466) · [Escher-Loop](https://arxiv.org/abs/2604.23472) | Adversarial program evolution, between-trial controller rewriting and joint evolution of an optimizer and task solver all predate the essay. |

A course year in a repository name is weak evidence. The [THU graphics repository](https://github.com/Trinkle23897/Computational-Graphics-THU-2018) is linked from a [later post](https://x.com/Trinkle23897/status/2137579905693135005). We place the reviewed rendering example in community work. We also retain manual counterexamples. The [Dou Dizhu methodology](https://github.com/chchiuleroy/doudizhu-hl/blob/e7f18fd9e3129e80e2833547af52d2faafbadbe5/README.md#L57-L64) describes a human reading results and making edits despite the HL framing.

## Which part of a neural system changes?

- [HyMeS](https://arxiv.org/abs/2608.09410) assigns memory management to an agent-edited program and motor skills to a trained VLA. Training-free edits to the memory program can coexist with neural inference.
- [Eureka](https://github.com/eureka-research/Eureka) edits reward logic using training feedback. Deployment uses the learned policy. This is a historical example in section 06.
- [WISP](https://arxiv.org/abs/2612.29333) updates neural policy weights. [Sparks of Weight-Space Programming](https://rikiyat.github.io/blog/weight-space-programming/) provides [experiment logs](https://github.com/RikiyaT/lm_understand-logs). Direct edits to weights, changes to reward code and modifications to decision branches require separate labels.

## Reading the evidence fields

One primary section makes every repository count once. Author labels and mechanism filters cross those sections. Topics still describe the domain. The [CSV](../data/projects.csv) contains the controlled values. The [dictionary](../scripts/taxonomy.py) maps them to English and Chinese.

| Field | Decision rule |
| --- | --- |
| `section` · `focus` | Use the main reason for inclusion. A benchmark goes in 08, an audit focused on regressions in 09. Cross-domain projects go in 05 or 06 when that is the main question. 03 covers the remaining explicit work. A project may be relevant elsewhere. |
| `usage` | The author register combines `named`, `part` and `metadata`. It includes planned work when the plan itself is named. Mentions, acronym-only evidence, earlier versions, precursors, reading lists and unconfirmed cases stay separate. Metadata can change after the recorded check. |
| `update` · `loop` | Record the edited object separately. `documented` needs an identifiable coding agent, software artifact and feedback used for revision. We include agent-written skills and reward code. `partial` leaves a link unresolved. A proposed protocol, manual edit or a different update is labeled separately. |
| `trace` | Revision records may be a log, paired versions or a documented change history. A process description is weaker. “Implementation seen” only says how far this review went. |
| `holdout` · `evaluation` | For the split, `reported` means the authors state a split or a test on unseen inputs. `dev` flags development or reused cases. For our own checks, `none` means no recount here. `paired` and `recount` mean recorded comparisons or outcomes were recomputed here. **None certifies hidden-test independence.** [Check the actual denominators](EVIDENCE.md). |
| `runtime` | Inspect the deployed path. Separate a reported neural dependency, reported neural-free execution, fitted components and optional branches. A fitted non-neural predictor still has parameters. Development may use an LLM throughout. |
| `basis` · `availability` | Check the pinned source file, post ID, associated paper and dated release together. Unconfirmed means the review did not establish the fact. N/A means the question does not apply to the inspected artifact. |

For a causal claim, compare a frozen baseline, parameter tuning, fresh candidates without previous failures and full feedback-based revision on matched budgets. Keep a separate test split. Count both fixes and regressions. [Worked example](ANALYSIS.md) · [Corrections](../CONTRIBUTING.md)

<a id="zh"></a>

# 如何判断一个项目属于哪一类

[中文首页](../README.zh-CN.md#projects) · [作者用词](hl.zh-CN.md) · [智能体改写](loops.zh-CN.md) · [RUA 交叉核对](rua.zh-CN.md) · [收录方法](METHOD.md#zh)

**从一次失败追到下一版程序。** 夹爪打滑，控制器提高夹持力，说明执行时有反馈。编程智能体读了失败日志，改掉恢复分支，把修改保留给下一次试验，才有了软件层面的更新。至于更新是否有用，还要看对照实验。

本清单采用[翁家翌原文中的 HL 定义](https://github.com/Trinkle23897/learning-beyond-gradients/blob/7cff1ca13f6e41c63ac283e3c4ba5c10cb850b15/learning-beyond-gradient.md)。软件可以包括感知、策略、配置、测试和记忆。作者如何称呼自己的方法，与我们能从材料里确认什么，分别记录。

## 判断机器人工作时，分开看三个问题

- **RUA（Robot-Use Agent）看机器人怎样被使用。** [Phillip Isola 的文章](https://web.mit.edu/phillipi/www/writing/robot-use-agents.html)把机器人视为智能体可以调用的工具。执行层可以用固定控制器、学习策略或生成的程序。
- **HL（Heuristic Learning）看反馈改变了什么。** 找到原程序、智能体看到的反馈、具体改动和下一次试验所用的版本。单次代码生成、传感器闭环或很小的源码体积都不足以确认这件事。
- **RSI（Recursive Self-Improvement）看什么能继续改进。** 重置之后还有哪些技能、改写流程或起始方案可以传给下一轮？[RUA-RSI 第 3.6 节](https://arxiv.org/html/2612.43061v1#S3.SS6)给出了一个例子。不同论文对自改进的定义各有侧重。

**表 1　按阶段核对机器人项目。** 同一项目可以同时包含多种机制。以下是根据原文和代码作出的分类判断。

| 案例 | 变化发生在哪里 | 判断依据与边界 |
| --- | --- | --- |
| [ENPIRE](https://github.com/NVlabs/ENPIRE) | [Push-T 分支](https://arxiv.org/html/2606.19980v1#S3.SS1)让编程智能体调整技能。[插销分支](https://arxiv.org/html/2606.19980v1#S3.SS2)训练神经策略。 | 作者明确把前一个分支称为 HL。梯度训练分支的结果、运行依赖另算。 |
| [X-Harness](https://github.com/google-research/x-as-policies) | 智能体读失败回合、改写策略，按[筛选条件](https://github.com/google-research/x-as-policies/blob/186e18bf75d792a01da38efa4f39855a9c30db14/x_harness/harness/evolution.py#L14-L40)保留版本。 | 演化阶段符合改写机制。[执行中救场](https://arxiv.org/html/2611.34778v1#S5.SS3)可能只解决当前回合。所查论文未确认作者用 HL 命名这一机制。 |
| [RUA-RSI](https://github.com/RUA-RSI/RUA-RSI) | 从观测重建场景，预演后把[操作指南和技能](https://arxiv.org/html/2612.43061v1#S3.SS4)交给新的智能体执行。 | [版本保留逻辑](https://github.com/RUA-RSI/RUA-RSI/blob/07e5c33ca566e1078cfd23cf9a808532e1c3799f/rua_rsi/meta/evolve.py#L1-L8)说明了改写机制。[接触仿真偏差](https://arxiv.org/html/2612.43061v1#S5)限制了迁移结论。 |
| [RUA-Rule](https://github.com/WeiminWu2000/RUA-Rule) | 简介使用 HL。[报告](https://github.com/WeiminWu2000/RUA-Rule/blob/43c4edcedcba06729926c448d9ddf9ee2ff8bf6d/REPORT.md#L45-L57)记录了两种任务的规则改动及开发环境。 | 两个初态都参与开发。0/630 表示覆盖了零个独立评测布局，不能解读为完成 630 次测试且全部失败。尚无法核准智能体在每次改动中的角色。 |
| [Fast-RUA](https://arxiv.org/abs/2612.06021) | 监督微调和强化学习更新权重。 | 可以归入 RUA。仅凭训练流程，无法确认智能体曾改写策略程序。 |
| [Pixel Code Policy](https://arxiv.org/html/2611.40331v1#S3.SS3) | 用已录制的示教检查和调整程序。 | 属于离线反馈。[真机发布说明](https://github.com/Jianghanxiao/PixelCodePolicy/blob/5ff98aa107f3326cef1c5fc96ab97d45a1784c9f/real_world/README.md#L3-L7)记录了从三份程序中按验证结果选一份，再冻结测试。 |
| [GraspByCode](https://github.com/yusenthebot/GraspByCode/blob/ebdc0f6c91a42e4d35952a57df42e5c37912d294/docs/heuristic-learning.md#L26-L51) | 开发中有规则编辑，抓取后另有 LinUCB 统计量更新。 | 后者不改源码也能改变下一次排序。公开材料缺少每次试验与代码补丁的完整对应。 |
| [ARISE](https://github.com/YolandaXZhu/ARISE-harness/blob/e339d7017951f79d4791a711f29cad19252d5ab1/README.md#L40-L46) | 智能体按开发场景的失败反馈，逐任务改写程序。 | [发布帖](https://x.com/YolandaXZhu/status/2138079670637940921)提到了 HL。相关论文里的[神经学生策略](https://arxiv.org/abs/2612.06252)有独立的训练目标。 |

[两份 RUA 清单交叉表](rua.zh-CN.md)可以定位到原文行号。共同收录的仓库包括评测平台、工具和二级清单。交集只说明链接重合，无法据此估计整个 RUA 领域采用 HL 的比例。

## 原文之前的工作

这里按[原文发表于 2026 年 5 月 7 日](https://trinkle23897.github.io/learning-beyond-gradients/)划分时间。这一日期用于组织材料，无法确定某个词或技术最早由谁使用。

| 时间 | 原始工作 | 可对照的思路 |
| --- | --- | --- |
| 2018 | [PIRL](https://proceedings.mlr.press/v80/verma18a.html) | 由神经策略引导可解释程序策略的搜索。 |
| 2022 | [SayCan](https://arxiv.org/abs/2204.01691) · [Code as Policies](https://arxiv.org/abs/2209.07753) | 选择可行技能与组合控制程序各自解决不同问题，二者本身都不要求跨回合改写。 |
| 2023 | [Voyager](https://arxiv.org/abs/2305.16291) · [FunSearch](https://doi.org/10.1038/s41586-023-06924-6) | 对照执行反馈与技能复用、由评价器筛选程序两种做法。 |
| 2023–24 | [Eureka](https://arxiv.org/abs/2310.12931) · [EoH](https://arxiv.org/abs/2401.02051) | 奖励代码可被重写，同时策略继续训练。EoH 则共同演化思路和启发式程序。 |
| 2026 年 1–4 月 | [Digital Red Queen](https://arxiv.org/abs/2601.03335) · [Act-Observe-Rewrite](https://arxiv.org/abs/2603.04466) · [Escher-Loop](https://arxiv.org/abs/2604.23472) | 对抗式程序演化、试验间重写控制器、优化器与求解程序共同演化都早于上述文章。 |

不能只看仓库名中的年份。[清华图形学课程仓库](https://github.com/Trinkle23897/Computational-Graphics-THU-2018)由作者在[后续帖子](https://x.com/Trinkle23897/status/2137579905693135005)中引用，所查渲染实例放在社区实验。名称与机制也会分离。[斗地主项目的方法段](https://github.com/chchiuleroy/doudizhu-hl/blob/e7f18fd9e3129e80e2833547af52d2faafbadbe5/README.md#L57-L64)明确说明，尽管采用 HL 的说法，当前是人工读取结果后修改程序。

## 神经系统中到底改了哪里

- [HyMeS](https://arxiv.org/abs/2608.09410) 让编程智能体维护记忆管理程序，底层技能由训练过的 VLA 执行。改写记忆程序时不用梯度，执行时仍可依赖神经网络。
- [Eureka](https://github.com/eureka-research/Eureka) 根据训练反馈修改奖励代码，由训练出的策略执行。它在时间上属于前置研究，按修改对象归在第 06 类。
- [WISP](https://arxiv.org/abs/2612.29333) 直接更新神经策略权重。[Sparks of Weight-Space Programming](https://rikiyat.github.io/blog/weight-space-programming/) 也提供了[实验记录](https://github.com/RikiyaT/lm_understand-logs)。直接写权重、改奖励函数和改决策分支需要分别分析。

## 如何看证据字段

每个仓库在主目录只计一次，作者用词与改写机制可以跨类筛选。原领域标签保留。[项目数据表](../data/projects.csv)保存字段，[字段字典](../scripts/taxonomy.py)提供中英文显示名称。

| 字段 | 判定方法 |
| --- | --- |
| `section` · `focus` | 按主要收录理由确定主类和子类。基准归 08，重点检查退步的审计归 09。跨领域工作按研究问题可归 05 或 06。其余明确采用 HL 的工作进 03。同一项目还可以在其他主题下被检索。 |
| `usage` | 作者用词名录合并 `named`、`part`、`metadata`，涵盖明确命名、部分采用及只见于简介的情况。明确命名的计划也纳入。提及、继承上游说明、仅有缩写、历史版本、前置研究、清单及未确认情况另列。简介可能变化。 |
| `update` · `loop` | 分开记录改动对象与机制。`documented` 要能指出编程智能体、被改写的软件和用于改写的反馈。技能或奖励代码也可满足。`partial` 表示其中仍有环节待确认。流程设计、人工改写与其他更新另标。 |
| `trace` | “改版记录”可指日志、配对版本或具体变更历史。“有流程说明”证据较弱。“仅核到实现”只表示本次核查达到的程度。 |
| `holdout` · `evaluation` | `reported` 指作者报告分集或未见输入测试。`dev` 指开发案例或复用样本。复算字段中 `none` 表示本清单暂未复算，`paired`、`recount` 表示本清单复算过配对变化或试验结果。**这些标签都不能保证测试集完全独立。** [查看各组分母](EVIDENCE.md#zh)。 |
| `runtime` | 按实际执行路径标出使用神经网络、据报不用、含拟合组件或依路径变化。非神经拟合器也可能带参数。开发阶段调用的大模型另算。 |
| `basis` · `availability` | 来源文件或帖号、关联论文和固定版本配合查看。“未确认”代表材料不足，“不适用”代表该问题不适用于本次对应的材料。 |

检验因果关系时，可以在同一预算下对照冻结基线、只调参数、看不到历史失败的独立生成、利用反馈完整改写四种方案。另留测试集，同时统计修复和退步。[实验分析](ANALYSIS.md#zh) · [补充与更正](../CONTRIBUTING.md)
