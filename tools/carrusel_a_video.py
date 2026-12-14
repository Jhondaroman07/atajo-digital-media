"""Convierte un carrusel (JPEG 1080x1350) en un reel vertical 1080x1920 con música original.
Uso: python3 carrusel_a_video.py <salida.mp4> <semilla> <img1.jpg> <img2.jpg> ...
Portada 2,6 s, diapositivas de contenido 3,6 s, cierre 2,6 s; entrada deslizada y barra de progreso."""
import sys, os, subprocess, tempfile
from PIL import Image, ImageDraw
out=sys.argv[1]; seed=sys.argv[2]; imgs=sys.argv[3:]
W,H,FPS=1080,1920,30; BG=(14,17,22); ACC=(198,244,50); LINE=(44,52,64)
durs=[2.6]+[3.6]*(len(imgs)-2)+[2.6]; total=sum(durs)
sl=[Image.open(p).convert("RGB").resize((1080,1350)) for p in imgs]
def ease(x): x=max(0,min(1,x)); return 1-(1-x)**3
tmp=tempfile.mkdtemp(); v=os.path.join(tmp,"v.mp4")
p=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-",
  "-c:v","libx264","-crf","19","-preset","veryfast","-pix_fmt","yuv420p",v],stdin=subprocess.PIPE)
Y=(H-1350)//2
for k in range(int(total*FPS)):
    t=k/FPS; acc=0; i=0
    while i<len(durs)-1 and t>=acc+durs[i]: acc+=durs[i]; i+=1
    lt=t-acc; im=Image.new("RGB",(W,H),BG); d=ImageDraw.Draw(im)
    a=ease(lt/0.35) if i>0 else 1
    if i>0 and a<1: im.paste(sl[i-1],(int(-W*a*0.25),Y))
    im.paste(sl[i],(int(W*(1-a)),Y))
    d.line([(0,Y-2),(W,Y-2)],fill=LINE,width=2); d.line([(0,Y+1350),(W,Y+1350)],fill=LINE,width=2)
    # barra de progreso por diapositiva
    n=len(sl); gw=(W-160-(n-1)*12)/n
    for j in range(n):
        x0=80+j*(gw+12); f=1 if j<i else (min(1,lt/durs[i]) if j==i else 0)
        d.rounded_rectangle([x0,Y-70,x0+gw,Y-60],radius=5,fill=LINE)
        if f>0: d.rounded_rectangle([x0,Y-70,x0+gw*f,Y-60],radius=5,fill=ACC)
    p.stdin.write(im.tobytes())
p.stdin.close(); p.wait()
m=os.path.join(tmp,"m.wav")
subprocess.run(["python3",os.path.join(os.path.dirname(os.path.abspath(__file__)),"musica.py"),str(total),m,seed],check=True)
subprocess.run(["ffmpeg","-y","-loglevel","error","-i",v,"-i",m,"-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","160k","-af","volume=0.8","-shortest",out],check=True)
print(round(total,1))
