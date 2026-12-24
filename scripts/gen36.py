"""Task 36: Format C — hook atas + infografik (otot, berat <6kg, counter) + pills sahaja. Tiada SFX/motion graphics lain.
Video & audio asal tidak diubah. Derived from gen35 (tulisan x0.81, background 50%, kad ikut lebar isi); hook di atas bawah safe zone TikTok."""
import re
import os
S = os.path.dirname(os.path.abspath(__file__))   # gen25/gen17/gen8 sit beside this script
g25 = open(S + '/gen25.py').read()
exec(g25[:g25.index('# pills:')])                      # ico(), constants
S = os.path.dirname(os.path.abspath(__file__))
COL = {'white': ('#fff', '#000'), 'lime': ('#c6ff00', '#000'), 'yellow': ('#ffd400', '#000'), 'pink': ('#ff2e7e', '#fff'), 'red': ('#ff3b30', '#fff')}
g17 = open(S + '/gen17.py').read()
WALKER = re.search(r"WALKER = '''(.*?)'''", g17, re.S).group(1)
STEPI = re.search(r"STEPI = '''(.*?)'''", g17, re.S).group(1)
BASE = re.search(r"BASE = '''(.*?)'''", open(S + '/gen8.py').read(), re.S).group(1)
PARTS = {'shoulders': '<ellipse cx="54" cy="99" rx="15" ry="13"/><ellipse cx="146" cy="99" rx="15" ry="13"/>',
         'arms': '<ellipse cx="38" cy="152" rx="9" ry="26" transform="rotate(8 38 152)"/><ellipse cx="162" cy="152" rx="9" ry="26" transform="rotate(-8 162 152)"/>',
         'core': '<rect x="80" y="112" width="40" height="92" rx="12"/><path d="M80 140 H120 M80 168 H120 M100 112 V204" stroke="#000" stroke-width="3" fill="none"/>',
         'quads': '<ellipse cx="80" cy="292" rx="15" ry="38"/><ellipse cx="121" cy="292" rx="15" ry="38"/>',
         'glutes': '<ellipse cx="81" cy="238" rx="19" ry="16"/><ellipse cx="119" cy="238" rx="19" ry="16"/>',
         'hams': '<ellipse cx="80" cy="298" rx="14" ry="32"/><ellipse cx="121" cy="298" rx="14" ry="32"/>',
         'calves': '<ellipse cx="79" cy="370" rx="10" ry="26"/><ellipse cx="120" cy="370" rx="10" ry="26"/>'}
def fig(label, parts, color, fid):
    return (f'<div class="fig"><svg viewBox="0 0 200 420">{BASE}<g id="{fid}" fill="{color}" stroke="#000" stroke-width="3">'
            + ''.join(PARTS[p] for p in parts) + f'</g></svg><div class="figlab">{label}</div></div>')
def pill(pid, ic, txt, st, extra=''):
    bg, fg = COL[st]
    return f'<span class="pill" id="{pid}" style="background:{bg};color:{fg}{extra}">{ico(ic)}{txt}</span>'

OUT = os.environ.get('OUT', S + '/../task36/index.html')
TOTAL = 29.25
# ---- Task 36 (29.25s, tiada VO). Shot: 1 0-4.6 | 2 4.6-10.31 | 3 10.31-15.87 | 4 15.87-18.8 | 5 18.8-21.3 | 6 21.3-23.44 | 7 23.44-end
HK_B = 3.30                      # hook atas (bawah safe zone TikTok) pada shot 1
MU_A, MU_B = 3.40, 10.25         # shot 1-2: otot dilatih
WT_A, WT_B = 10.36, 15.82        # shot 3: berat < 6kg
CT_A, CT_B = 15.92, 23.38        # shot 4-6: digital counter
# pills only on scenes without an infographic (shot 7)
P = [
    ('p_jom', 23.50, TOTAL, 'fire', 'JOM TRIM GELEBEH SEBELUM RAYA!', 'pink', 480),
]
pill_html = '\n      '.join(f'<div class="pw clip" id="w_{pid}" data-start="{a:.2f}" data-duration="{b-a:.2f}" data-track-index="11" style="top:{top}px">{pill(pid, ic, t, st)}</div>'
                           for pid, a, b, ic, t, st, top in P)
pill_js = '\n      '.join(f'tl.fromTo("#{pid}", {{ scale: 0, rotation: -6 }}, {{ scale: 1, rotation: 0, duration: 0.32, ease: "back.out(2.4)" }}, {a+0.02:.2f});'
                         for pid, a, b, ic, t, st, top in P)

INFO = f'''
      <!-- INFOGRAFIK 1: otot dilatih (shot 1-2) -->
      <div class="it clip" id="i_mu_t" data-start="{MU_A:.2f}" data-duration="{MU_B-MU_A:.2f}" data-track-index="12" style="top:240px"><span class="ttl" id="mu_t">OTOT YANG DILATIH</span></div>
      <div class="info clip" id="i_mu" data-start="{MU_A+0.15:.2f}" data-duration="{MU_B-MU_A-0.15:.2f}" data-track-index="13" style="top:330px">
        <div class="figs">{fig('DEPAN', ['shoulders', 'arms', 'core', 'quads'], '#ff2e7e', 'mf')}{fig('BELAKANG', ['arms', 'glutes', 'hams', 'calves'], '#c6ff00', 'mb')}</div>
        <div class="pl row">{pill('mu1','check','BAHU &amp; LENGAN','lime')}{pill('mu2','check','PERUT','lime')}</div>
        <div class="pl row" style="margin-top:12px">{pill('mu3','check','PEHA &amp; PUNGGUNG','lime')}{pill('mu4','check','BETIS','lime')}</div>
      </div>

      <!-- INFOGRAFIK 2: berat tak sampai 6kg (shot 3) -->
      <div class="info clip" id="i_wt" data-start="{WT_A:.2f}" data-duration="{WT_B-WT_A:.2f}" data-track-index="13" style="top:240px;left:0;right:0;margin:0 auto;width:fit-content;padding:20px 30px 22px">
        <div class="ctr">
          <svg id="wt_ic" viewBox="0 0 190 170"><rect x="10" y="20" width="170" height="140" rx="30" fill="#fff" stroke="#000" stroke-width="8"/>
            <path d="M45 92 A50 50 0 0 1 145 92 Z" fill="#c6ff00" stroke="#000" stroke-width="6"/>
            <g id="wt_nd"><path d="M95 92 L95 52" stroke="#ff3b30" stroke-width="8" stroke-linecap="round"/></g><circle cx="95" cy="92" r="9" fill="#000"/>
            <text x="95" y="140" text-anchor="middle" font-family="Anton" font-size="34" fill="#000">&lt;6KG</text></svg>
          <div><div class="k">BERAT TAK SAMPAI</div><div class="big2"><span style="color:var(--lime)">6KG</span> JE!</div></div>
        </div>
        <div class="pl row" style="margin-top:16px">{pill('wt1','stepper','SENANG NAK ALIH KE MANA-MANA','pink')}</div>
      </div>

      <!-- INFOGRAFIK 3: digital counter (shot 4-6) -->
      <div class="info clip" id="i_ct" data-start="{CT_A:.2f}" data-duration="{CT_B-CT_A:.2f}" data-track-index="13" style="top:240px;left:0;right:0;margin:0 auto;width:fit-content;padding:20px 30px 22px">
        <div class="ctr">
          <svg id="ct_ic" viewBox="0 0 190 150"><rect x="10" y="10" width="170" height="130" rx="26" fill="#ff3b30" stroke="#000" stroke-width="8"/><rect x="36" y="32" width="118" height="66" rx="8" fill="#c8e6a0" stroke="#000" stroke-width="6"/>
            <text x="95" y="80" text-anchor="middle" font-family="Anton" font-size="34" fill="#1a3300" id="ct_n">STEPS</text><circle cx="60" cy="118" r="8" fill="#000"/><circle cx="130" cy="118" r="8" fill="#000"/></svg>
          <div><div class="k">ADA SEKALI</div><div class="big2">DIGITAL COUNTER</div></div>
        </div>
        <div class="k" style="text-align:center;margin-top:14px;color:#fff">MUDAH KIRA</div>
        <div class="pl row" style="margin-top:10px">{pill('ct1','check','JUMLAH STEPS','lime')}{pill('ct2','fire','KALORI BURNED','pink')}</div>
      </div>
'''
INFO_JS = f'''
      // otot
      tl.fromTo("#mu_t", {{ scale: 0, rotation: -12 }}, {{ scale: 1, rotation: -3, duration: 0.3, ease: "back.out(2.2)" }}, {MU_A+0.02:.2f});
      tl.fromTo("#i_mu", {{ y: 300, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.35, ease: "power3.out" }}, {MU_A+0.15:.2f});
      tl.fromTo("#mf > *", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.2, stagger: 0.15 }}, {MU_A+0.5:.2f});
      tl.fromTo("#mb > *", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.2, stagger: 0.15 }}, {MU_A+0.9:.2f});
      tl.fromTo("#mu1", {{ scale: 0 }}, {{ scale: 1, duration: 0.3, ease: "back.out(2.5)" }}, {MU_A+1.0:.2f});
      tl.fromTo("#mu2", {{ scale: 0 }}, {{ scale: 1, duration: 0.3, ease: "back.out(2.5)" }}, {MU_A+1.6:.2f});
      tl.fromTo("#mu3", {{ scale: 0 }}, {{ scale: 1, duration: 0.3, ease: "back.out(2.5)" }}, {MU_A+2.2:.2f});
      tl.fromTo("#mu4", {{ scale: 0 }}, {{ scale: 1, duration: 0.3, ease: "back.out(2.5)" }}, {MU_A+2.8:.2f});
      tl.to(["#mf", "#mb"], {{ opacity: 0.55, duration: 0.3, yoyo: true, repeat: 7, ease: "sine.inOut" }}, {MU_A+3.4:.2f});
      // berat
      tl.fromTo("#i_wt", {{ y: 300, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.35, ease: "power3.out" }}, {WT_A+0.05:.2f});
      tl.fromTo("#wt_ic", {{ scale: 0, rotation: -20 }}, {{ scale: 1, rotation: 0, duration: 0.35, ease: "back.out(2.2)" }}, {WT_A+0.3:.2f});
      tl.fromTo("#wt_nd", {{ rotation: -80, svgOrigin: "95 92" }}, {{ rotation: -18, svgOrigin: "95 92", duration: 0.9, ease: "elastic.out(1.1,0.35)" }}, {WT_A+0.6:.2f});
      tl.fromTo("#wt1", {{ scale: 0 }}, {{ scale: 1, duration: 0.3, ease: "back.out(2.5)" }}, {WT_A+1.6:.2f});
      // counter
      tl.fromTo("#i_ct", {{ y: 300, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.35, ease: "power3.out" }}, {CT_A+0.05:.2f});
      tl.fromTo("#ct_ic", {{ scale: 0, rotation: -20 }}, {{ scale: 1, rotation: 0, duration: 0.35, ease: "back.out(2.2)" }}, {CT_A+0.3:.2f});
      tl.fromTo("#ct1", {{ scale: 0 }}, {{ scale: 1, duration: 0.3, ease: "back.out(2.5)" }}, {CT_A+1.3:.2f});
      tl.fromTo("#ct2", {{ scale: 0 }}, {{ scale: 1, duration: 0.3, ease: "back.out(2.5)" }}, {CT_A+2.3:.2f});
'''
CSS = '''
      .it { position: absolute; left: 0; right: 0; text-align: center; }
      .ttl { display: inline-block; font-size: 44px; line-height: 1; padding: 8px 24px 4px; background: var(--lime); color: #000; transform: rotate(-3deg); box-shadow: 0 9px 0 #000; }
      .info { position: absolute; left: 99px; right: 99px; background: rgba(10,10,12,0.86); border: 5px solid #000; border-radius: 30px; box-shadow: 0 14px 0 #000; padding: 20px 18px 22px; text-align: center; }
      .info .pill { font-size: 27px; padding: 9px 18px; gap: 9px; border-width: 3px; box-shadow: 0 6px 0 rgba(0,0,0,0.85); }
      .info .pill svg { width: 30px; height: 30px; }
      .pl { display: flex; flex-direction: column; gap: 10px; align-items: center; }
      .pl.row { flex-direction: row; justify-content: center; flex-wrap: wrap; }
      .figs { display: flex; justify-content: space-around; }
      .fig svg { width: 207px; height: 396px; display: block; }
      .figlab { font-family: "Mont"; font-weight: 900; font-size: 24px; letter-spacing: 0.12em; color: #9aa; }
      .ctr { display: flex; align-items: center; gap: 22px; justify-content: center; text-align: left; }
      #ct_ic, #wt_ic { width: 200px; height: 158px; }
      .k { font-family: "Mont"; font-weight: 900; font-size: 28px; letter-spacing: 0.12em; color: var(--lime); }
      .big2 { font-family: "Anton"; font-size: 64px; line-height: 1; color: #fff; }
'''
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
      .pill {{ display: inline-flex; align-items: center; gap: 12px; padding: 12px 24px; border-radius: 999px; font-family: "Mont"; font-weight: 900;
               font-size: 30px; border: 4px solid #000; box-shadow: 0 8px 0 rgba(0,0,0,0.85); white-space: nowrap; }}
      .pill svg {{ width: 34px; height: 34px; flex: none; }}
      #hook {{ position: absolute; left: 0; right: 0; top: 240px; text-align: center; }}
      .hl {{ display: block; font-size: 75px; line-height: 0.95; -webkit-text-stroke: 6px #000; paint-order: stroke fill; text-shadow: 0 10px 0 #000; }}
      .sub {{ display: inline-block; margin-top: 16px; font-size: 40px; line-height: 1; padding: 7px 22px 3px; background: var(--pink); color: #fff; transform: rotate(-3deg); box-shadow: 0 10px 0 #000; }}
      .chip {{ display: inline-flex; align-items: center; gap: 10px; margin-bottom: 18px; font-family: "Mont"; font-weight: 900; font-size: 30px; padding: 8px 20px;
               border-radius: 999px; background: #000; color: var(--lime); border: 3px solid var(--lime); }}
      .chip svg {{ width: 34px; height: 34px; }}
{CSS}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
      <video class="clip bg" id="v0" src="assets/video/src.mp4" muted playsinline data-start="0" data-duration="{TOTAL}" data-media-start="0" data-track-index="1"></video>
      <audio id="orig" src="assets/orig.wav" data-start="0" data-duration="{TOTAL}" data-volume="1" data-track-index="2"></audio>

      <!-- HOOK: atas, bawah safe zone TikTok (top 240px) -->
      <div id="hook" class="clip" data-start="0" data-duration="{HK_B:.2f}" data-track-index="10">
        <div><span class="chip" id="hc">POV:</span></div>
        <span class="hl" id="h1" style="color:var(--lime)">10 MINIT SEHARI</span>
        <span class="hl" id="h1b">KONSISTEN</span>
        <span class="sub" id="h2">SAMPAI RAYA!</span>
      </div>

      {pill_html}
{INFO}
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      tl.fromTo("#hc", {{ y: -60, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.3, ease: "back.out(2)" }}, 0.05);
      tl.fromTo("#h1", {{ scale: 2.4, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.28, ease: "power4.out" }}, 0.30);
      tl.fromTo("#h1b", {{ scale: 2.4, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.28, ease: "power4.out" }}, 0.85);
      tl.fromTo("#h2", {{ scale: 0, rotation: -15 }}, {{ scale: 1, rotation: -3, duration: 0.3, ease: "back.out(2.4)" }}, 1.40);
      {pill_js}
{INFO_JS}
      window.__timelines["main"] = tl;
      tl.seek(0);
    </script>
  </body>
</html>
'''
# semua tulisan dikecilkan 10% (format C) + 10% lagi untuk Task 35 (permintaan pengguna) = x0.81
html = re.sub(r'(font-size: ?)(\d+)px', lambda m: f'{m.group(1)}{round(int(m.group(2)) * 0.81)}px', html)
# background semua tulisan opacity 50% (permintaan pengguna)
def _rgba(h, a=0.5):
    h = h.lstrip('#'); h = ''.join(c * 2 for c in h) if len(h) == 3 else h
    return f'rgba({int(h[0:2],16)},{int(h[2:4],16)},{int(h[4:6],16)},{a})'
html, n_pill = re.subn(r'(class="pill" id="[^"]+" style="background:)(#[0-9a-fA-F]{3,6})', lambda m: m.group(1) + _rgba(m.group(2)), html)
for sel, old, new in [('.sub', 'background: var(--pink)', 'background: rgba(255,46,126,0.5)'),
                      ('.chip', 'background: #000', 'background: rgba(0,0,0,0.5)'),
                      ('.ttl', 'background: var(--lime)', 'background: rgba(198,255,0,0.5)'),
                      ('.info', 'background: rgba(10,10,12,0.86)', 'background: rgba(10,10,12,0.5)'),
]:
    i = html.index('      ' + sel + ' {'); j = html.index('}', i)
    line = html[i:j]; assert old in line, (sel, line[:80])
    html = html[:i] + line.replace(old, new) + html[j:]
print('pills 50%:', n_pill)
sizes = [int(x) for x in re.findall(r'font-size: ?(\d+)px', html)]
assert max(sizes) <= 61, max(sizes)
b = html[html.index('<body>'):]
assert len(re.findall(r'<div\b', b)) == b.count('</div>')
ids = re.findall(r'\bid="([^"]+)"', b); dup = {i for i in ids if ids.count(i) > 1}; assert not dup, dup
open(OUT, 'w').write(html)
print('pills', len(P), 'infographics 3, max font', max(sizes))
