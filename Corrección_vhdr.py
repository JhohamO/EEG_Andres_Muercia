import glob
import json
import mne
import pybv

"""COrrijo los vhdr para que llamen al archivo correspondiente"""

#Leo las rutas
archivos_originales = glob.glob("*.vhdr")

for archivo in archivos_originales:
    # #Escojo el archivo
    # archivo = archivos_originales[0]

    #Leo el archivo como un text
    with open(archivo, "r") as f:
        lines = f.readlines()

    #Corrijo las lineas del vhdr para que busque al archivo adecuado
    linea2 = f"DataFile={archivo[:-5]}.eeg\n"
    linea3 = f'MarkerFile={archivo[:-5]}.vmrk\n'

    #Rescribo el vhdr
    with open(archivo, "w") as f:
        for i, linea in enumerate(lines):
            if i == 2:
                f.write(linea2)
            elif i == 3:
                f.write(linea3)
            else:
                f.write(linea)
