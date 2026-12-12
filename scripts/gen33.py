"""Task 33 (Format B, tiada VO): Hook target 10,000 langkah sehari 2027; Edu kalori 10,000 langkah 65-115kg,
beza 10,000 langkah stepper vs briskwalk; Tips kasut dalam rumah; USP ringan + digital counter; promo; CTA pill kuning bawah kiri.
Derived from gen30 (shot ditukar, klip baru f20/f21)."""
import re
S = '/tmp/claude-0/-home-user-Stepper/b8f74fb8-acd7-52a4-8d66-0e297ed9c05d/scratchpad'
g17 = open(S + '/gen17.py').read()
exec(g17[:g17.index('W = [50, 60, 70, 80, 90, 100]')])          # block, timed, head, CHECK, CROSS, fig, t16
SHOE = re.search(r"SHOE = '''(.*?)'''", open(S + '/gen9.py').read(), re.S).group(1)
t15 = open(S + '/template15.html').read()

head += '''      .tipbadge { display: inline-block; font-family: var(--font-ui); font-weight: 900; font-size: 34px; letter-spacing: 0.14em; color: #000; background: var(--yellow);
                  padding: 8px 26px; border-radius: 999px; border: 5px solid #000; box-shadow: 0 8px 0 #000; }
      #shoe { width: 520px; height: 280px; }
      #hlcd { display: inline-block; margin-top: 14px; background: #ff3b30; border: 8px solid #000; border-radius: 28px; padding: 14px 22px 10px; box-shadow: 0 12px 0 #000; }
      #hlcd .scr { background: #c9d6c0; border: 6px solid #000; border-radius: 12px; padding: 4px 34px 0; font-family: var(--font-display); font-size: 100px; color: #111; line-height: 1.05; min-width: 430px; text-align: right; }
      #hlcd .lab { font-family: var(--font-ui); font-weight: 900; font-size: 24px; color: #fff; letter-spacing: 0.14em; margin-top: 6px; text-align: left; }
      #feet { width: 420px; height: 110px; display: block; margin: 14px auto 0; overflow: visible; }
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
      #e2 .col2 .ic { width: 190px; height: 190px; }
      #e2 .col2 h3 { font-size: 54px; }
      .dist { display: inline-block; font-family: var(--font-ui); font-weight: 900; font-size: 26px; padding: 8px 20px; border-radius: 999px; background: #2c2c32; color: #fff; border: 4px solid #000; }
      .dist.lime { background: var(--lime); color: #000; }
      .vrow { margin-top: 14px; border-top: 3px dashed #2a2a2a; padding-top: 12px; }
      .vrow .vl { font-family: var(--font-ui); font-weight: 900; font-size: 25px; letter-spacing: 0.14em; color: #9aa; text-align: center; margin-bottom: 8px; }
      .vrow .vc2 { display: flex; gap: 14px; }
      .vrow .vc2 > span { flex: 1; display: flex; align-items: center; justify-content: center; gap: 10px; font-family: var(--font-ui); font-weight: 900; font-size: 31px;
                          line-height: 1.12; padding: 12px 14px; border-radius: 20px; border: 4px solid #000; text-align: center; min-height: 86px; }
      .vrow .vx { background: #2c2c32; color: #ddd; }
      .vrow .vk { background: var(--lime); color: #000; }
      .vrow .vk svg { width: 38px; height: 38px; flex: none; }
'''

T = dict(e1=5.5, e2=13.5, e3=21.5, tip=21.5, kd=26.0, ctr=30.0, pr=33.5, cta=37.0, end=41.5)   # hook +1s (permintaan pengguna)   # kd = USP ringan

# ---------- infografik 1: jadual kalori 10 minit (rujukan pengguna; 110kg disambung, anggaran)
KG = [65, 75, 85, 95, 105, 115]
KC = [round(3.5 * 3.5 * k / 200 * 100, -1) for k in KG]   # 10,000 langkah @ ~100 langkah/minit = 100 minit, MET 3.5
KC = [int(c) for c in KC]; assert KC == [400, 460, 520, 580, 640, 700], KC
rows = ''.join(f'<div class="krow{" top" if k == 115 else ""}" id="r{i}"><span class="kg">{k}KG</span><span class="bar"><i id="b{i}" style="width:{c/700*100:.1f}%"></i></span>'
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
  <text id="sz2" x="150" y="190" text-anchor="middle" font-family="Anton" font-size="66" fill="#000" opacity="0">M</text>
  <text id="sz3" x="150" y="190" text-anchor="middle" font-family="Anton" font-size="66" fill="#ff2e7e" opacity="0">S</text></g>
  <g id="szok" opacity="0" transform="translate(222 92)"><circle cx="0" cy="0" r="34" fill="#c6ff00" stroke="#000" stroke-width="6"/><path d="M-15 1 L-4 12 L16 -10" fill="none" stroke="#000" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/></g>
</svg>'''

FEET = '<svg id="feet" viewBox="0 0 420 110">' + ''.join(f'<g id="ft{i}" transform="translate({50+i*105} {70 if i % 2 else 45}) rotate({12 if i % 2 else -12})"><ellipse cx="0" cy="6" rx="15" ry="26" fill="#c6ff00" stroke="#000" stroke-width="4"/>' + ''.join(f'<circle cx="{dx}" cy="{dy}" r="{r}" fill="#c6ff00" stroke="#000" stroke-width="3"/>' for dx, dy, r in [(-11, -26, 6), (-2, -31, 5), (6, -30, 4.5), (12, -26, 4), (16, -20, 3.5)]) + '</g>' for i in range(4)) + '</svg>'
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
stars = ''.join(STAR.format(x=x, y=y, c=c) for x, y, c in [(150, 30, '#fff'), (860, 10, '#ffd400'), (90, 260, '#ffd400'), (900, 230, '#fff'), (40, 140, '#c6ff00')])

ARROW = '<svg viewBox="0 0 150 90"><path d="M15 15 L75 75 L135 15" fill="none" stroke="#ffd400" stroke-width="22" stroke-linecap="round" stroke-linejoin="round"/></svg>'
BAG = re.search(r'<div class="bag" id="ctabag">(<svg.*?</svg>)', t15).group(1)

wt = timed(block(t16, 'wt'), T['kd'] + 0.05, T['ctr'] - T['kd'] - 0.05) \
    .replace('<span class="mid" id="wa">BERAT TAK SAMPAI 6KG</span>', '<span class="mid" id="wa" style="font-size:70px">MUDAH NAK BERSENAM</span>\n        <span class="blk pink" id="wb" style="font-size:66px">DI MANA-MANA</span>\n        <div><span class="blk yellow" id="kgtag" style="font-size:56px;margin-top:22px">±5.9KG SAHAJA</span></div>')
wt = wt.replace('style="top:230px"', 'style="top:1080px"')
ring = ''
assert 'DI MANA-MANA' in wt and 'kgtag' in wt
ctr = timed(block(t16, 'ctr'), T['ctr'] + 0.05, T['pr'] - T['ctr'] - 0.05).replace('MULTIFUNCTION<br>COUNTER', 'DIGITAL<br>COUNTER')
ctr = ctr.replace('<div class="cara" id="cc">ADA SEKALI</div>', '<div class="cara" id="cc">ADA SEKALI</div>')
assert 'cp2' in ctr and 'DIGITAL<br>COUNTER' in ctr

e1, e2, e3, tp, kd, c, pr, cd, end = (T[x] for x in ['e1', 'e2', 'e3', 'tip', 'kd', 'ctr', 'pr', 'cta', 'end'])
D = lambda a, b, off=0.05: f'data-start="{a+off:.2f}" data-duration="{b-a-off:.2f}"'

html = f'''      <!-- HOOK: headline 100px, sub-headline 47px -->
      <div id="hook" class="g clip" data-start="0" data-duration="{e1:.2f}" data-track-index="10" style="top:600px">
        <span class="big" id="h1" style="font-size:100px;color:var(--lime)">TARGET</span>
        <div><div id="hlcd"><div class="scr"><span id="hnum">0</span></div><div class="lab">STEPS</div></div></div>
        <span class="big" id="h1b" style="font-size:80px;color:#fff;margin-top:18px">LANGKAH SEHARI</span>
        {FEET}
        <span class="blk pink" id="h2" style="font-size:47px;margin-top:14px">TAHUN 2027?</span>
      </div>

      <!-- EDU 1: kalori 10 minit -->
      <div id="e1t" class="g clip" {D(e1, e2)} data-track-index="10" style="top:200px">
        <span class="blk" id="e1h" style="font-size:47px">① KALORI: 10,000 LANGKAH SEHARI</span>
      </div>
      <div id="e1" class="g clip panel" {D(e1, e2, 0.2)} data-track-index="11" style="top:310px">
        <div class="khead"><span>BERAT</span><span style="color:var(--lime)">KALORI (10,000 LANGKAH)</span></div>
        {rows}
        <div class="note" id="e1n">*Anggaran: rentak sederhana ±100 langkah/minit (±100 minit), MET 3.5 (Compendium of Physical Activities).</div>
      </div>
      <div id="e1c" class="g clip" {D(e1, e2, 6.0)} data-track-index="12" style="top:1130px">
        <span class="blk pink" id="e1x" style="font-size:47px">LAGI BERAT BADAN, LAGI BANYAK KALORI!</span>
      </div>

      <!-- EDU 2: briskwalk vs stepper -->
      <div id="e2t" class="g clip" {D(e2, e3)} data-track-index="10" style="top:200px">
        <span class="blk" id="e2h" style="font-size:47px">② 10,000 LANGKAH: BRISKWALK VS STEPPER</span>
      </div>
      <div id="e2" class="g clip panel" {D(e2, e3, 0.2)} data-track-index="11" style="top:310px">
        <div class="cols">
          <div class="col2" id="vl"><h3 style="color:#fff">BRISKWALK</h3>{WALKER}<span class="dist">±7.5 KM DI LUAR</span></div>
          <div class="vsb" id="vsb">VS</div>
          <div class="col2" id="vrr"><h3 style="color:var(--lime)">STEPPER</h3>{STEPI}<span class="dist lime">DI TEMPAT SAHAJA</span></div>
        </div>
        <div class="vrow" id="vr0"><div class="vl">TEMPAT</div><div class="vc2"><span class="vx" id="vx0">KENA KELUAR RUMAH</span><span class="vk" id="vk0">{CHECK("#000", "#c6ff00")}DALAM RUMAH PUN BOLEH</span></div></div>
        <div class="vrow" id="vr1"><div class="vl">CUACA</div><div class="vc2"><span class="vx" id="vx1">IKUT CUACA: PANAS / HUJAN</span><span class="vk" id="vk1">{CHECK("#000", "#c6ff00")}TAK KISAH CUACA</span></div></div>
        <div class="vrow" id="vr2"><div class="vl">OTOT UTAMA</div><div class="vc2"><span class="vx" id="vx2">PEHA DEPAN &amp; BETIS</span><span class="vk" id="vk2">{CHECK("#000", "#c6ff00")}PUNGGUNG, PEHA, BETIS &amp; CORE</span></div></div>
        <div class="vrow" id="vr3"><div class="vl">MASA</div><div class="vc2"><span class="vx" id="vx3">FOKUS BERJALAN SAHAJA</span><span class="vk" id="vk3">{CHECK("#000", "#c6ff00")}SAMBIL TENGOK TV</span></div></div>
        <div class="note" id="e2n">*10,000 langkah briskwalk ≈ ±7.5 km (±85–100 minit). Otot: Women's Health, Peloton, Well+Good.</div>
      </div>

      <!-- TIPS -->
      <div id="tip" class="g clip" {D(tp, kd)} data-track-index="10" style="top:240px">
        <span class="tipbadge" id="tb">TIPS</span>
        <span class="blk" id="tt" style="font-size:66px;margin-top:22px">PAKAI KASUT</span>
        {SHOE}
        <span class="mid" id="ta" style="margin-top:16px;font-size:56px">WALAUPUN BERSENAM</span>
        <span class="blk pink" id="tb2" style="font-size:66px">DALAM RUMAH</span>
      </div>

      <!-- USP 1: ringan -->
      {wt}
      {ring}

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
      tl.fromTo("#b{i}", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.5, ease: "power2.out" }}, {e1+0.75+i*0.85:.2f});''' for i in range(6))
js = f'''      // infografik 90%
      tl.set(["#e1", "#e2"], {{ scale: 0.9, transformOrigin: "50% 0%" }}, 0);
      // hook
      tl.fromTo("#h1", {{ x: -1100 }}, {{ x: 0, duration: 0.3, ease: "power4.out" }}, 0.05);
      tl.fromTo("#hlcd", {{ scale: 0, rotation: -10 }}, {{ scale: 1, rotation: 0, duration: 0.35, ease: "back.out(2)" }}, 0.35);
      const hn = {{ v: 0 }};
      tl.fromTo(hn, {{ v: 0 }}, {{ v: 10000, duration: 1.8, ease: "power2.out", onUpdate: () => {{ document.getElementById("hnum").textContent = Math.round(hn.v).toLocaleString("en-US"); }} }}, 0.6);
      tl.fromTo(["#ft0", "#ft1", "#ft2", "#ft3"], {{ opacity: 0, scale: 0, transformOrigin: "50% 50%" }}, {{ opacity: 1, scale: 1, duration: 0.2, stagger: 0.45, ease: "back.out(3)" }}, 0.7);
      tl.to("#hlcd", {{ scale: 1.1, duration: 0.15, yoyo: true, repeat: 1, ease: "sine.inOut" }}, 2.42);
      tl.to("#root", {{ keyframes: {{ x: [0, -14, 12, -8, 6, 0] }}, duration: 0.25 }}, 2.45);
      tl.fromTo("#h1b", {{ x: 1100 }}, {{ x: 0, duration: 0.3, ease: "power4.out" }}, 2.6);
      tl.fromTo("#h2", {{ scale: 0, rotation: -20 }}, {{ scale: 1, rotation: -3, duration: 0.3, ease: "back.out(2.2)" }}, 3.0);
      tl.to("#root", {{ keyframes: {{ y: [0, 10, -8, 5, 0] }}, duration: 0.22 }}, 3.1);

      // edu 1 kalori
      tl.fromTo("#e1h", {{ scale: 0 }}, {{ scale: 1, duration: 0.3, ease: "back.out(2.2)" }}, {e1+0.05:.2f});
      tl.fromTo("#e1", {{ y: 400, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.35, ease: "power3.out" }}, {e1+0.2:.2f});
{rjs}
      tl.to("#r5", {{ scale: 1.04, duration: 0.25, yoyo: true, repeat: 3, ease: "sine.inOut" }}, {e1+5.4:.2f});
      tl.fromTo("#e1n", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3 }}, {e1+5.6:.2f});
      tl.fromTo("#e1x", {{ scale: 0, rotation: 15 }}, {{ scale: 1, rotation: -3, duration: 0.3, ease: "back.out(2.2)" }}, {e1+6.0:.2f});
      tl.to("#root", {{ keyframes: {{ x: [0, 12, -10, 6, 0] }}, duration: 0.22 }}, {e1+6.1:.2f});

      // edu 2 briskwalk vs stepper
      tl.fromTo("#e2h", {{ scale: 0 }}, {{ scale: 1, duration: 0.3, ease: "back.out(2.2)" }}, {e2+0.05:.2f});
      tl.fromTo("#e2", {{ y: 400, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.35, ease: "power3.out" }}, {e2+0.2:.2f});
      tl.fromTo("#vsb", {{ scale: 0, rotation: -180 }}, {{ scale: 1, rotation: 0, duration: 0.35, ease: "back.out(2.5)" }}, {e2+0.6:.2f});
      tl.to("#wlegA", {{ rotation: 18, transformOrigin: "108px 124px", duration: 0.3, yoyo: true, repeat: 23, ease: "sine.inOut" }}, {e2+0.5:.2f});
      tl.to("#wlegB", {{ rotation: -18, transformOrigin: "108px 124px", duration: 0.3, yoyo: true, repeat: 23, ease: "sine.inOut" }}, {e2+0.5:.2f});
      tl.to("#pedL", {{ y: 24, duration: 0.3, yoyo: true, repeat: 23, ease: "sine.inOut" }}, {e2+0.5:.2f});
      tl.fromTo("#pedR", {{ y: 24 }}, {{ y: 0, duration: 0.3, yoyo: true, repeat: 23, ease: "sine.inOut" }}, {e2+0.5:.2f});
      tl.fromTo("#vr0", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: 0.25 }}, {e2+1.3+0*1.4:.2f});
      tl.fromTo("#vk0", {{ scale: 0 }}, {{ scale: 1, duration: 0.3, ease: "back.out(2.5)" }}, {e2+1.8+0*1.4:.2f});
      tl.fromTo("#vr1", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: 0.25 }}, {e2+1.3+1*1.4:.2f});
      tl.fromTo("#vk1", {{ scale: 0 }}, {{ scale: 1, duration: 0.3, ease: "back.out(2.5)" }}, {e2+1.8+1*1.4:.2f});
      tl.fromTo("#vr2", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: 0.25 }}, {e2+1.3+2*1.4:.2f});
      tl.fromTo("#vk2", {{ scale: 0 }}, {{ scale: 1, duration: 0.3, ease: "back.out(2.5)" }}, {e2+1.8+2*1.4:.2f});
      tl.fromTo("#vr3", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: 0.25 }}, {e2+1.3+3*1.4:.2f});
      tl.fromTo("#vk3", {{ scale: 0 }}, {{ scale: 1, duration: 0.3, ease: "back.out(2.5)" }}, {e2+1.8+3*1.4:.2f});
      tl.fromTo("#e2n", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3 }}, {e2+6.6:.2f});

      // tips
      tl.fromTo("#tb", {{ scale: 0, rotation: -15 }}, {{ scale: 1, rotation: 0, duration: 0.3, ease: "back.out(2.5)" }}, {tp+0.05:.2f});
      tl.fromTo("#tt", {{ x: 1100 }}, {{ x: 0, duration: 0.3, ease: "power4.out" }}, {tp+0.3:.2f});
      tl.fromTo("#shoe", {{ y: -400, rotation: -10 }}, {{ y: 0, rotation: 0, duration: 0.45, ease: "bounce.out" }}, {tp+0.7:.2f});
      tl.fromTo("#ripples path", {{ scale: 0.4, opacity: 0, transformOrigin: "50% 50%" }}, {{ scale: 1.2, opacity: 1, duration: 0.5, stagger: 0.12, repeat: 4, ease: "power1.out" }}, {tp+1.15:.2f});
      tl.fromTo("#heel", {{ opacity: 0.3 }}, {{ opacity: 1, duration: 0.25, yoyo: true, repeat: 7 }}, {tp+1.15:.2f});
      tl.fromTo("#ta", {{ y: 50, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.25 }}, {tp+1.8:.2f});
      tl.fromTo("#tb2", {{ scale: 0, rotation: 15 }}, {{ scale: 1, rotation: -3, duration: 0.3, ease: "back.out(2.2)" }}, {tp+2.3:.2f});

      // USP ringan
      tl.fromTo("#wc", {{ y: -40, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.25 }}, {kd+0.1:.2f});
      tl.fromTo("#wa", {{ scale: 0.4, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.3, ease: "back.out(2)" }}, {kd+0.25:.2f});
      tl.fromTo("#wb", {{ scale: 0, rotation: 15 }}, {{ scale: 1, rotation: -3, duration: 0.3, ease: "back.out(2.2)" }}, {kd+0.55:.2f});
      tl.fromTo("#kgtag", {{ scale: 0, rotation: 20 }}, {{ scale: 1, rotation: -3, duration: 0.3, ease: "back.out(2.5)" }}, {kd+0.9:.2f});
      tl.to("#kgtag", {{ scale: 1.08, duration: 0.3, yoyo: true, repeat: 3, ease: "sine.inOut" }}, {kd+1.3:.2f});

      // USP counter
      tl.fromTo("#cc", {{ y: -40, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.25 }}, {c+0.1:.2f});
      tl.fromTo("#cb", {{ scale: 0.4, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.35, ease: "back.out(1.8)" }}, {c+0.35:.2f});
      tl.fromTo(["#cp1", "#cp2", "#cp3"], {{ scale: 0 }}, {{ scale: 1, duration: 0.3, ease: "back.out(2.5)", stagger: 0.4 }}, {c+1.2:.2f});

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
for need in ['id="r5"', '±700', 'id="vk3"', 'id="ctr"', 'CHECKOUT DI BEG KUNING', 'DI MANA-MANA', 'id="hnum"', 'RUGI TAK GRAB!', 'id="shoe"']:
    assert need in t, need
open(S + '/template33.html', 'w').write(t)

src = open(S + '/build19.py').read()
src = src.replace('TOTAL = 44.0', f'TOTAL = {end}')
src, n = re.subn(r'CUTS = \[.*?\nMUTED = \{"f5"\}', '''CUTS = [  # (start, end, file, media_start)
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
MUTED = {"f5", "f20", "f21"}''', src, flags=re.S); assert n == 1
sfx = ['(0.05, "whoosh", 0.35)', '(0.35, "pop", 0.4)'] + [f'({0.7+j*0.45:.2f}, "tick", 0.5)' for j in range(4)] + ['(2.42, "impact", 0.55)', '(2.50, "ding", 0.3)', '(2.60, "swoosh", 0.35)', '(3.00, "pop", 0.4)']
for s0 in (e1, e2, tp):
    sfx += [f'({s0:.2f}, "whoosh", 0.35)', f'({s0+0.05:.2f}, "pop", 0.4)']
sfx += [f'({e1+0.6+j*0.85:.2f}, "pop", 0.3)' for j in range(6)] + [f'({e1+6.0:.2f}, "impact", 0.45)', f'({e1+6.1:.2f}, "ding", 0.3)']
sfx += [f'({e2+0.6:.2f}, "impact", 0.35)'] + [f'({e2+1.3+j*1.4:.2f}, "pop", 0.3)' for j in range(4)] + [f'({e2+1.8+j*1.4:.2f}, "ding", 0.25)' for j in range(4)]
sfx += [f'({tp+0.7:.2f}, "swoosh", 0.3)', f'({tp+1.15:.2f}, "impact", 0.35)', f'({tp+2.3:.2f}, "pop", 0.4)']
sfx += [f'({kd:.2f}, "whoosh", 0.35)', f'({kd+0.25:.2f}, "pop", 0.4)', f'({kd+0.55:.2f}, "pop", 0.35)', f'({kd+0.9:.2f}, "ding", 0.3)',
        f'({c:.2f}, "whoosh", 0.35)', f'({c+0.35:.2f}, "ding", 0.3)', f'({c+1.2:.2f}, "pop", 0.35)', f'({c+1.6:.2f}, "pop", 0.35)', f'({c+2.0:.2f}, "pop", 0.35)',
        f'({pr:.2f}, "whoosh", 0.35)', f'({pr+0.3:.2f}, "cash", 0.35)', f'({pr+1.55:.2f}, "impact", 0.45)',
        f'({cd:.2f}, "whoosh", 0.35)', f'({cd+0.1:.2f}, "pop", 0.4)', f'({cd+0.5:.2f}, "ding", 0.3)']
src, n = re.subn(r'SFX = \[\n.*?\n\]', 'SFX = [\n    ' + ', '.join(sfx) + ',\n]', src, flags=re.S); assert n == 1
src = src.replace('Task 3: text-driven', 'Task 33: text-driven')
open(S + '/build33.py', 'w').write(src)
print('ok', len(sfx), 'sfx')
