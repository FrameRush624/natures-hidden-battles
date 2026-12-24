# Nature's Hidden Battles

An English-language, wildlife-focused YouTube Shorts automation pipeline.

## Current workflow

- GitHub Actions workflow: `.github/workflows/nature-hidden-battles.yml`
- Manual runs only during testing; no automatic schedule is enabled yet.
- The default run renders a preview and does **not** publish.
- Publishing is an explicit checkbox when manually starting the workflow.
- Channel history and used-footage IDs are isolated in `channels/natures_hidden_battles/state.json`.
- Render output is stored under `work/natures_hidden_battles/`.

## Required GitHub Actions repository secrets

Open **Settings → Secrets and variables → Actions → New repository secret**:

| Secret | Purpose |
|---|---|
| `GEMINI_API_KEY` | Gemini story generation |
| `PIXABAY_API_KEY` | Pixabay wildlife footage search |
| `NHB_YT_CLIENT_ID` | Google OAuth client ID |
| `NHB_YT_CLIENT_SECRET` | Google OAuth client secret |
| `NHB_YT_REFRESH_TOKEN` | Refresh token authorized for the Nature's Hidden Battles YouTube channel |

The three `NHB_YT_*` values are only needed for publishing. Never commit API keys, OAuth tokens, or client secrets to this repository.

## First test

1. Add `GEMINI_API_KEY` and `PIXABAY_API_KEY`.
2. Open **Actions → Nature's Hidden Battles → Run workflow**.
3. Keep **Publish to YouTube** unchecked.
4. Inspect the `nhb-video-preview` artifact before enabling publishing.

The automatic six-per-day schedule is intentionally not enabled until the render has been reviewed and a controlled YouTube upload has succeeded.
