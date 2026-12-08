import json, re, time, difflib, unicodedata, numpy as np, soundfile as sf, torch
from scipy.signal import resample_poly
from faster_whisper import WhisperModel
from omnivoice import OmniVoice
T0=time.time(); D="/workspace/teste15/"; SR=24000
REF="/workspace/piloto/voz-helio/voz-01-helio.wav"
REFT="Em cinco dias, ele virou minha equipe inteira. Um agente de inteligência artificial montou vídeos de vinte minutos com a minha voz, produziu carrosséis, escreveu posts e cuidou de todas as tarefas agendadas, trabalhando sozinho."
CENAS=["Este vídeo foi feito inteiro numa máquina na nuvem, sem passar pelo meu computador.",
"A inteligência artificial narra, desenha, monta e desliga tudo sozinha, por centavos de dólar."]
nw=lambda s:re.sub(r"[^a-z ]"," ","".join(c for c in unicodedata.normalize("NFKD",s.lower()) if not unicodedata.combining(c))).split()
sim=lambda a,b:difflib.SequenceMatcher(None,nw(a),nw(b)).ratio()
def trim(x,thr=0.015):
    i=np.where(np.abs(x)>thr)[0]; return x if len(i)==0 else x[max(0,i[0]-240):i[-1]+480]
wm=WhisperModel("small",device="cpu",compute_type="int8")
tr=lambda x:" ".join(s.text.strip() for s in wm.transcribe(resample_poly(x,16000,SR).astype("float32"),language="pt",beam_size=5)[0])
m=OmniVoice.from_pretrained("k2-fsa/OmniVoice",device_map="cuda:0",dtype=torch.float16)
pr=m.create_voice_clone_prompt(ref_audio=REF,ref_text=REFT)
print("[ok] modelo %.1fs"%(time.time()-T0),flush=True)
partes=[];F=[];B=[];t=0.0;res=[]
for ci,txt in enumerate(CENAS):
    best=None
    for k in range(3):
        a=m.generate(text=txt,language="pt",voice_clone_prompt=pr)
        x=trim(np.asarray(a[0] if isinstance(a,(list,tuple)) else a,dtype=np.float32).squeeze()); o=tr(x); s=sim(txt,o)
        print(f"cena{ci+1} take{k+1} sim={s:.3f} dur={len(x)/SR:.2f} | {o}",flush=True)
        if best is None or s>best[0]: best=(s,x,o)
        if s>=0.99: break
    if ci: g=0.45; partes.append(np.zeros(int(g*SR),np.float32)); t+=g
    a0=t if ci else 0.0; x=best[1]; partes.append(x); F.append([round(a0,3),None]); B.append([[round(t-a0,3),round(t-a0+len(x)/SR,3),txt]]); t+=len(x)/SR
    res.append({"cena":ci+1,"sim":round(best[0],3),"ouvido":best[2]})
partes.append(np.zeros(int(0.7*SR),np.float32)); t+=0.7
F[0][1]=F[1][0]; F[1][1]=round(t,3)
y=np.concatenate(partes); y=y/max(1e-6,np.abs(y).max())*0.89; sf.write(D+"audio.wav",y,SR)
open(D+"legenda.js","w").write("window.F=%s;\nwindow.B=%s;\n"%(json.dumps(F),json.dumps(B,ensure_ascii=False)))
json.dump({"dur":round(t,2),"cenas":res,"total_s":round(time.time()-T0,1)},open(D+"sint15.json","w"),ensure_ascii=False,indent=1)
print("[fim] audio %.2fs em %.1fs"%(t,time.time()-T0),flush=True)
