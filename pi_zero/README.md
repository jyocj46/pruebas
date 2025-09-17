# Raspberry Pi Zero W (Raspberry Pi OS Lite) — Webcam USB

## Instalar dependencias
```bash
sudo apt update
sudo apt install -y fswebcam python3-requests
```

## Ejecutar manualmente
```bash
export SERVER_URL=http://IP_DEL_SERVIDOR:8000
export INGEST_TOKEN=supersecreto
export DEVICE_ID=camZero
export WIDTH=640
export HEIGHT=480
export FPS=5
export JPEG_QUALITY=70
python3 client_pi_fswebcam.py
```

## Arranque automático (systemd)
Copiar `video-client.service` a `/etc/systemd/system/` y ajustar rutas/variables si hace falta:

```bash
sudo cp video-client.service /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable --now video-client.service
sudo systemctl status video-client.service
```
