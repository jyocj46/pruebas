# Servidor (API) — FastAPI

## Requisitos
- Python 3.9+
- Red donde los clientes puedan alcanzar `IP_DEL_SERVIDOR:8000`

## Instalación (Windows PowerShell)
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
$env:INGEST_TOKEN="supersecreto"
uvicorn server:app --host 0.0.0.0 --port 8000
```

## Instalación (Linux/Mac)
```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
export INGEST_TOKEN=supersecreto
uvicorn server:app --host 0.0.0.0 --port 8000
```

## Endpoints
- `POST /ingest/{device_id}` — recibe frames JPEG (parámetro `token` obligatorio).
- `GET /video/{device_id}` — stream MJPEG para navegador.
- `GET /latest/{device_id}.jpg` — último frame.

Prueba: `http://IP_DEL_SERVIDOR:8000/video/cam1`
