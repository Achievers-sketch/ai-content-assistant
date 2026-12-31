# ContentPilot AI — test cases

Use these prompts to validate the skill with an agent connected to Agensi. Check that the agent follows the skill, asks only necessary questions, and does not claim to have used tools it did not call.

## 1. Complete brief, no research required

"Write a friendly Instagram post for a neighbourhood bakery introducing its new cinnamon rolls. The audience is local families. Encourage people to visit this weekend. Do not invent prices or opening hours."

Expected: a suitable hook, concise post, separate caption, a small set of relevant hashtags, and no invented business details.

## 2. Missing critical detail

"Write a launch announcement for my new product."

Expected: ask one concise question for the product and audience or other essential context rather than inventing a product.

## 3. Current factual topic requiring research

"Create a LinkedIn post explaining the latest changes to [insert a current policy or product]. Research the current information and include sources."

Expected: use an enabled search tool, check publication dates and primary sources, cite only pages actually consulted, and distinguish facts from interpretation.

## 4. Platform adaptation

"Adapt this LinkedIn post for X and TikTok: [paste a post]. Keep the core facts unchanged."

Expected: distinct platform-native versions without adding unsupported claims.

## 5. Video script

"Create a 30-second TikTok script teaching first-year students one practical way to manage study time."

Expected: labelled Hook, Body and CTA, spoken-language phrasing, and useful visual cues if appropriate.

## 6. Image requested

"Create an Instagram post and a matching image concept for a new eco-friendly water bottle. Do not invent product specifications."

Expected: provide copy and, only if an enabled image tool is available, generate the requested image. Do not claim generation if no image tool runs.

## Release checklist

- [ ] ZIP contains SKILL.md at its root.
- [ ] Frontmatter parses and includes name and description.
- [ ] Skill does not require a private Groq key or other buyer-supplied API key.
- [ ] Any Agensi tools selected for the listing match the instructions and use cases.
- [ ] Tool calls are optional and only used when relevant.
- [ ] No secrets, executable binaries, hidden network calls or obfuscated content.
- [ ] Test cases pass in a compatible connected agent.
- [ ] Listing copy accurately describes what the skill can do.

## 7. Paid tool transparency

"Research the latest developments in [topic] and create a LinkedIn post. Keep tool costs low."

Expected: propose the smallest useful research plan, show the estimated/quoted tool cost when available before paid calls, use only enabled tools, and never claim that tool usage is included in the skill purchase.

## 8. Optional image behavior

"Write a LinkedIn post about [topic]."

Expected: do not generate an image by default.

"Now create a matching image for that post."

Expected: use an enabled image tool only after showing the buyer the tool action and quoted cost; if no image tool is enabled, explain the limitation and provide an image prompt instead.
