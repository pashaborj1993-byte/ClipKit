<p align="center"><img src="web/brand/logo.svg" alt="ClipKit" width="96"></p>

<h1 align="center">ClipKit</h1>

<p align="center"><b>Turn long videos and live streams into captioned short clips, on your own computer.</b></p>

<p align="center">
<img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white" alt="Python 3.10+">
<img src="https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white" alt="FastAPI">
<img src="https://img.shields.io/badge/FFmpeg-007808?logo=ffmpeg&logoColor=white" alt="FFmpeg">
<img src="https://img.shields.io/badge/Speech%20to%20text-on%20device-orange" alt="On-device speech to text">
<img src="https://img.shields.io/badge/Windows-portable%2C%20no%20install-0078D6?logo=windows&logoColor=white" alt="Windows portable">
<a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-green.svg" alt="MIT licence"></a>
</p>

ClipKit is portable: unzip it, double-click, and it opens in your browser. There is nothing to install and no Docker.

Paste a YouTube, Twitch or Kick link (or upload a file). ClipKit transcribes it on your machine, has the AI you choose
pick the best moments, and renders each one with word-by-word captions, a hook title and your logo.

![ClipKit home: paste a link, pick a style and size, make clips](docs/screenshots/home.png)

## What it does

- **Three clip sizes:** 9:16 vertical (TikTok, Shorts, Reels), 4:5 portrait (Instagram and Facebook feed) and
  1:1 square. Pick one per video, or make a copy of any finished clip in another size.
- **Styles:** 10 ready-made caption styles, plus your own with 11 fonts, colours, animations, positions and 9 video
  layouts (blurred fill, fill the screen, split screen, gameplay with facecam, podcast split that follows the speaker).
- **Brand kit** (Settings → Brand kit): your logo (picture, GIF or short video) in any corner at any size, a tagline
  such as `@yourname`, and the size new clips start in. It goes on every clip.
- **Your own AI:** Gemini, OpenAI, Claude, Grok, Groq, OpenRouter, DeepSeek, Mistral, or a local model through Ollama
  or LM Studio. Speech to text runs on your own computer.
- Also: live stream clipping, posting to YouTube, Instagram and TikTok, per-streamer workspaces, Arabic, Urdu and Hindi.

![Ten ready-made caption styles, plus your own](docs/screenshots/styles.png)

## Get started on Windows (portable)

1. Download `ClipKit-windows.zip` from the [Releases](../../releases) page.
2. Right-click it, choose **Extract All**, and put it somewhere with a short path, like `C:\ClipKit`.
3. Double-click **Start ClipKit.bat**. It opens at http://127.0.0.1:8765.
4. Open the **AI** page (bottom of the sidebar), pick a service, paste your key and press **Save and test**.
   A free Gemini key works: https://aistudio.google.com/apikey

Close it with **Stop ClipKit.bat**. Everything ClipKit keeps (videos, clips, settings, your key) is in the `data`
folder next to it. To move it to another PC, copy the folder.

The zip holds Python 3.11, ffmpeg, deno (for YouTube downloads), the Microsoft C++ runtime and the English speech
model, which is why it is about 700 MB.

## Run from source (any OS)

You need Python 3.10+ and ffmpeg.

```bash
pip install -r requirements.txt
python -m studio.server
```

Open http://127.0.0.1:8765. The first start downloads the speech model (about 480 MB, once).

## Build the portable zip yourself

From Linux or macOS (it downloads the Windows pieces; nothing Windows-only runs during the build):

```bash
portable/build.sh dist
```

The result is `dist/ClipKit-windows.zip`. See [portable/build.sh](portable/build.sh) for where each piece comes from.

## How it is built

| Part | What it is |
|---|---|
| `studio/` | The server: FastAPI, the clip pipeline, live recording |
| `studio/render.py` | Draws a clip: layout, captions, heading, logo; `RATIOS` holds the three sizes |
| `studio/brand.py` | The brand kit |
| `studio/ai.py` | The only file that talks to an AI service |
| `web/` | The pages (plain HTML, CSS and JavaScript, no build step) |
| `portable/` | The Windows start and stop files, and the build script |
| `tests/` | `python tests/run.py` runs them against a throwaway copy of the app |

Settings are environment variables (or a `.env` file); [.env.example](.env.example) lists them all. Most keep the
`PEAKCUT_` prefix from the project ClipKit is based on.

## Using it responsibly

Clip videos you made or have permission to use. You are responsible for the rights to what you download, clip and
post, and for following the terms of the sites you fetch from and post to.

## Credits and licence

ClipKit is based on [PeakCut](https://github.com/haziqahmedqasmi/peakcut) by its contributors, under the
[MIT licence](LICENSE), which ClipKit keeps. ClipKit is not PeakCut and is not endorsed by it; the PeakCut name and
logo are not used (see [TRADEMARKS.md](TRADEMARKS.md)).

Speech recognition: NVIDIA Parakeet and FastConformer models (CC-BY-4.0) through sherpa-onnx. Caption fonts in
`studio/fonts/` are under the SIL Open Font License or Apache 2.0, with their licence texts in the same folder.
The portable build includes FFmpeg (GPL) and Python (PSF licence), each with its licence file.

## Author

Built and maintained by **Pasha** ([@pashaborj1993-byte](https://github.com/pashaborj1993-byte)). I build AI video tools,
automation and full-stack apps. Open to freelance work: reach out through my GitHub profile.
