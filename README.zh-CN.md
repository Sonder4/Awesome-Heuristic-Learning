# Awesome Heuristic Learning · 启发式学习

[English](README.md) · [HL 专题](docs/hl.zh-CN.md) · [全部 GitHub 项目](docs/projects.zh-CN.md) · [X 原帖](docs/posts.zh-CN.md) · [待匹配演示](docs/leads.zh-CN.md) · [论文](docs/papers.zh-CN.md) · [数据复算](docs/EVIDENCE.md#zh) · [补充项目](CONTRIBUTING.md)

这里关注的 **Heuristic Learning（HL）** 有一个可观察的过程。编程智能体写出程序，运行它，从失败、日志或评测中获得反馈，再修改程序。这个索引跟踪具体改动、实验条件和反例。

**2026 年 12 月 30 日** · [260 个 GitHub 仓库](data/projects.csv) · [153 条 X 帖子及回复](data/posts.csv) · [26 篇论文](data/papers.csv)

260 个仓库中，**87 个**明确以 HL 介绍相关工作，**54 个**是关联实验，**109 个**是相邻方法、对照或衍生实现，**10 个**是专题清单。五个条目的相关实现仍待发布。仓库数不能等同于独立实验数。[筛选说明和检索记录](docs/METHOD.md#zh)

## 从哪里开始

1. **[Learning Beyond Gradients](https://trinkle23897.github.io/learning-beyond-gradients/)** · [代码](https://github.com/Trinkle23897/learning-beyond-gradients) · [原帖](https://x.com/Trinkle23897/status/2052596837547495549)
   翁家翌从控制问题介绍 HL。可以对照策略、评估脚本和历次失败，理解规则怎么留下来。
2. **[Beating Neural Nets with Code](https://trinkle23897.github.io/beating-neural-nets/)** · [中文复现说明](https://github.com/Trinkle23897/beating-neural-nets/blob/bbf62bc062c414a93d293769867ca0a9adfae2ae/REPRODUCE.zh.md) · [原帖](https://x.com/Trinkle23897/status/2136741783677829219)
   从图像分类、围棋看到灵巧手转笔。注意拟合过的常数、外部工具和生成最终程序的代价。
3. **[尝试推翻结果](docs/EVIDENCE.md#zh)** · [策略审计](https://github.com/EZfan/hl-policy-audit) · [关于独立验证的研究](https://arxiv.org/abs/2607.24300)
   把测试集留在改写循环之外，再改变相机增益、物体朝向或摩擦，观察性能是否仍然成立。

## 按主题查找

| 主题 | GitHub | X |
| --- | ---: | ---: |
| 源头工作与参考环境 | [4](docs/projects.zh-CN.md#origins) | [4](docs/posts.zh-CN.md#origins) |
| 双臂操作与五任务挑战 | [20](docs/projects.zh-CN.md#manipulation) | [29](docs/posts.zh-CN.md#manipulation) |
| 机器人程序、仿真与真机 | [26](docs/projects.zh-CN.md#robotics) | [24](docs/posts.zh-CN.md#robotics) |
| 灵巧手、步态与运动控制 | [20](docs/projects.zh-CN.md#control) | [23](docs/posts.zh-CN.md#control) |
| 评测、审计与失败分析 | [15](docs/projects.zh-CN.md#evaluation) | [1](docs/posts.zh-CN.md#evaluation) |
| 视觉、生成与图形学 | [15](docs/projects.zh-CN.md#vision) | [22](docs/posts.zh-CN.md#vision) |
| 语言、音频与文档处理 | [13](docs/projects.zh-CN.md#language) | [9](docs/posts.zh-CN.md#language) |
| 游戏、谜题与推理 | [23](docs/projects.zh-CN.md#games) | [7](docs/posts.zh-CN.md#games) |
| 科学计算、表格预测与优化 | [12](docs/projects.zh-CN.md#science) | [8](docs/posts.zh-CN.md#science) |
| 智能体迭代与开发工具 | [24](docs/projects.zh-CN.md#tools) | [1](docs/posts.zh-CN.md#tools) |
| 科研工具与其他应用 | [17](docs/projects.zh-CN.md#applications) | — |
| 短程序挑战与移植 | [54](docs/projects.zh-CN.md#compact) | [23](docs/posts.zh-CN.md#compact) |
| 其他专题清单 | [10](docs/projects.zh-CN.md#indexes) | — |
| 发布预告与边界案例 | [7](docs/projects.zh-CN.md#limited) | [2](docs/posts.zh-CN.md#limited) |

## 哪些细节会改变结论

**同样的初始条件下，反馈帮了多少忙。** [Heuristic Hands](https://github.com/ImDipsy/heuristic-hands) 的定时控制器在 512 次仿真中成功盘球 489 次。加入小指反馈后成功 505 次。[配对记录](docs/EVIDENCE.md#zh) 显示，16 次失败变成成功，没有观察到反向退步。

**策略能看到什么。** [PiPER Heuristics](https://github.com/LIHUA919/piper-heuristics) 读取仿真状态。[2265](https://github.com/brian-muen/2265) 使用 RGB，物体初始朝向范围扩大后，作者[补充了性能下降的结果](https://x.com/brianmuen/status/2138197753528254863)。两者都涉及[五任务挑战](docs/CHALLENGE.md)，但分数没有统一的比较条件。

**改变力矩限制后还有没有优势。** [转笔复算](docs/EVIDENCE.md#pen)显示，每个执行器被限制在 1.0 N·m 时，平滑策略在新一轮 64 次测试中受益明显。调低到 0.75 N·m 时，三种策略全部失败。

**换一批测试是否仍然成立。** [Tiny 2048](https://github.com/neelTheCoder/tiny-2048) 在[第一批全通过](https://x.com/neelahuja123/status/2137975408578482280)后，第二批出现一次失败。[HL-ImageNet](https://github.com/xisen-w/hl-imagenet) 有[早期更正](https://x.com/learningPikachu/status/2054186951616397583)，也记录了后续训练集和验证集的落差。

**真机上还有哪些依赖。** [SO-101](https://xuyangzz.github.io/writing/so101-sim-to-real.html) 用过人工标注的腕部图像和[实机调参](https://x.com/sharpricha65871/status/2138002080921161980)。[CodeTrack](https://github.com/Huy-Quang-Dao/codeTrack) 用程序跟踪动作，演示前后维持站立的则是独立学习策略。

## 核验数据

[七组数据复算](docs/EVIDENCE.md#zh) 使用作者公开的实验记录，未重跑仿真或真机。[X 原帖索引](docs/posts.zh-CN.md) 区分项目发布、回复、质疑和更正，未匹配到具体仓库的项目保留原帖。

```bash
python3 scripts/build.py --check
python3 scripts/recount.py
```

第一条命令校验本地索引。第二条从 GitHub 下载 [110 份固定版本的公开数据](data/checks.csv)，逐份校验摘要并复算，不执行上游项目代码。

[提交项目或更正](https://github.com/Sonder4/Awesome-Heuristic-Learning/issues/new/choose) · [收录标准](docs/METHOD.md#zh) · [完整检索式](data/queries.csv)
