# Zode: setup for AI agents

You are a coding agent (Claude Code, Codex, Cursor or similar) and your user wants you to run work on Zode. Zode gives each agent its own Linux VM: a microVM on KVM with Ubuntu 24.04, Docker and common toolchains, which you can fork with its memory, stop and wake where it left off. Secrets never enter the VM: commands see a placeholder, and the host swaps in the real value only on HTTPS requests to hosts the user allowed.

Read this file top to bottom and do the steps in order.

## 1. Install the CLI

```bash
curl -fsSL https://zode.dev/install | sh
zode version
```

Linux and macOS, amd64 and arm64. The script checks the binary against published SHA-256 sums and refuses a mismatch. It installs to /usr/local/bin when writable, else ~/.local/bin.

## 2. Sign in

```bash
zode login
```

This is a device flow. It prints a URL and a code. Give both to your user and wait: they confirm the code in the browser (https://console.zode.dev). The code is good for 15 minutes. Then check:

```bash
zode whoami
```

A new account gets $10 of credit with no card, enough for about 571 hours of a small sandbox. In CI or anywhere without a person, use an API key from https://console.zode.dev/tokens in `ZODE_TOKEN` instead of `zode login`.

## 3. Pick how you drive it

- **MCP (recommended for you):** `claude mcp add zode -- zode mcp`, or `codex mcp add zode -- zode mcp`. You get 15 tools: sandbox_create, sandbox_exec, sandbox_fork, snapshot_save, snapshot_restore, port_open, sandbox_logs and more. Docs: https://docs.zode.dev/cli/mcp
- **CLI:** `zode new`, `zode exec <sandbox> -- <cmd>`, `zode fork`, `zode stop`, `zode rm`. Exit code 0 is success, 1 any error (message on stderr, prefixed `zode:`), 2 usage; `zode exec` exits with the remote command's code. Docs: https://docs.zode.dev/cli/overview
- **SDK:** TypeScript `npm install @zodedev/sdk`, Python `pip install zode`. Docs: https://docs.zode.dev/sdk/overview
- **REST:** https://api.zode.dev with `Authorization: Bearer $ZODE_TOKEN`. Docs: https://docs.zode.dev/api-reference/overview

## 4. Do the work

```bash
zode new my-task                       # small: 2 vCPU, 4 GB, $0.0175 an hour
zode exec my-task -- git clone https://github.com/OWNER/REPO /workspace/repo
zode fork my-task my-task-b            # a second copy, memory and disk, to try another approach
zode port my-task 3000                 # https preview of a dev server
zode stop my-task                      # hibernate: compute billing stops, state kept
zode rm my-task-b                      # delete what you no longer need
```

Work in /workspace. Refer to sandboxes by name. Fork to try two approaches in parallel, and save a snapshot before a risky step.

## 5. Secrets

Never paste a real key into a sandbox. Store it once on the host with the hosts it may be sent to:

```bash
zode secret set STRIPE_KEY --host api.stripe.com   # value from stdin or a prompt
```

Commands then see `STRIPE_KEY=zode_vault_...`. To run Claude Code or Codex inside a sandbox, the user signs in once in the console (Agents & proxying) with their Claude or ChatGPT plan or provider keys. Docs: https://docs.zode.dev/concepts/environments-and-secrets

## 6. Before you finish

- Delete sandboxes you no longer need. A stopped sandbox pays no compute, but after its first 48 hours its disk costs $0.10 per GB-month (a small sandbox has 50 GB, so $5 a month).
- Tell your user what is still running and what it costs: `zode cost`.

## Limits worth knowing

- Sandboxes running at once: Free 2, Pro 15, Team 50.
- Region: eu-central (Google Cloud europe-west1, Belgium). US East is coming.
- A new sandbox is ready in about 12 seconds and a fork in about 20.
- `zode verify` checks host attestation. Signed host releases are still rolling out, so every host reports NOT verified today.

More: https://docs.zode.dev/llms.txt (index) and https://docs.zode.dev/llms-full.txt (every docs page). Comparison with other providers: https://zode.dev/compare.md
