# AI Whisper Studio

The content studio for the Instagram page **@the.a.i.whisper**: AI agents and GenAI, explained calmly.

It's a website that works on a laptop or a phone. You can:

- **Library:** watch every Reel and carousel, download videos, covers and slides, copy captions or just the hashtags, and mark what you've posted.
- **New request:** ask for new content (topic, format, length, voice). Send it as a GitHub issue, or copy it and paste it to Claude.
- **Voices:** play voice samples and pick the default narrator.
- **Profile kit:** profile pictures, bios, display name and hashtags, each with a copy button.
- **Settings:** voice provider (free Kokoro or paid ElevenLabs), voice and speaking speed.

## Opening the website

The site is hosted free on GitHub Pages:
`https://<your-github-username>.github.io/Content-creation-/`

To turn hosting on: repo **Settings → Pages → Source: Deploy from a branch → `main` / root → Save**. The site is live a minute later.
(On a free GitHub plan, Pages needs the repo to be public.)

## How new content gets made

1. Send a request from the **New request** tab. It becomes an issue labelled `content-request`.
2. In a Claude Code session on this repo, ask: *"Make the open content requests."* Claude writes the script,
   then makes the video, cover and caption, adds them to `content/`, and closes the issue.
3. Refresh the website. The new Reel appears in the Library.

## Project layout

```
index.html, app.js, style.css   the website (static, no build step)
content/
  site.json                     handle + GitHub repo name used by the site
  library.json                  list of all Reels and carousels
  reels/<name>/                 video.mp4, cover.png, caption.txt
  voices.json, voices/          voice list and samples
  branding.json, branding/      bios, hashtags, profile pictures
pipeline/                       makes the videos
  scenes/<name>.py              the script and visuals of each Reel
  make_reel.sh <name>           builds content/reels/<name>/video.mp4
  voice-config.json             voice provider, voice, speed
  tts.py                        Kokoro (free, offline) and ElevenLabs (paid) voices
```

## Making a video by hand

```
cd pipeline
./setup.sh                      # once: Python packages and the Kokoro voice model
./make_reel.sh rag-explained    # builds the video from scenes/rag-explained.py
```

Also needed: `ffmpeg`, Node.js with Playwright and Chromium, and the Inter and JetBrains Mono fonts.

## Switching to ElevenLabs voices

1. Get an ElevenLabs account and copy a **Voice ID**.
2. In `pipeline/voice-config.json`, set `"provider": "elevenlabs"` and paste the Voice ID.
3. Provide the API key as the environment variable `ELEVENLABS_API_KEY`: a GitHub Actions secret, or set in your Claude session.
   **Never commit the key or paste it into the website.**
