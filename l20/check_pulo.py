# Fiscal do "logo saltitando" (10/12/2026): acha quadro isolado que pula e volta (ida e volta em 1 quadro).
# Uso: python3 check_pulo.py reel.mp4  -> imprime PULO-OK ou PULO-ERRO com os segundos.
import subprocess, sys
W, H = 90, 160
b = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", sys.argv[1], "-vf", f"scale={W}:{H},format=gray", "-f", "rawvideo", "-"], capture_output=True).stdout
n = W * H; F = [b[i:i + n] for i in range(0, len(b) - n + 1, n)]
d = [0] + [sum(abs(x - y) for x, y in zip(F[i], F[i - 1])) / n for i in range(1, len(F))]
sp = [i for i in range(2, len(d) - 2) if d[i] > 4 and d[i + 1] > 4 and d[i - 1] < d[i] / 3 and d[i + 2] < d[i + 1] / 3]
print("PULO-OK" if not sp else f"PULO-ERRO {len(sp)} quadros: " + ", ".join(f"{i / 30:.1f}s" for i in sp[:12]))
