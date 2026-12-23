# Optional service connections

Apply this flow separately to each provider. Track the need, chosen provider, access preference, target environment and verified capability in the current brief. Keep credentials and private identifiers out of the brief.

## Decide when to ask

1. **Establish the need.** A public page may need no sign-in. A local prototype may need no hosting account. Skip unrelated services entirely, including setup prompts. Read the existing choices before asking. Preserve an existing provider unless the user requests a change.
2. **Choose the service.** If a capability matters and the provider is undecided, use the host's question tool. Explain the benefit in product terms. Offer the relevant default, an existing or different provider, and defer or omit where feasible. Do not propose Clerk just because the site has a contact form.
3. **Distinguish code from account access.** Writing an integration, reading public documentation or building locally usually needs no remote account access. Use the SDK at runtime. MCP is for the agent to inspect or manage the selected service. Never ship MCP credentials to the application.
4. **Choose how to access the account.** When the requested work needs a remote operation, inspect the active tool inventory and permitted server configuration before suggesting setup. Prefer an official MCP that supports the operation. If the user has not chosen an access method, explain the exact task and offer MCP, user-managed setup, or deferral through the host's question tool. Respect a previously stated preference, including an explicit request for a CLI or dashboard.

## Check the connection

| Observed state | Next action |
|---|---|
| Matching account tools are callable and the user wants MCP | Run the smallest relevant read-only check, such as whoami if exposed. Verify the intended account, project or workspace and environment. Reuse the connection. |
| Configured but disabled, signed out or expired | Offer enablement or reauthorization on the existing entry. Recheck tools after reconnecting. |
| Documentation only, wrong account or insufficient permissions | Explain the missing capability. Offer a narrower authorization or manual step. Avoid duplicate installs and privilege escalation. |
| No matching entry or tools and MCP was selected | Send only the chosen service's official setup link and remote URL below. Ask the user to add it through their agent's MCP settings and complete provider sign-in. |
| Discovery unavailable or failed | State that availability is unknown. Retry once if appropriate, then ask whether it is configured or offer the setup guide. Never infer absence from a timeout. |
| Manual, deferred or declined | Respect that choice. Continue local work and list any outstanding external step. Do not prompt again unless the scope changes. |

An installed plugin, an SDK dependency and a working MCP connection are different signals. Match by provider and capability, including renamed connections. Do not read secrets while inspecting settings. If the host only exposes active tools, describe the server as unavailable in this session.

## Official connections

Use the setup guide for clickable installation instructions. Paste the remote URL into a client supporting Streamable HTTP and OAuth. Opening the URL in a browser alone does not connect an agent.

| Service | Setup guide | Remote URL to copy | Confirm before acting |
|---|---|---|---|
| Cloudflare | [Cloudflare MCP setup](https://developers.cloudflare.com/agents/model-context-protocol/cloudflare/servers-for-cloudflare/) | `https://mcp.cloudflare.com/mcp` | Account, Worker or project, environment and required permissions |
| Clerk | [Clerk MCP setup](https://clerk.com/docs/guides/ai/mcp/clerk-mcp-server) | `https://mcp.clerk.com/mcp` | Workspace, application, development or production instance and role |
| Turso | [Turso MCP setup](https://docs.turso.tech/integrations/mcp) | `https://mcp.turso.ai/mcp` | Organization, database, environment and SQL access |
| TanStack Source | [Source MCP setup](https://source.tanstack.com/docs/mcp) | `https://source.tanstack.com/mcp` | Source account, repository, target branch and review permissions |

**Turso.** Skip account setup for local schema design and migration generation. For authorized remote inspection, start with database metadata. Avoid reading customer rows when the schema is enough. Check the target and write authorization before applying migrations or changing data.

**TanStack Source.** Local Git work requires no forge connection. Use the Source endpoint for repository, issue, pull request and CI operations on Source. Verify the repository against the existing remote. Keep an existing GitHub or other forge workflow unless the user requests migration.

For any other chosen service, check its official documentation for a supported connection first. Never guess an endpoint. If an official connection is unavailable, offer the provider's documented manual workflow or an authorized alternative.

**Example for a missing connection after opting in**

> Untuk mengecek Worker staging, tambahkan [MCP Cloudflare](https://developers.cloudflare.com/agents/model-context-protocol/cloudflare/servers-for-cloudflare/) lewat pengaturan MCP agenmu. Masukkan `https://mcp.cloudflare.com/mcp`, lalu masuk dan pilih akun yang sesuai. Cukup beri akses baca untuk pengecekan ini.

Follow with one native question offering “Sudah terhubung, cek lagi”, “Saya atur sendiri”, or “Lanjut lokal dulu”. Use the user's language. Never request secrets in chat. On confirmation, rediscover tools and verify access before resuming. If a reload is necessary, save a short nonsecret handoff describing the pending operation. Continue independent work meanwhile.

Connection consent covers only the requested access. Confirm the intended target before any change and honor the authorized scope. Do not auto-install servers, switch providers, modify DNS, create production instances, grant roles or deploy based on a connection alone. Verify the result of authorized writes before retrying. Report what ran and what remains pending.
