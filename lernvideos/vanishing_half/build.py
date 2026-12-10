# Baut das Lernvideo: Piper-Stimme pro Folie, Folien per Playwright, ffmpeg-Zusammenschnitt
import json, os, re, subprocess, sys, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from slides import S
from scenes import SC
W = sys.argv[1]  # Arbeitsordner
MODEL = sys.argv[2]
OUT = sys.argv[3]
os.makedirs(W, exist_ok=True)
PAD = 0.7

def dur(f):
    return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]))

# 1) Stimme
durs = []
for i, (_, _, _, txt) in enumerate(S):
    raw = f'{W}/v{i:02d}_raw.wav'; out = f'{W}/v{i:02d}.wav'
    if not os.path.exists(out):
        subprocess.run(['piper', '-m', MODEL, '--length-scale', '0.97', '--sentence-silence', '0.3', '-f', raw], input=txt.encode(), check=True, capture_output=True)
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', raw, '-af', f'adelay=300|300,apad=pad_dur={PAD}', '-ar', '44100', '-ac', '1', out], check=True)
    durs.append(dur(out))

# 2) Folien
def fmt(b):
    b = html.escape(b)
    return re.sub(r'\*(.+?)\*', r'<em>\1</em>', b)

def panel(i):
    return SC[i].split('<rect x="0" y="880"')[0] + '</svg>'

def page(i, nshow):
    chap, title, bullets, _ = S[i]
    lis = ''.join(f'<li class="{"on" if k < nshow else "off"}">{fmt(b)}</li>' for k, b in enumerate(bullets))
    prog = (i + 1) / len(S) * 100
    big = 'big' if i == 0 else ''
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>
body{{margin:0;width:1920px;height:1080px;background:#14110f;color:#f3ece2;font-family:Inter,sans-serif;overflow:hidden;position:relative}}
.l{{position:absolute;left:0;top:0;bottom:0;width:640px;background:linear-gradient(135deg,#2a1f18,#3b2a1e)}}
.pic{{position:absolute;left:30px;right:30px;top:330px;height:326px;border-radius:24px;overflow:hidden;box-shadow:0 20px 50px #0008}}.pic svg{{display:block}}
.chap{{position:absolute;left:760px;top:150px;font-size:34px;letter-spacing:6px;text-transform:uppercase;color:#d9a441;font-weight:700}}
h1{{position:absolute;left:760px;top:200px;right:120px;font-size:{"104" if big else "84"}px;line-height:1.05;margin:0;font-family:"Inter Display",Inter;font-weight:800}}
ul{{position:absolute;left:760px;top:{"470" if big else "420"}px;right:120px;margin:0;padding:0;list-style:none}}
li{{font-size:46px;line-height:1.25;margin:0 0 30px 0;padding-left:50px;position:relative}}
li:before{{content:"";position:absolute;left:0;top:20px;width:20px;height:20px;border-radius:50%;background:#d9a441}}
li.off{{opacity:0}}
em{{font-style:normal;color:#7fc8c0;font-weight:700}}
.bar{{position:absolute;left:0;bottom:0;height:10px;width:{prog}%;background:#d9a441}}
.foot{{position:absolute;right:60px;bottom:34px;font-size:26px;color:#8b7f72}}
</style></head><body><div class="l"><div class="pic">{panel(i)}</div></div><div class="chap">{html.escape(chap)}</div><h1>{html.escape(title)}</h1><ul>{lis}</ul>
<div class="foot">The Vanishing Half · Lernvideo · {i+1}/{len(S)}</div><div class="bar"></div></body></html>'''

def full(i):
    return f'<!doctype html><html><head><meta charset="utf-8"><style>body{{{{margin:0;width:1920px;height:1080px;overflow:hidden}}}}</style></head><body>{SC[i]}</body></html>'

segs = []  # (png, seconds)
jobs = []
for i, (_, _, bullets, _) in enumerate(S):
    n = len(bullets); d = durs[i]
    sc = min(6.0, 0.3 * d)
    png = f'{W}/f{i:02d}.png'; jobs.append((png, full(i))); segs.append((png, sc))
    d -= sc
    step = (d - PAD) / n
    for k in range(1, n + 1):
        png = f'{W}/s{i:02d}_{k}.png'
        jobs.append((png, page(i, k)))
        segs.append((png, step + (PAD if k == n else 0)))
json.dump(jobs, open(f'{W}/jobs.json', 'w'))
subprocess.run(['node', '-e', '''
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080}});
for(const [f,h] of JSON.parse(fs.readFileSync(process.argv[1]))){await p.setContent(h);await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:f});}
await b.close();})();''', f'{W}/jobs.json'], check=True)

# 3) Schnitt
with open(f'{W}/list.txt', 'w') as f:
    for png, s in segs: f.write(f"file '{png}'\nduration {s:.3f}\n")
    f.write(f"file '{segs[-1][0]}'\n")
with open(f'{W}/alist.txt', 'w') as f:
    for i in range(len(S)): f.write(f"file '{W}/v{i:02d}.wav'\n")
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', f'{W}/alist.txt', f'{W}/voice.wav'], check=True)
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', f'{W}/list.txt', '-i', f'{W}/voice.wav',
                '-vf', 'fps=25,format=yuv420p', '-c:v', 'libx264', '-preset', 'medium', '-crf', '24', '-tune', 'stillimage',
                '-c:a', 'aac', '-b:a', '128k', '-shortest', OUT], check=True)
print('total', sum(durs))
