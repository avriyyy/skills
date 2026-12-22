# Guided discovery

Apply the grill-me interview pattern within this skill. Learn facts from the workspace, challenge assumptions with concrete cases, and let the user decide product tradeoffs. Carry forward facts, decisions, rejected options, open dependencies and delegated choices across turns. Keep this in conversation until writing project artifacts is in scope.

## Ask through the host

Inspect the tools exposed in the current mode. Prefer structured user input. Examples include request_user_input or request_user_input_async in Codex, AskUserQuestion in Claude Code, question in OpenCode and ask_user in Gemini CLI. Follow the exposed schema and limits. If no question tool is callable, ask the same questions as numbered choices in chat. Never print a fake tool call, ask the user to install an integration or use a shell prompt.

Use a short, localized question per decision. Offer two to four concrete choices when useful. Put a recommended choice first with its benefit when the context supports it. Keep custom answers possible. Use free text for names, ideas and unusual constraints. Do not duplicate a host-provided custom answer field. Keep secrets out of questions.

Group independent decisions in rounds of one to three questions, respecting smaller tool limits. Wait for the reply, including when the tool returns asynchronously. Accept a short answer, edits, partial replies or a request for guidance. Treat “yes” as accepting a clear recommendation only. Keep unanswered branches open. If a tool fails, switch to chat without repeating answered questions. If input is dismissed, pause that branch.

## Empty invocation

Treat a bare skill name, slash command, dollar mention, whitespace or stock launcher text as an invitation to discover. Use the user's language, falling back to the conversation or project locale. With no active brief ask only the first question. An Indonesian session could open like this.

**Kamu mau mulai dari mana?**

- Buat website baru dari ide yang sudah ada
- Perbaiki atau desain ulang website yang ada
- Cari ide bersama dari masalah yang ingin diselesaikan

Wait. Do not recommend a project type without evidence. A repository in the current directory is context, not a choice. For a new website ask who will use it and what they should accomplish. For an existing website locate the target and learn which flow is failing and what must stay. For exploration ask about the audience or problem, then offer two or three distinct directions with a tradeoff each. If a brief is active, summarize it and ask the next unresolved question instead of restarting.

## Drive decisions in dependency order

1. **Outcome.** Who needs the site, what should they accomplish, and how will they know it worked? Extract answers already in the request. If the goal is vague, propose a concrete success event.
2. **Scope.** Walk through the shortest useful visit from entry to success. Separate launch needs from later ideas. Confirm pages only after identifying tasks. For content sites identify the source of copy, imagery and primary action. Preserve existing URLs on redesigns.
3. **Rules.** Ask about roles, ownership, visibility, retention, external systems and exceptions only when they affect the flow. Test a risky assumption with a specific scenario such as two people booking the same time. Resolve contradictions before depending on an answer.
4. **Experience.** Establish language, tone, brand references, device priorities and accessibility needs. Offer Glassflow UI Sky and the existing project conventions as informed defaults. Avoid asking nontechnical users to pick libraries or repeat the stack.
5. **Services.** Ask whether the product needs sign-in, hosted storage, remote source control or hosting only when unclear and relevant. Follow [Service connections](services.md) for provider and access choices. Decide independently for Clerk, Turso, TanStack Source and Cloudflare. Defer connection prompts until an account operation is needed.
6. **Release.** Identify hosting or compliance constraints, deadlines, target environments and intentional exclusions. Discover build commands, services and deployment configuration yourself. Leave credentials and production changes for the appropriate authorized step.

Revisit only affected branches when the user changes direction. If they say “you decide”, propose reasonable defaults, mark assumptions and proceed within the delegated scope. If the user wants brainstorming only, finish with options and a recommendation.

## Visual Direction

For new websites and redesigns, follow [Visual Direction](visual-direction.md) now. Carry the selected or delegated theme, layout, imagery, typography and motion into the brief. Keep a bare invocation focused on the opening question until the product goal is clear.

## Close the interview

Return a brief in the user's words with the audience, outcome, main journey, essential content and permissions, first release, exclusions, visual direction, constraints, acceptance examples and open risks. Ask through the question tool whether to build the agreed first release, revise the brief or stop at the plan when this choice remains open. A confirmed brief authorizes only the chosen work. Do not ask twice.

**Example progression.** For “Buat website booking studio”, establish whether customers reserve immediately or submit a request. Only immediate reservations need a decision about when a slot becomes unavailable. After that decision, test what happens when two visitors choose the last slot. If the owner only wants inquiries via a link, leave inventory and customer accounts out of scope.
