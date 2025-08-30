# dl-2025-personas-constancias

Automatización para **generar y enviar constancias individuales** del evento **Deeper Learning Latam 2025** a partir de un PDF maestro y bases de datos en Excel.

Este proyecto incluye:
- **Certificado_Final.pdf / .pptx** → plantilla de constancia con todas las páginas.
- **CertificadosDL*.xlsx** → bases de datos con los documentos, nombres y correos.
- **script.py** → divide el PDF maestro en constancias individuales por persona.
- **envios.py** → envía cada constancia al correo correspondiente, con una pieza gráfica adjunta.
- **Cuerpo.png** → imagen de acompañamiento en el correo.
- **Certificados_por_persona/** → carpeta de salida con constancias individuales.

---

## Estructura del proyecto

```
PersonasConstancias/
├── Certificado_Final.pdf
├── Certificado_Final.pptx
├── CertificadosDL.xlsx
├── CertificadosDL2.xlsx
├── CertificadosDL3.xlsx
├── Cuerpo.png
├── script.py          # Divide el PDF en constancias individuales
├── envios.py          # Envía constancias a los correos
└── Certificados_por_persona/
```

---

## Requisitos

- Python 3.10+
- Paquetes (instalar con `pip install -r requirements.txt`):
  - `pandas`
  - `openpyxl`
  - `PyPDF2`

---

## Uso

### 1) Generar constancias individuales

Configura `script.py`:
```python
excel_path = "CertificadosDL.xlsx"   # Base de datos
pdf_path = "Certificado_Final.pdf"   # PDF maestro
output_folder = "Certificados_por_persona"
```

Ejecuta:
```bash
python script.py
```

Esto creará un PDF por persona en la carpeta `Certificados_por_persona/`, nombrado según la columna **Documento**.

---

### 2) Enviar constancias por correo

En `envios.py` se definen:
```python
archivo_excel = "CertificadosDL3.xlsx"
hoja_excel = "Nombres"
carpeta_pdfs = "Certificados_por_persona"
archivo_imagen = "Cuerpo.png"
```

El Excel debe tener al menos las columnas:
- **Documento** → coincide con el nombre del PDF generado.
- **Correo** → destinatario.

Ejecuta:
```bash
python envios.py
```

Cada participante recibirá:
- Su PDF de constancia.
- La imagen `Cuerpo.png`.

---

## Configuración de correo

Los envíos se realizan con **SMTP Gmail (SSL 465)**.  
En el script ya están definidas variables `sender_email` y `password`.  
Se recomienda **no poner la contraseña en el código** → usa variables de entorno o un archivo `.env`.

Ejemplo `.env`:

```
SENDER_EMAIL=tu_correo@gmail.com
APP_PASSWORD=tu_contraseña_de_aplicación
```

Y luego en el script:
```python
import os
sender_email = os.getenv("SENDER_EMAIL")
password = os.getenv("APP_PASSWORD")
```

---

## Buenas prácticas

- Verifica que el número de páginas del PDF coincida con el número de registros en el Excel.
- Haz una **prueba con 2–3 correos de confianza** antes de un envío masivo.
- Gmail limita el número de envíos por hora: considera segmentar o incluir pausas.
- Guarda un registro de correos enviados y fallidos.

---

## Roadmap

- [ ] Unificar `script.py` y `envios.py` en un solo CLI (`python cli.py split/send`).
- [ ] Integrar configuración en `config.yaml`.
- [ ] Añadir logs y reporte en CSV de entregas.
- [ ] Opcional: soporte para otros proveedores de correo.

---

## Licencia

Uso interno para **DL 2025**. Ajustar según las políticas del proyecto.  

---

*Generado el 2025-08-30.*
