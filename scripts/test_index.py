"""Offline regression tests. Run with python3 -m unittest discover -s scripts."""
import copy
import unittest

import build
from compare_rua import matches


class IndexTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.projects, cls.posts, cls.papers, cls.queries, cls.checks = (
            build.load(t) for t in ("projects", "posts", "papers", "queries", "checks")
        )
        cls.repos = {row["repo"]: row for row in cls.projects}

    def reject(self, name, **change):
        rows = copy.deepcopy(self.projects)
        next(r for r in rows if r["repo"] == name).update(change)
        with self.assertRaises(ValueError):
            build.validate(rows, self.posts, self.papers, self.queries, self.checks)

    def test_sections_and_public_links(self):
        build.validate(self.projects, self.posts, self.papers, self.queries, self.checks)
        build.check_homepages(self.projects, self.posts, self.papers)
        build.check_internal_links()
        for cn in (False, True):
            block = build.homepage_directory(cn, self.projects, self.posts, self.papers, self.checks)
            self.assertEqual(block.count("\n### "), len(build.SECTIONS))
            for key, subgroups in build.FOCI.items():
                heading = block.index(build.anchor(key))
                for focus in subgroups:
                    records = [row for row in self.projects if row["focus"] == focus]
                    if not records:
                        continue
                    group = block.index(build.anchor(focus), heading)
                    for row in records:
                        url = f"]({build.PREFIX}{row['repo']})"
                        if build.available(row):
                            pos = block.index(url)
                            self.assertGreater(pos, group)
                            self.assertNotIn('<a id="', block[group + len(build.anchor(focus)):pos])
                        else:
                            self.assertNotIn(url, block)

    def test_author_attribution_is_independent_of_method(self):
        def flags(name):
            r = self.repos[name]
            return r["usage"] in build.NAMED, r["loop"] == "documented"

        self.assertEqual(flags("NVlabs/ENPIRE"), (True, True))
        self.assertEqual(flags("google-research/x-as-policies"), (False, True))
        self.assertEqual(flags("chchiuleroy/doudizhu-hl"), (True, False))
        self.assertEqual(flags("roboterax/Fast-RUA"), (False, False))
        self.assertEqual(self.repos["WeiminWu2000/RUA-Rule"]["holdout"], "dev")
        self.assertEqual(self.repos["MineDojo/Voyager"]["usage"], "prior")
        self.assertEqual(self.repos["eureka-research/Eureka"]["update"], "reward")
        self.assertEqual(self.repos["UM-ARM-Lab/wisp"]["update"], "weights")

    def test_invalid_claims(self):
        self.reject("MineDojo/Voyager", usage="named")
        self.reject("NVlabs/ENPIRE", section="history")
        self.reject("roboterax/Fast-RUA", loop="documented")
        self.reject("HHFBM/jepa-hl", evaluation="none")
        self.reject("WeiminWu2000/RUA-Rule", evaluation="paired")
        self.reject("YolandaXZhu/ARISE-harness", basis="x/123")
        self.reject("pochenai/jepa", trace="records")
        self.reject("NVlabs/ENPIRE", basis="../README.md")

    def test_rua_normalization_and_monorepo(self):
        names = ["Org/A", "google-research/google-research", "Org/B"]
        root = "https://github.com/google-research/google-research/tree/master/"
        a = "https://GitHub.com/ORG/a.git\nhttps://github.com/org/a\n" + root + "other"
        b = root + "other\n" + root + "code_as_policies\nhttps://github.com/org/A/tree/main"
        found = {r["repo"]: r for r in matches(names, {"A": a, "B": b})}
        self.assertEqual(found["Org/A"], {"repo": "Org/A", "A": "1", "B": "3"})
        self.assertEqual(found[names[1]], {"repo": names[1], "A": "", "B": "2"})
        self.assertNotIn("Org/B", found)


if __name__ == "__main__":
    unittest.main()
