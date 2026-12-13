"""Task 34 (Format B, tiada VO): Hook POV terbeli baju raya ESR saiz M, terpaksa trim gelebeh; Edu kalori 15 minit 60-110kg, otot;
Tips kasut dalam rumah; USP ringan (5.9kg) + digital counter; promo; CTA kad putih "nak hensem time raya, start stepper sekarang".
Derived from gen30 (shot ditukar)."""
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
      #baju { width: 440px; height: 400px; display: block; margin: 14px auto 0; overflow: visible; }
      #cta .card { display: inline-block; padding: 30px 50px 34px; border-radius: 36px; background: #fff; color: #000; border: 6px solid #000; box-shadow: 0 18px 0 #000; }
      #cta .card .a { font-family: var(--font-ui); font-weight: 900; font-size: 40px; color: var(--pink); letter-spacing: 0.04em; }
      #cta .card .b { font-family: var(--font-display); font-size: 100px; line-height: 0.95; margin-top: 8px; }
      #cta .card .b span { color: #0f9d6b; }
      .ktp { position: absolute; width: 130px; height: 150px; overflow: visible; }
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

T = dict(e1=5.5, e2=13.5, e3=20.5, tip=20.5, kd=25.0, ctr=29.0, pr=32.5, cta=36.0, end=40.5)   # hook +1s (permintaan pengguna)   # kd = USP ringan

# ---------- infografik 1: jadual kalori 10 minit (rujukan pengguna; 110kg disambung, anggaran)
KG = [60, 70, 80, 90, 100, 110]
KC = [180, 210, 240, 270, 315, 345]   # 15 minit = jadual rujukan 10 minit (120/140/160/180/210/230) x 1.5 (sama kaedah Task 29)
rows = ''.join(f'<div class="krow{" top" if k == 110 else ""}" id="r{i}"><span class="kg">{k}KG</span><span class="bar"><i id="b{i}" style="width:{c/345*100:.1f}%"></i></span>'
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

BAJU = '''<svg id="baju" viewBox="0 0 300 300"><g id="bajug">
  <path d="M104 22 L62 34 L16 124 L52 144 L80 98 L80 262 L220 262 L220 98 L248 144 L284 124 L238 34 L196 22 C186 36 114 36 104 22 Z" fill="#0f9d6b" stroke="#000" stroke-width="9" stroke-linejoin="round"/>
  <rect x="122" y="8" width="56" height="24" rx="8" fill="#0f9d6b" stroke="#000" stroke-width="7"/>
  <path d="M150 32 V140" stroke="#000" stroke-width="6"/>
  <circle cx="150" cy="58" r="8" fill="#ffd400" stroke="#000" stroke-width="3"/><circle cx="150" cy="88" r="8" fill="#ffd400" stroke="#000" stroke-width="3"/><circle cx="150" cy="118" r="8" fill="#ffd400" stroke="#000" stroke-width="3"/>
  <path d="M80 196 L220 196 L220 262 L80 262 Z" fill="#ffd400" stroke="#000" stroke-width="7" stroke-linejoin="round"/>
  <path d="M80 218 H220 M80 240 H220" stroke="#b8860b" stroke-width="5"/><path d="M120 196 V262 M180 196 V262" stroke="#b8860b" stroke-width="4"/></g>
  <g id="strain" stroke="#ff3b30" stroke-width="7" stroke-linecap="round" opacity="0"><path d="M64 168 L38 160 M64 192 L34 196 M236 168 L262 160 M236 192 L266 196"/></g>
  <g id="stag" transform="translate(236 64)"><rect x="-32" y="-26" width="64" height="52" rx="8" fill="#fff" stroke="#000" stroke-width="5"/><text y="17" text-anchor="middle" font-family="Anton" font-size="44" fill="#000">M</text></g>
  <g id="ketat" opacity="0" transform="translate(150 150) rotate(-10)"><rect x="-92" y="-38" width="184" height="76" rx="12" fill="#ff3b30" stroke="#000" stroke-width="7"/><text y="22" text-anchor="middle" font-family="Anton" font-size="58" fill="#fff">KETAT!</text></g>
</svg>'''
KTP = '<svg class="ktp" viewBox="0 0 130 150" style="{pos}"><path d="M65 8 V30" stroke="#000" stroke-width="5"/><path d="M65 30 L118 83 L65 136 L12 83 Z" fill="#c6ff00" stroke="#000" stroke-width="7" stroke-linejoin="round"/><path d="M38 56 L92 110 M92 56 L38 110 M65 30 V136 M12 83 H118" stroke="#0f9d6b" stroke-width="6"/><path d="M58 136 L50 150 M72 136 L80 150" stroke="#ffd400" stroke-width="6" stroke-linecap="round"/></svg>'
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
    .replace('<span class="mid" id="wa">BERAT TAK SAMPAI 6KG</span>', '<span class="mid" id="wa" style="font-size:70px">MUDAH NAK BERSENAM</span>\n        <span class="blk pink" id="wb" style="font-size:66px">DI MANA-MANA</span>')
ring = timed(block(t16, 'u1ring'), T['kd'] + 0.6, T['ctr'] - T['kd'] - 0.6)
assert 'DI MANA-MANA' in wt and 'ring6' in ring
ctr = timed(block(t16, 'ctr'), T['ctr'] + 0.05, T['pr'] - T['ctr'] - 0.05).replace('MULTIFUNCTION<br>COUNTER', 'DIGITAL<br>COUNTER')
ctr = ctr.replace('<div class="cara" id="cc">ADA SEKALI</div>', '<div class="cara" id="cc">ADA SEKALI</div>')
assert 'cp2' in ctr and 'DIGITAL<br>COUNTER' in ctr

e1, e2, e3, tp, kd, c, pr, cd, end = (T[x] for x in ['e1', 'e2', 'e3', 'tip', 'kd', 'ctr', 'pr', 'cta', 'end'])
D = lambda a, b, off=0.05: f'data-start="{a+off:.2f}" data-duration="{b-a-off:.2f}"'

html = f'''      <!-- HOOK: POV baju raya saiz M -->
      <div id="hook" class="g clip" data-start="0" data-duration="{e1:.2f}" data-track-index="10" style="top:260px">
        <span class="blk yellow" id="hpov" style="font-size:60px">POV:</span>
        <span class="mid" id="h1" style="font-size:66px;margin-top:16px">DAH TERBELI BAJU RAYA ESR</span>
        <span class="blk" id="h1b" style="font-size:84px;margin-top:10px">SAIZ M</span>
        {BAJU}
        <span class="blk pink" id="h2" style="font-size:70px;margin-top:6px">TERPAKSA TRIM GELEBEH!</span>
      </div>

      <!-- EDU 1: kalori 10 minit -->
      <div id="e1t" class="g clip" {D(e1, e2)} data-track-index="10" style="top:200px">
        <span class="blk" id="e1h" style="font-size:47px">① KALORI TERBAKAR DALAM 15 MINIT</span>
      </div>
      <div id="e1" class="g clip panel" {D(e1, e2, 0.2)} data-track-index="11" style="top:310px">
        <div class="khead"><span>BERAT</span><span style="color:var(--lime)">KALORI (15 MINIT)</span></div>
        {rows}
        <div class="note" id="e1n">*Anggaran (jadual rujukan 10 minit ×1.5). Bergantung pada kelajuan &amp; intensiti langkah.</div>
      </div>
      <div id="e1c" class="g clip" {D(e1, e2, 6.0)} data-track-index="12" style="top:1130px">
        <span class="blk pink" id="e1x" style="font-size:47px">LAGI BERAT BADAN, LAGI BANYAK KALORI!</span>
      </div>

      <!-- EDU 2: otot -->
      <div id="e2t" class="g clip" {D(e2, e3)} data-track-index="10" style="top:200px">
        <span class="blk" id="e2h" style="font-size:47px">② OTOT YANG TERLATIH</span>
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

      <!-- CTA: kad putih (tiada beg kuning dalam brief) -->
      <div id="cta" class="g clip" {D(cd, end)} data-track-index="10" style="top:300px">
        <div class="card" id="ctacard"><div class="a" id="ctaa">NAK HENSEM TIME RAYA NANTI?</div><div class="b" id="ctab">START <span>STEPPER</span><br>SEKARANG!</div></div>
      </div>
      <div id="ktps" class="g clip" {D(cd, end, 0.4)} data-track-index="11" style="left:0;top:0;width:1080px;height:1920px">{KTP.format(pos="left:70px;top:680px")}{KTP.format(pos="left:880px;top:700px")}</div>
'''
rjs = '\n'.join(f'''      tl.fromTo("#r{i}", {{ x: -900, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.3, ease: "power3.out" }}, {e1+0.6+i*0.85:.2f});
      tl.fromTo("#b{i}", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.5, ease: "power2.out" }}, {e1+0.75+i*0.85:.2f});''' for i in range(6))
js = f'''      // infografik 80% (dikecilkan lagi atas permintaan pengguna)
      tl.set(["#e1", "#e2"], {{ scale: 0.8, transformOrigin: "50% 0%" }}, 0);
      // hook
      tl.fromTo("#hpov", {{ scale: 0, rotation: -15 }}, {{ scale: 1, rotation: -3, duration: 0.3, ease: "back.out(2.5)" }}, 0.05);
      tl.fromTo("#h1", {{ x: -1100 }}, {{ x: 0, duration: 0.3, ease: "power4.out" }}, 0.35);
      tl.fromTo("#h1b", {{ scale: 2.4, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.28, ease: "power4.out" }}, 0.9);
      tl.fromTo("#baju", {{ y: -500, rotation: -12, opacity: 0 }}, {{ y: 0, rotation: 0, opacity: 1, duration: 0.45, ease: "back.out(1.6)" }}, 1.2);
      tl.fromTo("#stag", {{ scale: 0, transformOrigin: "236px 64px" }}, {{ scale: 1, duration: 0.3, ease: "back.out(3)" }}, 1.6);
      tl.to("#bajug", {{ scaleX: 0.9, transformOrigin: "150px 150px", duration: 0.12, yoyo: true, repeat: 9, ease: "sine.inOut" }}, 1.95);
      tl.fromTo("#strain", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.1, yoyo: true, repeat: 9 }}, 2.0);
      tl.fromTo("#ketat", {{ opacity: 0, scale: 2.6, transformOrigin: "150px 150px" }}, {{ opacity: 1, scale: 1, duration: 0.2, ease: "power4.in" }}, 2.5);
      tl.to("#root", {{ keyframes: {{ x: [0, -14, 12, -8, 6, 0] }}, duration: 0.25 }}, 2.7);
      tl.fromTo("#h2", {{ scale: 0, rotation: -20 }}, {{ scale: 1, rotation: -3, duration: 0.3, ease: "back.out(2.2)" }}, 3.3);
      tl.to("#root", {{ keyframes: {{ y: [0, 10, -8, 5, 0] }}, duration: 0.22 }}, 3.4);
      tl.to("#h2", {{ scale: 1.06, duration: 0.25, yoyo: true, repeat: 5, ease: "sine.inOut" }}, 3.8);

      // edu 1 kalori
      tl.fromTo("#e1h", {{ scale: 0 }}, {{ scale: 1, duration: 0.3, ease: "back.out(2.2)" }}, {e1+0.05:.2f});
      tl.fromTo("#e1", {{ y: 400, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.35, ease: "power3.out" }}, {e1+0.2:.2f});
{rjs}
      tl.to("#r5", {{ scale: 1.04, duration: 0.25, yoyo: true, repeat: 3, ease: "sine.inOut" }}, {e1+5.4:.2f});
      tl.fromTo("#e1n", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3 }}, {e1+5.6:.2f});
      tl.fromTo("#e1x", {{ scale: 0, rotation: 15 }}, {{ scale: 1, rotation: -3, duration: 0.3, ease: "back.out(2.2)" }}, {e1+6.0:.2f});
      tl.to("#root", {{ keyframes: {{ x: [0, 12, -10, 6, 0] }}, duration: 0.22 }}, {e1+6.1:.2f});

      // edu 2 otot
      tl.fromTo("#e2h", {{ scale: 0 }}, {{ scale: 1, duration: 0.3, ease: "back.out(2.2)" }}, {e2+0.05:.2f});
      tl.fromTo("#e2", {{ y: 400, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.35, ease: "power3.out" }}, {e2+0.2:.2f});
      tl.fromTo(["#m1 > *", "#m2 > *"], {{ opacity: 0 }}, {{ opacity: 1, duration: 0.2, stagger: 0.12 }}, {e2+0.7:.2f});
      tl.to(["#m1", "#m2"], {{ opacity: 0.55, duration: 0.3, yoyo: true, repeat: 9, ease: "sine.inOut" }}, {e2+2.0:.2f});
      tl.fromTo(["#mp1", "#mp2", "#mp3", "#mp4", "#mp5"], {{ scale: 0 }}, {{ scale: 1, duration: 0.3, ease: "back.out(2.5)", stagger: 0.55 }}, {e2+1.2:.2f});
      tl.fromTo("#e2n", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3 }}, {e2+4.2:.2f});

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
      tl.fromTo("#ring6", {{ scale: 2.5, opacity: 0, transformOrigin: "50% 50%" }}, {{ scale: 1, opacity: 1, duration: 0.35, ease: "back.out(1.8)" }}, {kd+0.7:.2f});
      tl.to("#ring6", {{ scale: 1.08, duration: 0.3, yoyo: true, repeat: 5, ease: "sine.inOut", transformOrigin: "50% 50%" }}, {kd+1.1:.2f});
      tl.fromTo("#kgtag", {{ scale: 0, rotation: 20 }}, {{ scale: 1, rotation: -3, duration: 0.3, ease: "back.out(2.5)" }}, {kd+0.9:.2f});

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
      tl.fromTo("#ctacard", {{ scale: 0, rotation: -8 }}, {{ scale: 1, rotation: -2, duration: 0.4, ease: "back.out(2)" }}, {cd+0.1:.2f});
      tl.fromTo("#ctab", {{ scale: 0.6, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.3, ease: "back.out(2.2)" }}, {cd+0.6:.2f});
      tl.to("#ctacard", {{ scale: 1.05, duration: 0.3, yoyo: true, repeat: 9, ease: "sine.inOut" }}, {cd+1.1:.2f});
      tl.fromTo(".ktp", {{ y: -300, rotation: -30, opacity: 0 }}, {{ y: 0, rotation: 0, opacity: 1, duration: 0.5, stagger: 0.15, ease: "back.out(2)" }}, {cd+0.4:.2f});
      tl.to(".ktp", {{ rotation: 10, duration: 0.4, yoyo: true, repeat: 7, ease: "sine.inOut" }}, {cd+1.0:.2f});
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
# semua tulisan dikecilkan 10% + 10% lagi (permintaan pengguna) = x0.81
t = re.sub(r'(font-size: ?)(\d+(?:\.\d+)?)px', lambda m: f'{m.group(1)}{round(float(m.group(2)) * 0.81)}px', t)
print('max font', max(int(x) for x in re.findall(r'font-size: ?(\d+)px', t)))
big = [x for x in re.findall(r'font-size: ?(\d+)px', t) if int(x) > 100]; assert not big, big
b = t[t.index('<body>'):]
o, cc = len(re.findall(r'<div\b', b)), b.count('</div>')
print('div open', o, 'close', cc); assert o == cc
ids = re.findall(r'\bid="([^"]+)"', b); dup = {i for i in ids if ids.count(i) > 1}; assert not dup, dup
for need in ['id="r5"', '±345', 'id="ctr"', 'START <span>STEPPER', 'DI MANA-MANA', 'id="ketat"', 'RUGI TAK GRAB!', 'id="shoe"', 'BAJU RAYA ESR']:
    assert need in t, need
open(S + '/template34.html', 'w').write(t)

src = open(S + '/build19.py').read()
src = src.replace('TOTAL = 44.0', f'TOTAL = {end}')
src, n = re.subn(r'CUTS = \[.*?\nMUTED = \{"f5"\}', '''CUTS = [  # (start, end, file, media_start)
    (0.0, 5.5, "f3", 1.0),     # HOOK: kettlebell depan TV
    (5.5, 13.5, "f12", 3.0),   # EDU1 kalori 15 minit: bilik putih, tali
    (13.5, 20.5, "f2", 0.5),   # EDU2 otot: depan TV, dumbbell
    (20.5, 25.0, "f13", 5.0),  # TIPS kasut: close-up kasut atas stepper
    (25.0, 29.0, "f16", 2.9),  # USP ringan: timbang 5.9kg
    (29.0, 32.5, "f5", 70.5),  # USP digital counter: tekan counter atas stepper (muted: ada muzik)
    (32.5, 36.0, "f18", 3.0),  # PROMO: depan TV, knee sleeve
    (36.0, TOTAL, "f14", 3.0), # CTA: ruang tamu, jaket merah
]
MUTED = {"f5"}''', src, flags=re.S); assert n == 1
sfx = ['(0.05, "pop", 0.4)', '(0.35, "whoosh", 0.35)', '(0.90, "impact", 0.4)', '(1.20, "swoosh", 0.35)', '(1.60, "pop", 0.4)', '(2.50, "impact", 0.55)', '(3.30, "pop", 0.4)', '(3.40, "impact", 0.4)']
for s0 in (e1, e2, tp):
    sfx += [f'({s0:.2f}, "whoosh", 0.35)', f'({s0+0.05:.2f}, "pop", 0.4)']
sfx += [f'({e1+0.6+j*0.85:.2f}, "pop", 0.3)' for j in range(6)] + [f'({e1+6.0:.2f}, "impact", 0.45)', f'({e1+6.1:.2f}, "ding", 0.3)']
sfx += [f'({e2+0.7:.2f}, "riser", 0.25)'] + [f'({e2+1.2+j*0.55:.2f}, "pop", 0.3)' for j in range(5)]
sfx += [f'({tp+0.7:.2f}, "swoosh", 0.3)', f'({tp+1.15:.2f}, "impact", 0.35)', f'({tp+2.3:.2f}, "pop", 0.4)']
sfx += [f'({kd:.2f}, "whoosh", 0.35)', f'({kd+0.25:.2f}, "pop", 0.4)', f'({kd+0.55:.2f}, "pop", 0.35)', f'({kd+0.9:.2f}, "ding", 0.3)',
        f'({c:.2f}, "whoosh", 0.35)', f'({c+0.35:.2f}, "ding", 0.3)', f'({c+1.2:.2f}, "pop", 0.35)', f'({c+1.6:.2f}, "pop", 0.35)', f'({c+2.0:.2f}, "pop", 0.35)',
        f'({pr:.2f}, "whoosh", 0.35)', f'({pr+0.3:.2f}, "cash", 0.35)', f'({pr+1.55:.2f}, "impact", 0.45)',
        f'({cd:.2f}, "whoosh", 0.35)', f'({cd+0.1:.2f}, "pop", 0.4)', f'({cd+0.4:.2f}, "swoosh", 0.3)', f'({cd+0.6:.2f}, "ding", 0.3)']
src, n = re.subn(r'SFX = \[\n.*?\n\]', 'SFX = [\n    ' + ', '.join(sfx) + ',\n]', src, flags=re.S); assert n == 1
src = src.replace('Task 3: text-driven', 'Task 34: text-driven')
open(S + '/build34.py', 'w').write(src)
print('ok', len(sfx), 'sfx')
