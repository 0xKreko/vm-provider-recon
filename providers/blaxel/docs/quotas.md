---
agent:
  instructions: Use this search API to find relevant content across this site with keywords or natural-language queries, instead of crawling individual pages. Results are returned in Markdown.
  endpoint: https://docs.blaxel.ai/.well-known/search?q={query}
  method: GET
  documentation: https://developers.cloudflare.com/ai-search/how-to/search-for-agents/
---

> ## Documentation Index
> Fetch the complete documentation index at: https://docs.blaxel.ai/llms.txt
> Use this file to discover all available pages before exploring further.

# Usage and quotas

> Monitor account usage in the Blaxel Console, view current quotas for sandboxes, agents, jobs, and other resources, and request quota increases.

The Blaxel Console provides detailed analytics for you to monitor account usage. You can also see your account's current quotas, and request an increase in quotas if required.

## Quotas

### Quota tiers

Blaxel has a quota tiering system that unlocks higher limits and features on the platform as your tier progresses.

Higher tiers have access to higher limits such as more standby/concurrent sandboxes, more concurrent jobs, higher sandbox and volume sizes, longer sandbox TTLs. They also have access to gated features such as custom domains, dedicated IPs and more.

You can see the [limits and features of each tier](https://app.blaxel.ai/account/quotas) in the **Quotas** tab.

* Click the workspace name at the bottom left of the Blaxel Console.
* In the sub-menu, click **Account**.
* Click the **Quotas** tab.

![Quotas](https://mintcdn.com/blaxel/opPwRTewCbLy-pVp/images/administration/all-quotas.webp?fit=max\&auto=format\&n=opPwRTewCbLy-pVp\&q=85\&s=96aa952e63515bee009156e1fdf3d550)

#### How tiers are calculated

Your current tier is evaluated continuously based on your **30-day top-up volume**. This is the total amount of real funds added to your Blaxel wallet via manual or automated top-ups over the trailing 30 days.

**Top-ups are not flat fees**: Funds added to meet a tier requirement are deposited directly into your account balance. These funds are subsequently used to pay for your standard compute and storage consumption.

**Promotional credits do not unlock tiers**: Promotional credits (such as startup program grants) and previously accumulated balances automatically apply toward your active infrastructure costs. However, they do not count toward the 30-day top-up volume required to unlock or maintain a quota tier.

#### Maintaining your tier

Because tier eligibility relies on a rolling 30-day window, your tier will automatically adjust if your top-up volume decreases. If your 30-day top-up volume falls below your current tier's threshold, your workspace will be downgraded, which may result in blocked resource creation if you exceed the lower tier's limits.

To prevent service disruptions and maintain your quotas without manual intervention, you can configure **Auto top-up** in the Billing section of your Console.

### Quota usage

Blaxel also lets you view and manage quotas associated with your account.

Quotas for your account are listed in the **All current quotas** section.

![Quotas](https://mintcdn.com/blaxel/opPwRTewCbLy-pVp/images/administration/current-quotas.webp?fit=max\&auto=format\&n=opPwRTewCbLy-pVp\&q=85\&s=f11544624bf97c7f3a852bf7f1385164)

This section provides details on quotas for:

* Deployed sandboxes, agents, MCP servers, model APIs, policies, triggers, and jobs
* Sandboxes: volumes, volume templates, default TTL, previews, volume sizes and versions
* Jobs: maximum parallel executions, maximum concurrent tasks
* Workspaces: users, service accounts, integrations, custom domains, revisions, timeouts

### Increase account quotas

#### Automatically increase quotas via top-up

To unlock access to [higher quotas and limits](https://app.blaxel.ai/account/quotas), you must upgrade to a higher tier by topping up the appropriate amount of credit in your account. These top-up amounts go directly into your Blaxel wallet. This is not a fee for the tier itself, but rather a pre-payment for the usage you are about to run.

### Manually request a quota increase

**Upgrading to a higher tier** is the usual way to unlock higher quotas for your account. In case of issues, it is also possible to manually request an increase in quotas for your account through the Blaxel Console. To do this:

* Click the pencil icon.
* Input the requested quota value.

![Quotas](https://mintcdn.com/blaxel/opPwRTewCbLy-pVp/images/administration/request-quota-1.webp?fit=max\&auto=format\&n=opPwRTewCbLy-pVp\&q=85\&s=584712c1de48dd63b8571d20a6bb468e)

In some cases, you may see an **Upgrade** button instead of a pencil icon. Click this to access our payment gateway, in which you can provide details for payment.

![Quotas](https://mintcdn.com/blaxel/opPwRTewCbLy-pVp/images/administration/request-quota-2.webp?fit=max\&auto=format\&n=opPwRTewCbLy-pVp\&q=85\&s=b59f1cef16a7bcb66d61b8377f049591)

> [!NOTE]
>
> Accounts on the free plan are not eligible for quota upgrades and will not see the option to request a quota increase in the Blaxel Console.

## Best practices for quota management

### Configure sandbox TTL

Keeping inactive sandboxes in standby consumes snapshot storage and counts against your quota limits. To optimize costs and quota usage, we recommend setting a Time-To-Live (TTL) of 7 to 60 days (depending on your re-activation patterns) to automatically prune dormant sandboxes.

### Monitor usage alerts

Blaxel automatically dispatches an email notification to workspace administrators when your infrastructure usage reaches 90% of your current tier's quota.

## Analytics

Blaxel Billing Explorer provides detailed cost and usage analytics at account level. These metrics are available for the current billing period, last 30 days, last 7 days, and last 24 hours.

To view usage analytics for your account:

* Click the workspace name at the bottom left of the Blaxel Console.
* Click **Account**.
* Click the **Subscription** tab.
* Navigate to the **Usage analytics** section of the page.

The usage analytics section provides details on:

* Total compute runtime usage/cost for sandboxes, agents, batch jobs or MCP servers
* Total deployment image and snapshot storage usage/cost
* Total volume storage usage/cost
* Total number/cost of asynchronous requests

You can toggle between usage and cost metrics using the switch in the top right corner of the section.

![Usage analytics](https://mintcdn.com/blaxel/opPwRTewCbLy-pVp/images/administration/usage.webp?fit=max\&auto=format\&n=opPwRTewCbLy-pVp\&q=85\&s=3d078271019f92e5e8080f6caee73691)


This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.