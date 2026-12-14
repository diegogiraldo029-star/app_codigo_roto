from pypdf import PdfWriter
import sys
import os
#py -m pip install pypdf






#encuentra la carptea donde esta el programa
if getattr(sys, 'frozen', False):
    carpeta = os.path.dirname(sys.executable)


#se crea una lista que almacena los nombres de los pdf
documentos = sorted(os.listdir(carpeta))

#secrea el escritor de pdf 
unir = PdfWriter()

#se unen los pdfs
for pdf in documentos:
    #detecta pdf
    if pdf.lower().endswith(".pdf"):
        #une los pdf
        unir.append(pdf)

#se escribe el documento unido
with open("documento_unido.pdf", "wb") as archivo:
    unir.write(archivo)

#convertir a app para pc
#python  -m pip install pyinstaller
#python -m PyInstaller --onefile unir_pdf.py