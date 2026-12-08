# Napoleon Animation Studio

Browser-based studio for animated historical documentaries. Everything runs in the
Claude cloud workspace; nothing needs to be installed on a local computer.

## Stack

| Job | Tool |
|---|---|
| Animated HTML scenes to MP4 | [HyperFrames](https://hyperframes.heygen.com) + GSAP (vendored) |
| Encoding / audio | FFmpeg (pre-installed in the workspace) |
| Narration | Kokoro TTS via `kokoro-onnx` (CPU, no GPU needed) |
| Transcription check | Whisper `base.en` run through `sherpa-onnx` (model from GitHub releases; Hugging Face is blocked) |
| Subtitles | `tools/subtitles.py` (timing from the narration audio, checked with Whisper) |

## Layout

```
napoleon/            HyperFrames project (index.html is the root composition)
  script/            script.md, storyboard.md, narration.json (source of truth), timings.json
  images/            illustrations (SVG/HTML or uploaded public-domain art)
  audio/             generated narration (not committed)
  scenes/            sub-compositions for the full documentary
  output/            rendered MP4s (not committed)
  sources/           fact-check.md (every claim, status and source)
  vendor/            GSAP and fonts (small, committed)
tools/tts.py         Kokoro narration for one text file
tools/narrate.py     narrates every scene in napoleon/script/narration.json and measures timing
tools/voice_sample.py  renders one comparison paragraph with several voices
tools/build_timings.py scene start/end times and script.md from measured narration
tools/subtitles.py   English subtitles (.srt, .vtt, .json) synced to the narration
scripts/setup.sh     installs dependencies and downloads models
scripts/render-test.sh  narrates, checks, renders the 10 s test
models/              Kokoro model files (not committed)
```

## Not committed to git

Voice models (`models/`, `*.onnx`, `*.bin`), generated audio, and rendered video
are ignored by `.gitignore`. Rebuild them with `scripts/setup.sh` and
`scripts/render-test.sh`.

## Notes on the cloud network

Hugging Face, Wikimedia and CDNs such as jsDelivr are blocked from the workspace.
That is why Kokoro models come from GitHub releases, GSAP and fonts are vendored,
and historical art is either drawn as SVG or uploaded by hand.
