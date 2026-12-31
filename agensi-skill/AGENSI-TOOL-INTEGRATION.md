# Agensi tool integration plan

This file records the optional tools ContentPilot may use. Agensi's tool catalogue changes, so confirm the current display names and availability in the creator upload flow before submission. The skill must never claim a tool is enabled until Agensi shows it in the skill's tool list.

| Tool name to look for in Agensi | When ContentPilot uses it | Default usage discipline |
|---|---|---|
| Exa — Answer a question with citations | Focused research requiring cited evidence | One focused research call for a typical post |
| Linkup — Fetch a web page | Read the most important source page(s) in full | Usually 0–2 page fetches after search |
| Google — Related keyword ideas for a seed keyword | Live keyword ideas, search volume and CPC | One seed keyword query; specify market and language |
| Google — Google organic results for a keyword | Current SERP and competitor content review | Only when the brief requires live SERP analysis |
| OpenAI — GPT Image 2.5 Sunburst | Optional image generation | Only on explicit image request; default one image |

## Selection at upload

1. Upload the ZIP containing SKILL.md at its root.
2. Review Agensi's suggested tools. Select only tools matching the table above and the final skill instructions.
3. Do not exceed the platform's tool limit.
4. Check that every named tool appears in the skill's enabled tool list and that no "mentioned, not added" warning remains.
5. Check live prices in Agensi; do not copy prices into skill files or listing copy.

## Buyer cost and consent

- The buyer pays Agensi's separately quoted tool charges; these are not creator revenue.
- The skill purchase price is separate from tool usage.
- Use the smallest practical number of calls.
- Ask before large research plans, repeated lookups or multiple image generations.
- If the requested tool is not enabled, offer a no-tool alternative or ask whether the buyer wants to enable/use a suitable tool.

## Tool failure

If a call fails or returns incomplete results, do not invent missing evidence. Explain the limitation, retry only if appropriate and approved, or continue using the user's supplied information with uncertainty clearly marked.
