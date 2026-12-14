"""Música de fondo original (generada por código, sin derechos de terceros).
Uso: python3 musica.py <segundos> <salida.wav> [semilla]
Lo-fi suave a 92 bpm: acordes, bajo, bombo y hi-hat, con fade de entrada/salida."""
import sys, numpy as np, wave
dur=float(sys.argv[1]); out=sys.argv[2]; seed=int(sys.argv[3]) if len(sys.argv)>3 else 1
rng=np.random.default_rng(seed); sr=44100; bpm=92; beat=60/bpm; n=int(sr*(dur+0.5)); t=np.arange(n)/sr
progs=[[57,60,64],[53,57,60],[48,52,55],[55,59,62]]  # Am F C G
if seed%2==0: progs=[[50,53,57],[55,58,62],[48,52,55],[53,57,60]]  # Dm Gm C F
f=lambda m:440*2**((m-69)/12)
mix=np.zeros(n)
bar=beat*4
for k in range(int(dur/bar)+2):
    ch=progs[k%4]; s=int(k*bar*sr); e=min(n,int((k+1)*bar*sr)); tt=t[s:e]-k*bar
    env=np.minimum(1,tt/0.08)*np.exp(-tt*0.35)
    for m in ch: mix[s:e]+=0.10*env*(np.sin(2*np.pi*f(m)*tt)+0.3*np.sin(2*np.pi*2*f(m)*tt))
    mix[s:e]+=0.16*env*np.sin(2*np.pi*f(ch[0]-24)*tt)
for b in range(int(dur/beat)+2):
    s=int(b*beat*sr)
    if s>=n: break
    L=min(int(0.25*sr),n-s); tt=np.arange(L)/sr
    if b%2==0: mix[s:s+L]+=0.45*np.sin(2*np.pi*(55+70*np.exp(-tt*30))*tt)*np.exp(-tt*9)
    for h in (0,0.5):
        hs=int((b+h)*beat*sr); HL=min(int(0.05*sr),n-hs)
        if 0<=hs<n and HL>0: mix[hs:hs+HL]+=0.05*rng.standard_normal(HL)*np.exp(-np.arange(HL)/sr*80)
mix=mix[:int(sr*dur)]; fi=int(sr*0.6); fo=int(sr*1.5)
mix[:fi]*=np.linspace(0,1,fi); mix[-fo:]*=np.linspace(1,0,fo)
mix=mix/np.max(np.abs(mix))*0.5
w=wave.open(out,'w'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((mix*32767).astype(np.int16).tobytes()); w.close()
