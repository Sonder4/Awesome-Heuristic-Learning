# Add a project or correct a record · 补充或更正

[Open an issue](https://github.com/Sonder4/Awesome-Heuristic-Learning/issues/new/choose) in English or Chinese. A link and a short explanation are enough to start. For a correction, include the old claim and the source that changes it.

欢迎用中文或英文[提交线索](https://github.com/Sonder4/Awesome-Heuristic-Learning/issues/new/choose)。请给原帖、代码或论文链接，说明任务、程序如何改动、反馈来自哪里。更正已有记录时请附原说法与新证据。

## Choose one home

Start with the [nine sections](README.md#projects). For example, put a real robot project in 05, a weight-editing study in 06 and an evaluation benchmark in 08. Keep the original author name for historical research. State separately whether an agent used feedback to revise executable software. See the [examples and field guide](docs/TAXONOMY.md).

## Review checklist

- Link the original repository, author post or project site. If only a demo exists, submit the demo and leave the repository blank. Check for an existing entry by repository and status ID.
- Describe the task, edited artifact and feedback. Specify observation access, simulator or hardware, held-out tests and failures when relevant. Attribute each claim.
- Distinguish an implementation from a paper, project page or plan. A license identifier for one repository does not cover linked models or data.
- Keep marketing, personal details, copied posts, access tokens and unverified rankings out of the index. Use concise, original wording.
- Include a fork only when it contributes a distinct experiment, implementation or analysis. One more star or a new timestamp is insufficient evidence of substantive activity.

## Pull requests

1. Edit [projects.csv](data/projects.csv), [posts.csv](data/posts.csv) or [papers.csv](data/papers.csv) in UTF-8. Match the header. For a project, use canonical `owner/repo`, an entry path relative to the repository root, `blob` or `tree`, a full default-branch commit ID and UTC dates. Use the reviewed GitHub license ID, or leave it blank. An empty repository must be marked `plan`.
2. For X, link the original `https://x.com/handle/status/id` and keep statuses as text to avoid losing digits. Use UTC for the date. Verify the author and post. Add a repository link only when there is a specific match. Describe a baseline, project page or third-party critique as such.
3. For each CSV record choose `section` from [taxonomy.py](scripts/taxonomy.py). For a repository, choose its `focus` inside that section, and retain its subject (`topic`), discovery route (`relation`) and release type (`artifact`). Record `usage`, `update`, `loop`, `trace`, `holdout`, `evaluation` and `runtime` independently. Use `unconfirmed` for unknowns and `none` for `evaluation` unless the index independently recounts published files. `basis` is a pinned file path, optionally with a line anchor, or `x/` followed by a matched status ID. Use `public` or `unavailable` for `availability`. See [the review method](docs/METHOD.md). Keep both descriptions aligned.
4. Run the builder for both READMEs and the generated indexes. The home pages keep their hand-written introduction and verification notes. The `projects:start` and `projects:end` markers enclose the auto-generated navigation, counts and directory. Update dated notes when changing a snapshot. Preserve historical evidence pins.
5. The RUA cross-check is optional for unrelated edits. Run `python3 scripts/compare_rua.py` to compare the current project names against the two pinned source lists. If the names change, inspect the match, run it again with `--write` and rebuild.

```bash
python3 scripts/build.py
python3 scripts/build.py --check
python3 -m unittest discover -s scripts
python3 scripts/recount.py --public-only
```

The first three commands generate and check the index offline. The last fetches published evidence, which is needed only for a recount. Run it with `--offline` to reuse a completed download. Python 3.10+ and the standard library are sufficient.

## 中文提交要点

先按仓库全名或 X 帖号去重。说明修改对象、反馈来源、观测权限、仿真或真机条件、测试分母和失败案例。只有演示时可以只附原帖。不要把介绍页标成可复现实验。提交分支项目时请指出新增内容。

直接提交 PR 时编辑 `data/` 下的 CSV，保留完整提交号和原始链接，运行上面的生成和检查命令。两份首页中由 `projects:start` 和 `projects:end` 标出的项目直达区会自动生成。项目数量自动更新，手写导读和历史快照说明需要单独核对。无需上传原始日志或第三方代码。

各条记录选一个主类。仓库还需标明子类、原领域与材料类型。[字段说明](docs/TAXONOMY.md#zh)中把作者用词、修改对象、改写方式、版本记录、测试集和执行依赖分开。测试划分填在 `holdout` 中。没有在本仓库复算时，`evaluation` 填 `none`。其他缺少信息的维度可填 `unconfirmed`。仅有论文、演示或计划时，请写清材料边界。RUA 交叉表只追踪两份固定版本的清单，更新仓库名后可运行 `python3 scripts/compare_rua.py` 复核。
