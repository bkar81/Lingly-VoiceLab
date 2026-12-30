import json, os, numpy as np, soundfile as sf
C=json.load(open('/tmp/lab/content.json')); V=json.load(open('/tmp/lab/voices.json'))
OUT='/tmp/lab/wav'
def items(lang):
    c=C[lang]
    for i,(t,_) in enumerate(c['words']): yield f"w{i+1:02d}", [t], 'word'
    for i,(t,_) in enumerate(c['sentences']): yield f"s{i+1:02d}", [t], 'sentence'
    yield "d01", [l[1] for l in c['dialogue']], 'dialogue'
def save(lang, vid, iid, chunks, sr):
    d=f"{OUT}/{lang}/{vid}"; os.makedirs(d, exist_ok=True)
    gap=np.zeros(int(sr*0.5),dtype=np.float32); pad=np.zeros(int(sr*0.12),dtype=np.float32)
    parts=[pad]
    for k,a in enumerate(chunks):
        a=np.asarray(a,dtype=np.float32).flatten()
        parts.append(a); parts.append(gap if k<len(chunks)-1 else pad)
    y=np.concatenate(parts); m=np.abs(y).max()
    if m>0: y=y/m*0.89
    sf.write(f"{d}/{iid}.wav", y, sr)
