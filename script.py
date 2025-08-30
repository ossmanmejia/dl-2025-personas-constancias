import pandas as pd
import os
from PyPDF2 import PdfReader, PdfWriter

# Cargar los documentos desde Excel
excel_path = "CertificadosDL.xlsx"
df = pd.read_excel(excel_path, sheet_name="Nombres")

# Validar que la columna 'Documento' existe
if "Documento" not in df.columns:
    raise ValueError("La columna 'Documento' no se encuentra en la hoja de Excel")

# Limpiar la columna por si hay valores nulos o duplicados
documentos = df["Documento"].dropna().astype(str).tolist()

# Cargar el PDF original
pdf_path = "Certificado_Final.pdf"
reader = PdfReader(pdf_path)

# Verificar que la cantidad de páginas coincida con la cantidad de documentos
if len(reader.pages) != len(documentos):
    raise ValueError(f"El PDF tiene {len(reader.pages)} páginas pero hay {len(documentos)} documentos en el Excel")

# Crear una carpeta para los PDFs generados
output_folder = "Certificados_por_persona"
os.makedirs(output_folder, exist_ok=True)

# Guardar cada página del PDF como un nuevo archivo usando solo el número de documento como nombre
for i, doc_id in enumerate(documentos):
    writer = PdfWriter()
    writer.add_page(reader.pages[i])
    
    output_filename = os.path.join(output_folder, f"{doc_id}.pdf")
    with open(output_filename, "wb") as f:
        writer.write(f)

print("Todos los certificados individuales han sido generados correctamente.")
