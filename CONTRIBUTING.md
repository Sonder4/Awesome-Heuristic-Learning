# Add a project or correct a record · 补充或更正

[Open an issue](https://github.com/Sonder4/Awesome-Heuristic-Learning/issues/new/choose) in English or Chinese. A link and a short explanation are enough to start. For a correction, include the old claim and the source that changes it.

欢迎用中文或英文[提交线索](https://github.com/Sonder4/Awesome-Heuristic-Learning/issues/new/choose)。请给原帖、代码或论文链接，说明任务、程序如何改动、反馈来自哪里。更正已有记录时请附原说法与新证据。

## Review checklist

- Link the original repository, author post or project site. If only a demo exists, submit the demo and leave the repository blank. Check for an existing entry by repository and status ID.
- Describe the task, edited artifact and feedback. Specify observation access, simulator or hardware, held-out tests and failures when relevant. Attribute each claim.
- Distinguish an implementation from a paper, project page or plan. A license identifier for one repository does not cover linked models or data.
- Keep marketing, personal details, copied posts, access tokens and unverified rankings out of the index. Use concise, original wording.
- Include a fork only when it contributes a distinct experiment, implementation or analysis. One more star or a new timestamp is insufficient evidence of substantive activity.

## Pull requests

1. Edit [projects.csv](data/projects.csv), [posts.csv](data/posts.csv) or [papers.csv](data/papers.csv) in UTF-8. Match the header. For a project, use canonical `owner/repo`, an entry path relative to the repository root, `blob` or `tree`, a full default-branch commit ID and UTC dates. Use the reviewed GitHub license ID, or leave it blank. An empty repository must be marked `plan`.
2. For X, link the original `https://x.com/handle/status/id` and keep statuses as text to avoid losing digits. Use UTC for the date. Verify the author and post. Add a repository link only when there is a specific match. Describe a baseline, project page or third-party critique as such.
3. See [METHOD.md](docs/METHOD.md) and [scripts/build.py](scripts/build.py) for the labels. Keep the two descriptions aligned. If you only have one language, opening an issue is fine.
4. Run the builder to update the ten index documents and both README project directories. Edit introductory text and counts outside the generated directories by hand. The builder owns only the block between `<!-- projects:start -->` and `<!-- projects:end -->` on each home page. Keep the dated snapshot notes consistent. Keep historical evidence pinned when updating a reviewed project.

```bash
python3 scripts/build.py
python3 scripts/build.py --check
python3 scripts/recount.py
```

The first two commands use the local CSV files. The last fetches published evidence, which is needed only for a recount. Run it with `--offline` to reuse a completed download. Python 3.10+ and the standard library are sufficient.

## 中文提交要点

先按仓库全名或 X 帖号去重。说明修改对象、反馈来源、观测权限、仿真或真机条件、测试分母和失败案例。只有演示时可以只附原帖。不要把介绍页标成可复现实验。提交分支项目时请指出新增内容。

直接提交 PR 时编辑 `data/` 下的 CSV，保留完整提交号和原始链接，运行上面的生成和检查命令。两份首页中由 `projects:start` 和 `projects:end` 标出的项目直达区会自动生成。首页导读和统计数字需手动同步。无需上传原始日志或第三方代码。
