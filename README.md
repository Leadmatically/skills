# Leadmatically skills

Use your own assistant to work out who might buy, what to listen for and when a reply would help. Start with any of the four free skills. They use only what you share in chat and require no Leadmatically account, MCP connection or Leadmatically AI credits. Your assistant’s own usage limits apply.

## Try a free workflow

These fictional prompts work independently. Replace the example with your own offer and remove identifying details from pasted text.

| Skill | Ask your assistant | What you get |
| --- | --- | --- |
| [Ideal customer profile](skills/leadmatically-customer-profile/SKILL.md) | “We turn voice notes into job reports. Two plumbing crews retype notes after shifts. One needs reports to invoice. Who should we target first?” | A testable segment, exclusion criteria and a question to challenge the biggest assumption. |
| [Buying-intent keywords](skills/leadmatically-intent-keywords/SKILL.md) | “Our app texts bike shop customers when repairs are ready. Owners say people keep calling for updates. What should we listen for?” | Ranked phrases, false positives and two phrases to try first. |
| [Outreach plan](skills/leadmatically-outreach-plan/SKILL.md) | “I build studio tools. An owner asked how to fill cancelled classes in a group that bans promotion and DMs. How can I help?” | A channel, a draft when appropriate and a clear reason to stop. |
| [Review a post](skills/leadmatically-review-post/SKILL.md) | “We make shift planners for cafés. A post says ‘Our second shop opens next month. Any rota apps with shift swaps?’ Should we reply?” | A buying signal, evidence of fit and a recommendation to reply, ask or skip. |

Installing a skill grants no account access and starts no background tasks. The four free workflows keep their results in chat. If you explicitly ask for live data, they can check access and suggest a next step for a confirmed business. They stop before retrieving leads or changing records. To troubleshoot a connector directly, use [Check a connection](skills/leadmatically-check-connection/SKILL.md).

## Work with Leadmatically data

[Connect your account](https://leadmatically.com/skills/setup) and specify the business in your request. These skills run when asked. Leadmatically scores leads. Your assistant reviews results and writes drafts.

| Skill | Ask your assistant | What you get |
| --- | --- | --- |
| [Find live posts](skills/leadmatically-find-posts/SKILL.md) | “Search X for studio owners struggling with class cancellations.” | Up to three relevant posts and a next step. |
| [Review saved leads](skills/leadmatically-review-leads/SKILL.md) | “Which pending leads across all five platforms deserve a reply first?” | A shortlist backed by the original posts. |
| [Check competitor mentions](skills/leadmatically-competitor-mentions/SKILL.md) | “Check saved Reddit mentions of StudioFinch for people considering a switch.” | Switching signals from saved Reddit matches. |
| [Draft a reply](skills/leadmatically-draft-reply/SKILL.md) | “Draft a reply for Reddit lead 31 about last-minute cancellations.” | A reply in chat with a separate save option. |
| [Plan social outreach](skills/leadmatically-social-outreach/SKILL.md) | “LinkedIn lead 32 asks how gyms refill no-show slots. Should I DM them?” | A channel recommendation and opener. |
| [Draft an email](skills/leadmatically-draft-email/SKILL.md) | “An owner asked for our waitlist checklist. Draft a friendly follow-up without a sales pitch.” | A subject and email body in chat. |
| [Daily lead digest](skills/leadmatically-daily-digest/SKILL.md) | “Give me today’s Instagram digest and the best unanswered conversation.” | Today’s totals and a short action list. |
| [Weekly performance report](skills/leadmatically-weekly-report/SKILL.md) | “Compare November 9–15, 2026 with the previous week.” | Week-over-week volume by platform. |

Saved leads cover all five platforms. Reddit also exposes saved keyword matches. Fresh searches on X, LinkedIn, Facebook and Instagram require write access and an active linked social account on each requested network. Each search uses quota. Reading saved leads and reporting require only read access. Drafts stay in chat unless you explicitly request a save on a pending lead with an empty reply. No skill publishes or sends messages.

## Install one or more skills

Download the [release ZIPs and checksums](https://github.com/Leadmatically/skills/releases) or copy the skill folders directly from this repository.

Review the source before installing. Choose an individual ZIP for one skill or unpack the bundle to get all thirteen folders. Keep `SKILL.md` and `LICENSE` together inside each folder. Avoid nesting the bundle or a second copy of the folder inside a skill directory. Verify ZIP downloads against the matching `SHA256SUMS` before use.

### Codex and Claude Code

Copy each chosen folder from `skills/` or an extracted ZIP into the project. Start a new session and try the matching prompt above.

| Client | Project directory | Invoke the post review |
| --- | --- | --- |
| [Codex](https://developers.openai.com/codex/skills/) | `.agents/skills/` | `$leadmatically-review-post` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/` | `/leadmatically-review-post` |

The v0.2.0 individual ZIPs and bundle were tested in clean project directories, including updates and removal. Codex CLI 0.179.0 detected all five skills after an upgrade from v0.1.0. The Claude Code check covered local file installation only.

To upgrade, review the new files and replace just the matching folder. To remove, delete that folder and restart the client. Keep any local edits separately.

### Install from GitHub

Run one of these commands in the Git project where you want the skill. Tested with [GitHub CLI](https://cli.github.com/manual/gh_skill_install) 2.103.3.

Install just the post review for Codex.

```sh
gh skill install Leadmatically/skills leadmatically-review-post --agent codex --scope project
```

Install all skills for Claude Code.

```sh
gh skill install Leadmatically/skills --all --agent claude-code --scope project
```

Either command accepts `codex` or `claude-code`. For a single skill, replace `--all` with its folder name, such as `leadmatically-intent-keywords`. To upgrade, review the latest release and repeat the installation with `--force` after backing up local edits. To remove a skill, delete its folder from the project directory listed above.

### Claude and ChatGPT

These are vendor-documented routes. Hosted imports have not been tested in this release. Availability depends on your client and workspace permissions.

- **[Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude)** — In Plugins, choose Add → Upload plugin and select an individual skill ZIP. If your sidebar shows Customize, use Skills → + → Create skill → Upload a skill. Enable the skill and file creation if required. Disable it with its toggle or delete your personal copy from its menu. To replace a personal copy, keep a backup, remove the old copy and upload the new ZIP.
- **[ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)** — In Plugins → Skills, choose Add → Upload from your computer if available. Use one skill in a format accepted by the picker. Alternatively, choose Create with editor and copy the name, description and instructions from its `SKILL.md`. Review the result before installing. Update your own copy in the editor or ask ChatGPT to revise it from the newer instructions. Use the skill’s menu to remove your installation where available. Ask an admin about managed copies. Deleting a workspace skill affects other people.

If your client has no skills support, paste the relevant free workflow instructions and your redacted material into a conversation. That works for a single chat.

## Connect live data

1. Open [Leadmatically setup](https://leadmatically.com/skills/setup). Sign in, verify your email and finish any missing business setup.
2. In a compatible assistant, add `https://leadmatically.com/mcp` as a remote MCP server. Use OAuth, check the app and account, review permissions and choose Allow. Keep credentials out of chat.
3. Return to the assistant, refresh tools and run the connection check. Confirm the account ID and business before requesting live work.

Setup checks and business names and IDs are available to connected users before activation. Live lead data requires an active paid Leadmatically plan. All active paid plans qualify and normal quotas apply. Your assistant subscription is separate. OAuth can grant read and write access after activation.

If access changes, refresh tools or reconnect the correct account. To revoke access, use **API tokens → AI apps with access → Disconnect** in Leadmatically and remove the connector from your assistant. Deleting a skill leaves the connector in place.

## Contributing

See [contribution and release checks](CONTRIBUTING.md).

## License

The skills, examples and release tools are available under the [MIT License](LICENSE). Keep the copyright and license notice with copies. Leadmatically account access and hosted services are separate.
