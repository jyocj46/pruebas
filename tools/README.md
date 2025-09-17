# Viewers opcionales

- `viewer_latest_poll.py`: consulta `/latest/{device_id}.jpg` a ~N FPS (simple y robusto).
- `viewer_mjpeg.py`: intenta abrir `/video/{device_id}` directamente con OpenCV (puede no funcionar en todos los entornos).

## Requisitos
```bash
pip install opencv-python requests numpy
```

## Uso
```bash
export SERVER_URL=http://IP_DEL_SERVIDOR:8000
export DEVICE_ID=cam1
python viewer_latest_poll.py
# o
python viewer_mjpeg.py
```
