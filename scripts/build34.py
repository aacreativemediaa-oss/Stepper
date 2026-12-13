"""Task 34: text-driven V-Stepper ad (no voiceover). Footage keeps its own sound at 30%."""
import re, sys

TEMPLATE, OUT = sys.argv[1], sys.argv[2]
TOTAL = 40.5
FOOTAGE_VOL = 0.3
SFX_GAIN = 0.15

CUTS = [  # (start, end, file, media_start)
    (0.0, 5.5, "f3", 1.0),     # HOOK: kettlebell depan TV
    (5.5, 13.5, "f12", 3.0),   # EDU1 kalori 15 minit: bilik putih, tali
    (13.5, 20.5, "f2", 0.5),   # EDU2 otot: depan TV, dumbbell
    (20.5, 25.0, "f13", 5.0),  # TIPS kasut: close-up kasut atas stepper
    (25.0, 29.0, "f16", 2.9),  # USP ringan: timbang 5.9kg
    (29.0, 32.5, "f5", 70.5),  # USP digital counter: tekan counter atas stepper (muted: ada muzik)
    (32.5, 36.0, "f18", 3.0),  # PROMO: depan TV, knee sleeve
    (36.0, TOTAL, "f14", 3.0), # CTA: ruang tamu, jaket merah
]
MUTED = {"f5"}

SFX = [
    (0.05, "pop", 0.4), (0.35, "whoosh", 0.35), (0.90, "impact", 0.4), (1.20, "swoosh", 0.35), (1.60, "pop", 0.4), (2.50, "impact", 0.55), (3.30, "pop", 0.4), (3.40, "impact", 0.4), (5.50, "whoosh", 0.35), (5.55, "pop", 0.4), (13.50, "whoosh", 0.35), (13.55, "pop", 0.4), (20.50, "whoosh", 0.35), (20.55, "pop", 0.4), (6.10, "pop", 0.3), (6.95, "pop", 0.3), (7.80, "pop", 0.3), (8.65, "pop", 0.3), (9.50, "pop", 0.3), (10.35, "pop", 0.3), (11.50, "impact", 0.45), (11.60, "ding", 0.3), (14.20, "riser", 0.25), (14.70, "pop", 0.3), (15.25, "pop", 0.3), (15.80, "pop", 0.3), (16.35, "pop", 0.3), (16.90, "pop", 0.3), (21.20, "swoosh", 0.3), (21.65, "impact", 0.35), (22.80, "pop", 0.4), (25.00, "whoosh", 0.35), (25.25, "pop", 0.4), (25.55, "pop", 0.35), (25.90, "ding", 0.3), (29.00, "whoosh", 0.35), (29.35, "ding", 0.3), (30.20, "pop", 0.35), (30.60, "pop", 0.35), (31.00, "pop", 0.35), (32.50, "whoosh", 0.35), (32.80, "cash", 0.35), (34.05, "impact", 0.45), (36.00, "whoosh", 0.35), (36.10, "pop", 0.4), (36.40, "swoosh", 0.3), (36.60, "ding", 0.3),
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
