---
title: "Sprites: Linux computers for agents"
description: "Sprites are full Linux computers designed for agents instead of people. As persistent or disposable as you want, with full environment checkpointing and restore."
---

# Sprites: Linux computers for agents

Sprites are full Linux computers designed for agents, not sandboxes.
They're exactly as persistent and disposable as you want them to be,
connect securely to external services via Connectors, and have full
environment checkpointing and restore. A Sprite keeps its disk, snapshots
in a second, answers on its own URL, sleeps when idle and wakes with
everything where it was.

Sign up: https://fly.io/app/sign-up?s=sprites — every new user gets a $1 free
trial with no credit card, and the Free plan gives $5 of
usage every month.
API reference: https://docs.fly.io/sprites/api. Docs:
https://docs.fly.io/sprites

## Quickstart

Install the CLI (macOS and Linux, then Windows), log in, create a Sprite,
run a command in it, connect to its console:

```
curl -L https://fly.io/install.sh | sh
iwr https://fly.io/install.ps1 -useb | iex
fly auth login
fly sprites create --skip-console my-sprite
fly sprites exec -s my-sprite -- ls -la
fly sprites console -s my-sprite
```

## API

Every Sprite is a resource under `https://api.sprites.dev/v1/sprites/`,
authenticated with a bearer token:

```
# Create a new sprite
curl -X PUT https://api.sprites.dev/v1/sprites/my-sprite \
  -H "Authorization: Bearer $SPRITES_TOKEN"

# Execute a command
curl -X POST https://api.sprites.dev/v1/sprites/my-sprite/exec \
  -H "Authorization: Bearer $SPRITES_TOKEN" \
  -d '{"command": "echo hello"}'
```

## SDKs

JavaScript (`@fly/sprites`):

```
import { SpritesClient } from '@fly/sprites';

const client = new SpritesClient(process.env.SPRITES_TOKEN!);

// Get a Sprite reference
const sprite = client.sprite('my-sprite');

// Run a command!
const { stdout } = await sprite.exec('echo hello');
console.log(stdout);
```

Go (`github.com/superfly/sprites-go`):

```
import "github.com/superfly/sprites-go"

client := sprites.New("your-auth-token")

// Get a sprite handle
sprite := client.Sprite("my-sprite")

// Run a command - just like exec.Command!
cmd := sprite.Command("echo", "hello", "world")
output, err := cmd.Output()
if err != nil {
    log.Fatal(err)
}

fmt.Printf("Output: %s", output)
```

Python (`sprites-py`):

```
# Install: pip install sprites-py
import os
from sprites import SpritesClient

# Create a sprite
client = SpritesClient(os.environ["SPRITE_TOKEN"])
client.create_sprite(os.environ["SPRITE_NAME"])

# Run Python
sprite = client.sprite(os.environ["SPRITE_NAME"])
output = sprite.command("python", "-c", "print(2+2)").output()
print(output.decode(), end="")
```

Elixir (`superfly/sprites-ex`):

```
# Add to mix.exs
{:sprites, github: "superfly/sprites-ex"}

# Create a sprite
client = Sprites.new(System.get_env("SPRITE_TOKEN"))
Sprites.create(client, System.get_env("SPRITE_NAME"))

# Run Python
sprite = Sprites.sprite(client, System.get_env("SPRITE_NAME"))
{output, _} = Sprites.cmd(sprite, "python", ["-c", "print(2+2)"])
IO.write(output)
```

## How Sprites work

### Persistence

A real disk that survives sleep, from the image you choose. Install once and it is there every run.

- **Same disk for every run.** Your files, installs, and data are on the same paths every run; the environment comes back exactly as you left it.
- **Room to work.** The durable root disk holds the OS, your software, and your data, up to 1 TB. You're billed on the storage you actually use rather than a size you have to pick up front.
- **Ephemeral when you want it.** For scratch work like builds and renders, give a Sprite an ephemeral disk of up to 100 GB instead. It resets on every cold start, and doesn't count toward storage.
- **Bring your own image.** Start a Sprite from your own container image, public or private, including systemd-based images like NixOS.
- **Full systemd.** Services you install start and restart the way they do on any Linux server. Docker installs with apt and runs without extra setup.
- **Max compatibility.** It's a normal POSIX filesystem, so anything that reads or writes to disk just works, no special API or SDK.

### Checkpoints & forks

Snapshot the whole filesystem in about a second, restore when something goes wrong, or fork it into as many Sprites as you need.

- **Live checkpoints.** Taking one doesn't interrupt the Sprite. It keeps running while the snapshot is captured underneath it.
- **The whole disk, not the process.** Captures your entire writable filesystem: every file, package, and on-disk database you've added on top of the base image. It's a snapshot of the disk, so restoring rewinds your files rather than resuming a paused process.
- **Quick restores.** Restore to any checkpoint to roll the filesystem back to that exact point, and the restore survives a reboot partway through.
- **Fork a checkpoint.** Turn any checkpoint into as many independent Sprites as you need. Each fork gets the disk and the settings of the original, and can start on a durable or an ephemeral disk.
- **One golden image, many Sprites.** Set a Sprite up once, then fork it for every customer's agent, every branch's preview environment, or every eval run. Up to 10,000 live forks per checkpoint.

### Networking

A URL for every service, Sprite-to-Sprite connections, and outbound traffic on your terms.

- **A URL for every service.** Every Sprite has its own HTTPS URL, and each named service on it can get one too, with TLS and port mapping handled for you. No reverse proxy to run.
- **Activate sprite.** An incoming request wakes a Sprite automatically, so it's ready to serve even after it has gone to sleep.
- **Public access, if you want.** Keep a URL private to your org, or flip it fully public to the internet with a single setting.
- **Sprite-to-Sprite services.** Give any TCP service a name and choose which Sprites can reach it with a service grant. The Sprite running it can sleep until another one calls.
- **Egress policy, enforced on the host.** Allow or block outbound traffic by host, path, and HTTP method. The policy lives outside the VM, so nothing running in the Sprite can change it, and blocked attempts are logged.

### Connectors

Reach GitHub, OpenRouter, Slack or any API without the credential ever entering the Sprite.

- **Reach external services by connection, not by key.** Your agent calls out through a connector (a provider and a connection ID), and the connector makes the outbound call. The code running in the Sprite doesn't need the provider credential in hand to use it.
- **OpenRouter, Slack, GitHub.** Connect the services an agent actually reaches for: models through OpenRouter, a Slack workspace to report into, a GitHub account to read and push code with. Authorize once and the connection is there for every run.
- **Your Fly.io private network.** The Fly connector reaches your Fly Machines and Managed Postgres clusters at their private addresses over WireGuard, scoped to the Sprites and the apps or databases you choose.
- **Any HTTP API, really.** Nothing about connectors is specific to those. Point one at any HTTP API, including an internal service behind your own auth, and the agent calls it the same way it calls anything else.
- **Check a connection before you trust it.** Every connection type can be tested from the control plane, so you find out a credential is wrong when you set it up rather than halfway through an agent run.

### SSH & automations

Drive Sprites over plain SSH, and wake them on a schedule.

- **Plain SSH, no CLI to install.** Run ssh my-org@sprites.dev to create a Sprite, open a shell, or run a command. SCP, SFTP, rsync, and Git all work the way you'd expect.
- **Automations.** Give a Sprite a schedule, the way you'd write a cron job. A sleeping Sprite wakes at the set time, runs your command, and goes back to sleep, so you only pay for the time the job takes.
- **Always on, if you need it.** Turn auto-sleep off for a Sprite that has to stay up, and back on when it doesn't.
- **Scoped tokens.** Mint narrower, shorter-lived tokens from an organization token for each agent or job, and revoke each one on its own.
- **Spend limits.** Cap what a single Sprite can spend. Spend is checked every few minutes, and the Sprite stops once it's over the limit.

## What people run on Sprites

Real hardware-isolated Linux computers for agents, evals, and tools. The
bill goes to zero when nobody's home.

- **Coding agents.** Every agent gets its own Linux box. A Sprite
  checkpoints itself while the agent works, so harnesses like Claude and
  Codex find everything where they left it.
- **Personal agents.** Hermes, Pi, OpenClaw… whatever your flavour, an
  agent with access to your inbox and calendar shouldn't live on your
  laptop. Give it a Sprite that sleeps until it's needed and wakes up
  remembering everything.
- **MCP servers.** Run every MCP server in its own Sprite, with persistent
  disk and egress policy. Pay only for the tool calls you use.
- **Untrusted code.** Run it in a hardware-isolated VM. Fork a clean baseline
  per request, so no two users ever share state. Egress-locked and
  disposable.
- **Agent-built apps.** Every Sprite has an HTTPS URL. The app your agent
  built stays exactly where it was created and goes live. Nobody migrates
  anything.
- **Dev environments.** A full Linux box with your tools installed, on
  the same disk every time. Open it from anywhere with `fly sprites console`,
  and it sleeps when you log off.

## Works with your agent

Official plugins for every serious coding agent, plus SDKs and native
integrations. The ecosystem, by agent and language: https://fly.io/sprites/ecosystem

## Pricing

All resources are billed hourly, based on actual usage. A Sprite is
billable only while it's running; warm and cold Sprites are not billed
for compute.

| Resource | Measured as | Rate |
| --- | --- | --- |
| CPU time | Cumulative CPU usage measured by cpu.stat | $0.0385 / CPU-hour |
| Memory time | Actual memory usage | $0.021875 / GB-hour |
| Hot storage | Bills while the Sprite is awake (≈ $0.50 / GB-month) | $0.000683 / GB-hour |
| Cold storage | Bills for as long as you keep it (≈ $0.02 / GB-month) | $0.000027 / GB-hour |

Two worked examples:

- **Claude Code session.** A 4-hour coding session with bursts to 100% of
  8 CPUs and 8 GB RAM, averaging 30% of 2 CPUs and 1.5 GB: CPU (2.4
  CPU-hrs) $0.09, memory (6 GB-hrs) $0.13, hot storage (5 GB × 4 hrs)
  $0.01, cold storage (10 GB × 4 hrs) $0.00. **Total $0.23.**
- **Web app.** 30 hours of wake time per month (~5 concurrent users
  average), averaging 10% of 2 CPUs and 1 GB RAM: CPU (6 CPU-hrs) $0.23,
  memory (30 GB-hrs) $0.66, hot storage (3 GB × 30 hrs) $0.06, cold
  storage (5 GB × 732 hrs) $0.10. **Total $1.05 / month.**

Estimate your own usage: https://fly.io/calculator/. The Fly.io plans and what
each includes: https://fly.io/pricing.md

Need a truly wild number of Sprites? Talk to us: hello@fly.io

## FAQ

**What's new in Sprites 2, and which version will I get?**

New organizations start on Sprites 2. Existing organizations keep creating Sprites 1 Sprites until an admin turns Sprites 2 on in the organization's settings, and existing Sprites keep running where they are; there's no automatic migration yet. Sprites 2 adds forking, your own images, ephemeral disks, plain SSH, automations, Sprite-to-Sprite services and the Fly connector, and goes up to 32 GB of memory: billed on the memory actually used up to 16 GB, and on reserved memory above that. For now it runs in Virginia (iad) only, and isn't yet covered by our SOC 2 report or EU data processing terms, so workloads that need either should stay on Sprites 1. More in the Sprites 2 overview: https://docs.fly.io/sprites/sprites-2/overview

**What does Sprites actually charge for?**

CPU, RAM, and hot storage, metered per hour of active use: CPU at $0.0385/CPU-hour, RAM at $0.021875/GB-hour, and hot storage at $0.000683/GB-hour (≈ $0.50/GB-month). Nothing is charged per sprite. A sprite that exists but does nothing costs nothing beyond its storage.

**When is a sprite billable?**

Sprites have three states: running (billed), warm (not billed), and cold (not billed). Running → warm happens within seconds of the idle monitor seeing no activity. Warm → cold can take much longer, but that doesn't matter for cost, since warm isn't billed either. So if you're seeing compute charges, your sprites are genuinely active.

**My sprites aren't going idle. What's keeping them awake?**

Four things reset the idle timer: an in-flight HTTP/API request, output to a session or exec'd process's stdout (redirecting to a file or detaching tmux doesn't count), an open TCP connection, or an active task (`sprite-env tasks create`, max 1 hour, renewable; on Sprites 2, `sprite-env keep-awake --for 30m`). More in the idle-detection docs: https://docs.fly.io/sprites/working-with-sprites#idle-detection

**Do I need a plan to use Sprites?**

No. Sprites run on your Fly.io plan (Free, Pay As You Go or Team) and bill at the same metered rates on each. There's no separate Sprites plan to buy. The plans differ in how many Sprites you can run, the support you get and the usage they include. Compare the plans: https://fly.io/pricing.md

**Is there a free trial?**

Yes. Every new Fly.io account gets a $1 welcome credit, no credit card required. It works across Sprites, Machines and Managed Postgres, and lasts 7 days. Add a card whenever you're ready to keep going.

**Which plan will cost me least?**

Usage costs the same on every plan, so choose on limits and support, not on rates. Free and Team include some usage every month; Pay As You Go has no monthly fee. RAM is almost always the line that dominates, so reducing per-sprite memory usually beats changing plans.

**What concurrency limits come with my plan?**

Limits are per-org and come from your Fly.io plan: up to 3 Sprites on Free, 100 on Pay As You Go and 2,500 on Team. If you hit the ceiling you'll see `max sprites per org exceeded` on provision. That's a limit, not an extra charge; nothing bills for being blocked.

**The usage meter in the Sprites dashboard doesn't match my invoice.**

The invoice is authoritative. Bills are only finalised at month end, and we'll reconcile against the underlying billing data and credit any discrepancy before then.

**Is bandwidth or egress billed for Sprites?**

No. Sprites bandwidth isn't metered today. (Any egress lines on your invoice come from Machines, not Sprites.)

**Will my Fly.io account credits pay for Sprites?**

Yes. Credits apply to Sprites usage like any other usage on your account.

**Does my plan include support?**

Free and Pay As You Go have community support, and on Pay As You Go you can buy a support plan on top. Team includes Standard support.

**I already have a Sprites plan. What happens to it?**

You keep it. Sprites plans (Adventurer through Mythic) are no longer sold, but yours carries on as before, and you can still change or cancel it under Sprites Billing in the dashboard. Its allowance of CPU-hours, RAM GB-hours and storage still applies, with anything above it billed at standard rates, and the support it includes stays. Your limits are the higher of your Sprites plan's and your Fly.io plan's. Account credits pay for usage, not for the plan's monthly fee.

## More

- Documentation: https://docs.fly.io/sprites · API reference: https://docs.fly.io/sprites/api
- Setting up an agent-ready development environment on a Sprite: https://fly.io/sprites/agent-ready.md
- Authenticating — the Fly CLI, tokens, the MCP server: https://fly.io/auth.md
- Release notes: https://fly.io/sprites/release-notes/
- Fly.io overview: https://fly.io/index.md · Fly Machines, for running what the agent builds: https://fly.io/machines.md
- Status https://status.flyio.net/ · Community https://community.fly.io/ · Support https://docs.fly.io/about/support
