"""Contract tests for this fork's maintenance tooling and SKILL.md structure."""

from __future__ import annotations

import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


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

    def test_governance_files_and_no_upstream_pr_rule_present(self) -> None:
        required = [
            "AGENTS.md",
            "FORK.md",
            "NOTICE.md",
            "ROADMAP.md",
            "CONTRIBUTING.md",
            "SECURITY.md",
            "REVIEW.md",
            "README.md",
            "README.en.md",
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


if __name__ == "__main__":
    unittest.main()
