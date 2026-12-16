---
title: "E2B Pricing"
description: "E2B plans, per-second sandbox usage rates, concurrency limits, and enterprise pricing options."
url: "https://e2b.dev/pricing"
---

# E2B Pricing

> E2B combines a plan with usage-based sandbox charges. Running sandboxes are billed per second for provisioned CPU and RAM. Sandbox disk is included with every plan at no extra cost.

## Set up E2B

1. If there's no E2B API key yet (no `E2B_API_KEY` in the environment or the project's `.env` file): sign up at https://console.e2b.dev/sign-up?signup_source=agent (a person completes this step in a browser), then create an API key at https://console.e2b.dev/?tab=keys. The key starts with `e2b_`; set it as `E2B_API_KEY`.
2. Install the SDK: `pip install "e2b>=2.56"` (Python 3.11+) or `npm install e2b` (Node.js 22.19+).
3. Create a sandbox with `Sandbox.create()` and run a command in it. With no arguments it uses the `base` template: 2 vCPU and 512 MiB of RAM. Step-by-step setup for agents: https://e2b.dev/SKILL.md
4. Build a custom template so every sandbox created from it starts with the project's dependencies installed and the CPU and RAM it needs (`cpuCount` and `memoryMB`; `cpu_count` and `memory_mb` in Python): https://docs.e2b.dev/template/quickstart.md
5. Hobby includes a one-time $100 in usage credits, 10 concurrent sandboxes, up to 1 hour of continuous runtime per sandbox, and up to 8 vCPU and 8 GiB of RAM per sandbox. Pro ($150 a month plus usage) raises this to 100 concurrent sandboxes, expandable to 1,100 with concurrency add-ons, and 24 hours of continuous runtime. A Pro sandbox can also have up to 8 vCPUs and 8 GiB of RAM, or up to 32 vCPUs and 32 GiB on request to support@e2b.dev.

## Plans

### Hobby

- $0 monthly plan fee.
- One-time $100 in usage credits.
- Up to 10 concurrently running sandboxes.
- Up to 8 vCPUs and 8 GiB of RAM per sandbox.
- Up to 1 hour per sandbox session.
- 10 GiB of sandbox disk, included.
- Community support.
- No credit card required to start. Some accounts are asked to verify with a one-time $5 card payment to help prevent abuse. The $5 is added to your project as usage credits and is non-refundable.

### Pro

- $150 monthly plan fee, plus usage.
- Up to 100 concurrently running sandboxes.
- Up to 24 hours per sandbox session.
- 20 GiB of sandbox disk, included.
- Up to 8 vCPUs and 8 GiB of RAM per sandbox, or up to 32 vCPUs and 32 GiB on request to support@e2b.dev.
- Optional concurrency add-ons increase the limit to 600 or 1,100 sandboxes.
- Optional SSO add-on.

### Enterprise

- Custom deployment, pricing, billing, support, and limits.
- Tens of thousands of concurrent sandboxes, a custom limit set per customer.
- [Rogo](https://e2b.dev/customers/rogo.md) runs 10,000 to 15,000 concurrent sandboxes. [ClickUp](https://e2b.dev/customers/clickup.md) spins up thousands of sandboxes within a minute.
- Up to 32 vCPUs and 32 GiB of RAM per sandbox.
- Enterprise starts at a $2,000 monthly commit.
- SSO and SCIM are included.
- Contact E2B for workloads that need more powerful compute, higher concurrency, BYOC, or negotiated terms.

## Published usage rates

| Resource | Rate |
| --- | ---: |
| vCPU | $0.000014 per vCPU-second |
| RAM | $0.0000045 per GiB-second |
| Disk | Free |

CPU and RAM are set when building a template, up to the plan's per-sandbox limits listed above. A template's vCPUs are 1 or an even number; its RAM (`memoryMB`, or `memory_mb` in Python) is an even number of MiB, at least 128. In the `e2b` SDK, `Sandbox.create()` with no arguments uses the `base` template: 2 vCPUs and 512 MiB of RAM. A template built without a size gets 2 vCPUs and 1 GiB; the code interpreter template has 2 vCPUs and 2 GiB, and the desktop template 8 vCPUs and 8 GiB. Total usage depends on the selected resources and aggregate runtime across all sandboxes. Sandboxes are CPU-only; E2B does not offer GPU sandboxes.

## Concurrency add-ons

| Plan | Maximum concurrent sandboxes | Monthly plan and add-on fee |
| --- | ---: | ---: |
| Hobby | 10 | $0 |
| Pro | 100 | $150 |
| Pro+ | 600 | $650 |
| Pro++ | 1,100 | $1,150 |

Usage charges are separate from these monthly fees.

## SSO add-on

| Plan | Single sign-on (SSO) |
| --- | --- |
| Hobby | Not available. Upgrade a project to Pro first. |
| Pro | $300 a month per workspace, no per-seat fee |
| Enterprise | Included, with SCIM provisioning |

SSO connects an OIDC identity provider to an E2B workspace. It covers every project and member in the workspace. It includes domain verification, a Require SSO setting, and just-in-time membership. SCIM is Enterprise-only. Announcement: https://e2b.dev/resources/introducing-sso-for-e2b-workspaces

## Next steps

- [Use the interactive cost estimator](https://e2b.dev/pricing#usage-cost-calculator).
- [Start in the E2B Console](https://console.e2b.dev/sign-up?signup_source=agent).
- [Read the quickstart](https://docs.e2b.dev/quickstart).
- [Contact E2B for Enterprise pricing](https://e2b.dev/contact.md).
