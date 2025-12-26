import mne
import matplotlib
import glob

"""
Hago al limpieza manual de los registros
"""
#Uso el backend que me permita plotear la gráficas interactivas
matplotlib.use("Qt5Agg")

#Leo los archivos fif
archivos_vhdr = glob.glob("*.vhdr")

#Cuadro el archivo a usar
archivo_usar = archivos_vhdr[2]

#Leo el archivo que acabo de crear
raw = mne.io.read_raw_brainvision(archivo_usar, preload=True)

#Filtro el archivo
raw_filtered = raw.copy().filter(0.1, 40)

#Ploteo para limpiar
raw_filtered.plot(block=True)

#Nombre del sujeto
nombre_sujeto = archivo_usar[:-5]

#Guardo el archivo limpio
raw_filtered.save(f"Archivos_limpios/{nombre_sujeto}_eeg.fif", overwrite=True)
