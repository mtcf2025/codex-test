# teste 13/12: começo de fala engolido pela voz do Manel (OmniVoice + voz-manel-bruta-curta)
import os, torch, torchaudio
from omnivoice import OmniVoice
RB="/workspace/piloto/ref-bruta"
m=OmniVoice.from_pretrained("k2-fsa/OmniVoice",device_map="cuda",dtype=torch.float16)
p=m.create_voice_clone_prompt(ref_audio=f"{RB}/ref-bruta-curta.wav",ref_text=open(f"{RB}/ref-text-curta.txt").read().strip())
T={"a":"Pergunta um: o que eu vou entregar? Texto, imagem, vídeo ou site, cada um tem a sua campeã.",
   "b":"Pergunta dois: preciso de fonte confiável? Então usa o NotebookLM.",
   "c":"Pra imagem e capa: o Nano Banana, dentro do Gêmini, faz de graça o que antes custava um designer."}
V={"raw":lambda t:t,"ret":lambda t:"... "+t,"vir":lambda t:"Certo. "+t}
os.makedirs("/tmp/out/teste",exist_ok=True)
for k,t in T.items():
  for vn,f in V.items():
    a=m.generate(text=f(t),language="pt",voice_clone_prompt=p,speed=1.1)[0]
    torchaudio.save(f"/tmp/out/teste/{k}-{vn}.wav",torch.as_tensor(a).reshape(1,-1).float().cpu(),m.sampling_rate)
print("TESTE-OK")
