import os, time
import cv2
import requests

SERVER = os.getenv("SERVER_URL", "http://IP_DEL_SERVIDOR:8000")
DEVICE_ID = os.getenv("DEVICE_ID", "camWin")
TOKEN = os.getenv("INGEST_TOKEN", "supersecreto")

CAP_INDEX = int(os.getenv("CAP_INDEX", "0"))
WIDTH = int(os.getenv("WIDTH", "640"))
HEIGHT = int(os.getenv("HEIGHT", "480"))
FPS = float(os.getenv("FPS", "15"))
JPEG_QUALITY = int(os.getenv("JPEG_QUALITY", "70"))

def main():
    cap = cv2.VideoCapture(CAP_INDEX, cv2.CAP_DSHOW)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, WIDTH)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, HEIGHT)
    try:
        cap.set(cv2.CAP_PROP_FPS, FPS)
    except Exception:
        pass

    if not cap.isOpened():
        print("No se pudo abrir la cámara")
        return

    session = requests.Session()
    interval = 1.0 / max(FPS, 0.1)

    print(f"Enviando a {SERVER}/ingest/{DEVICE_ID} desde cámara {CAP_INDEX} ({WIDTH}x{HEIGHT}@{FPS})")
    while True:
        t0 = time.time()
        ok, frame = cap.read()
        if not ok:
            time.sleep(0.5)
            continue

        ok, buf = cv2.imencode(".jpg", frame, [int(cv2.IMWRITE_JPEG_QUALITY), JPEG_QUALITY])
        if not ok:
            continue

        try:
            files = {"frame": ("frame.jpg", buf.tobytes(), "image/jpeg")}
            r = session.post(
                f"{SERVER}/ingest/{DEVICE_ID}",
                params={"token": TOKEN},
                files=files,
                timeout=5,
            )
            if r.status_code != 200:
                print("Error servidor:", r.status_code, r.text)
        except requests.RequestException as e:
            print("Error de red:", e)
            time.sleep(1)

        dt = time.time() - t0
        if dt < interval:
            time.sleep(interval - dt)

if __name__ == "__main__":
    main()
