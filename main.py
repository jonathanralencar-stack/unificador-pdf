import PyPDF2
import os 

merger = PyPDF2.PdfMerger ()
lista_arquivos = os.listdir()
lista_arquivos.sort()
print(lista_arquivos)

for arquivo in lista_arquivos:
    if ".pdf" in arquivo:
      merger.append(arquivo)

merger.write("PDF Final.pdf")
merger.close()

print("PDFs unidos com sucesso!")