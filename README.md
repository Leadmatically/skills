# Leadmatically skills

Use your assistant to check whether a conversation is worth joining. Start with a post you paste into chat. Connect Leadmatically only when you want to work with your account.

| Skill | Try it | Access |
| --- | --- | --- |
| [Review a post](skills/leadmatically-review-post/SKILL.md) | “We make shift planners for cafés. A post says ‘Our second shop opens next month. Any rota apps with shift swaps?’ Should we reply?” | Pasted text only. No Leadmatically account, network tools or Leadmatically AI calls. |
| [Check a connection](skills/leadmatically-check-connection/SKILL.md) | “Check my Leadmatically connection and help me confirm which business I’m using.” | Read-only setup checks through your authorized connector. |

The post is fictional. Expect a buying signal and a question about whether the product actually supports shift swaps. Both skills use your assistant’s allowance. Installing instructions grants no account access and starts no background tasks.

## Install one or both

Download the [release ZIPs and checksums](https://github.com/Leadmatically/skills/releases) or copy the skill folders directly from this repository.

Review the source before installing. Choose an individual ZIP for one skill or unpack the bundle to get both folders. Keep `SKILL.md` and `LICENSE` together inside each folder. Avoid nesting the bundle or a second copy of the folder inside a skill directory. Verify ZIP downloads against the matching `SHA256SUMS` before use.

### Codex and Claude Code

Copy each chosen folder from `skills/` or an extracted ZIP into the project. Start a new session and try the matching prompt above.

| Client | Project directory | Invoke the post review |
| --- | --- | --- |
| [Codex](https://developers.openai.com/codex/skills/) | `.agents/skills/` | `$leadmatically-review-post` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/` | `/leadmatically-review-post` |

The individual ZIPs and bundle were tested in clean project directories, including updates and removal. Codex CLI 0.179.0 also detected both workflows and refreshed their descriptions. The Claude Code check covered local file installation only.

To upgrade, review the new files and replace just the matching folder. To remove, delete that folder and restart the client. Keep any local edits separately.

Alternatively, with a local copy of this repository, run one of these commands **from the target Git project**. Substitute the path to your reviewed checkout. Tested with [GitHub CLI](https://cli.github.com/manual/gh_skill_install) 2.103.3.

```sh
gh skill install /path/to/skills-repo leadmatically-review-post --from-local --agent codex --scope project
gh skill install /path/to/skills-repo --from-local --all --agent claude-code --scope project
```

The first command installs one skill. The second installs both. Either command accepts `codex` or `claude-code`. To update, refresh the source copy and repeat the command with `--force` after checking for local edits. The CLI records the local source path in the installed copy. Review that metadata before sharing your project.

### Claude and ChatGPT

These are vendor-documented routes. Hosted imports have not been tested in this release. Availability depends on your client and workspace permissions.

- **[Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude)** — In Plugins, choose Add → Upload plugin and select an individual skill ZIP. If your sidebar shows Customize, use Skills → + → Create skill → Upload a skill. Enable the skill and file creation if required. Disable it with its toggle or delete your personal copy from its menu. To replace a personal copy, keep a backup, remove the old copy and upload the new ZIP.
- **[ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)** — In Plugins → Skills, choose Add → Upload from your computer if available. Use one skill in a format accepted by the picker. Alternatively, choose Create with editor and copy the name, description and instructions from its `SKILL.md`. Review the result before installing. Update your own copy in the editor or ask ChatGPT to revise it from the newer instructions. Use the skill’s menu to remove your installation where available. Ask an admin about managed copies. Deleting a workspace skill affects other people.

If your client has no skills support, paste the review instructions and a redacted post into a conversation. That works for a single chat.

## Connect live data

1. Open [Leadmatically setup](https://leadmatically.com/skills/setup). Sign in, verify your email and finish any missing business setup.
2. In a compatible assistant, add `https://leadmatically.com/mcp` as a remote MCP server. Use OAuth, check the app and account, review permissions and choose Allow. Keep credentials out of chat.
3. Return to the assistant, refresh tools and run the connection check. Confirm the account ID and business before requesting live work.

Setup checks and business names and IDs are available to connected users before activation. Live lead data requires an active paid Leadmatically plan. All active paid plans qualify and normal quotas apply. Your assistant subscription is separate. OAuth can grant read and write access after activation even though these skills perform no writes.

If access changes, refresh tools or reconnect the correct account. To revoke access, use **API tokens → AI apps with access → Disconnect** in Leadmatically and remove the connector from your assistant. Deleting a skill leaves the connector in place.

## Contributing

See [contribution and release checks](CONTRIBUTING.md).

## License

The skills, examples and release tools are available under the [MIT License](LICENSE). Keep the copyright and license notice with copies. Leadmatically account access and hosted services are separate.
