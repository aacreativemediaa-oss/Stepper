"""Task 35: Format C — hook + infografik (VS kardio, otot, counter, harga) + pills sahaja. Tiada SFX/motion graphics lain.
Video & audio asal tidak diubah. Derived from gen32 (saiz tulisan Format C terkini, kad counter ikut lebar isi)."""
import re
S = '/tmp/claude-0/-home-user-Stepper/b8f74fb8-acd7-52a4-8d66-0e297ed9c05d/scratchpad'
g25 = open(S + '/gen25.py').read()
exec(g25[:g25.index('# pills:')])                      # ico(), constants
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
         'hams': '<ellipse cx="80" cy="298" rx="14" ry="32"/><ellipse cx="121" cy="298" rx="14" ry="32"/>'}
def fig(label, parts, color, fid):
    return (f'<div class="fig"><svg viewBox="0 0 200 420">{BASE}<g id="{fid}" fill="{color}" stroke="#000" stroke-width="3">'
            + ''.join(PARTS[p] for p in parts) + f'</g></svg><div class="figlab">{label}</div></div>')
def pill(pid, ic, txt, st, extra=''):
    bg, fg = COL[st]
    return f'<span class="pill" id="{pid}" style="background:{bg};color:{fg}{extra}">{ico(ic)}{txt}</span>'

OUT = S + '/hf/task35/index.html'
TOTAL = 46.15
# ---- pills only on scenes without an infographic
P = [
    ('p_db',     21.90, 26.20, 'up',    'ADD-ON DUMBBELL, LAGI POWER!', 'yellow', 480),
    ('p_lencun', 24.68, 26.20, 'fire',  'SEKEJAP JE, DAH LENCUN!', 'pink', 552),
    ('p_tv',     26.32, 30.10, 'tv',    'BOLEH BUAT DEPAN TV JE', 'white', 480),
    ('p_ruang',  28.62, 30.10, 'home',  'TAK PERLU RUANG BESAR', 'lime', 552),
    ('p_fit',    36.96, 42.24, 'up',    'NAK FIT SEBELUM RAYA?', 'white', 480),
    ('p_sampai', 42.28, TOTAL, 'tv',    'SAMPAI JE, TERUS WORKOUT DEPAN TV!', 'white', 480),
    ('p_bag',    40.30, TOTAL, 'bag',   'TEKAN BEG KUNING & CHECKOUT!', 'yellow', 552),
]
pill_html = '\n      '.join(f'<div class="pw clip" id="w_{pid}" data-start="{a:.2f}" data-duration="{b-a:.2f}" data-track-index="11" style="top:{top}px">{pill(pid, ic, t, st)}</div>'
                           for pid, a, b, ic, t, st, top in P)
pill_js = '\n      '.join(f'tl.fromTo("#{pid}", {{ scale: 0, rotation: -6 }}, {{ scale: 1, rotation: 0, duration: 0.32, ease: "back.out(2.4)" }}, {a+0.02:.2f});'
                         for pid, a, b, ic, t, st, top in P)

# ---- infographics (90% scale, max 75px)
VS_A, VS_B = 6.84, 16.60
MU_A, MU_B = 16.70, 21.86
CT_A, CT_B = 30.20, 34.50
PR_A, PR_B = 34.54, 36.92
INFO = f'''
      <!-- INFOGRAFIK 1: kardio VS stepper -->
      <div class="it clip" id="i_vs_t" data-start="{VS_A:.2f}" data-duration="{VS_B-VS_A:.2f}" data-track-index="12" style="top:300px"><span class="ttl" id="vs_t">KARDIO VS STEPPER</span></div>
      <div class="info clip" id="i_vs" data-start="{VS_A+0.15:.2f}" data-duration="{VS_B-VS_A-0.15:.2f}" data-track-index="13" style="top:400px">
        <div class="cols">
          <div class="col" id="vs_l"><h3>KARDIO</h3>{WALKER.replace('class="ic" id="walker"','class="ic" id="walker"')}
            <div class="pl">{pill('vs_l1','check','BINA STAMINA','white')}<div class="cap">JOGGING</div></div></div>
          <div class="vsb" id="vs_b">VS</div>
          <div class="col" id="vs_r"><h3 style="color:#c6ff00">STEPPER</h3>{STEPI}
            <div class="pl">{pill('vs_r1','fire','TRIM LENGAN &amp; PEHA','pink')}{pill('vs_r2','check','RESISTANCE','lime')}</div></div>
        </div>
      </div>

      <!-- INFOGRAFIK 2: rajah otot -->
      <div class="it clip" id="i_mu_t" data-start="{MU_A:.2f}" data-duration="{MU_B-MU_A:.2f}" data-track-index="12" style="top:300px"><span class="ttl" id="mu_t">OTOT YANG BEKERJA</span></div>
      <div class="info clip" id="i_mu" data-start="{MU_A+0.15:.2f}" data-duration="{MU_B-MU_A-0.15:.2f}" data-track-index="13" style="top:400px">
        <div class="figs">{fig('DEPAN', ['shoulders', 'arms', 'core', 'quads'], '#ff2e7e', 'mf')}{fig('BELAKANG', ['arms', 'glutes', 'hams'], '#c6ff00', 'mb')}</div>
        <div class="pl row">{pill('mu1','check','LENGAN','lime')}{pill('mu2','check','PERUT','lime')}{pill('mu3','check','PEHA','lime')}</div>
        <div class="pl row" style="margin-top:12px">{pill('mu4','body','BEKERJA SERENTAK','pink')}</div>
      </div>

      <!-- INFOGRAFIK 3: digital counter -->
      <div class="info clip" id="i_ct" data-start="{CT_A:.2f}" data-duration="{CT_B-CT_A:.2f}" data-track-index="13" style="top:330px;left:0;right:0;margin:0 auto;width:fit-content;padding:20px 30px 22px">
        <div class="ctr">
          <svg id="ct_ic" viewBox="0 0 190 150"><rect x="10" y="10" width="170" height="130" rx="26" fill="#ff3b30" stroke="#000" stroke-width="8"/><rect x="36" y="32" width="118" height="66" rx="8" fill="#c8e6a0" stroke="#000" stroke-width="6"/>
            <text x="95" y="80" text-anchor="middle" font-family="Anton" font-size="34" fill="#1a3300" id="ct_n">STEPS</text><circle cx="60" cy="118" r="8" fill="#000"/><circle cx="130" cy="118" r="8" fill="#000"/></svg>
          <div><div class="k">ADA SEKALI</div><div class="big2">DIGITAL COUNTER</div></div>
        </div>
        <div class="pl row" style="margin-top:16px">{pill('ct1','check','JUMLAH STEPS','lime')}{pill('ct2','fire','KALORI BURN','pink')}</div>
      </div>

      <!-- INFOGRAFIK 4: tag harga -->
      <div class="it clip" id="i_pr" data-start="{PR_A:.2f}" data-duration="{PR_B-PR_A:.2f}" data-track-index="13" style="top:360px">
        <div class="tag" id="pr_tag"><div class="s">HARGA TENGAH</div><div class="m">MURAH!</div></div>
        <div><span class="stamp" id="pr_rugi">RUGI TAK GRAB!</span></div>
      </div>
'''
INFO_JS = f'''
      // vs
      tl.fromTo("#vs_t", {{ scale: 0, rotation: -12 }}, {{ scale: 1, rotation: -3, duration: 0.3, ease: "back.out(2.2)" }}, {VS_A+0.02:.2f});
      tl.fromTo("#i_vs", {{ y: 300, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.35, ease: "power3.out" }}, {VS_A+0.15:.2f});
      tl.fromTo("#vs_l1", {{ scale: 0 }}, {{ scale: 1, duration: 0.3, ease: "back.out(2.5)" }}, 7.58);
      tl.fromTo("#vs_b", {{ scale: 0, rotation: -180 }}, {{ scale: 1, rotation: 0, duration: 0.35, ease: "back.out(2.5)" }}, {VS_A+0.5:.2f});
      tl.fromTo("#vs_r", {{ opacity: 0.25 }}, {{ opacity: 1, duration: 0.3 }}, {VS_A+0.3:.2f});
      tl.fromTo("#vs_r", {{ scale: 1 }}, {{ scale: 1.06, duration: 0.2, yoyo: true, repeat: 1, ease: "sine.inOut", immediateRender: false }}, 9.08);
      tl.fromTo("#vs_r1", {{ scale: 0 }}, {{ scale: 1, duration: 0.3, ease: "back.out(2.5)" }}, 11.02);
      tl.fromTo("#vs_r2", {{ scale: 0 }}, {{ scale: 1, duration: 0.3, ease: "back.out(2.5)" }}, 13.16);
      tl.to("#wlegA", {{ rotation: 18, transformOrigin: "108px 124px", duration: 0.3, yoyo: true, repeat: 31, ease: "sine.inOut" }}, {VS_A+0.4:.2f});
      tl.to("#wlegB", {{ rotation: -18, transformOrigin: "108px 124px", duration: 0.3, yoyo: true, repeat: 31, ease: "sine.inOut" }}, {VS_A+0.4:.2f});
      tl.to("#pedL", {{ y: 24, duration: 0.3, yoyo: true, repeat: 31, ease: "sine.inOut" }}, {VS_A+0.4:.2f});
      tl.fromTo("#pedR", {{ y: 24 }}, {{ y: 0, duration: 0.3, yoyo: true, repeat: 31, ease: "sine.inOut" }}, {VS_A+0.4:.2f});
      // otot
      tl.fromTo("#mu_t", {{ scale: 0, rotation: -12 }}, {{ scale: 1, rotation: -3, duration: 0.3, ease: "back.out(2.2)" }}, {MU_A+0.02:.2f});
      tl.fromTo("#i_mu", {{ y: 300, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.35, ease: "power3.out" }}, {MU_A+0.15:.2f});
      tl.fromTo("#mf > *", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.2, stagger: 0.15 }}, 17.00);
      tl.fromTo("#mb > *", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.2, stagger: 0.15 }}, 17.40);
      tl.fromTo("#mu1", {{ scale: 0 }}, {{ scale: 1, duration: 0.3, ease: "back.out(2.5)" }}, 17.44);
      tl.fromTo("#mu2", {{ scale: 0 }}, {{ scale: 1, duration: 0.3, ease: "back.out(2.5)" }}, 17.98);
      tl.fromTo("#mu3", {{ scale: 0 }}, {{ scale: 1, duration: 0.3, ease: "back.out(2.5)" }}, 19.04);
      tl.to(["#mf", "#mb"], {{ opacity: 0.55, duration: 0.3, yoyo: true, repeat: 5, ease: "sine.inOut" }}, 19.40);
      tl.fromTo("#mu4", {{ scale: 0 }}, {{ scale: 1, duration: 0.3, ease: "back.out(2.5)" }}, 20.92);
      // counter
      tl.fromTo("#i_ct", {{ y: 300, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.35, ease: "power3.out" }}, {CT_A+0.05:.2f});
      tl.fromTo("#ct_ic", {{ scale: 0, rotation: -20 }}, {{ scale: 1, rotation: 0, duration: 0.35, ease: "back.out(2.2)" }}, {CT_A+0.3:.2f});
      tl.fromTo("#ct1", {{ scale: 0 }}, {{ scale: 1, duration: 0.3, ease: "back.out(2.5)" }}, 32.26);
      tl.fromTo("#ct2", {{ scale: 0 }}, {{ scale: 1, duration: 0.3, ease: "back.out(2.5)" }}, 33.32);
      // harga
      tl.fromTo("#pr_tag", {{ y: -400 }}, {{ y: 0, duration: 0.35, ease: "power3.out" }}, {PR_A+0.02:.2f});
      tl.fromTo("#pr_tag", {{ rotation: 12 }}, {{ rotation: 0, duration: 0.8, ease: "elastic.out(1.2,0.25)", immediateRender: false }}, {PR_A+0.35:.2f});
      tl.fromTo("#pr_rugi", {{ scale: 2.6, opacity: 0, rotation: -20 }}, {{ scale: 1, opacity: 1, rotation: -6, duration: 0.22, ease: "power4.in" }}, 35.80);
'''
CSS = '''
      .it { position: absolute; left: 0; right: 0; text-align: center; }
      .ttl { display: inline-block; font-size: 44px; line-height: 1; padding: 8px 24px 4px; background: var(--lime); color: #000; transform: rotate(-3deg); box-shadow: 0 9px 0 #000; }
      .info { position: absolute; left: 99px; right: 99px; background: rgba(10,10,12,0.86); border: 5px solid #000; border-radius: 30px; box-shadow: 0 14px 0 #000; padding: 20px 18px 22px; text-align: center; }
      .info .pill { font-size: 27px; padding: 9px 18px; gap: 9px; border-width: 3px; box-shadow: 0 6px 0 rgba(0,0,0,0.85); }
      .info .pill svg { width: 30px; height: 30px; }
      .cols { display: flex; gap: 12px; align-items: flex-start; }
      .col { flex: 1; }
      .col h3 { font-family: "Anton"; font-weight: 400; font-size: 50px; line-height: 1; margin-bottom: 8px; color: #fff; }
      .col .ic { width: 200px; height: 200px; display: block; margin: 0 auto 10px; }
      .pl { display: flex; flex-direction: column; gap: 10px; align-items: center; }
      .pl.row { flex-direction: row; justify-content: center; flex-wrap: wrap; }
      .vsb { align-self: center; flex: none; width: 86px; height: 86px; border-radius: 50%; background: var(--red); border: 5px solid #000; box-shadow: 0 7px 0 #000;
             display: flex; align-items: center; justify-content: center; font-family: "Anton"; font-size: 44px; color: #fff; }
      .figs { display: flex; justify-content: space-around; }
      .fig svg { width: 230px; height: 440px; display: block; }
      .figlab { font-family: "Mont"; font-weight: 900; font-size: 24px; letter-spacing: 0.12em; color: #9aa; }
      .ctr { display: flex; align-items: center; gap: 22px; justify-content: center; text-align: left; }
      #ct_ic { width: 200px; height: 158px; }
      .k { font-family: "Mont"; font-weight: 900; font-size: 28px; letter-spacing: 0.12em; color: var(--lime); }
      .big2 { font-family: "Anton"; font-size: 64px; line-height: 1; color: #fff; }
      .tag { display: inline-block; padding: 22px 50px 14px; background: var(--yellow); color: #000; border: 6px solid #000; border-radius: 26px; box-shadow: 0 14px 0 #000; transform-origin: 50% -40px; }
      .tag .s { font-family: "Mont"; font-weight: 900; font-size: 32px; letter-spacing: 0.1em; }
      .tag .m { font-family: "Anton"; font-size: 75px; line-height: 1; }
      .cap { font-family: "Mont"; font-weight: 900; font-size: 22px; letter-spacing: 0.06em; color: #9aa; margin-top: 4px; }
      .stamp { display: inline-block; margin-top: 30px; font-family: "Anton"; font-size: 54px; color: #fff; background: var(--red); padding: 4px 28px 0; border: 5px solid #000; box-shadow: 0 10px 0 #000; transform: rotate(-6deg); }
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
      #hook {{ position: absolute; left: 0; right: 0; top: 0; bottom: 0; display: flex; flex-direction: column; justify-content: center; align-items: center; text-align: center; }}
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

      <!-- HOOK: headline 75px, sub-headline 40px -->
      <div id="hook" class="clip" data-start="0" data-duration="6.80" data-track-index="10">
        <div><span class="chip" id="hc">KORANG PERASAN TAK?</span></div>
        <span class="hl" id="h1" style="color:var(--lime)">DAH JOGGING SETIAP HARI</span>
        <span class="hl" id="h1b">TAPI BADAN TAK TURUN?</span>
        <span class="sub" id="h2">SEBAB FOKUS KARDIO JE!</span>
      </div>

      {pill_html}
{INFO}
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      tl.fromTo("#hc", {{ y: -60, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.3, ease: "back.out(2)" }}, 0.05);
      tl.fromTo("#h1", {{ scale: 2.4, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.28, ease: "power4.out" }}, 0.70);
      tl.fromTo("#h1b", {{ scale: 2.4, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.28, ease: "power4.out" }}, 1.74);
      tl.to("#root", {{ keyframes: {{ x: [0, -12, 10, -6, 0] }}, duration: 0.22 }}, 2.58);
      tl.fromTo("#h2", {{ scale: 0, rotation: -15 }}, {{ scale: 1, rotation: -3, duration: 0.3, ease: "back.out(2.4)" }}, 4.36);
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
                      ('.vsb', 'background: var(--red)', 'background: rgba(255,59,48,0.5)'),
                      ('.tag', 'background: var(--yellow)', 'background: rgba(255,212,0,0.5)'),
                      ('.stamp', 'background: var(--red)', 'background: rgba(255,59,48,0.5)')]:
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
print('pills', len(P), 'infographics 4, max font', max(sizes))
