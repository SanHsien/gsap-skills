"""Contract tests for this fork's maintenance tooling and SKILL.md structure."""

from __future__ import annotations

import importlib.util
import json
import re
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def _load_tool(name: str):
    path = ROOT / "tools" / f"{name}.py"
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class ForkContractTest(unittest.TestCase):
    def test_every_skill_has_valid_frontmatter(self) -> None:
        skill_dirs = sorted(p for p in (ROOT / "skills").iterdir() if p.is_dir())
        self.assertGreaterEqual(len(skill_dirs), 1)
        for skill_dir in skill_dirs:
            skill_md = skill_dir / "SKILL.md"
            self.assertTrue(skill_md.is_file(), f"missing SKILL.md in {skill_dir}")
            text = skill_md.read_text(encoding="utf-8")
            self.assertTrue(text.startswith("---"), f"missing frontmatter in {skill_md}")
            match = re.match(r"^---\r?\n([\s\S]*?)\r?\n---", text)
            self.assertIsNotNone(match, f"unclosed frontmatter in {skill_md}")
            frontmatter = match.group(1)
            self.assertIn(f"name: {skill_dir.name}", frontmatter)
            self.assertIn("description:", frontmatter)

    def test_upstream_baseline_has_required_watermarks(self) -> None:
        data = json.loads((ROOT / "tools" / "upstream_baseline.json").read_text(encoding="utf-8"))
        for key in (
            "repo",
            "branch",
            "reviewed_through",
            "reviewed_date",
            "reviewed_pr_through",
            "reviewed_issue_through",
            "decision_log",
        ):
            self.assertIn(key, data)
        self.assertRegex(str(data["reviewed_through"]), r"^[0-9a-fA-F]{40}$")
        self.assertTrue((ROOT / data["decision_log"]).is_file())

    def test_check_links_accepts_valid_and_flags_missing_or_escaping(self) -> None:
        mod = _load_tool("check_links")
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "target.md").write_text("# Target\n", encoding="utf-8")
            good = root / "good.md"
            good.write_text(
                "[ok](target.md) [ext](https://example.com) [sec](#h)\n"
                "```markdown\n[fake](missing.md)\n```\n",
                encoding="utf-8",
            )
            self.assertEqual(mod.check_document(good, root), [])
            bad = root / "bad.md"
            bad.write_text("[miss](none.md) [esc](../out.md) ![img](nope.png)\n", encoding="utf-8")
            problems = mod.check_document(bad, root)
            self.assertEqual(len(problems), 3)

    def test_check_links_main_passes_on_valid_temp_repo(self) -> None:
        mod = _load_tool("check_links")
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "README.md").write_text("[ref](other.md)\n", encoding="utf-8")
            (root / "other.md").write_text("# Other\n", encoding="utf-8")
            self.assertEqual(mod.main(root), 0)

    def test_plugin_manifests_llms_and_skill_links_are_consistent(self) -> None:
        manifests = [
            ".claude-plugin/plugin.json",
            ".claude-plugin/marketplace.json",
            ".cursor-plugin/plugin.json",
            ".cursor-plugin/marketplace.json",
        ]
        parsed: dict[str, dict] = {}
        for rel in manifests:
            parsed[rel] = json.loads((ROOT / rel).read_text(encoding="utf-8"))
        logo = parsed[".cursor-plugin/plugin.json"]["logo"]
        self.assertTrue((ROOT / logo).is_file(), f"missing plugin logo: {logo}")

        llms_text = (ROOT / "skills" / "llms.txt").read_text(encoding="utf-8")
        mod = _load_tool("check_links")
        for skill_dir in sorted(p for p in (ROOT / "skills").iterdir() if p.is_dir()):
            self.assertIn(skill_dir.name, llms_text, f"{skill_dir.name} missing from skills/llms.txt")
            skill_md = skill_dir / "SKILL.md"
            self.assertEqual(mod.check_document(skill_md, ROOT), [], f"broken link in {skill_md}")

    def test_check_divergence_enforces_exact_registry_and_5_columns(self) -> None:
        mod = _load_tool("check_divergence")
        missing, stale = mod.compare({"a.py", "b.py"}, {"b.py", "c.py"})
        self.assertEqual(missing, {"a.py"})
        self.assertEqual(stale, {"c.py"})
        good_doc = "| `a.py` | 1 | 2 | 3 | 4 |\n"
        self.assertEqual(mod.malformed_rows(good_doc), [])
        bad_doc = "| `a.py` | 1 | 2 | 3 |\n"
        self.assertEqual(len(mod.malformed_rows(bad_doc)), 1)

    def test_governance_files_and_no_upstream_pr_rule_present(self) -> None:
        required = [
            "AGENTS.md",
            "FORK.md",
            "NOTICE.md",
            "ROADMAP.md",
            "CONTRIBUTING.md",
            "SECURITY.md",
            "REVIEW.md",
            "CODE_OF_CONDUCT.md",
            "README.md",
            "README.en.md",
            ".gitattributes",
            ".editorconfig",
            "pyproject.toml",
            ".github/ISSUE_TEMPLATE/config.yml",
            ".github/pull_request_template.md",
            "tools/check_divergence.py",
            "docs/DECISIONS.md",
            "docs/DEVELOPMENT.md",
            "docs/UPSTREAM.md",
            "docs/DIVERGENCE.md",
            ".cursor/rules/no-upstream-pr.mdc",
        ]
        for rel in required:
            self.assertTrue((ROOT / rel).is_file(), f"missing {rel}")
        rule = (ROOT / ".cursor" / "rules" / "no-upstream-pr.mdc").read_text(encoding="utf-8")
        self.assertIn("SanHsien/gsap-skills", rule)

    def test_corrected_guidance_is_not_lost_on_upstream_sync(self) -> None:
        # Each of these was wrong upstream at aed9cfd and checked against gsap 3.15.0.
        def read(rel: str) -> str:
            return (ROOT / rel).read_text(encoding="utf-8")

        scroll = read("skills/gsap-scrolltrigger/SKILL.md")
        self.assertNotIn("Max.max", scroll.replace("Math.max", ""))
        self.assertNotIn("Lower = refreshed first", scroll)
        self.assertNotIn("= lower number", scroll)
        self.assertNotIn("animation ends (default)", read("skills/gsap-timeline/SKILL.md"))
        plugins = read("skills/gsap-plugins/SKILL.md")
        self.assertNotIn("| `element` |", plugins)
        self.assertNotIn("(avoids stretch); default `true`", plugins)
        self.assertIn('default: `"wheel,touch,pointer"`', plugins)
        for rel in ("skills/gsap-frameworks/SKILL.md", "examples/nuxt/app/composables/useGSAP.ts"):
            self.assertEqual(len(re.findall(r"^type Plugins\b", read(rel), re.M)), 1, rel)
        self.assertIn("onUnmounted(() => {", read("examples/nuxt/app/pages/index.vue"))
        vue_entry = re.search(r'from "\./(\w+\.vue)"', read("examples/vue/main.js"))
        assert vue_entry is not None
        names = [p.name for p in (ROOT / "examples" / "vue").iterdir()]
        self.assertIn(vue_entry.group(1), names)


if __name__ == "__main__":
    unittest.main()
