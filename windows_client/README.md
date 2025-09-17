# Cliente Windows (webcam integrada/USB)

## Instalación
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install opencv-python requests
```

## Ejecutar
```powershell
$env:SERVER_URL="http://IP_DEL_SERVIDOR:8000"
$env:INGEST_TOKEN="supersecreto"
$env:DEVICE_ID="camWin"
$env:CAP_INDEX="0"
$env:WIDTH="1280"
$env:HEIGHT="720"
$env:FPS="15"
$env:JPEG_QUALITY="70"
python .\client_windows.py
```
