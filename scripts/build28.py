"""Task 28: text-driven V-Stepper ad (no voiceover). Footage keeps its own sound at 30%."""
import re, sys

TEMPLATE, OUT = sys.argv[1], sys.argv[2]
TOTAL = 47.0
FOOTAGE_VOL = 0.3
SFX_GAIN = 0.15

CUTS = [  # (start, end, file, media_start)
    (0.0, 4.0, "f14", 2.0),    # HOOK: ruang tamu, jaket merah, dumbbell
    (4.0, 13.0, "f9", 0.5),    # EDU1 kalori: bilik putih, badan penuh, tali
    (13.0, 20.0, "f17", 3.0),  # EDU2 otot: close-up kaki (knee sleeve)
    (20.0, 27.0, "f4", 1.5),   # EDU3 afterburn: luar, baju RUNNING, tali
    (27.0, 32.0, "f15", 3.0),  # TIPS kasut: kasut pink/hijau atas stepper
    (32.0, 35.5, "f1", 2.5),   # USP K-Drama: depan TV
    (35.5, 39.0, "f5", 69.0),  # USP counter: tekan counter (muted: ada muzik)
    (39.0, 42.5, "f2", 4.0),   # PROMO: depan TV, dumbbell
    (42.5, TOTAL, "f11", 2.0), # CTA: bilik putih, tali
]
MUTED = {"f5"}

SFX = [
    (0.05, "whoosh", 0.35), (0.35, "swoosh", 0.35), (0.65, "impact", 0.55), (0.80, "whoosh", 0.3), (1.55, "pop", 0.4), (2.20, "pop", 0.4), (2.45, "ding", 0.3), (2.70, "impact", 0.4), (4.00, "whoosh", 0.35), (4.05, "pop", 0.4), (13.00, "whoosh", 0.35), (13.05, "pop", 0.4), (20.00, "whoosh", 0.35), (20.05, "pop", 0.4), (27.00, "whoosh", 0.35), (27.05, "pop", 0.4), (4.60, "pop", 0.3), (5.45, "pop", 0.3), (6.30, "pop", 0.3), (7.15, "pop", 0.3), (8.00, "pop", 0.3), (8.85, "pop", 0.3), (9.70, "pop", 0.3), (11.00, "impact", 0.45), (11.10, "ding", 0.3), (13.70, "riser", 0.25), (14.20, "pop", 0.3), (14.75, "pop", 0.3), (15.30, "pop", 0.3), (15.85, "pop", 0.3), (16.40, "pop", 0.3), (20.60, "riser", 0.25), (21.90, "zap", 0.3), (23.00, "pop", 0.35), (23.70, "pop", 0.3), (24.30, "pop", 0.3), (27.70, "swoosh", 0.3), (28.15, "impact", 0.35), (29.30, "pop", 0.4), (32.00, "whoosh", 0.35), (32.70, "pop", 0.4), (33.00, "ding", 0.3), (35.50, "whoosh", 0.35), (35.85, "ding", 0.3), (36.70, "pop", 0.35), (37.20, "pop", 0.35), (39.00, "whoosh", 0.35), (39.30, "cash", 0.35), (40.55, "impact", 0.45), (42.50, "whoosh", 0.35), (42.60, "pop", 0.4), (43.00, "ding", 0.3),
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
