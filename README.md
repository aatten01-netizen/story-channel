# Story Channel - video factory

One command turns a story script into a finished YouTube video:
`python3 make_video.py scripts/<story>.json` (add `--short` for a 9:16 Short)

Check a script first: `python3 check_script.py scripts/<story>.json` (rules in CHANNEL-RULES.md).
Story ideas: `TOPICS.md` (edit `topics.json`, then `python3 check_topics.py --md`).

Output in `out/<story>/`: `video.mp4`, `thumbnail.png`, `upload.md` (title, description, tags, sources).
Needs: Python + Pillow, ffmpeg, and a voice: your own recordings (best: put 01.wav, 02.wav... in
out/<story>/voice/), or Piper (free, natural; put a voice .onnx in voices/), or espeak-ng (free, robotic, drafts).

Scene types for scripts: title, text, number (counts up), quote, timeline, bars. Every scene has "say"
(the narration) and gets burned-in captions.
Sample: scripts/molasses-flood.json (neutral history story to test the pipeline; the channel topic is Andy's pick).

Voice setup (free, natural): `pip install piper-tts`, then
`curl -L https://github.com/rhasspy/piper/releases/download/v0.0.2/voice-en-us-ryan-medium.tar.gz | tar xz -C voices`.
Pace: PIPER_PACE env var (default 1.3, about 170 words a minute). Finished videos: ready/ + READY.md.
