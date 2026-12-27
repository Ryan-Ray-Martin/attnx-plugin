import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
README = (ROOT / "README.md").read_text(encoding="utf-8")

BANNED = (
    "zernio",
    "boringfunnels",
    "hvac",
    "map pack",
    "find-local-clients",
    "pitch-the-fix",
    "google-business-profile",
    "local-seo-plan",
    "service-area-pages",
    "first-screen-check",
    "speed-to-lead",
    "new client",
)

SKIP_SCAN = {".git", "__pycache__", "tests"}


def skill_dirs() -> list[Path]:
    return sorted(p.parent for p in SKILLS.glob("*/SKILL.md"))


def readme_catalog() -> set[str]:
    return set(re.findall(r"^\| `([a-z0-9-]+)` \|", README, flags=re.M))


def iter_text_files() -> list[Path]:
    files = []
    for path in ROOT.rglob("*"):
        if not path.is_file():
            continue
        if any(part in SKIP_SCAN for part in path.parts):
            continue
        if path.suffix.lower() in {".png", ".jpg", ".jpeg", ".gif", ".webp", ".ico"}:
            continue
        files.append(path)
    return files


class RepoTests(unittest.TestCase):
    def test_every_skill_has_frontmatter_and_description(self):
        self.assertGreaterEqual(len(skill_dirs()), 40)
        for skill in skill_dirs():
            text = (skill / "SKILL.md").read_text(encoding="utf-8")
            self.assertTrue(text.startswith("---\n"), skill.name)
            fm = text.split("\n---", 1)[0]
            self.assertRegex(fm, rf"(?m)^name: {re.escape(skill.name)}$")
            self.assertRegex(fm, r"(?m)^description: \S")
            for line in fm.splitlines()[1:]:
                match = re.match(r"^([A-Za-z_-]+):\s+(.*)$", line)
                if match and match.group(2)[:1] not in "\"'[{|>":
                    self.assertNotIn(": ", match.group(2), skill.name)

    def test_readme_lists_every_skill(self):
        on_disk = {p.name for p in skill_dirs()}
        catalog = readme_catalog()
        self.assertEqual(sorted(catalog - on_disk), [], "in the README but not on disk")
        self.assertEqual(sorted(on_disk - catalog), [], "on disk but not in the README")

    def test_banned_copy_is_absent(self):
        for path in iter_text_files():
            if path.name == "NOTICE":
                continue
            text = path.read_text(encoding="utf-8", errors="ignore").lower()
            for term in BANNED:
                self.assertNotIn(term, text, f"{path.relative_to(ROOT)} contains {term}")
            if re.search(r"\bbuffer\b", text) and "default" in text:
                self.fail(f"{path.relative_to(ROOT)} treats Buffer as a default")

    def test_attn_mcp_is_the_scheduler(self):
        mcp = json.loads((ROOT / "mcp.json").read_text(encoding="utf-8"))
        self.assertEqual(mcp["mcpServers"]["attn"]["url"], "https://attnx.io/api/mcp")
        self.assertIn("https://attnx.io/api/mcp", README)
        tools = (ROOT / "TOOLS.md").read_text(encoding="utf-8")
        self.assertIn("https://attnx.io/api/mcp", tools)
        self.assertIn("TOOLS.md", README)
        for name in (
            "fill-my-week",
            "social-content",
            "content-atomizer",
            "ship-notes-to-posts",
            "reuse-my-best-post",
        ):
            text = (SKILLS / name / "SKILL.md").read_text(encoding="utf-8")
            self.assertIn("https://attnx.io/api/mcp", text, name)

    def test_no_publish_without_approval(self):
        pattern = re.compile(
            r"(publish|send|spend|schedule live).{0,40}(without asking|automatically|by default)",
            re.I,
        )
        for skill in skill_dirs():
            text = (skill / "SKILL.md").read_text(encoding="utf-8")
            self.assertIsNone(pattern.search(text), skill.name)
            self.assertRegex(
                text,
                r"(founder asks|founder agrees|after the founder|unless the founder)",
                skill.name,
            )

    def test_local_and_agency_skills_are_absent(self):
        names = {p.name for p in skill_dirs()}
        for banned in (
            "find-local-clients",
            "pitch-the-fix",
            "google-business-profile",
            "local-seo-plan",
            "service-area-pages",
            "reviews",
            "first-screen-check",
            "speed-to-lead",
        ):
            self.assertNotIn(banned, names)
        self.assertIn("signup-screen-check", names)
        self.assertIn("trial-follow-up", names)

    def test_helper_scripts_smoke(self):
        brand = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "brand_context.py"), "--brand-dir", str(ROOT / "examples" / "sample-saas" / "brand")],
            check=True,
            capture_output=True,
            text=True,
        )
        payload = json.loads(brand.stdout)
        self.assertTrue(payload["ready"])

        routed = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "route.py"), "--request", "write this week's posts"],
            check=True,
            capture_output=True,
            text=True,
        )
        self.assertEqual(json.loads(routed.stdout)["skill"], "social-content")

        suggested = subprocess.run(
            [sys.executable, str(SKILLS / "keyword-research" / "scripts" / "suggest.py"), "--seed", "social calendar", "--offline"],
            check=True,
            capture_output=True,
            text=True,
        )
        self.assertIn("topics", json.loads(suggested.stdout))

        html = ROOT / "tests" / "fixtures" / "landing.html"
        robots = ROOT / "tests" / "fixtures" / "robots.txt"
        crawled = subprocess.run(
            [
                sys.executable,
                str(SKILLS / "site-audit" / "scripts" / "crawl_audit.py"),
                "--html",
                str(html),
                "--robots",
                str(robots),
            ],
            check=True,
            capture_output=True,
            text=True,
        )
        crawl = json.loads(crawled.stdout)
        self.assertEqual(crawl["title"], "Northline")
        self.assertIn("GPTBot", crawl["blocked_crawlers"])

        facts = subprocess.run(
            [sys.executable, str(SKILLS / "signup-screen-check" / "scripts" / "page_facts.py"), "--html", str(html)],
            check=True,
            capture_output=True,
            text=True,
        )
        page = json.loads(facts.stdout)
        self.assertTrue(page["ctas"])

        counted = subprocess.run(
            [
                sys.executable,
                str(SKILLS / "ads-incrementality-check" / "scripts" / "signup_log.py"),
                "--csv",
                str(ROOT / "tests" / "fixtures" / "signups.csv"),
            ],
            check=True,
            capture_output=True,
            text=True,
        )
        self.assertEqual(json.loads(counted.stdout)["rows"], 3)

        start_route = subprocess.run(
            [
                sys.executable,
                str(SKILLS / "start-here" / "scripts" / "route.py"),
                "--request",
                "stalled trial follow up",
            ],
            check=True,
            capture_output=True,
            text=True,
        )
        self.assertEqual(json.loads(start_route.stdout)["skill"], "trial-follow-up")

        tools_route = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "route.py"), "--request", "what should I add"],
            check=True,
            capture_output=True,
            text=True,
        )
        self.assertEqual(json.loads(tools_route.stdout)["skill"], "start-here")

    def test_hooks_keep_writes_in_brand_and_register_campaigns(self):
        with tempfile.TemporaryDirectory() as tmp:
            cwd = Path(tmp)
            (cwd / "brand").mkdir()
            (cwd / "campaigns").mkdir()
            blocked = subprocess.run(
                [sys.executable, str(ROOT / "automations" / "hooks" / "guard_brand_writes.py")],
                input=json.dumps({"cwd": str(cwd), "tool_input": {"file_path": str(cwd / "README.md")}}),
                capture_output=True,
                text=True,
            )
            self.assertEqual(blocked.returncode, 2)

            allowed = subprocess.run(
                [sys.executable, str(ROOT / "automations" / "hooks" / "guard_brand_writes.py")],
                input=json.dumps({"cwd": str(cwd), "tool_input": {"file_path": str(cwd / "brand" / "brand.yaml")}}),
                capture_output=True,
                text=True,
            )
            self.assertEqual(allowed.returncode, 0)

            campaign = cwd / "campaigns" / "social.md"
            campaign.write_text("DRAFT — human review required\n", encoding="utf-8")
            appended = subprocess.run(
                [sys.executable, str(ROOT / "automations" / "hooks" / "append_assets.py")],
                input=json.dumps({"cwd": str(cwd), "tool_input": {"file_path": str(campaign)}}),
                capture_output=True,
                text=True,
            )
            self.assertEqual(appended.returncode, 0)
            assets = (cwd / "brand" / "assets.md").read_text(encoding="utf-8")
            self.assertIn("./campaigns/social.md", assets)

    def test_tools_guide_is_attn_first(self):
        tools_path = ROOT / "TOOLS.md"
        self.assertTrue(tools_path.is_file())
        tools = tools_path.read_text(encoding="utf-8")
        self.assertIn("https://attnx.io/api/mcp", tools)
        self.assertIn("attn Pro", tools)
        self.assertRegex(tools, r"founder asks")
        start = (SKILLS / "start-here" / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("TOOLS.md", start)

    def test_routines_are_draft_only(self):
        for path in (ROOT / "automations").rglob("*.md"):
            text = path.read_text(encoding="utf-8")
            self.assertIn("DRAFT — human review required", text, path.name)
            self.assertRegex(text, r"[Nn]ever publish|Do not publish|only after I ask")


if __name__ == "__main__":
    unittest.main()
