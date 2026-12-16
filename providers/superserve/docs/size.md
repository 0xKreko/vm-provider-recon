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

# Choose a custom size

> Fix a sandbox's vCPU and memory at create, within its template's size range.

By default, a sandbox gets its template's size. If the template has a size range, you can instead choose `vcpu` and/or `memoryMib` within it when you create the sandbox, and the sandbox stays at that size. One template can then serve a small sandbox for a quick script and a large one for a build.

A size range is not the same as growth. A size range lets each sandbox pick its size once, at create. Growth (`vcpuMax` / `memoryMaxMib`) lets a running sandbox grow with load; see [Memory resizing](https://docs.superserve.ai/sandbox/live-memory-resizing.md) and [CPU resizing](https://docs.superserve.ai/sandbox/live-cpu-resizing.md).

## Build a template with a size range

Set `sizeRange` / `size_range` on the template. The range starts at the template's `vcpu` and `memoryMib`, and goes up to `vcpuMax` and `memoryMaxMib` inside `sizeRange`. Set one or both.

```typescript TypeScript theme={"theme":{"light":"github-light","dark":"github-dark-default"}}
import { Template } from "@superserve/sdk"

const template = await Template.create({
  name: "my-env",
  from: "python:3.11",
  vcpu: 1,
  memoryMib: 2048,
  sizeRange: { vcpuMax: 4, memoryMaxMib: 8192 },
})
await template.waitUntilReady()
```

```python Python theme={"theme":{"light":"github-light","dark":"github-dark-default"}}
from superserve import Template, TemplateSizeRange

template = Template.create(
    name="my-env",
    from_="python:3.11",
    vcpu=1,
    memory_mib=2048,
    size_range=TemplateSizeRange(vcpu_max=4, memory_max_mib=8192),
)
template.wait_until_ready()
```

```bash CLI theme={"theme":{"light":"github-light","dark":"github-dark-default"}}
superserve template create my-env --from python:3.11 \
  --vcpu 1 --memory 2G \
  --size-range-vcpu-max 4 --size-range-memory-max 8G
```

With the [MCP server](https://docs.superserve.ai/integrations/mcp.md), pass `size_range` to `sandbox_template_create`.

The maximums follow the same rules as growth: greater than the base, at most 4 times it, within your plan's limits, and for memory a multiple of 128 MiB above `memoryMib`. A vCPU maximum is at most 32.

Sandboxes that don't choose a size get the template's base size. To also let those sandboxes grow with load, set `vcpuMax` / `memoryMaxMib` on the template too, equal to the size range's maximum. A sandbox that chooses a size never grows.

The template reports its range:

```typescript TypeScript theme={"theme":{"light":"github-light","dark":"github-dark-default"}}
console.log(template.vcpu, template.sizeRange?.vcpuMax) // 1 4
```

```python Python theme={"theme":{"light":"github-light","dark":"github-dark-default"}}
print(template.vcpu, template.size_range.vcpu_max)  # 1 4
```

## Choose a size

Pass `vcpu`, `memoryMib` / `memory_mib`, or both.

```typescript TypeScript theme={"theme":{"light":"github-light","dark":"github-dark-default"}}
import { Sandbox } from "@superserve/sdk"

const sandbox = await Sandbox.create({
  name: "build",
  fromTemplate: "my-env",
  vcpu: 3,
  memoryMib: 6144,
})
```

```python Python theme={"theme":{"light":"github-light","dark":"github-dark-default"}}
from superserve import Sandbox

sandbox = Sandbox.create(
    name="build",
    from_template="my-env",
    vcpu=3,
    memory_mib=6144,
)
```

```bash CLI theme={"theme":{"light":"github-light","dark":"github-dark-default"}}
superserve sandbox create --name build --template my-env --vcpu 3 --memory 6G
```

With the [MCP server](https://docs.superserve.ai/integrations/mcp.md), pass `vcpu` and `memory_mib` to `sandbox_create`.

* **`vcpu`**: whole vCPUs from the template's `vcpu` to its `sizeRange.vcpuMax`.
* **`memoryMib`**: MiB from the template's `memoryMib` to its `sizeRange.memoryMaxMib`, in 2 MiB steps from the minimum. For a 2048–8192 MiB range, 6144 works and 6145 doesn't.
* Both ends of the range are included. Values must also be within your plan's limits. See [Resource limits](https://docs.superserve.ai/templates/build-spec.md#resource-limits).

A fixed size holds through pause and resume. A resource you leave out keeps the template's default. In the example above, passing only `vcpu: 3` would give 3 vCPU and the template's 2048 MiB of memory.

The sandbox's info shows no maximum for a fixed dimension:

```typescript TypeScript theme={"theme":{"light":"github-light","dark":"github-dark-default"}}
const info = await sandbox.getInfo()
console.log(info.vcpuCount, info.vcpuMax) // 3 undefined
console.log(info.memoryMib, info.memoryMaxMib) // 6144 undefined
```

```python Python theme={"theme":{"light":"github-light","dark":"github-dark-default"}}
info = sandbox.get_info()
print(info.vcpu_count, info.vcpu_max)  # 3 None
print(info.memory_mib, info.memory_max_mib)  # 6144 None
```

## Forks

A [fork](https://docs.superserve.ai/sandbox/snapshots.md) keeps the original sandbox's size, including any range it grows in. You can also choose a size for it with `fromSnapshot` / `from_snapshot`:

* **`vcpu`** works when the original sandbox came from a template with a vCPU size range. The snapshot records that range, and the fork can take any count in it. For a snapshot of a 2 vCPU sandbox from a 1–4 vCPU template, 1, 3 and 4 all work.
* **`memoryMib`** works when the original sandbox had a fixed memory size. The fork can take any size in the snapshot's memory range, in 2 MiB steps from the minimum. A fork with less memory than the original must still fit the memory the original was using when the snapshot was taken; if it can't, the request fails and the error names the smallest size that fits.

```typescript TypeScript theme={"theme":{"light":"github-light","dark":"github-dark-default"}}
const fork = await Sandbox.create({
  name: "bigger-fork",
  fromSnapshot: snapshot,
  vcpu: 4,
})
```

```python Python theme={"theme":{"light":"github-light","dark":"github-dark-default"}}
fork = Sandbox.create(
    name="bigger-fork",
    from_snapshot=snapshot,
    vcpu=4,
)
```

```bash CLI theme={"theme":{"light":"github-light","dark":"github-dark-default"}}
superserve sandbox create --name bigger-fork --snapshot <snapshot-id> --vcpu 4
```

A snapshot of a fork records the same range, so a fork of a fork can choose again.

## Errors

| Status | Error | When |
| - | - | - |
| `400` | `ValidationError` | The value is outside the template's or snapshot's range, or the template has no size range for that resource. System templates such as `superserve/base` have none. |
| `400` | `ValidationError` | `vcpu` with a snapshot that has no recorded CPU range, for example one from a system template. |
| `400` | `ValidationError` | `memoryMib` with a snapshot of a sandbox that didn't have a fixed memory size. |
| `400` | `ValidationError` | `memoryMib` too small for the memory the original sandbox was using when the snapshot was taken. The message names the smallest size that fits. |
| `402` | `BillingError` with code `sandbox_exceeds_plan_limits` | The value is within range but above your plan's limits. See [Billing errors](https://docs.superserve.ai/errors.md#billing-errors-402). |
| `409` | `ConflictError` | The template was built before custom sizes were available. [Rebuild it](https://docs.superserve.ai/templates/lifecycle.md), or leave out `vcpu` and `memoryMib`. |
| `429` | `RateLimitError` with code `host_capacity` | There's no capacity for that size right now. Retry after a short wait. |

## Billing

A fixed size is billed at that size while the sandbox is active. A resource that grows with load is billed as described in [CPU resizing](https://docs.superserve.ai/sandbox/live-cpu-resizing.md#billing) and [Memory resizing](https://docs.superserve.ai/sandbox/live-memory-resizing.md#billing).


This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.