"""Task 33: text-driven V-Stepper ad (no voiceover). Footage keeps its own sound at 30%."""
import re, sys

TEMPLATE, OUT = sys.argv[1], sys.argv[2]
TOTAL = 41.5
FOOTAGE_VOL = 0.3
SFX_GAIN = 0.15

CUTS = [  # (start, end, file, media_start)
    (0.0, 5.5, "f21", 0.5),    # HOOK: luar, badan penuh, tali (klip baru)
    (5.5, 13.5, "f18", 11.0),  # EDU1 kalori 10,000 langkah: depan TV, knee sleeve
    (13.5, 17.0, "f8", 9.0),   # EDU2 briskwalk: trek luar, berjalan
    (17.0, 21.5, "f20", 1.0),  # EDU2 stepper: close-up kaki di luar (klip baru)
    (21.5, 26.0, "f15", 7.0),  # TIPS kasut dalam rumah: kasut pink/hijau ruang tamu
    (26.0, 30.0, "f21", 9.5),  # USP ringan, mana-mana: stepper di luar, tali (klip baru)
    (30.0, 33.5, "f5", 56.0),  # USP digital counter: skrin counter dipegang (muted: ada muzik)
    (33.5, 37.0, "f19", 8.0),  # PROMO: depan TV, knee sleeve
    (37.0, TOTAL, "f10", 6.0), # CTA: bilik putih
]
MUTED = {"f5", "f20", "f21"}

SFX = [
    (0.05, "whoosh", 0.35), (0.35, "pop", 0.4), (0.70, "tick", 0.5), (1.15, "tick", 0.5), (1.60, "tick", 0.5), (2.05, "tick", 0.5), (2.42, "impact", 0.55), (2.50, "ding", 0.3), (2.60, "swoosh", 0.35), (3.00, "pop", 0.4), (5.50, "whoosh", 0.35), (5.55, "pop", 0.4), (13.50, "whoosh", 0.35), (13.55, "pop", 0.4), (21.50, "whoosh", 0.35), (21.55, "pop", 0.4), (6.10, "pop", 0.3), (6.95, "pop", 0.3), (7.80, "pop", 0.3), (8.65, "pop", 0.3), (9.50, "pop", 0.3), (10.35, "pop", 0.3), (11.50, "impact", 0.45), (11.60, "ding", 0.3), (14.10, "impact", 0.35), (14.80, "pop", 0.3), (16.20, "pop", 0.3), (17.60, "pop", 0.3), (19.00, "pop", 0.3), (15.30, "ding", 0.25), (16.70, "ding", 0.25), (18.10, "ding", 0.25), (19.50, "ding", 0.25), (22.20, "swoosh", 0.3), (22.65, "impact", 0.35), (23.80, "pop", 0.4), (26.00, "whoosh", 0.35), (26.25, "pop", 0.4), (26.55, "pop", 0.35), (26.90, "ding", 0.3), (30.00, "whoosh", 0.35), (30.35, "ding", 0.3), (31.20, "pop", 0.35), (31.60, "pop", 0.35), (32.00, "pop", 0.35), (33.50, "whoosh", 0.35), (33.80, "cash", 0.35), (35.05, "impact", 0.45), (37.00, "whoosh", 0.35), (37.10, "pop", 0.4), (37.50, "ding", 0.3),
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
