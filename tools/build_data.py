import json, os, random, subprocess, soundfile as sf, sys
sys.path.insert(0,'/tmp/scripts')
from common import C, V, items
REPO='/home/claude/lingly-voicelab'
LIC={
 'kokoro':{'engine':'Kokoro-82M','licence':'Apache 2.0','url':'https://github.com/hexgrad/kokoro'},
 'ai4b':{'engine':'AI4Bharat Indic-TTS (FastPitch + HiFi-GAN)','licence':'MIT (models); trained on the IIT Madras Indic TTS database (royalty-free EULA, keep its copyright notice)','url':'https://github.com/AI4Bharat/Indic-TTS'},
 'coqui':{'engine':'Coqui TTS VITS (CSS10 German, Neon)','licence':'BSD-3-Clause (model); CSS10 dataset from LibriVox (public domain)','url':'https://github.com/coqui-ai/TTS'},
}
PIPER={
 'en_GB-cori-high':'Public domain recordings (LibriVox)',
 'hi_IN-rohan-medium':'IIT Madras Indic TTS database (royalty-free EULA)',
 'ml_IN-meera-medium':'IIT Madras Indic TTS Malayalam corpus (royalty-free EULA)',
 'ml_IN-arjun-medium':'IIT Madras Indic TTS Malayalam corpus (royalty-free EULA)',
 'fr_FR-siwis-medium':'SIWIS dataset, CC BY 4.0',
 'fr_FR-upmc-medium':'UPMC Pierre/Jessica dataset, CC BY-SA 4.0',
 'de_DE-thorsten-high':'Thorsten-Voice dataset, CC0',
 'de_DE-kerstin-low':'Kerstin dataset, CC0',
 'de_DE-ramona-low':'M-AILABS speech dataset (free use, see its licence)',
}
NOTES={
 'ta':'Only one voice family (AI4Bharat, one female and one male) could be found for Tamil so far.',
 'te':'Only one voice family (AI4Bharat, one female and one male) could be found for Telugu so far.',
 'de':'Two of the German female voices come from smaller, lower quality models. Kokoro has no German voice.',
}
data={'version':'1.0.0','languages':[]}
order=['en','ta','hi','te','ml','fr','de']
rng=random.Random(2026)
for lang in order:
    vs=list(V[lang]); rng.shuffle(vs)
    L={'code':lang,'name':C[lang]['name'],'native':C[lang]['native'],'note':NOTES.get(lang,''),'voices':[],
       'words':[{'id':f'w{i+1:02d}','text':t,'meaning':m} for i,(t,m) in enumerate(C[lang]['words'])],
       'sentences':[{'id':f's{i+1:02d}','text':t,'meaning':m} for i,(t,m) in enumerate(C[lang]['sentences'])],
       'dialogue':{'id':'d01','lines':[{'who':w,'text':t,'meaning':m} for w,t,m in C[lang]['dialogue']]}}
    for k,v in enumerate(vs):
        letter='ABCDEFG'[k]
        if v['engine']=='piper':
            eng={'engine':'Piper ('+v['model']+(', speaker '+str(v['sid']) if v['model']=='fr_FR-upmc-medium' else '')+')','licence':'Model MIT; voice data: '+PIPER[v['model']],'url':'https://github.com/rhasspy/piper'}
        else:
            eng=dict(LIC[v['engine']])
            if v['engine']=='kokoro': eng['engine']+=' (voice '+v['voice']+')'
            if v['engine']=='ai4b': eng['engine']+=' ('+v['speaker']+' speaker)'
        out=f"{REPO}/audio/{lang}/{letter}"; os.makedirs(out,exist_ok=True)
        durs={}
        for iid,_,_ in items(lang):
            src=f"/tmp/lab/wav/{lang}/{v['id']}/{iid}.wav"
            subprocess.run(['ffmpeg','-y','-loglevel','error','-i',src,'-ac','1','-codec:a','libmp3lame','-b:a','48k',f"{out}/{iid}.mp3"],check=True)
            info=sf.info(src); durs[iid]=round(info.frames/info.samplerate,2)
        L['voices'].append({'letter':letter,'id':v['id'],'gender':v['gender'],'accent':v.get('accent',''),**eng,'durations':durs})
    data['languages'].append(L)
os.makedirs(f"{REPO}/data",exist_ok=True)
json.dump(data,open(f"{REPO}/data/lab.json",'w'),ensure_ascii=False,indent=1)
print('ok')
