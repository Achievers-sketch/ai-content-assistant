# ContentPilot AI — Agensi skill package

ContentPilot AI is the Agensi-ready edition of the existing AI Content Assistant. It preserves the original Streamlit app and uses the buyer's connected agent for writing, planning and reasoning. Agensi tools are optional add-ons for research, live SEO data and requested image generation.

## Package contents

- `SKILL.md` — main skill instructions (the package entry point).
- `references/test-cases.md` — manual validation prompts and release checklist.
- `README.md` — this package guide.
- `LISTING.md` — proposed marketplace copy.
- `AGENSI-TOOL-INTEGRATION.md` — optional tool selection and buyer-cost controls.
- `CHANGELOG.md` — version history.
- `examples/sample-briefs.md` — example buyer prompts.

## Build the upload ZIP

The GitHub Actions workflow at `.github/workflows/build-agensi-skill.yml` validates the manifest and builds `contentpilot-ai.zip` whenever package files change on `agensi-skill-v1`. It publishes the ZIP as the `contentpilot-ai-agensi-package` workflow artifact for 14 days. Check the Actions run and download that artifact before uploading.

For a manual build, create a ZIP from the *contents of this directory*, not from its parent directory. The archive should contain `SKILL.md` at its top level.

The archive should include text files only. Do not include the Streamlit app, secrets, API keys, virtual environments, caches, binaries or dependency folders.

## Design principles

- No buyer-supplied Groq key or other model-provider API key.
- Research, live SEO metrics and image generation are optional, task-dependent Agensi tool uses.
- Never hard-code tool prices; the buyer's agent displays current quotes.
- Ask before large paid tool plans and keep tool use proportionate.
- Never invent facts, statistics, testimonials, keyword volumes or citations.
- The original application on the repository's `main` branch remains separate and unchanged.
