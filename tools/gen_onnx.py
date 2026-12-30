import sys; sys.path.insert(0,'/tmp/scripts')
from common import *
from piper_tts import PiperVoice, SynthesisConfig
from kokoro_onnx import Kokoro
K=Kokoro('/tmp/models/kokoro-v1.0.onnx','/tmp/models/voices-v1.0.bin')
P={}
def piper(model):
    if model not in P:
        d=f"/tmp/models/piper/vits-piper-{model}"
        P[model]=PiperVoice.load(f"{d}/{model}.onnx", config_path=f"{d}/{model}.onnx.json")
    return P[model]
only=sys.argv[1:]
for lang,vs in V.items():
    for v in vs:
        if v['engine'] not in ('kokoro','piper'): continue
        if only and v['id'] not in only and lang not in only: continue
        for iid,texts,kind in items(lang):
            ch=[]
            for t in texts:
                if v['engine']=='kokoro':
                    a,sr=K.create(t, voice=v['voice'], speed=1.0, lang=v['lang'])
                else:
                    pv=piper(v['model']); cs=list(pv.synthesize(t, SynthesisConfig(speaker_id=v['sid'] if pv.config.num_speakers>1 else None))); a=np.concatenate([c.audio_float_array for c in cs]); sr=cs[0].sample_rate
                ch.append(a)
            save(lang,v['id'],iid,ch,sr)
        print('done',lang,v['id'],flush=True)
