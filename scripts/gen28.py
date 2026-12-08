"""Task 28 (Format B, tiada VO): Hook 10 minit stepper / Raya 2027 saiz M; Edu kalori 50-110kg, otot, afterburn;
Tips kasut; USP K-Drama + counter; promo; CTA beg kuning. Reuses helpers/CSS from gen17/gen19."""
import re
S = '/tmp/claude-0/-home-user-Stepper/b8f74fb8-acd7-52a4-8d66-0e297ed9c05d/scratchpad'
g17 = open(S + '/gen17.py').read()
exec(g17[:g17.index('W = [50, 60, 70, 80, 90, 100]')])          # block, timed, head, CHECK, CROSS, fig, t16
SHOE = re.search(r"SHOE = '''(.*?)'''", open(S + '/gen9.py').read(), re.S).group(1)
t15 = open(S + '/template15.html').read()

head += '''      .tipbadge { display: inline-block; font-family: var(--font-ui); font-weight: 900; font-size: 34px; letter-spacing: 0.14em; color: #000; background: var(--yellow);
                  padding: 8px 26px; border-radius: 999px; border: 5px solid #000; box-shadow: 0 8px 0 #000; }
      #shoe { width: 520px; height: 280px; }
      #shirt { width: 330px; height: 286px; display: block; margin: 18px auto 0; overflow: visible; }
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
      #abg { width: 100%; height: auto; display: block; }
      #tv { width: 340px; height: 250px; display: block; margin: 22px auto 0; overflow: visible; }
      #price .tagbox .s { font-size: 36px; }
      #rugi { top: 820px; } #rugi span { display: inline-block; font-family: var(--font-display); font-size: 100px; color: #fff; background: var(--red); padding: 0 40px; transform: rotate(-5deg); box-shadow: 0 14px 0 #000; border: 6px solid #000; }
      #stars { left: 0; right: 0; top: 420px; height: 360px; }
      #stars svg { position: absolute; width: 70px; height: 70px; }
'''

T = dict(e1=4.0, e2=13.0, e3=20.0, tip=27.0, kd=32.0, ctr=35.5, pr=39.0, cta=42.5, end=47.0)

# ---------- infografik 1: jadual kalori 10 minit (rujukan pengguna; 110kg disambung, anggaran)
KG = [50, 60, 70, 80, 90, 100, 110]
KC = [100, 120, 140, 160, 180, 210, 230]
rows = ''.join(f'<div class="krow{" top" if k == 110 else ""}" id="r{i}"><span class="kg">{k}KG</span><span class="bar"><i id="b{i}" style="width:{c/230*100:.1f}%"></i></span>'
               f'<span class="v">±{c}<small>KAL</small></span></div>' for i, (k, c) in enumerate(zip(KG, KC)))

# ---------- graf afterburn
AB = '''<svg id="abg" viewBox="0 0 900 400">
  <defs><clipPath id="abclip"><rect id="abrect" x="0" y="0" width="0" height="400"/></clipPath></defs>
  <line x1="70" y1="330" x2="880" y2="330" stroke="#fff" stroke-width="5"/>
  <line x1="70" y1="40" x2="70" y2="330" stroke="#fff" stroke-width="5"/>
  <text x="40" y="190" fill="#9aa" font-family="Mont" font-weight="900" font-size="24" transform="rotate(-90 40 190)" text-anchor="middle">KALORI DIBAKAR</text>
  <text x="870" y="370" fill="#9aa" font-family="Mont" font-weight="900" font-size="24" text-anchor="end">MASA →</text>
  <line x1="70" y1="290" x2="880" y2="290" stroke="#666" stroke-width="3" stroke-dasharray="12 10"/>
  <text x="80" y="318" fill="#9aa" font-family="Mont" font-weight="900" font-size="20">PARAS REHAT</text>
  <g clip-path="url(#abclip)">
    <path d="M110 290 L140 90 L390 90 L390 290 Z" fill="#c6ff00" stroke="#000" stroke-width="4"/>
    <path d="M390 90 C 430 230, 520 262, 860 286 L860 290 L390 290 Z" fill="#ff2e7e" stroke="#000" stroke-width="4"/>
    <text x="265" y="200" fill="#000" font-family="Anton" font-size="52" text-anchor="middle">SENAMAN</text>
    <text x="520" y="248" fill="#fff" font-family="Anton" font-size="44" stroke="#000" stroke-width="6" paint-order="stroke" >AFTERBURN</text>
  </g>
  <g id="flame" transform="translate(585 96)"><path d="M30 0 C 40 25, 62 34, 58 62 C 55 84, 40 96, 30 96 C 14 96, 0 84, 2 62 C 4 44, 18 38, 18 18 C 24 26, 26 32, 30 0 Z" fill="#ff8a00" stroke="#000" stroke-width="5"/>
    <path d="M30 44 C 36 56, 44 62, 42 76 C 40 86, 34 90, 30 90 C 22 90, 16 84, 18 74 C 20 64, 26 60, 30 44 Z" fill="#ffd400"/></g>
</svg>'''

SHIRT = '''<svg id="shirt" viewBox="0 0 300 260"><g id="shirtg">
  <path d="M95 18 L58 30 L8 82 L46 126 L76 106 L76 248 L224 248 L224 106 L254 126 L292 82 L242 30 L205 18 C195 46 105 46 95 18 Z" fill="#ff2e7e" stroke="#000" stroke-width="9" stroke-linejoin="round"/>
  <circle cx="150" cy="166" r="54" fill="#fff" stroke="#000" stroke-width="7"/>
  <text id="sz1" x="150" y="190" text-anchor="middle" font-family="Anton" font-size="66" fill="#000">XL</text>
  <text id="sz2" x="150" y="190" text-anchor="middle" font-family="Anton" font-size="66" fill="#000" opacity="0">L</text>
  <text id="sz3" x="150" y="190" text-anchor="middle" font-family="Anton" font-size="66" fill="#ff2e7e" opacity="0">M</text></g>
  <g id="szok" opacity="0" transform="translate(222 92)"><circle cx="0" cy="0" r="34" fill="#c6ff00" stroke="#000" stroke-width="6"/><path d="M-15 1 L-4 12 L16 -10" fill="none" stroke="#000" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/></g>
</svg>'''

TV = '''<svg id="tv" viewBox="0 0 340 250">
  <rect x="10" y="10" width="320" height="196" rx="18" fill="#111" stroke="#000" stroke-width="8"/>
  <rect x="26" y="26" width="288" height="164" rx="8" fill="#2a2140"/>
  <circle cx="170" cy="108" r="44" fill="#ff2e7e" stroke="#000" stroke-width="6"/><path d="M156 86 L192 108 L156 130 Z" fill="#fff"/>
  <path d="M130 206 L110 240 M210 206 L230 240" stroke="#000" stroke-width="10" stroke-linecap="round"/>
  <g id="hearts" fill="#ff2e7e" stroke="#000" stroke-width="4">
    <path id="ht1" d="M60 70 c-10 -14 -30 -4 -22 12 l22 20 l22 -20 c8 -16 -12 -26 -22 -12 z"/>
    <path id="ht2" d="M280 60 c-8 -11 -24 -3 -18 10 l18 16 l18 -16 c6 -13 -10 -21 -18 -10 z"/>
    <path id="ht3" d="M270 160 c-7 -10 -21 -3 -16 9 l16 14 l16 -14 c5 -12 -9 -19 -16 -9 z"/></g>
</svg>'''

STAR = '<svg viewBox="0 0 64 64" style="left:{x}px;top:{y}px"><path d="M32 2 L39 25 L62 32 L39 39 L32 62 L25 39 L2 32 L25 25 Z" fill="{c}" stroke="#000" stroke-width="3"/></svg>'
stars = ''.join(STAR.format(x=x, y=y, c=c) for x, y, c in [(150, 30, '#fff'), (860, 10, '#ffd400'), (90, 260, '#ffd400'), (900, 230, '#fff'), (500, -40, '#c6ff00')])

ARROW = '<svg viewBox="0 0 150 90"><path d="M15 15 L75 75 L135 15" fill="none" stroke="#ffd400" stroke-width="22" stroke-linecap="round" stroke-linejoin="round"/></svg>'
BAG = re.search(r'<div class="bag" id="ctabag">(<svg.*?</svg>)', t15).group(1)

ctr = timed(block(t16, 'ctr'), T['ctr'] + 0.05, T['pr'] - T['ctr'] - 0.05).replace('MULTIFUNCTION<br>COUNTER', 'DIGITAL<br>COUNTER')
ctr = re.sub(r'<span class="pill yellow" id="cp2">.*?</span>', '', ctr, flags=re.S)
ctr = ctr.replace('</svg>STEPS</span>', '</svg>JUMLAH STEPS</span>').replace('</svg>KALORI</span>', '</svg>KALORI BURN</span>') \
         .replace('<div class="cara" id="cc">ADA SEKALI</div>', '<div class="cara" id="cc">BOLEH MONITOR</div>')
assert 'JUMLAH STEPS' in ctr and 'KALORI BURN' in ctr and 'cp2' not in ctr and 'BOLEH MONITOR' in ctr

e1, e2, e3, tp, kd, c, pr, cd, end = (T[x] for x in ['e1', 'e2', 'e3', 'tip', 'kd', 'ctr', 'pr', 'cta', 'end'])
D = lambda a, b, off=0.05: f'data-start="{a+off:.2f}" data-duration="{b-a-off:.2f}"'

html = f'''      <!-- HOOK: headline 100px, sub-headline 47px -->
      <div id="hook" class="g clip" data-start="0" data-duration="{e1:.2f}" data-track-index="10" style="top:250px">
        <span class="big" id="h1" style="font-size:100px;color:var(--lime)">10 MINIT</span>
        <span class="big" id="h1b" style="font-size:100px;color:#fff">STEPPER</span>
        {SHIRT}
        <span class="blk pink" id="h2" style="font-size:47px;margin-top:22px">RAYA 2027 BOLEH PAKAI SAIZ M!</span>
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
      <div id="e1c" class="g clip" {D(e1, e2, 7.0)} data-track-index="12" style="top:1130px">
        <span class="blk pink" id="e1x" style="font-size:47px">LAGI BERAT BADAN, LAGI BANYAK KALORI!</span>
      </div>

      <!-- EDU 2: otot -->
      <div id="e2t" class="g clip" {D(e2, e3)} data-track-index="10" style="top:200px">
        <span class="blk" id="e2h" style="font-size:47px">② OTOT YANG DILATIH</span>
      </div>
      <div id="e2" class="g clip panel" {D(e2, e3, 0.2)} data-track-index="11" style="top:310px">
        <div class="figs4">{fig(True, ['shoulders', 'arms', 'core', 'quads'], '#c6ff00', 'm1')}{fig(False, ['arms', 'glutes', 'hams', 'calves'], '#c6ff00', 'm2')}</div>
        <div class="mrow">
          <span class="pill lime" id="mp1">{CHECK("#000", "#c6ff00")}PUNGGUNG</span><span class="pill lime" id="mp2">{CHECK("#000", "#c6ff00")}PEHA DEPAN &amp; BELAKANG</span>
          <span class="pill lime" id="mp3">{CHECK("#000", "#c6ff00")}BETIS</span><span class="pill yellow" id="mp4">{CHECK("#000", "#ffd400")}CORE</span>
          <span class="pill pink" id="mp5">{CHECK("#c6ff00", "#000")}LENGAN &amp; BAHU*</span>
        </div>
        <div class="note" id="e2n">*Bila guna tali resistance. Sumber: Well+Good, Chron, Women's Health.</div>
      </div>

      <!-- EDU 3: afterburn effect -->
      <div id="e3t" class="g clip" {D(e3, tp)} data-track-index="10" style="top:200px">
        <span class="blk" id="e3h" style="font-size:47px">③ AFTERBURN EFFECT</span>
      </div>
      <div id="e3" class="g clip panel" {D(e3, tp, 0.2)} data-track-index="11" style="top:310px">
        {AB}
        <span class="mid" id="a1" style="font-size:56px;margin-top:14px">BADAN TERUS BAKAR KALORI</span>
        <span class="blk pink" id="a2" style="font-size:56px;margin-top:8px">LEPAS HABIS SENAMAN</span>
        <div class="mrow">
          <span class="pill yellow" id="ap1">{CHECK("#000", "#ffd400")}NAMA SAINS: EPOC</span>
          <span class="pill lime" id="ap2">{CHECK("#000", "#c6ff00")}LAGI LAJU &amp; INTENS, LAGI TINGGI</span>
        </div>
        <div class="note" id="e3n">Intensiti tinggi: tambahan ±6–15% kalori sesi senaman. Rentak santai: kesan kecil. Sumber: ACE, Cleveland Clinic, Sports Med (2003).</div>
      </div>

      <!-- TIPS -->
      <div id="tip" class="g clip" {D(tp, kd)} data-track-index="10" style="top:240px">
        <span class="tipbadge" id="tb">TIPS</span>
        <span class="blk" id="tt" style="font-size:66px;margin-top:22px">PAKAI KASUT BILA GUNA STEPPER</span>
        {SHOE}
        <span class="mid" id="ta" style="margin-top:16px;font-size:56px">ELAK IMPAK BERTERUSAN</span>
        <span class="blk pink" id="tb2" style="font-size:66px">PADA TAPAK KAKI</span>
      </div>

      <!-- USP 1: K-Drama -->
      <div id="kd" class="g clip" {D(kd, c)} data-track-index="10" style="top:250px">
        <div class="cara" id="kc">BOLEH STEPPER</div>
        <span class="big" id="kb" style="font-size:96px">SAMBIL TENGOK</span>
        <span class="blk pink" id="kk" style="font-size:100px">K-DRAMA!</span>
        {TV}
      </div>

      <!-- USP 2: counter -->
      {ctr}

      <!-- PROMO -->
      <div id="price" class="g clip" {D(pr, cd)} data-track-index="10" style="top:300px">
        <div class="tagbox" id="tagbox"><div class="s">HARGA TENGAH</div><div class="m">PROMO!</div></div>
      </div>
      <div id="stars" class="g clip" {D(pr, cd, 0.3)} data-track-index="11">{stars}</div>
      <div id="rugi" class="g clip" {D(pr, cd, 1.5)} data-track-index="12"><span>RUGI TAK GRAB!</span></div>

      <!-- CTA -->
      <div id="cta" class="g clip" {D(cd, end)} data-track-index="10" style="top:1430px;left:40px;right:auto;text-align:left">
        <div><div class="bag" id="ctabag" style="font-size:47px;border:6px solid #000;padding:20px 44px">{BAG}CHECKOUT DI BEG KUNING</div></div>
      </div>
      <div id="arrows" class="g clip" {D(cd, end, 0.5)} data-track-index="11" style="top:1600px;left:60px">{ARROW}{ARROW}{ARROW}</div>
'''
rjs = '\n'.join(f'''      tl.fromTo("#r{i}", {{ x: -900, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.3, ease: "power3.out" }}, {e1+0.6+i*0.85:.2f});
      tl.fromTo("#b{i}", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.5, ease: "power2.out" }}, {e1+0.75+i*0.85:.2f});''' for i in range(7))
js = f'''      // infografik 90%
      tl.set(["#e1", "#e2", "#e3"], {{ scale: 0.9, transformOrigin: "50% 0%" }}, 0);
      // hook
      tl.fromTo("#h1", {{ x: -1100 }}, {{ x: 0, duration: 0.3, ease: "power4.out" }}, 0.05);
      tl.fromTo("#h1b", {{ x: 1100 }}, {{ x: 0, duration: 0.3, ease: "power4.out" }}, 0.35);
      tl.to("#root", {{ keyframes: {{ x: [0, -14, 12, -8, 6, 0] }}, duration: 0.25 }}, 0.65);
      tl.fromTo("#shirt", {{ y: -500, rotation: -12, opacity: 0 }}, {{ y: 0, rotation: 0, opacity: 1, duration: 0.45, ease: "back.out(1.6)" }}, 0.75);
      tl.fromTo("#shirtg", {{ scale: 1.25, transformOrigin: "150px 130px" }}, {{ scale: 1.25, duration: 0.01 }}, 0.75);
      tl.to("#sz1", {{ opacity: 0, duration: 0.12 }}, 1.55);
      tl.fromTo("#sz2", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.12 }}, 1.55);
      tl.to("#shirtg", {{ scale: 1.1, duration: 0.25, ease: "back.out(2)", transformOrigin: "150px 130px" }}, 1.55);
      tl.to("#sz2", {{ opacity: 0, duration: 0.12 }}, 2.2);
      tl.fromTo("#sz3", {{ opacity: 0, scale: 1.8, transformOrigin: "150px 166px" }}, {{ opacity: 1, scale: 1, duration: 0.25, ease: "back.out(2.5)" }}, 2.2);
      tl.to("#shirtg", {{ scale: 0.95, duration: 0.25, ease: "back.out(2)", transformOrigin: "150px 130px" }}, 2.2);
      tl.fromTo("#szok", {{ opacity: 0, scale: 0, transformOrigin: "222px 92px" }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "back.out(3)" }}, 2.45);
      tl.fromTo("#h2", {{ scale: 0, rotation: -20 }}, {{ scale: 1, rotation: -3, duration: 0.3, ease: "back.out(2.2)" }}, 2.7);
      tl.to("#root", {{ keyframes: {{ y: [0, 10, -8, 5, 0] }}, duration: 0.22 }}, 2.8);

      // edu 1 kalori
      tl.fromTo("#e1h", {{ scale: 0 }}, {{ scale: 1, duration: 0.3, ease: "back.out(2.2)" }}, {e1+0.05:.2f});
      tl.fromTo("#e1", {{ y: 400, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.35, ease: "power3.out" }}, {e1+0.2:.2f});
{rjs}
      tl.to("#r6", {{ scale: 1.04, duration: 0.25, yoyo: true, repeat: 3, ease: "sine.inOut" }}, {e1+6.4:.2f});
      tl.fromTo("#e1n", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3 }}, {e1+6.6:.2f});
      tl.fromTo("#e1x", {{ scale: 0, rotation: 15 }}, {{ scale: 1, rotation: -3, duration: 0.3, ease: "back.out(2.2)" }}, {e1+7.0:.2f});
      tl.to("#root", {{ keyframes: {{ x: [0, 12, -10, 6, 0] }}, duration: 0.22 }}, {e1+7.1:.2f});

      // edu 2 otot
      tl.fromTo("#e2h", {{ scale: 0 }}, {{ scale: 1, duration: 0.3, ease: "back.out(2.2)" }}, {e2+0.05:.2f});
      tl.fromTo("#e2", {{ y: 400, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.35, ease: "power3.out" }}, {e2+0.2:.2f});
      tl.fromTo(["#m1 > *", "#m2 > *"], {{ opacity: 0 }}, {{ opacity: 1, duration: 0.2, stagger: 0.12 }}, {e2+0.7:.2f});
      tl.to(["#m1", "#m2"], {{ opacity: 0.55, duration: 0.3, yoyo: true, repeat: 9, ease: "sine.inOut" }}, {e2+2.0:.2f});
      tl.fromTo(["#mp1", "#mp2", "#mp3", "#mp4", "#mp5"], {{ scale: 0 }}, {{ scale: 1, duration: 0.3, ease: "back.out(2.5)", stagger: 0.55 }}, {e2+1.2:.2f});
      tl.fromTo("#e2n", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3 }}, {e2+4.2:.2f});

      // edu 3 afterburn
      tl.fromTo("#e3h", {{ scale: 0 }}, {{ scale: 1, duration: 0.3, ease: "back.out(2.2)" }}, {e3+0.05:.2f});
      tl.fromTo("#e3", {{ y: 400, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.35, ease: "power3.out" }}, {e3+0.2:.2f});
      tl.fromTo("#abrect", {{ attr: {{ width: 0 }} }}, {{ attr: {{ width: 900 }}, duration: 2.2, ease: "power1.inOut" }}, {e3+0.6:.2f});
      tl.fromTo("#flame", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.2 }}, {e3+1.9:.2f});
      tl.to("#flame path", {{ scaleY: 1.12, transformOrigin: "50% 100%", duration: 0.2, yoyo: true, repeat: 15, ease: "sine.inOut" }}, {e3+2.0:.2f});
      tl.fromTo("#a1", {{ y: 50, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.25 }}, {e3+2.6:.2f});
      tl.fromTo("#a2", {{ scale: 0, rotation: 15 }}, {{ scale: 1, rotation: -3, duration: 0.3, ease: "back.out(2.2)" }}, {e3+3.0:.2f});
      tl.fromTo(["#ap1", "#ap2"], {{ scale: 0 }}, {{ scale: 1, duration: 0.3, ease: "back.out(2.5)", stagger: 0.6 }}, {e3+3.7:.2f});
      tl.fromTo("#e3n", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3 }}, {e3+4.8:.2f});

      // tips
      tl.fromTo("#tb", {{ scale: 0, rotation: -15 }}, {{ scale: 1, rotation: 0, duration: 0.3, ease: "back.out(2.5)" }}, {tp+0.05:.2f});
      tl.fromTo("#tt", {{ x: 1100 }}, {{ x: 0, duration: 0.3, ease: "power4.out" }}, {tp+0.3:.2f});
      tl.fromTo("#shoe", {{ y: -400, rotation: -10 }}, {{ y: 0, rotation: 0, duration: 0.45, ease: "bounce.out" }}, {tp+0.7:.2f});
      tl.fromTo("#ripples path", {{ scale: 0.4, opacity: 0, transformOrigin: "50% 50%" }}, {{ scale: 1.2, opacity: 1, duration: 0.5, stagger: 0.12, repeat: 4, ease: "power1.out" }}, {tp+1.15:.2f});
      tl.fromTo("#heel", {{ opacity: 0.3 }}, {{ opacity: 1, duration: 0.25, yoyo: true, repeat: 7 }}, {tp+1.15:.2f});
      tl.fromTo("#ta", {{ y: 50, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.25 }}, {tp+1.8:.2f});
      tl.fromTo("#tb2", {{ scale: 0, rotation: 15 }}, {{ scale: 1, rotation: -3, duration: 0.3, ease: "back.out(2.2)" }}, {tp+2.3:.2f});

      // USP K-Drama
      tl.fromTo("#kc", {{ y: -40, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.25 }}, {kd+0.1:.2f});
      tl.fromTo("#kb", {{ x: -1100 }}, {{ x: 0, duration: 0.3, ease: "power4.out" }}, {kd+0.3:.2f});
      tl.fromTo("#kk", {{ scale: 0, rotation: -15 }}, {{ scale: 1, rotation: -3, duration: 0.3, ease: "back.out(2.2)" }}, {kd+0.7:.2f});
      tl.fromTo("#tv", {{ scale: 0, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.35, ease: "back.out(2)" }}, {kd+1.0:.2f});
      tl.fromTo(["#ht1", "#ht2", "#ht3"], {{ y: 30, opacity: 0, scale: 0.4, transformOrigin: "50% 50%" }}, {{ y: -30, opacity: 1, scale: 1.1, duration: 0.6, stagger: 0.25, repeat: 2, ease: "power1.out" }}, {kd+1.3:.2f});

      // USP counter
      tl.fromTo("#cc", {{ y: -40, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.25 }}, {c+0.1:.2f});
      tl.fromTo("#cb", {{ scale: 0.4, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.35, ease: "back.out(1.8)" }}, {c+0.35:.2f});
      tl.fromTo(["#cp3", "#cp1"], {{ scale: 0 }}, {{ scale: 1, duration: 0.3, ease: "back.out(2.5)", stagger: 0.5 }}, {c+1.2:.2f});

      // promo
      tl.fromTo("#tagbox", {{ y: -600, rotation: -25 }}, {{ y: 0, rotation: 0, duration: 0.6, ease: "elastic.out(1, 0.5)" }}, {pr+0.05:.2f});
      tl.to("#tagbox", {{ rotation: 4, duration: 0.35, yoyo: true, repeat: 7, ease: "sine.inOut" }}, {pr+0.7:.2f});
      tl.fromTo("#stars svg", {{ scale: 0, rotation: -90, transformOrigin: "50% 50%" }}, {{ scale: 1, rotation: 0, duration: 0.4, stagger: 0.12, ease: "back.out(3)" }}, {pr+0.35:.2f});
      tl.to("#stars svg", {{ scale: 0.6, duration: 0.3, yoyo: true, repeat: 7, stagger: 0.1, ease: "sine.inOut" }}, {pr+1.0:.2f});
      tl.fromTo("#rugi span", {{ scale: 3, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.2, ease: "power4.in" }}, {pr+1.55:.2f});
      tl.to("#root", {{ keyframes: {{ x: [0, -14, 12, -8, 6, 0] }}, duration: 0.25 }}, {pr+1.75:.2f});

      // CTA
      tl.fromTo("#ctabag", {{ scale: 0, rotation: -8, transformOrigin: "20% 50%" }}, {{ scale: 1, rotation: 0, duration: 0.4, ease: "back.out(2.2)" }}, {cd+0.1:.2f});
      tl.to("#ctabag", {{ scale: 1.08, duration: 0.25, yoyo: true, repeat: 11, ease: "sine.inOut" }}, {cd+0.6:.2f});
      tl.fromTo("#arrows svg", {{ y: -30, opacity: 0 }}, {{ y: 20, opacity: 1, duration: 0.4, stagger: 0.12, repeat: 5, yoyo: true, ease: "sine.inOut" }}, {cd+0.55:.2f});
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
big = [x for x in re.findall(r'font-size: ?(\d+)px', t) if int(x) > 100]; assert not big, big
b = t[t.index('<body>'):]
o, cc = len(re.findall(r'<div\b', b)), b.count('</div>')
print('div open', o, 'close', cc); assert o == cc
ids = re.findall(r'\bid="([^"]+)"', b); dup = {i for i in ids if ids.count(i) > 1}; assert not dup, dup
for need in ['id="r6"', '±230', 'id="ctr"', 'CHECKOUT DI BEG KUNING', 'id="abg"', 'K-DRAMA!', 'RUGI TAK GRAB!', 'id="shoe"']:
    assert need in t, need
open(S + '/template28.html', 'w').write(t)

src = open(S + '/build19.py').read()
src = src.replace('TOTAL = 44.0', f'TOTAL = {end}')
src, n = re.subn(r'CUTS = \[.*?\nMUTED = \{"f5"\}', '''CUTS = [  # (start, end, file, media_start)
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
MUTED = {"f5"}''', src, flags=re.S); assert n == 1
sfx = ['(0.05, "whoosh", 0.35)', '(0.35, "swoosh", 0.35)', '(0.65, "impact", 0.55)', '(0.80, "whoosh", 0.3)', '(1.55, "pop", 0.4)', '(2.20, "pop", 0.4)', '(2.45, "ding", 0.3)', '(2.70, "impact", 0.4)']
for s0 in (e1, e2, e3, tp):
    sfx += [f'({s0:.2f}, "whoosh", 0.35)', f'({s0+0.05:.2f}, "pop", 0.4)']
sfx += [f'({e1+0.6+j*0.85:.2f}, "pop", 0.3)' for j in range(7)] + [f'({e1+7.0:.2f}, "impact", 0.45)', f'({e1+7.1:.2f}, "ding", 0.3)']
sfx += [f'({e2+0.7:.2f}, "riser", 0.25)'] + [f'({e2+1.2+j*0.55:.2f}, "pop", 0.3)' for j in range(5)]
sfx += [f'({e3+0.6:.2f}, "riser", 0.25)', f'({e3+1.9:.2f}, "zap", 0.3)', f'({e3+3.0:.2f}, "pop", 0.35)', f'({e3+3.7:.2f}, "pop", 0.3)', f'({e3+4.3:.2f}, "pop", 0.3)']
sfx += [f'({tp+0.7:.2f}, "swoosh", 0.3)', f'({tp+1.15:.2f}, "impact", 0.35)', f'({tp+2.3:.2f}, "pop", 0.4)']
sfx += [f'({kd:.2f}, "whoosh", 0.35)', f'({kd+0.7:.2f}, "pop", 0.4)', f'({kd+1.0:.2f}, "ding", 0.3)',
        f'({c:.2f}, "whoosh", 0.35)', f'({c+0.35:.2f}, "ding", 0.3)', f'({c+1.2:.2f}, "pop", 0.35)', f'({c+1.7:.2f}, "pop", 0.35)',
        f'({pr:.2f}, "whoosh", 0.35)', f'({pr+0.3:.2f}, "cash", 0.35)', f'({pr+1.55:.2f}, "impact", 0.45)',
        f'({cd:.2f}, "whoosh", 0.35)', f'({cd+0.1:.2f}, "pop", 0.4)', f'({cd+0.5:.2f}, "ding", 0.3)']
src, n = re.subn(r'SFX = \[\n.*?\n\]', 'SFX = [\n    ' + ', '.join(sfx) + ',\n]', src, flags=re.S); assert n == 1
src = src.replace('Task 3: text-driven', 'Task 28: text-driven')
open(S + '/build28.py', 'w').write(src)
print('ok', len(sfx), 'sfx')
