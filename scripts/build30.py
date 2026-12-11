"""Task 30: text-driven V-Stepper ad (no voiceover). Footage keeps its own sound at 30%."""
import re, sys

TEMPLATE, OUT = sys.argv[1], sys.argv[2]
TOTAL = 40.0
FOOTAGE_VOL = 0.3
SFX_GAIN = 0.15

CUTS = [  # (start, end, file, media_start)
    (0.0, 4.5, "f8", 4.0),     # HOOK: trek luar, topi (berjalan)
    (4.5, 12.5, "f6", 6.0),    # EDU1 kalori 10,000 langkah: trek luar, tali (muted: ada muzik)
    (12.5, 19.5, "f2", 7.0),   # EDU2 otot: depan TV, dumbbell
    (19.5, 24.5, "f14", 7.0),  # TIPS kasut dalam rumah: ruang tamu
    (24.5, 28.5, "f16", 2.9),  # USP ringan: timbang 5.9kg
    (28.5, 32.0, "f5", 69.5),  # USP digital counter: tekan counter (muted: ada muzik)
    (32.0, 35.5, "f1", 8.0),   # PROMO: depan TV
    (35.5, TOTAL, "f9", 5.0),  # CTA: bilik putih, tali
]
MUTED = {"f5", "f6"}

SFX = [
    (0.05, "whoosh", 0.35), (0.35, "pop", 0.4), (0.70, "tick", 0.5), (1.15, "tick", 0.5), (1.60, "tick", 0.5), (2.05, "tick", 0.5), (2.42, "impact", 0.55), (2.50, "ding", 0.3), (2.60, "swoosh", 0.35), (3.00, "pop", 0.4), (4.50, "whoosh", 0.35), (4.55, "pop", 0.4), (12.50, "whoosh", 0.35), (12.55, "pop", 0.4), (19.50, "whoosh", 0.35), (19.55, "pop", 0.4), (5.10, "pop", 0.3), (5.95, "pop", 0.3), (6.80, "pop", 0.3), (7.65, "pop", 0.3), (8.50, "pop", 0.3), (9.35, "pop", 0.3), (10.50, "impact", 0.45), (10.60, "ding", 0.3), (13.20, "riser", 0.25), (13.70, "pop", 0.3), (14.25, "pop", 0.3), (14.80, "pop", 0.3), (15.35, "pop", 0.3), (15.90, "pop", 0.3), (20.20, "swoosh", 0.3), (20.65, "impact", 0.35), (21.80, "pop", 0.4), (24.50, "whoosh", 0.35), (24.75, "pop", 0.4), (25.05, "pop", 0.35), (25.40, "ding", 0.3), (28.50, "whoosh", 0.35), (28.85, "ding", 0.3), (29.70, "pop", 0.35), (30.10, "pop", 0.35), (30.50, "pop", 0.35), (32.00, "whoosh", 0.35), (32.30, "cash", 0.35), (33.55, "impact", 0.45), (35.50, "whoosh", 0.35), (35.60, "pop", 0.4), (36.00, "ding", 0.3),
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
