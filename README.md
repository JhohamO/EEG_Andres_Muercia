# Extracción de medidas de EEG en estado de reposo usando MNE-Python
Este proyecto tiene como objetivo la extracción de las medidas TBR y FAA a partir de datos de EEG en estado de reposo utilizando la biblioteca MNE-Python según lo solicitado por el docente Andrés Murcia. A continuación, se describen los pasos para llevar a cabo este análisis.

## Descripción general
El proyecto consiste en la extracción de medidas de FAA y TBR en electrodos frontales y centrales de electroencefalogramas tomados con el equipo Ultracortex Mark IV de OpenBCI de 16 canales y una frecuencia de muestreo de 125 Hz. El código consiste en tres scipts, que se encargan de:
1. Corregir archivos .vhdr (formato brainvision) para que haga llamado a los archivos .vmrk y .egg correctos
2. Interfaz para realizar la limpieza manual de los datos de EEG.
3. Extracción de las medidas TBR y FAA a partir de los datos limpios.

## Requisitos previos
- Python 3.x
- Librerias: mne, pybv, numpy, pandas, matplotlib, openpyxl
- Archivos de entrada en formato BrainVision (.vhdr, .vmrk, .eeg)

## Estructura del proyecto
- `Registros GA-STT/`: Directorio que contiene los archivos de EEG en formato BrainVision originales.
- `Archivos_limpios/`: Directorio donde se guardarán los archivos de EEG limpios después de la limpieza manual.
- `Correción_vhdr.py`: Script para corregir los archivos .vhdr.
- `Limpieza_manual_Andrés.py`: Script para la limpieza manual de los datos de EEG.
- `FAA_TBR.py`: Script para la extracción de las medidas TBR y FAA.


