"""Validate customer skills and build local ZIPs. No publishing or account access."""

import argparse
import hashlib
import json
import re
import subprocess
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
FREE_WORKFLOWS = (
    "leadmatically-customer-profile",
    "leadmatically-intent-keywords",
    "leadmatically-outreach-plan",
    "leadmatically-review-post",
)
LIVE_SECTION = "\n## Live data by request\n"
# Ordered, read-only checks reviewed against the connector. Each accepts no inputs.
ACCESS_CHECKS = ("get-account-status", "get-setup-status", "list-businesses")
# Fictional calls following the access checks. Keep examples narrow, including
# the only allowed save, which follows a second read after explicit approval.
BUSINESS = {"business_id": 7}
PENDING = {**BUSINESS, "status": "pending", "per_page": 10}
MATCHES = {**BUSINESS, "keyword_id": 14, "per_page": 10}
REDDIT_LEAD = {**BUSINESS, "reddit_lead_id": 31}
DRAFT = "Could you offer the slot to a short waitlist before reopening it to everyone?"
PLATFORMS = ("reddit", "linked-in", "x", "facebook", "instagram")
SEARCHES = ("x", "linkedin", "facebook", "instagram")
CONNECTED = {
    "leadmatically-find-posts": [
        ("get-business", BUSINESS),
        ("list-social-accounts", BUSINESS),
        ("search-x", {**BUSINESS, "social_account_id": 9, "query": "class cancellations",
                      "type": "latest", "limit": 10}),
        ("get-search", {**BUSINESS, "search_id": "ad198acd-527f-4a58-b871-80c404115611"}),
    ],
    "leadmatically-review-leads": [
        (f"list-{platform}-leads", PENDING) for platform in PLATFORMS
    ],
    "leadmatically-competitor-mentions": [
        ("list-keywords", BUSINESS),
        ("list-reddit-posts", MATCHES),
        ("list-reddit-comments", MATCHES),
    ],
    "leadmatically-draft-reply": [
        ("get-reddit-lead", REDDIT_LEAD),
        ("get-business", BUSINESS),
        ("get-ai-reply-prompt", {"ai_reply_prompt_id": 4}),
        ("get-reddit-lead", REDDIT_LEAD),
        ("update-reddit-lead", {**REDDIT_LEAD, "reply": DRAFT}),
    ],
    "leadmatically-social-outreach": [
        ("get-linked-in-lead", {**BUSINESS, "linked_in_lead_id": 32}),
    ],
    "leadmatically-draft-email": [
        ("get-business", BUSINESS),
    ],
    "leadmatically-daily-digest": [
        ("get-business-stats", {**BUSINESS, "period": "today"}),
        ("list-instagram-leads", PENDING),
    ],
    "leadmatically-weekly-report": [
        ("get-business-stats", {**BUSINESS, "from": "2026-11-09", "to": "2026-11-15"}),
        ("get-business-stats", {**BUSINESS, "from": "2026-11-02", "to": "2026-11-08"}),
    ],
}
# Platform alternatives are documented as substitutions, never batch instructions.
LEAD_LISTS = {f"list-{platform}-leads" for platform in PLATFORMS}
LEAD_READS = {f"get-{platform}-lead" for platform in PLATFORMS}
ALTERNATIVES = {
    "leadmatically-find-posts": {f"search-{platform}" for platform in SEARCHES},
    "leadmatically-daily-digest": LEAD_LISTS,
    "leadmatically-social-outreach": LEAD_READS | {"get-ai-reply-prompt", "get-business"},
    "leadmatically-draft-reply": LEAD_READS | {f"update-{p}-lead" for p in PLATFORMS},
}
WORKFLOWS = (*FREE_WORKFLOWS, "leadmatically-check-connection", *CONNECTED)
PUBLIC_LINKS = {
    "https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt",
    "https://help.openai.com/en/articles/10291617-scheduled-tasks-in-chatgpt",
    "https://support.claude.com/en/articles/13854387-schedule-recurring-tasks-in-claude-cowork",
    "https://docs.openclaw.ai/automation/cron-jobs/how-it-works",
    "https://github.com/Leadmatically/skills/releases",
    "https://leadmatically.com/skills/setup",
    "https://developers.openai.com/codex/skills/",
    "https://code.claude.com/docs/en/skills",
    "https://cli.github.com/manual/gh_skill_install",
    "https://support.claude.com/en/articles/12512180-use-skills-in-claude",
    "https://help.openai.com/en/articles/20001066-skills-in-chatgpt",
}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def validate_skill(name, text):
    header = re.match(r"---\nname: ([a-z0-9-]{1,64})\ndescription: ([^\n]+)\n---\n", text)
    require(header and header[1] == name, f"{name}: invalid name or header")
    description = header[2]
    require(
        re.fullmatch(r"[A-Za-z][^<>#:\n]{9,1023}", description),
        f"{name}: use a single plain description",
    )
    body = text[header.end() :]
    example = checks = body
    if name in FREE_WORKFLOWS:
        require(body.count(LIVE_SECTION) == 1, f"{name}: separate the live follow-up")
        example, _, checks = body.partition(LIVE_SECTION)
        require(
            not re.search(r"https?://|```json|`[a-z]+-[a-z0-9-]+`", example)
            and not any(tool in example for tool in ACCESS_CHECKS),
            f"{name}: tool or URL in free analysis",
        )
        require("https://leadmatically.com/skills/setup" in checks, f"{name}: missing setup link")
    require(
        "## Fictional example" in example and re.search(r"Expected result|Example result", example),
        f"{name}: include a fictional example and outcome",
    )
    references = re.findall(r"`([a-z][a-z0-9-]*-[a-z0-9-]+)`", checks)
    operations = CONNECTED.get(name, [])
    allowed = set(ACCESS_CHECKS) | {tool for tool, _ in operations} | ALTERNATIVES.get(name, set())
    require(set(references) == allowed, f"{name}: unexpected or missing tool")
    if operations:
        require("https://leadmatically.com/skills/setup" in checks, f"{name}: missing setup link")
    blocks = re.findall(r"```json\n(.*?)\n```", checks, re.DOTALL)
    require(len(blocks) == 1, f"{name}: expected one example of ordered calls")
    calls = json.loads(blocks[0])
    expected = [{"name": tool, "arguments": {}} for tool in ACCESS_CHECKS]
    expected.extend({"name": tool, "arguments": args} for tool, args in operations)
    require(calls == expected, f"{name}: incorrect tool, call order or arguments")


def read_sources(root, check_links=False):
    directory = root / "skills"
    require(
        not directory.is_symlink() and {p.name for p in directory.iterdir()} == set(WORKFLOWS),
        "Unexpected or missing skill directory",
    )
    license_path = root / "LICENSE"
    require(license_path.is_file() and not license_path.is_symlink(), "Missing or unsafe LICENSE")
    notice = license_path.read_bytes()
    require(
        notice.startswith(b"MIT License\n\nCopyright (c) 2026 Leadmatically\n"),
        "Expected MIT notice",
    )
    sources = {}
    readme = (root / "README.md").read_text()
    for name in WORKFLOWS:
        folder = directory / name
        require(
            not folder.is_symlink()
            and {p.name for p in folder.iterdir()} == {"SKILL.md", "LICENSE"},
            f"{name}: expected only SKILL.md and LICENSE",
        )
        require(f"](skills/{name}/SKILL.md)" in readme, f"{name}: missing README link")
        for filename in ("SKILL.md", "LICENSE"):
            path = folder / filename
            require(not path.is_symlink() and path.is_file(), f"{name}: invalid {filename}")
            sources[f"{name}/{filename}"] = path.read_bytes()
        require(sources[f"{name}/LICENSE"] == notice, f"{name}: mismatched LICENSE")
        validate_skill(name, sources[f"{name}/SKILL.md"].decode())

    links = set()
    documents = [
        license_path,
        root / "README.md",
        root / "CONTRIBUTING.md",
        *directory.glob("*/SKILL.md"),
    ]
    local_links = {path.relative_to(root).as_posix() for path in documents}
    for path in documents:
        require(not path.is_symlink(), f"{path.name}: symlinks are not allowed")
        text = path.read_text()
        require(
            not re.search(r"/Users/|/home/|file://|localhost|\.internal\b|\.test\b|<!--", text),
            f"{path.name}: private path, host or hidden comment",
        )
        require(
            not re.search(
                r"(?i)\b(?:api[_-]?key|password|secret|access[_-]?token)\s*[:=]\s*\S|\bbearer\s+[a-z0-9._~-]{12,}",
                text,
            ),
            f"{path.name}: possible credential",
        )
        for url in re.findall(r"https?://[^\s)`]+", text):
            require(
                url in PUBLIC_LINKS or url == "https://leadmatically.com/mcp",
                f"{path.name}: unreviewed URL",
            )
        for target in re.findall(r"\]\(([^)]*)\)", text):
            if target in PUBLIC_LINKS:
                links.add(target)
            else:
                require(
                    path.parent == root and target in local_links,
                    f"{path.name}: invalid link {target}",
                )
    if check_links:
        for url in sorted(links):
            status = subprocess.check_output(
                [
                    "curl",
                    "--proto",
                    "=https",
                    "-sSL",
                    "--max-time",
                    "25",
                    "--retry",
                    "2",
                    "-o",
                    "/dev/null",
                    "-w",
                    "%{http_code}",
                    url,
                ],
                text=True,
            )
            require(status == "200", f"{url} returned HTTP {status}")
            print(f"Verified {url}", flush=True)
    return sources


def write_zip(path, files):
    with zipfile.ZipFile(path, "w") as archive:
        for name, content in sorted(files.items()):
            member = zipfile.ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
            member.create_system = 3
            member.external_attr = 0o100644 << 16
            archive.writestr(member, content)
    with zipfile.ZipFile(path) as archive:
        require(archive.namelist() == sorted(files), "Unexpected ZIP entries")
        for name, content in files.items():
            require(archive.read(name) == content, f"Changed bytes in {name}")


def build(root, version, check_links=False):
    require(
        re.fullmatch(r"(?:0|[1-9]\d*)(?:\.(?:0|[1-9]\d*)){2}", version),
        "Expected a numeric version such as 0.1.0",
    )
    sources = read_sources(root, check_links)
    dist = root / "dist"
    require(not dist.is_symlink(), "Unsafe output directory")
    dist.mkdir(exist_ok=True)
    output = dist / version
    require(not output.is_symlink(), "Unsafe version directory")
    with tempfile.TemporaryDirectory(dir=dist) as temp:
        stage = Path(temp)
        for name in WORKFLOWS:
            files = {path: data for path, data in sources.items() if path.startswith(f"{name}/")}
            write_zip(stage / f"{name}-{version}.zip", files)
        write_zip(stage / f"leadmatically-skills-{version}.zip", sources)
        checksums = [
            f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}\n"
            for p in sorted(stage.glob("*.zip"))
        ]
        (stage / "SHA256SUMS").write_text("".join(checksums))
        subprocess.run(
            [
                "gitleaks",
                "dir",
                "--redact",
                "--no-banner",
                "--log-level",
                "error",
                "--max-archive-depth",
                "1",
                "--ignore-gitleaks-allow",
                str(root),
            ],
            check=True,
        )
        if output.exists():
            require(
                sorted(p.name for p in output.iterdir()) == sorted(p.name for p in stage.iterdir())
                and all(
                    not p.is_symlink() and p.read_bytes() == (stage / p.name).read_bytes()
                    for p in output.iterdir()
                ),
                "Version already exists with different contents. Choose a new version.",
            )
        else:
            stage.rename(output)
    return output


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("version")
    parser.add_argument("--check-links", action="store_true")
    args = parser.parse_args()
    print(build(ROOT, args.version, args.check_links))
