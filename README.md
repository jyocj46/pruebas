# Paquete: Video Ingest (API + Clientes)

Este paquete contiene:
- **server/** — API FastAPI receptora de video (ingesta JPEG, stream MJPEG).
- **pi_zero/** — Cliente para **Raspberry Pi Zero W** con **webcam USB** usando `fswebcam` (ligero).
- **pi4_umbrel/** — Cliente Docker para **Raspberry Pi 4 (Umbrel OS)**, soporta **2 webcams** simultáneas.
- **windows_client/** — Cliente para **Windows** usando la webcam de la PC.
- **tools/** — Viewers opcionales para ver los streams.

## Flujo
1. Levanta el **servidor** (`server/`) en tu PC (IP fija recomendable).
2. En cada dispositivo con cámara, ejecuta el **cliente** correspondiente, apuntando a `SERVER_URL` y usando el mismo `INGEST_TOKEN`.
3. Abre en el navegador: `http://IP_DEL_SERVIDOR:8000/video/<device_id>`

## Seguridad
- Cambia `INGEST_TOKEN` por uno fuerte.
- Si expones a Internet, usa HTTPS, firewall o VPN (WireGuard/Tailscale).

¡Éxitos!
