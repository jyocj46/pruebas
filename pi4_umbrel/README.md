# Raspberry Pi 4 (Umbrel OS) — 2 webcams con Docker

## Preparar
```bash
mkdir -p ~/cam-uplink && cd ~/cam-uplink
ls -l /dev/v4l/by-id/
# Ajusta .env.example con tus rutas y renómbralo a .env
```

## Desplegar
```bash
docker compose up -d --build
docker compose logs -f
```

Ver streams en el servidor:
- `http://IP_DEL_SERVIDOR:8000/video/camA`
- `http://IP_DEL_SERVIDOR:8000/video/camB`
