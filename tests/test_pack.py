import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL_DIR = ROOT / "skills" / "prompt-to-ship"
ROUTER = SKILL_DIR / "SKILL.md"
STAGES = ["investigate", "review", "qa", "security", "privacy", "ship", "design"]


def read(path):
    return path.read_text(encoding="utf-8")


def tokens(path):
    return len(read(path)) / 4  # estimate, not a real tokenizer


def version():
    return json.loads(read(ROOT / ".claude-plugin" / "plugin.json"))["version"]


class PackTest(unittest.TestCase):
    def test_header(self):
        header = re.match(r"---\n(.*?)\n---\n", read(ROUTER), re.S)
        self.assertIsNotNone(header, "SKILL.md needs a front matter block")
        fields = dict(line.split(": ", 1) for line in header.group(1).splitlines())
        self.assertEqual(fields["name"], SKILL_DIR.name)
        self.assertTrue(0 < len(fields["description"]) <= 1024)

    def test_stage_links_match_files(self):
        names = re.search(r"Names: ([\w, ]+)\.", read(ROUTER))
        linked = set(names.group(1).split(", "))
        present = {p.stem for p in (SKILL_DIR / "stages").glob("*.md")}
        self.assertEqual(linked, set(STAGES))
        self.assertEqual(present, set(STAGES))

    def test_size_limits(self):
        for path in [ROUTER] + [SKILL_DIR / "stages" / f"{s}.md" for s in STAGES]:
            with self.subTest(file=path.name):
                self.assertLessEqual(tokens(path), 900)

    def test_router_fits_chatgpt_project_instructions(self):
        self.assertLess(len(read(ROUTER)), 8000)

    def test_versions_agree(self):
        self.assertIn(f"Version: {version()}", read(ROUTER))
        self.assertIn(f"CARD v{version()}", read(ROUTER))

    def test_marketplace_lists_plugin(self):
        market = json.loads(read(ROOT / ".claude-plugin" / "marketplace.json"))
        self.assertEqual([p["name"] for p in market["plugins"]], [SKILL_DIR.name, "token-saver"])
        for plugin in market["plugins"]:
            self.assertIn(f"{plugin['name']}@{market['name']}", read(ROOT / "README.md"))

    def test_saver_is_small_and_skips_building(self):
        saver = ROOT / "token-saver" / "skills" / "token-saver" / "SKILL.md"
        self.assertLessEqual(tokens(saver), 160)
        self.assertIn("do NOT apply while", read(saver))
        self.assertIn(f"the {SKILL_DIR.name} skill", read(saver))
        self.assertIn("replaces any brevity or token-saving rule", read(ROUTER))

    def test_startup_reminder(self):
        hooks = json.loads(read(ROOT / "hooks" / "hooks.json"))["hooks"]
        command = hooks["SessionStart"][0]["hooks"][0]["command"]
        self.assertEqual(command, 'cat "${CLAUDE_PLUGIN_ROOT}/hooks/reminder.txt"')
        reminder = ROOT / "hooks" / "reminder.txt"
        self.assertIn(f'"{SKILL_DIR.name}:{SKILL_DIR.name}"', read(reminder))
        self.assertLessEqual(tokens(reminder), 100)

    def test_license(self):
        self.assertTrue(read(ROOT / "LICENSE").startswith("MIT License"))


if __name__ == "__main__":
    unittest.main()
