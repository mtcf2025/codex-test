# Narração voz Helio no OmniVoice (GPU). Uso: python tts.py ref.wav ref.txt falas.json out_dir
import json, sys, os, torch, torchaudio
from omnivoice import OmniVoice
ref, reftxt, falas, out = sys.argv[1], open(sys.argv[2]).read().strip(), json.load(open(sys.argv[3])), sys.argv[4]
os.makedirs(out, exist_ok=True)
src = os.environ.get("OV_MODEL", "k2-fsa/OmniVoice")
m = OmniVoice.from_pretrained(src, device_map="cuda", dtype=torch.float16) if True else None
prompt = m.create_voice_clone_prompt(ref_audio=ref, ref_text=reftxt)
sr = m.sampling_rate
gap = torch.zeros(1, int(sr * 0.22))
pieces, segs, t = [], [], 0.0
OLD = {t: k for k, t in enumerate(json.load(open(os.environ['OLD_FALAS'])))} if os.environ.get('OLD_FALAS') else {}
for i, f in enumerate(falas):
    if f in OLD:
        a, _sr = torchaudio.load(f"{os.environ['OLD_DIR']}/{OLD[f]:03d}.wav")
    else:
        a = m.generate(text=f, language="pt", voice_clone_prompt=prompt, speed=float(os.environ.get("SPEED","1.15")))[0]
        a = torch.as_tensor(a).reshape(1, -1).float().cpu()
    torchaudio.save(f"{out}/{i:03d}.wav", a, sr)
    d = a.shape[1] / sr
    segs.append([round(t, 3), round(t + d, 3)])
    pieces += [a, gap]; t += d + 0.22
full = torch.cat(pieces, dim=1)
torchaudio.save(f"{out}/narracao.wav", full, sr)
json.dump(segs, open(f"{out}/segs.json", "w"))
print("dur", round(full.shape[1] / sr, 2))
