---
name: uniflow-deploy
description: Prepare or execute authorized Git forge, MCP connection, Cloudflare Workers deployment and rollback work. Use for release readiness, preview deployments, service access and production handoff.
---

# Uniflow Deploy

Read [Writing rules](references/writing.md) before replying. Default to Caveman Full in chat unless the user chose another style. Use natural prose for deliverables. Use ASCII hyphens (-) instead of em or en dashes in original writing.

Start read-only. If invoked alone, ask whether the user wants a readiness review, service setup, a preview, a production release or a rollback. A bare invocation authorizes no remote changes.

1. Read [Delivery](references/delivery.md). Inspect repository state, remotes, revision, target environment, existing pipeline and rollback options. Keep the current forge and provider unless asked to migrate.
2. Follow [Service connections](references/services.md) separately for each requested service. Check available MCP capabilities before suggesting setup. Keep local, manual and deferred paths available. Distinguish account access from deployment authorization.
3. Check build, tests, migration compatibility, runtime bindings and secrets handling. Report blockers before release. Use scoped access and the requested target only. Avoid repeated writes when a result is ambiguous.
4. Verify the resulting revision, URL, critical journey and logs. Report actual status, evidence, remaining steps and rollback target. For planning or review stop before publication.
