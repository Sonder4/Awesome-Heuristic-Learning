# Awesome Heuristic Learning

[简体中文](README.zh-CN.md) · [Explicit HL](docs/hl.md) · [All GitHub projects](docs/projects.md) · [X posts](docs/posts.md) · [Demos without a repo](docs/leads.md) · [Papers](docs/papers.md) · [Recount results](docs/EVIDENCE.md) · [Contribute](CONTRIBUTING.md)

A field guide to **Heuristic Learning (HL)**. A coding agent writes a program, observes what happens, then changes the program in response. This collection follows those changes from public discussions to source files, experiments and failures.

**30 December 2026** · [260 GitHub repositories](data/projects.csv) · [153 X posts and replies](data/posts.csv) · [26 papers](data/papers.csv)

Of the 260 repositories, **87** explicitly present HL work, **54** are follow-ups, **109** provide related methods, controls or derivatives, and **10** are curated lists. These are repository counts. Several entries share an experiment. Five entries describe planned work or pending releases. See the [review method and search log](docs/METHOD.md).

## Start here

1. **[Learning Beyond Gradients](https://trinkle23897.github.io/learning-beyond-gradients/)** · [Source](https://github.com/Trinkle23897/learning-beyond-gradients) · [Original post](https://x.com/Trinkle23897/status/2052596837547495549)
   Jiayi Weng introduces the update loop through control problems. Inspect the policies, evaluation and history together.
2. **[Beating Neural Nets with Code](https://trinkle23897.github.io/beating-neural-nets/)** · [Reproduction notes](https://github.com/Trinkle23897/beating-neural-nets/blob/bbf62bc062c414a93d293769867ca0a9adfae2ae/REPRODUCE.md) · [Original post](https://x.com/Trinkle23897/status/2136741783677829219)
   Follow the experiments from classification to Go and pen spinning. Look for fitted constants, external tools and the cost of generating the final program.
3. **[Try to falsify the result](docs/EVIDENCE.md)** · [Policy audit](https://github.com/EZfan/hl-policy-audit) · [Independent verification study](https://arxiv.org/abs/2607.24300)
   Keep a test set out of the editing loop. Check what happens when camera gain, object rotation or friction changes.

## Browse the collection

| Topic | GitHub | X |
| --- | ---: | ---: |
| Origins and reference environments | [4](docs/projects.md#origins) | [4](docs/posts.md#origins) |
| Dual-arm manipulation and the five-task challenge | [20](docs/projects.md#manipulation) | [29](docs/posts.md#manipulation) |
| Robot programs, simulation and real hardware | [26](docs/projects.md#robotics) | [24](docs/posts.md#robotics) |
| Dexterous hands, locomotion and control | [20](docs/projects.md#control) | [23](docs/posts.md#control) |
| Benchmarks, audits and failure analysis | [15](docs/projects.md#evaluation) | [1](docs/posts.md#evaluation) |
| Vision, generation and graphics | [15](docs/projects.md#vision) | [22](docs/posts.md#vision) |
| Language, audio and documents | [13](docs/projects.md#language) | [9](docs/posts.md#language) |
| Games, puzzles and reasoning | [23](docs/projects.md#games) | [7](docs/posts.md#games) |
| Science, tabular prediction and optimization | [12](docs/projects.md#science) | [8](docs/posts.md#science) |
| Agent loops and development tools | [24](docs/projects.md#tools) | [1](docs/posts.md#tools) |
| Research and applied systems | [17](docs/projects.md#applications) | — |
| Compact program challenge and ports | [54](docs/projects.md#compact) | [23](docs/posts.md#compact) |
| Other curated collections | [10](docs/projects.md#indexes) | — |
| Announcements and boundary cases | [7](docs/projects.md#limited) | [2](docs/posts.md#limited) |

## What changes the conclusion?

**Matched starting states.** In [Heuristic Hands](https://github.com/ImDipsy/heuristic-hands), a timed controller kept two balls moving in **489/512** simulations. Adding little-finger feedback raised this to **505/512**. The [paired records](docs/EVIDENCE.md#wuji) show 16 recoveries and no regressions on those starts.

**Observation access.** [PiPER Heuristics](https://github.com/LIHUA919/piper-heuristics) reads simulator state. [2265](https://github.com/brian-muen/2265) uses RGB. Its author [reported a drop](https://x.com/brianmuen/status/2138197753528254863) when object rotations widened. Both belong in a survey of the [five-task challenge](docs/CHALLENGE.md), but their scores answer different questions.

**A different force limit.** In [the pen-spinning study](docs/EVIDENCE.md#pen), smoothing helped on 64 new drops at a simulated cap of 1.0 N·m per actuator. At 0.75 N·m, all three controllers failed every test.

**A second test.** [Tiny 2048](https://github.com/neelTheCoder/tiny-2048) reports a failure in its second batch after a [perfect first batch](https://x.com/neelahuja123/status/2137975408578482280). [HL-ImageNet](https://github.com/xisen-w/hl-imagenet) records an [early correction](https://x.com/learningPikachu/status/2054186951616397583) and a later training–validation gap.

**Hardware details.** [SO-101](https://xuyangzz.github.io/writing/so101-sim-to-real.html) used human-labeled wrist images and [real-arm tuning](https://x.com/sharpricha65871/status/2138002080921161980). [CodeTrack](https://github.com/Huy-Quang-Dao/codeTrack) separates a programmed motion tracker from the learned standing policy used before and after the demonstration.

## Check the data

[Seven recounts](docs/EVIDENCE.md) cover published experiment records. These checks do not rerun robot simulations or validate the authors’ broader claims. The [X index](docs/posts.md) includes releases, replies, critiques and corrections. A post without a confirmed repository keeps its original link.

```bash
python3 scripts/build.py --check
python3 scripts/recount.py
```

The first command validates the local index. The second downloads [110 pinned data files](data/checks.csv) from public GitHub repositories, checks their hashes and recalculates the reported counts. No external project code runs.

[Suggest a missing project or correction](https://github.com/Sonder4/Awesome-Heuristic-Learning/issues/new/choose) · [Review criteria](docs/METHOD.md) · [Search queries](data/queries.csv)
