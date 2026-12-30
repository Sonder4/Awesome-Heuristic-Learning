# Review method · 收录方法

[Home](../README.md) · [中文说明](#zh) · [Search log](../data/queries.csv) · [Classification](TAXONOMY.md) · [Contributing](../CONTRIBUTING.md)

## Scope

The starting point is Jiayi Weng’s [definition of HL](https://github.com/Trinkle23897/learning-beyond-gradients/blob/7cff1ca13f6e41c63ac283e3c4ba5c10cb850b15/learning-beyond-gradient.en.md). In this line of work, agents revise executable artifacts in response to feedback. We look for a concrete task, an editable artifact, observations or evaluation criteria, and evidence of revision. For incomplete releases we state what can be inspected.

**Classify the stage, then the release.** Start with [the nine sections](../README.md#projects) and [the field definitions](TAXONOMY.md). The [author terminology](hl.md) and [agent revision](loops.md) registers answer different questions. Their intersection is a navigation aid, with no claim of independent replication. A named project can be a protocol or a plan.

**Historical discovery labels.** We retain `relation` to reconstruct how the original index identified an item. Use `usage` for reviewed author language, `loop` for the mechanism, and `artifact` for what is public. Rechecking can turn an older `hl` discovery tag into a citation-only attribution, or reveal an explicit component inside a follow-up.

| Original relationship | Discovery rule |
| --- | --- |
| `hl` | The project, its title or a linked release explicitly uses HL as a framing for the work. This includes tools, reports and stated plans. |
| `response` | A follow-up, reconstruction, experiment or analysis tied to the essays, their challenges or specific programs. |
| `related` | A complementary method, comparator, derivative, dependency or compact program with a traceable connection. Do not infer the researchers call their work HL. |
| `index` | A discovery aid. The linked items still need individual checks. |

The editor assigns one primary relationship. The labels can overlap conceptually. An adapted implementation can be tagged as a follow-up even if it mentions HL. The artifact field distinguishes `code`, `tool`, `audit`, `protocol`, `report`, `baseline`, `list` and `plan`. A plan concerns the relevant experiment. Its host repository may contain other code.

Exclude bare acronym matches, classroom material about heuristic pedagogy, ordinary heuristic choices in unrelated software, and work solely on neural search heuristics. The compact-program group in section 07 traces [the MNIST challenge](https://x.com/MilesCranmer/status/2137236204248764563) and related experiments. It is an adjacent lineage. Small programs can contain fitted parameters, depend on learned teachers or require substantial libraries.

## Search and evidence

**Classification review on 30 December 2026 UTC.** We preserved 260 prior records and added 11 primary-source repositories through targeted reading, along with 12 arXiv identifiers. The current [project data](../data/projects.csv) cover 271 records, of which 270 had a public repository page. Of those, 269 have an accessible pinned artifact and one is empty. The [RoboDojo HL record](EVIDENCE.md#robodojo) was unavailable on recheck. The same repository ID now resolves the former CoreSheep/lenat link to [CoreSheep/trinkle](https://github.com/CoreSheep/trinkle). Older result hashes and the [original query log](../data/queries.csv) are unchanged. All 153 post IDs and account handles also matched a fresh public oEmbed check. This checks identity and availability at the time, not the content of performance claims.

The supplemental repositories cover [early program search](projects.md#history), [robot-use agents](projects.md#rua), [rehearsal](projects.md#real2sim), [rewards and weight editing](projects.md#neural) and [robot-use benchmarks](projects.md#robot-eval). [38 arXiv entries](papers.md) are linked by identifier. The [RUA comparison](rua.md) checks two fixed bibliographies, separately from the ten discovery lists below. It looks for GitHub links in a README, so it misses unlinked and renamed code. A common name alone gives no method or performance evidence.

**Original discovery pass on 30 December 2026 UTC.** These figures refer to the search that produced the first 260 records, before the supplemental review. The [GitHub query log](../data/queries.csv) records 126 repository searches and 12 code searches. There are 137 distinct query strings across 138 runs, including a refresh of the current-day search. The queries cover names, descriptions, READMEs, topics, source mentions, English and Chinese terms, spelling variants, challenge names, authors and forks. Broad searches use dates around the original essays and community activity. Exact terminology also has unrestricted queries.

- The union of returned records contained **5,462 distinct external repository names**, including 414 forks. This pool includes ambiguous matches. Names and descriptions were screened first. Across searches and link-following, **1,688 public READMEs** were retrieved for further filtering. This was not a line-by-line audit of every repository.
- **238 of the 260** retained repositories appeared in that search union, counting a renamed repository under its original search name. The remaining 22 came from following links, papers, threads and project pages. One row represents one canonical repository. A paper and a linked repository can describe the same work. Identical mirrors and ordinary forks are normally skipped. Separate variants must add an implementation, analysis, data or other material.
- GitHub code queries count matching files, while repository queries count repositories. Result sets overlap. Search ranks may move during pagination, including in the broad `HL` queries. The date-bounded retries are logged. The totals column records the service response, and the distinct column records the names actually returned per query. Do not sum those columns across searches.
- Every included GitHub repository was checked for public visibility. The reviewed entry paths were checked against commit trees in **259 repositories**. One empty repository is marked planned. Commit dates identify versions, not the age of an idea or proof of active maintenance. License IDs are advisory metadata. No detected license does not imply permission to reuse.
- X discovery used public search indexes, public mirror pages, original threads and reply chains, author pages and project references. Search terms included `Trinkle23897`, `Heuristic Learning`, `启发式学习`, `翁家翌`, `Beating Neural Nets with Code`, `solved JEPA`, `5KB`, `MuJoCo`, `sim2real`, `pen spinning`, `CIFAR`, `Atari` and `MilesCranmer`. Every published handle and status ID was checked against [X’s public oEmbed endpoint](https://publish.x.com/oembed?url=https%3A%2F%2Ftwitter.com%2FTrinkle23897%2Fstatus%2F2136741783677829219). A mirror-only result returning 404 from X was excluded. Dates are UTC days decoded from status IDs.
- The [X index](posts.md) includes **153 distinct status IDs from 70 accounts**. Of these, 95 link to 40 distinct GitHub repositories. The others include demonstrations, discussion, challenges and critiques without a matched or applicable repository. Four posts are tentative leads. A verified post establishes what was posted, not its performance. Replies are kept when they add a source, a test, a correction or a substantive limitation.
- The first 26 arXiv records were checked for titles and identifiers. An arXiv record alone says nothing about peer review or code availability. See [the seven published-data checks](EVIDENCE.md) for what was independently counted.

**Coverage limits.** Private, deleted, newly indexed or unindexed work can be missing. Neither platform exposes a complete public census through these searches. Source links are preferred over copied material. No external code, videos, private conversation history, model weights or raw post texts are bundled.

The [AHL Studio paper](https://arxiv.org/abs/2609.16065) is included in the literature table. Its cited repository was not publicly retrievable at the snapshot, so no implementation is counted.

## Collection update checks · 专题清单更新核查

For each of the ten discovery lists, we sampled an actual content addition between 1 and 30 December 2026 UTC. This is one qualifying change, not necessarily the latest commit. Star refreshes, formatting and citation-only edits do not count. Older individual experiments remain eligible. The window applies only to discovery lists.

十份清单各选一条在 2026 年 12 月 1 日至 30 日间可核对的新增内容。只刷新星标、调整格式或更新署名的提交不计入。该时间窗只用于选择聚合清单，历史实验仍然收录。

| Collection · 清单 | Example change · 提交 | Material · 实质内容 |
| --- | --- | --- |
| [LV-Robotics-Lab/awesome-heuristic-learning](https://github.com/LV-Robotics-Lab/awesome-heuristic-learning) | [2026-12-30](https://github.com/LV-Robotics-Lab/awesome-heuristic-learning/commit/39c27f82ade6495fd5a7c76476609bdb94fb7115) | Paired hand trials and G1 control · 配对灵巧手试验与 G1 控制 |
| [Ryanhu2001/awesome-heuristic-learning](https://github.com/Ryanhu2001/awesome-heuristic-learning) | [2026-12-26](https://github.com/Ryanhu2001/awesome-heuristic-learning/commit/9cf98b7f02a52d94a3a6b887aaafdf72a08128d0) | Benchmark protocols including EvoPolicyGym · 包含 EvoPolicyGym 的评测协议 |
| [guozihang/awesome-heuristic-learning](https://github.com/guozihang/awesome-heuristic-learning) | [2026-12-29](https://github.com/guozihang/awesome-heuristic-learning/commit/c8ceac1db1450faac18f1436d38598e12479d019) | Community demonstrations and the second essay · 社区演示与第二篇原文 |
| [lyra-one/awesome-heuristic-learning](https://github.com/lyra-one/awesome-heuristic-learning) | [2026-12-29](https://github.com/lyra-one/awesome-heuristic-learning/commit/c2586152f9af3bcf37bcc0aae9dafebef32bde9b) | Pen-spinning policy and extraction updates · 转笔程序与文档抽取更新 |
| [qianjinhao/awesome-hl-experiments](https://github.com/qianjinhao/awesome-hl-experiments) | [2026-12-30](https://github.com/qianjinhao/awesome-hl-experiments/commit/d90a834bd69be62fc77233d55aece159820ee332) | Wuji Hand and Pong trial references · Wuji Hand 与 Pong 实验来源 |
| [Tesla-SHT/awesome-solved-jepa](https://github.com/Tesla-SHT/awesome-solved-jepa) | [2026-12-30](https://github.com/Tesla-SHT/awesome-solved-jepa/commit/42314ccd39d41d4e38589be3b194e6d0ef98680e) | New manipulation implementations and resources · 新增操作实现与材料 |
| [paperpaper886/mnist-byte-golf-bench](https://github.com/paperpaper886/mnist-byte-golf-bench) | [2026-12-29](https://github.com/paperpaper886/mnist-byte-golf-bench/commit/a3102e19e7650c58f7e3ac152a5a076ed6c72168) | New digit-program entries with byte counts · 新增短程序与字节数 |
| [liuxjerry/awesome-frontier-models-as-robot-policies](https://github.com/liuxjerry/awesome-frontier-models-as-robot-policies) | [2026-12-30](https://github.com/liuxjerry/awesome-frontier-models-as-robot-policies/commit/de25c256199403cf9268df8322a32614b17187a5) | Humanoid whole-body operation papers · 人形全身操作等新论文 |
| [OpenDCAI/Coding2Anything](https://github.com/OpenDCAI/Coding2Anything) | [2026-12-11](https://github.com/OpenDCAI/Coding2Anything/commit/9a5ec32e9d56a4cb2a3251d774655e67fe9a63b5) | Three new studies of executable generation · 三项可执行程序生成研究 |
| [acensia/awesome-physical-harness](https://github.com/acensia/awesome-physical-harness) | [2026-12-29](https://github.com/acensia/awesome-physical-harness/commit/0e01106fa31aa7a408369876942c03bb9fe235a2) | Robot policy survey and review interface · 机器人策略综述和检索界面 |

## Discovery credits

We cross-checked public references in [LV Robotics Lab](https://github.com/LV-Robotics-Lab/awesome-heuristic-learning), [Ryanhu2001](https://github.com/Ryanhu2001/awesome-heuristic-learning), [guozihang](https://github.com/guozihang/awesome-heuristic-learning), [lyra-one](https://github.com/lyra-one/awesome-heuristic-learning), [qianjinhao](https://github.com/qianjinhao/awesome-hl-experiments) and [Tesla-SHT](https://github.com/Tesla-SHT/awesome-solved-jepa). The classification, descriptions and checks here are specific to this index.

<a id="zh"></a>

## 中文说明

从翁家翌的[原文定义](https://github.com/Trinkle23897/learning-beyond-gradients/blob/7cff1ca13f6e41c63ac283e3c4ba5c10cb850b15/learning-beyond-gradient.md)出发，重点查四件事。任务是什么，修改了什么，反馈从哪里来，哪一轮改动留下了证据。主目录按[九个研究问题](../README.zh-CN.md#projects)归类，原领域仍可筛选。`relation` 保留最初的发现方式。作者是否使用 HL 看 `usage`，实际改写机制看 `loop`，公开了什么看 `artifact`。同一项目可能在某个阶段采用 HL，又在另一阶段训练神经策略。详见[分类判据](TAXONOMY.md#zh)、[作者用词](hl.zh-CN.md)和[智能体改写](loops.zh-CN.md)。

**本次重整。** 保留原 260 条记录，按原论文与项目页定向补充 11 个仓库和 12 个 arXiv 编号。现有 [271 条仓库记录](../data/projects.csv)、[38 篇 arXiv 论文](papers.zh-CN.md)。其中 270 个仓库可公开访问，269 个有可访问的固定版本材料，1 个为空。另 1 个 [RoboDojo HL](EVIDENCE.md#robodojo) 复核时无法公开访问。CoreSheep 的仓库编号确认原 lenat 已更名为 [trinkle](https://github.com/CoreSheep/trinkle)。原复算摘要及检索日志未改动。复查时 153 条 X 记录的帖号与账号都能通过公开嵌入接口核对，这只能说明当时原帖可访问且身份匹配。

[两份 RUA 清单对照](rua.zh-CN.md)按固定版本 README 中的 GitHub 链接匹配，和下列十份资料清单的更新筛选分开。不同的 URL、仓库改名或没有链接的论文都可能漏匹配。共同收录不能证明采用了同一种方法。

**初次检索记录。** 以下统计仅对应原 260 条，未把本次定向补充混入历史检索。

截至 2026 年 12 月 30 日，GitHub 的 126 次仓库检索和 12 次代码检索共返回 5,462 个不同的外部仓库名，包含 414 个分支仓库。第一轮先看名称和简介，后续检索及沿链接追踪共获取 1,688 份公开 README。138 次检索包含 137 个不同的检索式和一次当日复查。首批 260 个仓库中有 238 个来自查询并集，其余 22 个来自交叉追踪。仓库改名后，检索记录按原名计数，当前链接采用新仓库名。未逐行审计全部仓库。259 个仓库的入口已固定到具体提交并核对路径，另有一个空仓库标注为待发布。提交日期只用于定位版本，不能仅凭最新提交就认定项目仍在维护。

X 通过公开搜索、可访问镜像、作者主页、回复和仓库反向链接发现候选。最终 153 个帖号均通过 X 官方公开嵌入接口核对，来自 70 个账号。95 条关联到 40 个仓库。剩余条目有些只提供演示，有些属于提问、挑战或质疑。4 条证据较弱的内容单列为线索。一条镜像可见、官方返回 404 的记录未纳入。每条帖子按编号去重，日期为 UTC。

不收录仅有 HL 缩写、教学法、普通手写启发式或纯搜索启发函数学习的无关结果。第 07 类中的短程序只用于追踪相关挑战和衍生实现。未收录到某个仓库不代表其不存在。项目名称、论文标题和作者原帖是可追踪的公开来源，性能结论仍需回到实验条件。
