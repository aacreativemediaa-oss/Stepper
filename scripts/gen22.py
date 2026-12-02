"""Task 20: overlay-only edit on an already-cut video. Adds headline hook, pills, light motion graphics
and quiet SFX. Original video + original audio are kept untouched (no zoom, no vignette, no flash)."""
import re
S = '/tmp/claude-0/-home-user-Stepper/b8f74fb8-acd7-52a4-8d66-0e297ed9c05d/scratchpad'
OUT = S + '/hf/task22/index.html'
TOTAL = 43.32
SFX_GAIN = 0.06   # quieter than the original audio

def ico(name):
    I = {
     'check': '<svg viewBox="0 0 64 64"><circle cx="32" cy="32" r="30" fill="#000"/><path d="M18 33 L28 43 L47 22" fill="none" stroke="#c6ff00" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/></svg>',
     'cross': '<svg viewBox="0 0 64 64"><circle cx="32" cy="32" r="30" fill="#000"/><path d="M20 20 L44 44 M44 20 L20 44" stroke="#ff3b30" stroke-width="8" stroke-linecap="round"/></svg>',
     'cal': '<svg viewBox="0 0 64 64"><rect x="6" y="12" width="52" height="46" rx="8" fill="#fff" stroke="#000" stroke-width="5"/><rect x="6" y="12" width="52" height="14" fill="#ff3b30" stroke="#000" stroke-width="5"/><path d="M20 6 V18 M44 6 V18" stroke="#000" stroke-width="6" stroke-linecap="round"/></svg>',
     'clock': '<svg viewBox="0 0 64 64"><circle cx="32" cy="34" r="26" fill="#fff" stroke="#000" stroke-width="5"/><path d="M32 34 V18 M32 34 L44 40" stroke="#ff2e7e" stroke-width="6" stroke-linecap="round"/><rect x="26" y="2" width="12" height="8" rx="2" fill="#000"/></svg>',
     'drop': '<svg viewBox="0 0 64 64"><path d="M32 4 C32 4 10 32 10 44 A22 20 0 0 0 54 44 C54 32 32 4 32 4Z" fill="#5ad1ff" stroke="#000" stroke-width="5"/></svg>',
     'fire': '<svg viewBox="0 0 64 64"><path d="M32 60 C14 60 8 46 10 36 C12 26 20 20 21 9 C29 14 32 22 31 28 C36 24 38 18 37 13 C48 22 56 33 54 44 C52 53 44 60 32 60 Z" fill="#ff3b30" stroke="#000" stroke-width="4"/><path d="M32 58 C24 58 20 50 22 44 C24 38 30 35 31 28 C38 34 42 40 42 46 C42 53 38 58 32 58 Z" fill="#ffd400"/></svg>',
     'stepper': '<svg viewBox="0 0 64 64"><rect x="6" y="22" width="22" height="8" rx="2" fill="#ff3b30" stroke="#000" stroke-width="3"/><rect x="36" y="28" width="22" height="8" rx="2" fill="#ff3b30" stroke="#000" stroke-width="3"/><path d="M17 30 L32 50 L47 36" stroke="#000" stroke-width="5" fill="none"/><rect x="12" y="50" width="40" height="7" rx="3" fill="#000"/></svg>',
     'body': '<svg viewBox="0 0 64 64"><circle cx="32" cy="10" r="7" fill="#c6ff00" stroke="#000" stroke-width="3"/><path d="M20 22 H44 L41 40 H23 Z" fill="#c6ff00" stroke="#000" stroke-width="3"/><path d="M20 22 L10 38 M44 22 L54 38 M26 40 L22 60 M38 40 L42 60" stroke="#000" stroke-width="6" stroke-linecap="round"/></svg>',
     'counter': '<svg viewBox="0 0 64 64"><rect x="6" y="10" width="52" height="44" rx="10" fill="#ff3b30" stroke="#000" stroke-width="4"/><rect x="16" y="18" width="32" height="22" rx="3" fill="#c8e6a0" stroke="#000" stroke-width="3"/></svg>',
     'tag': '<svg viewBox="0 0 64 64"><path d="M6 30 L30 6 H58 V34 L34 58 Z" fill="#ffd400" stroke="#000" stroke-width="5" stroke-linejoin="round"/><circle cx="46" cy="18" r="5" fill="#000"/></svg>',
     'bag': '<svg viewBox="0 0 80 80"><path d="M14 26 H66 L62 72 H18 Z" fill="#ffd400" stroke="#000" stroke-width="6" stroke-linejoin="round"/><path d="M28 30 V20 A12 12 0 0 1 52 20 V30" fill="none" stroke="#000" stroke-width="6" stroke-linecap="round"/></svg>',
     'home': '<svg viewBox="0 0 64 64"><path d="M6 30 L32 8 L58 30" fill="none" stroke="#ff2e7e" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"/><rect x="14" y="28" width="36" height="28" fill="#ff2e7e" stroke="#000" stroke-width="3"/><rect x="27" y="40" width="10" height="16" fill="#fff"/></svg>',
     'tv': '<svg viewBox="0 0 64 64"><rect x="4" y="10" width="56" height="36" rx="5" fill="#000"/><rect x="10" y="16" width="44" height="24" fill="#5ad1ff"/><path d="M22 56 L42 56 M32 46 L32 56" stroke="#000" stroke-width="6" stroke-linecap="round"/></svg>',
     'up': '<svg viewBox="0 0 64 64"><path d="M8 52 L24 36 L34 44 L56 16" fill="none" stroke="#000" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/><path d="M42 14 H58 V30" fill="none" stroke="#000" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    }
    return I[name]

# pills: (id, start, end, top, icon, text, style)  style in {white, lime, yellow, pink, red}
P = [
    ('p_dua',   5.56,  7.05, 300, 'check',   '2 BENDA JE KENA BUAT', 'yellow'),
    ('p_1',     7.12, 12.45, 300, 'fire',    '1. KURANGKAN KALORI HARIAN', 'white'),
    ('p_2',     9.32, 12.45, 380, 'body',    '2. TOTAL BODY WORKOUT', 'lime'),
    ('p_laju',  12.78, 15.05, 300, 'fire',   'BAKAR KALORI LAJU GILA', 'pink'),
    ('p_10',    15.16, 18.90, 300, 'clock',   '10 MINIT JE', 'yellow'),
    ('p_100',   17.06, 18.90, 380, 'fire',    '100+ KALORI TERBAKAR', 'pink'),
    ('p_bw',    18.98, 21.10, 300, 'up',      'LEBIH BANYAK DARI BRISKWALK', 'lime'),
    ('p_rumah', 21.22, 23.60, 300, 'home',    'BOLEH BUAT KAT RUMAH JE', 'lime'),
    ('p_ruang', 23.70, 26.90, 300, 'tv',      'LETAK KAT RUANG TAMU', 'white'),
    ('p_kd',    25.36, 26.90, 380, 'check',   'SAMBIL TENGOK K-DRAMA', 'yellow'),
    ('p_ribu',  27.00, 29.90, 300, 'fire',    'BERIBU KALORI TERBAKAR', 'pink'),
    ('p_ctr',   30.00, 35.80, 300, 'counter', 'DIGITAL COUNTER', 'lime'),
    ('p_trk',   32.66, 35.80, 380, 'check',   'TRACK STEPS &amp; KALORI', 'white'),
    ('p_promo', 35.84, 38.75, 300, 'tag',     'HARGA TENGAH PROMO!', 'yellow'),
    ('p_rugi',  37.50, 38.75, 380, 'cross',   'RUGI TAK GRAB', 'red'),
    ('p_bag',   38.82, TOTAL, 300, 'bag',     'TEKAN BEG KUNING, CHECK OUT!', 'yellow'),
]
COL = {'white': ('#fff', '#000'), 'lime': ('#c6ff00', '#000'), 'yellow': ('#ffd400', '#000'), 'pink': ('#ff2e7e', '#fff'), 'red': ('#ff3b30', '#fff')}
pill_html, pill_js = [], []
for i, (pid, a, b, top, ic, txt, st) in enumerate(P):
    bg, fg = COL[st]
    pill_html.append(f'<div class="pw clip" id="{pid}" data-start="{a:.2f}" data-duration="{b-a:.2f}" data-track-index="{11 + i % 3}" style="top:{top}px">'
                     f'<span class="pill" id="{pid}_i" style="background:{bg};color:{fg}">{ico(ic)}{txt}</span></div>')
    pill_js.append(f'tl.fromTo("#{pid}_i", {{ scale: 0, rotation: -6 }}, {{ scale: 1, rotation: 0, duration: 0.32, ease: "back.out(2.4)" }}, {a+0.02:.2f});')
    if b - a > 2.0:
        pill_js.append(f'tl.to("#{pid}_i", {{ scale: 1.05, duration: 0.3, yoyo: true, repeat: 1, ease: "sine.inOut" }}, {a+0.9:.2f});')

html = f'''<!doctype html>
<html lang="ms" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="assets/gsap.min.js"></script>
    <style>
      @font-face {{ font-family: "Anton"; src: url("assets/fonts/anton-latin-400-normal.woff2") format("woff2"); }}
      @font-face {{ font-family: "Mont"; src: url("assets/fonts/montserrat-latin-800-normal.woff2") format("woff2"); font-weight: 800; }}
      @font-face {{ font-family: "Mont"; src: url("assets/fonts/montserrat-latin-900-normal.woff2") format("woff2"); font-weight: 900; }}
      :root {{ --pink:#ff2e7e; --lime:#c6ff00; --yellow:#ffd400; --red:#ff3b30; }}
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #000; }}
      #root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; color: #fff; font-family: "Anton", sans-serif; }}
      .bg {{ position: absolute; inset: 0; width: 1080px; height: 1920px; object-fit: cover; }}
      .pw {{ position: absolute; left: 0; right: 0; text-align: center; }}
      .pill {{ display: inline-flex; align-items: center; gap: 14px; padding: 14px 28px; border-radius: 999px; font-family: "Mont"; font-weight: 900;
               font-size: 35px; border: 4px solid #000; box-shadow: 0 9px 0 rgba(0,0,0,0.85); white-space: nowrap; }}
      .pill svg {{ width: 40px; height: 40px; flex: none; }}
      #hook {{ position: absolute; left: 0; right: 0; top: 300px; text-align: center; }}
      .hl {{ display: block; font-size: 75px; line-height: 0.95; -webkit-text-stroke: 6px #000; paint-order: stroke fill; text-shadow: 0 10px 0 #000; }}
      .sub {{ display: inline-block; margin-top: 16px; font-size: 40px; line-height: 1; padding: 7px 22px 3px; background: var(--pink); color: #fff;
              transform: rotate(-3deg); box-shadow: 0 10px 0 #000; }}
      .chip {{ display: inline-flex; align-items: center; gap: 10px; margin-bottom: 18px; font-family: "Mont"; font-weight: 900; font-size: 30px; padding: 8px 20px;
               border-radius: 999px; background: #000; color: var(--lime); border: 3px solid var(--lime); }}
      .chip svg {{ width: 34px; height: 34px; }}
      #arrows {{ position: absolute; left: 0; right: 0; top: 1380px; display: flex; flex-direction: column; align-items: center; }}
      #arrows svg {{ width: 140px; height: 84px; margin-top: -18px; }}
      .drop {{ position: absolute; width: 54px; height: 76px; }}
      .spark {{ position: absolute; width: 60px; height: 60px; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
      <video class="clip bg" id="v0" src="assets/video/src.mp4" muted playsinline data-start="0" data-duration="{TOTAL}" data-media-start="0" data-track-index="1"></video>
      <!-- original audio, untouched -->
      <audio id="orig" src="assets/orig.wav" data-start="0" data-duration="{TOTAL}" data-volume="1" data-track-index="2"></audio>
      {{{{SFX}}}}

      <!-- HOOK: headline 100px, sub-headline 47px -->
      <div id="hook" class="clip" data-start="0" data-duration="5.50" data-track-index="10">
        <div><span class="chip" id="hc">{ico('cal')}RAYA PUN NAK DEKAT!</span></div>
        <span class="hl" id="h1" style="color:var(--lime)">AZAM 2027</span>
        <span class="hl" id="h1b">NAK JAGA BADAN?</span>
        <span class="sub" id="h2">SERIUS NAK TRIM GELEBEH?</span>
      </div>

      {chr(10).join('      ' + h for h in pill_html)}

      <div class="clip" id="drops" data-start="12.78" data-duration="2.25" data-track-index="14" style="position:absolute;left:0;top:0;width:1080px;height:1100px">
        <svg class="drop" style="left:120px;top:560px" viewBox="0 0 60 84"><path d="M30 0 C30 0 0 40 0 56 A30 28 0 0 0 60 56 C60 40 30 0 30 0Z" fill="#5ad1ff" stroke="#000" stroke-width="5"/></svg>
        <svg class="drop" style="left:900px;top:600px" viewBox="0 0 60 84"><path d="M30 0 C30 0 0 40 0 56 A30 28 0 0 0 60 56 C60 40 30 0 30 0Z" fill="#5ad1ff" stroke="#000" stroke-width="5"/></svg>
        <svg class="drop" style="left:160px;top:820px" viewBox="0 0 60 84"><path d="M30 0 C30 0 0 40 0 56 A30 28 0 0 0 60 56 C60 40 30 0 30 0Z" fill="#5ad1ff" stroke="#000" stroke-width="5"/></svg>
      </div>
      <div class="clip" id="sparks" data-start="35.84" data-duration="2.80" data-track-index="14" style="position:absolute;left:0;top:0;width:1080px;height:800px">
        <svg class="spark" style="left:150px;top:250px" viewBox="0 0 60 60"><path d="M30 0 L37 23 L60 30 L37 37 L30 60 L23 37 L0 30 L23 23 Z" fill="#ffd400" stroke="#000" stroke-width="3"/></svg>
        <svg class="spark" style="left:860px;top:230px" viewBox="0 0 60 60"><path d="M30 0 L37 23 L60 30 L37 37 L30 60 L23 37 L0 30 L23 23 Z" fill="#ffd400" stroke="#000" stroke-width="3"/></svg>
      </div>
      <div class="clip" id="arrows" data-start="39.00" data-duration="{TOTAL-39.00:.2f}" data-track-index="14">
        <svg viewBox="0 0 150 90"><path d="M15 15 L75 75 L135 15" fill="none" stroke="#ffd400" stroke-width="22" stroke-linecap="round" stroke-linejoin="round"/></svg>
        <svg viewBox="0 0 150 90"><path d="M15 15 L75 75 L135 15" fill="none" stroke="#ffd400" stroke-width="22" stroke-linecap="round" stroke-linejoin="round"/></svg>
        <svg viewBox="0 0 150 90"><path d="M15 15 L75 75 L135 15" fill="none" stroke="#ffd400" stroke-width="22" stroke-linecap="round" stroke-linejoin="round"/></svg>
      </div>
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      // hook
      tl.fromTo("#hc", {{ y: -60, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.3, ease: "back.out(2)" }}, 4.38);
      tl.fromTo("#h1", {{ scale: 2.4, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.28, ease: "power4.out" }}, 0.25);
      tl.fromTo("#h1b", {{ scale: 2.4, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.28, ease: "power4.out" }}, 0.5);
      tl.to("#root", {{ keyframes: {{ x: [0, -12, 10, -6, 0] }}, duration: 0.22 }}, 0.55);
      tl.fromTo("#h2", {{ scale: 0, rotation: -15 }}, {{ scale: 1, rotation: -3, duration: 0.3, ease: "back.out(2.4)" }}, 2.32);
      tl.to("#h2", {{ scale: 1.06, duration: 0.25, yoyo: true, repeat: 3, ease: "sine.inOut" }}, 3.60);
      // pills
      {chr(10).join('      ' + j for j in pill_js)}
      // motion graphics
      tl.fromTo("#drops .drop", {{ y: -120, opacity: 0, scale: 0.4 }}, {{ y: 140, opacity: 1, scale: 1, duration: 1.1, ease: "power2.in", stagger: 0.15 }}, 12.85);
      tl.fromTo("#sparks .spark", {{ scale: 0, rotation: 0 }}, {{ scale: 1, rotation: 90, duration: 0.5, ease: "back.out(2)", yoyo: true, repeat: 3, stagger: 0.2 }}, 35.90);
      tl.fromTo("#arrows svg", {{ y: -30, opacity: 0 }}, {{ y: 20, opacity: 1, duration: 0.4, stagger: 0.12, repeat: 5, yoyo: true, ease: "sine.inOut" }}, 39.00);
      window.__timelines["main"] = tl;
      tl.seek(0);
    </script>
  </body>
</html>
'''
SFX = [(0.05, 'whoosh', 0.35), (0.25, 'impact', 0.5), (0.50, 'pop', 0.4), (2.32, 'pop', 0.4), (4.38, 'ding', 0.25)]
for pid, a, b, top, ic, txt, st in P:
    SFX.append((a, 'pop', 0.4))
SFX += [(12.85, 'swoosh', 0.3), (35.84, 'cash', 0.35), (37.50, 'zap', 0.3), (39.00, 'ding', 0.3)]
DUR = {"impact": .9, "whoosh": .45, "swoosh": .35, "pop": .12, "ding": 1.2, "cash": 1.0, "zap": .35}
sfx_html = '\n      '.join(f'<audio id="s{i}" src="assets/sfx/{f}.wav" data-start="{s:.2f}" data-duration="{min(DUR[f], TOTAL - s):.2f}" data-volume="{round(v*SFX_GAIN,4)}" data-track-index="{30 + i % 4}"></audio>'
                           for i, (s, f, v) in enumerate(SFX))
html = html.replace('{{SFX}}', sfx_html)
assert not [x for x in re.findall(r'font-size: ?(\d+)px', html) if int(x) > 100]
b = html[html.index('<body>'):]
assert len(re.findall(r'<div\b', b)) == b.count('</div>')
open(OUT, 'w').write(html)
print('pills', len(P), 'sfx', len(SFX))
