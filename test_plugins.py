import json
import unittest

from release import ROOT, WORKFLOWS


def manifest(path):
    return json.loads((ROOT / path).read_text())


class PluginTest(unittest.TestCase):
    def test_plugins_use_the_same_brand_and_workflows(self):
        portable = manifest("plugin.json")
        claude = manifest(".claude-plugin/plugin.json")
        cursor = manifest(".cursor-plugin/plugin.json")
        google = manifest(".antigravity-plugin/plugin.json")
        openai = portable["extensions"]["com.openai"]
        self.assertEqual(set(openai), {"interface", "onboardingSkill"})
        self.assertEqual(openai["onboardingSkill"], "./skills/leadmatically-check-connection/SKILL.md")
        self.assertTrue((ROOT / openai["onboardingSkill"]).is_file())
        self.assertLessEqual(len(openai["interface"]["shortDescription"]), 30)
        for plugin in (portable, claude, google, cursor):
            self.assertEqual(plugin["name"], "leadmatically")
            self.assertEqual(plugin["version"], portable["version"])
            self.assertEqual(plugin["author"], portable["author"])
        self.assertEqual({p.parent.name for p in (ROOT / "skills").glob("*/SKILL.md")}, set(WORKFLOWS))
        icon = (ROOT / ".claude-plugin/icon.png").read_bytes()
        self.assertTrue(icon.startswith(b"\x89PNG\r\n\x1a\n"))
        for path in (cursor["logo"], google["logo"], openai["interface"]["logo"], openai["interface"]["composerIcon"]):
            self.assertEqual((ROOT / path).read_bytes(), icon)

    def test_cursor_uses_the_shared_skills_and_connector(self):
        cursor = manifest(".cursor-plugin/plugin.json")
        self.assertEqual(cursor["displayName"], "Leadmatically")
        self.assertEqual(cursor.get("skills", "./skills/"), "./skills/")
        self.assertEqual(cursor["mcpServers"], "./.mcp.json")

    def test_all_clients_use_only_the_hosted_connector(self):
        url = "https://leadmatically.com/mcp"
        for path, expected in (
            (".mcp.json", {"type": "http", "url": url}),
            ("mcp.json", {"type": "streamable-http", "url": url}),
            ("mcp_config.json", {"serverUrl": url}),
        ):
            with self.subTest(path=path):
                self.assertEqual(manifest(path)["mcpServers"], {"leadmatically": expected})

    def test_marketplaces_resolve_to_the_repository_root(self):
        for path, source in (
            (".claude-plugin/marketplace.json", "./"),
            (".agents/plugins/marketplace.json", {"source": "local", "path": "./"}),
        ):
            with self.subTest(path=path):
                catalog = manifest(path)
                self.assertEqual(catalog["name"], "leadmatically-plugins")
                entry, = catalog["plugins"]
                self.assertEqual(entry["name"], "leadmatically")
                self.assertEqual(entry["source"], source)
