"""Task 39 (Format B, satu video tanpa VO): Hook "Berapa kalori terbakar buat V-Stepper?"; Edu kalori 10 minit ikut berat, otot;
tips konsisten;
USP berat tak sampai 6kg, digital counter, jimat ruang; penutup "checkout sekarang, sampai stepper boleh terus workout". Overlay ikut scene (permintaan pengguna). Derived from gen38."""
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
      /* latar hitam infografik 30% (permintaan pengguna); tulisan diberi garis hitam supaya kekal jelas */
      .panel { background: rgba(10,10,12,0.3); }
      .krow { border-bottom-color: rgba(255,255,255,0.35); }
      .krow .kg, .krow .v { -webkit-text-stroke: 6px #000; paint-order: stroke fill; }
      .krow .v small { -webkit-text-stroke: 5px #000; paint-order: stroke fill; }
      .khead { color: #fff; border-bottom-color: rgba(255,255,255,0.5); }
      .khead span, .panel .note, .panel .figlab { color: #fff; -webkit-text-stroke: 5px #000; paint-order: stroke fill; }
      #space text { stroke: #000; stroke-width: 8px; paint-order: stroke fill; }
      #space { width: 100%; height: auto; display: block; }
      .streak { display: inline-block; margin-top: 18px; font-family: var(--font-ui); font-weight: 900; font-size: 30px; color: #000; background: var(--lime);
                padding: 8px 22px; border-radius: 999px; border: 4px solid #000; box-shadow: 0 7px 0 #000; }
      /* penutup: tulisan sahaja (tanpa background putih & frame), gaya sama dengan hook */
      #cta .card { display: inline-block; padding: 0; background: none; border: 0; box-shadow: none; }
      #cta .card .a { font-family: var(--font-ui); font-weight: 900; font-size: 44px; color: #fff; letter-spacing: 0.04em;
                      -webkit-text-stroke: 9px #000; paint-order: stroke fill; text-shadow: 0 5px 6px rgba(0,0,0,0.55); }
      #cta .card .b { font-family: var(--font-display); font-size: 120px; line-height: 0.95; margin-top: 10px; color: #fff;
                      -webkit-text-stroke: 12px #000; paint-order: stroke fill; text-shadow: 0 6px 8px rgba(0,0,0,0.55); }
      #cta .card .b span { color: #ffe81a; }
'''

# video versi panjang (42.3s): 0-10.03 dumbbell | 10.03-18.06 luar, tali | 18.06-26.23 atas penimbang (5.9kg) | 26.23-31.22 counter
# | 31.22-37.19 depan TV | 37.19-42.3 unboxing
T = dict(e1=2.4, e2=10.03, wt=18.06, ctr=26.23, sp=31.22, tip=37.19, end=42.30)

# ---------- infografik 1: jadual kalori 10 minit (jadual rujukan pengguna 10 minit)
KG = [60, 70, 80, 90, 100, 110]
KC = [120, 140, 160, 180, 210, 230]
rows = ''.join(f'<div class="krow{" top" if k == 110 else ""}" id="r{i}"><span class="kg">{k}KG</span><span class="bar"><i id="b{i}" style="width:{c/230*100:.1f}%"></i></span>'
               f'<span class="v">±{c}<small>KAL</small></span></div>' for i, (k, c) in enumerate(zip(KG, KC)))

e1, e2, kd, c, sp, tp, end = (T[x] for x in ['e1', 'e2', 'wt', 'ctr', 'sp', 'tip', 'end'])
ctr = timed(block(t16, 'ctr'), c + 0.05, sp - c - 0.05).replace('MULTIFUNCTION<br>COUNTER', 'DIGITAL<br>COUNTER')
assert 'DIGITAL<br>COUNTER' in ctr
# ---------- infografik 3: ruang treadmill vs stepper (ilustrasi pandangan atas, tanpa ukuran)
SPACE = '''<svg id="space" viewBox="0 0 860 360">
  <rect x="10" y="10" width="840" height="340" rx="22" fill="none" stroke="#fff" stroke-width="4" stroke-dasharray="14 10"/>
  <g id="tmill"><rect x="60" y="62" width="400" height="190" rx="18" fill="#55555e" stroke="#000" stroke-width="7"/><rect x="128" y="86" width="312" height="142" rx="8" fill="#26262b" stroke="#000" stroke-width="5"/>
    <path d="M180 86 V228 M232 86 V228 M284 86 V228 M336 86 V228 M388 86 V228" stroke="#3d3d44" stroke-width="5"/><rect x="74" y="92" width="36" height="130" rx="8" fill="#9aa" stroke="#000" stroke-width="5"/></g>
  <g id="stp"><rect x="612" y="116" width="128" height="18" rx="7" fill="#ff3b30" stroke="#000" stroke-width="5"/><rect x="612" y="196" width="128" height="18" rx="7" fill="#ff3b30" stroke="#000" stroke-width="5"/>
    <rect x="656" y="120" width="40" height="90" rx="8" fill="#111" stroke="#000" stroke-width="5"/><rect x="606" y="98" width="52" height="134" rx="12" fill="#2b2b31" stroke="#ff3b30" stroke-width="7"/><rect x="694" y="98" width="52" height="134" rx="12" fill="#2b2b31" stroke="#ff3b30" stroke-width="7"/></g>
  <rect id="stpbox" x="580" y="74" width="192" height="182" rx="18" fill="none" stroke="#c6ff00" stroke-width="8"/>
  <text x="260" y="312" text-anchor="middle" font-family="Anton" font-size="42" fill="#fff">TREADMILL</text><text x="676" y="312" text-anchor="middle" font-family="Anton" font-size="42" fill="#c6ff00">V-STEPPER</text>
</svg>'''
D = lambda a, b, off=0.05: f'data-start="{a+off:.2f}" data-duration="{b-a-off:.2f}"'

html = f'''      <!-- HOOK: gaya rujukan pengguna, 2 baris -->
      <div id="hook" class="g clip" data-start="0" data-duration="{e2:.2f}" data-track-index="10" style="top:380px">
        <span class="hk" id="hk1">BERAPA <span class="y">KALORI</span> TERBAKAR</span>
        <span class="hk" id="hk2">BUAT <span class="y">V-STEPPER?</span></span>
      </div>

      <!-- EDU 1: kalori 10 minit -->
      <div id="e1t" class="g clip" {D(e1, e2)} data-track-index="13" style="top:375px">
        <span class="blk" id="e1h" style="font-size:47px">KALORI TERBAKAR 10 MINIT, IKUT BERAT</span>
      </div>
      <div id="e1" class="g clip panel" {D(e1, e2, 0.2)} data-track-index="11" style="top:485px">
        <div class="khead"><span>BERAT</span><span style="color:var(--lime)">KALORI (10 MINIT)</span></div>
        {rows}
        <div class="note" id="e1n">*Anggaran. Bergantung pada kelajuan &amp; intensiti langkah.</div>
      </div>
      <div id="e1c" class="g clip" {D(e1, e2, 4.8)} data-track-index="12" style="top:1085px">
        <span class="blk pink" id="e1x" style="font-size:47px">LAGI BERAT BADAN, LAGI BANYAK KALORI!</span>
      </div>

      <!-- EDU 2: otot -->
      <div id="e2t" class="g clip" {D(e2, kd)} data-track-index="10" style="top:200px">
        <span class="blk" id="e2h" style="font-size:47px">OTOT YANG BEKERJA</span>
      </div>
      <div id="e2" class="g clip panel" {D(e2, kd, 0.2)} data-track-index="11" style="top:310px">
        <div class="figs4">{fig(True, ['shoulders', 'arms', 'core', 'quads'], '#c6ff00', 'm1')}{fig(False, ['arms', 'glutes', 'hams', 'calves'], '#c6ff00', 'm2')}</div>
        <div class="mrow">
          <span class="pill lime" id="mp1">{CHECK("#000", "#c6ff00")}PUNGGUNG</span><span class="pill lime" id="mp2">{CHECK("#000", "#c6ff00")}PEHA DEPAN &amp; BELAKANG</span>
          <span class="pill lime" id="mp3">{CHECK("#000", "#c6ff00")}BETIS</span><span class="pill yellow" id="mp4">{CHECK("#000", "#ffd400")}CORE</span>
          <span class="pill pink" id="mp5">{CHECK("#c6ff00", "#000")}LENGAN &amp; BAHU*</span>
        </div>
        <div class="note" id="e2n">*Bila guna tali resistance / dumbbell. Sumber: Well+Good, Women's Health, Peloton.</div>
      </div>

      <!-- TIPS: di bawah infografik otot -->
      <div id="tip" class="g clip" {D(e2, kd, 3.3)} data-track-index="12" style="top:1130px">
        <span class="tipbadge" id="tb">TIPS</span>
        <span class="hk" id="tt" style="font-size:96px;margin-top:14px">KONSISTEN <span class="y">SETIAP HARI</span></span>
        <span class="hk" id="tb2" style="font-size:62px;margin-top:8px">SEBELUM <span class="y">RAYA</span> NAMPAK PERUBAHAN <span class="y">KETARA!</span></span>
      </div>

      <!-- USP 1: berat tak sampai 6kg (bacaan penimbang dalam video: 5.9kg) -->
      <div id="wt" class="g clip" {D(kd, c)} data-track-index="10" style="top:230px">
        <div class="cara" id="wc">RINGAN</div>
        <span class="mid" id="wa" style="font-size:76px">BERAT TAK SAMPAI</span>
        <span class="blk" id="wb" style="font-size:110px">6KG</span>
      </div>
      <div id="u1ring" class="g clip" {D(kd, c, 3.2)} data-track-index="11" style="left:0;top:0;width:1080px;height:1920px">
        <svg width="1080" height="1920" style="position:absolute;inset:0"><circle id="ring6" cx="735" cy="770" r="125" fill="none" stroke="#c6ff00" stroke-width="14"/></svg>
        <span class="blk yellow" id="kgtag" style="position:absolute;left:800px;top:590px;font-size:70px">5.9KG</span>
      </div>

      <!-- USP 2: digital counter -->
      {ctr}

      <!-- USP 3: jimat ruang -->
      <div id="spt" class="g clip" {D(sp, tp)} data-track-index="10" style="top:200px">
        <span class="blk" id="sph" style="font-size:80px">JIMAT RUANG!</span>
      </div>
      <div id="spc" class="g clip panel" {D(sp, tp, 0.2)} data-track-index="11" style="top:330px">
        {SPACE}
        <div class="mrow"><span class="pill lime" id="sp1">{CHECK("#000", "#c6ff00")}MUAT DEPAN TV</span><span class="pill pink" id="sp2">{CHECK("#c6ff00", "#000")}TAK MAKAN RUANG</span></div>
        <div class="note" id="spn">*Ilustrasi, bukan ikut skala sebenar.</div>
      </div>

      <!-- PENUTUP: gaya tulisan sama dengan hook -->
      <div id="cta" class="g clip" {D(tp, end)} data-track-index="10" style="top:380px">
        <span class="hk y" id="ct0" style="font-size:94px;color:#ffe81a">CHECKOUT SEKARANG!</span>
        <span class="hk" id="ct1" style="font-size:82px;margin-top:18px">SAMPAI <span class="y">STEPPER</span></span>
        <span class="hk" id="ct2" style="font-size:82px">BOLEH TERUS <span class="y">WORKOUT!</span></span>
      </div>
'''
rjs = '\n'.join(f'''      tl.fromTo("#r{i}", {{ x: -900, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.3, ease: "power3.out" }}, {e1+0.6+i*0.65:.2f});
      tl.fromTo("#b{i}", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.5, ease: "power2.out" }}, {e1+0.75+i*0.65:.2f});''' for i in range(6))
js = f'''      // infografik 80%
      tl.set(["#e1", "#e2", "#spc"], {{ scale: 0.8, transformOrigin: "50% 0%" }}, 0);
      // hook
      tl.fromTo("#hk1", {{ scale: 2.2, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.28, ease: "power4.out" }}, 0.10);
      tl.fromTo("#hk2", {{ scale: 2.2, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.28, ease: "power4.out" }}, 0.70);
      tl.to("#root", {{ keyframes: {{ x: [0, -12, 10, -6, 0] }}, duration: 0.22 }}, 0.85);
      tl.to("#hk2", {{ scale: 1.05, duration: 0.3, yoyo: true, repeat: 1, ease: "sine.inOut" }}, 1.05);

      // hook naik ke atas bila jadual masuk
      tl.to("#hook", {{ y: -200, duration: 0.35, ease: "power3.inOut" }}, {e1-0.1:.2f});

      // edu 1 kalori
      tl.fromTo("#e1h", {{ scale: 0 }}, {{ scale: 1, duration: 0.3, ease: "back.out(2.2)" }}, {e1+0.05:.2f});
      tl.fromTo("#e1", {{ y: 400, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.35, ease: "power3.out" }}, {e1+0.2:.2f});
{rjs}
      tl.to("#r5", {{ scale: 1.04, duration: 0.25, yoyo: true, repeat: 3, ease: "sine.inOut" }}, {e1+4.5:.2f});
      tl.fromTo("#e1n", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3 }}, {e1+0.8:.2f});
      tl.fromTo("#e1x", {{ scale: 0, rotation: 15 }}, {{ scale: 1, rotation: -3, duration: 0.3, ease: "back.out(2.2)" }}, {e1+4.9:.2f});
      tl.to("#root", {{ keyframes: {{ x: [0, 12, -10, 6, 0] }}, duration: 0.22 }}, {e1+5.0:.2f});

      // edu 2 otot
      tl.fromTo("#e2h", {{ scale: 0 }}, {{ scale: 1, duration: 0.3, ease: "back.out(2.2)" }}, {e2+0.05:.2f});
      tl.fromTo("#e2", {{ y: 400, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.35, ease: "power3.out" }}, {e2+0.2:.2f});
      tl.fromTo(["#m1 > *", "#m2 > *"], {{ opacity: 0 }}, {{ opacity: 1, duration: 0.2, stagger: 0.12 }}, {e2+0.7:.2f});
      tl.to(["#m1", "#m2"], {{ opacity: 0.55, duration: 0.3, yoyo: true, repeat: 7, ease: "sine.inOut" }}, {e2+2.0:.2f});
      tl.fromTo(["#mp1", "#mp2", "#mp3", "#mp4", "#mp5"], {{ scale: 0 }}, {{ scale: 1, duration: 0.3, ease: "back.out(2.5)", stagger: 0.4 }}, {e2+1.0:.2f});
      tl.fromTo("#e2n", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3 }}, {e2+0.8:.2f});

      // tips
      tl.fromTo("#tb", {{ scale: 0, rotation: -15 }}, {{ scale: 1, rotation: 0, duration: 0.3, ease: "back.out(2.5)" }}, {e2+3.35:.2f});
      tl.fromTo("#tt", {{ scale: 2.2, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.28, ease: "power4.out" }}, {e2+3.55:.2f});
      tl.fromTo("#tb2", {{ scale: 2.2, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.28, ease: "power4.out" }}, {e2+4.2:.2f});

      // USP berat
      tl.fromTo("#wc", {{ y: -40, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.25 }}, {kd+0.1:.2f});
      tl.fromTo("#wa", {{ scale: 0.4, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.3, ease: "back.out(2)" }}, {kd+0.25:.2f});
      tl.fromTo("#wb", {{ scale: 0, rotation: 15 }}, {{ scale: 1, rotation: -3, duration: 0.3, ease: "back.out(2.2)" }}, {kd+0.7:.2f});
      tl.fromTo("#ring6", {{ scale: 2.5, opacity: 0, transformOrigin: "50% 50%" }}, {{ scale: 1, opacity: 1, duration: 0.35, ease: "back.out(1.8)" }}, {kd+3.3:.2f});
      tl.to("#ring6", {{ scale: 1.08, duration: 0.3, yoyo: true, repeat: 9, ease: "sine.inOut", transformOrigin: "50% 50%" }}, {kd+3.7:.2f});
      tl.fromTo("#kgtag", {{ scale: 0, rotation: 20 }}, {{ scale: 1, rotation: -3, duration: 0.3, ease: "back.out(2.5)" }}, {kd+3.55:.2f});

      // USP counter
      tl.fromTo("#cc", {{ y: -40, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.25 }}, {c+0.1:.2f});
      tl.fromTo("#cb", {{ scale: 0.4, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.35, ease: "back.out(1.8)" }}, {c+0.35:.2f});
      tl.fromTo(["#cp1", "#cp2", "#cp3"], {{ scale: 0 }}, {{ scale: 1, duration: 0.3, ease: "back.out(2.5)", stagger: 0.4 }}, {c+1.2:.2f});

      // USP jimat ruang
      tl.fromTo("#sph", {{ scale: 0 }}, {{ scale: 1, duration: 0.3, ease: "back.out(2.2)" }}, {sp+0.05:.2f});
      tl.fromTo("#spc", {{ y: 400, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.35, ease: "power3.out" }}, {sp+0.2:.2f});
      tl.fromTo("#tmill", {{ x: -500, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.35, ease: "power3.out" }}, {sp+0.7:.2f});
      tl.fromTo("#stp", {{ scale: 0, transformOrigin: "50% 50%" }}, {{ scale: 1, duration: 0.3, ease: "back.out(2.5)" }}, {sp+1.4:.2f});
      tl.fromTo("#stpbox", {{ scale: 1.8, opacity: 0, transformOrigin: "50% 50%" }}, {{ scale: 1, opacity: 1, duration: 0.3, ease: "power3.out" }}, {sp+1.8:.2f});
      tl.to("#stpbox", {{ scale: 1.06, duration: 0.3, yoyo: true, repeat: 9, ease: "sine.inOut", transformOrigin: "50% 50%" }}, {sp+2.2:.2f});
      tl.fromTo(["#sp1", "#sp2"], {{ scale: 0 }}, {{ scale: 1, duration: 0.3, ease: "back.out(2.5)", stagger: 0.5 }}, {sp+2.3:.2f});
      tl.fromTo("#spn", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3 }}, {sp+1.0:.2f});

      // penutup
      tl.fromTo("#ct0", {{ scale: 2.2, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.28, ease: "power4.out" }}, {tp+0.15:.2f});
      tl.to("#ct0", {{ scale: 1.05, duration: 0.3, yoyo: true, repeat: 11, ease: "sine.inOut" }}, {tp+0.6:.2f});
      tl.fromTo("#ct1", {{ scale: 2.2, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.28, ease: "power4.out" }}, {tp+1.1:.2f});
      tl.fromTo("#ct2", {{ scale: 2.2, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.28, ease: "power4.out" }}, {tp+1.6:.2f});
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
open(OUTDIR + '/template39.html', 'w').write(t)

src = open(S + '/build34.py').read()
src = src.replace('TOTAL = 40.5', f'TOTAL = {end}').replace('Task 34: text-driven', 'Task 39: text-driven (satu video sumber, potongan asal)')
src, n = re.subn(r'CUTS = \[.*?\nMUTED = \{"f5"\}', '''CUTS = [  # (start, end, file, media_start) -- satu video, dipecah ikut potongan asal (media_start = start)
    (0.0, 10.03, "src", 0.0),  # Scene 1: hook + kalori
    (10.03, 18.06, "src", 10.03),  # Scene 2: otot + tips
    (18.06, 26.23, "src", 18.06),  # Scene 3: berat 5.9kg
    (26.23, 28.93, "src", 26.23),  # Scene 4: counter
    (28.93, 31.22, "src", 28.93),  # Scene 5: counter
    (31.22, 37.19, "src", 31.22),  # Scene 6: jimat ruang
    (37.19, 40.35, "src", 37.19),  # Scene 7: checkout
    (40.35, TOTAL, "src", 40.35),  # Scene 8: checkout
]
MUTED = set()''', src, flags=re.S); assert n == 1
sfx = ['(0.10, "impact", 0.45)', '(0.70, "impact", 0.55)', '(0.85, "whoosh", 0.3)']
for s0 in (e1, e2, kd, c, sp, tp):
    sfx += [f'({s0:.2f}, "whoosh", 0.35)', f'({s0+0.05:.2f}, "pop", 0.4)']
sfx += [f'({e1+0.6+j*0.65:.2f}, "pop", 0.3)' for j in range(6)] + [f'({e1+4.9:.2f}, "impact", 0.45)', f'({e1+5.0:.2f}, "ding", 0.3)']
sfx += [f'({e2+0.7:.2f}, "riser", 0.25)'] + [f'({e2+1.0+j*0.4:.2f}, "pop", 0.3)' for j in range(5)]
sfx += [f'({kd+0.7:.2f}, "impact", 0.45)', f'({kd+3.3:.2f}, "swoosh", 0.3)', f'({kd+3.55:.2f}, "ding", 0.3)', f'({c+0.35:.2f}, "ding", 0.3)'] + [f'({c+1.2+j*0.4:.2f}, "pop", 0.35)' for j in range(3)]
sfx += [f'({sp+0.7:.2f}, "swoosh", 0.3)', f'({sp+1.4:.2f}, "pop", 0.4)', f'({sp+1.8:.2f}, "ding", 0.3)', f'({sp+2.3:.2f}, "pop", 0.35)', f'({sp+2.8:.2f}, "pop", 0.35)']
sfx += [f'({e2+3.35:.2f}, "pop", 0.4)', f'({e2+3.55:.2f}, "impact", 0.45)', f'({e2+4.2:.2f}, "ding", 0.3)']
sfx += [f'({tp+0.15:.2f}, "impact", 0.55)', f'({tp+0.4:.2f}, "cash", 0.35)', f'({tp+1.1:.2f}, "impact", 0.45)', f'({tp+1.6:.2f}, "impact", 0.45)', f'({tp+1.8:.2f}, "ding", 0.3)']
src, n = re.subn(r'SFX = \[\n.*?\n\]', 'SFX = [\n    ' + ', '.join(sfx) + ',\n]', src, flags=re.S); assert n == 1
open(OUTDIR + '/build39.py', 'w').write(src)
print('ok', len(sfx), 'sfx')
