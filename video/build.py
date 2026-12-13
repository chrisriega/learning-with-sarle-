"""Build the explainer video.
  python build.py html            -> writes html/sNN.html (preview, uses fake timings)
  python build.py stills          -> one screenshot per scene with everything visible (check layout)
  python build.py render          -> frames + final MP4 (needs audio/sNN.mp3)
"""
import json, os, re, subprocess, sys
from scenes import SCENES

HERE = os.path.dirname(os.path.abspath(__file__))
LEAD, TAIL, FADE, ANIM, FPS = 0.6, 0.9, 0.35, 0.45, 15

def shown(t):  return re.sub(r'\{([^|}]*)\|([^}]*)\}', r'\1', t)
def spoken(t): return re.sub(r'\{([^|}]*)\|([^}]*)\}', r'\2', t)
def narration(s): return " ".join(spoken(b) for b in s["beats"])

def sentences(text):
    parts = re.split(r'(?<=[.!?:])\s+(?=[A-Z"¿])', text)
    out = []
    for p in parts:  # merge very short pieces into the previous one
        if out and len(p) < 40: out[-1] += " " + p
        else: out.append(p)
    return out

def timeline(s, dur):
    """beat start times and subtitle chunks [(start, text)] for a scene with audio length dur."""
    texts = [spoken(b) for b in s["beats"]]
    total = sum(len(t) for t in texts)
    beats, subs, acc = [], [], 0
    for b, t in zip(s["beats"], texts):
        start = LEAD + dur * acc / total
        beats.append(start)
        sh = sentences(shown(b)); sp_len = len(t); sacc = 0
        for chunk in sh:
            subs.append((LEAD + dur * (acc + sp_len * sacc / max(1, len(shown(b)))) / total, chunk))
            sacc += len(chunk) + 1
        acc += len(t)
    return beats, subs

def page(i, s):
    n = len(SCENES)
    prog = "".join(f'<i class="{"on" if k <= i else ""}"></i>' for k in range(1, n))
    terms = s["terms"]
    side = ""
    if terms:
        side = '<div class="side"><div class="side-h">New words</div>' + "".join(
            f'<div class="term" data-b="{b}"><b>{w}</b><span>{m}</span></div>' for b, w, m in terms) + "</div>"
    if s["id"] == "s00":
        body = s["html"]
    else:
        body = (f'<div class="top"><div class="chapter">{s["chapter"]}</div><div class="prog">{prog}</div></div>'
                f'<h2 class="title">{s["title"]}</h2>'
                f'<div class="main{" full" if not terms else ""}">{s["html"]}</div>{side}')
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><link rel="stylesheet" href="../style.css"></head>
<body><div id="root">{body}</div><div class="subs"><div id="sub"></div></div>
<script>
const ANIM={ANIM}, FADE={FADE};
function ease(x){{x=Math.max(0,Math.min(1,x));return 1-Math.pow(1-x,3);}}
window.setT=function(t,beats,subs,total){{
  document.querySelectorAll('[data-b]').forEach(el=>{{
    const p=ease((t-beats[+el.dataset.b])/ANIM);
    el.style.opacity=p; if(!(el instanceof SVGElement)) el.style.transform=`translateY(${{(1-p)*18}}px)`;
  }});
  document.querySelectorAll('[data-hl]').forEach(el=>{{
    const b=+el.dataset.hl, nxt=beats[b+1]??1e9; el.classList.toggle('hl', t>=beats[b] && t<nxt);
  }});
  let cur=''; for(const [st,tx] of subs) if(t>=st) cur=tx;
  document.getElementById('sub').textContent=cur;
  const f=Math.min(ease(t/FADE), ease((total-t)/0.3));
  document.getElementById('root').style.opacity=f; document.querySelector('.subs').style.opacity=f;
}};
</script></body></html>"""

def write_html():
    os.makedirs(os.path.join(HERE, "html"), exist_ok=True)
    for i, s in enumerate(SCENES):
        open(os.path.join(HERE, "html", s["id"] + ".html"), "w").write(page(i, s))

def duration(path):
    out = subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                   "-of", "csv=p=0", path]).decode().strip()
    return float(out)

def node(jobs):
    p = os.path.join(HERE, "jobs.json"); json.dump(jobs, open(p, "w"))
    env = dict(os.environ, NODE_PATH="/opt/node22/lib/node_modules")
    subprocess.run(["node", os.path.join(HERE, "render.js"), p], check=True, env=env)

def stills():
    write_html()
    os.makedirs(os.path.join(HERE, "stills"), exist_ok=True)
    jobs = []
    for s in SCENES:
        if len(sys.argv) > 2 and s["id"] not in sys.argv[2:]: continue
        last = shown(s["beats"][-1])
        jobs.append({"html": os.path.join(HERE, "html", s["id"] + ".html"), "beats": [0] * len(s["beats"]),
                     "subs": [[0, sentences(last)[0]]], "total": 100,
                     "frames": [[5, os.path.join(HERE, "stills", s["id"] + ".png")]]})
    node(jobs)

def render():
    write_html()
    from playwright.sync_api import sync_playwright
    fdir = os.path.join(HERE, "frames"); os.makedirs(fdir, exist_ok=True)
    adir = os.path.join(HERE, "audio")
    concat, wavs = [], []
    with sync_playwright() as p:
        br = p.chromium.launch(); pg = br.new_page(viewport={"width": 1920, "height": 1080})
        for s in SCENES:
            mp3 = os.path.join(adir, s["id"] + ".mp3")
            dur = duration(mp3)
            total = LEAD + dur + TAIL
            beats, subs = timeline(s, dur)
            # padded audio
            wav = os.path.join(adir, s["id"] + ".wav")
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", mp3, "-af",
                            f"adelay={int(LEAD*1000)}:all=1,apad=whole_dur={total}", "-ar", "48000", "-ac", "2", wav], check=True)
            wavs.append(wav)
            # sample times: animate after each event, hold otherwise
            events = [0.0] + beats + [st for st, _ in subs] + [total - 0.3]
            ts = set()
            for e in events:
                k = 0
                while k / FPS <= ANIM + 1e-6:
                    t = e + k / FPS
                    if t < total: ts.add(round(t, 4))
                    k += 1
            ts = sorted(ts)
            pg.goto("file://" + os.path.join(HERE, "html", s["id"] + ".html")); pg.wait_for_timeout(200)
            for j, t in enumerate(ts):
                pg.evaluate("([t,b,s,tot])=>setT(t,b,s,tot)", [t, beats, subs, total])
                fn = os.path.join(fdir, f"{s['id']}_{j:04d}.jpg")
                pg.screenshot(path=fn, type="jpeg", quality=92)
                nxt = ts[j + 1] if j + 1 < len(ts) else total
                concat.append(f"file '{fn}'\nduration {nxt - t:.4f}")
            print(s["id"], f"{total:.1f}s", len(ts), "frames", flush=True)
        br.close()
    concat.append(f"file '{fn}'")  # concat demuxer quirk: repeat last file
    open(os.path.join(HERE, "frames.txt"), "w").write("\n".join(concat))
    open(os.path.join(HERE, "audio.txt"), "w").write("\n".join(f"file '{w}'" for w in wavs))
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", "audio.txt",
                    "-c:a", "pcm_s16le", "narration.wav"], check=True, cwd=HERE)
    out = os.path.join(HERE, "how-i-built-my-ai-english-tutor.mp4")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", "frames.txt",
                    "-i", "narration.wav", "-vf", "fps=30,format=yuv420p", "-c:v", "libx264", "-preset", "medium",
                    "-crf", "20", "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", out],
                   check=True, cwd=HERE)
    print("wrote", out, duration(out))

if __name__ == "__main__":
    {"html": write_html, "stills": stills, "render": render,
     "narration": lambda: [print(s["id"], "|", narration(s)) for s in SCENES]}[sys.argv[1]]()
