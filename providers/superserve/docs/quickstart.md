---
agent:
  instructions: Use this search API to find relevant content across this site with keywords or natural-language queries, instead of crawling individual pages. Results are returned in Markdown.
  endpoint: https://docs.superserve.ai/.well-known/search?q={query}
  method: GET
  documentation: https://developers.cloudflare.com/ai-search/how-to/search-for-agents/
---

> ## Documentation Index
> Fetch the complete documentation index at: https://docs.superserve.ai/llms.txt
> Use this file to discover all available pages before exploring further.

# Quickstart

> Start free, no card required. Create your first sandbox, run a command, and read a file.

Install the SDK, set your API key, and create a sandbox.

Start free, no card required. A new account gets a limited free trial for its first sandbox. Add a card and choose a plan to continue once the trial credit is used up.

## 1. Install the SDK

```bash npm theme={"theme":{"light":"github-light","dark":"github-dark-default"}}
npm install @superserve/sdk
```

```bash pip theme={"theme":{"light":"github-light","dark":"github-dark-default"}}
pip install superserve
```

## 2. Set your API key

Sign up for free in the [Superserve Console](https://console.superserve.ai?utm_source=docs\&utm_medium=link), no card required. Grab your API key and export it.

```bash theme={"theme":{"light":"github-light","dark":"github-dark-default"}}
export SUPERSERVE_API_KEY=ss_live_...
```

See [Get an API key](https://docs.superserve.ai/api-key.md) for more options.

## 3. Create a sandbox and run a command

```typescript TypeScript theme={"theme":{"light":"github-light","dark":"github-dark-default"}}
import { Sandbox } from "@superserve/sdk"

const sandbox = await Sandbox.create({ name: "quickstart" })

const result = await sandbox.commands.run("echo 'Hello from Superserve!'")
console.log(result.stdout)

await sandbox.files.write("/tmp/hello.txt", "Hello, world!")
const content = await sandbox.files.readText("/tmp/hello.txt")
console.log(content)

await sandbox.kill()
```

```python Python theme={"theme":{"light":"github-light","dark":"github-dark-default"}}
from superserve import Sandbox

sandbox = Sandbox.create(name="quickstart")

result = sandbox.commands.run("echo 'Hello from Superserve!'")
print(result.stdout)

sandbox.files.write("/tmp/hello.txt", "Hello, world!")
content = sandbox.files.read_text("/tmp/hello.txt")
print(content)

sandbox.kill()
```

## 4. Run it

Save the TypeScript as `index.mts` or the Python as `main.py`, then run it:

```bash TypeScript theme={"theme":{"light":"github-light","dark":"github-dark-default"}}
npx tsx index.mts
```

```bash Python theme={"theme":{"light":"github-light","dark":"github-dark-default"}}
python3 main.py
```

> [!NOTE]
>
> The TypeScript uses top-level `await`, which Node only allows in ES modules. The `.mts` extension makes the file one. To use `.ts` instead, set `"type": "module"` in your `package.json`.

## Where to go next

Moving existing code to Superserve? Follow the migration guide for [Cloudflare Sandbox](https://docs.superserve.ai/guides/migrate-from-cloudflare.md), [Daytona](https://docs.superserve.ai/guides/migrate-from-daytona.md), [E2B](https://docs.superserve.ai/guides/migrate-from-e2b.md), [Modal](https://docs.superserve.ai/guides/migrate-from-modal.md), or [Vercel Sandbox](https://docs.superserve.ai/guides/migrate-from-vercel-sandbox.md).

> [card] [Run commands](https://docs.superserve.ai/commands/overview.md)
>
> Sync, streaming, cwd, env, timeouts.

> [card] [Pause & resume](https://docs.superserve.ai/sandbox/lifecycle.md)
>
> Checkpoint state to save money between runs.

> [card] [Metadata](https://docs.superserve.ai/sandbox/metadata.md)
>
> Tag and query sandboxes at scale.

> [card] [Networking](https://docs.superserve.ai/sandbox/networking.md)
>
> Restrict egress to specific domains or CIDRs.


This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.