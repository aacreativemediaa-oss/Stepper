"""Task 38: text-driven (satu video sumber, potongan asal) V-Stepper ad (no voiceover). Footage keeps its own sound at 30%."""
import re, sys

TEMPLATE, OUT = sys.argv[1], sys.argv[2]
TOTAL = 28.9
FOOTAGE_VOL = 0.3
SFX_GAIN = 0.15

CUTS = [  # (start, end, file, media_start) -- satu video, dipecah ikut potongan asal (media_start = start)
    (0.0, 6.19, "src", 0.0),      # HOOK + awal EDU1: depan TV, dumbbell
    (6.19, 10.45, "src", 6.19),   # EDU1 kalori: atas stepper
    (10.45, 16.23, "src", 10.45), # EDU2 otot: belakang, tali resistance
    (16.23, 18.69, "src", 16.23), # TIPS: bateri counter
    (18.69, 22.63, "src", 18.69), # TIPS: skrin counter
    (22.63, 23.76, "src", 22.63), # TIPS: counter
    (23.76, TOTAL, "src", 23.76), # PENUTUP: kaki + dumbbell
]
MUTED = set()

SFX = [
    (0.10, "impact", 0.45), (0.70, "impact", 0.45), (1.30, "impact", 0.55), (1.45, "whoosh", 0.3), (4.20, "whoosh", 0.35), (4.25, "pop", 0.4), (10.45, "whoosh", 0.35), (10.50, "pop", 0.4), (16.23, "whoosh", 0.35), (16.28, "pop", 0.4), (23.76, "whoosh", 0.35), (23.81, "pop", 0.4), (4.80, "pop", 0.3), (5.50, "pop", 0.3), (6.20, "pop", 0.3), (6.90, "pop", 0.3), (7.60, "pop", 0.3), (8.30, "pop", 0.3), (9.20, "impact", 0.45), (9.30, "ding", 0.3), (11.15, "riser", 0.25), (11.65, "pop", 0.3), (12.15, "pop", 0.3), (12.65, "pop", 0.3), (13.15, "pop", 0.3), (13.65, "pop", 0.3), (16.88, "swoosh", 0.3), (17.13, "tick", 0.5), (17.48, "tick", 0.5), (17.83, "tick", 0.5), (18.18, "tick", 0.5), (18.53, "tick", 0.5), (18.88, "tick", 0.5), (19.23, "tick", 0.5), (19.63, "ding", 0.3), (19.83, "impact", 0.45), (24.36, "ding", 0.3),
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
