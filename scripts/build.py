"""Build the English and Chinese Markdown index from reviewed UTF-8 CSV files."""
from __future__ import annotations

import argparse
import csv
import re
import sys
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
TOPICS = {
    "origins": ("Original work and reference environments", "源头工作与参考环境"),
    "manipulation": ("Dual-arm manipulation and the five-task challenge", "双臂操作与五任务挑战"),
    "robotics": ("Robot programs, simulation and real hardware", "机器人程序、仿真与真机"),
    "control": ("Dexterous hands, locomotion and control", "灵巧手、步态与运动控制"),
    "evaluation": ("Benchmarks, audits and failure analysis", "评测、审计与失败分析"),
    "vision": ("Vision, generation and graphics", "视觉、生成与图形学"),
    "language": ("Language, audio and document processing", "语言、音频与文档处理"),
    "games": ("Games, puzzles and reasoning", "游戏、谜题与推理"),
    "science": ("Science, tabular prediction and optimization", "科学计算、表格预测与优化"),
    "tools": ("Agent loops and development tools", "智能体迭代与开发工具"),
    "applications": ("Research and applied systems", "研究工具与其他应用"),
    "compact": ("Adjacent work on compact programs", "附录 · 短程序及其衍生实现"),
    "indexes": ("Other curated collections", "其他专题清单"),
    "limited": ("Announcements and boundary cases", "发布预告与边界案例"),
}
TYPES = {
    "code": ("Code", "实现"), "tool": ("Tool", "工具"), "report": ("Report", "报告"),
    "protocol": ("Protocol", "协议"), "plan": ("Planned", "待发布"),
    "audit": ("Audit", "分析"), "baseline": ("Baseline", "基线"), "list": ("List", "清单"),
}
RELATIONS = {
    "hl": ("Explicit HL", "明确提及 HL"),
    "response": ("Follow-up", "关联实验"),
    "related": ("Related", "相邻方向"),
    "index": ("Index", "资料清单"),
}
KINDS = {
    "test": ("Results", "结果"), "context": ("Context", "背景"), "caveat": ("Caveat", "限制"),
    "critique": ("Critique", "质疑"), "correction": ("Correction", "更正"),
    "source": ("Source", "材料"), "release": ("Release", "发布"), "demo": ("Demo", "展示"),
    "challenge": ("Challenge", "挑战"), "roundup": ("Roundup", "汇总"), "method": ("Method", "方法"),
    "baseline": ("Baseline", "基线"), "lead": ("Lead", "线索"),
}
PREFIX = "https://github.com/"


def load(name):
    with (ROOT / f"data/{name}.csv").open(encoding="utf-8", newline="") as file:
        rows = list(csv.DictReader(file))
    for n, row in enumerate(rows, start=2):
        check(None not in row and None not in row.values(), f"Column count at {name}:{n}")
        for value in row.values():
            check(value == value.strip() and "\n" not in value, f"Whitespace at {name}:{n}")
            check(not value.startswith(("=", "+", "-", "@")), f"Unsafe CSV cell at {name}:{n}")
    return rows


def check(ok, error):
    if not ok:
        raise ValueError(error)


def day(s):
    return datetime.strptime(s, "%Y-%m-%d").date()


def post_id(row):
    return row["url"].rsplit("/", 1)[-1]


def validate(projects, posts, papers, queries, checks):
    repos = {p["repo"]: p for p in projects}
    check(len({p.lower() for p in repos}) == len(projects), "Duplicate repo")
    ids = {x["arxiv"] for x in papers}
    check(len(ids) == len(papers), "Duplicate arXiv identifier")
    for x in papers:
        check(re.fullmatch(r"[0-9]{4}\.[0-9]{4,5}", x["arxiv"]) and x["title"], x)
    for p in projects:
        k = p["repo"]
        check(re.fullmatch(r"[\w.-]+/[\w.-]+", k) and ".." not in k, k)
        check(p["topic"] in TOPICS and p["artifact"] in TYPES and p["relation"] in RELATIONS, k)
        check((p["relation"] == "index") == (p["artifact"] == "list"), k)
        check(not p["arxiv"] or p["arxiv"] in ids, k)
        check(p["description"] and p["description_zh"], k)
        day(p["checked"])
        if p["commit"]:
            check(re.fullmatch("(?:[a-f0-9]{40}|[a-f0-9]{64})", p["commit"]), k)
            check(p["entry_type"] in ("tree", "blob") and p["entry"] and ".." not in p["entry"], k)
            check(day(p["commit_date"]) <= day(p["checked"]), k)
        else:
            check(p["artifact"] == "plan" and not any(p[a] for a in ("entry", "entry_type", "commit_date")), k)
    check(len(set(map(post_id, posts))) == len(posts), "Duplicate status ID")
    for p in posts:
        check(re.fullmatch(r"https://x\.com/\w{1,15}/status/\d{16,20}", p["url"]), p["url"])
        check(p["topic"] in TOPICS and p["kind"] in KINDS, p)
        check(not p["repo"] or p["repo"] in repos, p)
        check(p["summary"] and p["summary_zh"] and p["project"], p)
        ts = ((int(post_id(p)) >> 22) + 1288834974657) / 1000
        check(datetime.fromtimestamp(ts, timezone.utc).date() == day(p["date_utc"]) <= day(p["checked"]), p)
    check(len({(q["query"], q["type"], q["utc"]) for q in queries}) == len(queries), "Duplicate query")
    for q in queries:
        check(q["type"] in ("code", "repositories") and q["query"], q)
        check(0 <= int(q["unique_repositories"]) <= int(q["search_total"]), q)
        datetime.strptime(q["utc"], "%Y-%m-%dT%H:%M:%SZ")
    check(len({(x["repo"], x["path"]) for x in checks}) == len(checks), "Duplicate check")
    for x in checks:
        check(x["repo"] in repos and x["commit"] == repos[x["repo"]]["commit"], x)
        check(re.fullmatch("[a-f0-9]{64}", x["sha256"]) and int(x["size"]) > 0, x)


def format_text(value):
    return value.replace("&", "&amp;").replace("|", "&#124;").replace("<", "&lt;").replace(">", "&gt;").replace("[", "&#91;").replace("]", "&#93;")


def repo_name(k):
    owner, name = k.split("/")
    if len(name) > 48:
        name = name[:39].rstrip("-_") + "…"
    return format_text(f"{owner}/{name}")


def entry_url(p):
    return PREFIX + p["repo"] + "/" + p["entry_type"] + "/" + p["commit"] + "/" + quote(p["entry"])


def document(cn, projects, posts, papers):
    def tr(en, zh):
        return zh if cn else en

    def table(labels):
        return ["", "| " + " | ".join(labels) + " |", "| " + " | ".join(["---"] * len(labels)) + " |"]

    def link(k):
        return f"[{repo_name(k)}]({PREFIX}{k})"

    def post_link(p):
        return "[@" + p["url"].split("/")[3] + "](" + p["url"] + ")"

    lang = int(cn)
    suffix = ".zh-CN" if cn else ""
    other = "" if cn else ".zh-CN"
    home = f"../README{suffix}.md"
    dest = f"projects{suffix}.md"
    xdest = f"posts{suffix}.md"
    prows, xrows, papers_by_id, xrefs = (defaultdict(list) for _ in range(4))
    for row in projects:
        prows[row["topic"]].append(row)
        if row["arxiv"]:
            papers_by_id[row["arxiv"]].append(row["repo"])
    for row in posts:
        xrows[row["topic"]].append(row)
        if row["repo"]:
            xrefs[row["repo"]].append(row)

    def title(file, name):
        return [f"# {name}", "", f"[{tr('Home', '首页')}]({home}) · [{tr('中文','English')}]({file}{other}.md) · "
                f"[{tr('GitHub index', 'GitHub 目录')}]({dest}) · [X]({xdest}) · "
                f"[{tr('Papers', '论文')}](papers{suffix}.md) · [{tr('Review method','筛选方法')}](METHOD.md)", ""]

    def nav(rows):
        return [" · ".join(f"[{TOPICS[t][lang]} ({len(rows[t])})](#{t})" for t in TOPICS if rows[t]), ""]

    a = title("projects", tr("GitHub projects", "GitHub 项目目录"))
    a.extend([tr(f"{len(projects)} repositories. Each name opens the current repository. The artifact link opens the reviewed commit. Related work and plans have separate labels.",
                 f"共 {len(projects)} 个仓库。项目名指向当前仓库，材料链接固定到核对版本。相邻工作和预告有单独标签。"),
              "", tr("**Explicit HL** uses the label in the project or linked release. **Follow-up** responds to an essay, challenge or experiment. **Related** covers comparable methods, dependencies and controls. These labels describe provenance, not validation.",
                     "**明确提及 HL** 表示项目或关联发布使用了该名称。**关联实验** 回应原文、挑战或已有实验。**相邻方向** 包含相关方法、依赖和对照。标签只说明来源关系，无法证明实验效果。"),
              "", tr("License IDs are GitHub metadata. A dash means no detected ID or a nonstandard license. Inspect upstream terms before reuse.",
                     "许可证标识取自 GitHub 元数据，横线表示未识别或非标准许可，复用前请查看上游说明。"), ""])
    a += [tr(f"[Explicit HL only](hl{suffix}.md) · [Demos without a matched repository](leads{suffix}.md)",
             f"[仅看明确提及 HL 的条目](hl{suffix}.md) · [未匹配仓库的项目与演示](leads{suffix}.md)"), ""]
    a += nav(prows)
    b = title("posts", tr("X posts and replies", "X 帖子与回复"))
    b += [tr(f"{len(posts)} distinct status IDs from {len({x['url'].split('/')[3].lower() for x in posts})} accounts. The author links open the original posts. Dates use UTC. Entries are summarized, not quoted.",
             f"共 {len(posts)} 个不同帖号，来自 {len({x['url'].split('/')[3].lower() for x in posts})} 个账号。点击作者跳到原帖。日期按 UTC 统计，内容为编者摘要。"), "",
          tr("A repository may be a comparison, a project page or a code release. A blank association means no specific repository was confirmed or applicable. The same project can have several posts. A lead needs further evidence.",
             "仓库可能是基线、项目页或代码发布。横线表示未确认或不适用。一个项目可有多条帖子，标作线索的内容尚缺关键证据。"), "",
          tr("The links were checked against X’s public oEmbed service. Display and login requirements can change. One post can discuss several artifacts. The association points to the main one.",
             "已通过 X 官方公开嵌入接口核对原帖链接，后续可见性和登录要求可能变化。涉及多份材料的帖子链接到主要相关仓库。"), ""]
    b += [tr(f"[Browse demos awaiting a repository match](leads{suffix}.md)",
             f"[只看待匹配仓库的演示与实验](leads{suffix}.md)"), ""]
    b += nav(xrows)
    for topic in TOPICS:
        heading = [f'<a id="{topic}"></a>', "", "## " + TOPICS[topic][lang]]
        if prows[topic]:
            a += heading
            if topic == "compact":
                a += ["", tr("This branch traces a compact digit-program challenge and its derivatives. A port, a compressed representation or a low byte count alone does not establish an HL loop.",
                             "这里追踪短数字识别程序及衍生项目。移植、压缩或体积小本身不能证明存在 HL 闭环。")]
            if topic == "manipulation":
                a += ["", tr("JEPA here often refers to the letters on a table. Solving a reconstructed scene does not verify a learned world model. Scene geometry, observation access and what counts toward program size vary.",
                             "这里的 JEPA 常指桌面上的四个字母。完成重建场景无法验证学习型世界模型。各项目的几何、观测权限和代码计量范围不同。")]
            a += table(tr(["Repository", "Relation", "What to inspect", "Snapshot · license", "Sources"],
                          ["仓库", "关系", "看什么", "核对版本 · 许可", "来源"]))
            for p in prows[topic]:
                k = p["repo"]
                name = link(k)
                rel = RELATIONS[p["relation"]][lang]
                summary = format_text(p["description_zh" if cn else "description"])
                art = TYPES[p["artifact"]][lang]
                lic = p["license_id"] if p["license_id"] not in ("", "NOASSERTION") else "—"
                ref = f"[{art} · {p['commit_date']}]({entry_url(p)})<br>{lic}" if p["commit"] else art
                refs = [f"[arXiv](https://arxiv.org/abs/{p['arxiv']})"] if p["arxiv"] else []
                related = sorted(xrefs[k], key=lambda x: (x["kind"] not in ("release","demo"), int(post_id(x))))
                refs.extend(f"[X{n}]({r['url']})" for n,r in enumerate(related,1))
                refs = " · ".join(refs) or "—"
                a.append(f"| {name} | {rel} | {summary} | {ref} | {refs} |")
            a += [""]
        if xrows[topic]:
            b += heading
            b += table(tr(["UTC", "Original", "Role", "Project and evidence", "GitHub"],
                          ["UTC 日期", "原帖", "类型", "项目与证据", "GitHub"]))
            for p in sorted(xrows[topic], key=lambda r: (r["repo"] or "~",r["url"].split("/")[3].lower(),int(post_id(r)))):
                project = format_text(p["project"])
                summary = format_text(p["summary_zh" if cn else "summary"])
                repo = link(p["repo"]) if p["repo"] else "—"
                b.append(f"| {p['date_utc']} | {post_link(p)} | {KINDS[p['kind']][lang]} | **{project}** · {summary} | {repo} |")
            b += [""]
    c = title("papers", tr("Research papers", "论文索引"))
    c += [tr("Use the identifier to check the abstract, authors and version history. Links can point to related tools or project sites. A dash means this index has no matched repository.",
             "点击编号查看摘要、作者及版本记录。关联项可能是配套工具或项目页，横线表示本索引尚未匹配仓库。")]
    c += table(tr(["arXiv", "Paper", "Linked resources"], ["arXiv", "论文", "关联材料"]))
    for p in sorted(papers, key=lambda x:x["arxiv"],reverse=True):
        aid = p["arxiv"]
        links = "<br>".join(map(link,papers_by_id[aid])) or "—"
        c.append(f"| [{aid}](https://arxiv.org/abs/{aid}) | {format_text(p['title'])} | {links} |")
    leads = defaultdict(list)
    for row in sorted(posts, key=lambda x: int(post_id(x))):
        if not row["repo"]:
            key = row["topic"], row["url"].split("/")[3]
            leads[key].append(row)
    primary = {"demo", "test", "lead", "release"}
    leads = {k:v for k,v in leads.items() if any(p["kind"] in primary for p in v)}
    lead_page = title("leads", tr("Demos awaiting a repository match", "待匹配仓库的演示与实验"))
    lead_page += [tr(f"Grouped by topic and author, these {len(leads)} threads and author groups point to demonstrations, tests or tentative leads. A post may include source text even if a repository was not located. Related replies appear next to it.",
                     f"按主题和账号汇总为 {len(leads)} 组，含演示、测试及尚待确认的线索。有些原帖直接给出程序片段。未匹配到仓库不代表作者没有公开代码，相关回复一并列出。"),
                  "", tr("These are a subset of the X index. They do not add to the repository or post totals. Use [the contribution guide](../CONTRIBUTING.md) to suggest a matching source.",
                         "这些条目取自 X 索引，不计入额外仓库或帖子。发现对应的一手仓库时，欢迎[补充链接](../CONTRIBUTING.md)。")]
    for topic in TOPICS:
        rows = [v for k,v in leads.items() if k[0] == topic]
        if not rows:
            continue
        lead_page += ["", "## " + TOPICS[topic][lang]]
        lead_page += table(tr(["Original", "Project", "Evidence", "Other posts"],
                              ["原帖", "项目", "已有证据", "同主题补充"]))
        for related in rows:
            p = next(x for x in related if x["kind"] in primary)
            summary = format_text(p["summary_zh" if cn else "summary"])
            name = format_text(p["project"])
            if p["kind"] == "lead":
                name += tr(" (unconfirmed)", "（线索）")
            refs = " · ".join(f"[{KINDS[r['kind']][lang]}]({r['url']})" for r in related if r != p)
            lead_page.append(f"| {post_link(p)} | {name} | {summary} | {refs or '—'} |")
    explicit = defaultdict(list)
    for row in projects:
        if row["relation"] == "hl":
            explicit[row["artifact"]].append(row)
    core = title("hl", tr("Explicit Heuristic Learning projects", "明确以 HL 介绍的项目"))
    n = sum(map(len, explicit.values()))
    core += [tr(f"**{n} repositories** grouped by what is public. The name is a discovery criterion. Some projects contain a complete revision history, while others publish a policy, a protocol or a plan. The full index also includes follow-ups that use different terminology.",
                f"**{n} 个仓库**，按实际发布的材料分类。名称只是查找依据。有的仓库提供完整的改写过程，有的只有策略、协议或计划。完整目录还包含使用其他术语的关联实验。"), ""]
    core += [" · ".join(f"[{label[lang]} ({len(explicit[k])})](#{k})"
                        for k, label in TYPES.items() if explicit[k]), ""]
    for kind in TYPES:
        if not explicit[kind]:
            continue
        core += [f'<a id="{kind}"></a>', "", "## " + TYPES[kind][lang]]
        core += table(tr(["Project", "Topic", "What to inspect", "Reviewed entry"],
                         ["项目", "领域", "看什么", "核查入口"]))
        for p in explicit[kind]:
            k, t = p["repo"], p["topic"]
            en = format_text(p["description_zh" if cn else "description"])
            ref = f"[{p['commit_date']}]({entry_url(p)})" if p["commit"] else "—"
            core.append(f"| {link(k)} | [{TOPICS[t][lang]}]({dest}#{t}) | {en} | {ref} |")
        core += [""]
    return {dest:a, xdest:b, f"papers{suffix}.md":c, f"leads{suffix}.md":lead_page,
            f"hl{suffix}.md":core}


def check_homepages(projects, posts, papers, checks):
    topics = {"projects": Counter(r["topic"] for r in projects),
              "posts": Counter(r["topic"] for r in posts)}
    for suffix in ("", ".zh-CN"):
        page = ROOT / f"README{suffix}.md"
        text = page.read_text(encoding="utf-8")
        for group, records in (("projects", projects), ("posts", posts), ("papers", papers), ("checks", checks)):
            check(re.search(rf"\[{len(records)} [^\]]+\]\(data/{group}\.csv\)", text),
                  f"Check {group} count in {page.name}")
        for count in Counter(r["relation"] for r in projects).values():
            check(f"**{count}{' 个' if suffix else ''}**" in text, f"Review category totals in {page.name}")
        for group, counter in topics.items():
            for topic, count in counter.items():
                check(f"[{count}](docs/{group}{suffix}.md#{topic})" in text,
                      f"Check {topic} count in {page.name}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Validate without changing files")
    args = parser.parse_args()
    projects, posts, papers, queries, checks = (load(t) for t in ("projects","posts","papers","queries","checks"))
    validate(projects,posts,papers,queries,checks)
    if args.check:
        check_homepages(projects, posts, papers, checks)
    stale = []
    for cn in (False, True):
        for name, lines in document(cn,projects,posts,papers).items():
            f = ROOT / "docs" / name
            data = ("\n".join(lines).rstrip() + "\n").encode()
            if not f.is_file() or data != f.read_bytes():
                if args.check:
                    stale.append(name)
                else:
                    f.write_bytes(data)
    if stale:
        sys.exit(f"Out of date: {stale}. Run python3 scripts/build.py")
    print(f"{len(projects)} repos, {len(posts)} posts, {len(papers)} papers, {len(queries)} queries, {len(checks)} evidence files.")
    print(dict(Counter(p["relation"] for p in projects)))


if __name__ == "__main__":
    main()
