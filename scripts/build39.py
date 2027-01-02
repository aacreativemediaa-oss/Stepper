"""Task 39: text-driven (satu video sumber, potongan asal) V-Stepper ad (no voiceover). Footage keeps its own sound at 30%."""
import re, sys

TEMPLATE, OUT = sys.argv[1], sys.argv[2]
TOTAL = 35.9
FOOTAGE_VOL = 0.3
SFX_GAIN = 0.15

CUTS = [  # (start, end, file, media_start) -- satu video, dipecah ikut potongan asal (media_start = start)
    (0.0, 7.01, "src", 0.0),      # Scene 1: hook + kalori
    (7.01, 13.01, "src", 7.01),   # Scene 2: otot + tips
    (13.01, 21.17, "src", 13.01), # USP berat: atas penimbang 5.9kg
    (21.17, 23.87, "src", 21.17), # USP counter
    (23.87, 26.17, "src", 23.87), # USP counter
    (26.17, 32.13, "src", 26.17), # USP jimat ruang: depan TV
    (32.13, 33.97, "src", 32.13), # Scene 7: penutup
    (33.97, TOTAL, "src", 33.97), # Scene 8: penutup
]
MUTED = set()

SFX = [
    (0.10, "impact", 0.45), (0.70, "impact", 0.55), (0.85, "whoosh", 0.3), (1.70, "whoosh", 0.35), (1.75, "pop", 0.4), (7.01, "whoosh", 0.35), (7.06, "pop", 0.4), (13.01, "whoosh", 0.35), (13.06, "pop", 0.4), (21.17, "whoosh", 0.35), (21.22, "pop", 0.4), (26.17, "whoosh", 0.35), (26.22, "pop", 0.4), (32.13, "whoosh", 0.35), (32.18, "pop", 0.4), (2.30, "pop", 0.3), (2.70, "pop", 0.3), (3.10, "pop", 0.3), (3.50, "pop", 0.3), (3.90, "pop", 0.3), (4.30, "pop", 0.3), (5.10, "impact", 0.45), (5.20, "ding", 0.3), (7.71, "riser", 0.25), (7.91, "pop", 0.3), (8.16, "pop", 0.3), (8.41, "pop", 0.3), (8.66, "pop", 0.3), (8.91, "pop", 0.3), (13.71, "impact", 0.45), (16.31, "swoosh", 0.3), (16.56, "ding", 0.3), (21.52, "ding", 0.3), (22.37, "pop", 0.35), (22.77, "pop", 0.35), (23.17, "pop", 0.35), (26.87, "swoosh", 0.3), (27.57, "pop", 0.4), (27.97, "ding", 0.3), (28.47, "pop", 0.35), (28.97, "pop", 0.35), (9.46, "pop", 0.4), (9.66, "impact", 0.45), (10.21, "ding", 0.3), (32.28, "impact", 0.45), (32.88, "impact", 0.55), (33.08, "ding", 0.3),
]
DUR = {"impact": .9, "whoosh": .45, "swoosh": .35, "pop": .12, "ding": 1.2, "tick": .03,
       "riser": 1.2, "cash": 1.0, "zap": .35}

sys.path.insert(0, "/home/user/Stepper/scripts")
from footage_gain import clip_volumes, print_report
VIDEO_DIR = OUT.rsplit("/", 1)[0] + "/assets/video"
VOLS, _rows, _t, _vo = clip_volumes(CUTS, VIDEO_DIR, None, MUTED)
print_report(_rows, _t, _vo)
vid_html, vid_js = [], []
for i, (a, b, src, ms) in enumerate(CUTS):
    vid_html.append(
        (f'<video class="clip bg" id="v{i}" src="assets/video/{src}.mp4" muted playsinline ' if src in MUTED else
         f'<video class="clip bg" id="v{i}" src="assets/video/{src}.mp4" playsinline data-has-audio="true" data-volume="{VOLS[i]}" ') +
        f'data-start="{a:.2f}" data-duration="{b-a:.2f}" '
        f'data-media-start="{ms:.2f}" data-track-index="1"></video>')
    vid_js.append(f'tl.fromTo("#v{i}",{{scale:1.18}},{{scale:1.04,duration:0.35,ease:"power3.out"}},{a:.2f});')
    vid_js.append(f'tl.to("#v{i}",{{scale:1.0,duration:{max(b-a-0.35,0.1):.2f},ease:"none"}},{a+0.35:.2f});')
    if i > 0:
        vid_js.append(f'tl.fromTo("#flash",{{opacity:0.75}},{{opacity:0,duration:0.14,ease:"power1.out",immediateRender:false}},{a:.2f});')

sfx_html = []
for i, (s, f, v) in enumerate(SFX):
    d = min(DUR[f], TOTAL - s)
    sfx_html.append(f'<audio class="sfx" id="s{i}" src="assets/sfx/{f}.wav" data-start="{s:.2f}" '
                    f'data-duration="{d:.2f}" data-volume="{round(v*SFX_GAIN,4)}" data-track-index="{30 + i % 4}"></audio>')

t = open(TEMPLATE).read()
t = (t.replace("{{TOTAL}}", f"{TOTAL}")
      .replace("{{VIDEOS}}", "\n      ".join(vid_html))
      .replace("{{SFX}}", "\n      ".join(sfx_html))
      .replace("/*{{VIDJS}}*/", "\n      ".join(vid_js)))
open(OUT, "w").write(t)
print("clips", len(CUTS), "sfx", len(SFX))
