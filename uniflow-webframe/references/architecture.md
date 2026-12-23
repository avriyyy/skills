# Application boundaries

For new applications use the defaults below. Start with the smallest complete flow the brief needs. A static portfolio can ship without a sign-in flow or a database. For existing applications check the lockfile, routes, build plugins, test runner and environment first. Keep existing choices outside the requested scope. Verify current adapters against upstream docs and installed types. If a material conflict remains, explain the smallest options and use the host's question tool for the tradeoff.

| Boundary | Default | Responsibility |
|---|---|---|
| Contract | [AEL](https://ael.sh/docs/) | Bind intent and invariants to implementation and tests |
| Web | [TanStack Start for Solid](https://tanstack.com/start/latest/docs/framework/solid/overview) and TypeScript | Routes, SSR, loaders, server functions and error boundaries |
| Presentation | [Astryx](https://astryx.atmeta.com/) and [StyleX](https://stylexjs.com/) | Glassflow UI theme and isolated React controls inside the Solid app |
| Forms | [Formisch](https://formisch.dev/) and [Valibot](https://valibot.dev/) | Accessible fields, validation and typed input contracts |
| Identity | [Clerk](https://clerk.com/docs/reference/backend/authenticate-request) | Establish a verified principal on every protected request |
| Domain | [Effect](https://effect.website/) | Use cases, typed errors, dependencies and resource lifetime |
| Persistence | [Drizzle ORM](https://orm.drizzle.team/docs/connect-turso) and [Turso](https://docs.turso.tech/) | Schema, migrations, durable writes and constraints |
| Client data | [TanStack DB for Solid](https://tanstack.com/db/latest/docs/framework/solid/overview) | Reactive collections, optimistic changes and reconciliation |
| Evidence | [TanStack Oracles](https://github.com/TanStack/oracles) and `tla-ts` | Behavioral laws and bounded model checking |
| Delivery | [TanStack Source](https://source.tanstack.com/docs) and [Cloudflare Workers](https://tanstack.com/start/latest/docs/framework/solid/guide/hosting) | Git review and edge runtime |

Apply provider guidance only to selected services. Develop against local adapters and disposable test data. Generate migration files for review and test them on an isolated copy. Leave live changes to a separately authorized delivery task. Use project-approved, pinned tools for verification.

## Build one request end to end

1. Use the Solid framework guide and @tanstack/solid-start. Render meaningful HTML on the server. Put route data in a loader, UI-local state in Solid signals, and multi-record reactive views in @tanstack/solid-db. Keep a single owner for each value. Create request-scoped clients for private SSR data.
2. Use @formisch/solid for validation timing, pending state and accessible field messages. Share a browser-safe Valibot input schema with the server. Parse the original request again on the server. Keep output types distinct from transport types, especially transformed dates or amounts. Preserve input on rejection and focus the first invalid field.
3. Use a documented Clerk integration for the installed Solid stack. If the framework SDK targets React, use Clerk's browser JS SDK in a client boundary and the backend SDK on the Worker. Handle signed-out, expired and handshake responses before running a protected action. Validate the allowed origins and authorized parties for the environment. Apply CSRF protection for cookie-authenticated writes. Derive subject and organization from verified server identity. Check tenant, role and resource ownership for each operation.
4. Keep Start server functions and HTTP routes thin. Pass a validated command and principal to an Effect use case. Supply request-scoped identity, repositories, clock and external services via Effect Context and Layers. Use one runtime boundary per request, typed domain failures and explicit resource cleanup. Limit retries to safe operations. Translate invalid input, unauthenticated, forbidden, conflict and temporary failure into stable UI outcomes. Keep server internals out of responses.
5. Use Drizzle's SQLite schema with Turso. For hosted libSQL on Workers check the web driver pair drizzle-orm/libsql/web and @libsql/client/web against pinned versions. Read secrets from server bindings. Include ownership in predicates, enforce uniqueness in storage, and use an atomic conditional write or supported transaction for contested updates. Test actual driver behavior. Generate and review migrations outside request handlers.
6. Return a minimal canonical record with stable identifiers. Implement explicit collection load and mutation handlers. Resolve a mutation only after the server outcome and required reconciliation. Revert rejected optimistic state, refetch conflicts, and isolate collections by signed-in identity. Clear private data on sign-out or organization change. Never assume Turso writes automatically synchronize TanStack DB.

## Example path

For a reservation, send a slot ID and stable request ID from the validated form. Resolve the customer on the server. In the Effect service check eligibility, then atomically claim the slot. A duplicate request from the same customer returns its original result. A competing customer receives a conflict without another customer's details. Refresh the collection and offer another time. Check a fresh read after reload and a second session racing the first.

Keep server credentials, Clerk secrets, database clients and privileged Effect layers out of browser imports. Test with two identities and a missing session. Measure the initial bundle and verify Worker compatibility before adding runtime dependencies.
