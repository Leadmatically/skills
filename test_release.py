import hashlib
import json
import secrets
import shutil
import subprocess
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest.mock import patch

from release import (
    ACCESS_CHECKS,
    CONNECTED,
    FREE_WORKFLOWS,
    LIVE_SECTION,
    ROOT,
    WORKFLOWS,
    build,
    read_sources,
    validate_skill,
)


class ReleaseTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.repo = self.root / "source"
        shutil.copytree(ROOT / "skills", self.repo / "skills")
        for name in ["README.md", "CONTRIBUTING.md", "LICENSE"]:
            shutil.copy(ROOT / name, self.repo / name)
        self.connection = self.repo / "skills/leadmatically-check-connection/SKILL.md"

    def test_rejects_invalid_metadata_unreviewed_tools_and_arguments(self):
        original = self.connection.read_text()
        for before, after in [
            ("name: leadmatically-check-connection", "name: other"),
            ("description:", "title:"),
            ("get-account-status", "delete-account"),
            ('"arguments": {}', '"arguments": {"business_id": 7}'),
            ("## Fictional example", "## Missing"),
            ("https://leadmatically.com/skills/setup", "https://example.org/unreviewed"),
        ]:
            with self.subTest(before=before):
                self.connection.write_text(original.replace(before, after))
                with self.assertRaises(ValueError):
                    read_sources(self.repo)

    def test_connected_examples_require_scoped_calls_after_access_checks(self):
        for name in CONNECTED:
            with self.subTest(name=name):
                text = (self.repo / "skills" / name / "SKILL.md").read_text()
                validate_skill(name, text)
                example = text.split("```json\n")[1].split("\n```")[0]
                calls = json.loads(example)
                self.assertEqual([c["name"] for c in calls[:3]], list(ACCESS_CHECKS))
                for call in calls[3:]:
                    if call["name"] != "get-ai-reply-prompt":
                        self.assertEqual(call["arguments"]["business_id"], 7)
                for tool in ["generate-ai-reply", "send-message", "post-reply"]:
                    with self.assertRaises(ValueError):
                        validate_skill(name, text.replace(calls[-1]["name"], tool))
                with self.assertRaises(ValueError):
                    validate_skill(name, text.replace('"business_id": 7', '"business_id": 8'))
                with self.assertRaises(ValueError):
                    validate_skill(name, text.replace(example, json.dumps(calls[1:])))

    def test_recurring_examples_are_bounded_read_only_passes(self):
        lists = {f"list-{site}-leads" for site in ("reddit", "linked-in", "x", "facebook", "instagram")}
        for workflow, pages, reports in [
            ("review-leads", 5, 0), ("daily-digest", 1, 1), ("weekly-report", 0, 2)
        ]:
            with self.subTest(workflow=workflow):
                path = self.repo / "skills" / f"leadmatically-{workflow}" / "SKILL.md"
                source = path.read_text()
                self.assertIn("## When invoked by a recurring task", source)
                calls = json.loads(source.split("```json\n")[1].split("\n```")[0])
                self.assertEqual([call["name"] for call in calls[:3]], list(ACCESS_CHECKS))
                reads = calls[3:]
                self.assertEqual(len(reads), pages + reports)
                self.assertEqual(len({call["name"] for call in reads} & lists), pages)
                self.assertEqual(sum(call["name"] == "get-business-stats" for call in reads), reports)
                for call in reads:
                    args = call["arguments"]
                    self.assertEqual(args["business_id"], 7)
                    if call["name"] in lists:
                        self.assertEqual(args["status"], "pending")
                        self.assertEqual(args["per_page"], 10)
                if reports == 2:
                    self.assertNotEqual(reads[0]["arguments"]["from"], reads[1]["arguments"]["from"])

    def test_draft_example_requires_a_second_read_and_reply_only_update(self):
        name = "leadmatically-draft-reply"
        text = (self.repo / "skills" / name / "SKILL.md").read_text()
        example = text.split("```json\n")[1].split("\n```")[0]
        calls = json.loads(example)
        self.assertEqual(calls[3], calls[-2])
        self.assertEqual(calls[-1]["name"], "update-reddit-lead")
        self.assertEqual(set(calls[-1]["arguments"]), {"business_id", "reddit_lead_id", "reply"})
        self.assertIn("second user message", text)
        self.assertIn("Never overwrite", text)
        with self.assertRaises(ValueError):
            validate_skill(name, text.replace(example, json.dumps(calls[:-2] + calls[-1:])))
        for field, value in [("status", "replied"), ("reply_url", "link"), ("reddit_lead_id", 8)]:
            changed = json.loads(example)
            changed[-1]["arguments"][field] = value
            with self.assertRaises(ValueError):
                validate_skill(name, text.replace(example, json.dumps(changed)))

    def test_free_examples_cannot_require_a_tool_or_setup_link(self):
        for name in FREE_WORKFLOWS:
            source = (self.repo / "skills" / name / "SKILL.md").read_text()
            offline, live = source.split(LIVE_SECTION)
            for extra in [
                "Call `get-account-status` first.",
                "Check list-businesses first.",
                "Open https://leadmatically.com/skills/setup.",
                "Call `generate-ai-reply`.",
            ]:
                with (
                    self.subTest(name=name, extra=extra),
                    self.assertRaisesRegex(ValueError, "tool or URL in free analysis"),
                ):
                    validate_skill(name, offline + extra + LIVE_SECTION + live)

    def test_free_workflows_ship_the_same_read_checks_and_distinct_follow_ups(self):
        shared_checks = set()
        offers = set()
        for name in FREE_WORKFLOWS:
            source = (self.repo / "skills" / name / "SKILL.md").read_text()
            offline, live = source.split(LIVE_SECTION)
            checks, _, offer = live.rpartition("```\n")
            shared_checks.add(checks)
            self.assertTrue(offer.strip())
            offers.add(offer.strip())
            with self.subTest(name=name):
                for mutation in [
                    offline,
                    live + LIVE_SECTION + offline,
                    source.replace("list-businesses", "update-business"),
                    source.replace('"arguments": {}', '"arguments": {"post": "private"}'),
                    source.replace("https://leadmatically.com/skills/setup", ""),
                ]:
                    with self.assertRaises(ValueError):
                        validate_skill(name, mutation)
        self.assertEqual(len(shared_checks), 1)
        self.assertEqual(len(offers), len(FREE_WORKFLOWS))

    def test_rejects_extra_files_symlinks_and_private_paths(self):
        extra = self.connection.with_name("extra.txt")
        extra.write_text("excluded")
        with self.assertRaises(ValueError):
            read_sources(self.repo)
        extra.unlink()
        self.connection.write_text(self.connection.read_text() + "\nfile:///private")
        with self.assertRaises(ValueError):
            read_sources(self.repo)
        self.connection.unlink()
        self.connection.symlink_to(self.repo / "README.md")
        with self.assertRaises(ValueError):
            read_sources(self.repo)

    def test_requires_each_skill_to_include_the_repository_license(self):
        notice = self.connection.with_name("LICENSE")
        notice.write_text("Wrong license")
        with self.assertRaisesRegex(ValueError, "mismatched LICENSE"):
            read_sources(self.repo)
        notice.unlink()
        with self.assertRaisesRegex(ValueError, "expected only"):
            read_sources(self.repo)

    def test_rejects_broken_links_and_http_errors(self):
        with (
            patch("subprocess.check_output", return_value="404"),
            self.assertRaisesRegex(ValueError, "HTTP 404"),
        ):
            read_sources(self.repo, check_links=True)
        with (self.repo / "README.md").open("a") as readme:
            readme.write("[missing](missing.md)")
        with self.assertRaises(ValueError):
            read_sources(self.repo)

    def test_fails_closed_on_scan_error_or_invalid_version(self):
        with self.assertRaises(ValueError):
            build(self.repo, "../1.0.0")
        with self.connection.open("a") as example:
            example.write(f'api_key = "{secrets.token_hex(24)}"\n')
        with self.assertRaisesRegex(ValueError, "possible credential"):
            build(self.repo, "1.0.0")
        shutil.copy(ROOT / "skills/leadmatically-check-connection/SKILL.md", self.connection)
        with self.connection.open("a") as example:
            example.write("gh" + "p_" + secrets.token_hex(18) + "\n")
        with self.assertRaises(subprocess.CalledProcessError) as error:
            build(self.repo, "1.0.0")
        self.assertEqual(error.exception.cmd[0], "gitleaks")
        self.assertFalse((self.repo / "dist/1.0.0").exists())

    def test_reproducible_release_and_version_collision(self):
        output = build(self.repo, "1.0.0")
        self.assertEqual(build(self.repo, "1.0.0"), output)
        hashes = (output / "SHA256SUMS").read_text().splitlines()
        self.assertEqual(len(hashes), len(WORKFLOWS) + 1)
        for line in hashes:
            digest, filename = line.split()
            self.assertEqual(digest, hashlib.sha256((output / filename).read_bytes()).hexdigest())
        self.connection.write_text(self.connection.read_text() + "\nNew instructions\n")
        with self.assertRaisesRegex(ValueError, "Version already exists"):
            build(self.repo, "1.0.0")

    def test_fresh_install_upgrade_and_removal_individual_and_bundle(self):
        current = read_sources(self.repo)
        for path in (self.repo / "skills").glob("*/SKILL.md"):
            path.write_text(path.read_text() + "\nPrevious version fixture.\n")
        previous = build(self.repo, "0.0.1")
        for relative, source in current.items():
            (self.repo / "skills" / relative).write_bytes(source)
        release = build(self.repo, "0.1.0")

        for package in [*WORKFLOWS, "leadmatically-skills"]:
            names = list(WORKFLOWS) if package == "leadmatically-skills" else [package]
            for client in [".agents", ".claude"]:
                with self.subTest(package=package, client=client):
                    target = self.root / "project" / client / "skills"
                    target.mkdir(parents=True, exist_ok=True)
                    other = target / "unrelated"
                    other.mkdir(exist_ok=True)
                    for version in [previous, release]:
                        archive = version / f"{package}-{version.name}.zip"
                        with zipfile.ZipFile(archive) as zipped:
                            self.assertEqual(
                                zipped.namelist(),
                                sorted(
                                    f"{name}/{file}"
                                    for name in names
                                    for file in ["SKILL.md", "LICENSE"]
                                ),
                            )
                            for name in names:
                                shutil.rmtree(target / name, ignore_errors=True)
                            zipped.extractall(target)
                        for name in names:
                            self.assertEqual(
                                (target / name / "LICENSE").read_bytes(),
                                (ROOT / "LICENSE").read_bytes(),
                            )
                            relative = f"{name}/SKILL.md"
                            content = (target / relative).read_bytes()
                            if version == previous:
                                self.assertIn(b"Previous version fixture.", content)
                            else:
                                self.assertEqual(content, current[relative])
                    for name in names:
                        shutil.rmtree(target / name)
                    self.assertEqual(list(target.iterdir()), [other])

    def test_github_cli_local_install_upgrade_and_removal(self):
        for agent, folder in [("codex", ".agents"), ("claude-code", ".claude")]:
            for selection in [*WORKFLOWS, "--all"]:
                with self.subTest(agent=agent, selection=selection):
                    project = self.root / agent / selection
                    project.mkdir(parents=True)
                    subprocess.run(["git", "init", "-q"], cwd=project, check=True)
                    command = [
                        "gh",
                        "skill",
                        "install",
                        str(self.repo),
                        selection,
                        "--from-local",
                        "--agent",
                        agent,
                        "--scope",
                        "project",
                    ]
                    names = list(WORKFLOWS) if selection == "--all" else [selection]
                    target = project / folder / "skills"
                    for flags in [[], ["--force"]]:
                        subprocess.run(
                            command + flags, cwd=project, capture_output=True, check=True
                        )
                        self.assertEqual(sorted(p.name for p in target.iterdir()), sorted(names))
                        for name in names:
                            self.assertEqual(
                                (target / name / "LICENSE").read_bytes(),
                                (ROOT / "LICENSE").read_bytes(),
                            )
                            entry = target / name / "SKILL.md"
                            body = (
                                (self.repo / "skills" / name / "SKILL.md")
                                .read_text()
                                .split("---\n", 2)[2]
                            )
                            self.assertEqual(
                                entry.read_text().split("---\n", 2)[2].strip(), body.strip()
                            )
                            if not flags:
                                entry.write_text(entry.read_text() + "\nStale instructions\n")
                    for name in names:
                        shutil.rmtree(target / name)
                    self.assertFalse(list(target.iterdir()))
