import smtplib
import ssl
import time
import os
import re
from email.message import EmailMessage
from email.utils import make_msgid
import pandas as pd

# Configuración del correo
sender_email = "deeperlearning@cosmo.edu.co"
password = "kmcw pnrk ktnb vsga"
asunto = "Constancia de participación - Deeper Learning Latam 2025"

# Archivos y rutas
archivo_excel = 'CertificadosDL3.xlsx'
hoja_excel = 'Nombres'
carpeta_pdfs = 'Certificados_por_persona'
archivo_imagen = 'Cuerpo.png'

# Leer la base de datos
df = pd.read_excel(archivo_excel, sheet_name=hoja_excel, engine='openpyxl')
df.columns = df.columns.str.strip()

# Validar columnas necesarias
if 'Documento' not in df.columns or 'Correo' not in df.columns:
    raise ValueError("Las columnas 'Documento' y 'Correo' son obligatorias en la hoja de Excel.")

# Crear contexto seguro SSL
context = ssl.create_default_context()

def limpiar_nombre_archivo(texto):
    """Sanitiza el texto para usarlo como nombre de archivo."""
    texto = str(texto).strip()
    texto = texto.replace(" ", "_")
    texto = re.sub(r'[\\/*?:"<>|]', '', texto)  # Elimina caracteres inválidos
    return texto

for index, row in df.iterrows():
    doc_raw = row['Documento']
    correo = str(row['Correo']).strip() if pd.notna(row['Correo']) else ""

    if pd.isna(doc_raw) or not correo:
        print(f"⚠️ Fila {index+2}: Datos incompletos (doc/correo). Se omite.")
        continue

    doc_id = limpiar_nombre_archivo(doc_raw)

    # Ruta del PDF individual
    ruta_pdf = os.path.join(carpeta_pdfs, f"{doc_id}.pdf")
    if not os.path.exists(ruta_pdf):
        print(f"❌ PDF no encontrado para documento '{doc_id}'. Se omite a {correo}.")
        continue

    # Crear mensaje
    msg = EmailMessage()
    msg['Subject'] = asunto
    msg['From'] = sender_email
    msg['To'] = correo

    # Incluir imagen embebida en el cuerpo del mensaje
    if os.path.exists(archivo_imagen):
        cid_imagen = make_msgid(domain='cosmo.edu.co')
        html = f"""\
<html>
  <body style="text-align: center; background-color: #ffffff;">
    <img src="cid:{cid_imagen[1:-1]}" alt="Imagen de agradecimiento"
         style="max-width: 600px; width: 80%; height: auto; margin: 20px auto; display: block;" />
  </body>
</html>
"""
        msg.set_content("Este correo contiene una imagen. Por favor, usa un visor compatible con HTML.")
        msg.add_alternative(html, subtype='html')

        with open(archivo_imagen, 'rb') as img:
            ext = os.path.splitext(archivo_imagen)[1].lower().replace('.', '')
            msg.get_payload()[1].add_related(img.read(), maintype='image', subtype=ext, cid=cid_imagen)
    else:
        print(f"⚠️ Imagen no encontrada: {archivo_imagen}")
        msg.set_content("Constancia de participación adjunta.")

    # Adjuntar el PDF
    with open(ruta_pdf, 'rb') as f:
        msg.add_attachment(f.read(), maintype='application', subtype='pdf', filename=f"{doc_id}.pdf")

    # Enviar con reintentos
    enviado = False
    intentos = 0
    while not enviado and intentos < 3:
        try:
            with smtplib.SMTP_SSL("smtp.gmail.com", 465, context=context) as server:
                server.login(sender_email, password)
                server.send_message(msg)
            print(f"✅ Correo enviado a {correo} con PDF '{doc_id}'.")
            enviado = True
        except Exception as e:
            intentos += 1
            print(f"❌ Error al enviar a {correo} (intento {intentos}): {e}")
            time.sleep(30)

    time.sleep(30)  # Para evitar límites de Gmail

print("🎉 Todos los correos fueron procesados.")
