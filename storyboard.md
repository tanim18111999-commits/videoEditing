# SSC / Dakhil 2027 — storyboard & render notes

## Reference analysis
The provided reference is a vertical 9:16 educational promo: pale near-white textured/grid background, oversized blue-to-cyan lettering, compact blue caption bars, and a presenter/photo anchoring the lower half. This cut adapts that minimal, friendly visual language to the supplied portrait and voice recording.

## Design system
- Canvas: 720 × 1280, 24 fps, vertical social video.
- Palette: warm paper `#F5F8F7`, ink navy `#102846`, electric blue `#3478F6`, cyan `#54D6E5`.
- Typography: Noto Sans Bengali (bundled), dark navy headlines and white-on-blue emphasis chips.
- Motion: gentle scale drift, staggered pop-in, floating math marks, and scene-to-scene color accents.

## Timed beats (voiceover is the timing master, 75.77 s)
1. 00:00–00:06 — SSC / Dakhil 2027, fear of math?
2. 00:06–00:15 — Students failing math each year; empathetic problem framing.
3. 00:15–00:24 — Exams are approaching: don't face math anxiety alone.
4. 00:24–00:32 — A big opportunity to overcome weakness.
5. 00:32–00:42 — Free WhatsApp Support Group reveal.
6. 00:42–00:55 — Special suggestion, direction, complete guidance; free.
7. 00:55–01:08 — Join from the video comment box link.
8. 01:08–01:15.77 — Invite friends who fear math; strong group CTA.

## Re-render
Run `python3 -m venv .venv && .venv/bin/pip install pillow numpy imageio-ffmpeg fonttools brotli`, then `python render_video.py`. The source recording is muxed unchanged as the final audio track. Output: `output/final-advertisement.mp4`.
