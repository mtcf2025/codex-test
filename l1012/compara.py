# Compara o timbre de cada candidata com a referência (Trilha 2). Uso: python3 compara.py candidatas.json /workspace/cand
import json,sys,subprocess,os,numpy as np
L=json.load(open(sys.argv[1])); D=sys.argv[2]; os.makedirs(D,exist_ok=True)
def feat(f):
    raw=subprocess.run(["ffmpeg","-loglevel","error","-i",f,"-ac","1","-ar","22050","-f","f32le","-"],capture_output=True).stdout
    x=np.frombuffer(raw,np.float32); n=2048; fr=x[:len(x)//n*n].reshape(-1,n)*np.hanning(n)
    S=np.abs(np.fft.rfft(fr,axis=1)); fq=np.fft.rfftfreq(n,1/22050)
    edges=np.geomspace(60,11000,25); bands=np.array([S[:,(fq>=a)&(fq<b)].sum(1) for a,b in zip(edges[:-1],edges[1:])]).T
    prof=np.log(bands.mean(0)+1e-6); prof-=prof.mean()
    flux=np.maximum(np.diff(S,axis=0),0).sum(1); flux/=flux.mean()+1e-9
    onset=(flux>2.5).mean()*22050/n   # ataques por segundo (densidade)
    cen=(S*fq).sum(1)/(S.sum(1)+1e-9)
    rms=np.sqrt((fr**2).mean(1)); dyn=np.percentile(20*np.log10(rms+1e-9),90)-np.percentile(20*np.log10(rms+1e-9),30)
    return prof,onset,np.median(cen),dyn,len(x)/22050
F={}
for k,slug,mp3,art,tit in L:
    f=f"{D}/{k}.mp3"
    if not os.path.exists(f): subprocess.run(["curl","-sSL","-A","Mozilla/5.0","-e","https://pixabay.com/","-o",f,"https://cdn.pixabay.com/download/audio/"+mp3],check=True)
    F[k]=feat(f)
r=F["ref"]; res=[]
for k,slug,mp3,art,tit in L:
    p,o,c,d,du=F[k]
    cos=float(np.dot(p,r[0])/np.linalg.norm(p)/np.linalg.norm(r[0]))
    score=cos-0.25*abs(np.log((o+.05)/(r[1]+.05)))-0.3*abs(np.log(c/r[2]))-0.01*abs(d-r[3])
    res.append((score,k,art,tit,cos,o,c,d,du))
for s,k,art,tit,cos,o,c,d,du in sorted(res,reverse=True):
    print(f"{k} {s:+.3f} timbre={cos:.2f} ataques/s={o:.2f} brilho={c:.0f}Hz din={d:.1f}dB dur={du:.0f}s | {art} | {tit}")
print("COMPARA-OK")
