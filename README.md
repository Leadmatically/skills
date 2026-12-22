# Leadmatically skills and plugin

Use your own assistant to work out who might buy, what to listen for and when a reply would help. Start with any of the four free skills. They use only what you share in chat and require no Leadmatically account, MCP connection or Leadmatically AI credits. Your assistant’s own usage limits apply.

The **Leadmatically** plugin bundles all 13 skills and a connection to Leadmatically’s hosted MCP server. You can also install individual skills without adding the server.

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

## Run a review on a schedule

Connecting MCP and installing a skill never create a schedule. You can run these read-only recipes with an active Leadmatically plan and your assistant’s existing scheduler. No separate Leadmatically agent is needed.

1. In [assistant setup](https://leadmatically.com/skills/setup), confirm your account and **one business ID**. Choose a prompt below and replace the example IDs. If you see **Recurring workflows** in setup, you can also pick a business, recipe and time zone there and copy the prepared instructions.
2. Run the prompt once in chat with the matching skill installed. Check the business, dates and sample size. A scheduled task may start in a fresh session. If it cannot load the skill, paste the prepared instructions or the skill's workflow and access checks with the prompt. Keep the result in the task history or private chat and disable external delivery.
3. Create a time-based task **in the assistant**. Set the cadence and a named time zone such as `Asia/Karachi`. Include the time zone in the prompt and use the scheduled date as the intended run date. Check the next run time, including daylight saving changes. The schedule uses your zone and the stats API returns UTC day boundaries.
4. Confirm the first scheduled result includes the expected account, business, date and real tool results. Check a second run with the computer off before relying on unattended access. If only reminders work, keep a reminder and paste the same prompt manually.

| Suggested cadence | One-run prompt with fictional IDs |
| --- | --- |
| Weekdays 09:00 | Run leadmatically-review-leads for account 42, business 7. Read one page of ten pending leads per platform. Rank up to five by evidence of buying intent. Keep saved scores unchanged. |
| Daily 08:00 | Run leadmatically-daily-digest for account 42, business 7. Show new leads by platform for the intended date and up to three examples from ten pending Reddit leads. |
| Mondays 09:00 | Run leadmatically-weekly-report for account 42, business 7. Compare new leads in the last two complete UTC weeks with two stats reads. |

### Compatibility checked December 20, 2026

Local sandbox tests used fictional records, Leadmatically MCP 0.0.1, Laravel MCP 1.3.0 and protocol 2025-11-25. Both callback paths passed account and business checks, cancelled OAuth approval, five platform lists, a repeated page, overlapping pages after a new lead and denial after revocation. We simulated two days without requests, refreshed access and recovered dated stats. The tests did not exercise client-side approvals or power off a device. These are server tests. **No hosted client version or unattended run was verified.** Scheduling and approval behavior below is vendor-documented.

| Client and access | Interactive access | Scheduling and offline behavior | Approvals and writes |
| --- | --- | --- | --- |
| ChatGPT web | [Full custom MCP](https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt) is documented for Business, Enterprise and Edu with workspace permission. Test the connector in chat. | [Scheduled → New task](https://help.openai.com/en/articles/10291617-scheduled-tasks-in-chatgpt). Personal plans can have tasks without this connector. Confirm a background run can read Leadmatically while the computer is off. | Required approvals pause the task. Decline unexpected writes. |
| Claude Cowork | Test a remote connector in chat. Scheduling requires a paid plan (Pro, Max, Ultra, Team or Enterprise). Organization settings apply. | [Scheduled → New task → Set up manually](https://support.claude.com/en/articles/13854387-schedule-recurring-tasks-in-claude-cowork). Cloud tasks can run while the computer sleeps. Check cloud access with your admin. | An approval may block a tool or leave its output missing. Keep write approvals enabled. |
| OpenClaw, untested | Check read tools in the chosen agent. Model access and tool policies depend on the host. | [Gateway scheduling](https://docs.openclaw.ai/automation/cron-jobs/how-it-works) requires a running Gateway. A powered-off local host can miss runs and catch up on restart. | Restrict the job to reads and disable delivery. No write behavior was tested. |

### Resume without duplicating a report

- **Missed or offline** — Check history for a delayed run before repeating it. Pass the original date and zone explicitly. A past digest can recover counts for that UTC date. A live pending list cannot reconstruct a past backlog.
- **Approval or revoked access** — Pause the schedule. Review the requested reads, reconnect the correct account if necessary, and test once manually. Never supply credentials in a prompt or approve a write to finish a report.
- **Partial or retried** — Paste the previous checkpoint with the same account, business, recipe and intended date. Repeat the access checks. Read only missing pages or dates and deduplicate by platform and lead ID. If the checkpoint is missing, rerun one bounded pass and use it as a replacement. Never sum two copies. Without MCP, paste redacted examples and limit the answer to that sample.

## Install the plugin

Choose one installation method to avoid duplicate skills. Review the requested access before connecting. The plugin can expose tools that change or delete records and act through linked social accounts.

- **Claude Code** — Run `/plugin install leadmatically --marketplace Leadmatically/skills`. For a local preview, run `claude --plugin-dir .` from this checkout.
- **Codex** — Run `codex plugin marketplace add Leadmatically/skills`, then `codex plugin add leadmatically@leadmatically-plugins`.
- **Antigravity** — From a checkout of this repository, run `agy plugin install .`. Antigravity uses its own manifest and ignores the files for the other clients. The four standalone workflows work without sign-in. Live access requires Leadmatically to allow Google’s OAuth callbacks.
- **Cursor** — For plugin imports, use the root of `Leadmatically/skills`. Cursor discovers the 13 workflows in `skills/` and reads the hosted connector from `.mcp.json`. If plugin imports are unavailable, copy selected skill folders into `.cursor/skills/` in your project and follow the live data setup below.
- **ChatGPT and Claude web** — Public directory listings require separate review. For manual setup, use the individual skill instructions below and connect live data if needed.

The local checks cover plugin discovery and configuration. Hosted installs and live sign-in still need testing. The release ZIPs below contain standalone skills only.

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
2. Select the plugin’s Leadmatically connection. If your assistant has no connection yet, add `https://leadmatically.com/mcp` as a remote MCP server. Use OAuth, check the app and account, review permissions and choose Allow. Keep credentials out of chat.
3. Return to the assistant, refresh tools and run the connection check. Confirm the account ID and business before requesting live work.

Setup checks and business names and IDs are available to connected users before activation. Live lead data requires an active paid Leadmatically plan. All active paid plans qualify and normal quotas apply. Your assistant subscription is separate. OAuth can grant read and write access after activation.

If access changes, refresh tools or reconnect the correct account. To revoke access, use **API tokens → AI apps with access → Disconnect** in Leadmatically and remove the connector from your assistant. Deleting a skill leaves the connector in place.

## Contributing

See [contribution and release checks](CONTRIBUTING.md).

## License

The skills, examples and release tools are available under the [MIT License](LICENSE). Keep the copyright and license notice with copies. Leadmatically account access and hosted services are separate.
