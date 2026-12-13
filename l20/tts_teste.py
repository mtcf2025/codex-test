# teste 13/12 (2): referência com silêncio no fim
import os, torch, torchaudio
from omnivoice import OmniVoice
RB="/workspace/piloto/ref-bruta"
m=OmniVoice.from_pretrained("k2-fsa/OmniVoice",device_map="cuda",dtype=torch.float16)
w,sr=torchaudio.load(f"{RB}/ref-bruta-curta.wav")
w=w.mean(0,keepdim=True)
os.makedirs("/tmp/out/teste2",exist_ok=True)
txt=open(f"{RB}/ref-text-curta.txt").read().strip()
for pad in [0.4,0.8]:
  torchaudio.save(f"/tmp/t/ref-pad{pad}.wav",torch.cat([w,torch.zeros(1,int(sr*pad))],1),sr)
P={f"pad{pad}":m.create_voice_clone_prompt(ref_audio=f"/tmp/t/ref-pad{pad}.wav",ref_text=txt) for pad in [0.4,0.8]}
T={"a":"Pergunta um: o que eu vou entregar? Texto, imagem, vídeo ou site, cada um tem a sua campeã.",
   "b":"Pergunta dois: preciso de fonte confiável? Então usa o NotebookLM.",
   "c":"Pra imagem e capa: o Nano Banana, dentro do Gêmini, faz de graça o que antes custava um designer."}
for k,t in T.items():
  for pn,p in P.items():
    for sp in [1.1]:
      a=m.generate(text=t,language="pt",voice_clone_prompt=p,speed=sp)[0]
      torchaudio.save(f"/tmp/out/teste2/{k}-{pn}.wav",torch.as_tensor(a).reshape(1,-1).float().cpu(),m.sampling_rate)
print("TESTE-OK")
