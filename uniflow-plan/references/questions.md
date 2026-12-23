# Guided questions

## Ask through the host

Inspect the tools exposed in the current mode. Prefer structured user input. Examples include request_user_input or request_user_input_async in Codex, AskUserQuestion in Claude Code, question in OpenCode and ask_user in Gemini CLI. Follow the exposed schema and limits. If no question tool is callable, ask the same questions as numbered choices in chat. Never print a fake tool call, ask the user to install an integration or use a shell prompt.

Use a short, localized question per decision. Offer two to four concrete choices when useful. Put a recommended choice first with its benefit when the context supports it. Keep custom answers possible. Use free text for names, ideas and unusual constraints. Do not duplicate a host-provided custom answer field. Keep secrets out of questions.

Group independent decisions in rounds of one to three questions, respecting smaller tool limits. Wait for the reply, including when the tool returns asynchronously. Accept a short answer, edits, partial replies or a request for guidance. Treat “yes” as accepting a clear recommendation only. Keep unanswered branches open. If a tool fails, switch to chat without repeating answered questions. If input is dismissed, pause that branch.
