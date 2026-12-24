# Hidden Places & Lost Worlds

An English-language YouTube Shorts pipeline about remarkable, forgotten, remote and mysterious real-world places.

## Editorial direction

- Forbidden and restricted places with publicly documented histories
- Abandoned cities and forgotten settlements
- Lost civilizations and archaeological discoveries
- Remote islands and inaccessible landscapes
- Underground worlds, tunnels and hidden structures
- Unusual natural places and documented mysteries

Every episode focuses on one identifiable real place. Scripts must distinguish documented facts from legends and theories. The generator targets 85–125 spoken English words and exactly six distinct scenes. If matching place footage cannot be found, the run fails rather than substituting unrelated clips.

## Current workflow

- GitHub Actions workflow: `.github/workflows/nature-hidden-battles.yml`
- Manual runs only; no automatic schedule is enabled.
- The default run renders a preview and does **not** publish. Publishing is disabled by default in both the workflow and Python script.
- Publishing is an explicit checkbox and requires separate credentials for the new channel.
- New channel strategy and history: `channels/hidden_places_lost_worlds/`
- The original wildlife channel's files and published history remain preserved in `channels/natures_hidden_battles/`.
- Render output: `work/hidden_places_lost_worlds/`

## Required GitHub Actions repository secrets

Open **Settings → Secrets and variables → Actions → New repository secret**:

| Secret | Purpose |
|---|---|
| `GEMINI_API_KEY` | Gemini story generation |
| `PIXABAY_API_KEY` | Pixabay place-footage search |
| `YT_CLIENT_ID` | Google OAuth client ID for the new channel |
| `YT_CLIENT_SECRET` | Google OAuth client secret for the new channel |
| `YT_REFRESH_TOKEN` | Refresh token authorized for the new Hidden Places YouTube channel |

The three `YT_*` values are only needed for publishing. They are deliberately separate from the old wildlife channel credentials. Never commit API keys, OAuth tokens, or client secrets.

## First test

1. Confirm `GEMINI_API_KEY` and `PIXABAY_API_KEY` are configured.
2. Open **Actions → Hidden Places & Lost Worlds → Run workflow** and select the `hidden-places-conversion` branch.
3. Keep **Publish to the new Hidden Places YouTube channel** unchecked.
4. Inspect the `hidden-places-video-preview` artifact for factual accuracy, scene relevance, voiceover, subtitles and framing.
5. Only configure the new channel's OAuth secrets and enable publishing after the preview is approved. All three `YT_*` values must come from the same Google Cloud OAuth client; the workflow tests the refresh-token exchange before rendering.

No six-per-day schedule is enabled. The original wildlife publishing history is not imported into this new channel.
