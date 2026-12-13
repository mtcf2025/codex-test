# Narração no OmniVoice (GPU). Uso: python tts.py ref.wav ref.txt falas.json out_dir
# 13/12/2026: voz do Manel (regra 12/12, REGRA-VOZ-ATUAL.md): VOZ_PT=prompt salvo (.pt), GAP=0.25, FADE=0.04 e bordas aparadas
import json, sys, os, torch, torchaudio
from omnivoice import OmniVoice
ref, reftxt, falas, out = sys.argv[1], open(sys.argv[2]).read().strip(), json.load(open(sys.argv[3])), sys.argv[4]
os.makedirs(out, exist_ok=True)
src = os.environ.get("OV_MODEL", "k2-fsa/OmniVoice")
m = OmniVoice.from_pretrained(src, device_map="cuda", dtype=torch.float16) if True else None
if os.environ.get("VOZ_PT") and os.path.exists(os.environ["VOZ_PT"]):
    try:
        from omnivoice import VoiceClonePrompt
        prompt = VoiceClonePrompt.load(os.environ["VOZ_PT"])
    except Exception as e:
        print("VOZ_PT nao carregou, uso ref.wav:", e); prompt = m.create_voice_clone_prompt(ref_audio=ref, ref_text=reftxt)
else:
    prompt = m.create_voice_clone_prompt(ref_audio=ref, ref_text=reftxt)
GAPS = float(os.environ.get("GAP", "0.22")); FADE = float(os.environ.get("FADE", "0"))
def apara(a, sr):
    if not FADE: return a
    x = a[0].abs(); thr = max(float(x.max()) * 0.005, 1e-4); idx = (x > thr).nonzero()
    if len(idx):
        i0 = max(0, int(idx[0]) - int(sr * 0.12)); i1 = min(a.shape[1], int(idx[-1]) + int(sr * 0.06)); a = a[:, i0:i1].clone()
    n = min(int(sr * FADE), a.shape[1] // 4)
    if n > 0:
        r = torch.linspace(0, 1, n); a[0, :n] *= r; a[0, -n:] *= r.flip(0)
    return a
sr = m.sampling_rate
gap = torch.zeros(1, int(sr * GAPS))
pieces, segs, t = [], [], 0.0
OLD = {t: k for k, t in enumerate(json.load(open(os.environ['OLD_FALAS'])))} if os.environ.get('OLD_FALAS') else {}
for i, f in enumerate(falas):
    if f in OLD:
        a, _sr = torchaudio.load(f"{os.environ['OLD_DIR']}/{OLD[f]:03d}.wav")
    else:
        a = m.generate(text=f, language="pt", voice_clone_prompt=prompt, speed=float(os.environ.get("SPEED","1.15")))[0]
        a = apara(torch.as_tensor(a).reshape(1, -1).float().cpu(), sr)
    torchaudio.save(f"{out}/{i:03d}.wav", a, sr)
    d = a.shape[1] / sr
    segs.append([round(t, 3), round(t + d, 3)])
    pieces += [a, gap]; t += d + GAPS
full = torch.cat(pieces, dim=1)
torchaudio.save(f"{out}/narracao.wav", full, sr)
json.dump(segs, open(f"{out}/segs.json", "w"))
print("dur", round(full.shape[1] / sr, 2))
