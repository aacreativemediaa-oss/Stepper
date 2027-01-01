"""Task 38 (Format B, satu video tanpa VO): Hook "2027 azam nak badan cantik sebelum raya" (gaya rujukan pengguna:
Anton, putih + kuning, garis hitam, tanpa background); Edu kalori 10 minit ikut berat, otot; Tips konsisten setiap hari;
penutup tulisan sahaja (tanpa background & frame). Derived from gen34 (tulisan x0.81, infografik 80%)."""
import os, re
S = os.path.dirname(os.path.abspath(__file__))
OUTDIR = os.environ.get('OUTDIR', S)
g17 = open(S + '/gen17.py').read().replace(
    "S = '/tmp/claude-0/-home-user-Stepper/b8f74fb8-acd7-52a4-8d66-0e297ed9c05d/scratchpad'", f"S = {S!r}")
exec(g17[:g17.index('W = [50, 60, 70, 80, 90, 100]')])          # block, timed, head, CHECK, fig, t16
S = os.path.dirname(os.path.abspath(__file__))

head += '''      .tipbadge { display: inline-block; font-family: var(--font-ui); font-weight: 900; font-size: 34px; letter-spacing: 0.14em; color: #000; background: var(--yellow);
                  padding: 8px 26px; border-radius: 999px; border: 5px solid #000; box-shadow: 0 8px 0 #000; }
      /* hook: ikut rujukan pengguna (Anton, putih + kuning, garis hitam, tanpa background) */
      .hk { display: block; font-family: var(--font-display); font-size: 104px; line-height: 1.0; color: #fff; letter-spacing: 0.005em;
            -webkit-text-stroke: 10px #000; paint-order: stroke fill; text-shadow: 0 5px 6px rgba(0,0,0,0.55); }
      .hk .y { color: #ffe81a; }
      .krow { display: flex; align-items: center; height: 96px; border-bottom: 3px dashed #2a2a2a; padding: 0 8px; }
      .krow:last-child { border-bottom: 0; }
      .krow .kg { width: 170px; font-size: 58px; color: #fff; text-align: left; }
      .krow .bar { flex: 1; height: 32px; background: #222; border-radius: 16px; border: 3px solid #000; overflow: hidden; margin: 0 16px; }
      .krow .bar i { display: block; height: 100%; border-radius: 16px; transform-origin: 0 50%; background: linear-gradient(90deg, var(--lime), var(--yellow)); }
      .krow .v { width: 250px; text-align: right; font-size: 54px; line-height: 1; color: var(--lime); }
      .krow .v small { font-size: 26px; color: #fff; margin-left: 6px; font-family: var(--font-ui); font-weight: 900; }
      .krow.top .v { color: var(--yellow); }
      .khead { display: flex; font-family: var(--font-ui); font-weight: 900; font-size: 24px; letter-spacing: 0.08em; color: #9aa; padding: 0 8px 10px; border-bottom: 3px solid #333; }
      .khead span:first-child { width: 170px; text-align: left; } .khead span:last-child { flex: 1; text-align: right; }
      .mrow { display: flex; flex-wrap: wrap; justify-content: center; gap: 12px; margin-top: 14px; }
      .mrow .pill { font-size: 30px; padding: 10px 22px; gap: 10px; }
      .mrow .pill svg { width: 34px; height: 34px; }
      .week { display: inline-flex; gap: 10px; padding: 16px 18px; background: rgba(10,10,12,0.88); border: 6px solid #000; border-radius: 28px; box-shadow: 0 14px 0 #000; }
      .day { width: 104px; text-align: center; }
      .day .dn { font-family: var(--font-ui); font-weight: 900; font-size: 24px; letter-spacing: 0.06em; color: #9aa; }
      .day .bx { width: 92px; height: 92px; margin: 8px auto 0; border-radius: 20px; background: #222; border: 5px solid #000; position: relative; }
      .day .bx svg { position: absolute; inset: 0; width: 100%; height: 100%; }
      .streak { display: inline-block; margin-top: 18px; font-family: var(--font-ui); font-weight: 900; font-size: 30px; color: #000; background: var(--lime);
                padding: 8px 22px; border-radius: 999px; border: 4px solid #000; box-shadow: 0 7px 0 #000; }
      /* penutup: tulisan sahaja (tanpa background putih & frame), gaya sama dengan hook */
      #cta .card { display: inline-block; padding: 0; background: none; border: 0; box-shadow: none; }
      #cta .card .a { font-family: var(--font-ui); font-weight: 900; font-size: 44px; color: var(--pink); letter-spacing: 0.04em;
                      -webkit-text-stroke: 9px #000; paint-order: stroke fill; text-shadow: 0 5px 6px rgba(0,0,0,0.55); }
      #cta .card .b { font-family: var(--font-display); font-size: 120px; line-height: 0.95; margin-top: 10px; color: #fff;
                      -webkit-text-stroke: 12px #000; paint-order: stroke fill; text-shadow: 0 6px 8px rgba(0,0,0,0.55); }
      #cta .card .b span { color: #ffe81a; }
'''

# babak (ikut potongan asal video): 0-6.19 depan TV | 6.19-10.45 atas stepper | 10.45-16.23 belakang, tali | 16.23-18.69 bateri counter
# | 18.69-22.63 skrin counter | 22.63-23.76 counter | 23.76-28.90 kaki + dumbbell
T = dict(e1=4.2, e2=10.45, tip=16.23, cta=23.76, end=28.90)

# ---------- infografik 1: jadual kalori 10 minit (jadual rujukan pengguna 10 minit)
KG = [60, 70, 80, 90, 100, 110]
KC = [120, 140, 160, 180, 210, 230]
rows = ''.join(f'<div class="krow{" top" if k == 110 else ""}" id="r{i}"><span class="kg">{k}KG</span><span class="bar"><i id="b{i}" style="width:{c/230*100:.1f}%"></i></span>'
               f'<span class="v">±{c}<small>KAL</small></span></div>' for i, (k, c) in enumerate(zip(KG, KC)))

TICK = '<svg viewBox="0 0 92 92" class="tk"><path d="M22 48 L40 66 L72 28" fill="none" stroke="#c6ff00" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/></svg>'
DAYS = ['ISN', 'SEL', 'RAB', 'KHA', 'JUM', 'SAB', 'AHD']
week = ''.join(f'<div class="day"><div class="dn">{d}</div><div class="bx" id="dx{i}">{TICK.replace("class=\"tk\"", f"class=\"tk\" id=\"tk{i}\"")}</div></div>' for i, d in enumerate(DAYS))

e1, e2, tp, cd, end = (T[x] for x in ['e1', 'e2', 'tip', 'cta', 'end'])
D = lambda a, b, off=0.05: f'data-start="{a+off:.2f}" data-duration="{b-a-off:.2f}"'

html = f'''      <!-- HOOK: gaya rujukan pengguna, 2 baris -->
      <div id="hook" class="g clip" data-start="0" data-duration="{e1:.2f}" data-track-index="10" style="top:380px">
        <span class="hk" id="hk1"><span class="y">2027</span> AZAM NAK BADAN</span>
        <span class="hk" id="hk2"><span class="y">CANTIK</span> SEBELUM <span class="y">RAYA</span></span>
      </div>

      <!-- EDU 1: kalori 10 minit -->
      <div id="e1t" class="g clip" {D(e1, e2)} data-track-index="10" style="top:200px">
        <span class="blk" id="e1h" style="font-size:47px">① KALORI TERBAKAR DALAM 10 MINIT</span>
      </div>
      <div id="e1" class="g clip panel" {D(e1, e2, 0.2)} data-track-index="11" style="top:310px">
        <div class="khead"><span>BERAT</span><span style="color:var(--lime)">KALORI (10 MINIT)</span></div>
        {rows}
        <div class="note" id="e1n">*Anggaran. Bergantung pada kelajuan &amp; intensiti langkah.</div>
      </div>
      <div id="e1c" class="g clip" {D(e1, e2, 5.0)} data-track-index="12" style="top:1130px">
        <span class="blk pink" id="e1x" style="font-size:47px">LAGI BERAT BADAN, LAGI BANYAK KALORI!</span>
      </div>

      <!-- EDU 2: otot -->
      <div id="e2t" class="g clip" {D(e2, tp)} data-track-index="10" style="top:200px">
        <span class="blk" id="e2h" style="font-size:47px">② OTOT YANG DILATIH</span>
      </div>
      <div id="e2" class="g clip panel" {D(e2, tp, 0.2)} data-track-index="11" style="top:310px">
        <div class="figs4">{fig(True, ['shoulders', 'arms', 'core', 'quads'], '#c6ff00', 'm1')}{fig(False, ['arms', 'glutes', 'hams', 'calves'], '#c6ff00', 'm2')}</div>
        <div class="mrow">
          <span class="pill lime" id="mp1">{CHECK("#000", "#c6ff00")}PUNGGUNG</span><span class="pill lime" id="mp2">{CHECK("#000", "#c6ff00")}PEHA DEPAN &amp; BELAKANG</span>
          <span class="pill lime" id="mp3">{CHECK("#000", "#c6ff00")}BETIS</span><span class="pill yellow" id="mp4">{CHECK("#000", "#ffd400")}CORE</span>
          <span class="pill pink" id="mp5">{CHECK("#c6ff00", "#000")}LENGAN &amp; BAHU*</span>
        </div>
        <div class="note" id="e2n">*Bila guna tali resistance / dumbbell. Sumber: Well+Good, Women's Health, Peloton.</div>
      </div>

      <!-- TIPS: konsisten setiap hari (atas + bawah, skrin counter di tengah kekal nampak) -->
      <div id="tip" class="g clip" {D(tp, cd)} data-track-index="10" style="top:220px">
        <span class="tipbadge" id="tb">TIPS</span>
        <span class="blk" id="tt" style="font-size:66px;margin-top:22px">KONSISTEN SETIAP HARI</span>
      </div>
      <div id="tipb" class="g clip" {D(tp, cd, 0.6)} data-track-index="11" style="top:1290px">
        <div class="week" id="wk">{week}</div>
        <div><span class="blk pink" id="tb2" style="font-size:62px">UNTUK RESULT LEBIH BERKESAN!</span></div>
      </div>

      <!-- PENUTUP: tulisan sahaja, tanpa background & frame (tiada CTA dalam brief) -->
      <div id="cta" class="g clip" {D(cd, end)} data-track-index="10" style="top:300px">
        <div class="card" id="ctacard"><div class="a" id="ctaa">NAK BADAN CANTIK SEBELUM RAYA?</div><div class="b" id="ctab">START <span>10 MINIT</span><br>SEHARI!</div></div>
      </div>
'''
rjs = '\n'.join(f'''      tl.fromTo("#r{i}", {{ x: -900, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.3, ease: "power3.out" }}, {e1+0.6+i*0.7:.2f});
      tl.fromTo("#b{i}", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.5, ease: "power2.out" }}, {e1+0.75+i*0.7:.2f});''' for i in range(6))
djs = '\n'.join(f'''      tl.fromTo("#tk{i}", {{ scale: 0, opacity: 0, transformOrigin: "50% 50%" }}, {{ scale: 1, opacity: 1, duration: 0.22, ease: "back.out(3)" }}, {tp+0.9+i*0.35:.2f});
      tl.to("#dx{i}", {{ backgroundColor: "#1d3a10", duration: 0.15 }}, {tp+0.9+i*0.35:.2f});''' for i in range(7))
js = f'''      // infografik 80%
      tl.set(["#e1", "#e2"], {{ scale: 0.8, transformOrigin: "50% 0%" }}, 0);
      tl.set("#wk", {{ scale: 0.8, transformOrigin: "50% 0%" }}, 0);
      // hook
      tl.fromTo("#hk1", {{ scale: 2.2, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.28, ease: "power4.out" }}, 0.10);
      tl.fromTo("#hk2", {{ scale: 2.2, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.28, ease: "power4.out" }}, 0.70);
      tl.to("#root", {{ keyframes: {{ x: [0, -12, 10, -6, 0] }}, duration: 0.22 }}, 0.85);
      tl.to("#hk2", {{ scale: 1.05, duration: 0.3, yoyo: true, repeat: 5, ease: "sine.inOut" }}, 2.0);

      // edu 1 kalori
      tl.fromTo("#e1h", {{ scale: 0 }}, {{ scale: 1, duration: 0.3, ease: "back.out(2.2)" }}, {e1+0.05:.2f});
      tl.fromTo("#e1", {{ y: 400, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.35, ease: "power3.out" }}, {e1+0.2:.2f});
{rjs}
      tl.to("#r5", {{ scale: 1.04, duration: 0.25, yoyo: true, repeat: 3, ease: "sine.inOut" }}, {e1+4.4:.2f});
      tl.fromTo("#e1n", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3 }}, {e1+4.6:.2f});
      tl.fromTo("#e1x", {{ scale: 0, rotation: 15 }}, {{ scale: 1, rotation: -3, duration: 0.3, ease: "back.out(2.2)" }}, {e1+5.0:.2f});
      tl.to("#root", {{ keyframes: {{ x: [0, 12, -10, 6, 0] }}, duration: 0.22 }}, {e1+5.1:.2f});

      // edu 2 otot
      tl.fromTo("#e2h", {{ scale: 0 }}, {{ scale: 1, duration: 0.3, ease: "back.out(2.2)" }}, {e2+0.05:.2f});
      tl.fromTo("#e2", {{ y: 400, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.35, ease: "power3.out" }}, {e2+0.2:.2f});
      tl.fromTo(["#m1 > *", "#m2 > *"], {{ opacity: 0 }}, {{ opacity: 1, duration: 0.2, stagger: 0.12 }}, {e2+0.7:.2f});
      tl.to(["#m1", "#m2"], {{ opacity: 0.55, duration: 0.3, yoyo: true, repeat: 7, ease: "sine.inOut" }}, {e2+2.0:.2f});
      tl.fromTo(["#mp1", "#mp2", "#mp3", "#mp4", "#mp5"], {{ scale: 0 }}, {{ scale: 1, duration: 0.3, ease: "back.out(2.5)", stagger: 0.5 }}, {e2+1.2:.2f});
      tl.fromTo("#e2n", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3 }}, {e2+3.8:.2f});

      // tips
      tl.fromTo("#tb", {{ scale: 0, rotation: -15 }}, {{ scale: 1, rotation: 0, duration: 0.3, ease: "back.out(2.5)" }}, {tp+0.05:.2f});
      tl.fromTo("#tt", {{ x: 1100 }}, {{ x: 0, duration: 0.3, ease: "power4.out" }}, {tp+0.3:.2f});
      tl.fromTo("#wk", {{ y: 300, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.35, ease: "power3.out" }}, {tp+0.65:.2f});
{djs}
      tl.fromTo("#tb2", {{ scale: 0, rotation: 15 }}, {{ scale: 1, rotation: -3, duration: 0.3, ease: "back.out(2.2)" }}, {tp+3.6:.2f});
      tl.to("#root", {{ keyframes: {{ x: [0, -12, 10, -6, 0] }}, duration: 0.22 }}, {tp+3.7:.2f});
      tl.to("#tb2", {{ scale: 1.05, duration: 0.3, yoyo: true, repeat: 5, ease: "sine.inOut" }}, {tp+4.2:.2f});

      // penutup
      tl.fromTo("#ctacard", {{ scale: 0, rotation: -8 }}, {{ scale: 1, rotation: -2, duration: 0.4, ease: "back.out(2)" }}, {cd+0.1:.2f});
      tl.fromTo("#ctab", {{ scale: 0.6, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.3, ease: "back.out(2.2)" }}, {cd+0.6:.2f});
      tl.to("#ctacard", {{ scale: 1.05, duration: 0.3, yoyo: true, repeat: 7, ease: "sine.inOut" }}, {cd+1.1:.2f});
'''
body = f'''    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{{{{TOTAL}}}}" data-width="1080" data-height="1920">
      {{{{VIDEOS}}}}
      {{{{SFX}}}}
      <div id="vignette" class="layer"></div>

{html}
      <div id="flash" class="layer"></div>
      <div id="progress"></div>
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      /*{{{{VIDJS}}}}*/
      tl.fromTo("#progress", {{ scaleX: 0 }}, {{ scaleX: 1, duration: {{{{TOTAL}}}}, ease: "none" }}, 0);

{js}
      window.__timelines["main"] = tl;
      tl.seek(0);
    </script>
  </body>
</html>
'''
t = head + body
# tulisan Format B terkini x0.81 (Task 34); hook 104px x0.81 = 84px (saiz rujukan pengguna)
t = re.sub(r'(font-size: ?)(\d+(?:\.\d+)?)px', lambda m: f'{m.group(1)}{round(float(m.group(2)) * 0.81)}px', t)
print('max font', max(int(x) for x in re.findall(r'font-size: ?(\d+)px', t)))
b = t[t.index('<body>'):]
o, cc = len(re.findall(r'<div\b', b)), b.count('</div>')
print('div open', o, 'close', cc); assert o == cc
ids = re.findall(r'\bid="([^"]+)"', b); dup = {i for i in ids if ids.count(i) > 1}; assert not dup, dup
open(OUTDIR + '/template38.html', 'w').write(t)

src = open(S + '/build34.py').read()
src = src.replace('TOTAL = 40.5', f'TOTAL = {end}').replace('Task 34: text-driven', 'Task 38: text-driven (satu video sumber, potongan asal)')
src, n = re.subn(r'CUTS = \[.*?\nMUTED = \{"f5"\}', '''CUTS = [  # (start, end, file, media_start) -- satu video, dipecah ikut potongan asal (media_start = start)
    (0.0, 6.19, "src", 0.0),      # HOOK + awal EDU1: depan TV, dumbbell
    (6.19, 10.45, "src", 6.19),   # EDU1 kalori: atas stepper
    (10.45, 16.23, "src", 10.45), # EDU2 otot: belakang, tali resistance
    (16.23, 18.69, "src", 16.23), # TIPS: bateri counter
    (18.69, 22.63, "src", 18.69), # TIPS: skrin counter
    (22.63, 23.76, "src", 22.63), # TIPS: counter
    (23.76, TOTAL, "src", 23.76), # PENUTUP: kaki + dumbbell
]
MUTED = set()''', src, flags=re.S); assert n == 1
sfx = ['(0.10, "impact", 0.45)', '(0.70, "impact", 0.55)', '(0.85, "whoosh", 0.3)']
for s0 in (e1, e2, tp, cd):
    sfx += [f'({s0:.2f}, "whoosh", 0.35)', f'({s0+0.05:.2f}, "pop", 0.4)']
sfx += [f'({e1+0.6+j*0.7:.2f}, "pop", 0.3)' for j in range(6)] + [f'({e1+5.0:.2f}, "impact", 0.45)', f'({e1+5.1:.2f}, "ding", 0.3)']
sfx += [f'({e2+0.7:.2f}, "riser", 0.25)'] + [f'({e2+1.2+j*0.5:.2f}, "pop", 0.3)' for j in range(5)]
sfx += [f'({tp+0.65:.2f}, "swoosh", 0.3)'] + [f'({tp+0.9+j*0.35:.2f}, "tick", 0.5)' for j in range(7)] + [f'({tp+3.4:.2f}, "ding", 0.3)', f'({tp+3.6:.2f}, "impact", 0.45)']
sfx += [f'({cd+0.6:.2f}, "ding", 0.3)']
src, n = re.subn(r'SFX = \[\n.*?\n\]', 'SFX = [\n    ' + ', '.join(sfx) + ',\n]', src, flags=re.S); assert n == 1
open(OUTDIR + '/build38.py', 'w').write(src)
print('ok', len(sfx), 'sfx')
