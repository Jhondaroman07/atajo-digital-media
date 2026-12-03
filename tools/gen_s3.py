# Semana 3 (7 - 12 dic 2026). Reutiliza estilos y componentes de gen.py.
import os, sys
_src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"gen.py")).read().split("C=[]")[0]
exec(_src)
ROOT=sys.argv[1] if len(sys.argv)>1 else "./gen/s3"
os.makedirs(ROOT,exist_ok=True)
C=[]
# 9 Verificación en dos pasos
C.append(("c9","Verificación en dos pasos",[
 cover("CIBERSEGURIDAD","Activa la ","verificación en dos pasos"," en 10 minutos","Aunque te roben la contraseña, no podrán entrar a tus cuentas."),
 item("WhatsApp",code("Ajustes > Cuenta > Verificación en dos pasos",30),"Ponle un PIN de 6 dígitos","Así nadie registra tu número en otro celular, aunque le dicten el código por SMS.")+item("Google y Gmail",code("myaccount.google.com > Seguridad",30),"Verificación en 2 pasos","Tu correo recupera todas tus cuentas: es la primera que debes proteger."),
 item("Instagram y Facebook",code("Centro de cuentas > Contraseña y seguridad",30),"Autenticación en dos pasos","Se activa en el mismo lugar para las dos apps de Meta.")+item("TikTok",code("Configuración y privacidad > Seguridad",30),"Verificación en 2 pasos","Elige al menos dos métodos: SMS, correo o app de autenticación."),
 item("Apple",code("Ajustes > tu nombre > Inicio de sesión y seguridad",30),"Autenticación de doble factor","En la mayoría de cuentas Apple ya viene activa. Revisa que tu número de confianza esté al día.")+item("Mejor que el SMS",'',"Usa una app de autenticación","Google Authenticator o Microsoft Authenticator generan códigos en tu celular, sin depender de mensajes."),
 note("No te quedes por fuera","Guarda los códigos de respaldo que te da cada servicio al activarla.","Anótalos en papel o en un gestor de contraseñas. Si pierdes el celular, con esos códigos vuelves a entrar.",34),
 cta()]))
# 10 Capturas de pantalla
C.append(("c10","Capturas de pantalla",[
 cover("ATAJOS","Cómo hacer ","capturas de pantalla"," en cualquier dispositivo","Windows, Mac, Android y iPhone. Guárdalo."),
 item("Windows",kbd(["Win","Shift","S"]),"Recorta una parte","Eliges la zona y queda copiada para pegarla donde quieras.")+item("Windows",kbd(["Win","ImprPant"]),"Pantalla completa al instante","Se guarda sola en Imágenes > Capturas de pantalla."),
 item("Mac",kbd(["Cmd","Shift","3"]),"Pantalla completa","La imagen queda en el escritorio.")+item("Mac",kbd(["Cmd","Shift","4"]),"Selecciona un área","Arrastra para marcar solo lo que necesitas."),
 item("Android",kbd(["Encendido","Bajar volumen"]),"Presiona los dos a la vez","Funciona en la mayoría de marcas. La captura queda en la galería.")+item("iPhone",kbd(["Lateral","Subir volumen"]),"Presiona y suelta rápido","En iPhone con botón de inicio: botón lateral + botón de inicio."),
 item("Bonus: grabar la pantalla",kbd(["Win","Alt","R"]),"Graba en Windows","Usa la Xbox Game Bar. Graba la ventana del programa que estás usando.")+item("Bonus: grabar la pantalla",kbd(["Cmd","Shift","5"]),"Graba en Mac","Abre el panel para grabar toda la pantalla o solo una parte."),
 cta()]))
# 11 Tasa mensual vs efectiva anual
C.append(("c11","Tasa mensual vs EA",[
 cover("FINANZAS PERSONALES","2 % mensual ","no es 24 %"," al año","Es 26,8 %. Así se calcula la tasa real de un crédito."),
 item("La fórmula",code("EA = (1 + tasa mensual)^12 − 1"),"Los intereses se acumulan","Cada mes pagas intereses también sobre los intereses del mes anterior. Por eso no basta con multiplicar por 12.")+item("Ejemplo",code("(1 + 0,02)^12 − 1 = 26,82 %"),"2 % mensual = 26,82 % EA","Casi 3 puntos más de lo que parece."),
 item("Tabla rápida",code("1 % mensual   → 12,68 % EA\n1,5 % mensual → 19,56 % EA\n2 % mensual   → 26,82 % EA\n2,5 % mensual → 34,49 % EA",32).replace("\n","<br>"),"Compara siempre en EA","Una tasa mensual pequeña puede esconder un crédito caro."),
 item("Al revés",code("Mensual = (1 + EA)^(1/12) − 1"),"Si te dan la tasa EA","30 % EA equivale a 2,21 % mensual, no a 2,5 %.")+item("En Excel",code("=(1+B2)^12-1",34),"Pon la tasa mensual en B2","Dale formato de porcentaje. Para el cálculo inverso: =(1+B2)^(1/12)-1"),
 note("Cuánto pagas de verdad","Una deuda de $2.000.000 al 2 % mensual, sin abonar nada durante un año:","Interés simple que imaginas: $480.000.\nInterés compuesto real: $536.484.\nValores de ejemplo.",36).replace("\n","<br>"),
 cta()]))
for cid,ctitle,slides in C:
    total=len(slides)
    for si,body in enumerate(slides):
        open(os.path.join(ROOT,f"{cid}-{si+1}.dc.html"),"w").write(page(f"{ctitle} – {si+1}/{total}",si+1,total,body,si==total-1))
print("ok")
