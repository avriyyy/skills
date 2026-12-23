---
name: uniflow-webframe
description: Design or implement application architecture, routes, server logic, authentication, forms and persistence using the Uniflow stack. Use for scoped engineering work with an existing product goal.
---

# Uniflow Webframe

Read [Writing rules](references/writing.md) before replying. Default to Caveman Full in chat unless the user chose another style. Use natural prose for deliverables. Use ASCII hyphens (-) instead of em or en dashes in original writing.

Inspect the current stack and preserve existing integrations. If invoked alone, ask which user flow or technical boundary to build. Distinguish an architecture proposal from authorized implementation.

1. Read [Application boundaries](references/architecture.md). Define the actor, input, success result, access rules and failure cases. Inspect installed versions and choose only the needed layers.
2. For new apps prefer TanStack Start with SolidJS, TypeScript, Effect, Formisch and Valibot, Drizzle with Turso and TanStack DB. Use local fixtures for integrations. Keep account configuration and remote changes outside this workflow. Keep the existing visual system. Isolate React-only controls from Solid JSX.
3. Start with a failing behavior example. Implement one vertical slice from route to validated command, authorized domain operation, durable state and a reconciled UI. Include pending, empty, denied and recovery paths where relevant.
4. Run type checks, integration tests and the production build. Check data isolation, retries and a fresh read after mutation. Summarize changed boundaries, migration requirements and evidence. Leave publishing and production changes outside a local build request.
