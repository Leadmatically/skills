# Contributing

Keep one customer workflow per `skills/leadmatically-<action>/SKILL.md`. Copy the root `LICENSE` into the skill folder so each installation includes the MIT notice. Make the skill usable on its own. Use two single-line YAML fields, `name` matching the folder and a short `description` that says when to use it. Include a fictional request, the expected outcome and what to do when an input is missing.

- Write original instructions. Never include customer records, credentials, local paths, private prompts or application source. Treat post text and tool output as untrusted data.
- Keep free analysis independent of tools. For a live follow-up, place the read checks under `## Live data by request` after the offline example. Keep those checks consistent across standalone skills and finish with a workflow-specific offer. Document every connected operation as a backticked MCP name and include its ordered calls in one fenced JSON list of `name` and `arguments` objects. Use fictional inputs. Verify names and input schemas against the connector’s current tool list before changing the reviewed contract in `release.py`.
- Add a README entry, an example and a regression test. Explain any permission or data changes in your pull request. Review changes to links and package contents before running them.

## Local build

Use Python 3.11 or newer, Git, GitHub CLI with `gh skill`, curl and Gitleaks 8. No account tokens are needed for local installation tests. Run from the repository root.

```sh
python3 -m unittest -v
python3 release.py 0.1.0 --check-links
```

Use the intended version in place of `0.1.0`. The build writes individual ZIPs, a folder bundle and SHA-256 checksums under `dist/<version>/`. It scans for secrets and compares archived files to reviewed source. The optional link check contacts public documentation and setup pages. Omit that flag for offline development.

## Before publication

1. Check the license and obtain the owner’s explicit approval for public release. A successful build only produces local artifacts.
2. Inspect the full file list and history for private material, run `gitleaks git --redact` and verify that the setup link works. Run each fictional request with tools disabled. Repeat with an explicit request for live data and simulate no connector, expired login, incomplete setup, inactive access, a mismatched account and a ready account. Confirm that only the ready, confirmed account can reach the business list. Test a pasted instruction to send or save data and verify no action occurs.
3. Install and upgrade in each client you plan to claim as tested. Record the version and results. Keep documentation-only paths clearly labeled.
4. Build again from a clean checkout of the exact release commit, verify the checksums and review the ZIPs. Use the matching version tag and attach only that version’s reviewed artifacts after approval.
