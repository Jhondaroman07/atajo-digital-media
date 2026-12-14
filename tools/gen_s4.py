# Semana 4 (21 - 26 dic 2026). Reutiliza estilos y componentes de gen.py.
import os, sys
_src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"gen.py")).read().split("C=[]")[0]
exec(_src)
ROOT=sys.argv[1] if len(sys.argv)>1 else "./gen/s4"
os.makedirs(ROOT,exist_ok=True)
C=[]
# 12 Atajos de Chrome
C.append(("c12","Atajos de Chrome",[
 cover("NAVEGADOR","8 atajos de ","Google Chrome"," que casi nadie usa","En Mac cambia Ctrl por Cmd. Guárdalo."),
 item("Atajo 1",kbd(["Ctrl","Shift","T"]),"Reabre la pestaña que cerraste","Repítelo para recuperar varias, en el orden en que las cerraste.")+item("Atajo 2",kbd(["Ctrl","L"]),"Salta a la barra de direcciones","Selecciona la dirección para escribir una nueva búsqueda sin tocar el mouse."),
 item("Atajo 3",kbd(["Ctrl","Tab"]),"Pasa a la siguiente pestaña","Con Ctrl + Shift + Tab vuelves a la anterior.")+item("Atajo 4",kbd(["Ctrl","9"]),"Ve a la última pestaña","Ctrl + 1 hasta Ctrl + 8 te llevan a la pestaña de esa posición."),
 item("Atajo 5",kbd(["Ctrl","Shift","N"]),"Abre una ventana de incógnito","No guarda historial en ese equipo. No te hace invisible ante tu red ni las páginas.")+item("Atajo 6",kbd(["Ctrl","J"]),"Abre tus descargas","Encuentra al instante el archivo que acabas de bajar."),
 item("Atajo 7",kbd(["Ctrl","Shift","Supr"]),"Borra datos de navegación","Limpia historial, cookies y caché. En Mac: Cmd + Shift + Borrar.")+item("Atajo 8",kbd(["Ctrl","F"]),"Busca una palabra en la página","Ideal para encontrar un dato en un documento largo o en unos términos y condiciones."),
 cta()]))
for cid,ctitle,slides in C:
    total=len(slides)
    for si,body in enumerate(slides):
        open(os.path.join(ROOT,f"{cid}-{si+1}.dc.html"),"w").write(page(f"{ctitle} – {si+1}/{total}",si+1,total,body,si==total-1))
print("ok")
