# Detector de objetos en tiempo real

Aplicacion de escritorio que utiliza la webcam para detectar objetos generales con YOLO y mostrar:
- Cuadros delimitadores alrededor de los objetos.
- Nombre de cada objeto y porcentaje de confianza.
- Cantidad total de objetos detectados.
- Conteo por clase (resumen de hasta tres clases).
- FPS aproximados.

## 1. Requisitos

- Windows 10/11, macOS o Linux.
- Python 3.9 a 3.12 recomendado.
- Webcam integrada o USB.
- Conexion a Internet durante la primera ejecucion para descargar el modelo `yolov8n.pt`.

## 2. Abrir el proyecto

Descomprime `DetectorObjetosTiempoReal.zip` y abre la carpeta `DetectorObjetosTiempoReal` en Visual Studio Code.

## 3. Crear un entorno virtual (recomendado)

En la terminal de VS Code, dentro de la carpeta del proyecto:

### Windows (PowerShell)
```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Si PowerShell bloquea la activacion, puedes usar CMD:
```bat
.venv\Scripts\activate.bat
```

### macOS / Linux
```bash
python3 -m venv .venv
source .venv/bin/activate
```

## 4. Instalar dependencias

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## 5. Ejecutar

```bash
python detector.py
```

En la primera ejecucion, Ultralytics descargara el modelo `yolov8n.pt`. Se necesita Internet para esa descarga inicial. Luego, el modelo queda guardado en la cache de Ultralytics.

Presiona **Q** o **ESC** en la ventana del detector para cerrar.

## 6. Opciones

Usar otra camara:
```bash
python detector.py --camera 1
```

Cambiar el umbral de confianza:
```bash
python detector.py --confidence 0.60
```

Solicitar otra resolucion:
```bash
python detector.py --width 640 --height 480
```

Usar otro modelo compatible:
```bash
python detector.py --model yolov8s.pt
```

## 7. Problemas frecuentes

- **No abre la camara:** cierra Zoom/Meet/Teams u otra aplicacion que la este usando. Prueba `--camera 1`.
- **No aparece la ventana:** ejecuta el programa desde una terminal local con entorno grafico, no desde una terminal remota sin pantalla.
- **Falta memoria o va lento:** baja la resolucion con `--width 640 --height 480` y utiliza `yolov8n.pt`.
- **Error al instalar:** confirma tu version de Python con `python --version` y vuelve a instalar con `python -m pip install -r requirements.txt`.
- **La camara no tiene permiso:** habilita el acceso a la camara para las aplicaciones de escritorio en la configuracion de privacidad del sistema.

## 8. Alcance y funcionamiento

El modelo preentrenado reconoce las clases incluidas en COCO (por ejemplo, personas, bicicletas, autos, motos, aviones, buses, trenes, camiones, semaforos, perros, gatos, botellas, tazas, sillas y laptops). No reconoce literalmente cualquier objeto existente. Para detectar objetos propios o clases que no esten en COCO, se necesita entrenar o ajustar un modelo con un conjunto de imagenes etiquetadas.

La velocidad depende del procesador, la webcam y si hay GPU compatible. El valor FPS es una estimacion del rendimiento de procesamiento.

## Archivos

- `detector.py`: codigo principal.
- `requirements.txt`: librerias necesarias.
- `README.md`: guia de instalacion y uso.
- `.gitignore`: archivos locales que no deben compartirse.
