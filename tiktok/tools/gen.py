#!/usr/bin/env python3
"""Render Seera HR series videos: HTML beats -> PNG frames -> mp4 per beat -> concat + SFX."""
import os, sys, json, subprocess, wave
import numpy as np
from pathlib import Path
from playwright.sync_api import sync_playwright

HERE = Path(__file__).parent
OUT = Path(os.environ.get("OUT_DIR", HERE / "out")); OUT.mkdir(parents=True, exist_ok=True)
FONT = os.environ.get("CAIRO_FONT", "")
SR = 44100
POP_FRAMES = 6  # animated entrance frames per beat

import base64, re
font_face = (f"@font-face{{font-family:'Cairo';src:url(data:font/ttf;base64,{base64.b64encode(open(FONT,'rb').read()).decode()}) format('truetype');font-weight:200 1000;}}" if FONT else "")

CSS = font_face + """
:root{--aub:#3d3348;--aub2:#241e2c;--ch:#c8a96a;--ch2:#e6cf9c;--cream:#faf7f1;--ink:#2a2433;}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden}
body{font-family:'Cairo','DejaVu Sans',sans-serif;direction:rtl;color:#fff;
 background:radial-gradient(900px 700px at 80% 12%,#57486a 0%,transparent 70%),
            radial-gradient(800px 800px at 10% 90%,#4a3d58 0%,transparent 70%),
            linear-gradient(180deg,var(--aub) 0%,var(--aub2) 100%);}
.stage{position:absolute;inset:0;padding:260px 90px 460px 130px;display:flex;flex-direction:column;align-items:center;justify-content:center}
.badge{position:absolute;top:150px;right:90px;left:130px;display:flex;justify-content:center}
.badge span{font-size:34px;font-weight:700;color:var(--ch);border:2px solid rgba(200,169,106,.55);
 padding:8px 30px;border-radius:60px;background:rgba(0,0,0,.18)}
.pop{transform:scale(calc(.86 + .14*var(--p)));opacity:calc(.2 + .8*var(--p))}
.slide{transform:translateY(calc((1 - var(--p))*60px));opacity:var(--p)}
.h1{font-size:112px;font-weight:900;line-height:1.25;text-align:center}
.h2{font-size:82px;font-weight:800;line-height:1.3;text-align:center}
.h3{font-size:56px;font-weight:700;line-height:1.45;text-align:center}
.gold{color:var(--ch2)} .dim{opacity:.55} .ink{color:var(--ink)}
.card{width:100%;background:var(--cream);color:var(--ink);border-radius:44px;padding:50px 56px;
 box-shadow:0 30px 80px rgba(0,0,0,.35)}
.card.gold{background:linear-gradient(135deg,#d9bd84,#c8a96a);color:var(--ink)}
.card.ghost{background:rgba(255,255,255,.08);color:#fff;box-shadow:none;border:2px dashed rgba(255,255,255,.25)}
.lab{font-size:42px;font-weight:800;margin-bottom:14px}
.txt{font-size:64px;font-weight:800;line-height:1.4}
.note{position:absolute;bottom:420px;right:90px;left:130px;text-align:center;font-size:30px;color:rgba(255,255,255,.6)}
.src{position:absolute;bottom:400px;right:90px;left:130px;text-align:center;font-size:28px;color:rgba(255,255,255,.65);line-height:1.5}
.chip{display:inline-block;background:rgba(200,169,106,.18);color:var(--ch2);border:2px solid rgba(200,169,106,.5);
 font-size:44px;font-weight:700;padding:12px 30px;border-radius:24px;margin:10px}
.bubble{background:#fff;color:var(--ink);border-radius:44px 44px 44px 10px;padding:44px 54px;font-size:62px;font-weight:800;
 align-self:flex-start;box-shadow:0 20px 60px rgba(0,0,0,.3);max-width:100%}
.who{font-size:36px;font-weight:700;color:var(--ch2);align-self:flex-start;margin:0 10px 16px 0}
.month{font-size:64px;font-weight:900;color:var(--ch2)}
.bar{width:100%;height:16px;border-radius:10px;background:rgba(255,255,255,.12);overflow:hidden;margin-top:40px}
.bar i{display:block;height:100%;background:var(--ch);border-radius:10px}
.end .h2{font-size:64px}
.cta{margin-top:50px;background:var(--ch);color:var(--ink);font-size:58px;font-weight:900;padding:26px 60px;border-radius:80px}
.next{width:100%;margin-top:60px;border:3px solid var(--ch);border-radius:40px;padding:36px 44px;text-align:center}
.next .lab{color:var(--ch2);font-size:38px}
.next .txt{font-size:54px;color:#fff}
.price{margin-top:44px;font-size:38px;color:rgba(255,255,255,.8);text-align:center;line-height:1.5}
.kbd{width:100%;height:260px;border-radius:36px;background:rgba(0,0,0,.25);margin-top:60px;display:grid;
 grid-template-columns:repeat(10,1fr);gap:12px;padding:26px}
.kbd b{background:rgba(255,255,255,.12);border-radius:12px}
.kbd b.on{background:var(--ch)}
.doc{width:420px;height:540px;background:var(--cream);border-radius:26px;padding:50px 46px;box-shadow:0 30px 80px rgba(0,0,0,.4)}
.doc i{display:block;height:22px;border-radius:12px;background:#d9d2c6;margin-bottom:26px}
.doc i.t{background:var(--aub);width:60%;height:34px}
.promise{position:absolute;top:244px;right:90px;left:130px;display:flex;justify-content:center}
.promise span{font-size:30px;font-weight:700;color:var(--ink);background:var(--ch);padding:6px 26px;border-radius:40px}
.codebox{width:100%;margin-top:44px;background:var(--cream);color:var(--ink);border-radius:36px;padding:26px 40px;text-align:center;border:4px dashed var(--ch)}
.codebox .lab{font-size:36px;font-weight:800;color:#8a6d33}
.codebox .code{font-size:96px;font-weight:900;letter-spacing:4px;line-height:1.2}
.codebox .lab2{font-size:32px;font-weight:700;line-height:1.5}
.count{font-size:150px;font-weight:900;color:var(--ch2);line-height:1}
"""

def page(body, badge, promise=None):
    b = f'<div class="badge"><span>{badge}</span></div>' if badge else ""
    if promise:  # small pinned line under the badge, e.g. "كود خصم 20% في آخر المقطع"
        b += f'<div class="promise"><span>{promise}</span></div>'
    body = re.sub(r'<div style="height:\d+px"></div>', '<div style="height:50px"></div>', body)
    return f"<!doctype html><html lang='ar'><head><meta charset='utf-8'><style>{CSS}</style></head><body>{b}{body}</body></html>"

def end_card(next_title, ep, total=None, code=None, valid=None, pct=20):
    nxt = (f'<div class="next slide"><div class="lab">الحلقة الجاية</div><div class="txt">{next_title}</div></div>'
           if next_title else "")
    return f'''<div class="stage end">
      <div class="h2 pop">تابع <span class="gold" style="unicode-bidi:isolate;direction:ltr;display:inline-block">@seera.hr</span></div>
      <div class="h3 dim pop" style="margin-top:10px">سلسلة يوميات دوّار وظيفة<br>الحلقة {ep}{(' من ' + str(total)) if total else ''}</div>
      {nxt}
      {code_box(code, valid, pct) if code else '<div class="price">سيرة ذاتية متوافقة مع ATS · عربي أو إنجليزي<br><b class="gold">49 ريال</b> · الرابط في البايو</div>'}
    </div>'''

def code_box(code, valid=None, pct=20):
    """Weekly discount code revealed only on the end card (rewards watching to the end)."""
    v = f'<br>صالح لين {valid}' if valid else ""
    return f'''<div class="codebox pop"><div class="lab">كملت للآخر؟ هذي لك</div>
      <div class="code" style="unicode-bidi:isolate;direction:ltr">{code}</div>
      <div class="lab2">خصم {pct}% على سيرتك · اكتبه في رابط البايو{v}</div></div>'''

# ---------------- SFX ----------------
def env(n, a=0.005, d=None):
    t = np.arange(n) / SR
    e = np.minimum(1, t / a)
    if d: e *= np.exp(-t / d)
    return e

def sfx(kind):
    rng = np.random.default_rng(7)
    if kind == "whoosh":
        n = int(.35 * SR); t = np.arange(n) / SR
        noise = rng.standard_normal(n)
        # crude sweep: moving average with shrinking window -> rising brightness
        out = np.zeros(n); acc = 0
        cutoff = np.linspace(.02, .35, n)
        for i in range(n):
            acc += cutoff[i] * (noise[i] - acc); out[i] = acc
        e = np.sin(np.pi * t / t[-1]) ** 2
        return out * e * 2.2
    if kind == "pop":
        n = int(.12 * SR); t = np.arange(n) / SR
        f = 900 * np.exp(-t * 18) + 300
        return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, .002, .03) * .6
    if kind == "ding":
        n = int(.9 * SR); t = np.arange(n) / SR
        s = np.sin(2*np.pi*1318*t) + .4*np.sin(2*np.pi*2636*t) + .2*np.sin(2*np.pi*1976*t)
        return s * env(n, .003, .25) * .35
    if kind == "type":
        n = int(.9 * SR); out = np.zeros(n)
        for k in range(9):
            st = int((k * .1 + rng.uniform(0, .03)) * SR); m = int(.025 * SR)
            out[st:st+m] += rng.standard_normal(m) * env(m, .0005, .004) * .5
        return out
    if kind == "tick":
        n = int(.06 * SR); t = np.arange(n) / SR
        return np.sin(2*np.pi*2200*t) * env(n, .0005, .008) * .45
    if kind == "buzz":
        n = int(.45 * SR); t = np.arange(n) / SR
        return np.sign(np.sin(2*np.pi*140*t)) * env(n, .005, .15) * .12
    raise ValueError(kind)

def write_audio(events, total, path):
    buf = np.zeros(int(total * SR) + SR)
    for t, kind in events:
        s = sfx(kind); i = int(t * SR); buf[i:i+len(s)] += s
    buf = buf[:int(total * SR)]
    buf = np.clip(buf * .8, -1, 1)
    pcm = (buf * 32767).astype(np.int16)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())

# ---------------- render ----------------
def render(video):
    name = video["name"]; vd = OUT / name; vd.mkdir(exist_ok=True)
    beats = video["beats"]; badge = video["badge"]
    clips = []; events = []; t = 0.0
    with sync_playwright() as p:
        br = p.chromium.launch(); pg = br.new_page(viewport={"width":1080,"height":1920})
        for bi, b in enumerate(beats):
            html = page(b["html"], badge, b.get("promise", video.get("promise")))  # a beat can set "promise": None (e.g. end card)
            fdir = vd / f"b{bi:02d}"; fdir.mkdir(exist_ok=True)
            pg.set_content(html); pg.wait_for_timeout(150)
            nf = POP_FRAMES if b.get("anim", True) else 1
            for k in range(nf):
                prog = 1.0 if nf == 1 else 1 - (1 - (k + 1) / nf) ** 3
                pg.evaluate(f"document.documentElement.style.setProperty('--p','{prog:.3f}')")
                pg.screenshot(path=str(fdir / f"f{k}.png"))
            # final frame
            pg.evaluate("document.documentElement.style.setProperty('--p','1')")
            pg.screenshot(path=str(fdir / f"f{nf}.png"))
            dur = b["dur"]
            tmp = vd / f"b{bi:02d}.tmp.mp4"; fin = vd / f"b{bi:02d}.mp4"
            hold = dur - (nf + 1) / 30
            cmd = ["ffmpeg","-v","error","-y","-framerate","30","-i",str(fdir/"f%d.png"),
                   "-vf",f"tpad=stop_mode=clone:stop_duration={hold:.3f},format=yuv420p",
                   "-t",f"{dur:.3f}","-c:v","libx264","-crf","18","-preset","veryfast","-pix_fmt","yuv420p","-r","30",str(tmp)]
            subprocess.run(cmd, check=True); tmp.rename(fin); clips.append(fin)
            for off, kind in b.get("sfx", []):
                events.append((t + off, kind))
            t += dur
        br.close()
    lst = vd / "list.txt"; lst.write_text("".join(f"file '{c}'\n" for c in clips))
    silent = vd / "silent.mp4"
    subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",str(lst),"-c","copy",str(silent)], check=True)
    wav = vd / "sfx.wav"; write_audio(events, t, wav)
    final = OUT / f"{name}.mp4"; tmp = OUT / f"{name}.tmp.mp4"
    subprocess.run(["ffmpeg","-v","error","-y","-i",str(silent),"-i",str(wav),"-map","0:v","-map","1:a",
                    "-c:v","copy","-c:a","aac","-b:a","128k","-ar","44100","-shortest","-movflags","+faststart",str(tmp)], check=True)
    tmp.rename(final)
    print(name, f"{t:.1f}s", final)

if __name__ == "__main__":
    import importlib.util
    # usage: CAIRO_FONT=/path/Cairo.ttf python3 -I gen.py path/to/script.py [video-name ...]
    sys.path.insert(0, str(HERE))
    spec = importlib.util.spec_from_file_location("vids", sys.argv[1]); mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod); VIDEOS = mod.VIDEOS
    only = sys.argv[2:]
    for v in VIDEOS:
        if not only or v["name"] in only:
            render(v)
