import sys, json; sys.path.insert(0,'/tmp/scripts')
from common import *
from TTS.utils.synthesizer import Synthesizer
S={}
def ai4b(lang):
    if lang not in S:
        base=f"/tmp/models/ai4b/{lang}"
        c=json.load(open(f"{base}/fastpitch/config.json")); sp=f"{base}/fastpitch/speakers.pth"
        c["speakers_file"]=sp; c.get("model_args",{})["speakers_file"]=sp
        fx=f"{base}/fastpitch/config_fixed.json"; json.dump(c,open(fx,"w"))
        S[lang]=Synthesizer(tts_checkpoint=f"{base}/fastpitch/best_model.pth", tts_config_path=fx,
          vocoder_checkpoint=f"{base}/hifigan/best_model.pth", vocoder_config=f"{base}/hifigan/config.json", use_cuda=False)
    return S[lang]
only=sys.argv[1:]
for lang,vs in V.items():
    for v in vs:
        if v['engine'] not in ('ai4b','coqui'): continue
        if only and v['id'] not in only and lang not in only: continue
        if v['engine']=='ai4b': syn=ai4b(v['lang'])
        else:
            from TTS.api import TTS
            if v['model'] not in S: S[v['model']]=TTS(v['model']).synthesizer
            syn=S[v['model']]
        sr=syn.output_sample_rate
        for iid,texts,kind in items(lang):
            ch=[]
            for t in texts:
                t2=t.replace('।','.')
                kw={'speaker_name':v['speaker']} if v['engine']=='ai4b' else {}
                ch.append(np.array(syn.tts(t2, **kw)))
            save(lang,v['id'],iid,ch,sr)
        print('done',lang,v['id'],flush=True)
